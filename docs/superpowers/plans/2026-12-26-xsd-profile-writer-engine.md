# XSD-Profile Writer Engine Implementation Plan

> **For agentic workers:** PRs per phase, TDD per task, run `python scripts/run_tests.py` and `npm run lint` (includes `ty`) before every commit.

**Status (2026-12-26): plan only.** Nothing below is implemented. Do not start until the user lifts the hold (暂不落地).
The user asked for a simple plan: code is specified by rule tables plus a verified throwaway prototype
(`/tmp/pya_engine_proto/`, not committed, ephemeral) instead of full listings.

## Goal

Replace the hand-written per-class `writeXxx` bodies (a flat 4.x layout would need at least 12,055 of them) with **one write engine** driven by a
**profile read from each release's own XSD**. The release classes stay as a **thin inheritance chain** that carries only
the release identity and registered hand-written exceptions. The `sync-autosar-class` skill and a validation matrix
replace the "writer method exists" checks of today.

**Non-goals:** parser changes; model changes; byte-identical output to today's writer (structure-identical XML that
validates against the release XSD is the contract).

## Architecture

```
document ──> ProfileARXMLWriter(RELEASE) ──> WriterEngine(profile, handlers) ──> ElementTree ──> ARXMLValidator.for_release()
                                                   │                    └── @hand_written exceptions (thin chain)
                                                   ├── profile.py  <- release XSD (parsed once per process)
                                                   └── binding.py <- XSD tag -> model attribute
```

**Tech stack:** Python 3.8 typing only, stdlib `xml.etree`, the existing lxml validator, pytest.

## Decisions

| # | Decision | Status |
|---|----------|--------|
| 1 | Engine + profile parsed in-process from the bundled XSD (R23-11 XSD parses in 0.33 s, cached per process). No generated code, no checked-in JSON. | proposed, not confirmed by the user |
| 2 | Model attribute not declared at all in the target release -> raise `UndeclaredMemberError`. | proposed, not confirmed |
| 3 | `obsolete` member -> write + warning (deduped per save); `removed` member or class -> skip (never emitted, no raise, no warning). | user ruling ("obsoleted warning, removed skip" — revised 2026-12-27) |
| 4 | Two chains (4.x, legacy 2.x/3.x) that do not cross 3.2.3 -> 4.0.3 (different namespace and root content model). Only exceptions are inherited. | user ruling (both chains) |
| 5 | Releases without a bundled XSD (`2.1.18`, `4.1.0`) get no writer class; the factory falls back with a warning (`2.1.18 -> 2.0`, `4.1.0 -> 4.0.3`). | fallback targets are my proposal |
| 6 | A hand-written `writeXxx` exists only as a registered exception (`@hand_written("reason")`) in the earliest release whose XSD needs it. | design |
| 7 | XSD wrappers and names are authoritative, typos included (`BLUEPRINT-POLICYS`, `EVENT-MULTICAST-ADDRESSS`). | design |
| 8 | `X` and `X-REF-CONDITIONAL` share one meta name: the `-REF-CONDITIONAL` type is a ref carrier (wrapper -> carrier -> `X-REF`) and never binds a model class. | measured (47 in R23-11) |

## Evidence (measured 2026-12-26)

| Fact | Value |
|------|-------|
| Prototype on the 32 integration files (3.2.3 … R21-11) | 29/32 written with 0 XSD errors; the 3 failures are the documentation chapter model (`ARList`), a hand-written family |
| Prototype vs current writer on the same corpus | 176 elements missing in the prototype output (46 parent/child pairs, all binding gaps such as `SW-COMPONENT-PROTOTYPE/TYPE-TREF`, `R-PORT-PROTOTYPE/REQUIRED-INTERFACE-TREF`), 5 text diffs (`DISPLAY-NAME`), 0 extra, 0 order diffs |
| Binding by naming convention | 92.0% of 13,268 (class, member) pairs in R23-11; one alias needed so far (`ModeDeclarationGroup.MODE-DECLARATIONS -> getModeDeclarations`) |
| R23-11 profile | 1,929 classes (1,674 valid / 160 candidate / 41 draft / 10 obsolete / 44 removed), 1,347 value types, 1,882 distinct meta names |
| Bundled XSDs | 44 directories; byte-identical copies: R2.1≡R2.1.20, R3.0.0≡R3.0.7, R3.1.5≡R3.1, R3.2.3≡R3.2, R4.1.3≡R4.1, R4.2.2≡R4.2 |
| Validator registry | keyed by lower-cased file name, and every release before 3.2.3 names `AUTOSAR.xsd`, so all 2.x/3.x documents are validated against the 3.2.3 XSD |

## Target design

### Profile (`src/armodel/writer/profile.py`)

`Profile(release, schema, schema_sha256, namespace, root_tag, classes, value_types, by_meta)` with
`ClassDef(tag, meta, status, abstract, members, attributes)`, `Member(tag, meta, kind, status, min_occurs, max_occurs, type_tag, alternatives)`,
`Alternative(tag, type_tag, shape)`, `Attribute(tag, meta, status, required, fixed)`, `ValueType(attributes, literals)`.
`load_profile(release)` caches per process and raises `KeyError` for releases without an XSD.

Member kinds, decided purely by the XSD shape:

| XSD shape of the member | kind | engine writes |
|-------------------------|------|---------------|
| simpleType, `xsd:` built-in, primitive complexType, simpleContent complexType, `*-VALUE-VARIATION-POINT`, mixed type whose meta name ends `ValueVariationPoint` | text (enum when the type name ends `-ENUM`) | `<TAG>text</TAG>` plus the value type's own attributes (e.g. `INTERVAL-TYPE`) |
| inline `complexType/simpleContent/extension base="AR:REF"` | ref | `<TAG DEST="…" BASE="…">path` |
| multilanguage complexType | multilanguage | container + `L-4`/`L-2`/`L-10` items |
| inline complexType with a compositor | wrapper | alternatives, each with shape value / ref / class |
| other named complexType | child | nested object element(s) |
| member typed by a removed class | removed | skip when a value is set (never emitted) |

Status: own `atp.Status`; an unmarked member of an obsolete class is obsolete; a removed class or group makes its members removed.

### Binding (`src/armodel/writer/binding.py`)

Attributes are the binding target (of 21,765 getter/attribute pairs exactly one getter diverges from its attribute).
First match wins: alias `(model class, XSD tag)` along the model MRO -> naming convention (`SHORT-NAME -> shortName`,
later all-upper tokens kept, `TREF/TREFS/IREF/IREFS/REF/REFS -> Ref/Refs/IRef/IRefs/Ref/Refs`) -> convention without the
token map (`TYPE-TREF -> typeTRef`, the model mixes both) -> appinfo meta member name -> `+s` -> `+Refs` -> `+List`.
Infrastructure attributes (`parent`, `checksum`, `timestamp`, `uuid`, `referrableElements`, `referrableElementMappings`,
`atpFeatures`) are excluded from element binding; `ALIASES` starts with `("ARObject", "S") -> "checksum"`, `("ARObject", "T") -> "timestamp"`.

### Engine (`src/armodel/writer/engine.py`)

`WriterEngine(profile, handlers)`: `write_object(parent, obj, tag)` picks the class definition by the object's model MRO,
writes attributes (fixed values verbatim; a required unset `xml:space` becomes `preserve`), then members in XSD order,
then the reverse check for undeclared attributes. `write_alternative` handles value shapes, ref shapes, class shapes via
the MRO, the single-class fallback (`RModeInAtomicSwcInstanceRef` under `MODE-IREF` in 4.0.3) and ref carriers (decision 8).
Errors derive from `ValueError`: `UnknownClassError`, `UndeclaredMemberError`.

### Thin chain

`ProfileARXMLWriter(AbstractARXMLWriter)` with `RELEASE`, `save()`, `_validateDocument()`.
4.x: `ARXMLWriterR4_0_3 → 4.1.1 → 4.1.2 → 4.1.3 → 4.2.1 → 4.2.2 → 4.3.0 → 4.3.1 → 4.4.0 → R19-03 → R19-11 → R20-11 → R21-11 → R22-11 → R23-11 → R24-11 → R25-11 → R26-11`.
Legacy: `ARXMLWriterR2_0 → 2_1_20 → 3_0_0 … 3_0_7 → 3_1_1 … 3_1_5 → 3_2_1 → 3_2_2 → 3_2_3`.
Deleted: `ARXMLWriter`, `BaseARXMLWriterR4x`, `BaseARXMLWriterLegacy`, `ARXMLWriterR4_1_0`, `ARXMLWriterR2_1_18`.

## File structure

```
src/armodel/writer/profile.py                      profile reader + cache
src/armodel/writer/binding.py                      tag -> attribute binding, ALIASES
src/armodel/writer/engine.py                       WriterEngine + errors + hand_written
src/armodel/writer/base/profile_arxml_writer.py    ProfileARXMLWriter
src/armodel/writer/base/writer_helpers.py          helper closure still needed by exceptions
src/armodel/writer/r4x/arxml_writer_r*.py          thin chain (one class per release)
src/armodel/writer/legacy/arxml_writer_r*.py       thin chain
src/armodel/validation/validator.py                for_release, xsd_path_for_release, fragments.py
src/armodel/release.py                             RELEASE_XSD_DIRECTORIES, RELEASES_WITHOUT_XSD
src/armodel/factory.py                             FALLBACK_RELEASES
tests/test_armodel/writer/engine/                  profile, binding, engine, policy tests
tests/test_armodel/writer/matrix/                  validation matrix + fixture builder
scripts/rewrite_writer_tests.py                    one-shot codemod, deleted after use
.agents/skills/sync-autosar-class/{rules.md,SKILL.md,audit_class.py,evals/evals.json}
```

## Phase A - profile

### A1: Release table
**Files:** `src/armodel/release.py`, `src/armodel/validation/validator.py`, `tests/test_armodel/test_release.py`
- Add `RELEASE_XSD_DIRECTORIES` (release -> schema directory, e.g. `"4.3.0": "R4.3"`, `"3.2.3": "R3.2.3"`), `RELEASES_WITHOUT_XSD = ("2.1.18", "4.1.0")`.
- Fix the file names in `RELEASE_XSD_MAPPINGS` to the names on disk (`autosar.xsd` for 2.0, 2.1.20, 3.1.1-3.1.4; `AUTOSAR_00054.xsd` instead of `_COMPACT` for R25-11).
- Add `ARXMLValidator.xsd_path_for_release(release)` (path or `None`) and `ARXMLValidator.for_release(release)` (validator or `None`).
- Tests: every release with an XSD resolves to an existing file; `2.1.18` and `4.1.0` resolve to `None`; no file name maps to two releases with different content unless the files are byte-identical.

**Run:** `uv run pytest tests/test_armodel/test_release.py`

### A2: Profile reader
**Files:** `src/armodel/writer/profile.py`, `tests/test_armodel/writer/engine/test_profile.py`
- Port the prototype reader (`/tmp/pya_engine_proto/final/profile.py`): `_Schema` (index of groups, complexTypes, simpleTypes, attributeGroups, status, primitives), `is_value_type`, `member`, `members`, `attributes`, `alternatives`, `read_profile`, `load_profile`.
- Raise `ValueError` when two non-carrier classes share a meta name or when the root type is not a class.
- Tests: R23-11 gives 1,929 classes / 1,347 value types / 1,882 meta names; `IMPLEMENTATION-DATA-TYPE` starts `SHORT-NAME, SHORT-NAME-FRAGMENTS, LONG-NAME, DESC`; `SHORT-NAME-PATTERN` is removed; `APPLICATION-ENDPOINT` (not the carrier) owns the meta name; R3.2.3 root namespace is `http://autosar.org/3.2.3`; `load_profile("4.1.0")` raises `KeyError`; two calls return the same object; every bundled XSD parses.

**Run:** `uv run pytest tests/test_armodel/writer/engine/test_profile.py`

## Phase B - engine (off by default)

### B1: Binding
**Files:** `src/armodel/writer/binding.py`, `tests/test_armodel/writer/engine/test_binding.py`
- `attribute_name_for_tag`, `direct_attribute_name_for_tag`, `candidates`, `resolve_attribute(obj, tag, meta, allow_infra, aliases)` returning the bound attribute name and value or `MISSING`; `ALIASES` from the target design.
- Tests: the convention table above; a `get`-prefixed alias calls the getter; infrastructure attributes are never bound for elements; a binding census test over R23-11 and R26-11 reports the share bound by each rule and fails when a pair that bound yesterday stops binding (ratchet list `KNOWN_UNBOUND`: in R23-11 463 pairs are naming irregularities and 521 pairs have no model attribute at all - the model-sync backlog).

**Run:** `uv run pytest tests/test_armodel/writer/engine/test_binding.py`

### B2: Engine
**Files:** `src/armodel/writer/engine.py`, `tests/test_armodel/writer/engine/test_engine.py`
- Port the prototype engine; strategies per the kind table; `hand_written(reason)` decorator and `handlers` keyed by model class name.
- Tests (each through `write_object` into a real `Element`): text, enum, ref, child list, wrapper with value/ref/class alternatives, multilanguage, value-type attributes, fixed attributes, `xml:space` default, ref carrier (`ConsumedEventGroup.eventMulticastAddressRefs` -> `EVENT-MULTICAST-ADDRESSS/APPLICATION-ENDPOINT-REF-CONDITIONAL/APPLICATION-ENDPOINT-REF`).

**Run:** `uv run pytest tests/test_armodel/writer/engine/test_engine.py`

### B3: Policy
**File:** `tests/test_armodel/writer/engine/test_policy.py`
- `removed` member with a value -> skipped silently (never emitted, no error, no warning, also with `{"warning": True}`); empty -> written nothing, no error.
- `obsolete` member with a value -> written, one warning per (class, tag) per save.
- attribute that no rule binds and that is not infrastructure -> `UndeclaredMemberError`; empty attributes are ignored.
- object of a class the release does not declare -> `UnknownClassError`.
- `candidate` / `draft` members are written without a warning.

### B4: Profile writer
**Files:** `src/armodel/writer/base/profile_arxml_writer.py`, `tests/test_armodel/writer/engine/test_profile_writer.py`
- `save()` builds the root (`xmlns` = profile namespace, `xsi:schemaLocation` from `AUTOSARRelease.schema_location_for_release`), writes the document with the engine, validates with `ARXMLValidator.for_release(self.RELEASE)`, then `saveToFile`.
- Legacy: root children `ADMIN-DATA`, `TOP-LEVEL-PACKAGES` (alias `("AUTOSAR", "TOP-LEVEL-PACKAGES") -> "arPackages"`).
- Tests: a hand-built R23-11 document and a 3.2.3 document save with 0 validation errors; `options={"validate": False}` skips validation.

### B5: Oracle harness
**Files:** `tests/test_armodel/writer/engine/conftest.py`, `tests/test_armodel/writer/engine/test_oracle_corpus.py`
- With `ARMODEL_WRITER_ENGINE=1` the fixture monkeypatches `save` of the old release classes to the profile writer, so the existing integration round-trips run on the engine before the cutover.
- Oracle test: parse each file of `tests/integration_tests/test_files/`, write with both writers, compare canonical element paths: missing, extra and order differences must be zero or listed in `KNOWN_DIFFS` with a reason.
- **Gate for Phase D:** 32/32 files valid, `KNOWN_DIFFS` empty or accepted by the user.

**Run:** `ARMODEL_WRITER_ENGINE=1 uv run pytest tests/integration_tests tests/test_armodel/writer/engine`

## Phase C - validation

### C1: Fragment validation
**Files:** `src/armodel/validation/fragments.py`, `tests/test_armodel/validation/test_fragments.py`
- `validate_fragment(release, class_tag, element)` wraps the element as `<SAMPLE>` and validates it against a wrapper schema: `targetNamespace` = the release namespace, `<xsd:include schemaLocation="<release XSD>"/>`, `<xsd:element name="SAMPLE" type="AR:<class_tag>"/>`. One compiled wrapper per (release, class), cached.
- Tests: a valid `IMPLEMENTATION-DATA-TYPE` fragment passes; one with a missing mandatory child fails; a child in the wrong order fails.

### C2: Validation matrix
**Files:** `tests/test_armodel/writer/matrix/fixture_builder.py`, `test_matrix.py`, `unbuildable.yaml`
- For every release and every concrete XSD class that has a model class: build a minimal instance (required members filled by type: text -> literal of the value type, ref -> `RefType`, child -> instance of the model class, wrapper -> first alternative), `write_object`, `validate_fragment` -> 0 errors.
- Classes the builder cannot build are listed in `unbuildable.yaml` with a reason (`no model class`, `hand-written family`, `builder limitation`); the test fails when a class is buildable but still listed, so the list only shrinks.
- Marked `matrix`; CI runs R4.0.3, R4.3.1, R23-11 and R3.2.3, the full matrix runs under `slow`.
- Output on failure: release, class, member tag, rule that bound it, validator message - this is the report the skill consumes.

**Run:** `uv run pytest tests/test_armodel/writer/matrix -m matrix`

### C3: Release wiring
**File:** `tests/test_armodel/writer/engine/test_release_wiring.py`
- For each release with an XSD: `ARXMLWriterFactory.create(release).save()` of a package document validates with `ARXMLValidator.for_release(release)`.
- `create("4.1.0")` and `create("2.1.18")` log the fallback warning and return the fallback release's writer; the fallback targets are fixed by `FALLBACK_RELEASES`.
- A 3.0.x document is no longer validated against the 3.2.3 XSD (regression test for the file-name registry gap).

## Phase D - cutover (only after the B5 gate)

### D1: Helper closure
**Files:** `src/armodel/writer/base/writer_helpers.py`, `src/armodel/writer/base/arxml_writer.py`
- Compute the helper methods reachable from the exceptions that remain after D2 (`setChildElement*`, `setDocumentationBlock`, …) and move only those; everything else goes with the old modules.

### D2: Thin chain
**Files:** `src/armodel/writer/r4x/arxml_writer_r*.py`, `src/armodel/writer/legacy/arxml_writer_r*.py`, `src/armodel/writer/__init__.py`
- Each module becomes `class ARXMLWriterR4_3_0(ProfileARXMLWriter): RELEASE = "4.3.0"` and inherits the previous release; import order must stay manually sorted (per-file ignore of I001/E402 stays).
- Real exceptions move to the earliest release that needs them with `@hand_written("reason")`; expected first set: the documentation chapter model (`ARList`).

### D3: Writer tests
**Files:** `scripts/rewrite_writer_tests.py`, `tests/test_armodel/writer/engine_helpers.py`, `tests/test_armodel/writer/r4x/**`, `tests/test_armodel/writer/legacy/**`
- `write_object(release, parent, obj)` replaces every `ARXMLWriterR…().writeXxx(parent, obj)` call; the codemod asserts that no `writeXxx` call remains, then is deleted.

### D4: Factory
**Files:** `src/armodel/factory.py`, `tests/test_armodel/test_factory.py`
- `FALLBACK_RELEASES = {"2.1.18": "2.0", "4.1.0": "4.0.3"}`; remove the `4.1.0` and `2.1.18` entries from `_WRITERS`; unknown releases keep falling back to 4.0.3 with a warning.

### D5: Deletions
- `base/arxml_writer.py`, `r4x/base_arxml_writer_r4x.py`, `legacy/base_arxml_writer_legacy.py`, `r4x/arxml_writer_r4_1_0.py`, `legacy/arxml_writer_r2_1_18.py`.
- `scripts/generate_version_writer_overrides.py`, `generate_version_writer_class_table.py`, `verify_r3_2_3_writer.py`, `verify_r4_0_3_writer.py`, `analyze_base_arxml_writer_r4x.py` and the ladder documents under `docs/plan/writer/`.

### D6: Remove the switch
- Delete the `ARMODEL_WRITER_ENGINE` fixture; the integration round-trips now run on the engine unconditionally.

**Run:** `python scripts/run_tests.py && npm run lint`

## Phase E - `sync-autosar-class` skill

### E1: `rules.md`
| Rule | Change |
|------|--------|
| **0043 (new)** | Writer step = profile + exception. After the model step: do not add a `writeXxx`; run the matrix for the class in the target release; on failure rename the model attribute to the convention or add an `ALIASES` entry (never change the XSD tag); add `@hand_written("reason")` only when the engine cannot express the class; obsolete/removed status is read from the profile, never hand-coded |
| 0039 | Rewrite: the release chain carries `RELEASE` plus registered exceptions; an exception lives in the earliest release whose XSD needs it and is inherited, never duplicated |
| 0040 | Rewrite: registration is the `hand_written` decorator with a reason; `audit_class` checks it |
| 0030.1-0030.6 | Retire (`VERSION-ALL`, `VERSION-DOC`, additive opt-in, override chain) - replaced by 0043 |
| 0013, 0025, 0027, 0029, 0032, 0033, 0034, 0038, 0041 | Replace every "the writer method must exist in class N of release R" clause by "the member binds in the target release profile and the matrix is green"; 0027 keeps the XSD-shape gate and takes its shapes from the profile kinds |

### E2: `SKILL.md`
- Step 6 (line 263 rule list, lines 316-357): the writer step follows Rule 0043; remove the ladder instructions.

### E3: `audit_class.py`
- Remove the writer-ladder machinery: `_release_writer_leaf`, `_all_release_group_members`, `_release_writer_paths`, `_LEAF_WRITER_RE`, `_effective_writer_definition`, `_writer_mro_definitions`, `check_additive`, `_is_additive_opt_in_contract`, `_writer_method_bodies`, `_writer_calls`, `_writer_source_paths` and the writer half of `_call_graph`.
- Add: (1) a `writeXxx` under `src/armodel/writer/r4x` or `legacy` without `@hand_written` fails; (2) every public instance attribute of the synced class must resolve to a tag of that class in the target release profile or be infrastructure, otherwise fail with "rename to the convention or add ALIASES"; (3) `validate_fragment` of the class in the target release must pass; (4) members whose profile status is `obsolete` or `removed` are listed for the 9b review.

### E4: `evals/evals.json`
- Replace the ladder evals (lines 408, 410, 413, 414, 421, 424, 447, 450) by: `typeTRef` against `TYPE-TREF` passes without alias; a non-conventional attribute name fails with the alias hint; obsolete member written with a warning; removed member with a value is skipped silently; an undecorated `writeXxx` in a release leaf fails; the ref carrier case.

**Run:** `npm run lint`, then `uv run python .agents/skills/sync-autosar-class/audit_class.py --all` and the skill evals

## Phase F - validation hardening and docs

- CI: matrix subset (`-m "not slow"`) in the normal job, full matrix in the slow job; `ty check src/armodel` green.
- Docs: writer section of `README.md`, `docs/development/parser_writer_conventions.md`, the architecture line in `AGENTS.md`/`CLAUDE.md`.
- Close-out: integration round-trips 32/32 valid against their own release XSD; matrix failure list reviewed; `unbuildable.yaml` accepted by the user.

## Open decisions for the user

1. Decisions 1, 2 and 5 above (not confirmed yet).
2. `R2.1.19/autosar.xsd` is bundled but no release key names 2.1.19; the plan leaves it unused, as today.
3. Phase order: A -> B -> C can start independently of D; D needs the B5 gate and a decision on each `KNOWN_DIFFS` entry.
