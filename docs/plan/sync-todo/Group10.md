# Sync todo: Group 10 — SWC communication & datatypes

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

- [ ] `DependencyUsageEnum` — AREnum — R23-11 markdown · Table 7.4 (CP_TPS_BSWModuleDescriptionTemplate) — sync commit: 9a8c86ae9a580998ef73c1488550b6554ba63df4 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: CODEGENERATION comment trailing period removed (spec has none), `Tags:` prefix format applied, 4-col checklist → 6-col, set-based order test → exact order; no open deviations — tracker v2 mention is a stale intake appendix listing only); Verify (9a) + confirm (9b) [9a: 10933 unit tests + flake8 + ruff + black green; 9b explicitly confirmed by user; `# Spec verified: R23-11` written to source; sync commit: 9a8c86ae9a580998ef73c1488550b6554ba63df4]
  - module: M2/AUTOSARTemplates/CommonStructure/Implementation.py
  - note: deviation-tracked in method_deviation_by_class_v2.md — reviewed at Step 1: only an Appendix intake listing (no deviation rows); Table 7.4 exists, so the appendix entry is a stale intake artifact

- [ ] `ArrayImplPolicyEnum` — AREnum — R23-11 markdown · Table 5.18 (CP_TPS_SoftwareComponentTemplate) — sync commit: 700b03278932d0473bdd2d4d60510bbaab2bdc16 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: whole-enum stub — fabricated DYNAMIC/STATIC literals with no spec basis, paraphrased docstring, old 4-column checklist — all replaced from Table 5.18; REPORTED UNFIXED: consumer `ImplementationDataTypeElement.arrayImplPolicy` has no reader/writer coverage (`ARRAY-IMPL-POLICY` absent from read/writeImplementationDataTypeElement, arxml_parser.py:6532 / arxml_writer.py:7549; no fixture/test carries it) — fix belongs to the queued ImplementationDataTypeElement row in this file; tracker v2 mention is a stale intake appendix listing only); Verify (9a) + confirm (9b) [9a: 10937 unit tests + flake8 + ruff + black green; 9b explicitly confirmed by user; `# Spec verified: R23-11` written to source; sync commit: 700b03278932d0473bdd2d4d60510bbaab2bdc16]
  - module: M2/AUTOSARTemplates/CommonStructure/ImplementationDataTypes.py
  - note: deviation-tracked in method_deviation_by_class_v2.md — reviewed at Step 1: only an Appendix intake listing (no deviation rows); Table 5.18 exists, so the appendix entry is a stale intake artifact

- [ ] `ApiPrincipleEnum` — AREnum — R23-11 markdown · Table 5.18 (CP_TPS_BSWModuleDescriptionTemplate) — sync commit: c6d2e83f7 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync (commit c6d2e83f7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c6d2e83f7): Deviations (fixed+recorded in step notes: paraphrased class docstring → Note verbatim, `__init__` docstring removed, wrapped literal comments rewritten verbatim; no open deviations — tracker mentions are stale intake appendix listings); Verify (9a) + confirm (9b) [9a: 10940 unit tests + flake8 + ruff + black green; 9b explicitly confirmed by user; `# Spec verified: R23-11` written to source; sync commit: c6d2e83f7]
  - module: M2/AUTOSARTemplates/CommonStructure/InternalBehavior.py
  - note: deviation-tracked in method_deviation_by_class.md + method_deviation_by_class_v2.md — review entries at Step 1

- [ ] `ReentrancyLevelEnum` — AREnum — R23-11 markdown · Table 5.5 (CP_TPS_BSWModuleDescriptionTemplate) — sync commit: 286c7c587009955f2cde56af1f00ccf144e8bc7c — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: `__init__` docstring removed, old 4-column checklist → 6-column with release column, multi-line literal comments → single-line verbatim + inline `Tags:` form; no open deviations — tracker v2 mention is a stale intake appendix listing only, consumer parser/writer coverage PRESENT so nothing deferred); Verify (9a) + confirm (9b) [9a: 10943 unit tests + flake8 + ruff + black green; 9b explicitly confirmed by user; `# Spec verified: R23-11` written to source; sync commit: 286c7c587009955f2cde56af1f00ccf144e8bc7c]
  - module: M2/AUTOSARTemplates/CommonStructure/InternalBehavior.py
  - note: deviation-tracked in method_deviation_by_class_v2.md — reviewed at Step 1: only an Appendix intake listing ("classes without a spec attribute table" — stale artifact, Table 5.5 exists; no deviation rows)

- [ ] `ImplementationProps` — Referrable — R23-11 markdown · Table 5.20 (CP_TPS_SoftwareComponentTemplate) — sync commit: 3166f6e5d05076e201cc2a15e3a0a78dd1f78d64 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: class docstring "Define" → Note verbatim "Defines", `__init__` docstring wiped, paraphrased getter/setter docstrings → symbol Note verbatim + [constr_1909] (+ None-no-op sentence on setter), wrapped 2-line inline comment → single-line verbatim, old 4-column checklist → 6-column R23-11, quoted return annotation → bare name (Rule 0003); no open deviations for the class itself — tracker method_deviation_by_class.md has no ImplementationProps rows (SymbolicNameProps mentions are historical subclass write-ups, stale artifacts); REPORTED UNFIXED: consumer SectionNamePrefix reader/writer gap (see Step 6) — fix belongs to its own row); Verify (9a) + confirm (9b) [9a: 10949 unit tests + flake8 + ruff + black green; 9b explicitly confirmed by user; `# Spec verified: R23-11` written to source; sync commit: 3166f6e5d05076e201cc2a15e3a0a78dd1f78d64]
  - module: M2/AUTOSARTemplates/CommonStructure/Implementation.py
  - note: deviation-tracked in method_deviation_by_class.md — reviewed at Step 1: no ImplementationProps rows (only historical SymbolicNameProps subclass write-ups — stale artifacts)

- [ ] `PerInstanceMemorySize` (input · R23-11 markdown · Table 8.8) — sync commit: df36bbb1fa42c1b1d2f45a328c39e2d05f50e5fd — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (none open: both directions of the Table 8.8 field-to-spec cross-check match the three attributes and their PDF types/multiplicities; `perInstanceMemoryRef` follows Kind `ref` naming; `VariationPointCapable` matches the XSD anchor for `SwcImplementation.perInstanceMemorySize`; reader/writer coverage now includes child fields and inherited AR-OBJECT S/T; no missing dependencies or remaining placeholders. Added the no-deviation sync record to `docs/examples/method_deviation_by_class.md`; no `PerInstanceMemorySize` entry existed in `method_deviation_by_class_v2.md`, left unchanged); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user; `# Spec verified: R23-11` written to source; sync commit: df36bbb1fa42c1b1d2f45a328c39e2d05f50e5fd]
  - module: M2/AUTOSARTemplates/SWComponentTemplate/SwcImplementation.py
  - note: Table 8.8, p.624 confirms a concrete Class in Package `M2::AUTOSARTemplates::SWComponentTemplate::SwcImplementation`; Base = `ARObject`; Aggregated by `SwcImplementation.perInstanceMemorySize`. Displayed attributes: alignment (`PositiveInteger`, 0..1, attr), perInstanceMemory (`PerInstanceMemory`, 0..1, ref → `perInstanceMemoryRef: Optional[RefType]`), size (`PositiveInteger`, 0..1, attr). Constraints constr_1970, constr_1971, and constr_1972 apply to those three members. XSD group `PER-INSTANCE-MEMORY-SIZE` sequence = ALIGNMENT → PER-INSTANCE-MEMORY-REF → SIZE → VARIATION-POINT; complexType composes AR-OBJECT + that group. The variation-point element is applicable for `SwcImplementation.perInstanceMemorySize` (the aggregated role's `atpVariation`), so the class uses `VariationPointCapable` per Rule 0020; this is distinct from size's attribute-level `atpVariation`. Member type dependencies `ARObject`, `PositiveInteger`, and `PerInstanceMemory` are already stamped. At intake, the consumer omitted PER-INSTANCE-MEMORY-SIZES reader/writer coverage; its wrapper dispatch was added in Step 6.

- [ ] `SwcImplementation` — Implementation — R23-11 markdown · Table 8.7 (CP_TPS_SoftwareComponentTemplate) — sync commit: 6eae95f556395fc9ca587121831c2e9f7d3637f6 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: whole-class stub (Rule 0001.3 shape-3) — no `# Spec:` line, paraphrased docstrings, untyped bare-`T` 0..1 members, unguarded setters, old 4-column checklist — all replaced from Table 8.7; REQUIRED-RTE-VENDOR silently dropped on round-trip (absent from readSwcImplementation AND writeSwcImplementation) — added both sides via spec-typed String pair; `from __future__ import annotations` added for bare-name annotations (Rule 0003); no entries in method_deviation_by_class.md / _v2.md; PerInstanceMemorySize was initially missing from src and carried as a Rule 0001.10 placeholder; its Table 8.8 class and PER-INSTANCE-MEMORY-SIZES reader/writer coverage were added in the preceding PerInstanceMemorySize row; the parent annotation now uses the bare, runtime-resolvable type); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written to source; sync commit: 6eae95f556395fc9ca587121831c2e9f7d3637f6]
  - module: M2/AUTOSARTemplates/SWComponentTemplate/SwcImplementation.py

- [ ] `ImplementationDataTypeElement` — AbstractImplementationDataTypeElement — R23-11 markdown · Table 5.17 (CP_TPS_SoftwareComponentTemplate) — sync commit: 8e9b2db86b682ef0b103599deac32bb6c48dbfa9 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: ARRAY-IMPL-POLICY missing in reader AND writer (the gap deferred from the ArrayImplPolicyEnum row) — CLOSED here; IS-OPTIONAL missing in reader AND writer — added both sides; writer ARRAY-SIZE cross pair setChildElementOptionalLiteral vs reader getChildElementOptionalPositiveInteger — upgraded to matched setChildElementOptionalPositiveInteger (Rule 0013.2); loose model types ARLiteral/ARNumerical vs spec ArrayImplPolicyEnum/PositiveInteger/ArraySizeHandlingEnum/ArraySizeSemanticsEnum — retyped (Rule 0001.3); untyped accessors + bare/quoted annotations — typed with PEP 563 bare names (Rule 0003); paraphrased class docstring, missing member docstrings, old 4-column checklist — verbatim rewrite + 6-column (Rules 0012/0002); fabricated ARRAY_SIZE_SEMANTICS_FIXED_SIZE/VARIABLE_SIZE class constants — removed (no spec basis, no production consumers, Rule 0001.3); VariationPointCapable mixin confirmed per Rule 0020 (subElement atpVariation row + XSD VARIATION-POINT anchor) — already on the class, no per-class rows; REPORTED UNFIXED: none for this class — readAutosarDataType reuse in readImplementationDataTypeElement noted as an observation (AutosarDataType is not in the model Base chain, but the call is single-level, correct-coverage and pre-existing; parser has no readAtpStructureElement/readAbstractImplementationDataTypeElement level to mirror — the abstract base's own table has no attributes, so its [—]/[—] checklist rows are correct); no … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/CommonStructure/ImplementationDataTypes.py

- [ ] `ReceptionComSpecProps` — ARObject — R23-11 markdown · Table 4.64 (CP_TPS_SoftwareComponentTemplate) — sync commit: 0ba890ba88ea583402597a9a7cb8e7bf0435547f — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: quoted setter return annotations + module lacking PEP 563 (Rule 0003) — fixed in Step 3; paraphrased getter/setter docstrings with "Gets/Sets the…" prefixes and Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim in Step 4; old 5-column checklist without release column (Rule 0002) — rewritten 6-column in Step 7; missing reader/writer test coverage — no RECEPTION-PROPS test existed anywhere, 11 tests added in Step 5; markdown column wrap "dataUpdate Period" fixed per XSD mmt.qualifiedName at Step 1; no open deviations — no entries for this class in method_deviation_by_class.md / _v2.md; consumer observation: ReceiverComSpec itself (Table 4.60) remains unstamped but is not queued in this file — its receptionProps aggregation coverage exists and is now test-pinned); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written to source; sync commit: 0ba890ba88ea583402597a9a7cb8e7bf0435547f]
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `CompositeNetworkRepresentation` — ARObject — R23-11 markdown · Table 4.74 (CP_TPS_SoftwareComponentTemplate) — sync commit: b1e81e17d670ad24ae74ca5dda311455d860b04f — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: quoted setter return annotations (Rule 0003) — fixed in Step 3; dead duplicated `self.networkRepresentation = value` after `return self` in setNetworkRepresentation — removed in Step 3; paraphrased getter/setter docstrings with "Gets/Sets the…" prefixes + Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim in Step 4; Stereotypes/Tags tail + markdown wrap-spaces ("Application CompositeDataType", "CompositeNetwork Representation") in networkRepresentation comment (Rule 0012.2.5.2) — fixed to XSD wording in Step 4; old 5-column checklist without release column (Rule 0002) — rewritten 6-column in Step 7; ARObject S/T (checksum/timestamp attributeGroup) dropped on round-trip in reader AND writer (Rule 0001.7 inherited-base-attribute gap) — readARObject/writeARObject added in Step 6; old model test set a bare RefType on leafElementIRef — replaced with spec-typed ApplicationCompositeElementInPortInterfaceInstanceRef in Step 2; no open deviations — no entries for this class in method_deviation_by_class.md / _v2.md; consumer observation: aggregators ReceiverComSpec/SenderComSpec (COMPOSITE-NETWORK-REPRESENTATIONS wrapper `*` aggregation) remain unstamped and are not queued in this file — their aggregation coverage exists and is now test-pinned); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_t … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `ModeSwitchedAckRequest` — ARObject — R23-11 markdown · Table 4.80 (CP_TPS_SoftwareComponentTemplate) — sync commit: f587d873ebacfe783cff4d3cad677c7ebe5de545 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 member `timeout: TimeValue = None` → Optional[TimeValue] (Rule 0001.4, Step 3); untyped accessors → typed (Rule 0001.3/0003, Step 3); class docstring trailing period vs spec Note (spec has none) + paraphrased getter/setter docstrings with Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim Step 4; old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; reader S/T attributeGroup drop — getModeSwitchedAckRequest lacked readARObject (Rule 0001.7) — added Step 6; missing field-value reader/writer test coverage (old tests were presence-only `is not None`) — 11 tests added Step 5; no entries for this class in method_deviation_by_class.md / _v2.md; REPORTED UNFIXED (sibling, out of this row's scope — never touch siblings): committed CompositeNetworkRepresentation.setNetworkRepresentation ends with a dead duplicated `return self` (Communication.py ~line 187, left over from that row's Step 3 dead-assignment removal; behaviorally inert) — flag for the batch confirmation pass; consumer observation: aggregator ModeSwitchSenderComSpec has its own queued row — MODE-SWITCHED-ACK aggregation coverage (parser 7004, writer 1617) exists and is now test-pinned); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` gree … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `ModeSwitchReceiverComSpec` — RPortComSpec — R23-11 markdown · Table 4.81 (CP_TPS_SoftwareComponentTemplate) — sync commit: 67324d240c0f239437fd3394698e8772d07cf966 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 members enhancedModeApi/modeGroupRef/supportsAsynchronousModeSwitch → Optional[T] (Rule 0001.4, Step 3); untyped accessors → typed Optional[T] + bare-name returns (Rule 0001.3/0003, Step 3); unguarded setters assigned None unconditionally → None no-op guards (Rule 0004, Step 3); class docstring trailing period vs spec Note (spec has none) + paraphrased getter/setter docstrings with Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim Step 4; markdown column wraps + Note wrap "Port Interface" → XSD wording (Step 1/4); old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; presence-only reader/writer tests → 10 field-value tests added Step 5 (one wrong test fixture of mine — S/T attributes on the _snip ROOT wrapper — fixed test-side only); no entries for this class in method_deviation_by_class.md / _v2.md; REPORTED UNFIXED: none — both consumer aggregators dispatch correctly (AbstractRequiredPortPrototype.requiredComSpec readRequiredComSpec:6790; PortPrototypeBlueprint.requiredComSpec via readPortPrototypeBlueprint:10839) and are dispatch-test-pinned); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written to source; sync commit: 67324d240c0f239437fd3394698e8772d07cf966]
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `ModeSwitchSenderComSpec` — PPortComSpec — R23-11 markdown · Table 4.79 (CP_TPS_SoftwareComponentTemplate) — sync commit: 3fbf07cc7845a552af9bbc2ac6b064ae0e48268d — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 members enhancedModeApi/modeGroupRef/modeSwitchedAck/queueLength → Optional[T] (Rule 0001.4, Step 3); untyped accessors → typed Optional[T] + bare-name returns (Rule 0001.3/0003, Step 3); unguarded setters assigned None unconditionally → None no-op guards (Rule 0004, Step 3); glued `__init__` attribute blocks → blank line between blocks (Rule 0008, Step 3); class docstring trailing period vs spec Note (spec has none) + paraphrased getter/setter docstrings with Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim Step 4; markdown column wraps + "Port Interface" wrap → XSD wording (Step 1/4); old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; reader getModeSwitchSenderComSpec MISSING ENHANCED-MODE-API read + MISSING readPPortComSpec base call (S/T attributes dropped on round-trip, Rule 0001.7/0013.1) — added Step 6; reader+writer QUEUE-LENGTH via looser NumericalValue helpers → spec-typed PositiveInteger helpers (Rule 0001.3/0013.2) — upgraded Step 6; writer MISSING ENHANCED-MODE-API write (Rule 0001.7) — added Step 6; missing field-value reader/writer test coverage — 10 tests added Step 5; no entries for this class in method_deviation_by_class.md / _v2.md; REPORTED UNFIXED: none — both spec aggregators (AbstractProvidedPortPrototype.providedComSpec readProvidedComSpec:7028; PortPrototypeBlueprint.providedComSpec via readPortPrototypeBlueprint:10840 → readP … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py
  - after `ModeSwitchedAckRequest`

- [ ] `NvProvideComSpec` — PPortComSpec — R23-11 markdown · Table 4.85 (CP_TPS_SoftwareComponentTemplate) — sync commit: a5c437cc82266df814ccce66a8cb5c969c51e6c1 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 members ramBlockInitValue/romBlockInitValue/variableRef → Optional[T] (Rule 0001.4, Step 3); untyped accessors + missing setter return annotations → typed Optional[T] + bare-name `-> NvProvideComSpec` returns (Rule 0001.3/0003, Step 3); mid-sentence-wrapped class docstring + paraphrased getter/setter docstrings with Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim Step 4; markdown column wraps "ramBlockInit Value"/"romBlockInit Value" → XSD mmt.qualifiedName wording (Step 1/4); old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; Step 5 Red was 6× my own test fixture bug (TextValueSpecification built with a bare str instead of a typed ARLiteral) — fixed test-side only, production coverage pre-exists; no entries for this class in method_deviation_by_class.md / _v2.md; REPORTED UNFIXED: none — both spec aggregators (AbstractProvidedPortPrototype.providedComSpec readProvidedComSpec:7031 + writePPortComSpec via setAbstractProvidedPortPrototype:1940-1945; PortPrototypeBlueprint.providedComSpec via readPortPrototypeBlueprint:10839 + writePortPrototypeBlueprint:9841 → setAbstractProvidedPortPrototype) dispatch through the verified helper and are dispatch-test-pinned); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `NvRequireComSpec` — RPortComSpec — R23-11 markdown · Table 4.84 (CP_TPS_SoftwareComponentTemplate) — sync commit: cbdf05b3723203745e4f3e763ea2644694c37aff — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 members initValue/variableRef → Optional[T] (Rule 0001.4, Step 3); untyped accessors + missing setter return annotations → typed Optional[T] + bare-name `-> NvRequireComSpec` returns (Rule 0001.3/0003, Step 3); mid-sentence-wrapped class docstring + paraphrased getter/setter docstrings with Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim Step 4; old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; model-level consumer gap: `AbstractRequiredPortPrototype._validateRequiredComSpec` MISSING the NvRequireComSpec branch so the spec's own aggregation `addRequiredComSpec(NvRequireComSpec)` raised ValueError (provided-side validator has had its NvProvideComSpec branch all along; old comspec dispatch test masked the gap with a MagicMock parent) — branch added + import updated Step 6, caught by the new REQUIRED-COM-SPECS dispatch round-trip test; no entries for this class in method_deviation_by_class.md / _v2.md; REPORTED UNFIXED: none — both spec aggregators dispatch through verified helpers and are dispatch-test-pinned (AbstractRequiredPortPrototype.requiredComSpec: reader readAbstractRequiredPortPrototype:6800 → readRequiredComSpec → getNvRequireComSpec:6795, writer setAbstractRequiredPortPrototype:1956 → writeRPortComSpec:1961 → writeNvRequireComSpec:1935, also reached via PortPrototypeBlueprint readPortPrototypeBlueprint:10840 / writePortPrototypeBlueprint:9 … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `ParameterRequireComSpec` — RPortComSpec — R23-11 markdown · Table 4.83 (CP_TPS_SoftwareComponentTemplate) — sync commit: 6cf8476adb9f3fc6ff563a5fd7a3625c31473e5b — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 members initValue/parameterRef → Optional[T] (Rule 0001.4, Step 3); untyped accessors + missing setter return annotations → typed Optional[T] + bare-name `-> ParameterRequireComSpec` returns (Rule 0001.3/0003, Step 3); setters assigned unconditionally despite docstrings claiming a None no-op → guards added (Rule 0004.1, Step 3 — caught by the new None no-op tests); glued `__init__` attribute blocks → blank line between blocks (Rule 0008, Step 3); mid-sentence-wrapped class docstring + paraphrased getter/setter docstrings with Args/Returns boilerplate (Rule 0001.4/0012) — wiped+rewritten verbatim Step 4; markdown column wraps "ParameterData Prototype"/"Parameter RequireComSpec" → XSD mmt.qualifiedName wording (Step 1/4); old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; missing field-value reader/writer test coverage — 10 tests added Step 5 (born green, pin previously-untested values); no entries for this class in method_deviation_by_class.md / _v2.md (docs/com_spec.md mention is a requirements role-mapping, not a deviation row); REPORTED UNFIXED: none — both spec aggregators (AbstractRequiredPortPrototype.requiredComSpec: reader readAbstractRequiredPortPrototype:6800 → readRequiredComSpec:6794 → getParameterRequireComSpec:6738, writer setAbstractRequiredPortPrototype:1956 → writeRPortComSpec:1961 → writeParameterRequireComSpec:1902, also reached via PortPrototypeBlueprint … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `QueuedReceiverComSpec` — ReceiverComSpec — R23-11 markdown · Table 4.63 (CP_TPS_SoftwareComponentTemplate) — sync commit: bb5804989faef27616cabb9d6a716e252f25ffeb — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 member queueLength → Optional[PositiveInteger] (Rule 0001.4, Step 3); untyped accessors + missing setter return annotation → typed + bare-name `-> QueuedReceiverComSpec` (Rule 0001.3/0003, Step 3); setter assigned unconditionally despite docstring claiming a no-op → guard added (Rule 0004.1, Step 3 — caught by the new None no-op test); glued old checklist + paraphrased docstrings with Args/Returns boilerplate (Rule 0002/0012) — wiped+rewritten Steps 4/7; reader direct field write + ARNumerical-instead-of-PositiveInteger helper + redundant explicit readARObject (Rule 0013/0001.3/0013.1, Step 6); writer direct field read + non-matched Numerical helper (Rule 0013.2, Step 6); no entries for this class in docs/examples/method_deviation_by_class.md / _v2.md; REPORTED UNFIXED: none for this class — observation for its own already-committed row: sibling reader getNonqueuedReceiverComSpec (arxml_parser.py:6759) still carries the same redundant explicit readARObject above readReceiverComSpec (idempotent, behavior-neutral) — not touched here, other row's scope; both spec aggregators (AbstractRequiredPortPrototype.requiredComSpec / PortPrototypeBlueprint.requiredComSpec) dispatch through verified helpers and are dispatch-test-pinned; consumer validator already had the QueuedReceiverComSpec branch (Components/__init__.py:660)); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Communication.py

- [ ] `DataTypeMap` — ARObject — R23-11 markdown · Table 5.3 (CP_TPS_SoftwareComponentTemplate) — sync commit: 0731ff4f68efd38a4beacbefe717c254478dd974 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T 0..1 members applicationDataTypeRef/implementationDataTypeRef → Optional[RefType] (Rule 0001.4, Step 3); untyped accessors + missing setter return annotations → typed `Optional[RefType]` + quoted `-> "DataTypeMap"` (module has no PEP 563) (Rule 0001.3/0003, Step 3); setters assigned unconditionally → None guards (Rule 0004.1, Step 3 — caught by the new None no-op tests); glued `__init__` attribute blocks → blank line between blocks (Rule 0008, Step 3); paraphrased class docstring "Maps an application data type to an implementation data type." (Rule 0012) — wiped+rewritten verbatim Step 4; markdown column wraps "applicationData Type"/"implementation DataType"/"AbstractImplementationData Type"/Note-space "Abstract ImplementationDataType" → XSD mmt.qualifiedName + doc wording (Step 1/4); old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; reader direct field writes (Rule 0013) — mutator calls Step 6; missing field-value reader/writer test coverage — 9 tests added Step 5 (born green, pin previously-untested values); no entries for this class in docs/examples/method_deviation_by_class.md / _v2.md (docs/development/arxml_parser_code_review.md mentions of readDataTypeMaps are the singleton-registration code-review observation, not a class deviation); REPORTED UNFIXED: none for this class — writer was already getter-based, aggregator dispatch pre-exists and is dispatch-test-pinned, no c … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/Datatype/Datatypes.py

- [ ] `EndToEndDescription` — ARObject — R23-11 markdown · Table 4.95 (CP_TPS_SoftwareComponentTemplate) — sync commit: d3db89bb98e21d6ad19919fa4a7797b5336eb577 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: fabricated class docstring + paraphrased Args/Returns getter/setter docstrings (Rule 0012) — wiped+rewritten verbatim Step 4; bare-T 0..1 members ×9 incl. `maxNoNewOrRepeatedData: int` → Optional[NameToken]/Optional[PositiveInteger] (Rule 0001.4/0001.3, Step 3); untyped accessors + missing setter return annotations → typed + quoted bare-name `-> "EndToEndDescription"` (module has no PEP 563) (Rule 0001.3/0003, Step 3); setters + addDataId assigned/appended unconditionally → None guards (Rule 0004.1, Step 3 — caught by the new None no-op tests); glued `__init__` attribute blocks → blank line between blocks (Rule 0008, Step 3); accessor pair order getDataIds-before-addDataId → mutator-first (Rule 0001.11, Step 3); dead commented-out sort in getDataIds removed; markdown column wraps "dataId (ordered)"/"dataIdNibble Offset"/"maxDelta CounterInit"/"maxNoNewOr RepeatedData" + Note wraps "EndToEnd Protection"/"MaxDeltaCounter Init" → XSD mmt.qualifiedName + doc wording (Step 1/4); old 4-column checklist without `# Spec:` line/release column (Rule 0002) — rewritten 6-column Step 7; reader/writer coverage gap — 3 elements (MAX-NO-NEW-OR-REPEATED-DATA/SYNC-COUNTER-INIT/DATA-ID-NIBBLE-OFFSET) silently dropped on round-trip → full coverage added Step 6 (Rule 0001.7); reader CATEGORY materialized plain ARLiteral vs spec NameToken + DATA-ID items plain ARNumerical vs spec PositiveInteger → spec-typed helpers Step 6 (Rule 0001.3/0013.2); missing fie … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/EndToEndProtection.py

- [ ] `ModeSwitchEventTriggeredActivity` — ARObject — R23-11 markdown · Table 11.7 (CP_TPS_SoftwareComponentTemplate) — sync commit: 8fa7710539377fe0a7213d31eb554805582fe6c6 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: untyped `role` member (bare `self.role = None`) + untyped getRole/setRole accessors vs spec Type Identifier → PEP 526 `Optional[Identifier]` + typed accessors (Rule 0001.4/0001.3/0003, Step 3); paraphrased getter/setter docstrings ("Gets/Sets which service of the NvM...") (Rule 0012/0001.4) — wiped+rewritten verbatim Step 4; reader ROLE via getChildElementOptionalLiteral materialized plain ARLiteral vs spec Identifier → spec-typed getChildElementOptionalIdentifier (Rule 0001.3/0013.2, Step 6); reader/writer missing readARObject/writeARObject — XSD AR-OBJECT attributeGroup S/T attributes silently dropped on round-trip → added both sides (Rule 0001.7, Step 6); old 4-column checklist without `# Spec:` release column (Rule 0002) — rewritten 6-column Step 7; missing field-value reader/writer test coverage — 13 tests added Step 5; no entries for this class in docs/examples/method_deviation_by_class.md / _v2.md; FIXED (dedicated VariationPointCapable coverage pass, working tree 2026-09-28): shared helpers readVariationPointCapable/writeVariationPointCapable added beside readVariationPoint/writeIdentifiable and wired into this reader/writer (VARIATION-POINT last per XSD mixin sequenceOffset 10000) plus every ARObject-level sibling pair — NvBlockDataMapping, RoleBasedDataAssignment, RoleBasedBswModuleEntryAssignment, BswModeSenderPolicy, BswModeReceiverPolicy, BswExclusiveAreaPolicy, BswTriggerDirectImplementation, McSwEmulationMethodSupport, … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/NvBlockComponent.py

- [ ] `AutosarVariableRef` — ARObject — R23-11 markdown · Table 5.33 (CP_TPS_SoftwareComponentTemplate) — sync commit: d1b9384acce921f4e2c836678bd16a3337fdcb8b — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: `localVariableRef` typed VariableInAtomicSWCTypeInstanceRef vs spec Type VariableDataPrototype/Kind ref → Optional[RefType] (Rule 0001.3, Step 3); bare-T fields + untyped accessors → PEP 526 `Optional[T]` + typed accessors (Rules 0003/0001.4, Step 3); missing None no-op guards → added (Rule 0004, Step 3); invented class docstring + paraphrased accessor docstrings → wiped+rewritten verbatim (Rules 0012/0001.4, Step 4); old 4-column checklist without `# Spec:` line → 6-column R23-11 (Rule 0002, Step 7); writer element order IREF-before-IN-IMPL-DATATYPE vs XSD group order → reordered (Rule 0001.11.2, Step 6); class-named anti-pattern test file removed → mirror test___init__.py (Rule 0006, Step 2); tracker review: NO `## AutosarVariableRef` section in docs/examples/method_deviation_by_class.md / _v2.md — the mentions are InstantiationDataDefProps entries (its own class, historical), nothing to remove; no missing referenced classes (VariableInAtomicSWCTypeInstanceRef + ArVariableInImplementationDataInstanceRef exist and are stamped), no placeholders, not VP-capable; REPORTED UNFIXED consumer gaps (other rows): (1) VariableInAtomicSWCTypeInstanceRef shared helpers read/write only PORT-PROTOTYPE-REF + TARGET-DATA-PROTOTYPE-REF — ROOT-VARIABLE-DATA-PROTOTYPE-REF + CONTEXT-DATA-PROTOTYPE-REF (XSD offsets 30/40) dropped on round-trip despite its stamped checklist reader/writer [x] (arxml_parser.py:1693 / arxml_writer.py:3653) — fix belongs to t … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/DataElements/__init__.py
  - note: moved from Group12 — member type of `NvBlockDataMapping` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1

- [ ] `RoleBasedPortAssignment` — ARObject — R23-11 markdown · Table 7.54 (CP_TPS_SoftwareComponentTemplate) — sync commit: f94da3dd9201426d39e1740df0cb55c91035aa9e — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T fields + untyped accessors → PEP 526 `Optional[T]` + typed accessors (Rules 0003/0001.4, Step 3); missing None no-op guards → added (Rule 0004, Step 3); invented class docstring + paraphrased accessor docstrings → wiped+rewritten verbatim (Rules 0012/0001.4, Step 4); old 4-column checklist without `# Spec:` line → 6-column R23-11 (Rule 0002, Step 7); reader field-direct + generic Literal read → mutators + spec-typed Identifier helper (Rules 0013/0001.3, Step 6); writer field-direct + generic Literal write → getters + matched Identifier helper (Rules 0013/0013.2, Step 6); no missing referenced classes (RefType for the ref-Kind target, Identifier primitive exists and stamped), no placeholders; tracker review: no RoleBasedPortAssignment rows in either tracker file — nothing to remove; VP-capable per XSD → mixin in bases, no VP checklist rows/element handling per stamped CanTpEcu precedent, no fixture carries VARIATION-POINT under ROLE-BASED-PORT-ASSIGNMENT (grep verified); REPORTED UNFIXED (other rows, observed not touched): sibling writeRoleBasedDataAssignment (arxml_writer.py:5068) still reads `assignment.role` field-direct — belongs to the queued RoleBasedDataAssignment row; getRoleBasedDataTypeAssignment reader (arxml_parser.py:2099) uses getChildElementOptionalLiteral for its Identifier-typed role while its writer uses setChildElementOptionalLiteral — internally consistent pair, belongs to that stamped class's drift pass); Ve … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/ServiceMapping.py
  - note: moved from Group12 — member type of `NvBlockDescriptor` (dependency priority)

- [ ] `AutosarParameterRef` — ARObject — R23-11 markdown · Table 5.34 (CP_TPS_SoftwareComponentTemplate) — sync commit: b530f7e4465fefdf016c9f1b79826e858a05ed99 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: bare-T fields + untyped accessors → PEP 526 `Optional[T]` + typed accessors (Rules 0003/0001.4, Step 3); missing None no-op guards → added (Rule 0004, Step 3); invented class docstring + paraphrased accessor docstrings with Args/Returns boilerplate → wiped+rewritten Note verbatim (Rules 0012/0001.4, Step 4); old 4-column checklist without `# Spec:` line → 6-column R23-11 (Rule 0002, Step 7); ARObject inherited S/T attributes silently dropped on round-trip BOTH sides (getAutosarParameterRef had no readARObject, setAutosarParameterRef had no writeARObject — Rule 0001.7 inherited-attribute gap, every sibling calls both) → added both sides (Step 6); no missing referenced classes (ParameterInAtomicSWCTypeInstanceRef stamped R23-11, RefType primitive exists), no placeholders; markdown column wraps fixed per XSD at Step 1 (autosarParameter, ParameterInAtomicSWCTypeInstanceRef, ParameterDataPrototypes, AutosarParameterRef); class Note page-split across renderings completed via BSW D.14 + R4.3.1 Table 5.38 + XSD doc (Step 1/4); tracker review: no AutosarParameterRef rows in either tracker file — method_deviation_by_class.md:1119/1136 mentions are historical SwcInternalBehavior/InstantiationDataDefProps intake artifacts, nothing to remove; REPORTED UNFIXED: none for this class — all 5 consumer call sites (InstantiationDataDefProps ×2, RoleBasedDataAssignment, ParameterAccess, SwCalprmRefProxy) route through the fixed get/setAutosarParameterRef … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/DataElements/__init__.py
  - note: moved from Group12 — member type of `RoleBasedDataAssignment`, `InstantiationDataDefProps` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1

- [ ] `NvBlockNeedsReliabilityEnum` — AREnum — R23-11 markdown · Table 11.10 (CP_TPS_SoftwareComponentTemplate) — sync commit: 90b381db326eef9d71b6b31b27effef09dc37440 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: paraphrased class docstring → Table 11.10 Note verbatim, `__init__` docstring removed, paraphrased literal comments → verbatim single-line `Tags: atp.EnumerationLiteralIndex=N` form, old 4-column checklist → 6-column R23-11, glued literal blocks → blank lines (Rule 0008); tracker review: method_deviation_by_class_v2.md:1914 is under "Appendix: classes without a spec attribute table" — a stale intake appendix listing only (Table 11.10 exists), no deviation rows; method_deviation_by_class.md has no entries for this class; no missing referenced classes, no placeholders; consumer coverage PRESENT both sides so nothing deferred); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written to source; sync commit: 90b381db326eef9d71b6b31b27effef09dc37440]
  - module: M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py
  - note: moved from Group14 — member type of `NvBlockNeeds` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class_v2.md — review entries at Step 1

- [ ] `NvBlockNeedsWritingPriorityEnum` — AREnum — R23-11 markdown · Table 11.9 (CP_TPS_SoftwareComponentTemplate) — sync commit: 5a36c876875fd89980378ff1b0716bf2fecd0754 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: paraphrased class docstring → Table 11.9 Note verbatim, `__init__` docstring removed, paraphrased literal comments → verbatim single-line `Tags: atp.EnumerationLiteralIndex=N` form, old 4-column checklist → 6-column R23-11, glued literal blocks → blank lines (Rule 0008); tracker review: method_deviation_by_class_v2.md:1915 is under "Appendix: classes without a spec attribute table" — a stale intake appendix listing only (Table 11.9 exists), no deviation rows; method_deviation_by_class.md has no entries for this class; no missing referenced classes, no placeholders; consumer coverage PRESENT both sides so nothing deferred); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written to source; sync commit: 5a36c876875fd89980378ff1b0716bf2fecd0754]
  - module: M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py
  - note: moved from Group14 — member type of `NvBlockNeeds` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class_v2.md — review entries at Step 1

- [ ] `RamBlockStatusControlEnum` — AREnum — R23-11 markdown · Table 13.1 (CP_TPS_SoftwareComponentTemplate) — sync commit: 343d2af6723225ad402c18723539a28ee91db54d — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: paraphrased class docstring → Table 13.1 Note verbatim, `__init__` docstring removed, paraphrased literal comments → verbatim single-line `Tags: atp.EnumerationLiteralIndex=N` form, old 4-column checklist → 6-column R23-11, glued literal blocks → blank lines (Rule 0008); tracker review: method_deviation_by_class_v2.md:1913 is under "Appendix: classes without a spec attribute table" — a stale intake appendix listing only (Table 13.1 exists), no deviation rows; method_deviation_by_class.md has no entries for this class; observation: spec Package is M2::AUTOSARTemplates::SWComponentTemplate::NvBlockComponent while the class stays in CommonStructure/ServiceNeeds.py per the confirmed queue placement (moved from Group14 alongside the other NvBlockNeeds member enums — moving would touch sibling classes, out of this row's scope); no missing referenced classes, no placeholders; REPORTED UNFIXED: consumer `NvBlockNeeds.ramBlockStatusControl` has parser+writer element coverage but no parser-side test and no integration fixture carries RAM-BLOCK-STATUS-CONTROL — test coverage belongs to the queued NvBlockNeeds row in this file); Verify (9a) + confirm (9b) [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written t … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py
  - note: moved from Group14 — member type of `NvBlockNeeds` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class_v2.md — review entries at Step 1

- [ ] `NvBlockDataMapping` — ARObject — R23-11 markdown · Table 11.11 (CP_TPS_SoftwareComponentTemplate) — sync commit: cf9621f70876e829a5e33674359317fc847f586a — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: paraphrased getter/setter docstrings ("Gets the bit field text table mask …" + Args/Returns blocks) → wiped and rewritten Note-verbatim (Rule 0012/0001.4, Step 4); markdown column-wrap artifacts in two Notes ("Nv BlockComponent"/"PRPort Prototype") repaired per XSD-doc cross-check while genuine quirks kept (Step 4); old 4-column checklist without release column → 6-column R23-11 (Rule 0002, Step 7); reader missing readARObject while writer called writeARObject — S/T dropped on read → added reader-side (Rule 0001.7/0013.1, Step 6); old tests' bare str/int values and missing chaining/None-no-op assertions → typed primitives (Rule 0006, Step 2); no entries for this class in method_deviation_by_class.md/_v2.md; no missing referenced classes (AutosarVariableRef synced earlier in this batch, PositiveInteger in PrimitiveTypes.py), no placeholders; FIXED (dedicated VariationPointCapable coverage pass, working tree 2026-09-28): readNvBlockDataMapping/writeNvBlockDataMapping now call the shared readVariationPointCapable/writeVariationPointCapable helpers (VARIATION-POINT last per XSD sequenceOffset 10000, anchors NvBlockDescriptor.nvBlockDataMapping / BulkNvDataDescriptor.nvBlockDataMapping intact) — the same pass wired every ARObject-level sibling pair and the ValueSpecification/EcucValue dispatch layers (see ModeSwitchEventTriggeredActivity Group10 row Step 8)); Verify (9a) + confirm (9b) [9a: 13,025 unit tests + integration round-trips + fla … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/NvBlockComponent.py
  - after `AutosarVariableRef`

- [ ] `BulkNvDataDescriptor` — AtpStructureElement — R23-11 markdown · Table 11.12 (CP_TPS_SoftwareComponentTemplate) — sync commit: 14a0a9cc5ba591ded383cf1c391d8a80cb507fef — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: paraphrased accessor docstrings ("Gets/Sets the …"/"Adds a …" + Args/Returns blocks) → wiped and rewritten Note-verbatim (Rule 0012/0001.4, Step 4); `Stereotypes:`/`Tags:` tail on the nvBlockDataMapping comment/docstrings dropped (Rule 0012.2.5.2, Step 4); markdown column-wrap artifact "VariableData Prototypes" → "VariableDataPrototypes" per XSD group-doc cross-check while genuine "NvBlockComponents ports" kept (Step 4); old 4-column checklist without release column → 6-column R23-11 (Rule 0002, Step 7); non-Optional `addNvBlockDataMapping` value annotation → `Optional[NvBlockDataMapping]` (Rule 0003, Step 3); working set/getBulkNvBlock pair for a 0..1 Referrable-derived child → `createBulkNvBlock(short_name)` + `getBulkNvBlock()`, setter removed, reader + tests migrated (Rule 0001.6, found at 9b review, fixed — Steps 3/5/6); old tests' AUTOSAR-singleton parent and bare-identity assertions → None-parent construction + chaining/None-no-op/field-value assertions (Steps 2/5); no entries for this class in method_deviation_by_class.md/_v2.md; no missing referenced classes (NvBlockDataMapping synced earlier in this batch, VariableDataPrototype synced with parser/writer dispatch, AtpStructureElement stamped R23-11), no placeholders; VARIATION-POINT round-trip confirmed PRESENT for this class via readIdentifiable/writeIdentifiable (Identifiable-level + VariationPointCapable — the flagged ARObject-level VP gap does not apply here; mixin access … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/NvBlockComponent.py
  - after `NvBlockDataMapping`

- [ ] `RoleBasedDataAssignment` — ARObject — R23-11 markdown · Table 12.4 (CP_TPS_BSWModuleDescriptionTemplate) — sync commit: 5989355419f15bdf2563cb1fc94818a0ebd36129 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: invented class docstring + paraphrased accessor docstrings with Args/Returns boilerplate → wiped+rewritten Note verbatim (Rules 0012/0001.4, Step 4); `__init__` docstring present → removed (Rule 0012.2.4, Step 4); old 4-column checklist without `# Spec:` line → 6-column R23-11 (Rule 0002, Step 7); bare-T fields + `role: ARLiteral` vs spec type Identifier → PEP 526 `Optional[T]` + Identifier (Rules 0003/0001.4, Step 3); untyped accessors → typed pairs (Step 3); missing None no-op guards → added (Rule 0004, Step 3); member types AutosarVariableRef/AutosarParameterRef TYPE_CHECKING-only (unresolvable at runtime for get_type_hints) → runtime BOTTOM-of-module cycle-breaker import (Rule 0005, Step 3); reader missing readARObject (S/T dropped on read) + generic-literal ROLE read → readARObject + getChildElementOptionalIdentifier (Rules 0001.7/0013.2, Step 6); writer field-direct `assignment.role` + missing writeARObject → getRole() + setChildElementOptionalIdentifier + writeARObject (Rules 0013/0013.2/0001.7, Step 6); no entries for this class in method_deviation_by_class.md/_v2.md — nothing to remove; no missing referenced classes (AutosarVariableRef/AutosarParameterRef synced earlier in this batch, Identifier/RefType primitives stamped), no placeholders; VP-capable per XSD (VARIATION-POINT in group, sequenceOffset=10000) → VariationPointCapable mixin in bases, no VP checklist rows/element handling — same treatment as synced sibling RoleBas … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py
  - note: moved from Group14 — member type of `NvBlockDescriptor` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1: NO entries found in either tracker file (grep verified) — stale intake artifact only
  - after `AutosarVariableRef`
  - after `AutosarParameterRef`

- [ ] `InstantiationDataDefProps` — ARObject — R23-11 markdown · Table 7.41 (CP_TPS_SoftwareComponentTemplate) — sync commit: e2aa88eb4119840c925973403af05229cecd1bd2 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: quoted return annotations `-> "InstantiationDataDefProps"` → bare + `from __future__ import annotations` (the bare form exposed a latent entry-order circular import through ServiceNeeds' bottom-import → SwcInternalBehavior.__init__ → this module — Rules 0003/0005, Step 3); old class docstring reflowed with wrap artifacts + missing constr_1959, 6 paraphrased accessor docstrings, spurious trailing period on swDataDefProps Note → wiped+rewritten Note verbatim (Rules 0012/0001.4, Step 4); old 4-column checklist WITH a pre-existing `# Spec verified: R23-11` marker → 6-column, marker removed per batch instruction (stamps deferred, Rule 0002, Step 7); writer missing writeARObject at BOTH emission blocks (S/T silently dropped on write; reader already called readARObject — asymmetry) → added both (Rule 0001.7, Step 6); no missing referenced classes (AutosarVariableRef/AutosarParameterRef synced earlier this batch, SwDataDefProps stamped R23-11 Table 5.45, RefType/Identifier primitives stamped), no placeholders; tracker review: docs/examples/method_deviation_by_class.md:1131 entry is an aligned-status listing with no deviation rows — its trailing "Parser/writer ... pending the child serializers" sentence is historical (dispatch pre-exists, S/T coverage lands in this pass); per batch precedent the tracker file is left untouched; RESOLVED 2026-09-28 (commit 8f234cd65): (1) class IS VP-capable per XSD anchor (VARIATION-POINT in group INSTANTIATION … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/InstantiationDataDefProps.py
  - note: moved from Group12 — member type of `NvBlockDescriptor` (dependency priority)
  - note: deviation-tracked in method_deviation_by_class.md — review entries at Step 1
  - after `AutosarVariableRef`
  - after `AutosarParameterRef`

- [ ] `NvBlockNeeds` — ServiceNeeds — R23-11 markdown · Table 11.8 (CP_TPS_SoftwareComponentTemplate) — sync commit: 72d998faaab42e80d7997573262d28dc2df3ea47 — **versions drift re-sync queued per issue #1209** (prior R23-11 sync kept as audit trail; prior commit hash not recorded; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (prior commit hash not recorded): Deviations (fixed+recorded in step notes: (1) reader+writer missing 3 of 22 elements — CYCLIC-WRITING-PERIOD, SELECT-BLOCK-FOR-FIRST-INIT-ALL, STORE-ON-CHANGE (silent round-trip drop, Rule 0001.7) — added at Step 6; (2) nDataSets/nRomBlocks read/written via looser ARNumerical helper vs PDF type PositiveInteger (Rule 0001.3 type drift) — upgraded to spec-typed PositiveInteger helpers at Step 6; (3) fabricated class docstring ("Represents NV (Non-Volatile) block needs…"), `__init__` docstring present, all 22 paraphrased member comments, zero accessor docstrings (Rules 0012/0001.4) — wiped+rewritten Note-verbatim at Step 4; (4) bare non-Optional `0..1` field annotations, untyped accessors, unguarded setters (Rules 0001.4/0003/0004/0004.1) — fixed at Step 3; (5) old 4-column checklist with stale `[ ]` rows and no `# Spec:` line (Rule 0002) — replaced with 6-column R23-11 at Step 7; (6) glued `__init__` attribute blocks (Rule 0008) — blank-line blocks at Step 3; no pre-existing `# Spec verified:`/`# XSD verified:` marker found in the class body (nothing to remove); no missing referenced classes (RamBlockStatusControlEnum/NvBlockNeedsReliabilityEnum/NvBlockNeedsWritingPriorityEnum synced earlier this batch, Boolean/TimeValue/PositiveInteger primitives stamped, ServiceNeeds base stamped R23-11 Table 12.6); no placeholders; tracker review: no NvBlockNeeds entries in method_deviation_by_class.md; method_deviation_by_class_v2.md:1913-1915 lists the two NvBlockNeeds member enums under t … (full per-step evidence retained at prior commit hash not recorded)
  - module: M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py
  - note: moved from Group14 — member type of `NvBlockDescriptor` (dependency priority)
  - after `NvBlockNeedsReliabilityEnum`
  - after `NvBlockNeedsWritingPriorityEnum`
  - after `RamBlockStatusControlEnum`

- [ ] `NvBlockDescriptor` — AtpStructureElement — R23-11 markdown · Table 11.6 (CP_TPS_SoftwareComponentTemplate) — sync commit: e5d43e9b06bb075754f655c4b76a087ea08b7a36
  - module: M2/AUTOSARTemplates/SWComponentTemplate/NvBlockComponent.py
  - after `ModeSwitchEventTriggeredActivity`
  - after `RoleBasedPortAssignment`
  - after `NvBlockDataMapping`
  - after `RoleBasedDataAssignment`
  - after `InstantiationDataDefProps`
  - after `NvBlockNeeds`
  - [ ] Step 1 — Sync members & description from spec (Table 11.6, p.670 SWC TPS; concrete Class, Package M2::AUTOSARTemplates::SWComponentTemplate::NvBlockComponent, Base most-derived = AtpStructureElement (matches src); Aggregated by AtpClassifier.atpFeature / NvBlockSwComponentType.nvBlockDescriptor — both dispatches pre-exist (arxml_parser.py:7356 / arxml_writer.py:7825); 12 attrs, displayed order (page-split: 5 rows before caption + 7 after) = XSD group NV-BLOCK-DESCRIPTOR order (00052 line 85836): CLIENT-SERVER-PORTS → CONSTANT-VALUE-MAPPING-REFS → DATA-TYPE-MAPPING-REFS → INSTANTIATION-DATA-DEF-PROPSS → MODE-SWITCH-EVENT-TRIGGERED-ACTIVITYS → NV-BLOCK-DATA-MAPPINGS → NV-BLOCK-NEEDS → RAM-BLOCK → ROM-BLOCK → SUPPORT-DIRTY-FLAG → TIMING-EVENT-REF → WRITING-STRATEGYS (+ WRITING-STRATEGY-ROLE atp.Status=removed → not modeled) → VARIATION-POINT; class Note "Specifies the properties of exactly on NVRAM Block." — typo "on" verbatim in markdown AND XSD doc, kept; constr_1981 (nvBlockNeeds existence) adjacent → class docstring; constr_1095 targets NvBlockNeeds members (nDataSets/reliability) — child-class constraint, not appended here; VP-capable per Rule 0020 — VARIATION-POINT in own group, sequenceOffset=10000, Applicable for NvBlockSwComponentType.nvBlockDescriptor → VariationPointCapable already in bases, no per-class rows; reader+writer currently cover all 12 own elements in XSD order (arxml_parser.py:1787 readNvBlockDescriptor / arxml_writer.py:3698 writeNvBlockDescriptor); found: 0..1 Referrable-derived children nvBlockNeeds/ramBlock/romBlock use set-pairs vs Rule 0001.6 create-factories (BulkNvDataDescriptor createBulkNvBlock precedent), supportDirtyFlag field Optional[bool] vs PDF type Boolean (NvBlockNeeds uses Optional[Boolean]), paraphrased accessor docstrings, old 4-column checklist; markdown column-wrap artifacts to repair per XSD docs at Step 4: "VariableData Prototypes"/"NvBlockSw ComponentType"/"nRom Blocks"/"and/ or"/mid-word Tags wraps ("variation Point.shortLabel" etc.))
  - [x] Step 2 — Write model class unit test (Red)  [tests rewritten in test_NvBlockComponent.py: verbatim spec Notes (class Note + constr_1981 + 12 attr Notes diffed; add-suffix/overwrite-suffix forms pinned), base shape via get_type_hints (12 typed accessors incl. 3 create-factories with short_name:str), defaults, 7 add/get + 3 create/get + 2 get/set with chaining + None no-op; Red 5F/29P confirmed]
  - [x] Step 3 — Implement model class (Green)  [class block regenerated in spec member order: PEP 526 members (supportDirtyFlag bool → Boolean), verbatim inline comments (wrap artifacts NvBlockSw ComponentType/ModeSwitchEvent TriggeredActivities/VariableData Prototypes/nRom Blocks/writing and/ or normalized per XSD docs; genuine RoleBasedPortAssignement/'exactly on' typos kept), Rule 0001.6 migration setNvBlockNeeds/setRamBlock/setRomBlock → createNvBlockNeeds/createRamBlock/createRomBlock (IsElementExists/addElement/getElement dedupe), module gained `from __future__ import annotations` for the ModeSwitchEventTriggeredActivity forward ref]
  - [x] Step 4 — Sync docstrings (wipe + rewrite)  [all accessor docstrings wiped → Notes verbatim: getters bare note, add-mutators + append no-op suffix, setters + overwrite no-op suffix, factories bare note; class docstring = Note + constr_1981 paragraph]
  - [x] Step 5 — Write reader/writer round-trip test (Red)  [new matched pair tests/test_armodel/parser/test_nv_block_descriptor.py (4: create-factory children with short names, scalar field values Boolean/RefType, wrapper lists, absent-element defaults) + tests/test_armodel/writer/test_nv_block_descriptor.py (4: XSD element order subset, field values, empty SHORT-NAME-only, write→read round-trip)]
  - [x] Step 6 — Update parser & writer (Green)  [reader readNvBlockDescriptor migrated to create-factories (NV-BLOCK-NEEDS/RAM-BLOCK/ROM-BLOCK construct + set → createNvBlockNeeds/createRamBlock/createRomBlock, registry-consistent); writer already getter-based — no change; 3 pre-existing writer tests using the removed setters migrated to the factory API]
  - [x] Step 7 — Update checklist comment  [6-column format with release column, 25 rows in accessor source order; reader [x] on add/create/set rows, writer [x] on getter rows verified against parser/writer call sites; `# Spec verified: R23-11` added after 9b confirmation]
  - [x] Step 8 — Deviations  [fixed: fabricated/paraphrased docstrings, bool→Boolean, setter→factory API migration with 3 legacy test migrations; no open deviations — VP plumbing observation does not apply (Identifiable-level class, VP round-trips via readIdentifiable/writeIdentifiable)]
  - [x] Step 9 — Verify (9a) + confirm (9b)  [9a: 12,990 unit tests + integration 11 round-trips + flake8 + ruff + black (1,370 files unchanged) + set-based checklist==methods/coverage + `regen_sync_todo --check` + `git diff --check` green; 9b explicitly confirmed by user (batch confirmation 2026-09-28); `# Spec verified: R23-11` written to source; sync commit: e5d43e9b06bb075754f655c4b76a087ea08b7a36]
