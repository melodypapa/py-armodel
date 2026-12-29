---
name: sync-autosar-class
description: Use when syncing or extending an AUTOSAR model class in py-armodel against its PDF/XSD spec — e.g. the user says sync a class, implement a class to spec, add reader or writer coverage, update the class checklist, sync docstrings to the PDF, resume an interrupted sync, confirm a batch of synced classes (batch 9b), or works on any class under src/armodel/models/M2/AUTOSARTemplates. Also use when adding or maintaining a per-AUTOSAR-release writer or parser (new release support, writer override placement, factory registration, accessor-override abstractness), or resolving an XSD validation gate failure. Do not use for non-AUTOSAR code or refactors with no spec change.
author: melodypapa
repository: https://github.com/melodypapa/py-armodel
license: MIT
metadata:
  version: "1.17.0"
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

## Core Principle

The AUTOSAR PDF spec table is the source of truth. Sync runs in **two phases**:

**Corpora are discovered, not assumed.** Every `autosar/<release>/` directory that
carries `markdown/` + `pdf/` (and an `xsd/` or the bundled
`src/armodel/validation/schemas/<release>/` copy) is a valid corpus: R23-11, R4.3.1,
R4.2.1, R4.1.3, R3.2.3, R24-11, R25-11, R26-11 — whatever is on disk. External
**PDF-only** roots (e.g. `../autosar_standard/.../Releases/<release>/01_Standard/*.pdf`)
are valid corpora too when no repo corpus carries the table (Rule 0016.3 step 6).
Releases are ordered newest-first from `src/armodel/release.py`; a class is synced from
the **newest corpus that carries its table**, and older corpora are fallbacks. The
marker and every row record the release actually read.

- **Phase 0 — Discovery & class closure (Rule 0016):** build the closure of related
  classes (parents + member types), confirm the collected set with the user, locate
  each one's spec source (markdown → PDF → missing), resolve missing classes
  interactively (skip / derive from XSD), and write the persistent sync todo list
  (`docs/plan/sync-todo/<InputClassName>.md`) — the queue survives session death.
- **Phase 1 — 9-step TDD per class (Rules 0001–0015, 0017–0034):** consume the queue
  one class at a time, **one class per fresh session** (Rule 0017). Two Red→Green
  pairs per class: model (2→3) and reader/writer (5→6). Write the failing test before
  the implementation. The 9 steps are mirrored into the session todo list — one todo
  per step, checked off the moment its step finishes (Rule 0018) — **and into the
  todo file itself: every queued class row carries a 9-step sub-checklist written
  at file creation (Phase 0) and flipped per step, so step progress survives
  session death (Rule 0016.6)**. Each class ends with the 9a battery and a
  rule-compliance confirmation gate (Step 9b) before it is stamped, marked finished
  in the todo list, and committed. When the user defers 9b to a batch, the class is
  committed unstamped as **deferred 9b** (Rule 0017.2) and confirmed later in one
  batch ask (Rule 0026). All rows `[x]` in the todo list = the sync is finished.

Set the release before parse/write — the class's synced release, or the parser/writer base release (`DEFAULT_RELEASE` in `src/armodel/release.py`) when the class carries no newer corpus:

```python
document = AUTOSAR.getInstance()
document.setARRelease('R23-11')  # DEFAULT_RELEASE; use the synced release when newer
```

Detailed rules live in **`rules.md`** (*Rule 0001*–*Rule 0046*); this skill is self-contained (no external rules document). Each step below points into `rules.md` for the detail — do not re-derive it here.

## When to use / NOT to use

**Use** when syncing, implementing, or extending a model class under `src/armodel/models/M2/AUTOSARTemplates/` against its PDF spec table; and for release-writer plumbing — adding or maintaining a per-release writer/parser, placing a writer override, registering a release, or resolving an XSD validation gate failure (Rules 0027, 0030, 0036, 0039, 0040).

**Not for:** non-AUTOSAR classes; reader/writer-only refactors with no spec change and no release/validation scope; trivial edits that don't touch the class's spec contract.

## Phase 0 — Discovery & Class Closure (Rule 0016)

Before the per-class 9-step loop, build the closure of classes that the input
class depends on, have the end user confirm the collected set, locate the spec
for each, resolve missing classes with the user, and emit an ordered sync queue.
The 9-step workflow assumes this closure exists — running it without Phase 0
risks fabricating fields when a referenced class turns out to be missing mid-sync
(Rule 0001.10).

**Procedure (full detail in Rule 0016):**

1. **Closure** = {input class} ∪ {transitive parents from `Base`} ∪ {member types
   from `Attribute` rows: refs, aggrs, enums, primitive containers}.
2. **Confirm the collected set (gate).** Present every collected class to the end
   user with its role (`input` / `base` / `member`) and, for member types, the
   referencing attribute, then ask: *is this set correct and complete?* Do **not**
   locate specs, resolve missing classes, or build the queue until the user
   confirms. If the user adds or drops a class, rebuild the closure and re-confirm.
   This membership gate is distinct from the missing-class resolution gate in
   step 4.
3. **Locate spec source** for each closure class: search the **markdown corpora
   newest-first** (`grep "Table N.M: K" autosar/<release>/markdown/*.md` for every
   release present under `autosar/`, newest per `src/armodel/release.py`), then the
   matching PDF, then older corpora (pre-split R4.x naming has no `CP_`/`FO_` platform
   prefix), then **external PDF-only roots** (`pdf_page.py --root`, direct caption
   scan), then mark `missing`. K syncs **end-to-end against the newest corpus that
   carries its table**: marker `# Spec verified: <RELEASE>` and `release = <RELEASE>`
   on every checklist row (Rules 0002 / 0012.1 / 0016.3). A spec-table `Package` row
   always outranks an XSD `mmt.packagePath` (Rule 0007).
4. **Resolve missing classes (interactive, batched)**: present one
   `AskUserQuestion` listing every class not in markdown or PDF. Per class, the
   user picks **Skip** (deviation row + placeholder) or **Derive from XSD**
   (XSD-only class — carries `# XSD verified: <xsd-file>` once fully synced,
   Rule 0002). Do not proceed without an answer; do not invent a
   third option.
5. **Build the sync queue — dependency-first** (Rule 0016.5): a class that other
   queued classes reference (`Base` or `Attribute` member type) is queued
   **before** its dependents; deepest ancestors first, ties keep spec-row order,
   input class last. A dependent must never precede the class it references.
   Skip classes already stamped `# Spec verified: <RELEASE>` unless extending
   or drift (Rule 0012.3) — the skip is the Rule 0017.1 short-circuit and needs
   an `audit_class.py` PASS first.
   **"Exists" is not a stamp** — a member type that exists but is a stub (no marker,
   or fields/literals don't match its own table) is queued for the same pass like a
   missing class (Rule 0001.10 / 0016.4).
6. **Write the sync todo list file** (Rule 0016.6): persist the confirmed queue to
   `docs/plan/sync-todo/<InputClassName>.md` — one row per queued class, **class name
   backticked** (`- [ ] `<Class>` (…)`; `scripts/regen_sync_todo.py` parses only that
   shape, so an unbackticked row is invisible to the index and the report), **each
   row carrying its 9-step sub-checklist (all `[ ]`, names per Rule 0018.1, written
   now at file creation — not deferred to class start)**, plus the Skip/XSD
   resolution decisions. **The queue lives in this file, not in the
   conversation.** Keep each class row's checkbox line short — role · source ·
   table only; put any Step 1 finding / deviation write-up on a separate note
   bullet underneath, never appended to the checkbox line (Rule 0016.7). The
   Phase 0 session ends here.

**Output:** `docs/plan/sync-todo/<InputClassName>.md` — the persistent queue
(Rule 0016.6). Phase 1 consumes it one row at a time, **one class per fresh
session** (Rule 0017).

## Phase 1 — Session loop & the 9-step workflow (Rules 0017–0018)

- **Entry (every session):** the user invokes the skill (e.g. `/sync-autosar-class
  <ClassName>` or "continue the sync"). If `docs/plan/sync-todo/<ClassName>.md`
  exists, **resume — do NOT re-run Phase 0** (the closure was already confirmed;
  re-running it re-asks the interactive gates for nothing). Take the first row that
  still owes sync work (a `[ ]` row not deferred to the batch 9b), run
  `audit_class.py <Class>`, and resume where *Rule 0017.1*'s table says: a stamped
  class is the **already-verified short-circuit** (audit PASS ⇒ flip the row with
  the evidence; FAIL ⇒ drift, Step 1); a row with checked steps resumes at its
  **first open step** — checked steps are not re-walked; a row with no marker and
  no checked steps starts at Step 1. If the file does not exist, run Phase 0 first.
- **One class per session.** Never sync two classes in one session, even when the
  context still feels fresh — the 9b verbatim-diff work degrades silently under a
  loaded context. After a class leaves 9a — confirmed, or deferred to the batch — stop and tell the
  user to start a new
  session. Sole exception — **autonomous mode (Rule 0017.5)**: when the user
  asks the sync to run automatically, the orchestrator chains classes via isolated
  per-class subagents and skips only the between-class pause; the 9b confirmation
  stays mandatory for every class, in every mode.
- **Mirror the 9 steps into the session todo list (Rule 0018).** After taking the
  `[ ]` row and before Step 1, create **9 session todos — one per workflow step**
  (`Step 1 — Sync members & description from spec` … `Step 9 — Verify (9a) +
  confirm (9b)`), with already-checked steps created `completed`. Mark each
  `in_progress` when the step begins and `completed` **the moment that step
  finishes** — one completed step = exactly one newly checked todo item, **and in
  the same action flip the matching step checkbox in the todo file's per-class
  9-step sub-checklist** (Rule 0016.6 — written at file creation; the file is the
  durable record, the session todos the live display). Never merge steps into
  fewer todos, never batch-check. N/A steps (e.g. 5/6 for a standalone `AREnum`)
  complete with the N/A reason. Step 9's todo completes only after the 9b user
  confirmation. All 9 completed — in the session todos **and** in the file's
  sub-checklist — is what flips the class row to `[x]` (Rule 0017.2); the
  deferred-9b commit below is the one state that commits a class with Step 9 open.
- **Finish (per class, after 9b):** once the user confirms Step 9b and the
  `# Spec verified:` marker is written — (1) commit the class's changes to the
  current feature branch (model source + mirrored test + parser/writer tests +
  parser + writer + deviation tracker + the todo file itself; message
  `feat: <ClassName> synced.`), (2) flip the todo row to `[x]` and record the
  commit hash in the same commit, (3) run
  `python3 scripts/regen_sync_todo.py --write` so `SyncTodoIndex.md` +
  `sync-report.md` pick up the flip (then `--check` must pass) and commit the
  regenerated reports with the row flip — never hand-edit them (Rule 0017.2),
  (4) report and stop. The finished row **keeps** its 9-step sub-checklist and
  write-ups as the durable audit trail — never collapse or strip it.
- **Deferred 9b (Rule 0017.2).** 9a is clean and the user has not confirmed before
  the session ends (no answer, or "I'll confirm it with the batch")? No marker;
  commit `feat: <ClassName> synced (9b deferred).`; leave the class row and Step 9
  unchecked, with this session's evidence on the Step 9 line:
  `… 9a passed <date> (<battery evidence>); 9b deferred to batch confirmation (user
  instruction); sync commit `<hash>``; regenerate the reports; stop. The state
  protects a session's work — it is not a stamp, and it is never used for a
  confirmation the user already gave.
- **Termination:** after marking a row `[x]`, if **every** queue row is `[x]`, the
  sync is **finished** — report the summary (classes, commits, deviations). If the
  only open rows are deferred ones, there is nothing left to sync: send the batch
  ask (*Rule 0026*). Any other `[ ]` → next session picks it up.

## The stamp is the review gate

A class counts as **reviewed/synced ONLY** when its source carries the
`# Spec verified: <RELEASE>` marker — or, for an XSD-only class, the
`# XSD verified: <xsd-file>` marker (Step 8 / Rule 0012.1). `<RELEASE>` is the release
of the corpus the class was synced from — the newest corpus (under `autosar/` or an
external PDF-only root) that carries its table (e.g. `R26-11`, `R23-11`, or the pre-split
`R4.3.1`/`R4.2.1`/`R4.1.3` corpora, Rule 0016.3). These markers are the
provenance signal — nothing else (a fully-`[x]` checklist, passing tests, or a clean
round-trip) certifies a class as reviewed.

- **Audit before honoring the marker.** The marker is proof of a 9b pass under *some*
  bar, not the current one. Before skipping a stamped class, run `audit_class.py
  <Class>`; a FAIL on any check (legacy checklist, missing base-helper call, rows ≠
  methods, wrong package, …) means it is not synced under the current bar → treat as
  drift and run the full workflow. This is the entry-time gate (Rule 0017.1) that
  keeps stale classes out of 9b.
- **Has the marker** → the class has been synced. Treat its fields, checklist,
  docstrings, and reader/writer coverage as authoritative. Re-run the workflow only when
  the spec changes (Rule 0012.3 drift) or when extending the class. A **legacy 4-column
  checklist** (method rows ending at the `test` column — no reader/writer/release
  columns) forces a full re-run too: the stamp certifies the old bar only (*Rule 0023*).
  Its stale `# Spec verified:` / `# XSD verified:` marker is **removed at session start**
  and re-written only by the fresh 9b confirmation.
- **No marker** → the class has **not** been reviewed. Sync it **from the beginning**:
  run the full 9-step workflow starting at Step 1, with the failing model test first
  (Step 2) — unless the todo row records checked steps, in which case resume at the
  first open step (Rule 0017.1). Do **not** trust pre-existing fields/checklist/docstrings
  — they may be fabricated or stale (Rule 0001.3 shape-3 detector; the Rule 0002
  field-to-spec cross-check is the gate, in both directions).
- **Exception — no own spec table (XSD-only class):** a class whose attributes exist
  **only** in an XSD (no PDF/markdown table) legitimately carries no `# Spec verified:
  <RELEASE>` marker. When fully synced from the XSD with **no deviation**, it carries
  **`# XSD verified: <xsd-file>`** (e.g. `# XSD verified: AUTOSAR_00052.xsd`) with
  method rows `[x]` — treat it like a `Spec verified` class. Rows stay all-`[ ]` only
  if the class was **not** yet synced. `XSD verified` replaces `Spec verified` **only**
  when the class's information is XSD-exclusive; if a PDF/markdown table exists, use
  `# Spec verified: <RELEASE>` (PDF authoritative, Rule 0015). It is *not*
  "unreviewed" — confirm the exception before treating a marker-less class as
  sync-from-scratch. **XSD-only provenance is provisional:** re-scan every
  `autosar/<release>/markdown` caption at each 9a, because a newly added corpus
  can supply a table for a previously XSD-only class (Rule 0016.3 step 7);
  `audit_class.py CITATION` FAILs a stale `# XSD verified:` or a stamp older than
  the newest corpus carrying the table.

## Input

**Required:** `ClassName`. From it, locate:

| Artifact | Path |
|---|---|
| source | `src/armodel/models/M2/AUTOSARTemplates/<pkg>/<ClassName>.py` (leaf package → `<pkg>.py`; non-leaf package with subpackages → `<pkg>/__init__.py`. See Rule 0007) |
| model test | `tests/test_armodel/models/M2/AUTOSARTemplates/<pkg>/test_<ClassName>.py` → `class Test<ClassName>` — pairs 1:1 with source `<ClassName>.py` (Step 2) |
| parser test | `tests/test_armodel/parser/test_*.py` → `class Test*` (load with `ARXMLParser`, assert model fields; Step 5) |
| writer test | `tests/test_armodel/writer/test_*.py` → `class Test*` (set → save → reload round-trip; Step 5) |
| spec markdown | `grep "Table N.M: <ClassName>" autosar/<release>/markdown/*.md`, searched **newest corpus first** (order from `src/armodel/release.py`; today R23-11, R4.3.1, R4.2.1, R4.1.3, R3.2.3 and any newer release dropped into `autosar/`) — **primary source for all text**: `Note` (→ docstrings), `Attribute`/`Base`, `Table N.M` id, table name (via filename). Covers `CP_TPS`/`FO_TPS` (`CP_`/`FO_` prefix) and the pre-split corpora (`AUTOSAR_TPS_*`, no platform prefix; Rule 0016.3) |
| spec PDF | `autosar/<release>/pdf/*.pdf` or an external PDF-only root — **opened only to read the page number** (`p.NN`); for a PDF-only corpus also read the table text |
| page-number script | `python .agents/skills/sync-autosar-class/pdf_page.py <ClassName>` — **the only way to get `p.NN`**; scans all `autosar/<release>/pdf/*.pdf` and prints `<release>/<pdf> \| Table N.M: <ClassName> \| p.<page>`. Flags (`--pdf`, `--root DIR` repeatable for external PDF corpora, `--table`, `--refresh`) and the cached index are documented in `--help`. Use it in Steps 1/4 whenever the `# Spec:` line needs `p.NN`. It normalizes PDF ligatures (U+FB00–U+FB06) in extracted captions; if it still reports no hit, do a direct pypdf caption scan before citing a markdown line (Rule 0002 — a markdown-line citation is valid only when the PDF caption is genuinely absent) |
| deviation records | `docs/examples/method_deviation_by_class.md` (format in *Rule 0014*) |
| XSD ground truth | the synced release's bundled schema: `src/armodel/validation/schemas/<release>/*.xsd` (all bundled releases are listed in `src/armodel/release.py`; e.g. R23-11 → `AUTOSAR_00052.xsd`, R26-11 → `AUTOSAR_00055.xsd`) |
| **pre-stamp audit script** | `python .agents/skills/sync-autosar-class/audit_class.py <ClassName> [<ClassName> ...]` — the mechanical 9a gate: it runs 37 checks (BLOCK, ROWS, SPAN, SCOPE, BASE, MEMBER, DEP-STAMP, CREATE, TREF, NAME, TYPE-COMMENT, DOC, DOCTAIL, SPACING, SPECLINE, CITATION, SPEC-BASE, XSD-BASE, LOCATION, STAMP, PREFIX, PAIRING, PARENT, DISPATCH, ABS, KEYED, KEYCOUNT, WRITE-ORDER, XSD-MEMBERS, XSD-REMOVED, VERSION, VERSION-ALL, VERSION-DOC, ACTIVATION, ADDITIVE, PATTERN, ELEMENT-OWNER) plus the status codes `PARSE`/`FIND`. `--help` prints every check with its rule; the Rule 0006.1 table maps each check to the step a failure sends you back to. `--all` sweeps the tree, `--file` narrows the search, `--json` is machine-readable. Exits 1 on any `FAIL`; `--strict` also exits 1 on any `WARN` and is mandatory for writer resync / batch / autonomous commits (Rule 0045). Without `--strict`, `WARN` and `INFO` lines do not fail the run, but every audit `WARN` line and every `INFO` hand-off (it carries "by hand" or "9b eye check") must be answered in the 9b ask (*Rule 0006.1*); an `INFO` that is not a hand-off is a state note and needs nothing. **Run it at Step 7 and again at 9a; for a batch or deferred 9b it is one part of the class-scoped battery re-run over every row before the ask** (*Rules 0024–0026*) |

### The 9-step workflow (TDD, per class)

Runs once per class in the queue built by Phase 0 (Rule 0016), inside the session
loop above. Two Red→Green pairs: **2→3** (model) and **5→6** (reader/writer). Do
not write the implementation before its failing test. Each step is tracked as its
own session todo — created as a set of 9 before Step 1, checked off one at a time
as each step finishes (*Rule 0018*).

| Step | What | Rules | Phase |
|---|---|---|---|
| 1 | Sync members & description from the PDF by class name | 0001 (§§1.1–1.5, 1.11), 0007, 0015, 0019 | — |
| **2** | **Write the model class unit test** | 0006 | **Red** |
| **3** | **Implement the model class** | 0001 (§§1.6, 1.8, 1.10), 0003, 0004, 0005, 0008, 0009, 0010, 0011, 0020, 0021, 0022, 0028 | **Green** |
| 4 | Sync descriptions/comments — **wipe all old docstrings**, rewrite from markdown; add per-literal enum release provenance | 0011, 0012 (§§2–4; the tails rule 0012.2.5.3 keeps a `Tags:` tail verbatim) | — |
| **5** | **Write the reader/writer round-trip test** | 0006, 0025 | **Red** |
| **6** | **Update the parser (reader) & writer** | 0001 (§1.7), 0013, 0025, 0027, 0029, 0030, 0031, 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0044, 0046 | **Green** |
| 7 | Update checklist comment (`# Spec:` + `# Releases:` span + rows; **marker deferred to 9b**); uncommitted diff stays in the target class block | 0002, 0023, 0024, 0042, 0045 | — |
| 8 | Deviations ⇒ no `# Spec verified:` stamp | 0001 (§1.9), 0012 (§1), 0014 | — |
| 9 | Verify (9a) + confirm (9b) ⇒ **write `# Spec verified:`** | 0006, 0022, 0026 (batch/deferred 9b) | — |

Rules that apply outside a single step:

| Applies | What | Rules |
|---|---|---|
| Before Step 1 | Phase 0: closure, spec location, the queue, and the todo file's row format | 0016 |
| Every session | Entry and resume, one class per session, commit and deferred 9b, termination, forbidden workarounds, autonomous mode | 0017 |
| Every step | The 9 session todos mirroring the steps | 0018 |
| At entry | A legacy 4- or 5-column checklist forces a full re-sync from Step 1 | 0023 |

**Essence per step** (full detail in `rules.md`):

- **1** — Extract `Note`/`Base`/`Attribute` rows in displayed order; confirm Class-vs-Enumeration header. Run `python .agents/skills/sync-autosar-class/pdf_page.py <ClassName>` for the `p.NN` page (the PDF is opened only for the page number — always via the script). *Rule 0015* arbitrates XSD-vs-PDF/markdown attribute conflicts (the PDF/markdown table wins — model nothing the PDF lacks; an element an integration fixture carries stays modeled, recorded as an accepted deviation — Rule 0015's fixture carve-out). A legacy attribute documented in an older corpus is the *Rule 0019* combine case. If the entry audit's `LOCATION` check failed, the Rule 0007 wrong-module move (class + mirrored test + every import site + top-level export) happens **in this step, before any member work** — never sync in place and never defer the move to a cleanup pass.
- **2** — `test_initialization` (defaults), `test_get_set_*` (round-trip + **None no-op**), `create*`/`add*` (append, duplicate returns existing). Abstract class → test `__init__` + base accessors via a concrete subclass.
- **3** — Most-derived base from the `Base` chain; dedicated typed-list fields for `*`
  `aggr` (never registry filters); `createXxx(short_name)` for **every** child whose
  model MRO reaches `Referrable` (`issubclass(Child, Referrable)` — includes
  `MultilanguageReferrable`/`Identifiable`), `addXxx`/`setXxx` only for children with no
  short name (*0001.6*); collect referenced missing classes and report in Step 8 (don't
  block). Enum (`AREnum`) → active table literals, not accessors; XSD-only removed tokens absent from every selected PDF table stay out of the active tuple and are handled separately only when lossless compatibility is required (Rule 0011).
  - Every `self.<member>` creation in `__init__`/`clear` is a PEP 526 annotated
    assignment carrying the quota shape — `Optional[T]` (single-valued `0..1`/`1`) /
    `List[T]` (`0..*`) — matching the getter return type (*0022*; exemptions:
    property/setter bodies, mixin class-level defaults per *0020/0021*). For constrained
    literal classes (docstring `xml.xsd.pattern`), declare `PATTERN` from the XSD facet
    (Rule 0028).
- **4** — **Wipe first, then rewrite.** Remove **all** existing docstrings — the class
  docstring, every method docstring (`__init__`, getters, setters, `create*`/`add*`), and
  every inline `__init__` member comment — so no stale wording survives a re-sync on
  renamed/removed/overlooked members (*Rule 0012.2.3*); keep the code, the `# Spec:`
  checklist block, and placeholder comments.
  - Then copy the spec `Note` **verbatim from the markdown** into the **class docstring**
    (the class-level `Note` — **not** into `__init__`, which has no docstring), inline
    `__init__` **comments**, and getter/setter docstrings (page number via `pdf_page.py`,
    above); guarded setters append the None-no-op sentence. A `Tags:`/`Stereotypes:`
    tail is part of the `Note` and stays, at every level (*0012.2.5.3* — the audit's
    `DOCTAIL` check fails a dropped one).
  - For `AREnum`, keep each literal's description + Tags verbatim and add an adjacent
    release-provenance comment for that literal (*Rule 0011*). Distinguish active PDF
    releases, `atp.Status="obsolete"` literals (active-table rows that stay in the
    tuple — only `removed` leaves it), and XSD-only `atp.Status="removed"` releases;
    every token any release XSD declares must pass `validateEnumValue` (the release
    XSD is the validity authority of an arxml file). Do not infer per-literal
    provenance from the class-level `# Spec:` line or include XSD-only removed tokens
    in the active `__init__` list.
  - `__init__` members are declared as **PEP 526 annotated assignments** directly under
    their note comment — `self.foo: Optional[T] = None` / `self.foo: List[T] = []` —
    **never** with a trailing `# type:` comment (*Rule 0003*; audit `TYPE-COMMENT`).
- **5** — Reader/writer tests live in **their own folders** (`tests/test_armodel/parser/`, `.../writer/`, both `class Test*`), not the per-class mirror. Assert **field values**, not just `len(...) == n`; add an empty-wrapper-list case.
- **6** — After updating parser & writer, the class's round-trip must pass with the XSD
  validation gates ON (writer `save` and parser `load` validate against the bundled
  release schema, Rule 0027) — a shape the round-trip accepts but the schema rejects is
  a defect, never a `validate: False` opt-out.
  - Reader populates via mutators (`readXxx`→`set/create/addXxx`), writer reads via
    getters (`writeXxx`→`getXxx`); cover wrapper lists + polymorphic five-place
    dispatch; **no chained mutator calls**. All types form matched name pairs across
    layers — model `setX`/`getX`, structure `readX`/`writeX`, element `getX`/`setX`,
    leaf `getChildElementOptional<T>`/`setChildElementOptional<T>` (*Rule 0013.2*); a
    cross pair (`setX1` ↔ `getX2`) is incorrect, and the two sides share a prefix
    family (*Rule 0034*).
  - A `Referrable` child is created by its enclosing object's `createXxx(short_name)`,
    never with `AUTOSAR.getInstance()`/`None`/`""` as a stand-in parent (*Rule 0035*).
  - A dispatch loop over tags/types must report an unsupported case with
    `self.notImplemented(...)` — never `else: continue` or a silent fallthrough
    (*Rule 0036*).
  - Keyed `getXxx(element, key)`/`setXxx(element, key, value)` only for classes with no SHORT-NAME whose tag varies across call sites; a single fixed-tag class uses whole-object `readXxx`/`writeXxx` with the tag hardcoded (*Rule 0037*).
  - SHORT-NAME classes emitted under multiple tags keep keyed `setXxx` and use `read<Cls>Content` (*Rule 0038*).
  - The entry point that builds the class must also call **one base reader/writer
    helper** for an ancestor, or the inherited level is silently dropped —
    `readARObject`/`writeARObject` for `ARObject`, `readReferrable`/`writeReferrable`,
    `readIdentifiable`/`writeIdentifiable` (*Rule 0025*). Rule 0013.1 forbids calling it
    **twice**; this is the other direction — **zero** calls is just as wrong, and it is
    the one that passes every test while losing `S`/`T`.
  - The writer emits the class's elements in its XSD group's `xsd:sequence` order
    (*Rule 0029*), and a class whose XSD group differs between its synced release and
    the parser/writer base release gets the release-specific parser/writer override
    (*Rule 0030*). `audit_class.py` checks `VERSION-ALL` (Rule 0030.5): no release writer emits an `atp.Status="removed"` member; `VERSION-DOC` (Rule 0030.6): every `write<Cls>`/`set<Cls>` docstring lists every AUTOSAR release resolving to it.
    Additive opt-in (*Rule 0039.3*, `ADDITIVE`): one raising stub in the base covering inactive releases, one real body in the earliest active leaf inherited down the chain.
    XSD status (*Rule 0044*, `XSD-REMOVED`): `obsolete` → write + one deduped release-bearing warning; `removed` → skip silently even when a value is set (never emit, no raise, no warning); unset writes nothing.
- **7** — One row per method, source order, all `[x]`, 6-column format below (the last
  column is the per-row `release`). The rows live in **one contiguous block above
  `__init__`** — never as comments inside the constructor, where a `[x]`-everywhere file
  still reads as complete while proving nothing (*Rule 0024*).
  - Write the `# Spec:` line + method rows **only** — the `# Spec verified:` marker is
    added in Step 9b, never here. Finish by running
    `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`;
    `BLOCK`/`ROWS` must be clean.
- **8** — Record deviations; the `# Spec verified:` marker (added in 9b) is **withheld** while any placeholder/deviation remains; report the Step-3 referenced classes here.
- **9** — **(9a automated)** run the Rule 0006 battery and **stop on any failure**: the class's model test, its parser/writer test files, the *0022* gate test, the Rule 0006 test-coverage snippet, `audit_class.py --strict <ClassName>` for writer resyncs/batch/autonomous commits (else `audit_class.py <ClassName>`), `npm run lint` — which includes `npm run ty` (`uv run ty check src/armodel`; the type checker is part of the gate, "CI runs it anyway" is not a reason to skip it) — `npm run black-check`, and the lossless integration round-trip.
  **(9b confirm — gate)** then present the pre-stamp checklist: **the audit-less rows of the Rule 0006.1 table**, one line each, each with what you compared. A row with an audit check is proven by this session's `ok` line — quote it, do not re-check it by eye — and every audit `WARN` line and every `INFO` hand-off ("by hand" / "9b eye check") is answered in the ask:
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
  - per-row `release` column + marker release = the corpus actually read — the newest corpus carrying the table, or the older fallback (*0002*, *0016.3*)
  - a Rule 0019 legacy merge is confirmed explicitly by the user — combine case only (*0019*)
  **When all pass, write the `# Spec verified:` marker in this step (9b)** — never in Step 4/7/8 — then finish the class per Rule 0017 (commit `feat: <ClassName> synced.`, flip the todo row to `[x]` with the commit hash, regenerate the reports, stop). Fix and re-present on any failure.
  **The user defers 9b to a batch, or is gone for the day?** That is the *deferred 9b* state (Rule 0017.2): no marker, commit `feat: <ClassName> synced (9b deferred).`, Step 9 line `… 9a passed <date> (<this session's evidence>); 9b deferred to batch confirmation (user instruction); sync commit `<hash>``, checkbox and class row left `[ ]`. Never a marker, a flipped row, or a deferred line without this session's evidence.
  **Confirming a batch or deferred 9b (Rule 0026)?** The ask is gated on this session's own evidence, scoped to the batch: before the ask is *sent*, re-run over **every** row — `audit_class.py` over every class, the rows' own model/parser/writer tests, the *0022* gate test, the test-coverage snippet, `npm run ty`, the integration round-trip set, and black/ruff/flake8 **on the batch's files** — then do the audit-less rows per class and quote the output. The full suite stays out of the ask — an unrelated failure elsewhere must not block stamping clean classes — unless this session edited files under `src/` or `tests/`, in which case run the full suite first. Send each row with a failing check back through the step the Rule 0006.1 table names, not straight to the stamp. A row's "steps 1-8 done"/"9a passed" prose is a claim about a past session, not evidence about the file in front of you.

**Workflow adaptations** (which steps still apply):

- **`AREnum`** — Step 2 tests member presence/values + instantiability
  (`MyEnum().setValue(MyEnum.MEMBER)`); Steps 5/6 are **N/A for a standalone enum** —
  it has no own XML element, so it is serialized as an attribute value on a *consuming*
  class and round-tripped there (*Rules 0010–0011*). Literal values are the XSD wire
  tokens and `AREnum.setValue` validates them; consuming readers/writers use
  `getChildElementOptionalEnumValue`/`setChildElementOptionalEnumValue` — there are no
  token maps (*Rule 0031*). Release provenance is per literal; `obsolete` literals
  keep their active-table tuple slot — only `removed` leaves it; XSD-only removed
  tokens stay outside the active enum tuple (*Rule 0011*).
- **No own spec table (XSD-only class, e.g. a concrete `<name>InstanceRef`)** — Step 1
  derives attributes from the XSD group, not a PDF table; the checklist stays all `[ ]`
  with no `# Spec verified: <RELEASE>` marker (*Rule 0002*). When fully synced from
  the XSD with no deviation, record provenance with `# XSD verified: <xsd-file>` (e.g.
  `# XSD verified: AUTOSAR_00052.xsd`) and flip method rows to `[x]`; `# XSD verified:`
  is used **instead of** `# Spec verified:` only when no PDF/markdown table exists for
  the class (*Rule 0002*).
- **Abstract class with own XML-bearing attributes** — Steps 5/6 are **not** N/A just
  because the class has no standalone element; it must own reusable
  `read<ClassName>`/`write<ClassName>` helpers that concrete subclasses call (*Rule
  0001.7*).

## The 6-column checklist (Rule 0002)

Every method gets one row in the 6-column form (`impl / docstring / test / reader /
writer / release`); the `release` column records the corpus the row's text came from.
See [checklist-examples.md](checklist-examples.md) for the standard, R4.3.1-fallback,
legacy-combine, and XSD-only stamped examples, the citation-source rules, and the
mutator/getter row convention. Full detail: *Rule 0002*.

## Common Mistakes / Red Flags — STOP

- **A `[x]` checklist with `reader`/`writer` still `[ ]`** — silent round-trip drop.
- **`getXxxs()` filtering the `elements` registry by `isinstance`** — use a dedicated
  typed list field (*Rule 0004*).
- **Asserting only `len(...) == n`** in the round-trip test — assert field values.
- **Chained `set(...).set(...)`** in reader/writer source (*Rule 0013*).
- **Double `readReferrable`** — a subclass re-reading `readReferrable` on top of its
  base helper → duplicate UUIDMgr registry entries (*Rule 0013.1*).
- **Flattened inherited members on a subclass** — the subclass's own spec table has
  fewer `Attribute` rows than the subclass has fields; the "extra" fields belong to the
  base-class table named in `Base`. Model that base and relocate the members
  (*Rule 0001.3*). A fully-`[x]` checklist + clean round-trip will not catch it.
- **Re-stamping by appending a second marker line** — on a drift or extension pass
  *replace* the existing marker; two markers fail the audit's STAMP check, and a
  marker over a `[ ]` row claims work that was never done (*Rule 0012.1*).
- **Class `Note` written into the `__init__` docstring** — the class-level `Note`
  belongs in the class docstring only; `__init__` carries inline per-attribute comments
  and no docstring (audit `DOC`; *Rule 0012.2.4*).
- **Recording a `naming`/`missing`/`type` deviation and leaving it** — to-fix:
  rename/retype/cover and **remove** the row (*Rule 0014*).
- **`T | None` / `list[…]` hints** — Python ≥ 3.8: `Optional[T]` / `List[T]` (*Rule 0003*).
- **Re-running Phase 0 on resume** — a todo file for the class already exists ⇒ the
  closure was confirmed; read the file and take the first row that owes work
  (*Rule 0017.1*).
- **Marking a todo row `[x]` before the commit exists** — the row records the commit
  hash; no commit, no `[x]` (*Rule 0017.2*).
- **Writing the todo file without the per-class 9-step sub-checklist** — the steps
  would exist only in the ephemeral session; the sub-checklist is written at file
  creation in Phase 0 and flipped per step (*Rules 0016.6, 0018.2*).
- **Claiming "9a passed" from anything but this session's output** — "tests present"
  read from file existence, a prior session's summary, or the todo row's prose are not
  evidence; quote the command output (*Rule 0026*).
- **Running only `audit_class.py` before a batch or deferred 9b ask** — the audit is
  one check of the class-scoped battery (*Rule 0026*). The inverse is also a
  violation: an unrelated whole-tree failure must not block stamping clean classes —
  scope the formatters to the batch's files.

| Rationalization | Reality |
|---|---|
| "No table in the newest corpus ⇒ skip it or treat it as XSD-only" | Search the older corpora before deciding (*Rule 0016.3*); a class with a table in any corpus is neither skipped nor XSD-only — it syncs from that corpus with marker `# Spec verified: <RELEASE>`. |
| "It is absent from the newest corpus — I'll stamp the base release like the others" | The marker and every row's `release` record the corpus the text was actually read from (*Rules 0002 / 0012.1*). |
| "Attribute absent from the newest table ⇒ remove it / edit the fixtures" | Documented in an older corpus and carried by fixtures ⇒ the combine case (*Rule 0019*): optional legacy member, dual `# Spec:` lines, accepted `legacy (…)` deviation. XSD-only but carried by a fixture ⇒ it stays modeled, recorded with the accepted `present in XSD, absent from PDF table rendering; kept …` code (*Rule 0015*). Never edit fixture `.arxml` files. |
| "Simple model — I'll implement then test" | A test written after mirrors the code, not the spec. Step 2 first. |
| "Reader/writer first, round-trip test after" | No failing round-trip ⇒ can't see dropped elements. Step 5 first. |
| "It's just docstrings, skip Step 4" | Drift is silent; the marker then certifies wrong wording (*Rule 0012*). |
| "The docstrings mostly look right — I'll just patch the ones that changed" | In-place patching leaves stale sentences on members you didn't re-read; wipe all docstrings first, then rewrite from the markdown (*Rule 0012.2.3*). |
| "Gets/Sets the X is close enough to the spec Note" | A paraphrase or truncation is a *Rule 0012.2* violation; copy the spec `Note` verbatim per member (inline comment + getter + setter) and diff it — no audit check sees a paraphrase. |
| "A `# type:` comment documents the member type just fine" | Verified classes annotate members directly (PEP 526) under the spec `Note`; `audit_class.py TYPE-COMMENT` fails a trailing `# type:` comment (*Rule 0003*). |
| "All the fields are typed and documented, spacing is cosmetic" | `audit_class.py SPACING` fails glued-together `__init__` blocks; the blank line after `super().__init__()` is still a 9b item (*Rule 0008*). |
| "The deviation is minor — stamp now, clear it later" | The marker is withheld while any to-fix deviation or placeholder remains; fix it and remove the row (*Rule 0014*, *Rule 0012.1*). |
| "The markdown table looks alphabetical, so `sequenceOffset` must be the real order — I'll reorder the class members to match" | Class member order follows the markdown/PDF displayed order exactly as rendered, alphabetical-looking or not; `sequenceOffset` only governs reader/writer XML order, never Python member order (*Rule 0001.11*). |
| "The provenance line lists the anchor releases — every intermediate is the same anyway" | Cite every release where the claim holds; a contiguous run of identical declarations may be written `FIRST-LAST` only after checking each release in the run — a line citing fewer releases than were verified is drift (*Rule 0011*). |
| "No table under the class name in an old corpus — that release contributes nothing" | Pre-split captions carry short names (`ConfigurationVariant`) and bodies render above captions; confirm per-literal rows in the table body before claiming absence (*Rule 0011*). |
| "The closure looks right, I'll skip the confirm gate" | Over/under-collection wastes every later step; present the set and let the user confirm (*Rule 0016.2*). |
| "Tests pass and the round-trip is clean — I can stamp and move on" | Those don't certify a class (Rule 0012.1); run Step 9b on the audit-less rows before stamping (*Rule 0006.1*). |
| "The row says steps 1-8 are done, so the batch 9b is just paperwork" | The row is a claim about a past session, not evidence about the file. 13 of Group16's 14 "done" rows had drifted. Re-run the class-scoped battery over every row first (*Rule 0026*). |
| "CI runs the type checker — I'll skip `ty` to save time" | `npm run ty` takes about a second and is part of the 9a battery; a red `ty` is a 9a failure (*Rule 0006*). |
| "The checklist block looks complete, so the class is covered" | Count the rows, not the block. Accessor rows typed inside `__init__` leave a complete-looking block covering one method (*Rule 0024*; `audit_class.py BLOCK`). |
| "The writer covers it, so the reader does too" | They are separate call sites and they drift apart — Group16's `VlanConfig` wrote `writeIdentifiable` and never read `readIdentifiable`, losing `S`/`T` on every round-trip (*Rule 0025*; `audit_class.py BASE`). |
| "The class already lives in `<Module>.py` — the existing location is evidence enough" | Physical location is not provenance; the spec `Package` row is (*Rule 0007*). `audit_class.py LOCATION` fails the class until the move is done. |
| "The package move is a separate cleanup — I'll sync in place and fix the location later" | Syncing in place re-stamps a Rule 0007 violation; the move is Step 1 work (*Rule 0007*). |
| "The class already has `# Spec verified:` stamped — I'll skip 9b" | The marker is the *output* of 9b, not a substitute; on re-sync/drift re-run the 9b checklist — a stale marker certifies nothing (*Rule 0006.1*, *Rule 0012.3*). |
| "It was verified months ago and the todo header says a quick check is enough" | The already-verified short-circuit needs an `audit_class.py` PASS in this session, a 6-column checklist and the five deviation checks; header prose is not evidence (*Rule 0017.1*, *Rule 0012.3*). |
| "I'll keep the queue in the conversation — writing a file is overhead" | The conversation dies with the session; the queue, order, roles, and Skip/XSD decisions are lost. The todo file is the queue (*Rule 0016.6*). |
| "Session died — I'll rebuild the queue by grepping the stamps" | Stamps carry no order/roles/Skip-XSD decisions; read `docs/plan/sync-todo/<ClassName>.md` instead (*Rule 0017.4*). |
| "The row died mid-class — no marker, so I'll start the class over from Step 1" | Checked steps are a record, not a claim to discard: audit first, then resume at the first open step; a FAIL re-opens the step its check maps to (*Rule 0017.1*). |
| "Context still feels fresh — I'll sync the next class in this session" | 9b verbatim diffs degrade silently under loaded context; one class per session (*Rule 0017.1*). |
| "I'll commit everything at the end of the whole sync" | A session death then loses every finished class's work; commit per class, right after 9a (*Rule 0017.2*). |
| "One todo for the class is enough — or I'll check them all at the end" | The step todos exist to expose a skipped/half-finished step in real time; batch-checking shows progress the work doesn't have. 9 todos, one check per finished step (*Rule 0018*). |
| "9b re-verifies everything anyway — I'll check off step todos as 'done' when the class finishes" | 9b verifies the class against the rules; step todos verify the workflow was walked. Step 9's todo completes only on 9b confirmation, the others at their own finish (*Rule 0018*). |
| "This row is basically one giant line already, I'll just note the confirmation elsewhere" | The side note is a workaround for a failed edit, not a fix; split the row into short-checkbox + separate-note shape and flip it in place (*Rule 0016.7*, *Rule 0017.4*). |
| "9a is clean — I'll write the marker now and the user can confirm later" | The marker is the output of 9b, never of 9a. No confirmation ⇒ deferred 9b: no marker, commit `(9b deferred)`, evidence on the Step 9 line (*Rule 0017.2*, *Rule 0012.1*). |
| "The user just confirmed 9b — I'll stamp it with the batch later" | Capture the confirmation the moment it arrives: write the marker and finish the class. Deferring is only for a confirmation not yet given (*Rule 0017.2*, *Rule 0017.4*). |
| "The user is away — the work stays uncommitted until they confirm" | Uncommitted work dies with the session. Commit it as deferred 9b with the evidence line; the batch ask confirms it (*Rule 0017.2*, *Rule 0026*). |

## References

- **Rules (self-contained):** `rules.md` in this skill folder — *Rule 0001*–*Rule 0046*;
  its table of contents lists every rule and sub-rule.
- **Checklist examples:** `checklist-examples.md` in this skill folder.
- **Audit script help:** `python .agents/skills/sync-autosar-class/audit_class.py --help`
  prints every check with its rule.
- **Skill evals:** `evals/evals.json` in this skill folder;
  `tests/test_scripts/test_sync_skill_docs.py` keeps this file, `rules.md` and the audit
  script consistent.
- Coding standards: `docs/development/coding_rules.md`.
- Spec markdown (primary — source of all text: `Note`, `Table N.M` id, table name): `autosar/<release>/markdown/` for every release under `autosar/` (newest first per `src/armodel/release.py`; `CP_TPS`/`FO_TPS` and the pre-split `AUTOSAR_TPS_*` corpora).
- Spec PDFs (opened only for the `p.NN` page number): `autosar/<release>/pdf/` — the same release as the markdown used.
- External PDF-only corpora (search only when no repo corpus carries the table): `../autosar_standard/Classic_Platform/Releases/<release>/01_Standard/*.pdf`, via `pdf_page.py --root` or a direct caption scan (Rule 0016.3 step 6).
- XSD ground truth: `src/armodel/validation/schemas/<release>/*.xsd`; release ↔ schema mapping in `src/armodel/release.py`.
