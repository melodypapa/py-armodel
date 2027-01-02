# Sync todo: Group 15 — FibexCore communication & topology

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

> **Parent-dependency audit 2026-09-26 (all Group1-20 pending rows, spec-table Base chains):** every pending row's Base row extracted from the R23-11/R4.3.1 markdown (260/293 found; 33 = enums/XSD-only/user-arbitrated) and every parent classified against src stamps + the queue. Findings: DiagnosticEnvCompareCondition (Group14) and MixedContentForUnitNames (Group8) queued NEW above their children; DiagnosticEnvModeElement row-header Base corrected. ESTABLISHED SKIPS (no rows, per precedent): UploadableDesignElement / UploadablePackageElement (attribute-less abstract bases, empty XSD groups — most-derived-base collapse, Group5-audit precedent; appear in Base cells of DynamicPart / MultiplexedIPdu / SecuredIPdu / UserDefinedIPdu rows below); AREnum leaf classes (no Base row by construction); the Firewall member-rule family (user arbitration 2026-08-31: no Class table in either corpus → skipped, see Group1 FirewallRule Done row); ARList (resolved under "List", FO GST Table 9.8, Group9 row).

## Queue (dependency-first)

- [ ] `CommunicationDirectionType` — AREnum — R23-11 markdown · Table 6.33 (CP_TPS_SystemTemplate), p.351 — **finished, stamped `# Spec verified: R23-11`** (sync commit 7aa197e04; steps 1-8 commit 3378eb624) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 7aa197e04, 3378eb624) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7aa197e04): Deviations — none new; Verify (9a) + confirm (9b) — 9a passed 2026-09-27 (212 passed / 0 failed targeted, lint clean, black-check clean); 9b deferred to batch confirmation (user instruction) — 9b user-confirmed 2026-10-02; `# Spec verified: R23-11`/`# XSD verified: AUTOSAR_00052.xsd` written in source (re-verified 2026-10-02: 9a re-run green)
  - commit: 3378eb624 (feat; steps 1-8; literals renamed ENUM_IN/ENUM_OUT → IN/OUT, verbatim Note + literal descriptions, 6-col checklist; 7 stale test refs updated)
  - note: deviation-tracked entries reviewed (md:2553 = DataMapping member row; v2:1890 package misfile) — informational only, no code deviation

- [ ] `TransferPropertyEnum` — AREnum — R23-11 markdown · Table 6.15 (CP_TPS_SystemTemplate), p.327 — **finished, stamped `# Spec verified: R23-11`** (sync commit f3a9dc08d; steps 1-8 commit e6baac031) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit f3a9dc08d, e6baac031) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f3a9dc08d): Deviations — none; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (1128 Fibex tests passed incl. dedicated TestTransferPropertyEnum, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note + 5 literals verbatim in displayed order (de-split 'triggeredOnChange WithoutRepetition'), 6-col AREnum checklist canonical; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: e6baac031 (feat; steps 1-8; class body already spec-faithful — added mirror test + 6-col checklist)

- [ ] `MultiplexedPart` — ARObject — R23-11 markdown · Table 6.76 (CP_TPS_SystemTemplate), p.411 — **finished, stamped `# Spec verified: R23-11`** (sync commit 9ed9d7878; steps 1-8 commit 66512d060) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 9ed9d7878, 66512d060) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9ed9d7878): Deviations — none (abstract per table); Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (51 targeted passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note + constr_9181 verbatim, Base = ARObject, abstract guard, segmentPosition *→List[SegmentPosition] with Note verbatim, rw via concrete subclasses; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 66512d060 (feat; steps 1-8; verbatim Note + constr_9181, PEP 526 typed list, typed accessors, 6-col checklist; abstract guard kept)
  - note: v2 tracker entry (line 1447) is about StaticPart — informational only

- [ ] `DynamicPart` — MultiplexedPart — R23-11 markdown · Table 6.74 (CP_TPS_SystemTemplate), p.410 — **finished, stamped `# Spec verified: R23-11`** (sync commit 82138518f; steps 1-8 commit 4211085bc) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 82138518f, 4211085bc) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 82138518f): Deviations — VariationPointCapable mixin XSD-justified (see note); Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (30 targeted tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note verbatim, Base = MultiplexedPart, dynamicPartAlternative *→List with Note verbatim, VP mixin XSD-justified (VARIATION-POINT in DYNAMIC-PART group, Rule 0020); no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 4211085bc (feat; steps 1-8; verbatim Note, PEP 526 typed list, typed accessors, 6-col checklist)
  - note: kept `MultiplexedPart, VariationPointCapable` — Base row "ARObject, MultiplexedPart" but DYNAMIC-PART XSD group has VARIATION-POINT (StaticPart precedent, accepted deviation)

- [ ] `SegmentPosition` — ARObject — R23-11 markdown · Table 6.77 (CP_TPS_SystemTemplate), p.412 — **finished, stamped `# Spec verified: R23-11`** (sync commit 6c2d8befb; steps 1-8 commit 9546cf291) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 6c2d8befb, 9546cf291) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 6c2d8befb): Deviations — none; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (model + parser segment tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note + 3 attr Notes verbatim in displayed order (segmentByteOrder/segmentLength/segmentPosition 0..1→Optional), rw coverage; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 9546cf291 (feat; steps 1-8; verbatim Note + 3 attr notes incl. long segmentPosition note, Optional[T] PEP 526 replacing bare `: ByteOrderEnum = None`, typed accessors + None-no-op, 6-col checklist)

- [ ] `ISignalPort` — CommConnectorPort — R23-11 markdown · Table 6.5 (CP_TPS_SystemTemplate), p.306 — **finished, stamped `# Spec verified: R23-11`** (sync commit 7a508bea2; steps 1-8 commit b5f92f4b2) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 7a508bea2, b5f92f4b2) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7a508bea2): Deviations — none (dataFilter aggr / ddsQosProfile ref→Ref suffix both per rule); Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (12 targeted tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note + 5 attr Notes verbatim, Base = CommConnectorPort, ddsQosProfile→ddsQosProfileRef ref-suffix naming, dataFilter aggr→Optional[DataFilter], handleInvalid typed HandleInvalidEnum, rw covers all 5 attrs in XSD order; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: b5f92f4b2 (feat; steps 1-8; page-split table reconstructed (rows above caption 6.5); verbatim Note + 5 attr notes; Optional[T] PEP 526; handleInvalid now typed HandleInvalidEnum; ddsQosProfile (spec, ref kind) already correctly named ddsQosProfileRef; NEW reader/writer coverage for DATA-FILTER/DDS-QOS-PROFILE-REF/FIRST-TIMEOUT/HANDLE-INVALID (only TIMEOUT was wired); parser+writer tests incl. XSD-order + round-trip)
  - note: HandleInvalidEnum import via TYPE_CHECKING (PEP 563 module; runtime import broke normal load path — circular via Communication.py→RTEEvents→ClientComSpec)

- [ ] `ISignalIPduGroup` — FibexElement — R23-11 markdown · Table 6.32 (CP_TPS_SystemTemplate), p.351 — **finished, stamped `# Spec verified: R23-11`** (sync commit 4658ff431; steps 1-8 commit 1e758bd44) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 4658ff431, 1e758bd44) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4658ff431): Deviations — none; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (19 targeted tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note (incl. Tags) verbatim, Base = FibexElement, 5 members in displayed order (communicationDirection/communicationMode/containedISignalIPduGroupRefs/iSignalIPduRefs/nmPduRefs) with correct quota shapes, NM-PDUS rw coverage added in prior pass; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 1e758bd44 (feat; steps 1-8; verbatim Note incl. Tags, PEP 526 types (Optional[CommunicationDirectionType]/Optional[String]/List[RefType]), None-no-op setters + None-guarded adds; NEW NM-PDUS reader+writer coverage (was dropped — silent round-trip loss); XSD order COMMUNICATION-DIRECTION→COMMUNICATION-MODE→CONTAINED-...-REFS→I-SIGNAL-I-PDUS→NM-PDUS)

- [ ] `MultiplexedIPdu` — IPdu — R23-11 markdown · Table 6.72 (CP_TPS_SystemTemplate), p.410 — **finished, stamped `# Spec verified: R23-11`** (sync commit 2c2e10293; steps 1-8 commit eba346cb5) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 2c2e10293, eba346cb5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c2e10293): Deviations — TriggerMode class was missing (Rule 0001.10): created, see new row below; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (Fibex + user-defined tests green, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — 7 attr Notes verbatim (markdown wrap-spaces kept), triggerMode typed Optional[TriggerMode], rw 7/7 pre-existing; no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: eba346cb5 (feat; steps 1-8; verbatim Note + 7 attr notes incl. markdown wrap-spaces ("variation Point"/"short Label" per raw cells), PEP 526 Optional[T] replacing `# type:` comments, triggerMode now typed Optional[TriggerMode]; reader/writer already complete — no change)
  - note: markdown cells carry PDF-wrap spaces verbatim (raw-byte verified per row); test NOTES matched by diff loop

- [ ] `TriggerMode` — AREnum — NEW row (discovered 2026-09-27 as missing MultiplexedIPdu.triggerMode member type, Rule 0001.10/0016.4) — R23-11 markdown · Table 6.71 (CP_TPS_SystemTemplate), p.408 — **finished, stamped `# Spec verified: R23-11`** (sync commit 2c2e10293; steps 1-8 commit cc609f42a) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 2c2e10293, cc609f42a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c2e10293): Deviations — none; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (Fibex + user-defined tests green, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — 4 literals verbatim with EnumerationLiteralIndex tags, dedicated mirror test; no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: cc609f42a (feat; steps 1-8; 4 literals dynamicPartTrigger/none/staticOrDynamicPartTrigger/staticPartTrigger with verbatim descriptions + EnumerationLiteralIndex tags)

- [ ] `SecuredIPdu` — IPdu — R23-11 markdown · Table 6.42 (CP_TPS_SystemTemplate), p.368 — **finished, stamped `# Spec verified: R23-11`** (sync commit 2c2e10293; steps 1-8 commit 0a98655a0) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 2c2e10293, 0a98655a0) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c2e10293): Deviations — SecuredPduHeaderEnum created (see new row); Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (Fibex + user-defined tests green, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — 7 attr Notes verbatim, useSecuredPduHeader typed Optional[SecuredPduHeaderEnum], DYNAMIC-RUNTIME-LENGTH-HANDLING + USE-SECURED-PDU-HEADER rw added; no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 0a98655a0 (feat; steps 1-8; verbatim Note + 7 attr notes (class+test generated from single extraction), PEP 526 types, useSecuredPduHeader now Optional[SecuredPduHeaderEnum]; NEW reader/writer coverage for DYNAMIC-RUNTIME-LENGTH-HANDLING + USE-SECURED-PDU-HEADER per XSD order)
  - note: SecuredPduHeaderEnum was missing (Rule 0001.10) — created, see new row below

- [ ] `SecuredPduHeaderEnum` — AREnum — NEW row (discovered 2026-09-27 as missing SecuredIPdu.useSecuredPduHeader member type, Rule 0001.10/0016.4) — R23-11 markdown · Table 6.43 (CP_TPS_SystemTemplate), p.369 — **finished, stamped `# Spec verified: R23-11`** (sync commit 2c2e10293; steps 1-8 commit 3d5cb55db) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 2c2e10293, 3d5cb55db) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c2e10293): Deviations — none; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (Fibex + user-defined tests green, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — 4 literals verbatim (noHeader/08Bit/16Bit/32Bit) with EnumerationLiteralIndex tags, dedicated mirror test; no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 3d5cb55db (feat; steps 1-8; 4 literals noHeader/securedPduHeader08Bit/16Bit/32Bit with verbatim descriptions + EnumerationLiteralIndex tags)

- [ ] `UserDefinedIPdu` — IPdu — R23-11 markdown · Table 6.28 — **finished, stamped `# Spec verified: R23-11`** (sync commit 2c2e10293; steps 1-8 commit 78ff524a7) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 2c2e10293, 78ff524a7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c2e10293): Deviations — none open (orphan-intake drift recorded in Note: impl/model-test/reader/writer pre-existed unstamped, reader/writer tests were the only gap, added at Step 5; no tracker entries in docs/examples/method_deviation_by_class.md + _v2.md — nothing stale); Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (Fibex + user-defined tests green, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — cddType 0..1 String verbatim, Base = IPdu, reader/writer tests added at Step 5 (orphan intake); no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py
  - Note: own table = AUTOSAR_CP_TPS_SystemTemplate Table 6.28, p.346 (markdown L9188, caption L9198; R4.3.1 Table 6.32 p.229 exists but R23-11 wins); concrete Class (XSD complexType USER-DEFINED-I-PDU 00052.xsd L128888 abstract="false"); Base most-derived = `IPdu` (Base cell closure ARElement/ARObject/CollectableElement/FibexElement/IPdu/Identifiable/MultilanguageReferrable/PackageableElement/Pdu/Referrable/UploadableDesignElement/UploadablePackageElement; class IPdu(Pdu, ABC) stamped in-file) → current Python base already correct; class NOT VP-capable — complexType sequence = base groups (…PDU, I-PDU) + own group USER-DEFINED-I-PDU (L128872), NO VARIATION-POINT anywhere; aggregated by ARPackage.element; 1 own attribute in displayed order — cddType (String, 0..1, attr; XSD element CDD-TYPE); orphan-intake drift found (unstamped partial sync, queue row still source-TBC): class + verbatim docstrings + 6-column checklist + mirrored model test + parser readUserDefinedIPdu + writer writeUserDefinedIPdu + ARPackage dispatch ALL pre-existed — the only gap was reader/writer TEST coverage (added at Step 5); member type String native — no Rule 0001.10 work; no integration fixture carries USER-DEFINED-I-PDU (self-built round-trip per CryptoServiceCertificate ARPackage-aggregate precedent); docs/plan/deviation/ does not exist, docs/examples/method_deviation_by_class.md + _v2.md have NO entries for this class

- [ ] `UserDefinedPdu` — Pdu — R23-11 markdown · Table 6.27 — **finished, stamped `# Spec verified: R23-11`** (sync commit 2c2e10293; steps 1-8 commit 78ff524a7) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 2c2e10293, 78ff524a7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c2e10293): Deviations — none open (orphan-intake drift recorded in Note: impl/model-test/reader/writer pre-existed unstamped, reader/writer tests were the only gap, added at Step 5; no tracker entries in docs/examples/method_deviation_by_class.md + _v2.md — nothing stale); Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (Fibex + user-defined tests green, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — cddType 0..1 String verbatim (spec 'the UserDefinedIPdu' cross-ref kept), Base = Pdu, reader/writer tests added at Step 5 (orphan intake); no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - module: M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py
  - Note: own table = AUTOSAR_CP_TPS_SystemTemplate Table 6.27, p.345 (markdown L9177, caption L9175; R4.3.1 Table 6.31 p.228 exists but R23-11 wins); concrete Class (XSD complexType USER-DEFINED-PDU 00052.xsd L128955 abstract="false"); Base most-derived = `Pdu` (Base cell closure ARElement/ARObject/CollectableElement/FibexElement/Identifiable/MultilanguageReferrable/PackageableElement/Pdu/Referrable/UploadableDesignElement/UploadablePackageElement — NO IPdu; class Pdu(FibexElement, ABC) stamped in-file) → current Python base already correct; class NOT VP-capable — complexType sequence = base groups (…PDU) + own group USER-DEFINED-PDU (L128940), NO VARIATION-POINT anywhere; aggregated by ARPackage.element; 1 own attribute in displayed order — cddType (String, 0..1, attr; XSD element CDD-TYPE); orphan-intake drift found (unstamped partial sync, queue row still source-TBC): class + verbatim docstrings + 6-column checklist + mirrored model test + parser readUserDefinedPdu + writer writeUserDefinedPdu + ARPackage dispatch ALL pre-existed — the only gap was reader/writer TEST coverage (added at Step 5); spec quirk kept verbatim: the Table 6.27 cddType Note itself says "the UserDefinedIPdu" (cross-reference present in R23-11 markdown + XSD documentation); member type String native — no Rule 0001.10 work; no integration fixture carries USER-DEFINED-PDU (self-built round-trip per UserDefinedIPdu precedent); docs/plan/deviation/ does not exist, docs/examples/method_deviation_by_class.md + _v2.md have NO entries for this class

- [ ] `SystemSignal` — ARElement — R23-11 markdown · Table 5.23 (CP_TPS_SystemTemplate), p.218 — **finished, stamped `# Spec verified: R23-11`** (sync commit 782806447; steps 1-8 commit 7c5d9e9d8) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 782806447, 7c5d9e9d8) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 782806447): Deviations — see below; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (5 targeted tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note (incl. Tags) verbatim, Base = ARElement, dynamicLength 0..1 Boolean + physicalProps 0..1 SwDataDefProps (atpSplitable) with Notes verbatim, rw coverage; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: 7c5d9e9d8 (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — None-no-op setters replace overwrite; rw already complete

- [ ] `TimeRangeType` — ARObject — R23-11 markdown · Table 6.67 (CP_TPS_SystemTemplate), p.398 — **finished, stamped `# Spec verified: R23-11`** (sync commit 7aa197e04; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 7aa197e04, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7aa197e04): Deviations — see below; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (full unit suite 16878 passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 with the TOLERANCE gap FIXED before stamping per user instruction: AbsoluteTolerance/RelativeTolerance members added (XSD-only, '# XSD verified: AUTOSAR_00052.xsd'), TOLERANCE choice rw wired (XSD order TOLERANCE→VALUE), Red→Green value-asserting round-trip tests; no open deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — NEW TimeRangeTypeTolerance XSD-only empty-group class created (Rule 0016.4); TOLERANCE element not read/written (ABSOLUTE-/RELATIVE-TOLERANCE choice members not modeled) — deviation flagged

- [ ] `TimeRangeTypeTolerance` — ARObject — XSD-only · group TIME-RANGE-TYPE-TOLERANCE (00052.xsd L122919) — **finished, stamped `# Spec verified: None`** (sync commit ba8d04cbb; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit ba8d04cbb, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ba8d04cbb): Deviations — none: no members, no placeholders, nothing referenced; TimeRangeType (consumer) stamped R23-11 Table 6.67 in the same file; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (13 TimeRangeType-family tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — the class now models the TOLERANCE wrapper choice: absoluteTolerance (Optional[AbsoluteTolerance]) / relativeTolerance (Optional[RelativeTolerance]); '# XSD verified: AUTOSAR_00052.xsd' present; rw covered via the consuming TimeRangeType (TOLERANCE choice wired both directions); no deviations
  - Note: NEW row (recorded 2026-09-28: TimeRangeType.tolerance member type class created in commit dcbc6abd without own queue row — Rule 0016.4/0017 row-parity; same pattern as the TriggerMode/SecuredPduHeaderEnum NEW rows) — XSD-only: group TIME-RANGE-TYPE-TOLERANCE is an EMPTY group (`<xsd:sequence/>`, atpObject, mmt.qualifiedName="TimeRangeTypeTolerance"), no own Class/Enumeration table in R23-11, R4.3.1 or R4.4.0 corpora; complexType TIME-RANGE-TYPE aggregates it only through the CONSUMING class (AR-OBJECT + TIME-RANGE-TYPE groups), so the class has no own members, no own XML element; Base `ARObject`, `__init__(self)` only.
  - module: M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/Timing.py
  - commit: dcbc6abd (class created alongside the TimeRangeType sync; steps below record the already-done work for row parity, not new code)
  - [—] Step 5 — Write reader/writer round-trip test (Red) — N/A: empty-group artifact class has no own XML serialization; the parent TOLERANCE element read/write gap is the TimeRangeType row's recorded deviation (not re-flagged here)
  - [—] Step 6 — Update parser & writer (Green) — N/A standalone empty class (no elements to read/write)

- [ ] `TransmissionModeCondition` — ARObject — R23-11 markdown · Table 6.60 (CP_TPS_SystemTemplate), p.392 — **finished, stamped `# Spec verified: R23-11`** (sync commit 7a7ff3c5a; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 7a7ff3c5a, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7a7ff3c5a): Deviations — see below; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (1137 Fibex tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note (incl. 'In all other cases' sentence) verbatim, Spec page corrected p.393→p.392 per pdf_page; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — class note completed ("In all other cases..." sentence added per table); None-no-op setters replace overwrite

- [ ] `TriggerIPduSendCondition` — ARObject — R23-11 markdown · Table 6.70 (CP_TPS_SystemTemplate), p.399 — **finished, stamped `# Spec verified: R23-11`** (sync commit d2dbe59bf; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit d2dbe59bf, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d2dbe59bf): Deviations — see below; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (1137 Fibex tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note verbatim (wrap-space 'Com_Trigger IPDUSend' kept), Spec page p.399 confirmed per pdf_page, accessor contract preserved; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — wrap-space "Com_Trigger IPDUSend" kept verbatim per markdown; checklist upgraded to 6-col; accessor names getModeDeclarationRefs/addModeDeclarationRef preserved (rw contract)

- [ ] `CyclicTiming` — Describable — R23-11 markdown · Table 6.65 (CP_TPS_SystemTemplate), p.396 — **finished, stamped `# Spec verified: R23-11`** (sync commit 7aa197e04; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 7aa197e04, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7aa197e04): Deviations — see below; Verify (9a) + confirm (9b) — 9a passed 2026-09-27/28 (6666 passed / 0 failed battery, lint clean, black-check clean); 9b deferred to batch confirmation (user instruction) — 9b user-confirmed 2026-10-02; `# Spec verified: R23-11`/`# XSD verified: AUTOSAR_00052.xsd` written in source (re-verified 2026-10-02: 9a re-run green)
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)

- [ ] `EventControlledTiming` — Describable — R23-11 markdown · Table 6.66 (CP_TPS_SystemTemplate), p.397 — **finished, stamped `# Spec verified: R23-11`** (sync commit 1649678501; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit 1649678501, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 1649678501): Deviations — see below; Verify (9a) + confirm (9b) — 9a re-run 2026-10-02 (1137 Fibex tests passed, lint clean, black-check clean); 9b user-confirmed 2026-10-02 — Note ('a event driven' kept per table) verbatim, Base = Describable, numberOfRepetitions/repetitionPeriod 0..1 Optional with Notes verbatim, Spec page corrected p.409→p.397 per pdf_page; no deviations; `# Spec verified: R23-11` written after the `# Spec:` line
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — note kept "a event driven" per table verbatim
- [ ] `FlexrayChannelName` — AREnum — R23-11 markdown · Table 3.35 (CP_TPS_SystemTemplate), p.89 — **finished, stamped `# Spec verified: R23-11`** (sync commit f4ffa771c; steps 1-8 commit 7c137656f) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit f4ffa771c, 7c137656f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f4ffa771c): Deviations — see below; Verify (9a) + confirm (9b) — 9a passed 2026-09-27/28 (6666 passed / 0 failed battery, lint clean, black-check clean); 9b deferred to batch confirmation (user instruction) — 9b user-confirmed 2026-10-02; `# Spec verified: R23-11` written in source (9a re-run green 2026-10-02)
  - commit: 7c137656f (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — literal renamed channel_B → CHANNEL_B (case fix, no external usages)

- [ ] `PncGatewayTypeEnum` — AREnum — R23-11 markdown · Table 3.5 (CP_TPS_SystemTemplate), p.55 — **finished, stamped `# Spec verified: R23-11`** (sync commit f4ffa771c; steps 1-8 commit 7c137656f) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit f4ffa771c, 7c137656f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f4ffa771c): Deviations — see below; Verify (9a) + confirm (9b) — 9a passed 2026-09-27/28 (6666 passed / 0 failed battery, lint clean, black-check clean); 9b deferred to batch confirmation (user instruction) — 9b user-confirmed 2026-10-02; `# Spec verified: R23-11` written in source (9a re-run green 2026-10-02)
  - commit: 7c137656f (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — literals renamed ENUM_ACTIVE/ENUM_NONE/ENUM_PASSIVE → ACTIVE/NONE/PASSIVE

- [ ] `TransmissionModeTiming` — ARObject — R23-11 markdown · Table 6.62 (CP_TPS_SystemTemplate), p.393 — **finished, stamped `# Spec verified: R23-11`** (sync commit f4ffa771c; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit f4ffa771c, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f4ffa771c): Deviations — see below; Verify (9a) + confirm (9b) — 9a passed 2026-09-27/28 (6666 passed / 0 failed battery, lint clean, black-check clean); 9b deferred to batch confirmation (user instruction) — 9b user-confirmed 2026-10-02; `# Spec verified: R23-11` written in source (9a re-run green 2026-10-02)
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)

- [ ] `TransmissionModeDeclaration` — ARObject — R23-11 markdown · Table 6.59 (CP_TPS_SystemTemplate), p.392 — **finished, stamped `# Spec verified: R23-11`** (sync commit f4ffa771c; steps 1-8 commit dcbc6abdb) — **versions drift re-sync queued per issue #1214** (prior R23-11 sync (commit f4ffa771c, dcbc6abdb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f4ffa771c): Deviations — see below; Verify (9a) + confirm (9b) — 9a passed 2026-09-27/28 (6666 passed / 0 failed battery, lint clean, black-check clean); 9b deferred to batch confirmation (user instruction) — 9b user-confirmed 2026-10-02; `# Spec verified: R23-11` written in source (9a re-run green 2026-10-02)
  - commit: dcbc6abdb (feat; steps 1-8; verbatim Note + attr notes, PEP 526 types, None-no-op accessors, 6-col checklist)
  - note (Step 8): — accessor contract preserved (getModeDrivenFalseConditions/addModeDrivenFalseCondition etc. used by parser+writer); legacy test_Timing.py None-overwrite/None-append assertions updated to the None-guard contract
