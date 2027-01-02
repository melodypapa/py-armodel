---
name: sync-autosar-class
description: Use when syncing or extending an AUTOSAR model class in py-armodel against its PDF/XSD spec — e.g. the user says sync a class, implement a class to spec, add reader or writer coverage, update the class checklist, sync docstrings to the PDF, resume an interrupted sync, confirm a batch of synced classes (batch 9b), or works on any class under src/armodel/models/M2/AUTOSARTemplates. Also use when adding or maintaining a per-AUTOSAR-release writer or parser (new release support, writer override placement, factory registration, accessor-override abstractness), or resolving an XSD validation gate failure. Do not use for non-AUTOSAR code or refactors with no spec change.
author: melodypapa
repository: https://github.com/melodypapa/py-armodel
license: MIT
metadata:
  version: "1.20.0"
  keywords:
    - AUTOSAR
    - model-class
    - spec-alignment
    - TDD
    - checklist
    - reader
    - writer
    - release-writer
    - XSD-gate
    - py-armodel
---

# Syncing an AUTOSAR Model Class (TDD)

## Read this first — find the rules for your situation

This file is the map. The rules live in **`rules.md`** in this skill folder (*Rule 0001*–*Rule 0046*; 0043 is reserved). Before you answer or act, find every row below that matches the situation, open each named section in `rules.md` and read it **in full** — locate it with `grep -n "^## Rule 0024\|^### " .agents/skills/sync-autosar-class/rules.md` (substitute the rule number). The details an answer needs (exact names, file paths, check codes, row shapes, which step to redo) are only there. Do not answer from memory or from this map alone.

| Situation | Rules |
|---|---|
| New class, no todo file: closure, confirmation gate, spec location, missing classes, queue, todo file | 0016 |
| Resuming, "continue the sync", one class per session, commit, deferred 9b, termination, autonomous mode | 0017, 0018 |
| A class carries a marker / "already verified" / legacy checklist / drift | 0012.3, 0017.1, 0023 |
| 9a battery, 9b ask, stamping, batch confirmation | 0006, 0006.1, 0012.1, 0026 |
| Model class: fields, base, accessors, create vs set, quota annotations, mixins, PATTERN | 0001, 0003, 0004, 0020, 0021, 0022, 0028 |
| Docstrings and comments | 0012.2 |
| Enums | 0010, 0011, 0031 |
| Parser / writer helpers: naming, pairing, base helpers, dispatch, keyed helpers, element ownership | 0013, 0025, 0033, 0034, 0035, 0036, 0037, 0038, 0046 |
| XML order and XSD coverage, XSD validation gate, `atp.Status` obsolete/removed | 0027, 0029, 0032, 0044 |
| Release writers: placement, new release, version overrides, abstract accessors | 0030, 0039, 0040, 0041 |
| Checklist block (`# Spec:`, `# Releases:`, rows, marker) — also read `checklist-examples.md` | 0002, 0023, 0024, 0042 |
| Deviations, XSD vs PDF conflicts, legacy attributes from older corpora | 0014, 0015, 0019 |
| Package location / wrong module | 0007 |
| Diff scope and `--strict` audit | 0045 |

**Reading `audit_class.py` output:** each line starts with a symbol — `x` = FAIL, `!` = WARN, `i` = INFO, `.` = ok (the report's last line repeats this legend). A `x` line is a failure, whatever its message says. The Rule 0006.1 table maps every check code to the workflow step a failure sends you back to.

**Run the skill's scripts in the project environment** — `uv run python .agents/skills/sync-autosar-class/audit_class.py <ClassName>` (or an activated `.venv`). Some checks import `armodel` itself, which needs the project's dependencies (`lxml`); a bare system Python fails once an index has to be rebuilt. The audit caches its indexes in `.cache/audit_class_cache.json`: the first run, or the first after `audit_class.py` changes, takes about a minute; later runs take seconds.

## Core Principle

The AUTOSAR PDF spec table is the source of truth. A class is **reviewed only** when its source carries `# Spec verified: <RELEASE>` (or `# XSD verified: <xsd-file>` for an XSD-only class) — written in Step 9b after the user confirms, never earlier. Passing tests, a full `[x]` checklist or a clean round-trip certify nothing (*Rule 0012.1*). A marker is honored only after this session's `audit_class.py` PASS (*Rule 0012.3*).

- **Phase 0 — Discovery (Rule 0016):** build the class closure, confirm it with the user, locate specs, write the persistent queue `docs/plan/sync-todo/<InputClassName>.md`.
- **Phase 1 — 9-step TDD per class (Rules 0017–0018):** one class per fresh session; two Red→Green pairs — model (2→3) and reader/writer (5→6); ends with the 9a battery and the 9b user confirmation.
- **Corpora are discovered, not assumed:** every `autosar/<release>/` with `markdown/` + `pdf/` is a corpus, plus external PDF-only roots (Rule 0016.3). Order newest-first from `src/armodel/release.py`; sync from the **newest corpus carrying the table** and record that release in the marker and every checklist row (*Rule 0002*).

Set the release before parse/write — the synced release, or `DEFAULT_RELEASE` from `src/armodel/release.py`:

```python
document = AUTOSAR.getInstance()
document.setARRelease('R23-11')
```

## When to use / NOT to use

**Use** for syncing, implementing or extending a class under `src/armodel/models/M2/AUTOSARTemplates/` against its spec table, and for release-writer plumbing — a per-release writer/parser, writer override placement, release registration, or an XSD validation gate failure (Rules 0027, 0030, 0036, 0039, 0040).

**Not for:** non-AUTOSAR classes, reader/writer refactors with no spec change and no release/validation scope, trivial edits outside the class's spec contract.

## Phase 0 — Discovery & Class Closure (Rule 0016)

1. **Closure** = input class ∪ transitive `Base` parents ∪ `Attribute` member types (refs, aggrs, enums, primitives). Build it now: run `python .agents/skills/sync-autosar-class/spec_table.py <InputClass>` — it prints the newest table's `Package`, `Base` and `Attribute | Type | Mult. | Kind` rows (grepping the wide markdown tables is unreliable). The member type is the class in the **Type** column, not the attribute name; run the helper on each base too.
2. **Confirm gate:** show every class with its role (`input`/`base`/`member`) and referencing attribute; ask whether the set is correct and complete. Until the user confirms, do not locate the other classes' specs, resolve missing classes or build the queue (Rule 0016.2).
3. **Locate spec:** markdown corpora newest-first (`grep "Table N.M: K" autosar/<release>/markdown/*.md`), then PDF, then older corpora, then external PDF roots (`pdf_page.py --root`), else `missing`. A spec `Package` row outranks XSD `mmt.packagePath` (*Rule 0007*).
4. **Missing classes:** one batched `AskUserQuestion` — per class **Skip** or **Derive from XSD**. No third option (Rule 0016.4).
5. **Queue dependency-first:** referenced classes before dependents, input class last. A stamped class is skipped only after an `audit_class.py` PASS; an existing stub is queued like a missing class (Rule 0016.5).
6. **Write the todo file** (Rule 0016.6): one backticked row per class (`- [ ] `<Class>` (…)`), each with its 9-step sub-checklist written now, plus the Skip/XSD decisions. Keep checkbox lines short — notes go on a separate bullet (Rule 0016.7). Phase 0 session ends here.

## Phase 1 — Session loop (Rules 0017–0018)

- **Entry:** todo file exists ⇒ **resume, never re-run Phase 0**. Take the first `[ ]` row not deferred to a batch 9b, run `audit_class.py <Class>`, and resume per the Rule 0017.1 table: a marker in the class body is provenance, never a skip — the row runs the full workflow (remove a stale marker first: audit FAIL or a Rule 0023 legacy checklist; replace the marker at 9b); checked steps + PASS ⇒ first open step; checked steps + FAIL ⇒ re-open the step the failing check maps to.
- **One class per session.** After a class leaves 9a — confirmed, or deferred to the batch — stop and tell the user to start a new session. Only exception: autonomous mode chains per-class subagents (Rule 0017.5); 9b stays mandatory.
- **Drift / extension of a finished `[x]` row** — only when the user asks explicitly: reset the row to `[ ]` with a `drift <RELEASE>` note, remove the stale marker at session start, re-run the full workflow including the 0012.2.3 docstring wipe and the full 9b, then write exactly one new marker (replace, never append) after the user confirms (Rules 0017.1, 0012.3).
- **9 session todos** mirror the 9 steps (*Rule 0018*). Mark each completed the moment its step finishes and flip the same step in the todo file in the same action. Never merge or batch-check. Step 9 completes only on 9b confirmation.
- **Finish after 9b:** write the marker, commit `feat: <ClassName> synced.` (model, tests, parser, writer, deviation tracker, todo file), flip the row `[x]` with the commit hash, run `python3 scripts/regen_sync_todo.py --write` (then `--check`) and commit the reports — never hand-edit them (Rule 0017.2). Keep the row's sub-checklist as the audit trail.
- **Deferred 9b** (user defers or is gone): no marker, commit `feat: <ClassName> synced (9b deferred).`, leave the row and Step 9 `[ ]` with `… 9a passed <date> (<evidence>); 9b deferred to batch confirmation (user instruction); sync commit `<hash>``, regenerate reports, stop (Rule 0017.2).
- **Termination:** every row `[x]` ⇒ report the summary. Only deferred rows open ⇒ send the batch ask (*Rule 0026*).

## Tools & artifacts

| Artifact | Path |
|---|---|
| source | `src/armodel/models/M2/AUTOSARTemplates/<pkg>/<ClassName>.py` (leaf → `<pkg>.py`, non-leaf → `<pkg>/__init__.py`; Rule 0007) |
| model test | `tests/test_armodel/models/M2/AUTOSARTemplates/<pkg>/test_<ClassName>.py` → `class Test<ClassName>` |
| parser / writer tests | `tests/test_armodel/parser/test_*.py`, `tests/test_armodel/writer/test_*.py` (own folders, not the per-class mirror) |
| spec markdown | `autosar/<release>/markdown/*.md`, newest corpus first — **source of all text** (`Note`, `Attribute`, `Base`, table id) |
| spec rows | `python .agents/skills/sync-autosar-class/spec_table.py <ClassName>` — the newest table's `Package`, `Base` and `Attribute \| Type \| Mult. \| Kind` rows; `--all` for older releases, `--json`. Exits 1 when no markdown table exists (Rule 0016.1) |
| page number | `python .agents/skills/sync-autosar-class/pdf_page.py <ClassName>` — the only way to get `p.NN`; see `--help` |
| deviations | `docs/examples/method_deviation_by_class.md` (*Rule 0014*) |
| XSD | `src/armodel/validation/schemas/<release>/*.xsd` (release ↔ schema in `src/armodel/release.py`) |
| **pre-stamp audit** | `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>` — it runs 39 checks (AP-ONLY, BLOCK, ROWS, SPAN, SCOPE, BASE, MEMBER, DEP-STAMP, CREATE, TREF, NAME, TYPE-COMMENT, DOC, DOCTAIL, SPACING, SPECLINE, CITATION, SPEC-BASE, XSD-BASE, LOCATION, STAMP, PREFIX, PAIRING, PARENT, DISPATCH, ABS, KEYED, KEYCOUNT, WRITE-ORDER, XSD-MEMBERS, XSD-REMOVED, VERSION, VERSION-ALL, VERSION-DOC, ACTIVATION, ADDITIVE, PATTERN, ELEMENT-OWNER, SET-LIST) plus status codes `PARSE`/`FIND`. `--help` documents each; the Rule 0006.1 table maps each to the step a failure sends you back to. Exits 1 on `FAIL`; `--strict` also on `WARN` and is mandatory for writer resync / batch / autonomous commits (Rule 0045) |

## The 9-step workflow (per class)

Never write an implementation before its failing test.

| Step | What | Rules | Phase |
|---|---|---|---|
| 1 | Sync members & description from the PDF by class name | 0001 (§§1.1–1.5, 1.11), 0007, 0015, 0019 | — |
| **2** | **Write the model class unit test** | 0006 | **Red** |
| **3** | **Implement the model class** | 0001 (§§1.6, 1.8, 1.10), 0003, 0004, 0005, 0008, 0009, 0010, 0011, 0020, 0021, 0022, 0028 | **Green** |
| 4 | Wipe all docstrings, rewrite verbatim from markdown; per-literal enum provenance | 0011, 0012 (§§2–4; the tails rule 0012.2.5.3 keeps a `Tags:` tail verbatim) | — |
| **5** | **Write the reader/writer round-trip test** | 0006, 0025 | **Red** |
| **6** | **Update the parser (reader) & writer** | 0001 (§1.7), 0013, 0025, 0027, 0029, 0030, 0031, 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0044, 0046 | **Green** |
| 7 | Checklist comment (`# Spec:` + `# Releases:` + rows; no marker yet) | 0002, 0023, 0024, 0042, 0045 | — |
| 8 | Deviations ⇒ no stamp; report missing referenced classes | 0001 (§1.9), 0012 (§1), 0014 | — |
| 9 | Verify (9a) + confirm (9b) ⇒ **write `# Spec verified:`** | 0006, 0022, 0026 (batch/deferred 9b) | — |

| Applies | What | Rules |
|---|---|---|
| Before Step 1 | Phase 0: closure, spec location, queue, todo row format | 0016 |
| Every session | Entry/resume, one class per session, commit, deferred 9b, autonomous mode | 0017 |
| Every step | The 9 session todos | 0018 |
| At entry | A legacy 4-/5-column checklist forces a full re-sync from Step 1 | 0023 |

**Essence per step** (detail in `rules.md`):

- **1** — Print the rows with `spec_table.py <ClassName>`, then read the `Note` text from the markdown table it names; extract `Note`/`Base`/`Attribute` rows in displayed order; confirm Class vs Enumeration. PDF/markdown table beats XSD (*Rule 0015*); a fixture-carried element stays modeled as an accepted deviation. Older-corpus legacy attribute ⇒ *Rule 0019* combine case. Entry `LOCATION` FAIL ⇒ do the Rule 0007 move now, before member work.
- **2** — `test_initialization`, `test_get_set_*` (setter returns self, round-trip, None no-op), `create*`/`add*` (append, duplicate returns existing). Abstract class → test via a concrete subclass. Run it and see it fail.
- **3** — Most-derived base; dedicated typed-list fields (never registry filters); `createXxx(short_name)` for every `Referrable` child (decide by `issubclass(Child, Referrable)` — `MultilanguageReferrable`, `Identifiable`, `ARElement` and `PackageableElement` all reach `Referrable`, so a Base row naming any of them means a short name), `addXxx`/`setXxx` otherwise (*0001.6*). Members are PEP 526 annotated `Optional[T]`/`List[T]` matching the getter (*0022*). `AREnum` → active table literals only.
- **4** — Delete every docstring and `__init__` member comment first, then copy the `Note` verbatim: class docstring, inline `__init__` comments, getter/setter docstrings. Keep `Tags:`/`Stereotypes:` tails. `__init__` has no docstring.
- **5** — Assert field values (including inherited base fields), not `len(...)`; include an empty-wrapper case. Run it and see it fail.
- **6** — Reader uses mutators, writer uses getters, matched name pairs at every layer, no chained calls. Exactly one base helper call (`readIdentifiable`/`writeIdentifiable`, …) per entry point (*Rule 0025*). Round-trip must pass with XSD gates ON (*Rule 0027*) — never `validate: False`.
- **7** — One 6-column row per method, source order, one contiguous block above `__init__` (*Rule 0024*); copy the shape from `checklist-examples.md`. No marker. Run `audit_class.py`; `BLOCK`/`ROWS` clean.
- **8** — Any to-fix deviation or placeholder withholds the marker.
- **9** — **(9a automated)** run the Rule 0006 battery and **stop on any failure**: the class's model test, its parser/writer test files, the *0022* gate test, the Rule 0006 test-coverage snippet, `audit_class.py --strict <ClassName>` for writer resyncs/batch/autonomous commits (else `audit_class.py <ClassName>`), `npm run lint` — which includes `npm run ty` (the type checker is part of the gate) — `npm run black-check`, and the lossless integration round-trip.
  **(9b confirm — gate)** present the audit-less rows of the Rule 0006.1 table, one line each with what you compared. Audit-backed rows are proven by quoting this session's `ok` line. Answer every audit `WARN` line and every `INFO` hand-off ("by hand" / "9b eye check") in the ask:
  - element kind + every spec attribute modeled (*0001.1*)
  - no fabrication or flattening; types exactly as the PDF names them (*0001.3*)
  - `setXxx`/`addXxx` only for children without a short name; one `createXxx<Subtype>` per concrete subtype (*0001.6*)
  - every kept attribute has both a reader and a writer; matched name pairs at every layer (*0001.7*)
  - member, accessor-group and checklist-row order = displayed PDF row order (*0001.11*)
  - class docstring + every member's comment, getter and setter docstring diffed verbatim against the spec `Note` (*0012.2*)
  - blank line between `super().__init__()` and the first attribute block; no doubled blank lines (*0008*)
  - package location: what `LOCATION` hands off, the import chain, the export lists (*0007*)
  - quota shape vs the table's multiplicity column; annotation == getter return type (*0022*)
  - deviations resolved and removed (*0014*)
  - multi-tag SHORT-NAME classes keep keyed `setXxx` and use `read<Cls>Content` (*0038*)
  - stamp decision (*0012.1*)
  - each row's `release` column = the corpus that supplied **that member's** verbatim `Note` (a checklist may mix any number of releases, e.g. `R26-11` + `R4.0.3` + `R2.0.3`, with one `# Spec:` line per distinct row release, newest first); the marker release = the newest corpus carrying the class's table — never one stamped for the other (*0002*, *0016.3*)
  - a Rule 0019 legacy merge is confirmed explicitly by the user — combine case only (*0019*)
  All pass ⇒ write the marker now, then finish per Rule 0017. Any failure ⇒ route it to the step the Rule 0006.1 table names, fix, re-run 9a, re-present.
  **Batch or deferred 9b (Rule 0026):** before sending the ask, re-run the class-scoped battery over **every** row in this session and quote the output. A row's "9a passed" prose is a claim, not evidence. Run the full suite only if this session edited `src/` or `tests/`.

**Workflow adaptations** (which steps still apply):

- **`AREnum`** — Step 2 tests literals + `setValue`; Steps 5/6 are N/A (round-tripped on the consuming class). Values are XSD tokens; no token maps (*Rule 0031*). `obsolete` literals stay in the tuple, `removed` leave it (*Rule 0011*).
- **XSD-only class** (no spec table) — attributes from the XSD group; marker `# XSD verified: <xsd-file>` only when no PDF/markdown table exists; re-scan corpora at each 9a (*Rule 0002*).
- **Abstract class with XML-bearing attributes** — Steps 5/6 still apply: own `read<ClassName>`/`write<ClassName>` helpers for subclasses (*Rule 0001.7*).

## Red Flags — STOP

| Rationalization | Reality |
|---|---|
| "I know this rule — no need to open `rules.md`" | The map omits names, paths and check codes. Read the matching sections in full first. |
| "No table in the newest corpus ⇒ skip it or treat it as XSD-only" | Search older corpora first (*Rule 0016.3*); a table anywhere ⇒ sync from it with that release in the marker. |
| "Attribute absent from the newest table ⇒ remove it / edit the fixtures" | Older-corpus + fixture ⇒ *Rule 0019* combine case. XSD-only + fixture ⇒ keep, accepted deviation (*Rule 0015*). Never edit fixture `.arxml` files. |
| "Simple model — implement then test" / "reader/writer first" | A test written after mirrors the code, not the spec. Steps 2 and 5 come first. |
| "Docstrings mostly look right — patch the changed ones" | Wipe all, rewrite verbatim, diff per member (*Rule 0012.2*). |
| "Deviation is minor — stamp now, clear it later" | Marker is withheld while any to-fix deviation remains (*Rule 0014*). |
| "The package move is a separate cleanup" | The move is Step 1 work; syncing in place re-stamps a violation (*Rule 0007*). |
| "Tests pass, round-trip clean — stamp" / "already stamped — skip 9b" | Only 9b produces the marker; a stale marker certifies nothing (*Rule 0006.1*, *Rule 0012.3*). |
| "It was verified months ago and the todo header says a quick check is enough" | The marker-based skip was removed (2027-01-02, user ruling): every taken row runs all 9 steps (*Rule 0017.1*); a marker is provenance only. |
| "The row says steps 1-8 are done, batch 9b is paperwork" | Rows are claims; re-run the battery over every row (*Rule 0026*). |
| "CI runs `ty` anyway" | `npm run ty` is part of 9a (*Rule 0006*). |
| "Context feels fresh — next class in this session" | 9b diffs degrade silently; one class per session (*Rule 0017.1*). |
| "Commit at the end" / "leave it uncommitted until the user confirms" | Commit per class; unconfirmed ⇒ deferred 9b commit (*Rule 0017.2*). |
| "9a clean — write the marker, user confirms later" | Marker is 9b output only; no confirmation ⇒ deferred 9b (*Rule 0017.2*). |
| "Keep the queue in the conversation" / "re-run Phase 0 on resume" | The todo file is the queue; it exists ⇒ resume (*Rule 0016.6*, *Rule 0017.1*). |

## References

- `rules.md` — *Rule 0001*–*Rule 0046*; its table of contents lists every rule.
- `checklist-examples.md` — 6-column checklist examples.
- `audit_class.py --help` — every check with its rule.
- `evals/evals.json` (run them with `evals/run_evals.py run <label>`, compare runs with `evals/run_evals.py compare <a> <b>`; needs the `pi` CLI).
- `tests/` in this skill folder — the tests of the skill's own scripts (`audit_class.py`, `pdf_page.py`, `spec_table.py`, `evals/run_evals.py`) and the consistency tests that keep SKILL.md, `rules.md`, the audit and the evals in step (`tests/test_sync_skill_docs.py`, `tests/test_sync_skill_evals.py`). Run them after changing anything in this folder: `python -m pytest .agents/skills/sync-autosar-class/tests` (works from any directory; `conftest.py` pins the working directory to the project root). They are not part of the project's `pytest` run or `npm run lint` — run `ruff check` and `black --check` on this folder yourself.
- `docs/development/coding_rules.md`.
- External PDF-only corpora: `../autosar_standard/Classic_Platform/Releases/<release>/01_Standard/*.pdf` via `pdf_page.py --root` (Rule 0016.3).
