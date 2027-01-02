# Sync todo: Group 11 — SWC ports & instance refs

Input: full-repo orphan audit 2026-09-23 (unstamped ∧ untracked, M2 only) · Queue order = row order
(resume = first class row still `[ ]`; all class rows `[x]` = sync finished — Rule 0017.3)
> **Rule — already-verified short-circuit (added 2026-09-04):** before running the 9-step
> sync for a row, check whether the class already carries `# Spec verified: <RELEASE>` or
> `# XSD verified: <xsd-file>` in its own class body (verify the marker in the source — a
> row in this todo is not proof). If it does **and** a quick deviation check finds nothing
> new (base vs the spec `Base` closure, member types vs its table, verbatim docstrings,
> reader/writer coverage, checklist shape per Rules 0002/0012), **skip the 9 steps**: mark
> the row `- [x] <Class> — already verified (<marker>, <file>)` and move on. If the check
> finds a new deviation, do **not** mark it verified — keep the row queued, run the steps
> for the deviation only, and record it in Step 8 (Rule 0012.3: an existing marker is not
> proof).

## Queue (dependency-first)

- [ ] `ModeActivationKind` — AREnum — R23-11 markdown · Table 5.34 (CP_TPS_BSWModuleDescriptionTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 0ec24e85f, stamp commit 16259669) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 0ec24e85f, 16259669) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 0ec24e85f): Deviations (fixed+recorded in step notes: line-wrapped class Note → single-line verbatim, `__init__` docstring removed, wrapped ON_TRANSITION comment → single-line `Tags:` form, old 4-column checklist → 6-column with release column; no pre-existing `# Spec verified:`/`# XSD verified:` marker to invalidate; no open deviations — tracker mentions are intake listings only, `activation` row = ok); Verify (9a) + confirm (9b) [9a: 11907 unit tests + flake8 + ruff + black green; 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (standalone AREnum, literals+indices spec-correct, CommonStructure/ModeDeclaration.py non-leaf shape, no open deviations); `# Spec verified: R23-11` written after the `# Spec:` line, checklist-vs-methods script + 514 focused tests + lint + black-check re-run green at stamping]
  - module: M2/AUTOSARTemplates/CommonStructure/ModeDeclaration.py
  - note: deviation-tracked in method_deviation_by_class.md + method_deviation_by_class_v2.md — reviewed at Step 1: only intake listings (no deviation rows; `activation` row = ok)

- [ ] `ModeDeclarationGroupPrototypeMapping` — ARObject — R23-11 markdown · Table 4.27 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 2f1f92ea2, stamp commit 96e9f073) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 2f1f92ea2, 96e9f073) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2f1f92ea2): Deviations (fixed+recorded in step notes: fabricated class docstring → Table 4.27 Note verbatim; `__init__` docstring removed; bare-RefType 0..1 fields + untyped accessors → PEP 526 `Optional[RefType]` typed accessors; paraphrased member docstrings + placeholder inline comments → spec Notes verbatim incl. "context ot" typo; old 4-column checklist → 6-column with `# Spec:` line + release column; no pre-existing `# Spec verified:`/`# XSD verified:` marker to invalidate; deviation trackers have NO entries for this class — nothing stale; no open deviations, no placeholders — RefType is the spec type for all three `ref` rows); Verify (9a) + confirm (9b) — 9a re-run green at stamping 2026-09-29: 106 focused tests (67 model + paired parser/writer mapping-set suites), checklist-vs-methods script, `npm run lint` (flake8 + ruff) + `black-check`; 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (base ARObject most-derived, 3 × 0..1 ref → Optional[RefType], CommonStructure/ModeDeclaration.py non-leaf shape, no open deviations); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/CommonStructure/ModeDeclaration.py

- [ ] `ModeRequestTypeMap` — ARObject — R23-11 markdown · Table 4.18 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit c62258b59, stamp commit 2b824ca5) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit c62258b59, 2b824ca5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c62258b59): Deviations (fixed+recorded in step notes: fabricated class docstring → Table 4.18 Note verbatim + constr rows; `__init__` docstring removed; bare-RefType 0..1 fields + untyped accessors → PEP 526 `Optional[RefType]`; setters lacked the None no-op guard the old docstring claimed → guard added; paraphrased member docstrings + placeholder inline comments → spec Notes verbatim; old 4-column checklist → 6-column with `# Spec:` line + release column; reader direct field assignment → mutators; no pre-existing `# Spec verified:`/`# XSD verified:` marker to invalidate; deviation trackers method_deviation_by_class.md + v2 have NO entries for this class — nothing stale; no open deviations, no placeholders — RefType is the spec type for both `ref` rows); Verify (9a) + confirm (9b) — 9a: 11917 unit tests + 3 integration + flake8 + ruff + black green; re-run 2026-09-29: 75 focused tests, checklist-vs-methods/source check, `npm run lint`, `black-check` (1420 files unchanged); 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (base ARObject, 2 × 0..1 refs → `Optional[RefType]`, CommonStructure/ModeDeclaration.py package location, no open deviations); `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/CommonStructure/ModeDeclaration.py

- [ ] `ClientServerApplicationErrorMapping` — ARObject — R23-11 markdown · Table 4.25 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 03e2aa05a, stamp commit bc933575) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 03e2aa05a, bc933575) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 03e2aa05a): Deviations (fixed+recorded: bare-T 0..1 members → PEP 526 Optional[RefType]; untyped accessors → typed; setters lacked the None no-op their docstring claimed → guard + verbatim Note + no-op sentence; reader/writer coverage was ENTIRELY MISSING → new read/writeClientServerApplicationErrorMapping helpers + ERROR-MAPPINGS wrapper dispatch in readClientServerInterfaceMapping (arxml_parser.py) / writeClientServerInterfaceMapping (arxml_writer.py); no open deviations — dispatch of the wrapper belongs to the ClientServerInterfaceMapping row, whose helper call sites are already wired and test-pinned here); Verify (9a) + confirm (9b) — 9a: 11930 unit tests + 3 integration + flake8 + ruff + black green; re-run 2026-09-29: 104 focused tests (PortInterface model + paired parser/writer mapping-set suites), checklist-vs-methods/source check, `npm run lint`, `black-check` (1420 files unchanged); 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (base ARObject, 2 × 0..1 refs → `Optional[RefType]`, PortInterface package location, new reader/writer ERROR-MAPPINGS coverage, no open deviations); `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py

- [ ] `ClientServerOperationMapping` — ARObject — R23-11 markdown · Table 4.24 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit dbabba48c, stamp commit e301de1d) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit dbabba48c, e301de1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit dbabba48c): Deviations (fixed+recorded in step notes: bare-RefType 0..1 fields + untyped accessors → PEP 526 `Optional[RefType]` typed accessors; setters lacked the None no-op guard → guard added + addArgumentMapping append no-op; reader/writer dropped FIRST-TO-SECOND-DATA-TRANSFORMATION-REF + ARGUMENT-MAPPINGS → coverage completed at Step 6; old 4-column checklist → 6-column with `# Spec:` line + release column; accessor pair order get-before-add → mutator-first per Rule 0001.11; NO fake `# Spec verified:`/`# XSD verified:` marker was present in the class body (intake was docstring-less and marker-less) — nothing to remove; deviation trackers docs/examples/method_deviation_by_class.md + v2 have NO entries for this class — nothing stale; no open deviations, no placeholders — RefType is the spec type for all three `ref` rows, argumentMapping's DataPrototypeMapping member type is already stamped (Table 4.22), ref targets ClientServerOperation/DataTransformation exist); Verify (9a) + confirm (9b) — 9a passed 2026-09-26: 15 new tests (8 model + 4 parser + 3 writer); set-based checklist-vs-methods script green; full suite 12153/0 (baseline 12138 +15); `npm run lint` (flake8 + ruff) + `npm run black` + `black-check` green; 2026-09-29 verification after annotation refactor: full suite 13524 unit + 11 integration passed, 104 focused model/parser/writer tests, checklist-vs-methods/source check, lint, `black-check`; 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (ARObject base, 4 … (full per-step evidence retained at commit dbabba48c)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py

- [ ] `ClientServerInterfaceMapping` — PortInterfaceMapping — R23-11 markdown · Table 4.23 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 09b0fe8a5, stamp commit cae5a51c) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 09b0fe8a5, cae5a51c) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 09b0fe8a5): Deviations [none open: field-to-spec both directions exact (exactly the two `*` aggr rows → two typed lists, Rule 0004); no naming/type deviation; no fake intake marker existed; the intake untyped accessors + missing docstrings were to-fix items fixed in-pass (Rule 0014: fixed ⇒ no rows); tracker v1/v2 have no entries for this class; referenced-missing: NONE — both member types exist and are synced (ClientServerApplicationErrorMapping Table 4.25, ClientServerOperationMapping Table 4.24 committed dbabba48c)]; Verify (9a) + confirm (9b) — 9a passed 2026-09-26: target files 70/70 (test_PortInterface.py 54 + paired mapping-set parser/writer suites), full suite `uv run python scripts/run_tests.py --no-coverage` 12164 passed / 0 failed (baseline 12153 + 11 net-new: 6 model + 2 parser + 3 writer), `npm run lint` clean, black no-op + `black-check` clean (1258 files); 2026-09-29 verification after dependency refactor: full suite 13524 unit + 11 integration passed, 104 focused tests, checklist-vs-methods/source check, lint, `black-check`; 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (base PortInterfaceMapping, two `*` aggregations with stamped member types, PortInterface package location, reader/writer wrappers in XSD order, accepted checklist-header cleanup retained, no open deviations); `# Spec verified: R23-11` written
  - module: M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py
  - after `ClientServerApplicationErrorMapping`
  - after `ClientServerOperationMapping`

- [ ] `ModeInterfaceMapping` — PortInterfaceMapping — R23-11 markdown · Table 4.26 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 883237559, stamp commit a5984895) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 883237559, a5984895) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 883237559): Deviations — [none open: field-to-spec both directions exact (exactly the one 0..1 aggr row → Optional member, Rule 0001.5/0001.6); no naming/type deviation; member type ModeDeclarationGroupPrototypeMapping exists and is synced (Table 4.27, steps complete awaiting batch 9b — member satisfied per Rule 0001.10 "exists with content"); no fake intake marker; tracker v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: target files 94/94 (test_PortInterface.py 59 incl. 5 new + parser mapping-set incl. 2 new + writer mapping-set incl. 2 new), `black` clean, `npm run lint` clean; 2026-09-29 re-run: 104 focused model/parser/writer tests, checklist-vs-methods/source check, `npm run lint`, `black-check` (1420 files unchanged); 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (base PortInterfaceMapping, 0..1 aggregation → Optional member, ModeDeclarationGroupPrototypeMapping stamped, PortInterface package location, reader/writer coverage present, no open deviations); `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py
  - after `ModeDeclarationGroupPrototypeMapping`

- [ ] `VariableAndParameterInterfaceMapping` — PortInterfaceMapping — R23-11 markdown · Table 4.21 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit de2d5fe91, stamp commit 0e87cc4b) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit de2d5fe91, 0e87cc4b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit de2d5fe91): Deviations — [none open: field-to-spec both directions exact (exactly the one `*` aggr row → typed list + add/get, Rule 0004); no naming/type deviation; member type DataPrototypeMapping exists and is synced (Table 4.22, stamped); no fake intake marker; tracker v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: target files 175/175 (PortInterface model tests incl. 5 new + parser mapping-set incl. 2 new + writer mapping-set incl. 2 new), `black` clean, `npm run lint` clean; 2026-09-29 re-run: 104 focused model/parser/writer tests, checklist-vs-methods/source check, `npm run lint`, `black-check` (1420 files unchanged); 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014 pass (base PortInterfaceMapping, one `*` DataPrototypeMapping aggregation, PortInterface package location, reader/writer DATA-MAPPINGS coverage, member type stamped, no open deviations); `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py

- [ ] `Field` — AutosarDataPrototype — R23-11 markdown · Table B.9 (AUTOSAR_FO_TPS_AbstractPlatformSpecification) — **finished, stamped `# Spec verified: R23-11`** (sync commit 413d1a4b6, stamp commit d31cad4d) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 413d1a4b6, d31cad4d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 413d1a4b6): Deviations — [none open: field-to-spec both directions exact (exactly the three 0..1 Boolean attr rows); no naming/type deviation (hasGetter/hasNotifier/hasSetter verbatim); base = most-derived AutosarDataPrototype + VariationPointCapable per XSD anchor (Rule 0020), no flattening (subclass declares only its own 3 attrs); no Rule 0001.10 placeholders (Boolean stamped); tracker review: tracker entries are auto-generated intake listings only — nothing stale to reconcile; consumer ApplicationInterface wiring = queue-order note above, NOT an open deviation; no open deviations]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: target files 99/99 (AdaptivePlatform model tests incl. 6 new + test_adaptive_field.py 3 parser + 3 writer new), `black` clean, `npm run lint` clean; 2026-09-29 re-run: 19 focused model/parser/writer tests, checklist-vs-methods/source check, `npm run lint`, `black-check` (1420 files unchanged); 9b user-confirmed 2026-09-29: Rules 0001.1–0001.3/0007/0014/0020 pass (AutosarDataPrototype base + VariationPointCapable mixin, exactly 3 Optional Boolean attrs, AdaptivePlatform package location, parser/writer flags and variation point coverage, no open deviations); `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/AdaptivePlatform/ApplicationDesign/PortInterface/__init__.py
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1

- [ ] `AbstractProvidedPortPrototype` — PortPrototype — R23-11 markdown · Table 3.4 (CP_TPS_SoftwareComponentTemplate) — sync commit: 510d31dd — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 510d31dd) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 510d31dd): Deviations — [none open: field-to-spec both directions exact (exactly the one `*` aggr row → typed list + add/get, Rule 0004); no naming/type deviation; member type PPortComSpec exists (concrete subtypes synced/stamped in Communication); no fake intake marker; tracker v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — re-run 2026-09-30: full suite 15,132 passed, focused Components suite 88 passed, `npm run lint`, `black-check`, `regen_sync_todo.py --check`, and `git diff --check` passed; 9b user-confirmed 2026-09-30: Table 3.4 is an abstract Class; `PortPrototype` is the most-derived base, `(PortPrototype, ABC)` matches explicit project direction; the single `*` PPortComSpec aggregation is modeled as typed `providedComSpecs` + add/get methods; class/attribute Notes are verbatim, field/accessor types and source/checklist order match, reader/writer wrapper dispatch is present and round-trip covered for PPortPrototype/PRPortPrototype, location/export are correct, no open deviations or placeholders; `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py
  - note (2026-09-28 ABC sweep): redeclared `(PortPrototype, ABC)` per user direction "abstract ⇒ ABC class" — type(self) guard kept, ABC `__bases__` pin added next to the guard test, feat c893b3e8b

- [ ] `AbstractRequiredPortPrototype` — PortPrototype — R23-11 markdown · Table 3.3 (CP_TPS_SoftwareComponentTemplate) — sync commit: bbacb336 — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit bbacb336) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit bbacb336): Deviations — [none open: field-to-spec both directions exact; no naming/type deviation; member type RPortComSpec exists; tracker v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — re-run 2026-09-30: full suite 15,134 passed, focused Components suite 90 passed, `npm run lint`, `black-check`, and `git diff --check` passed; sync-todo generator check passes after report regeneration; 9b user-confirmed 2026-09-30: Table 3.3 is an abstract Class; `PortPrototype` is the most-derived base, `(PortPrototype, ABC)` matches explicit project direction; the sole `*` RPortComSpec aggregation is modeled as typed `requiredComSpecs` + add/get methods; class and attribute getter/setter Notes match the spec, the inline member comment is the semantic Note without Stereotypes/Tags, field/accessor types and source/checklist order match, reader/writer wrapper dispatch is present and round-trip covered for RPortPrototype/PRPortPrototype, location/export are correct, no open deviations or placeholders; Step 2 tests were written after the earlier rewrite, so Red was not demonstrated; `# Spec verified: R23-11` written after `# Spec:`
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py
  - note (2026-09-28 ABC sweep): redeclared `(PortPrototype, ABC)` per user direction "abstract ⇒ ABC class" — type(self) guard kept, ABC `__bases__` pin added next to the guard test, feat c893b3e8b

- [ ] `ServiceProxySwComponentType` — AtomicSwComponentType — source TBC (locate table at Step 1) — **already verified (short-circuit, Group11 header rule): `# Spec verified: R23-11` marker present in src (Components/__init__.py, `# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 11.3, p.661`); quick deviation check clean — Base most-derived AtomicSwComponentType, Table 11.3 carries zero attribute rows (`-` dash placeholder) → no own members, full multi-paragraph Note matches the class docstring, ARPackage.element consumer wiring pre-exists** — **versions drift re-sync queued per issue #1210** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): prior 9-step pass completed; per-step evidence retained in git history at prior commit hash not recorded.
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py

- [ ] `ModeGroupInAtomicSwcInstanceRef` — AtpInstanceRef — R23-11 markdown · Table D.24 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit cdb09510) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit cdb09510) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit cdb09510): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: SWComponentTemplate model suites + parser/writer suites 6643/6643 green (incl. new test_InstanceRefs_family.py), `black` clean, `npm run lint` clean; 9b user-confirmed 2026-09-30: abstract Class per table header, base most-derived AtpInstanceRef with 3 atpDerived/atpAbstract fields (all fields-only, no XML), family contract model test via test_InstanceRefs_family.py + existing consumer wiring pins for parser/writer dispatch, setter None no-ops present, no docstring due to empty Note cell (Rule 0012), class block carries 6-column checklist with release column, reader [x]/writer [x] for consumer dispatch helpers (readRModeInAtomicSwcInstanceRef, setRModeInAtomicSwcInstanceRef), [—] for atpDerived/atpAbstract non-serialized fields, no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py

- [ ] `OperationInAtomicSwcInstanceRef` — AtpInstanceRef — R23-11 markdown · Table D.8 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 5d9a9f96) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 5d9a9f96) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d9a9f96): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: SWComponentTemplate model suites + parser/writer suites 6643/6643 green (incl. new test_InstanceRefs_family.py), `black` clean, `npm run lint` clean; 9b user-confirmed 2026-09-30: abstract Class per table header, base most-derived AtpInstanceRef with 3 atpDerived/atpAbstract fields (all fields-only, no XML), family contract model test via test_InstanceRefs_family.py + existing consumer wiring pins for parser/writer dispatch, setter None no-ops present, no docstring due to empty Note cell (Rule 0012), class block carries 6-column checklist with release column, reader [x]/writer [x] for consumer dispatch helpers (readROperationInAtomicSwcInstanceRef, setROperationInAtomicSwcInstanceRef), [—] for atpDerived/atpAbstract non-serialized fields, no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py

- [ ] `RModeInAtomicSwcInstanceRef` — AtpInstanceRef — R23-11 markdown · Table D.3 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 5a3a7d14) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 5a3a7d14) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5a3a7d14): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014), member order corrected from sequenceOffset order to spec displayed order (Rule 0001.11); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: SWComponentTemplate model suites + parser/writer suites 6643/6643 green (incl. new test_InstanceRefs_family.py), `black` clean, `npm run lint` clean; 9b user-confirmed 2026-09-30: concrete Class per table header, base most-derived AtpInstanceRef with 4 fields (1 atpDerived, 3 serialized refs), member order matches spec displayed row order (base → contextModeDeclarationGroupPrototype → contextPort → targetModeDeclaration) NOT sequenceOffset (Rule 0001.11 verified), family contract model test via test_InstanceRefs_family.py + existing consumer wiring pins for parser/writer dispatch (RTEEvent.disabledMode, SwcModeSwitchEvent.mode), setter None no-ops present, no docstring due to empty Note cell (Rule 0012), class block carries 6-column checklist with release column, reader [x]/writer [x] for consumer dispatch helpers (readRModeInAtomicSwcInstanceRef, writeRModeInAtomicSwcInstanceRef), [—] for atpDerived non-serialized field, no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1

- [ ] `TriggerInAtomicSwcInstanceRef` — AtpInstanceRef — R23-11 markdown · Table D.5 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 839264b3a) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 839264b3a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 839264b3a): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,133 passed + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` 1,482 files unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: abstract Class per table header (Table D.5 body renders above the caption line), base most-derived AtpInstanceRef with 3 fields (atpDerived base, atpAbstract contextPort/target — all fields-only, XSD group empty sequence, no serialized XML), family contract model test via test_InstanceRefs_family.py + existing consumer wiring pins for parser/writer dispatch, setter None no-ops present, no class docstring (Note cell empty, Rule 0012), class block carries 6-column checklist with release column, reader [x]/writer [x] only for consumer dispatch helpers, [—] for atpDerived/atpAbstract non-serialized fields, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py

- [ ] `PModeGroupInAtomicSwcInstanceRef` — ModeGroupInAtomicSwcInstanceRef — R23-11 markdown · Table D.12 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit f517d795f) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit f517d795f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f517d795f): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,133 passed + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` 1,482 files unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: concrete Class (XSD abstract=false), base most-derived ModeGroupInAtomicSwcInstanceRef with 2 serialized refs (contextPPort, targetModeGroup), family contract model test via test_InstanceRefs_family.py + consumer wiring pins (parser readPModeGroupInAtomicSWCInstanceRef arxml_parser.py:5704 + construction sites; writer writePModeGroupInAtomicSWCInstanceRef:4272 / setPModeGroupInAtomicSWCInstanceRef:4389 + consumer emission arxml_writer.py:7961), setter None no-ops present, no class docstring (Note cell empty, Rule 0012), 6-column checklist with release column, [—] for __init__, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1
  - after `ModeGroupInAtomicSwcInstanceRef`

- [ ] `RModeGroupInAtomicSWCInstanceRef` — ModeGroupInAtomicSwcInstanceRef — R23-11 markdown · Table D.11 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 7dd87307d) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 7dd87307d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7dd87307d): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,133 passed + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` 1,482 files unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: concrete Class (XSD abstract=false), base most-derived ModeGroupInAtomicSwcInstanceRef with 2 serialized refs (contextRPort, targetModeGroup), family contract model test via test_InstanceRefs_family.py + consumer wiring pins (parser readRModeGroupInAtomicSWCInstanceRef arxml_parser.py:5699 + dispatch arxml_parser.py:5806-5807; writer writeRModeGroupInAtomicSWCInstanceRef:4265 + dispatch arxml_writer.py:4401-4402), setter None no-ops present, no class docstring (Note cell empty, Rule 0012), 6-column checklist with release column, [—] for __init__, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - after `ModeGroupInAtomicSwcInstanceRef`

- [ ] `POperationInAtomicSwcInstanceRef` — OperationInAtomicSwcInstanceRef — R23-11 markdown · Table D.10 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit b6b0ea8cf) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit b6b0ea8cf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b6b0ea8cf): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,133 passed + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` 1,482 files unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: concrete Class (XSD abstract=false), base most-derived OperationInAtomicSwcInstanceRef with 2 serialized refs (contextPPort, targetProvidedOperation), family contract model test via test_InstanceRefs_family.py + consumer wiring pins (parser readPOperationIRef arxml_parser.py:5930 with construction 5933; writer setPOperationInAtomicSwcInstanceRef:3806 + emission 3834), setter None no-ops present, no class docstring (Note cell empty, Rule 0012), 6-column checklist with release column, [—] for __init__, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - after `OperationInAtomicSwcInstanceRef`

- [ ] `ROperationInAtomicSwcInstanceRef` — OperationInAtomicSwcInstanceRef — R23-11 markdown · Table D.9 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit d7c945525) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit d7c945525) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d7c945525): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,133 passed + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` 1,482 files unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: concrete Class (XSD abstract=false), base most-derived OperationInAtomicSwcInstanceRef with 2 serialized refs (contextRPort, targetRequiredOperation), family contract model test via test_InstanceRefs_family.py + consumer wiring pins (parser readROperationIRef arxml_parser.py:5607 with construction 5610; writer setROperationInAtomicSwcInstanceRef:4220 + emission 4228), setter None no-ops present, no class docstring (Note cell empty, Rule 0012), 6-column checklist with release column, [—] for __init__, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - after `OperationInAtomicSwcInstanceRef`

- [ ] `RVariableInAtomicSwcInstanceRef` — VariableInAtomicSwcInstanceRef — R23-11 markdown · Table D.2 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit 2014bb1a5) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 2014bb1a5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2014bb1a5): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,133 passed + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: concrete Class (XSD abstract=false), base most-derived VariableInAtomicSwcInstanceRef with 2 serialized refs (contextRPort, targetDataElement), family contract model test via test_InstanceRefs_family.py + consumer wiring pins (parser readRVariableInAtomicSwcInstanceRef arxml_parser.py:5616 with dispatch sites 6032/6037; writer setRVariableInAtomicSwcInstanceRef:3847 with consumer emission 3857/3863), setter None no-ops present, no class docstring (Note cell empty, Rule 0012), 6-column checklist with release column, [—] for __init__, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - dependency: `VariableInAtomicSwcInstanceRef` (canonical queue row: Group2.md)

- [ ] `PTriggerInAtomicSwcTypeInstanceRef` — TriggerInAtomicSwcInstanceRef — R23-11 markdown · Table D.7 (CP_TPS_SoftwareComponentTemplate) — **finished, stamped `# Spec verified: R23-11`** (sync commit dc2297cba) — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit dc2297cba) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit dc2297cba): Deviations — [fixed in-pass ⇒ no open rows: fabricated docstrings wiped, Rule 0003/0008 shape fixes, writer BASE emission removed (Rule 0014); trackers v1/v2 have no entries for this class; no open deviations]; Verify (9a) + confirm (9b) — 9a re-run 2026-09-30 on this branch: unit 15,266 passed (post PR #867 merge) + tracked round-trip 32/32 (custom_files excluded — local gitignored fixtures, 8 pre-existing SystemMapping file_compare failures unrelated to this class) + `npm run lint` clean + `npm run black-check` 1,495 files unchanged + `regen_sync_todo --check` green; 9b user-confirmed 2026-09-30: concrete Class (XSD abstract=false, AUTOSAR_00052.xsd:87751), base most-derived TriggerInAtomicSwcInstanceRef with 2 serialized refs (contextPPort offset 20, targetTrigger offset 30), family contract model test via test_InstanceRefs_family.py + consumer wiring pins (parser readPTriggerInAtomicSwcTypeInstanceRef arxml_parser.py:5728 with construction sites 5709/5710 and 8422/8423; writer writePTriggerInAtomicSwcTypeInstanceRef:4306 with dispatch 4459 TRIGGER-IREF and 8004 SWC-TRIGGER-IREF), setter None no-ops present, no class docstring (Note cell empty, Rule 0012), 6-column checklist with release column, [—] for __init__, no open deviations (Step 8); `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1
  - after `TriggerInAtomicSwcInstanceRef`

- [ ] `PPortInCompositionInstanceRef` — PortInCompositionTypeInstanceRef — R23-11 markdown · Table D.15 (CP_TPS_SoftwareComponentTemplate) — sync commit: b36a560be9fe3b4f43e900a4514a67950e7f6cad — **versions drift re-sync queued per issue #1210** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations — [none open; trackers have no entries; no open deviations]; Verify (9a) + confirm (9b) — 9a 2026-09-30: unit 15,258 passed / 0 failed (full run_tests.py --no-coverage); integration 10 passed / 1 failed = the pre-existing 8× *SystemMapping.arxml file_compare set (verified identical on a clean tree via git-stash re-run — unrelated); lint + black-check + regen --check green; 9b explicitly user-confirmed 2026-09-30; `# Spec verified: R23-11` written after the `# Spec:` line; sync commit: b36a560be9fe3b4f43e900a4514a67950e7f6cad
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Composition/InstanceRefs.py
  - note: 2026-09-30 full 9-step re-sync (user-directed "perform the full 9-steps check again") supersedes the 2026-09-27 verify-only bullets below — the verify-only pass had missed a real gap: the DelegationSwConnector.innerPort path silently dropped ARObject S/T (no readARObject; writer had no dedicated writePPortInCompositionInstanceRef/writeRPortInCompositionInstanceRef). Fixed in commit b36a560be9 (dedicated read/write pairs own readARObject/writeARObject, Rule 0013.1/0013.2; R-PORT sibling symmetric; 12 new parser/writer tests). Authoritative per-step record: docs/plan/sync-todo/PPortInCompositionInstanceRef.md

- [ ] `RPortInCompositionInstanceRef` — PortInCompositionTypeInstanceRef — R23-11 markdown · Table D.16 (CP_TPS_SoftwareComponentTemplate) — sync commit: 605613319 — **versions drift re-sync queued per issue #1210** (prior R23-11 sync (commit 605613319) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 605613319): Deviations — trackers clean: grep of docs/examples/method_deviation_by_class.md + method_deviation_by_class_v2.md → zero entries for the class, nothing stale to update; all pre-identified gaps fixed in-pass (Rule 0008 glued `__init__` blocks Step 3, missing Tags docstrings/comments + None-no-op setter sentences Step 4, missing dedicated tests Step 5) — reader/writer gaps had already been fixed by the sibling's commit b36a560be9; no missing referenced classes (member types all `ref` → RefType core); third consumer SecurityEventReportToSecurityEventDefinitionMapping is out-of-corpus AP candidate, unmodeled (see note — not a deviation of this class); sibling PPortInCompositionInstanceRef checklist citation p.950→p.951 corrected in-tree (provenance metadata only, rides this sync commit); no open deviations → stamp eligible; Verify (9a) + confirm (9b) — 9a 2026-09-30: full battery `run_tests.py --no-coverage` = 15,280 passed / 1 failed, the 1 = the pre-existing 8× `*SystemMapping.arxml` integration file_compare set (proven identical on a stashed clean tree — unrelated); new parser/writer suites 12/12 + Composition model suite 52/52; `npm run lint` clean; `npm run black-check` 1,499 files unchanged; `regen_sync_todo --check` green; 9b explicitly user-confirmed 2026-09-30 (AskUserQuestion: "Confirm — stamp & commit"); `# Spec verified: R23-11` written after the `# Spec:` line; sync commit: 605613319
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Composition/InstanceRefs.py
  - note: 2026-09-30 full 9-step re-sync (user-directed "RPortInCompositionInstanceRef again with 9-steps check in Group11.md"; per-step record kept in THIS row per user direction — no standalone todo file) supersedes the 2026-09-27 verify-only bullets at the bottom of this row — the verify-only pass had recorded "NO changes needed", but the class was in fact behind its stamped PPort sibling (glued `__init__` attribute blocks per Rule 0008, no inline Tags comments, no accessor docstrings, no None-no-op setter sentences) and had no dedicated parser/writer tests; the reader/writer symmetric fix (dedicated read/write pairs owning readARObject/writeARObject) had already landed via the sibling's commit b36a560be9
  - note: page citation corrected p.951→p.952 — pdf_page.py is blind to appendix tables; pypdf text-layer scan shows the D.16 table body AND its trailing caption both on PDF p.952 (printed "952 of 1228"). Sibling finding from the same scan: Table D.15 (body + caption) is entirely on p.951, so the stamped PPortInCompositionInstanceRef checklist citation `p.950` (an interpolation guess per its Phase-0 note) is also off by one — one-line provenance correction flagged for the 9b report
  - note: third consumer — Table D.16 "Aggregated by" adds SecurityEventReportToSecurityEventDefinitionMapping.reportedSecurityEvent (XSD AUTOSAR_00052.xsd L104042 REPORTED-SECURITY-EVENT-IREF typed R-PORT-IN-COMPOSITION-INSTANCE-REF); that mapping class is an Adaptive-Platform candidate (`mmt.RestrictToStandards="AP"`, ApplicationDesign::SecurityDesign) with no model/parser/writer in this repo and no Group/all_classes queue row (out of the CP/FO corpus) — out-of-corpus consumer, not a deviation of this class
  - (2026-09-27 verify-only pass, SUPERSEDED by the 2026-09-30 re-sync above — its bullets recorded "NO changes needed"/"9b DEFERRED to batch stamp confirmation" for all 9 steps; details in git history)
