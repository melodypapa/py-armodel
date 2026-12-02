---
name: sync-autosar-class
description: Sync or extend an AUTOSAR model class in py-armodel against its PDF spec table. Use when the user says sync a class, implement a class to spec, add reader or writer coverage, update the class checklist, sync docstrings to the PDF, or continue or resume the class sync, or works on any class under src/armodel/models/M2/AUTOSARTemplates. Phase 0 confirms the class closure before the 9-step TDD loop. Do not use for non-AUTOSAR code or refactors with no spec change.
author: melodypapa
repository: https://github.com/melodypapa/py-armodel
license: MIT
metadata:
  version: "1.10.0"
  keywords:
    - AUTOSAR
    - model-class
    - spec-alignment
    - TDD
    - checklist
    - reader
    - writer
    - py-armodel
---

# Syncing an AUTOSAR Model Class (TDD)

## Core Principle

The AUTOSAR PDF spec table is the source of truth. Sync runs in **two phases**:

- **Phase 0 — Discovery & class closure (Rule 0016):** build the closure of related
  classes (parents + member types), confirm the collected set with the user, locate
  each one's spec source (markdown → PDF → missing), resolve missing classes
  interactively (skip / derive from XSD), and write the persistent sync todo list
  (`docs/plan/sync-todo/<InputClassName>.md`) — the queue survives session death.
- **Phase 1 — 9-step TDD per class (Rules 0001–0015, 0017–0018):** consume the queue
  one class at a time, **one class per fresh session** (Rule 0017). Two Red→Green
  pairs per class: model (2→3) and reader/writer (5→6). Write the failing test before
  the implementation. The 9 steps are mirrored into the session todo list — one todo
  per step, checked off the moment its step finishes (Rule 0018) — **and into the
  todo file itself: every queued class row carries a 9-step sub-checklist written
  at file creation (Phase 0) and flipped per step, so step progress survives
  session death (Rule 0016.6)**. Each class ends
  with a rule-compliance confirmation gate (Step 9b) before it is stamped, marked
  finished in the todo list, and committed to the feature branch. All rows `[x]` in
  the todo list = the sync is finished.

Set the release before parse/write:

```python
document = AUTOSAR.getInstance()
document.setARRelease('R23-11')
```

Detailed rules live in **`rules.md`** (*Rule 0001*–*Rule 0026*); this skill is
self-contained (no external rules document). Each step below points into `rules.md` for
the detail — do not re-derive it here.

## When to use / NOT to use

**Use** when syncing, implementing, or extending a model class under
`src/armodel/models/M2/AUTOSARTemplates/` against its PDF spec table.

**Not for:** non-AUTOSAR classes; reader/writer-only refactors with no spec change;
trivial edits that don't touch the class's spec contract.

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
3. **Locate spec source** for each closure class: markdown first
   (`grep "Table N.M: K" autosar/R23-11/markdown/AUTOSAR_*_TPS_*.md`), then the
   R23-11 PDF, then the **R4.3.1 fallback** (`grep "Table N.M: K"
   autosar/R4.3.1/markdown/AUTOSAR_TPS_*.md` — pre-split naming, no platform
   prefix), then mark `missing`. A class found **only** in the R4.3.1 corpus syncs
   end-to-end against R4.3.1: marker `# Spec verified: R4.3.1` and `release = R4.3.1`
   on every checklist row (Rules 0002 / 0012.1 / 0016.3).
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
   or drift (Rule 0012.3).
   **"Exists" is not a stamp** — a member type that exists but is a stub (no marker,
   or fields/literals don't match its own table) is queued for the same pass like a
   missing class (Rule 0001.10 / 0016.4).
6. **Write the sync todo list file** (Rule 0016.6): persist the confirmed queue to
   `docs/plan/sync-todo/<InputClassName>.md` — one row per queued class, **each
   row carrying its 9-step sub-checklist (all `[ ]`, names per Rule 18.1, written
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
  re-running it re-asks the interactive gates for nothing). Read the todo file and
  take the **first row still `[ ]`**. Then, **before Step 1, run `audit_class.py
  <Class>`** — a FAIL means the class is stale under the current bar (drift, Rule
  0012.3), so run the full 9-step workflow; the same audit is required before honoring
  any short-circuit on an already-stamped class. Then run the 9-step workflow for that
  one class. If the file does not exist, run Phase 0 first.
- **One class per session.** Never sync two classes in one session, even when the
  context still feels fresh — the 9b verbatim-diff work degrades silently under a
  loaded context. After a class finishes (below), stop and tell the user to start
  a new session. Sole exception — **autonomous mode (Rule 0017.5)**: when the user
  asks the sync to run automatically, the orchestrator chains classes via isolated
  per-class subagents and skips only the between-class pause; the 9b confirmation
  stays mandatory for every class, in every mode.
- **Mirror the 9 steps into the session todo list (Rule 0018).** After taking the
  `[ ]` row and before Step 1, create **9 session todos — one per workflow step**
  (`Step 1 — Sync members & description from spec` … `Step 9 — Verify (9a) +
  confirm (9b)`). Mark each `in_progress` when the step begins and `completed`
  **the moment that step finishes** — one completed step = exactly one newly
  checked todo item, **and in the same action flip the matching step checkbox in
  the todo file's per-class 9-step sub-checklist** (Rule 0016.6 — written at file
  creation; the file is the durable record, the session todos the live display).
  Never merge steps into fewer todos, never batch-check.
  N/A steps (e.g. 5/6 for a standalone `AREnum`) complete with the N/A reason.
  Step 9's todo completes only after the 9b user confirmation. All 9 completed —
  in the session todos **and** in the file's sub-checklist — is
  a precondition of the per-class commit (Rule 0017.2).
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
- **Termination:** after marking a row `[x]`, if **every** queue row is `[x]`, the
  sync is **finished** — report the summary (classes, commits, deviations). No
  further session needed. Any `[ ]` left → next session picks it up.

## The stamp is the review gate

A class counts as **reviewed/synced ONLY** when its source carries the
`# Spec verified: <RELEASE>` marker — or, for an XSD-only class, the
`# XSD verified: <xsd-file>` marker (Step 8 / Rule 0012.1). `<RELEASE>` is the release
of the corpus the class was synced from — `R23-11` (the `CP_TPS`/`FO_TPS` corpus) or
`R4.3.1` (the pre-split corpus, used when the class has no R23-11 table — the
Rule 0016.3 fallback). These markers are the
provenance signal — nothing else (a fully-`[x]` checklist, passing tests, or a clean
round-trip) certifies a class as reviewed.

- **Audit before honoring the marker.** The marker is proof of a 9b pass under *some*
  bar, not the current one. Before skipping a stamped class, run `audit_class.py
  <Class>`; a FAIL (legacy/5-column checklist, missing base reader/writer call, rows ≠
  methods) means it is not synced under the current bar → treat as drift and run the
  full workflow. This is the entry-time gate (Rule 0017.1) that keeps stale classes out
  of 9b.
- **Has the marker** → the class has been synced. Treat its fields, checklist,
  docstrings, and reader/writer coverage as authoritative. Re-run the workflow only when
  the spec changes (Rule 0012.3 drift) or when extending the class. A **legacy 4-column
  checklist** (method rows ending at the `test` column — no reader/writer/release
  columns) forces a full re-run too: the stamp certifies the old bar only (*Rule 0023*).
  Its stale `# Spec verified:` / `# XSD verified:` marker is **removed at session start**
  and re-written only by the fresh 9b confirmation.
- **No marker** → the class has **not** been reviewed. Sync it **from the beginning**:
  run the full 9-step workflow starting at Step 1, with the failing model test first
  (Step 2). Do **not** trust pre-existing fields/checklist/docstrings — they may be
  fabricated or stale (Rule 0001.3 shape-3 detector; the Rule 0002 field-to-spec
  cross-check is the gate, in both directions).
- **Exception — no own spec table (XSD-only class):** a class whose attributes exist
  **only** in an XSD (no PDF/markdown table) legitimately carries no `# Spec verified:
  <RELEASE>` marker. When fully synced from the XSD with **no deviation**, it carries
  **`# XSD verified: <xsd-file>`** (e.g. `# XSD verified: AUTOSAR_00052.xsd`) with
  method rows `[x]` — treat it like a `Spec verified` class. Rows stay all-`[ ]` only
  if the class was **not** yet synced. `XSD verified` replaces `Spec verified` **only**
  when the class's information is XSD-exclusive; if a PDF/markdown table exists, use
  `# Spec verified: <RELEASE>` (PDF authoritative, Rule 0015). It is *not*
  "unreviewed" — confirm the exception before treating a marker-less class as
  sync-from-scratch.

## Input

**Required:** `ClassName`. From it, locate:

| Artifact | Path |
|---|---|
| source | `src/armodel/models/M2/AUTOSARTemplates/<pkg>/<ClassName>.py` (leaf package → `<pkg>.py`; non-leaf package with subpackages → `<pkg>/__init__.py`. See Rule 0007) |
| model test | `tests/test_armodel/models/M2/AUTOSARTemplates/<pkg>/test_<ClassName>.py` → `class Test<ClassName>` — pairs 1:1 with source `<ClassName>.py` (Step 2) |
| parser test | `tests/test_armodel/parser/test_*.py` → `class Test*` (load with `ARXMLParser`, assert model fields; Step 5) |
| writer test | `tests/test_armodel/writer/test_*.py` → `class Test*` (set → save → reload round-trip; Step 5) |
| spec markdown | `grep "Table N.M: <ClassName>" autosar/R23-11/markdown/AUTOSAR_*_TPS_*.md` — **primary source for all text**: `Note` (→ docstrings), `Attribute`/`Base`, `Table N.M` id, table name (via filename). Covers **both** `CP_TPS` (Classic) and `FO_TPS` (Foundation); a class with **no** R23-11 table falls back to `grep ... autosar/R4.3.1/markdown/AUTOSAR_TPS_*.md` (pre-split naming — no `CP_`/`FO_` prefix; Rule 0016.3) |
| spec PDF | `autosar/R23-11/pdf/AUTOSAR_*_TPS_*.pdf` (R4.3.1 fallback: `autosar/R4.3.1/pdf/AUTOSAR_TPS_*.pdf`) — **opened only to read the page number** (`p.NN`); the markdown carries no page numbers |
| page-number script | `python .claude/skills/sync-autosar-class/pdf_page.py <ClassName>` — **the only way to get `p.NN`**. Scans every `autosar/R*/pdf/*.pdf` (R23-11, R4.3.1, R4.4.0, …) and prints one line per match: `<release>/<pdf> | Table N.M: <ClassName> | p.<page>`. `--pdf PATH` searches one PDF (any path); `--table <N.M>` searches by table id; the per-PDF index is cached (`.pdf_table_cache.json` at the repo root, keyed by the PDF's mtime) and `--refresh` rebuilds it after corpus updates. Use it in Steps 1/4 whenever the `# Spec:` line needs `p.NN` |
| deviation records | the project deviation tracker (format in *Rule 0014*) |
| XSD ground truth | per synced release: `autosar/R23-11/xsd/AUTOSAR_00052.xsd` · `autosar/R4.3.1/xsd/AUTOSAR_00044.xsd` |
| **pre-stamp audit script** | `python .agents/skills/sync-autosar-class/audit_class.py <ClassName> [<ClassName> ...]` — **the mechanical gate for the checks a 9b reviewer cannot eyeball reliably**: `BLOCK` (checklist is one contiguous run above `__init__`, no rows scattered in the class body), `ROWS` (block rows == methods, source order, AST), `BASE` (the reader/writer entry point calls a base helper — directly or within 3 delegations — so `S`/`T`/UUID/`SHORT-NAME-FRAGMENTS` round-trip; a miss on a *confirmed* `read<Cls>`/`write<Cls>` fails, a miss on a name-matched guess only warns), `CITATION` (the `# Spec:` table id really exists in the cited document and is captioned for this class — table ids are unique only *per document*), `SPACING` (`__init__` attribute blocks blank-line separated, Rule 0008 — invisible to the AST and to every formatter), `DOCTAIL` (an `atp.`/`Stereotypes:` tail on the `__init__` comment also reaches the accessor docstrings, Rule 0012.2.5.3; dropped `xml.*` plumbing only warns), `DOC` (no `__init__` docstring), `SPECLINE` (`# Spec:` in Rule-0002 form), `SPEC-BASE` (the model class derives the most-derived base named by the cited table's Base row — an under-derived class silently drops the inherited SHORT-NAME/LONG-NAME from its XML; late-bound `__bases__` rebinding is honored; Rule 0001.2), `STAMP` (exactly one marker, present iff all rows `[x]`), `MEMBER` (the reader/writer entry point reaches every aggregated member class's helper — members derived from the model AST incl. mixin class-level members like `VariationPointCapable.variationPoint`; value-carried types and helper-less inline-emitted members are exempt/warn, Rule 0001.7), `WRITE-ORDER` (the writer emits schema elements in the XSD group's `xsd:sequence` order — same-class helper calls followed to depth 2; Rule 0029). `--all` sweeps the tree, `--file` narrows the search, `--json` is machine-readable. Exits 1 on any `FAIL`; `WARN`/`INFO` never fail the run. **Run it at Step 7 and again at 9a** (*Rules 0024–0026*) |

### The 9-step workflow (TDD, per class)

Runs once per class in the queue built by Phase 0 (Rule 0016), inside the session
loop above. Two Red→Green pairs: **2→3** (model) and **5→6** (reader/writer). Do
not write the implementation before its failing test. Each step is tracked as its
own session todo — created as a set of 9 before Step 1, checked off one at a time
as each step finishes (*Rule 0018*).

| Step | What | Rules | Phase |
|---|---|---|---|
| 1 | Sync members & description from the PDF by class name | 0001 (§§1.1–1.5, 1.11), 0007, 0015 | — |
| **2** | **Write the model class unit test** | 0006 | **Red** |
| **3** | **Implement the model class** | 0001 (§§1.6, 1.8, 1.10), 0003, 0004, 0005, 0008, 0009, 0010, 0011, 0022 | **Green** |
| 4 | Sync description — **wipe all old docstrings**, rewrite from markdown | 0012 (§§2–4; 2.5.3 keeps the `Tags:` tail verbatim) | — |
| **5** | **Write the reader/writer round-trip test** | 0006, 0025 | **Red** |
| **6** | **Update the parser (reader) & writer** | 0001 (§1.7), 0013, 0025 | **Green** |
| 7 | Update checklist comment (`# Spec:` + rows; **marker deferred to 9b**) | 0002, 0024 | — |
| 8 | Deviations ⇒ no `# Spec verified:` stamp | 0001 (§1.9), 0012 (§1), 0014 | — |
| 9 | Verify (9a) + confirm (9b) ⇒ **write `# Spec verified:`** | 0006, 0006.1, 0022, 0026 (batch 9b) | — |

**Essence per step** (full detail in `rules.md`):

- **1** — Extract `Note`/`Base`/`Attribute` rows in displayed order; confirm Class-vs-Enumeration header. Run `python .claude/skills/sync-autosar-class/pdf_page.py <ClassName>` for the `p.NN` page (the PDF is opened only for the page number — always via the script). *Rule 0015* arbitrates XSD-vs-PDF/markdown attribute conflicts (the PDF/markdown table wins — model nothing the PDF lacks).
- **2** — `test_initialization` (defaults), `test_get_set_*` (round-trip + **None no-op**), `create*`/`add*` (append, duplicate returns existing). Abstract class → test `__init__` + base accessors via a concrete subclass.
- **3** — Most-derived base from the `Base` chain; dedicated typed-list fields for `*` `aggr` (never registry filters); `createXxx(short_name)` for **every** child whose model MRO reaches `Referrable` (`issubclass(Child, Referrable)` — includes `MultilanguageReferrable`/`Identifiable`), `addXxx`/`setXxx` only for children with no short name (*0001.6*); collect referenced missing classes and report in Step 8 (don't block). Enum (`AREnum`) → literals, not accessors. Every `self.<member>` creation in `__init__`/`clear` is a PEP 526 annotated assignment carrying the quota shape — `Optional[T]` (single-valued `0..1`/`1`) / `List[T]` (`0..*`) — matching the getter return type (*0022*; exemptions: property/setter bodies, mixin class-level defaults per *0020/0021*). For constrained literal classes (docstring `xml.xsd.pattern`), declare `PATTERN` from the XSD facet (Rule 0028).
- **4** — **Wipe first, then rewrite.** Remove **all** existing docstrings — the class docstring, every method docstring (`__init__`, getters, setters, `create*`/`add*`), and every inline `__init__` member comment — so no stale wording survives a re-sync on renamed/removed/overlooked members (*Rule 0012.2.3*); keep the code, the `# Spec:` checklist block, and placeholder comments. Then copy the spec `Note` **verbatim from the markdown** into the **class docstring** (the class-level `Note` — **not** into `__init__`, which has no docstring), inline `__init__` **comments**, and getter/setter docstrings (page number via `pdf_page.py`, above); guarded setters append the None-no-op sentence. `__init__` members are declared as **PEP 526 annotated assignments** directly under their note comment — `self.foo: Optional[T] = None` / `self.foo: List[T] = []` — **never** a trailing `# type:` comment (*Rule 0003*).
- **5** — Reader/writer tests live in **their own folders** (`tests/test_armodel/parser/`, `.../writer/`, both `class Test*`), not the per-class mirror. Assert **field values**, not just `len(...) == n`; add an empty-wrapper-list case.
- **6** — After updating parser & writer, the class's round-trip must pass with the XSD validation gates ON (writer `save` and parser `load` validate against the bundled release schema, Rule 0027) — a shape the round-trip accepts but the schema rejects is a defect, never a `validate: False` opt-out. Reader populates via mutators (`readXxx`→`set/create/addXxx`), writer reads via getters (`writeXxx`→`getXxx`); cover wrapper lists + polymorphic five-place dispatch; **no chained mutator calls**. All types form matched name pairs across layers — model `setX`/`getX`, structure `readX`/`writeX`, element `getX`/`setX`, leaf `getChildElementOptional<T>`/`setChildElementOptional<T>` (*Rule 0013.2*); a cross pair (`setX1` ↔ `getX2`) is incorrect. The entry point that builds the class must also call **one base reader/writer helper** for an ancestor, or the inherited level is silently dropped — `readARObject`/`writeARObject` for `ARObject`, `readReferrable`/`writeReferrable`, `readIdentifiable`/`writeIdentifiable` (*Rule 0025*). Rule 0013.1 forbids calling it **twice**; this is the other direction — **zero** calls is just as wrong, and it is the one that passes every test while losing `S`/`T`.
- **7** — One row per method, source order, all `[x]`, 6-column format below (the last column is the per-row `release`). The rows live in **one contiguous block above `__init__`** — never as comments inside the constructor, where a `[x]`-everywhere file still reads as complete while proving nothing (*Rule 0024*). Writes the `# Spec:` line + method rows **only** — the `# Spec verified:` marker is added in Step 9b, never here. Finish by running `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`; `BLOCK`/`ROWS` must be clean.
- **8** — Record deviations; the `# Spec verified:` marker (added in 9b) is **withheld** while any placeholder/deviation remains; report the Step-3 referenced classes here.
- **9** — **(9a automated)** `pytest` + `flake8` + `ruff check` + `black-check` + the member-annotation gate test (`uv run pytest tests/test_armodel/models/test_member_annotations.py`, *0022*) + the set-based script + `audit_class.py <ClassName>` (*0024–0026*) + a lossless integration round-trip (`npm run flake8` / `ruff-check` / `black-check` are the cross-platform forms). **Stop on any failure.**
  **(9b confirm — gate)** then present the **complete pre-stamp** rule-compliance checklist covering every check automation is blind to:
  - element kind + every spec attr modeled (*0001.1*), most-derived base (*0001.2* — mechanically by `SPEC-BASE`), no fabrication/flattening + PDF-typed fields (*0001.3*)
  - **Kind-suffix naming** `ref`→Ref/Refs·`tref`→TRef·`iref`→IRef/IRefs + singular `*`→plural (*0001.5*), create/set/add shape (*0001.6* — `issubclass(Child, Referrable)` ⇒ `createXxx(short_name)`; the `CREATE` audit warning flags `addXxx`/`setXxx` for a short-name child), **reader+writer coverage** for every kept attr (*0001.7*)
  - **member order** — class member/accessor/checklist order matches the markdown/PDF displayed row order, and reader/writer XML element order matches XSD `sequenceOffset`, checked independently (*0001.11*)
  - docstrings = spec `Note` **verbatim by diff** (*0012* **and** *0001.4* — every attribute's inline `__init__` comment + getter docstring + setter docstring must be the spec `Note` copied verbatim, not a "Gets/Sets the…" paraphrase or a truncated summary that drops the spec's full sentence; the `Tags:`/`Stereotypes:` tail is part of the verbatim `Note` and stays, at every level, *0012.2.5.3*)
  - **blank line between every `__init__` attribute block** (*0008* — Black/ruff don't enforce a minimum, so glued-together fields pass every 9a check; verify by eye or AST audit)
  - **quota shape vs spec multiplicity** — every member's `Optional`/`List` annotation matches the table's multiplicity column (single-valued `0..1`/`1` → `Optional[T]`, `0..*` → `List[T]`), checked by eye since the *0022* gate test verifies form only (*0022*)
  - deviations resolved/removed (*0014*), stamp decision (*0012.1*) — and get explicit user confirmation; **when all pass, write the `# Spec verified:` marker in this step (9b)** — never in Step 4/7/8. Fix & re-present on any failure (*Rule 0006.1* has the full checklist). **Then finish the class per Rule 0017**: commit to the feature branch, flip the todo row to `[x]` with the commit hash, and stop the session (or, if all rows are `[x]`, report the sync complete).
  - **Confirming a batch/deferred 9b?** Audit **every** row in the batch against source *before* confirming any of them, and send each `FAIL`ing row back through the steps it implicates rather than straight to the stamp (*Rule 0026*). A row's "steps 1-8 done" prose is a claim about a past session, not evidence about the file in front of you.

**Workflow adaptations** (which steps still apply):

- **`AREnum`** — Step 2 tests member presence/values + instantiability
  (`MyEnum().setValue(MyEnum.MEMBER)`); Steps 5/6 are **N/A for a standalone enum** —
  it has no own XML element, so it is serialized as an attribute value on a *consuming*
  class and round-tripped there (*Rules 0010–0011*).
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

```
# ClassName method parity checklist:
# Spec: AUTOSAR_<Platform>_TPS_<Template>.pdf, Table X.Y, p.NN
# Spec verified: <RELEASE>
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
# [x] createFoo    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
# [x] getFoos      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
# [x] setBar       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
# [x] getBar       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
```

The `release` column records the AUTOSAR release whose spec table supplied that row's
text — `R23-11`, or `R4.3.1` for a fallback class:

```
# CanTpChannelModeType method parity checklist:
# Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 6.200, p.389
# Spec verified: R4.3.1
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
# [x] setAddressingFormat [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# [x] getAddressingFormat [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
```

Checklists stamped before the `release` column existed gain it on their next
sync/drift pass (Rule 0012.3).

**Combine case — legacy attribute from an older corpus (Rule 0019).** If the class
**has** a target-release table but an individual attribute is absent from it while
documented in an older verified corpus (e.g. R4.3.1), do **not** switch the class and
do **not** remove the attribute: merge it as an optional legacy member (full
reader/writer coverage, docstrings verbatim from the older table) with **one `# Spec:`
line per corpus** in the unified format `# Spec: <RELEASE>/<pdf name>, Table N.M, pages
(RELEASE)`, mixed per-row `release` values, and an accepted
`legacy (<OLDER> Table N.M, pp.X-Y); removed in <TARGET>` deviation row — subject to
explicit user confirmation at 9b. Never edit integration fixtures to force either
outcome:

```
# ReferenceBase method parity checklist:
# Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.14, p.72 (R23-11)
# Spec: R4.3.1/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.5, pp.54-55 (R4.3.1)
# Spec verified: R23-11
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] getIsGlobal           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
# [x] setIsGlobal           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# ...all other rows carry release R23-11...
```

**XSD-only class (no PDF/markdown table) — `# XSD verified:` variant.** Use
`# XSD verified: <xsd-file>` (e.g. `# XSD verified: AUTOSAR_00052.xsd`) **instead of**
`# Spec verified: <RELEASE>`. "No PDF/markdown table" means no `Class`/`Enumeration`
table in the synced release's corpus (`autosar/R23-11` `CP_TPS`/`FO_TPS`, or
`autosar/R4.3.1` — checked only after the R23-11 lookup fails, Rule 0016.3) — an
Adaptive-Platform class whose upstream document is outside the corpus (e.g.
`CAN-XL-PROPS`, upstream `AUTOSAR_AP_TPS_SystemDesign`) counts as XSD-only; name the
upstream document in the `# Spec:` line when known (omit it for e.g. a concrete
`<name>InstanceRef` backed only by an XSD group). In place of a PDF page (`p.NN`),
cite the class's **XSD line number** — the `<xsd:complexType … name="…">` line (or
the `<xsd:group …>` line for a group-only class), found with
`grep -n 'name="<CLASS-NAME>"' autosar/<release>/xsd/<xsd-file>` (e.g.
`autosar/R23-11/xsd/AUTOSAR_00052.xsd`). Apply it only
when there is no PDF/markdown table for the class; cross-check every attribute against
the XSD first, and withhold the marker if any deviation remains (Rule 0001.9):

```
# ClassName method parity checklist:
# Spec: AUTOSAR_AP_TPS_SystemDesign (AdaptivePlatform), class CAN-XL-PROPS, AUTOSAR_00052.xsd line 16295 (XSD-only; no own table in repo corpus)
# XSD verified: AUTOSAR_00052.xsd
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
# [x] setFoo       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
# [x] getFoo       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
```

The `release` column carries the release of the XSD used (`AUTOSAR_00052.xsd` →
`R23-11`, `AUTOSAR_00044.xsd` → `R4.3.1`).

**Citation source:** the `# Spec:` table name, `Table N.M` id, and `Note` text come from
the **markdown** (`autosar/R23-11/markdown/AUTOSAR_*_TPS_*.md` — covers `CP_TPS` and `FO_TPS`;
a class with no R23-11 table cites the R4.3.1 fallback corpus `autosar/R4.3.1/markdown/...`,
Rule 0016.3);
only the `p.NN` **page** is read from the **PDF** (`autosar/R23-11/pdf/...` — look it up with
`pdf_page.py <ClassName>`) — the markdown carries no page numbers. In the `# Spec:` line,
`<Platform>` is `CP` (Classic) or `FO` (Foundation), taken from the spec markdown filename
(R4.3.1 filenames carry no platform segment — `AUTOSAR_TPS_<Template>.pdf`). The
`<RELEASE>` in the marker and every row's `release` column record the corpus the text
was actually read from — `R23-11` or `R4.3.1`, never mixed up.

`reader [x]` on the **mutator** row (reader's `readXxx` calls `setXxx`/`createXxx`/
`addXxx`); `writer [x]` on the **getter** row (writer's `writeXxx` calls `getXxx`);
`[—]` for no-XML members (`__init__`, `atpDerived`, convenience properties). An `AREnum`
class has `# (no methods)` and reader/writer coverage is the enum value form. Full
detail: *Rule 0002*.

## Common Mistakes / Red Flags — STOP

- **Routing a no-R23-11-table class to Skip/XSD-only without checking the R4.3.1 corpus** —
  the fallback (`autosar/R4.3.1/markdown/AUTOSAR_TPS_*.md`) is a **mandatory** locate-spec
  step before `missing` is declared (*Rule 0016.3*).
- **Syncing from the R4.3.1 corpus but stamping `R23-11`** (or vice versa), or leaving the
  per-row `release` column off — the marker and every row's release must record the corpus
  that actually supplied the text (*Rules 0002 / 0012.1*).
- **Removing a legacy attribute that is documented in an older verified corpus while
  integration fixtures carry its element** — that is the combine case: merge it per
  *Rule 0019* (optional member, dual `# Spec:` lines, `legacy (…)` accepted deviation).
  The class-scoped 16.3 fallback does **not** apply, and fixture `.arxml` files are
  never edited to force a removal.
- **Implementing before the test** (model 2→3, reader/writer 5→6).
- **`getXxxs()` filtering the `elements` registry by `isinstance`** — use a dedicated
  typed list field (*Rule 0004*).
- **Stamping `# Spec verified:` while a placeholder/deviation remains** (Step 8).
- **A `[x]` checklist with `reader`/`writer` still `[ ]`** — silent round-trip drop.
- **Asserting only `len(...) == n`** in the round-trip test — assert field values.
- **Chained `set(...).set(...)`** in reader/writer source (*Rule 0013*).
- **Double `readReferrable`** — `readImplementationProps` called both, or a subclass
  re-reading `readReferrable` on top of its base helper → duplicate UUIDMgr registry
  entries (*Rule 0013.1*).
- **Never calling the base reader/writer helper at all** — the mirror of the above, and
  the quieter one: the class parses, the tests pass, and the round-trip simply loses
  `S`/`T` (plus `SHORT-NAME-FRAGMENTS` at `Referrable`, `UUID`/`ADMIN-DATA`/`CATEGORY` at
  `Identifiable`). A writer that calls `writeIdentifiable` does **not** prove the reader
  does — check both sides separately (*Rule 0025*; `audit_class.py BASE`).
- **Checklist accessor rows typed inside `__init__`** instead of in the block above it —
  every row still reads `[x]`, the block still shows a complete `__init__` row, and the
  whole suite passes while the checklist certifies nothing. Group16 lost 6 classes to
  this shape in one pass (*Rule 0024*; `audit_class.py BLOCK`/`ROWS`).
- **Trusting a todo row's "steps 1-8 done" prose** — it describes a past session's
  intent, not the file in front of you. Before confirming a batch/deferred 9b, audit
  every row against source; in Group16 13 of 14 such rows had drifted, and the summaries
  concealed all of it (*Rule 0026*).
- **Recording a `naming`/`missing`/`type` deviation and leaving it** — to-fix: rename/
  retype/cover and **remove** the row (*Rule 0014*).
- **`T | None` / `list[…]` hints** — Python ≥ 3.8: `Optional[T]` / `List[T]` (*Rule 0003*).
- **`__init__` attribute blocks glued together with no blank line between them** — Black
  and ruff's `E303` only cap the *maximum* blank lines, never a *minimum*, so a class
  passes every 9a check (pytest/flake8/ruff/black-check) with its fields glued together;
  this is invisible to automation and must be checked by eye during 9b (*Rule 0008*).
- **Flattened inherited members on a subclass** — the subclass's own spec table (`Attribute`
  column) has fewer rows than the subclass has fields; the "extra" fields live in a *separate
  base-class table* named in `Base`. Model that base class and relocate the members there;
  reduce the subclass to its own attributes (*Rule 0001.3*). A fully-`[x]` checklist + clean
  round-trip **will not** catch this — the field-to-spec cross-check is the gate.
- **Reordering class members/checklist rows to XSD `sequenceOffset` because the markdown
  table's row order looks alphabetical** — the markdown/PDF displayed order (even a
  page-split, alphabetical-looking render) is still the class member order (*Rule
  0001.11*); `sequenceOffset` governs **only** the reader/writer XML element order. These
  are two independent orders — fixing one by copying the other is the violation.
- **Locating specs / building the queue before the user confirms the collected closure** —
  Phase 0 step 2 is a membership gate, not a nicety; over- or under-collection silently
  corrupts the whole queue (*Rule 0016.2*).
- **Stamping `# Spec verified:` (or advancing to the next class) straight after the
  automated checks pass** — Step 9b is a confirmation gate for the rules automation is
  blind to (field↔spec both directions, verbatim docstrings, no fabrication/flattening,
  reader+writer coverage, member order, **package location & file shape per Rule 0007**);
  present the summary and get user sign-off first
  (*Rule 0006.1*).
- **Trusting a pre-existing `# Spec verified:` stamp and skipping 9b** — the marker is
  the *output* of 9b, not a substitute for it; on any re-sync/drift pass, re-run the full
  9b checklist before re-stamping (*Rule 0006.1*, *Rule 0012.3*).
- **Re-stamping by appending a second marker line** — stamping is one action, taken once
  in 9b. On a drift/extension pass, *replace* the existing `# Spec verified:` line rather
  than adding another: a block with two markers fails the audit's STAMP check, and a
  marker sitting over a `[ ]` row claims work that was never done (*Rule 0012.1*).
- **Class `Note` written into the `__init__` docstring** — the class-level `Note` belongs
  in the **class docstring** only; `__init__` carries inline per-attribute comments and
  **no docstring** (Rule 0012.2.4 / 0012.2.5.2).
- **Patching docstrings in place instead of wiping first** — a re-sync that edits only
  the docstrings it happens to re-read leaves stale old-release wording on renamed,
  removed, or overlooked members. Remove **all** docstrings (class + method + member
  comments) before writing the new ones from the markdown (*Rule 0012.2.3*).
- **Paraphrasing or truncating an attribute `Note`** — writing "Gets the X" / "Sets the
  X" in front of (or instead of) the spec `Note`, or a shortened summary ("Global
  reference to find an element…") that drops the spec's full sentence, is a *Rule 0001.4*
  violation even when the field/getter/setter/reader/writer are all correct. Tests,
  black, and ruff cannot catch it — diff every member docstring against its spec `Note`
  verbatim during 9b. This applies to **every** class in the queue, including unstamped
  member types consumed by a stamped class.
- **Trailing `# type:` comments instead of PEP 526 annotated members** — declaring a
  member as `self.foo = None  # type: Optional[T]` (or `= []  # type: List[T]`) instead of
  an annotated assignment `self.foo: Optional[T] = None` (or `self.foo: List[T] = []`)
  directly under its spec-`Note` comment is a *Rule 0003* violation even when the
  getter/setter signatures are correct; no automation catches it — check every
  `__init__` member's declaration form during 9b.
- **Keeping the queue only in the conversation** — the sync map that lives in
  conversation dies with the session, taking the Skip/XSD decisions and queue order
  with it. The queue lives in `docs/plan/sync-todo/<InputClassName>.md` (*Rule 0016.6*).
- **Re-running Phase 0 on resume** — a todo file for the class already exists ⇒ the
  closure was confirmed; read the file and take the first `[ ]` row. Re-running Phase 0
  re-asks the interactive gates for nothing (*Rule 0017.1*).
- **Re-deriving the queue from `# Spec verified:` stamps instead of reading the todo
  file** — stamps carry no queue order, no roles, no Skip/XSD decisions (*Rule 0017.4*).
- **Syncing a second class in the same session** — "context still feels fresh" is not
  evidence; the 9b verbatim diffs degrade silently under a loaded context. One class
  per session, then stop (*Rule 0017.1*).
- **Marking a todo row `[x]` before the commit exists** — the row records the commit
  hash; no commit, no `[x]`. Deferring the commit to "the end of all classes" loses a
  session's work when it dies (*Rule 0017.2*).
- **Merging the 9 steps into fewer session todos, or batch-checking them** —
  "Steps 2+3 model TDD" as one todo, or checking several step todos at once after
  the fact, hides a skipped/half-finished step until 9b or never. One step = one
  todo, checked the moment the step finishes (*Rule 0018*).
- **Writing the todo file without the per-class 9-step sub-checklist** — or
  deferring it to "when the first class starts" — recreates the original failure:
  the steps exist only in the ephemeral session and vanish on session death. The
  sub-checklist is written at file creation in Phase 0 and flipped per step
  (*Rules 0016.6, 0018.2*).
- **Appending the Step 1 finding / deviation write-up to the same line as the
  class-row checkbox** — the resulting line is long and markup-heavy, which makes
  exact-line edits unreliable and a failed checkbox toggle tends to get "fixed"
  with an out-of-band note instead of the row itself. Keep the checkbox line to
  role · source · table; put the write-up on a separate bullet underneath
  (*Rule 0016.7*).
- **Recording a class's confirmed/finished status in a side note ("Confirmed
  Status", "Batch confirmation") instead of flipping its row's checkbox and
  Step 9 line** — the row is the single source of truth for the resume/
  termination check (17.3); a side note is a workaround for a failed edit, not a
  fix for it (*Rule 0017.4*).
- **Writing `9b DEFERRED to batch stamp` (or similar) on the Step 9 line** —
  capture the user's confirmation the moment it is given; deferring it just
  creates a backlog of rows that need a later cleanup pass (*Rule 0017.2/17.4*).

| Rationalization | Reality |
|---|---|
| "No R23-11 table ⇒ skip it or treat it as XSD-only" | Check the R4.3.1 corpus first (*Rule 0016.3*); a class with an R4.3.1 table is neither skipped nor XSD-only — it syncs from R4.3.1 with marker `# Spec verified: R4.3.1`. |
| "Attribute absent from the R23-11 table ⇒ remove it / edit the fixtures" | If the attribute is documented in an older verified corpus and fixtures carry its element, that is the combine case (*Rule 0019*): merge as optional legacy member with dual `# Spec:` lines and the accepted `legacy (…)` deviation — and never edit fixture `.arxml` files. |
| "Simple model — I'll implement then test" | A test written after mirrors the code, not the spec. Step 2 first. |
| "Reader/writer first, round-trip test after" | No failing round-trip ⇒ can't see dropped elements. Step 5 first. |
| "It's just docstrings, skip Step 4" | Drift is silent; the marker then certifies wrong wording (*Rule 0012*). |
| "The docstrings mostly look right — I'll just patch the ones that changed" | In-place patching leaves stale sentences on members you didn't re-read; wipe all docstrings first, then rewrite from the markdown (*Rule 0012.2.3*). |
| "Gets/Sets the X is close enough to the spec Note" | A paraphrase or truncation is a *Rule 0001.4* violation the automation can't catch; copy the spec `Note` verbatim per member (inline comment + getter + setter) and diff it. |
| "A `# type:` comment documents the member type just fine" | Verified classes annotate members directly (PEP 526) under the spec `Note`; trailing `# type:` comments on bare assignments are a *Rule 0003* violation. |
| "All the fields are typed and documented, spacing is cosmetic" | Black and ruff never enforce a *minimum* blank-line count, so glued-together `__init__` blocks pass every 9a check silently; verify spacing by eye during 9b (*Rule 0008*). |
| "The markdown table looks alphabetical, so `sequenceOffset` must be the real order — I'll reorder the class members to match" | Class member order follows the markdown/PDF displayed order exactly as rendered, alphabetical-looking or not; `sequenceOffset` only governs reader/writer XML order, never Python member order (*Rule 0001.11*). |
| "The closure looks right, I'll skip the confirm gate" | Over/under-collection wastes every later step; present the set and let the user confirm (*Rule 0016.2*). |
| "Tests pass and the round-trip is clean — I can stamp and move on" | Those don't certify a class (Rule 0012.1); run Step 9b on the blind-spot rules before stamping (*Rule 0006.1*). |
| "The row says steps 1-8 are done, so the batch 9b is just paperwork" | The row is a claim about a past session, not evidence about the file. 13 of Group16's 14 "done" rows had drifted. Audit every row against source first (*Rule 0026*). |
| "The checklist block looks complete, so the class is covered" | Count the rows, not the block. Accessor rows typed inside `__init__` leave a complete-looking block covering one method (*Rule 0024*; `audit_class.py BLOCK`). |
| "The writer covers it, so the reader does too" | They are separate call sites and they drift apart — Group16's `VlanConfig` wrote `writeIdentifiable` and never read `readIdentifiable`, losing `S`/`T` on every round-trip (*Rule 0025*; `audit_class.py BASE`). |
| "The class already has `# Spec verified:` stamped — I'll skip 9b" | The marker is the *output* of 9b, not a substitute; on re-sync/drift re-run the full 9b checklist — a stale marker certifies nothing (*Rule 0006.1*, *Rule 0012.3*). |
| "I'll keep the queue in the conversation — writing a file is overhead" | The conversation dies with the session; the queue, order, roles, and Skip/XSD decisions are lost. The todo file is the queue (*Rule 0016.6*). |
| "Session died — I'll rebuild the queue by grepping the stamps" | Stamps carry no order/roles/Skip-XSD decisions; read `docs/plan/sync-todo/<ClassName>.md` instead (*Rule 0017.4*). |
| "Context still feels fresh — I'll sync the next class in this session" | 9b verbatim diffs degrade silently under loaded context; one class per session (*Rule 0017.1*). |
| "I'll commit everything at the end of the whole sync" | A session death then loses every finished class's work; commit per class, right after 9b (*Rule 0017.2*). |
| "One todo for the class is enough — or I'll check them all at the end" | The step todos exist to expose a skipped/half-finished step in real time; batch-checking shows progress the work doesn't have. 9 todos, one check per finished step (*Rule 0018*). |
| "9b re-verifies everything anyway — I'll check off step todos as 'done' when the class finishes" | 9b verifies the class against the rules; step todos verify the workflow was walked. Step 9's todo completes only on 9b confirmation, the others at their own finish (*Rule 0018*). |
| "This row is basically one giant line already, I'll just note the confirmation elsewhere" | The side note is a workaround for a failed edit, not a fix; split the row into short-checkbox + separate-note shape and flip it in place (*Rule 0016.7*, *Rule 0017.4*). |
| "I'll write 'DEFERRED to batch stamp' now and clean it up later" | Capture the confirmation the moment it happens; deferring it creates exactly the cleanup backlog this rule exists to avoid (*Rule 0017.2*). |

## References

- **Rules (self-contained):** `rules.md` in this skill folder — *Rule 0001*–*Rule 0026*.
- Coding standards: `docs/development/coding_rules.md`.
- Spec markdown (primary — source of all text: `Note`, `Table N.M` id, table name): `autosar/R23-11/markdown/AUTOSAR_*_TPS_*.md` (`CP_TPS` + `FO_TPS`); R4.3.1 corpus: `autosar/R4.3.1/markdown/` (pre-split naming — no platform prefix; `TPS`/`RS`/`TR`).
- Spec PDFs (opened only for the `p.NN` page number): `autosar/R23-11/pdf/AUTOSAR_*_TPS_*.pdf`; R4.3.1: `autosar/R4.3.1/pdf/`.
- XSD ground truth (per release): `autosar/R23-11/xsd/AUTOSAR_00052.xsd`, `autosar/R4.3.1/xsd/AUTOSAR_00044.xsd`.
