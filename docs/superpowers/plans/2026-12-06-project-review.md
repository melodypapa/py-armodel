# py-armodel Whole-Project Review and Improvement Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fix what this review found, in order of damage. First the silent data loss in the release-specific writers, then the gaps that let it through (the generator misreads the schema, the test harness never runs those writers), then XSD-validation coverage, enum validation, docs, packaging, CI and the command-line tools. The library's architecture does not change.

**Architecture:** Unchanged. `ARXMLParser` and `ARXMLWriter` stay the base classes (union of releases, R23-11 behaviour); release differences stay in the generated overrides of `ARXMLWriterR4_3_1` and `ARXMLWriterR23_11`; the model stays the union. What changes is how those overrides are generated and gated, what the test harness exercises, which schemas are registered and shipped, and what the docs and CLIs promise.

**Tech Stack:** Python 3.8+ typing (`typing.Optional`/`typing.List`, never `X | None`), `xml.etree`, lxml, pytest, uv, Black at 200 columns, ruff + ty, GitHub Actions.

**Working agreement:** one feature branch, one tracking issue and one PR per task group; the maintainer merges. Never commit on `main`; run `git branch --show-current` immediately before every commit.

## 1. Scope and method

- Reviewed on 2026-12-05 and 2026-12-06: `main` at `40d4997f5` plus docs commit `28eb8a22d`. The review was read-only; no file in the repository was changed by it.
- Methods used: full test suite with coverage on Python 3.11 and 3.14; a wheel built from this checkout and compared with the wheel published on PyPI; static scans (AST and text) of `src/`; reading the CI workflows, packaging config and docs; profiling load and save; comparing all 276 enum classes with both release XSDs; comparing every generated writer override with its base method and with the XSD; running the 31 R4-namespace fixtures through both release writers.
- Every code block in section 5 that is marked "verified" was executed against this `main` during the review. Blocks marked "not executed" were not.
- Not covered: line-by-line conformance of the roughly 2,000 model classes with the specification (the sync tracker and the member-spec audit own that), running on Windows or macOS, Python 3.15, dependency vulnerability databases, and the legal question raised in F24.

## 2. Summary

| Area | State | Headline | Findings |
| --- | --- | --- | --- |
| Release-specific writers | Defective | Both release writers silently drop legal elements: every computed scale value and every SDG reference | F1–F5 |
| Tests | Strong | 26,757 tests in 48 s, 94.9 % coverage (snapshot at review time), green on 3.8–3.14; but the release writers are 14 % and 35 % covered and the integration harness never uses them | F18–F20 |
| XSD validation | Works for 15 of 18 releases | Three releases cannot validate their own output; 23 bundled schemas are registered with nothing | F6–F9 |
| Enum validation | Mostly sound | The `value` setter bypasses validation at 12 parser sites; the gate's allowlist is wrong in 8 places | F10–F14 |
| Documentation | Quick-start broken | `AUTOSAR.setARRelease(...)` as documented raises `TypeError` | F15–F17 |
| Packaging | Grows four-fold at the next release | 1.9.9 wheel ships 12 schemas; `main` ships 49 | F21–F22 |
| Repository | Heavy | 1.09 GB tracked, `.git` is 946 MB | F23–F24 |
| CI | Green but fragile | Unpinned tools, a deprecated action, no Black check, matrix stops at 3.13 | F26 |
| Command-line tools | Weakest area | 27 % covered, root logger, ANSI colour codes inside log files, log files written into the current directory | F27 |
| Code hygiene | Good | No `eval`, `exec`, `subprocess` or `TODO`; a handful of small items | F28 |
| Programme | Backlog is not on GitHub | 1,029 classes synced but unstamped; 0 open issues | F29 |

What is in good shape and should be left alone:

- The test suite is fast and broad: 26,757 tests in about 48 s, 94.9 % line coverage (84,119 of 88,662 statements), models at 97–100 %, parser 92.9 %, writer 89.4 %. It passes unchanged on Python 3.14.4.
- Performance is healthy: import takes 0.09–0.17 s; a 1.6 MB fixture loads in 0.50 s (0.17 s with validation off) and saves in 0.24 s. The `writeARPackageElement` dispatch accounts for about 5 % of save time, so the two large classes (`ARXMLParser`, 1,951 methods; `ARXMLWriter`, 1,940) are not a performance problem.
- No dangerous constructs in `src/`: zero `eval`, `exec`, `subprocess`, `TODO` or `type: ignore`.
- The published 1.9.9 package is clean: 287 `.py` files and 12 schemas, and its validator registry names only files it ships.

## 3. Findings

Severity: **High** = silent wrong results or blocks users; **Medium** = real gap, no damage observed today; **Low** = hygiene.

### A. Release-specific writers

**F1 — Both release writers silently drop legal elements. High. Fix first.**

- Evidence: with the base writer as reference, `ARXMLWriterR23_11` loses, on the fixtures alone, 767 `COMPU-CONST` and 767 `VT` elements (the value of every computed scale), 345 `V`, 115 `COMPU-NUMERATOR`, 115 `COMPU-DENOMINATOR` and 115 `COMPU-RATIONAL-COEFFS`. `ARXMLWriterR4_3_1` loses the same elements. By code comparison both also drop the `SDX-REF` and `SDXF` of `SDG` (`arxml_writer_r23_11.py:137-150`); no fixture carries them. The output still passes XSD validation, so nothing reports the loss. Example: `arxml_writer_r23_11.py:34-44` is the base `writeCompuScale` (`arxml_writer.py:4944-4956`) with the `writeCompuScaleContents` call removed.
- Who is affected: any document whose release resolves to R23-11 or R4.3.1 written through `ARXMLWriterFactory`, `armodel.arxml_io.save()`, `arxml-format` or `connector-update` (`arxml_format_cli.py:57`, `connector_update_cli.py:62`). Not affected: direct use of `ARXMLWriter(...)`, as in the README quick-start; every other release, for which the factory falls back to the base writer; reading; and the published 1.9.9 package, which predates the release writers (the CLIs switched to the factory in `1de05b4b1`, 2026-12-05).
- Root cause: `load_group_definitions` (`scripts/generate_version_writer_overrides.py:99-110`) builds each class's legal member list from the direct `xsd:element` children of the group's first `xsd:sequence`. Members declared through an `xsd:choice` that references another group are invisible: `COMPU-SCALE` holds its contents as `xsd:choice` of group references `AR:COMPU-SCALE-CONSTANT-CONTENTS` and `AR:COMPU-SCALE-RATIONAL-FORMULA`, and `SDG` holds its contents as a choice referencing `AR:SDG-CONTENTS`. `compute_overrides` then removes every base statement whose tag is not in that list, in both releases. Recomputing with complete member lists shows that exactly two classes per release are affected (`CompuScale`, `Sdg`); everything else the generators drop is intended (F2).
- This is the same failure as the `CommunicationController` case fixed in PR #1052. That fix corrected one class; the general cause was not found then.

**F2 — Removed members are dropped without a word. Medium (design consequence, needs a decision).**

- The generator's documented purpose is that a member marked `atp.Status="removed"` in a release "must not be emitted by that release's writer". It does so for 14 overrides in the R23-11 writer (for example `UDS-DTC-NUMBER` and `DTC-KIND` on `DIAGNOSTIC-EVENT-NEEDS`, `HANDLE-TERMINATION-AND-RESTART`, `RID-NUMBER`, `DID-NUMBER`, `NM-SYNCHRONIZATION-POINT-ENABLED`) and about 123 in the R4.3.1 writer. Verified: with complete member lists, none of those drops removes an active element.
- The XSD still accepts these elements, so a document can legally contain them. When it does, the release writer discards them and logs nothing. On the fixtures, the R23-11 writer discards `HANDLE-TERMINATION-AND-RESTART` three times.
- Decision D9.

**F3 — The integration harness never runs the release writers. High.**

- `tests/integration_tests/test_roundtrip.py:322, 343, 365` construct the base `ARXMLParser` and `ARXMLWriter` directly, in warning mode. The release writers are therefore exercised only by unit tests: `arxml_writer_r4_3_1.py` is 14.2 % covered, `arxml_writer_r23_11.py` 35.4 %. In warning mode a schema error in written output is only logged.
- Verified: the harness passes 32 of 32 on its model comparison when switched to the factories in strict mode (the factories select the base classes for the fixtures' releases, so the written files do not change).
- `tests/test_scripts/test_generate_version_writer_overrides.py` checks that the generated sections equal the generator's output, so it re-asserts F1 rather than catching it.

**F4 — `TopicContent` wraps its documentation in an element the schema does not have there. Medium (latent, untested).**

- `TOPIC-CONTENT` references the group `DOCUMENTATION-BLOCK` (`AUTOSAR_00052.xsd:124957`), so its paragraphs, lists and notes appear directly under `TOPIC-CONTENT`. The base reader and writer use a wrapper element instead (`arxml_parser.py:9293`, `arxml_writer.py:3725`). No fixture uses `TOPIC-CONTENT`. Read from the schema text; not reproduced with a document.
- A corrected generator will flag this class (see Task 0.3).

**F5 — `CompuScale` display text uses a tag that exists in no schema. Low.**

- Parser and writer use `A2L-DISPLAY-TEXT` (`arxml_parser.py:9827`, `arxml_writer.py:4948`). The R23-11 element is `A-2-L-DISPLAY-TEXT`; R4.3.1 has none. The base reader never finds the element in a real R23-11 file, and the base writer would emit an invalid tag if the member were set. No fixture uses it.

### B. XSD validation and release tables

**F6 — Three releases cannot validate their own output. Medium.**

- 4.3.0: `release.py` writes `AUTOSAR_00043.xsd` (the repository's canonical name; `tests/integration_tests/test_version_mapping.py:36` rejects the other spelling), but the validator registers only `autosar_4-3-0.xsd` (`validator.py:75`). Registering the second name made `SwRecordDemo.arxml` load and save with validation.
- 4.1.0: `AUTOSAR_4-1-0.xsd` is not bundled anywhere.
- 3.2.3: the writer declares the namespace `http://autosar.org` (`release.py:54-56`) while the bundled schema targets `http://autosar.org/3.2.3`; `for_document` returns `None` on the mismatch.
- The other 15 releases are wired correctly.

**F7 — Four mapping tables, no consistency test. Medium.**

- `release.py` lists 18 releases; the validator registry lists 26 files; 49 schemas are bundled in 40 directories; `tests/integration_tests/conftest.py` carries a third table. 23 of the 49 bundled files (33.3 MB, `R2.0` to `R4.2`) are registered with nothing, including `R3.0.0` and `R3.0.1`, which already shipped in 1.9.9. Nothing fails when they drift apart.

**F8 — Strict mode skips validation silently when no schema matches. Medium.**

- `arxml_parser.py:22133-22136` and `arxml_writer.py:22448-22451`: when `ARXMLValidator.for_document` returns `None`, both log a warning and carry on, even when the caller did not ask for warning mode. This is how F6 went unnoticed.

**F9 — XML parser options are implicit. Low.**

- `validator.py:85` and `:129` create `etree.XMLParser()` with defaults. On the installed lxml 6.1.2 the default parser rejects an external entity (verified). `lxml` is unpinned, so the guarantee rests on whichever version a user has installed.

### C. Enum validation

**F10 — Three ways around the enum validation. Medium.**

- The inherited `value` property setter is not validated, and 12 parser sites use it directly: `enum.value = type_element.text` at `arxml_parser.py:4619, 4629, 4639, 4653, 4756, 4765, 4776, 4784, 4798, 4808, 4821, 4832` (all `readTDEvent*`). Four tests depend on it by feeding camelCase values that no schema enumerates: `frameQueuedForTransmission`, `frameEthernetQueuedForTransmission`, `iPduReceivedByCom`, `iSignalAvailableForRte`.
- `setValue("")` is accepted, so an empty `<DTC-KIND/>` reads without complaint.
- `setEnumValues` replaces the allowed set per instance; it has no caller outside the tests.

**F11 — The enum gate is one-directional and its allowlist is wrong. Medium.**

- `tests/test_armodel/test_enum_xsd_gate.py` checks model literals against the union of all XSD enumerations. It cannot see literals missing from the model, nor literals the schema marks as removed. Its `R23_11_ONLY_ENUMS` list names 5 classes that exist in R4.3.1 (`DataTypePolicyEnum`, `DiagnosticEventWindowTimeEnum`, `DiagnosticRecordTriggerEnum`, `EthernetPhysicalLayerTypeEnum`, `ServiceProviderEnum`) and omits 3 that do not (`DiagnosticClearEventAllowedBehaviorEnum`, `DiagnosticMonitorUpdateKindEnum`, `OsTaskPreemptabilityEnum`).
- Exact deviations, per type and per release (all 276 classes have an R23-11 type; 66 have no R4.3.1 type):
  - Model literals active only in R23-11: `DataTypePolicyEnum` (`DDS-SERVICE`, `DDS-SIGNAL`), `DiagnosticEventWindowTimeEnum` (`INFINITE-TIME-TO-RESPONSE`, `POWER-WINDOW-TIME`), `DiagnosticRecordTriggerEnum` (`CUSTOM`, `TEST-FAILED-THIS-OPERATION-CYCLE`, `TEST-PASSED`), `EthernetPhysicalLayerTypeEnum` (`10BASE-T1S`), `ServiceProviderEnum` (7 literals).
  - Model literals active only in R4.3.1: `DtcFormatTypeEnum` (`J-1939`, `OBD`, `UDS`), `DtcKindEnum` (both literals).
  - Active R4.3.1 literals the model cannot represent: `SOMEIPMessageTypeEnum` (`ERROR`), `ServerArgumentImplPolicyEnum` (`USE-ARRAY-BASE-TYPE`), `DiagnosticMemoryEntryStorageTriggerEnum` (`PENDING`), `DiagnosticOperationCycleTypeEnum` (`POWER`, `TIME`), `DiagnosticEventWindowTimeEnum` (3 `EVENT-WINDOW-*`). Reading such a value raises `NotImplementedError` in strict mode and drops it in warning mode.
  - Model literals active in neither release, needing triage: `DataExchangePointKind` (`ALWAYS`, `MASKED-NEW-DIFFERS-MASKED-OLD`), `DefaultValueApplicationStrategyEnum` (`BUILD`, `CODEGENERATION`), `SeverityEnum` (`NO-SHOW-CONTENT`, `SHOW-CONTENT`).

**F12 — The enum helpers lose the `T` timestamp. Low.**

- `getChildElementOptionalEnumValue` (`arxml_parser.py:4042`) discards the literal's timestamp and `setChildElementOptionalEnumValue` (`abstract_arxml_writer.py:250`) does not emit it, while the literal helpers on both sides do. The parser helper sits on the concrete `ARXMLParser`; its siblings are on `AbstractARXMLParser`. Rule 0031 in the sync skill says to use the enum helper, but 180 of the 264 enum-typed writer call sites use the literal helper, which is the one that keeps the timestamp.

**F13 — One enum-typed tag is still an `ARLiteral`. Low.**

- Of 338 writer call sites with an enum-typed tag, 264 carry a real `AREnum` member. Of the 40 that carry something else, 34 are tag-name collisions on non-enum schema types. One is a genuine gap: `HANDLE-TERMINATION-AND-RESTART` (`SwcInternalBehavior.handleTerminationAndRestart`). 34 call sites could not be resolved statically.

**F14 — `audit_class.py AREnum` fails 3 checks. Low.**

- Pre-existing: legacy checklist format without a `# Spec:` line. The only test of the validation lives in the gate file, not in the mirror test.

### D. Documentation

**F15 — The README quick-start does not run. Medium.**

- `AUTOSAR.setARRelease("R23-11")` raises `TypeError: ... missing 1 required positional argument` because `setARRelease` is an instance method (`AutosarTopLevelStructure/__init__.py:470`). The class-level form appears at `README.md:112, 167, 192`, `AGENTS.md:34`, `CLAUDE.md:31, 447, 465, 486, 516`. `AUTOSAR.new()` at `README.md:172` and `AGENTS.md:34` has the same problem (`AUTOSAR.new` is an instance method, `__init__.py:514`). The instance form works.

**F16 — Agent docs contradict the build rules. Low.**

- `CLAUDE.md:234, 312` and `docs/development/coding_rules.md:315, 338, 377` recommend `str | None`; the package requires Python 3.8 and `AGENTS.md` forbids it.
- `CLAUDE.md:562` lists Python 3.8–3.12; CI runs 3.8–3.13.
- `README.md:42` documents `python scripts/run_tests.py --coverage`; the flag does not exist (`--no-coverage` does).

**F17 — No changelog for merged behaviour changes. Low.**

- `docs/changelog.rst` has no entry for the behaviour changes merged on 2026-12-05 (PRs #1052 and #1054; #1055 only updated the sync skill): the public `*_XML_MAP` names and `options["version"]` are gone, `CalprmAxisCategoryEnum` values changed, `AREnum.setValue` raises for an unknown value, the factories warn on fallback, and the CLIs are release-aware.
- `docs/plan/review.md` and `docs/plan/todo.md` are two saved prompts (115 and 347 bytes), not plans.

### E. Tests

**F18 — Where coverage is thin. Medium.**

- `cli` 27.1 % (3 of 12 tools tested), `writer/arxml_writer_r4_3_1.py` 14.2 %, `writer/arxml_writer_r23_11.py` 35.4 %, `report/connector_xls_report.py` 19.4 %, `parser/connector_xlsx_parser.py` 25.9 %, `parser/os_ecuc_parser.py` 77.2 %.
- The 32 integration fixtures declare 24× R21-11, 5× R4.0.3, one legacy, one R4.4.0 and one R4.3.0. None declares R4.3.1 or R23-11.
- Verified: all 31 R4-namespace fixtures validate unchanged under both the R23-11 and the R4.3.1 schema when only the schema filename is replaced. So fixtures for both releases can be derived from the existing ones.

**F19 — Test hygiene. Low.**

- `tempfile.mktemp` is used 384 times in tests.
- `pytest.ini` ignores every `DeprecationWarning`. With the ignore removed the suite shows 120 warnings on 3.11 and on 3.14, all `ResourceWarning` from unclosed files; no deprecation is hidden today. The ignore would hide the next one.

**F20 — 27 known writer-defect rows are open. Low.**

- `docs/plan/xsd-validation-known-writer-defects.md`: C1 (PIV-VP, 7 tests), C4 (4), C2 (2), C3 (1), 5 individual. One row is stale: `ApiPrincipleEnum` already serializes `COMMON`.

### F. Packaging and repository

**F21 — The next wheel is about four times the size of 1.9.9. High before the next release.**

- Published 1.9.9: 12 schemas, 63.3 MB installed, 6.1 MB download. `main` bundles 49 schemas totalling 211 MB (git records 27 schema files added on 2026-12-02, after the tag, and 18 on 2026-12-04). A wheel built from this checkout is 244.5 MB installed and 23.7 MB download, part of which is F22.
- The 26 registered schemas are 178.1 MB of that; the 23 unregistered ones only 33.3 MB. Two R25-11 files alone are 37.6 MB.

**F22 — A stale `build/` directory poisons local builds. Medium.**

- `build/lib/armodel` holds abandoned modules (`models_v2`, `v2`, `utils`) from February 2026 that were never in git. A wheel built in this checkout contains 2,766 `.py` files; the published one contains 287. `build/` is git-ignored, so CI is not affected.

**F23 — The repository is 1.09 GB. Medium.**

- `autosar/` is 843.1 MB (659.5 MB markdown, 138.1 MB PDF, 45.5 MB XSD), `src/` 212.9 MB, `tests/` 29.7 MB. `.git` is 946 MB. Every clone carries all of it.

**F24 — Redistribution of AUTOSAR material is an open question. Medium; not mine to settle.**

- Each bundled XSD carries AUTOSAR's notice: the material is "protected by copyright", may be reproduced "without any modification … for informational purposes only", and its "commercial exploitation … requires a license". The repository declares MIT for the whole package (`LICENSE`) and publishes the XSDs on PyPI and the specification PDFs and markdown in a public repository. Whether that is covered is a question for the maintainer.

**F25 — Packaging metadata. Low.**

- `Development Status :: 1 - Planning` for a package at 1.9.9; no Python version classifiers; `colorama`, `openpyxl` and `lxml` unpinned; `uv.lock` git-ignored; `package.json` script `bswm-test` is broken (Windows shell syntax, path does not exist); `.gitignore` lists `.worktrees/` twice.

### G. CI

**F26 — The pipeline is green but fragile. Medium.**

- `.github/workflows/python-package.yml`: tools installed unpinned (`flake8 pytest pyyaml ruff astunparse`); `actions/setup-python@v3` in two jobs while the publish job already uses `v5`; Black is installed but never checked; no top-level `permissions` or `concurrency`; matrix stops at 3.13 although 3.14 passes; no coverage result; Linux only.
- The publish workflow builds on a clean runner, which is why 1.9.9 is clean.

### H. Command-line tools

**F27 — Twelve tools with little shared structure. Medium.**

- Only `arxml-format`, `bswm-ecuc-export` and `os-ecuc-export` have tests.
- 18 places call the root logger (`logging.getLogger()`): 9 in `cli/`, plus `lib/cli_args_parser.py`, `lib/sw_component.py`, `lib/system_signal.py`, `parser/abstract_arxml_parser.py`, `parser/excel_parser.py`, `parser/file_parser.py`, `report/excel_report.py`, `transformer/admin_data.py`, `writer/abstract_arxml_writer.py`.
- Five places put ANSI colour codes into library messages (`Fore.*`: `abstract_arxml_parser.py` ×2, `file_parser.py`, `abstract_arxml_writer.py` ×2). Because those go to the root logger, the colour codes end up inside the log files the CLIs write (observed: `[ERROR] : \x1b[31m…`).
- `armodel-component` writes `./swc-list.log`; `armodel-memory-section` and `armodel-system-signal` both write `./system-signals.log` into the current directory and remove it first if present.
- `raise e` after logging in 6 modules; `getopt` in `arxml_dump_cli.py` while 10 modules import `argparse`; built-in names shadowed in 3.

### I. Code hygiene

**F28 — Small items. Low.**

- Mutable default arguments: `lib/system_signal.py:35` and `lib/sw_component.py:29` (`print_out(self, option={})`).
- One bare `except:` (`PrimitiveTypes.py:199`); `xml.etree.cElementTree` (deprecated) in 3 writer modules; 1,069 quoted annotations in 91 files without `from __future__ import annotations`; `cast(` 876 times in parser and writer.

### J. Programme

**F29 — The backlog lives in local files, not on GitHub. Medium.**

- Sync tracker, 1,914 rows: 874 `[x] Done`, 64 `[x] Done*`, 965 `[ ] Pending*` (synced, stamp deferred), 10 `[ ] Implemented`, 1 `[ ] Created`. 1,029 classes wait for a stamp confirmation.
- `scripts/regen_sync_todo.py --check` exits 1 (`sync-report.md` is stale: `BswMgrNeeds` `73f290c310` → `628464ed64`).
- Member-spec audit: 56 classes with 162 findings (ACCESSOR 108, NAME 21, SHAPE 16, TYPE 8, MISSING 6, EXTRA 3).
- `docs/plan/known-issue-shared-mutable-class-default.md`: decision pending since 2026-10-08.
- GitHub had 0 open issues and 0 open PRs at review time.

## 4. Decisions for the maintainer

Each decision blocks the tasks named in the last column. The recommendation is what I would do.

| # | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| D1 | Should enum classes carry R4.3.1 literals that R23-11 marks removed? | (a) Model the union of both releases. (b) Follow R23-11 and drop them. | **(a) — confirmed 2026-12-06.** A library that reads and writes both releases must be able to hold what either one legally contains. Rule 0001.3 ("do not model removed members") was written for classes, not for values of a shared enum. | 2.2, 2.9 |
| D2 | Keep Python 3.8 as the floor? | (a) Keep 3.8. (b) Raise to 3.10 or 3.11. | (a) for now, unless no user needs it. The cost is the quoted annotations and `typing.Optional`; the benefit of raising is cosmetic. Add 3.14 to the matrix either way. | 6.2 |
| D3 | Which schemas ship in the wheel? | (a) All 49 (211 MB). (b) The 26 registered ones (178 MB). (c) A named set: the 1.9.9 set plus R24-11 and R25-11 COMPACT, without the STRICT flavours. (d) No schemas in the wheel; download them on demand (offline validation would need a local XSD path). | (c); consider (d) if offline validation is not required. Stop shipping the 23 unregistered files until something registers them. Decide before the next release. | 4.4, 4.5 |
| D4 | Where should the specification corpus live? | (a) Keep in git. (b) Git LFS. (c) A separate repository or release asset. Also: confirm the redistribution in F24 is intended. | Do not rewrite history. Put future additions outside git and settle F24. | 6.1 |
| D5 | Fix the shared mutable class default now? | (a) Fix. (b) Keep and document. | **(a) — confirmed 2026-12-06.** It is a small change: move the default into `__init__`. | 2.8 |
| D6 | Commit `uv.lock` and pin CI tools? | (a) Commit and let CI install from the lock. (b) Keep installing unpinned. | (a). Reproducible CI and one tool version everywhere. | 4.2 |
| D7 | How should the docs call `setARRelease`? | (a) Fix the docs to the instance form. (b) Make it a classmethod. | (a). A classmethod on `AUTOSAR` that calls `AUTOSAR.getInstance().setARRelease(...)` recurses, because the instance resolves to the same method. | 1.1 |
| D8 | What should strict mode do when no schema matches? | (a) Keep warning and continuing. (b) Raise when the namespace does not match the schema (always a table bug), keep warning for an unknown schema name. | **(b) — confirmed 2026-12-06.** | 2.6 |
| D9 | Should a release writer report a removed member it discards? | (a) Log a warning per populated member. (b) Stay silent. (c) Keep writing removed members. | (a). Silent loss of legal content is what makes F1 hard to notice; a warning costs nothing. | 0.8 |
| D10 | How should the 1,029 unstamped classes be confirmed? | (a) One batch per group. (b) Spot-check and accept. (c) Leave. | (a), starting with the 64 `Done*` rows. | 6.3 |
| D11 | Where should the CLIs write their log files? | (a) Only when `--log-file` is given. (b) Next to the output file. (c) Keep the current directory. | (a). Two tools currently overwrite each other's file. This changes CLI behaviour; record it in the changelog. | 5.3 |
| D12 | What should an empty enum element (`<DTC-KIND/>`) do? | (a) Strict mode raises; warning mode logs and treats it as unset. (b) Both modes raise. (c) Silently treat it as unset. | **(a) — confirmed 2026-12-06.** Keeps strict input strict without making existing warning-mode files unloadable. | 2.1 |

## 5. Implementation plan

Tasks are ordered by damage, not by area. Phase 0 comes first. Within a phase the tasks are independent unless stated.

Commands used below:

```bash
uv run pytest <path> -q --no-cov -p no:cacheprovider   # one file or test
uv run pytest tests/ -q --no-cov                        # whole suite, about 50 s
python scripts/run_tests.py                             # whole suite with coverage
npm run lint                                            # flake8 + ruff + ty
npm run black
```

### Phase 0 — Stop the data loss in the release writers

**Branch:** `fix/release-writer-data-loss`; one tracking issue and one PR for this phase.

Fixes F1, F3, F17 (partly). Do this before anything else.

**Task 0.1 — Add the loss gate. Verified: red on both releases today, green once the two classes fall back to the base methods.**

Create `tests/integration_tests/test_versioned_writer_loss.py`:

```python
"""Gate: a release-specific writer may drop an element only when its release marks it removed or lacks it."""

import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Dict, Set, Tuple, Type

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSARDoc
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.arxml_writer import ARXMLWriter
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1

XS = "{http://www.w3.org/2001/XMLSchema}"
R4_NAMESPACE = "http://autosar.org/schema/r4.0"

REPO_ROOT = Path(__file__).resolve().parents[2]
TEST_FILES = REPO_ROOT / "tests" / "integration_tests" / "test_files"

RELEASES: Tuple[Tuple[str, Type[ARXMLWriter], Path, str], ...] = (
    ("R4.3.1", ARXMLWriterR4_3_1, REPO_ROOT / "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd", "AUTOSAR_00044.xsd"),
    ("R23-11", ARXMLWriterR23_11, REPO_ROOT / "autosar/R23-11/xsd/AUTOSAR_00052.xsd", "AUTOSAR_00052.xsd"),
)


def _is_removed(element: ET.Element) -> bool:
    return any('atp.Status="removed"' in (appinfo.text or "") for appinfo in element.iter(XS + "appinfo"))


def _active_tags(xsd_path: Path) -> Set[str]:
    """Element names the release still declares as active somewhere."""
    return {element.get("name") for element in ET.parse(str(xsd_path)).getroot().iter(XS + "element") if element.get("name") and not _is_removed(element)}


def _r4_fixtures() -> Tuple[Path, ...]:
    fixtures = []
    for source in sorted(TEST_FILES.glob("*.arxml")):
        root = ET.parse(str(source)).getroot()
        if root.tag == "{%s}AUTOSAR" % R4_NAMESPACE:
            fixtures.append(source)
    return tuple(fixtures)


def _relabelled(source: Path, xsd_name: str) -> bytes:
    data, count = re.subn(rb'xsi:schemaLocation="[^"]+"', b'xsi:schemaLocation="%s %s"' % (R4_NAMESPACE.encode(), xsd_name.encode()), source.read_bytes(), count=1)
    assert count == 1, source
    return data


def _tags(path: Path) -> Dict[str, int]:
    counter: Dict[str, int] = Counter()
    for _, element in ET.iterparse(str(path), events=("start",)):
        counter[element.tag.rsplit("}", 1)[-1]] += 1
    return counter


def _load(path: Path) -> AUTOSARDoc:
    document = AUTOSARDoc()
    ARXMLParser().load(str(path), document)
    return document


@pytest.mark.integration
@pytest.mark.parametrize("release, writer_class, xsd_path, xsd_name", RELEASES, ids=[release[0] for release in RELEASES])
def test_release_writer_drops_only_inactive_elements(release, writer_class, xsd_path, xsd_name, tmp_path):
    active = _active_tags(xsd_path)
    # Version 1 uses the global active-tag set: it catches a drop of any tag the
    # schema declares somewhere. Task 0.5 upgrades this to per-class members.
    lost: Dict[str, int] = Counter()
    extra: Dict[str, int] = Counter()
    for source in _r4_fixtures():
        relabelled = tmp_path / source.name
        relabelled.write_bytes(_relabelled(source, xsd_name))

        reference = tmp_path / ("reference" + source.name)
        ARXMLWriter(options={"validate": False}).save(str(reference), _load(relabelled))

        output = tmp_path / ("release" + source.name)
        writer_class().save(str(output), _load(relabelled))

        reference_tags = _tags(reference)
        output_tags = _tags(output)
        lost += dict(reference_tags - output_tags)
        extra += dict(output_tags - reference_tags)
    illegal = {tag: lost[tag] for tag in sorted(lost) if tag in active}
    assert not illegal, (release, illegal)
    assert not extra, (release, extra)
```

- [ ] Add the file.
- [ ] Run: `uv run pytest tests/integration_tests/test_versioned_writer_loss.py -q --no-cov`. Expected: 2 failed, each listing `COMPU-CONST: 767`, `VT: 767`, `V: 345`, `COMPU-RATIONAL-COEFFS: 115`, `COMPU-NUMERATOR: 115`, `COMPU-DENOMINATOR: 115`. Takes about 10 s.

**Task 0.2 — Teach the generator to read the whole group. Verified: the two new tests fail against the shipped collector and pass with this one.**

File: `scripts/generate_version_writer_overrides.py`. Replace `load_group_definitions` (lines 99–110):

```python
@functools.lru_cache(maxsize=None)
def load_group_definitions(xsd_path: Path) -> Dict[str, List[str]]:
    """Map every XSD group name to the element names reachable through nested sequences, choices and group references, dropping removed members."""
    root = ET.parse(str(xsd_path)).getroot()
    groups: Dict[str, ET.Element] = {group.get("name", ""): group for group in root.iter(XSD_NS + "group") if group.get("name")}

    def collect(node: ET.Element, depth: int, seen: Set[str]) -> List[str]:
        names: List[str] = []
        if depth > 100:
            raise RuntimeError("XSD group nesting deeper than 100 levels")
        for child in node:
            if child.tag == XSD_NS + "element":
                if child.get("name"):
                    if not _is_removed(child):
                        names.append(child.get("name", ""))
                elif child.get("ref"):
                    # A group can reference a global element instead of declaring one.
                    names.append(child.get("ref", "").split(":")[-1])
            elif child.tag == XSD_NS + "group" and child.get("ref"):
                reference = child.get("ref", "").split(":")[-1]
                if reference in groups and reference not in seen:
                    names.extend(collect(groups[reference], depth + 1, seen | {reference}))
            elif child.tag in (XSD_NS + "sequence", XSD_NS + "choice", XSD_NS + "all"):
                names.extend(collect(child, depth + 1, seen))
        return list(dict.fromkeys(names))

    return {name: collect(group, 0, {name}) for name, group in groups.items()}
```

The `split(":")[-1]` matters: references are written `ref="AR:COMPU-SCALE-CONSTANT-CONTENTS"` while the group names have no prefix. The real schemas nest up to 20 levels (measured); the old 15-level cut-off silently truncated the member list, so the guard now raises.

- [ ] Replace the function.
- [ ] Count the `xsd:element ref` members in both release schemas. If either is non-zero, confirm that the collected name is the tag the writer emits; the synthetic test below covers the mechanism.
- [ ] Add to `tests/test_scripts/test_generate_version_writer_overrides.py` (import the generator as the existing tests in that module do):

```python
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
R23_11_XSD = REPO_ROOT / "autosar/R23-11/xsd/AUTOSAR_00052.xsd"
R4_3_1_XSD = REPO_ROOT / "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd"


def test_group_definitions_follow_choice_and_group_references():
    r23_11 = generator.load_group_definitions(R23_11_XSD)
    r4_3_1 = generator.load_group_definitions(R4_3_1_XSD)
    assert "COMPU-CONST" in r23_11["COMPU-SCALE"]
    assert "COMPU-RATIONAL-COEFFS" in r23_11["COMPU-SCALE"]
    assert "COMPU-CONST" in r4_3_1["COMPU-SCALE"]
    assert "SDX-REF" in r23_11["SDG"]
    assert "SDXF" in r23_11["SDG"]


def test_group_definitions_drop_removed_members():
    r23_11 = generator.load_group_definitions(R23_11_XSD)
    r4_3_1 = generator.load_group_definitions(R4_3_1_XSD)
    assert "UDS-DTC-NUMBER" not in r23_11["DIAGNOSTIC-EVENT-NEEDS"]
    assert "UDS-DTC-NUMBER" in r4_3_1["DIAGNOSTIC-EVENT-NEEDS"]
    assert "TRACEABLE-TABLE" in r23_11["TOPIC-CONTENT"]
    assert "TRACEABLE-TABLE" not in r4_3_1["TOPIC-CONTENT"]


def test_group_definitions_follow_element_references(tmp_path):
    xsd = tmp_path / "mini.xsd"
    xsd.write_text(
        '<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">'
        '<xs:element name="GLOBAL-MEMBER" type="xs:string"/>'
        '<xs:group name="PARENT"><xs:sequence>'
        '<xs:element name="OWN-MEMBER" type="xs:string"/>'
        '<xs:element ref="GLOBAL-MEMBER"/>'
        "</xs:sequence></xs:group></xs:schema>",
        encoding="utf-8",
    )
    assert generator.load_group_definitions(xsd)["PARENT"] == ["OWN-MEMBER", "GLOBAL-MEMBER"]
```

  These assertions were checked against the collector above. Expected before the change: all three tests fail.
- [ ] Run the tests. Expected: pass.

**Task 0.3 — Keep `TopicContent` and `Chapter` out of the generator until their base writers are fixed.**

With complete member lists the generator starts emitting overrides for two classes whose base writer wraps schema group members in an element the schema does not have: `TopicContent` (wraps `DOCUMENTATION-BLOCK`, F4) and `Chapter` (wraps the `CHAPTER-MODEL` group). Those overrides would drop the wrapper *and* everything inside it — data loss, not a fix.

- [ ] Add a set next to `CLASS_GROUP_OVERRIDES`:

```python
# Classes whose base writer does not follow the XSD group yet; the generator must
# leave them alone until the base is corrected (Tasks 2.4 and 2.4b).
DEFERRED_CLASSES: Set[str] = {"TopicContent", "Chapter"}
```

- [ ] In `compute_overrides`, after `class_name` is determined: `if class_name in DEFERRED_CLASSES: continue`.
- [ ] Task 2.4 and Task 2.4b remove the entries.

**Task 0.4 — Regenerate.**

- [ ] `uv run python scripts/generate_version_writer_overrides.py --write`
- [ ] Before accepting the diff, list every class whose member list was empty before this change and is non-empty now; audit each new override. Only `TopicContent` is expected (deferred in Task 0.3); anything else needs a fix or a `DEFERRED_CLASSES` entry with a linked task.
- [ ] Expected result, measured during the review: the R23-11 writer keeps an override for `CompuScale` that now ends with `self.writeCompuScaleContents(child_element, compu_scale)` and no longer overrides `setSdg`; the R4.3.1 writer changes in the same way; `Chapter` and `TopicContent` stay deferred, so no other override changes.
- [ ] The generator only adds imports, never removes them. Delete the imports that are no longer used in both version writers (`Sdg` and possibly `Optional` in `arxml_writer_r23_11.py`); `npm run lint` reports them as F401.
- [ ] Update the expectations in `tests/test_scripts/test_generate_version_writer_overrides.py` if they list the overridden classes.
- [ ] Correct the R23-11 writer's class docstring to say what the class does: "The base class implements the union of all releases. The generated overrides remove the members that R23-11 marks as removed."

**Task 0.5 — Verify.**

- [ ] `uv run pytest tests/integration_tests/test_versioned_writer_loss.py -q --no-cov`. Expected: 2 passed. (With the fix simulated, R4.3.1 drops nothing and R23-11 drops only `HANDLE-TERMINATION-AND-RESTART`, which R23-11 marks removed.)
- [ ] `uv run pytest tests/ -q --no-cov`. Expected: no failures. Compare against the baseline recorded before Phase 0; the total increases by the new gate tests.
- [ ] `uv run python scripts/generate_version_writer_overrides.py --check`, `npm run lint`, `npm run black-check`. Expected: clean.

**Task 0.6 — Make the integration harness use the release-aware factories. Verified: 32 of 32 pass in strict mode.**

File: `tests/integration_tests/test_roundtrip.py`.

- [ ] Add `from armodel.arxml_io import ARXMLParserFactory, ARXMLWriterFactory`.
- [ ] Line 322: `parser = ARXMLParser(options={"warning": True})` → `parser = ARXMLParserFactory.create_from_file(str(file_path))`
- [ ] Line 343: `writer = ARXMLWriter(options={"warning": True})` → `writer = ARXMLWriterFactory.create_for_document(original_doc)`
- [ ] Line 365: `new_parser = ARXMLParser(options={"warning": True})` → `new_parser = ARXMLParserFactory.create_from_file(str(temp_file))`
- [ ] Remove the `ARXMLParser` and `ARXMLWriter` imports if nothing else in the file uses them.
- [ ] Run `uv run pytest tests/integration_tests/ -q --no-cov`. Expected: all pass.

**Task 0.7 — Changelog.**

- [ ] Add an "Unreleased" section at the top of `docs/changelog.rst`:

```rst
Version 1.9.10 (Unreleased)
---------------------------

* Fixed the release-specific writers (``ARXMLWriterR4_3_1`` and
  ``ARXMLWriterR23_11``) dropping the computed contents of ``COMPU-SCALE`` and
  the ``SDX-REF``/``SDXF`` of ``SDG``; the override generator now reads schema
  members declared through ``xsd:choice`` and group references
* Added release-aware ``load()``/``save()`` facades and factories that select the
  reader and writer from the release declared in the file (PR #1052)
* ``AREnum`` values are validated in the model and the token maps are removed;
  ``AREnum.setValue`` raises ``ValueError`` for a value outside the enumeration
  (PR #1054)
* ``CalprmAxisCategoryEnum`` values are the XSD literals (``COM_AXIS``,
  ``FIX_AXIS``, ``RES_AXIS``, ``STD_AXIS``)
* The command-line tools select the writer by the document's release
```

  Rename the section to the real version when it is released.

**Task 0.8 — Warn when a populated removed member is discarded (after D9). Not executed.**

- [ ] In the generator, for each override, wrap each removed emission statement so that the generated code logs `self.logger.warning("%s is marked removed in %s; not written for <%s>", tag, release, short name)` when the value is not `None`. If this proves awkward in generated code, the alternative is a runtime check in `_validateDocument`: compare the element counts of base and release output and warn per difference. The second option costs a second write.
- [ ] Add a test: a model with `udsDtcNumber` set, written by the R23-11 writer, logs one warning.

**Phase 0 execution log (2026-12-06):** Tasks 0.1–0.8 are complete on branch `fix/release-writer-data-loss`.

- The real schemas nest groups up to 20 levels; the old 15-level cut-off silently truncated member lists. The collector now raises above 100.
- The complete member list also surfaced `Chapter`, whose base writer wraps the `CHAPTER-MODEL` group in an element neither schema declares; it is deferred with `TopicContent` (Task 2.4b).
- Regeneration removed the now-redundant `setSdg` overrides and restored `writeCompuScaleContents`; `SDG` now writes `SDX-REF`/`SDXF` in both releases.
- D9 = (a): generated overrides now log `%s is marked removed in %s; not written` when the discarded value is populated.
- Gates: full suite 26,764 passed; integration 49 passed; lint, Black and the generator `--check` are clean.

### Phase 1 — Quick fixes

Fixes F6 (partly), F15, F16, F17, F22, F29 (tracker only).

**Task 1.1 — Fix the documented quick-start and guard it. Verified: guard red today, idiom test green.**

- [ ] Replace every class-level call with the instance form. The canonical snippet:

```python
document = AUTOSAR.getInstance()
document.clear()
document.setARRelease("R23-11")
```

  Sites: `README.md:112-116, 167, 172, 192-194`; `AGENTS.md:34`; `CLAUDE.md:31, 447, 465, 486, 516`. `AUTOSAR.getInstance().clear()  # or AUTOSAR.new()` becomes `document.new()`.
- [ ] Create `tests/test_armodel/test_readme_quickstart.py`:

```python
"""Guard: the documented quick-start idiom runs, and the docs never show the class-level form."""

import re
from pathlib import Path

import pytest

from armodel.models import AUTOSAR

REPO_ROOT = Path(__file__).resolve().parents[2]

DOCUMENTED_FILES = ["README.md", "AGENTS.md", "CLAUDE.md"]

CLASS_LEVEL_CALL = re.compile(r"\bAUTOSAR\.(setARRelease|new|clear)\(")


def _fenced_code(text: str):
    inside = False
    for line in text.splitlines():
        if line.startswith("```"):
            inside = not inside
            continue
        if inside:
            yield line


def test_documented_quickstart_idiom_runs():
    document = AUTOSAR.getInstance()
    document.clear()
    try:
        document.setARRelease("R23-11")
        assert document.getARRelease() == "R23-11"
        document.new()
        assert document.getARRelease() is None
    finally:
        document.clear()


@pytest.mark.parametrize("name", DOCUMENTED_FILES)
def test_docs_do_not_call_instance_methods_on_the_class(name):
    lines = list(_fenced_code((REPO_ROOT / name).read_text(encoding="utf-8")))
    offenders = [line.strip() for line in lines if CLASS_LEVEL_CALL.search(line)]
    assert not offenders, offenders
```

  The guard looks at fenced code blocks only, which is what readers copy. It does not see the indented block at `README.md:167`; fix that line anyway.
- [ ] Run the file. Expected before the doc edits: 3 failed (`README.md` 2 offenders, `AGENTS.md` 2, `CLAUDE.md` 3) and 1 passed; after: 4 passed.

**Task 1.2 — Register the canonical R4.3.0 schema and add a release-table test. Verified: red today for the expected releases; green after the one-line registration.**

- [ ] In `src/armodel/validation/validator.py`, after the `autosar_4-3-0.xsd` entry:

```python
        "autosar_00043.xsd": os.path.join(SCHEMA_DIR, "R4.3", "AUTOSAR_4-3-0.xsd"),
```

- [ ] Create `tests/test_armodel/test_release_tables.py`:

```python
"""Gate: the release table, the writer's schema location and the validator registry agree."""

from typing import Set

from armodel.arxml_io import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSARDoc
from armodel.release import RELEASES, RELEASE_XSD_MAPPINGS
from armodel.validation.validator import ARXMLValidator

#: Releases whose schema is not bundled at all.
RELEASES_WITHOUT_BUNDLED_SCHEMA = frozenset({"4.1.0"})

#: Releases whose written documents the bundled validator cannot validate.
KNOWN_UNVALIDATED_RELEASES = frozenset({"3.2.3", "4.1.0"})


def _releases_without_validator(tmp_path) -> Set[str]:
    unvalidated = set()
    for release in RELEASES:
        document = AUTOSARDoc()
        document.setARRelease(release)
        target = tmp_path / ("%s.arxml" % release)
        ARXMLWriterFactory.create_for_document(document, options={"warning": True}).save(str(target), document)
        if ARXMLValidator.for_document(target.read_bytes()) is None:
            unvalidated.add(release)
    return unvalidated


def test_every_release_schema_is_registered():
    unregistered = {release for release, xsd in RELEASE_XSD_MAPPINGS.items() if xsd.lower() not in ARXMLValidator._SCHEMA_PATHS}
    assert unregistered == set(RELEASES_WITHOUT_BUNDLED_SCHEMA)


def test_written_documents_of_every_release_are_validated(tmp_path):
    assert _releases_without_validator(tmp_path) == set(KNOWN_UNVALIDATED_RELEASES)
```

  The two sets make the remaining gap visible and stop it from growing.
- [ ] Run the file. Expected before the registration: 2 failed (`4.3.0` in both sets). After: 2 passed.
- [ ] The two remaining releases are left open on purpose: 4.1.0 needs a schema that is not in the repository; 3.2.3 needs a decision on which namespace the writer should declare (the bundled schema says `http://autosar.org/3.2.3`, the writer says `http://autosar.org`). Check a known-good R3.2.3 file, then fix `release.py:55` and remove `3.2.3` from the set.
- [ ] Reduce the copies of the mapping: make the `xsd_to_version_mapping` fixture in `tests/integration_tests/conftest.py` derive from `RELEASE_XSD_MAPPINGS` (inverted), listing only the three extra R25-11 flavours explicitly.

**Task 1.3 — Stop stale build output from reaching a wheel.**

- [ ] Local only, not a repository change: `rm -rf build dist` in the checkout. Both directories are git-ignored and regenerated by every build.
- [ ] Create `tests/test_scripts/test_build_output.py`. Verified: it fails on this checkout today. The skip branch (no `build/` directory) was not executed; that is the state on CI.

```python
"""Guard: a local ``build/`` directory must not hold modules that no longer exist under ``src/``."""

from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
BUILD_LIB = REPO_ROOT / "build" / "lib" / "armodel"
SRC = REPO_ROOT / "src" / "armodel"


def test_build_lib_has_no_stale_modules():
    if not BUILD_LIB.is_dir():
        pytest.skip("no local build directory")
    stale = sorted(str(path.relative_to(BUILD_LIB)) for path in BUILD_LIB.rglob("*.py") if not (SRC / path.relative_to(BUILD_LIB)).exists())
    assert not stale, "%d stale files under build/lib; run `rm -rf build dist` before building" % len(stale)
```

  It is skipped on CI (no `build/` there) and fails on a checkout with stale output until the directory is removed.
- [ ] In `AGENTS.md`, under "Build": add "Run `rm -rf build dist` before `python -m build`; a stale `build/lib` is copied into the wheel."

**Task 1.4 — Bring the sync tracker up to date.**

- [ ] `uv run python scripts/regen_sync_todo.py --write`, then `--check`. Expected: exit 0.
- [ ] Commit the regenerated `SyncTodoIndex.md` and `sync-report.md`.

**Task 1.5 — Small documentation and config corrections.**

- [ ] `README.md:42`: `--coverage` → `--no-coverage`.
- [ ] `CLAUDE.md:234, 312` and `docs/development/coding_rules.md:315, 338, 377`: replace the `X | None` recommendation and examples with `Optional[X]`, matching the 3.8 floor.
- [ ] `CLAUDE.md:562`: Python versions 3.8–3.13.
- [ ] `package.json`: delete the `bswm-test` script.
- [ ] `.gitignore`: remove the duplicate `.worktrees/` line.
- [ ] Delete `docs/plan/review.md` and `docs/plan/todo.md` (two saved prompts).
- [ ] For the next release: `pyproject.toml` classifier `Development Status :: 5 - Production/Stable` and one `Programming Language :: Python :: 3.N` classifier per supported version.

### Phase 2 — Correctness

Fixes F2 (Task 0.8), F4, F5, F6 (remainder), F8, F9, F10, F11, F12, F13, F14, F20.

**Task 2.1 — Move the enum validation into the `value` setter. Verified: the whole recipe was run; 26,767 passed with it.**

This closes all three bypass paths in F10 and converts the 12 parser sites.

- [ ] Add to `TestAREnum` in `tests/test_armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/test_PrimitiveTypes.py` (the file already imports `pytest`):

```python
    def test_value_setter_rejects_value_outside_the_enumeration(self):
        enum_value = AREnum(["ALPHA", "BETA"]).setValue("ALPHA")
        with pytest.raises(ValueError):
            enum_value.value = "GAMMA"
        assert enum_value.getValue() == "ALPHA"

    def test_empty_string_is_not_an_enumeration_value(self):
        with pytest.raises(ValueError):
            AREnum(["ALPHA", "BETA"]).setValue("")
```

- [ ] Run the mirror test file. Expected: 2 failed.
- [ ] In `PrimitiveTypes.py`, replace the `setValue` override of `AREnum` (lines 304–322) with a validated property; `setValue` itself is inherited from `ARLiteral` and needs no override:

```python
    @property
    def value(self) -> str:
        """str: The enumeration value (empty string if unset)."""
        return ARLiteral.value.fget(self)

    @value.setter
    def value(self, val: str):
        """
        Sets the enumeration value; rejects values that are not part of the enumeration.

        Args:
            val: The value to set

        Raises:
            ValueError: If val is not one of the enumeration values
        """
        if not isinstance(val, str):
            raise ValueError("Unsupported Type <%s>" % type(val))
        if not self.validateEnumValue(val):
            raise ValueError("Invalid value <%s> for enumeration <%s>; expected one of %s" % (val, type(self).__name__, list(self.enumValues)))
        ARLiteral.value.fset(self, val)
```

  In the checklist above the class, add one row and keep the `setValue` row, since the method is still available through inheritance:
  `# [x] value                        [x] impl  [x] docstring  [x] test`
- [ ] Implement D12: strict mode raises on `<DTC-KIND/>`, warning mode logs and treats it as unset. Add a test for each mode and a changelog line. `setValue(None)` keeps the previous value; state that in the setter docstring.
- [ ] Run the whole suite. Expected: 4 failed, all `test_read_full` in `tests/test_armodel/parser/test_parser_tdevents_frame.py`, `…_frameethernet.py`, `…_ipdu.py`, `…_isignal.py`. These are the bypass sites.
- [ ] In `src/armodel/parser/arxml_parser.py`, replace each of the 12 five-line blocks of this shape

```python
        type_element = self.find(element, "TD-EVENT-TYPE")
        if type_element is not None and type_element.text is not None:
            enum = TDEventFrameTypeEnum()
            enum.value = type_element.text
            event.setTdEventType(enum)
```

  with one line:

```python
        event.setTdEventType(self.getChildElementOptionalEnumValue(element, "TD-EVENT-TYPE", TDEventFrameTypeEnum))
```

  The tag, the enum class and the setter name differ per site (lines 4616–4833; functions `readTDEventISignal`, `readTDEventIPdu`, `readTDEventFrame`, `readTDEventFrameEthernet`, `readTDEventVariableDataPrototype`, `readTDEventOperation`, `readTDEventModeDeclaration`, `readTDEventTrigger`, `readTDEventSwcInternalBehavior`, `readTDEventBswInternalBehavior`, `readTDEventBswModule`, `readTDEventBswModeDeclaration`). Confirm none is left: `grep -n "enum\.value = " src/armodel/parser/arxml_parser.py` prints nothing.
- [ ] In the four tests, replace the camelCase value in both the XML and the assertion: `frameQueuedForTransmission` → `FRAME-QUEUED-FOR-TRANSMISSION`, `frameEthernetQueuedForTransmission` → `FRAME-ETHERNET-QUEUED-FOR-TRANSMISSION`, `iPduReceivedByCom` → `I-PDU-RECEIVED-BY-COM`, `iSignalAvailableForRte` → `I-SIGNAL-AVAILABLE-FOR-RTE`.
- [ ] `npm run black` (the new one-liners exceed 200 columns and are wrapped), `npm run lint`.
- [ ] `uv run python .agents/skills/sync-autosar-class/audit_class.py AREnum`. Expected: the same 3 failures as before the change, no new one.
- [ ] Run the whole suite. Expected: all pass.
- [ ] `setEnumValues` has no caller outside the tests. Remove it and its test, and add a changelog line, or keep it and document that it is not supported — the maintainer's call.
- [ ] Rule 0031 in `.agents/skills/sync-autosar-class/rules.md`: say that validation lives in the `value` setter and that no code may assign `.value` on an enum directly.

**Task 2.2 — Replace the enum gate with a per-type, two-directional gate. Verified: 4 passed on today's code.**

- [ ] Replace the content of `tests/test_armodel/test_enum_xsd_gate.py` with:

```python
"""Gate: every AREnum class mirrors its release XSD enumeration type.

Each enum class is compared with the XSD ``*--SIMPLE`` simpleType of the same
name (case-insensitive, dashes and underscores removed) in both directions and
for both releases. Every known deviation is listed below; anything else fails.
"""

import importlib
import pkgutil
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Set, Tuple, Type

import pytest

from armodel.models import M2
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum

XS = "{http://www.w3.org/2001/XMLSchema}"
SIMPLE_SUFFIX = "--SIMPLE"
REMOVED_STATUS = 'atp.Status="removed"'

REPO_ROOT = Path(__file__).resolve().parents[2]

RELEASE_XSDS = {
    "R4.3.1": REPO_ROOT / "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd",
    "R23-11": REPO_ROOT / "autosar/R23-11/xsd/AUTOSAR_00052.xsd",
}

#: Enum classes that cannot be instantiated without arguments.
UNINSTANTIABLE_ENUMS = frozenset({"ConfigurationVariant"})

#: Enum classes whose XSD type exists in R23-11 only.
R23_11_ONLY_ENUMS = frozenset(
    {
        "ArrayImplPolicyEnum",
        "CryptoCertificateAlgorithmFamilyEnum",
        "CryptoCertificateFormatEnum",
        "CryptoKeySlotTypeEnum",
        "CryptoObjectTypeEnum",
        "CryptoServiceKeyGenerationEnum",
        "DataConsistencyPolicyEnum",
        "DataTransformationStatusForwardingEnum",
        "DdsDestinationOrderKindEnum",
        "DdsDurabilityKindEnum",
        "DdsDurabilityServiceHistoryKindEnum",
        "DdsHistoryKindEnum",
        "DdsLivenessKindEnum",
        "DdsOwnershipKindEnum",
        "DdsReliabilityKindEnum",
        "DiagnosticClearDtcNotificationEnum",
        "DiagnosticClearEventAllowedBehaviorEnum",
        "DiagnosticDenominatorConditionEnum",
        "DiagnosticEventCombinationBehaviorEnum",
        "DiagnosticEventCombinationReportingBehaviorEnum",
        "DiagnosticIumprKindEnum",
        "DiagnosticMonitorUpdateKindEnum",
        "DiagnosticResponseOnEventActionEnum",
        "DisplayPresentationEnum",
        "DltDefaultTraceStateEnum",
        "FirewallActionEnum",
        "FlowMeteringColorModeEnum",
        "GlobalTimeIcvSupportEnum",
        "GlobalTimeIcvVerificationEnum",
        "GlobalTimePortRoleEnum",
        "IEEE1722TpAafAes3DataTypeEnum",
        "IEEE1722TpAafFormatEnum",
        "IEEE1722TpAafNominalRateEnum",
        "IEEE1722TpAcfCanMessageTypeEnum",
        "IEEE1722TpCrfPullEnum",
        "IEEE1722TpCrfTypeEnum",
        "IEEE1722TpRvfColorSpaceEnum",
        "IEEE1722TpRvfFrameRateEnum",
        "IEEE1722TpRvfPixelDepthEnum",
        "IEEE1722TpRvfPixelFormatEnum",
        "IPsecDpdActionEnum",
        "IPsecHeaderTypeEnum",
        "IPsecIpProtocolEnum",
        "IPsecModeEnum",
        "IPsecPolicyEnum",
        "J1939NmAddressConfigurationCapabilityEnum",
        "LetDataExchangeParadigmEnum",
        "LogTraceDefaultLogLevelEnum",
        "MacSecCapabilityEnum",
        "MacSecConfidentialityOffsetEnum",
        "MacSecFailPermissiveModeEnum",
        "MacSecRoleEnum",
        "MirroringProtocolEnum",
        "OsTaskPreemptabilityEnum",
        "RteApiReturnValueProvisionEnum",
        "SecurityEventContextDataSourceEnum",
        "SecurityEventReportingModeEnum",
        "SendIndicationEnum",
        "ServiceDiagnosticRelevanceEnum",
        "ServiceVersionAcceptanceKindEnum",
        "SignalServiceTranslationControlEnum",
        "SwitchStreamFilterActionPortModificationEnum",
        "TcpRoleEnum",
        "TlsVersionEnum",
        "TransmissionModeDefinitionEnum",
        "VerificationStatusIndicationModeEnum",
    }
)

#: Model literals that are active in R23-11 and absent from the R4.3.1 type.
R23_11_ONLY_LITERALS = {
    "DataTypePolicyEnum": {"DDS-SERVICE", "DDS-SIGNAL"},
    "DiagnosticEventWindowTimeEnum": {"INFINITE-TIME-TO-RESPONSE", "POWER-WINDOW-TIME"},
    "DiagnosticRecordTriggerEnum": {"CUSTOM", "TEST-FAILED-THIS-OPERATION-CYCLE", "TEST-PASSED"},
    "EthernetPhysicalLayerTypeEnum": {"10BASE-T1S"},
    "ServiceProviderEnum": {"CRYPTO-KEY-MANAGEMENT", "ERROR-TRACER", "HARDWARE-TEST-MANAGER", "INTRUSION-DETECTION-SECURITY-MANAGEMENT", "J-1939-DCM", "V-2-X-FACILITIES", "V-2-X-MANAGEMENT"},
}

#: Model literals that are active in R4.3.1 and removed in R23-11.
R4_3_1_ONLY_LITERALS = {
    "DtcFormatTypeEnum": {"J-1939", "OBD", "UDS"},
    "DtcKindEnum": {"EMISSION-RELATED-DTC", "NON-EMMISSION-RELATED-DTC"},
}

#: Literals active in R4.3.1 that the model cannot represent.
KNOWN_MISSING_R4_3_1_LITERALS = {
    "DiagnosticEventWindowTimeEnum": {"EVENT-WINDOW-CURRENT-AND-FOLLOWING-CYCLE", "EVENT-WINDOW-CURRENT-CYCLE", "EVENT-WINDOW-INFINITE"},
    "DiagnosticMemoryEntryStorageTriggerEnum": {"PENDING"},
    "DiagnosticOperationCycleTypeEnum": {"POWER", "TIME"},
    "ServerArgumentImplPolicyEnum": {"USE-ARRAY-BASE-TYPE"},
    "SOMEIPMessageTypeEnum": {"ERROR"},
}

#: Model literals that are not active in either release; they need triage
#: against the spec tables (typo, renamed literal, or removed member).
UNTRIAGED_LITERALS = {
    "DataExchangePointKind": {"ALWAYS", "MASKED-NEW-DIFFERS-MASKED-OLD"},
    "DefaultValueApplicationStrategyEnum": {"BUILD", "CODEGENERATION"},
    "SeverityEnum": {"NO-SHOW-CONTENT", "SHOW-CONTENT"},
}


def _xsd_key(name: str) -> str:
    return re.sub("[-_]", "", name).upper()


def _release_enum_types(path: Path) -> Dict[str, Dict[str, bool]]:
    types: Dict[str, Dict[str, bool]] = {}
    for simple_type in ET.parse(str(path)).getroot().iter(XS + "simpleType"):
        name = simple_type.get("name") or ""
        if not name.endswith(SIMPLE_SUFFIX):
            continue
        literals: Dict[str, bool] = {}
        for item in simple_type.iter(XS + "enumeration"):
            removed = any(REMOVED_STATUS in (appinfo.text or "") for appinfo in item.iter(XS + "appinfo"))
            literals[item.get("value") or ""] = removed
        types[_xsd_key(name[: -len(SIMPLE_SUFFIX)])] = literals
    return types


def _enum_classes() -> List[Type[AREnum]]:
    for module_info in pkgutil.walk_packages(M2.__path__, M2.__name__ + "."):
        if not module_info.ispkg:
            importlib.import_module(module_info.name)
    classes: List[Type[AREnum]] = []

    def collect(cls: type) -> None:
        for subclass in cls.__subclasses__():
            if subclass not in classes:
                classes.append(subclass)
                collect(subclass)

    collect(AREnum)
    return classes


def _deviations(model: Set[str], literals: Dict[str, bool]) -> Tuple[Set[str], Set[str]]:
    """Return (model literals not active in the release, active release literals missing from the model)."""
    active = {value for value, removed in literals.items() if not removed}
    return model - active, active - model


@pytest.fixture(scope="module")
def release_types():
    return {release: _release_enum_types(path) for release, path in RELEASE_XSDS.items()}


@pytest.fixture(scope="module")
def enum_classes():
    return [cls for cls in _enum_classes() if cls.__name__ not in UNINSTANTIABLE_ENUMS]


def test_every_enum_class_has_an_r23_11_type(release_types, enum_classes):
    for cls in enum_classes:
        assert _xsd_key(cls.__name__) in release_types["R23-11"], cls.__name__


def test_r23_11_only_allowlist_is_exact(release_types, enum_classes):
    absent = {cls.__name__ for cls in enum_classes if _xsd_key(cls.__name__) not in release_types["R4.3.1"]}
    assert absent == set(R23_11_ONLY_ENUMS)


def test_enum_literals_match_each_release(release_types, enum_classes):
    for cls in enum_classes:
        name = cls.__name__
        model = set(cls().getEnumValues())
        for release in RELEASE_XSDS:
            literals = release_types[release].get(_xsd_key(name))
            if literals is None:
                continue
            not_active, missing = _deviations(model, literals)
            if release == "R4.3.1":
                not_active -= R23_11_ONLY_LITERALS.get(name, set())
                missing -= KNOWN_MISSING_R4_3_1_LITERALS.get(name, set())
            else:
                not_active -= R4_3_1_ONLY_LITERALS.get(name, set())
            not_active -= UNTRIAGED_LITERALS.get(name, set())
            assert not not_active, (release, name, "not active in the release", sorted(not_active))
            assert not missing, (release, name, "missing from the model", sorted(missing))


def test_literal_exceptions_are_real_deviations(release_types, enum_classes):
    raw = {}
    for cls in enum_classes:
        name = cls.__name__
        for release in RELEASE_XSDS:
            literals = release_types[release].get(_xsd_key(name))
            if literals is not None:
                raw[name, release] = _deviations(set(cls().getEnumValues()), literals)
    for name, literals in R23_11_ONLY_LITERALS.items():
        assert literals <= raw[name, "R4.3.1"][0], name
    for name, literals in R4_3_1_ONLY_LITERALS.items():
        assert literals <= raw[name, "R23-11"][0], name
    for name, literals in KNOWN_MISSING_R4_3_1_LITERALS.items():
        assert literals <= raw[name, "R4.3.1"][1], name
    for name, literals in UNTRIAGED_LITERALS.items():
        assert literals <= raw[name, "R4.3.1"][0] & raw[name, "R23-11"][0], name
```

  The four exception tables are complete: with them the gate reports no deviation. The final test makes a table entry fail as soon as its deviation is fixed, so exceptions cannot go stale. `setValue` rejection is covered by `TestAREnum` (Task 2.1); this file stays schema-only.
- [ ] Run the file. Expected: 4 passed.
- [ ] After D1 = (a): move the entries of `R4_3_1_ONLY_LITERALS` and `KNOWN_MISSING_R4_3_1_LITERALS` into the model classes and delete both tables. After D1 = (b): delete the model literals listed under `R23_11_ONLY_LITERALS`.
- [ ] Triage the three `UNTRIAGED_LITERALS` classes against their spec tables with the sync skill, then delete the table.

**Task 2.3 — Make the enum helpers behave like the literal helpers.**

- [ ] Move `getChildElementOptionalEnumValue` and the `_EnumT` type variable from `arxml_parser.py:4042` to `AbstractARXMLParser`, next to `getChildElementOptionalLiteral` (`abstract_arxml_parser.py:188`), and keep the timestamp:

```python
        enum_value.timestamp = literal.timestamp
        return enum_value
```

  (inserted after the `try`/`except` block).
- [ ] Replace the writer helper (`abstract_arxml_writer.py:250-253`) with a delegation:

```python
    def setChildElementOptionalEnumValue(self, element: ET.Element, key: str, value: Optional[ARLiteral]) -> ET.Element:
        return self.setChildElementOptionalLiteral(element, key, value)
```

- [ ] Add two tests: a `DIAGNOSTIC-EVENT-NEEDS` with `<UDS-DTC-NUMBER T="2024-01-01T00:00:00">…` read by `ARXMLParser` keeps `timestamp` on the parsed enum; an enum with `timestamp` set is written with the `T` attribute.
- [ ] Rule 0031: either helper is acceptable for an enum member; both keep the timestamp.

**Task 2.4 — Fix `TopicContent` (F4), through the sync skill.**

- [ ] Sync `TopicContent` against its R23-11 table: the documentation content is written directly under `TOPIC-CONTENT`, with no wrapper.
- [ ] Add a round-trip test with a `TOPIC-CONTENT` that carries a paragraph and a table, validated against the XSD.
- [ ] Remove `TopicContent` from `DEFERRED_CLASSES`, regenerate, and confirm the generated override drops only `TRACEABLE-TABLE` from the R4.3.1 writer.

**Task 2.4b — Fix the `Chapter` wrapper (found while auditing Task 0.4).**

- [ ] `writeChapter` calls `writeChapterModel`, which emits a `<CHAPTER-MODEL>` element. Neither schema declares that element: the `CHAPTER` group references the `CHAPTER-MODEL` *group*, whose members (`CHAPTER-CONTENT`, `TOPIC-OR-MSR-QUERY`, `CHAPTER-OR-MSR-QUERY`) are inlined directly under the chapter. Write those members directly under the chapter element.
- [ ] Round-trip a chapter carrying all three kinds of content, validated against both XSDs.
- [ ] Remove `Chapter` from `DEFERRED_CLASSES`, regenerate, and confirm the generated override disappears.

**Task 2.5 — Fix the `CompuScale` display-text tag (F5).**

- [ ] Parser and writer use `A2L-DISPLAY-TEXT` (`arxml_parser.py:9827`, `arxml_writer.py:4948`). Replace it with `A-2-L-DISPLAY-TEXT` in both. Regenerate; the R4.3.1 writer then drops the member automatically, because R4.3.1 does not have it.
- [ ] Round-trip test for R23-11, and a read test asserting the member stays `None` for an R4.3.1 document.

**Task 2.6 — Validation hardening.**

- [ ] In `validator.py`, create the parser in one place with explicit options and use it at lines 85 and 129:

```python
    @staticmethod
    def _new_parser(xsd_path: str) -> etree.XMLParser:
        parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
        parser.resolvers.add(_AUTOSARResolver(os.path.dirname(os.path.realpath(xsd_path)), fallback_dir=SCHEMA_DIR))
        return parser
```

- [ ] Add a test that writes its own entity definition pointing at a file created under `tmp_path` (portable) and asserts the file contents never appear in the output or error messages. This passes on lxml 6.1.2; it is a guard against older or future defaults.
- [ ] After D8 = (b): in `arxml_parser.py:22133` and `arxml_writer.py:22448`, when `for_document` returns `None` because the document namespace differs from the schema's target namespace, raise in strict mode. Expose the reason from `for_document` (for example a second method `schema_namespace_mismatch(data)`), keep the warning for an unknown schema name.

**Task 2.7 — Burn down the 27 known writer defects.**

- [ ] Delete the stale `ApiPrincipleEnum` row in `docs/plan/xsd-validation-known-writer-defects.md` (the literal is already `COMMON`, `InternalBehavior.py:560`).
- [ ] One PR per cause, in this order: C1 (PIV-VP, 7 tests), C4 (4), C2 (2), C3 (1), then the 5 individual rows. For each: remove `validate=False` from the row's test, run it, fix the writer until the test passes with validation on, delete the row.

**Task 2.8 — Remove the shared mutable class default (after D5).**

- [ ] Follow `docs/plan/known-issue-shared-mutable-class-default.md`: remove the class-level `validBindingTimes: List[FullBindingTimeEnum] = []` from `AbstractVariationRestriction` (`SpecialData.py:221`) and set `self.validBindingTimes = []` in the constructors that need it.
- [ ] Test: two instances do not share the list.
- [ ] Update the known-issue document to "fixed".

**Task 2.9 — Type `HANDLE-TERMINATION-AND-RESTART` (after D1 = (a)).**

- [ ] First extend the Task 2.2 gate: add `R4_3_1_ONLY_ENUMS = frozenset({"HandleTerminationAndRestartEnum"})` and skip those classes for R23-11 in `test_every_enum_class_has_an_r23_11_type` and `test_enum_literals_match_each_release`. Run the gate; it must still pass.
- [ ] Create `HandleTerminationAndRestartEnum` with `CAN-BE-TERMINATED`, `CAN-BE-TERMINATED-AND-RESTARTED`, `NO-SUPPORT` through the sync skill, retype `SwcInternalBehavior.handleTerminationAndRestart`, switch its reader and writer call sites to the enum helper.
- [ ] Run the gate again; it must pass with the new class skipped for R23-11.

**Task 2.10 — Bring the `AREnum` checklist to the current format (F14).**

- [ ] `uv run python .agents/skills/sync-autosar-class/audit_class.py AREnum` fails 3 checks because the checklist above the class uses the old layout and has no `# Spec:` line. Reformat it with the sync skill so the audit passes; add the `value` row from Task 2.1 at the same time.
- [ ] The `setValue` rejection test lives only in `TestAREnum` (Task 2.1); the gate file has no duplicate to move.

### Phase 3 — Test gaps

Fixes F18, F19, F29 (audit part).

**Task 3.1 — Run every R4 fixture as R4.3.1 and as R23-11.**

- [ ] In `test_roundtrip.py`, move the two normalisers defined inside the test method (`normalize_xml_entities`, `normalize_xml_declaration_and_root`) to module level so another module can use them.
- [ ] Create `tests/integration_tests/test_release_variants.py` that, for each release in (R4.3.1, R23-11) and each R4-namespace fixture, writes the relabelled copy to `tmp_path` (reuse `_relabelled` and `_r4_fixtures` from Task 0.1 by moving them into `conftest.py`), then runs the same five steps as the round-trip harness through the factories, including the model comparison and the text comparison. Logic run during the review: after Phase 0 all 31 pass per release; before it, the three fixtures with computed scales fail the model comparison.
- [ ] Mark it `integration` and `slow`.

**Task 3.2 — Tests for the nine untested command-line tools.**

- [ ] One test module per tool under `tests/test_armodel/cli/`, covering: argument parsing, the exit code on success and on a bad input, and the content of the output file. Use `tmp_path` for every output. Do not assert on log file locations; Task 5.3 changes them. Tools: `arxml-dump`, `connector2xlsx`, `connector-update`, `armodel-component`, `armodel-system-signal`, `armodel-memory-section`, `armodel-file-list`, `armodel-uuid-checker`, `format-xml`.

**Task 3.3 — Test hygiene.**

- [ ] Replace `tempfile.mktemp` (384 uses) with pytest's `tmp_path`; mechanical, one directory at a time.
- [ ] Fix the unclosed-file warnings (`with open(...)`) in the tests named in the warnings summary.
- [ ] Remove `ignore::DeprecationWarning` from `pytest.ini` and add targeted ignores only if something third-party turns up.

**Task 3.4 — Triage the member-spec audit.**

- [ ] `docs/plan/member-spec-audit.md`: decide MISSING (6) and EXTRA (3) first, they are model-versus-spec mismatches; then TYPE (8) and SHAPE (16). ACCESSOR (108) and NAME (21) are naming conventions and can be settled by one rule each.

### Phase 4 — CI and packaging

Fixes F7, F21, F25, F26.

**Task 4.1 — Enforce Black in CI. Prerequisite: Task 4.2 (pin Black first).**

- [ ] Add a step `black --check src tests scripts` to `python-package.yml` in one matrix job. The tree is Black-clean today, so this is green from the start.

**Task 4.2 — Pin the tool chain (after D6). Run before Task 4.1.**

- [ ] Stop ignoring `uv.lock`; commit it.
- [ ] Replace the `pip install` steps with `uv sync --extra pytest --extra lint` and `uv run pytest` / `uv run ty check src/armodel`. One lock for local and CI.

**Task 4.3 — Workflow hygiene.**

- [ ] `actions/setup-python@v3` → `@v5` in both jobs.
- [ ] Top-level `permissions: contents: read`; `concurrency` with `cancel-in-progress: true` for pull requests.
- [ ] Add `"3.14"` to the matrix (verified green locally).
- [ ] Upload `coverage.xml` as an artifact.
- [ ] One extra job on `macos-latest` with a single Python version; the maintainer develops on macOS.

**Task 4.4 — Register or drop the 23 unregistered schemas (after D3).**

- [ ] For each directory without a registered file (`R2.0`, `R2.1`, `R2.1.19`, `R2.1.20`, `R3.0.0`–`R3.0.7`, `R3.1`–`R3.1.5`, `R3.2`, `R3.2.1`, `R3.2.2`, `R4.1`, `R4.2`): either add a release to `RELEASE_XSD_MAPPINGS` and register the file, or delete the directory. `R4.1` and `R4.2` hold duplicates of files already bundled under other names.
- [ ] `tests/test_armodel/validation/test_bundled_schemas.py` already requires byte equality with `autosar/<release>/xsd/`; delete both copies or keep both.

**Task 4.5 — Limit what the wheel ships (after D3).**

- [ ] Change `[tool.setuptools.package-data]` in `pyproject.toml` from `schemas/*/*.xsd` to an explicit list of the chosen files.
- [ ] Add a test that expands the explicit package-data list, sums the file sizes, and asserts the total is below the limit you set (for example 100 MB), so growth is a decision.
- [ ] Update `src/armodel/validation/schemas/README.md`.

**Task 4.6 — Metadata.**

- [ ] Covered by Task 1.5 (classifiers). Add `py3.8`–`py3.14` classifiers when 4.3 lands.

### Phase 5 — Command-line tools and logging

Fixes F27, F28 (CLI part).

**Task 5.1 — One logging helper.**

- [ ] Add `src/armodel/lib/cli_logging.py` with `setup_logging(log_file: Optional[str] = None, verbose: bool = False)`: configures the logger named `armodel` (not the root logger), a console handler with colour, and a file handler without colour.
- [ ] Use it in all 12 tools in place of the copied block (9 modules).
- [ ] Library modules: `logging.getLogger()` → `logging.getLogger(__name__)` in the 9 non-CLI modules listed in F27.

**Task 5.2 — No colour codes in library messages.**

- [ ] Remove `Fore.*` from `parser/abstract_arxml_parser.py` (2), `parser/file_parser.py` (1), `writer/abstract_arxml_writer.py` (2); colour belongs to the console handler's formatter. Call `colorama.init()` only in the CLI helper.
- [ ] Test: the log file written by `arxml-format` on an invalid file contains no `\x1b`.

**Task 5.3 — Log file location (after D11).**

- [ ] Add `--log-file` to the tools that currently write into the current directory; write a file only when it is given. Changelog entry, because behaviour changes.

**Task 5.4 — Small cleanups.**

- [ ] `raise` instead of `raise e` (6 modules); rename the parameters that shadow built-ins (3); decide on `argparse` for `arxml-dump`.
- [ ] Mutable default arguments: `lib/system_signal.py:35`, `lib/sw_component.py:29` → `option=None`.
- [ ] `xml.etree.cElementTree` → `xml.etree.ElementTree` in the 3 writer modules; the bare `except:` at `PrimitiveTypes.py:199` → `except (TypeError, ValueError):` with the exceptions that can actually occur.

### Phase 6 — Decision-gated

Fixes F23, F29 (stamp wave) and the remaining part of F24.

**Task 6.1 — Specification corpus (after D4).** Move new specification material out of git; settle F24; do not rewrite history.

**Task 6.2 — Python floor (after D2).** If raised: run the existing `docs/plan/rule-0003-unquote-annotations.md` plan, switch `target-version`, drop the 3.8/3.9 classifiers.

**Task 6.3 — Stamp wave (after D10).** One PR per sync-todo group, starting with the 64 `Done*` rows.

## 6. Not recommended

- **Splitting `ARXMLParser` or `ARXMLWriter`.** They are large (1,951 and 1,940 methods; 129 functions above complexity 10) but well tested (92.9 % and 89.4 %) and fast. A split would touch thousands of call sites for no measurable gain.
- **A dispatch registry for speed.** Dispatch is about 5 % of save time.
- **Making `setARRelease` a classmethod.** See D7.
- **Rewriting git history to shrink `.git`.** It breaks every clone and fork; shallow CI checkouts already avoid the cost.
- **Re-introducing token maps for enums.** The model-level validation with the gate in Task 2.2 is stricter.
- **Deleting schemas from `src/` without deleting `autosar/`.** The byte-equality test forbids it; change both together.

## 7. Definition of done

- Every task checkbox in Phases 0–5 is complete, or explicitly deferred with a linked decision.
- `uv run pytest tests/` passes on 3.8 through 3.14.
- `test_versioned_writer_loss.py` and `test_release_variants.py` are green: the release writers drop nothing that their release allows.
- `test_release_tables.py` names no release except those the repository has consciously decided not to validate.
- The README quick-start runs as written, and a test fails if the docs drift back.
- The enum gate is two-directional per release and carries no stale exception (Task 2.2).
- F2, F5, F10–F14, F26 and F27 each have a merged change or a recorded decision.
- `npm run lint`, `npm run black-check` and `generate_version_writer_overrides.py --check` are clean.
- The wheel built from `main` is within the size limit set in Task 4.5, and `git status` is clean after a build.

## 8. Corrections to earlier statements from this review

- I first wrote that two enum-typed writer tags were still untyped. Only one is: `HANDLE-TERMINATION-AND-RESTART`. `DATA-ID-MODE` is a positive integer in the schema.
- I first wrote that `release.py` used the wrong file name for R4.3.0. It does not: `AUTOSAR_00043.xsd` is the repository's deliberate name. The defect is the missing registry entry.
- I first wrote that removing the empty-string tolerance would change nothing in the suite. That was wrong. The experiment patched `setValue` instead of the `value` setter and missed the 12 parser sites and 4 tests in F10.
- In the review of PR #1052 I diagnosed the `CommunicationController` override as base-class drift, then corrected it to a generator mapping error and fixed that one class. The general cause in F1 was found only in this review.
- During this review I wrote a wrong first version of the complete member list (it ignored the `AR:` prefix on group references) and concluded there were no unintended drops. The version in Task 0.2 is the corrected one.
