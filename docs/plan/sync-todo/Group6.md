# Sync todo: Group 6 — Ethernet/Flexray Fibex, SecureCommunication, Transformer, DataMapping, NM

Input: `Group 6 — Ethernet/Flexray Fibex, SecureCommunication, Transformer, DataMapping, NM` of `docs/examples/sync_class_groups.md` · Generated: 2026-08-30 · Queue order = row order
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

> **Known checklist gaps 2026-09-23 (Rule 0006 batch AST sweep — cross-row drift, recorded
> for the next touch of the consumer class; checklist bookkeeping, NOT spec drift — fixing
> them does not reopen confirmed stamps):**
> - `SystemMapping` (SystemTemplate/\_\_init\_\_.py, legacy 4-column checklist): its two Group6-added
>   factories `createSecOcCryptoServiceMapping` (added by the CryptoServiceMapping row's Step 6)
>   and `createTlsCryptoServiceMapping` (added by the TlsCryptoServiceMapping row's Step 6,
>   Rule 0016.4/0001.10 in-pass) have no checklist rows.
> - `NmCluster` (SystemTemplate/NetworkManagement.py): `createFlexrayNmNode` (created by the
>   FlexrayNmNode row's Step 6 in-pass) has no checklist row — NmCluster's own Step 8 deferred it
>   to the FlexrayNmNode row, but that row's Step 7 updated only FlexrayNmNode's own checklist, so
>   the deferred consumer-row update never landed. Contrast: the FlexrayNmCluster row DID add the
>   sibling `createFlexrayNmCluster` row to NmConfig's checklist — that is the model to follow.
> **Future modification guideline:** when a row's Step 6 adds a factory/accessor to a CONSUMER
> class (a `create*` on an aggregator, in-pass Rule 0016.4), that row's Step 7 must add the
> sibling `create*` row to the CONSUMER's parity checklist in the same pass, verifying the
> reader/test columns by grep before ticking (see NmConfig.createFlexrayNmCluster for the row
> format). Fix the missing rows above in the consumer checklist's own format at the next touch of
> SystemMapping/NmCluster. Remaining sweep flags (stale MSR Documentation rows, enum `__init__`
> row variance, ARObject/Referrable built-ins, ARPackage's legacy non-enumerating checklist) are
> legacy-convention noise outside this queue — opportunistic fixes only, never batch-9b work.

> **Dependency audit 2026-09-23 (remaining-`[ ]`-rows closure sweep):** every member type of the
> 4 unchecked rows re-extracted from the R23-11 markdown and classified (src-class / stamped /
> queued / missing). Findings: (1) `TlsCryptoCipherSuite` closure CLEAN — all 7 member types
> (CryptoServicePrimitive, CryptoServiceCertificate, CryptoEllipticCurveProps,
> TlsCryptoCipherSuiteProps, TlsPskIdentity, CryptoSignatureScheme, TlsVersionEnum) carry
> `# Spec verified: R23-11` in src; base chain → stamped Identifiable. (2) `TlsCryptoServiceMapping`
> closure CLEAN (CryptoServicePrimitive stamped; TlsCryptoCipherSuite is the row above it).
> (3) `UserDefinedTransformationISignalProps` CLEAN — Table 7.28 (p.828, id resolved from TBC) has
> ZERO attribute rows, Base → stamped TransformationISignalProps. (4) `SOMEIPTransformationISignalProps`
> (Table 7.11, p.778 — id resolved from TBC) had THREE missing member types, none in src and none
> previously queued — inserted below dependency-first: `SOMEIPMessageTypeEnum` (Table 7.13, p.779,
> Enumeration with 4 literals), `TlvDataIdDefinition` (Table 7.31, p.831; its 3 ref targets
> ArgumentDataPrototype / AbstractImplementationDataTypeElement / ApplicationRecordElement already
> stamped), `TlvDataIdDefinitionSet` (Table 7.30, p.830 — **trailing-caption render**: its table body
> sits BEFORE its caption; the body after the caption belongs to Table 7.31). (5) Table 6.212's
> "Aggregated by" row names a second consumer `TlsSecureComProps.tlsCipherSuite` — XSD-only
> (complexType TLS-SECURE-COM-PROPS in AUTOSAR_00052.xsd; no table in R23-11 or R4.3.1 markdown),
> not in src and NOT in the Group 6 input list → recorded under Pending 16.4 for the record
> (consumer-side, not a dependency of any pending row).

## Queue (dependency-first)

- [ ] `AbstractEthernetFrame` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.229) — **finished, stamped `# Spec verified: R23-11`, commit cba67817b** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit cba67817b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit cba67817b): Deviations  [none: zero attribute rows modeled exactly; Base chain → stamped Frame; docstring verbatim; reader/writer via base helpers; no referenced missing classes — subclass GenericEthernetFrame already queued as next row]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `GenericEthernetFrame` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.231) — **finished, stamped `# Spec verified: R23-11`, commit 675a97e96 (element renamed to GENERIC-ETHERNET-FRAME per XSD)** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 675a97e96) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 675a97e96): Deviations  [resolved in-step (Rule 0014): naming deviation — element name was ETHERNET-FRAME (belongs to the removed legacy EthernetFrame class) instead of GENERIC-ETHERNET-FRAME per R23-11/R4.3.1 XSD; renamed in parser+writer and tests; no fixtures/examples carried either element, so no fixture edits]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `CouplingPortStructuralElement` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 3.64) — **finished, stamped `# Spec verified: R23-11`, commit 8404bbb94** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 8404bbb94) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8404bbb94): Deviations  [none: zero attribute rows modeled exactly; Base → Identifiable; docstring verbatim (matches XSD documentation); reader/writer via concrete-subclass helpers; CouplingPortShaper subclass absent from src noted as observation, not a deviation of this class]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `CouplingPortScheduler` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 3.65) — **finished, stamped `# Spec verified: R23-11`, commit 0f61040c0 (in-pass: EthernetCouplingPortSchedulerEnum Table 3.66 created; PREDECESSOR-REFS reader/writer coverage added)** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 0f61040c0) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 0f61040c0): Deviations  [resolved in-pass: missing member type EthernetCouplingPortSchedulerEnum implemented (Rule 0016.4/0001.10); reader previously stored bare ARLiteral for portScheduler — kept per macLayerType precedent, enum available for typed construction. Observation: stamped CouplingPortRoleEnum uses camelCase wire values ("hostPort") vs XSD "HOST-PORT" — pre-existing drift in a stamped class, not this row]; Verify (9a) + confirm (9b)
- [ ] `VlanMembership` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 3.59) — **finished, stamped `# Spec verified: R23-11`, commit ed6ed2a65 (in-pass: EthernetSwitchVlanEgressTaggingEnum Table 3.78 created; DEFAULT-PRIORITY reader/writer drop fixed; XML order corrected to XSD)** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit ed6ed2a65) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ed6ed2a65): Deviations  [resolved in-step: reader/writer omission of DEFAULT-PRIORITY (silent round-trip drop) fixed; element order corrected to XSD sequence; missing member type EthernetSwitchVlanEgressTaggingEnum implemented in-pass (Rule 0016.4/0001.10)]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `NetworkEndpointAddress` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.135) — **finished, stamped `# Spec verified: R23-11`, commit c052de022 (IPV-4-CONFIGURATION reader/writer dispatch gap fixed)** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit c052de022) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c052de022): Deviations  [resolved in-step (Rule 0014): reader/writer coverage gap — IPV-4-CONFIGURATION dispatch missing both sides, IPv4 endpoint addresses were silently dropped; fixed. Missing subclass MacMulticastConfiguration (Table 6.136) recorded under Pending 16.4 resolution — sibling class, not a member type of this row; Ipv4AddressSourceEnum missing noted]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `OrderedMaster` — already verified (# Spec verified: R23-11, `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only — commit: 5d624502 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 5d624502) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d624502): prior 9-step pass completed; per-step evidence retained in git history at commit 5d624502.
- [ ] `TimeSyncClientConfiguration` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.146 · after `OrderedMaster` (aggr `orderedMaster`)) — **finished, stamped `# Spec verified: R23-11`, commit a032fa05d (stale 6.147 checklist citation corrected; writer ORDERED-MASTER-LIST/TIME-SYNC-TECHNOLOGY order fixed to XSD)** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit a032fa05d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a032fa05d): Deviations  [resolved in-step (Rule 0014): stale checklist citation Table 6.147/p.469 → corrected to Table 6.146/p.470; writer element-order violation fixed; no open deviations]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `TransportProtocolConfiguration` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.125) — **finished, stamped `# Spec verified: R23-11`, commit 001496082** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 001496082) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 001496082): Deviations  [none: zero attribute rows modeled exactly; docstring verbatim; dispatch coverage pre-exists for modeled subclasses; missing sibling subclasses HttpTp (Table 6.126), Ieee1722Tp, RtpTp + TCP-UDP-CONFIG aggregation noted — TcpUdpConfig is the next queue row]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); stamps pre-existing, row closure only
- [ ] `TcpUdpConfig` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.127) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [none: zero attribute rows modeled exactly; docstring verbatim; dispatch coverage pre-exists for TcpTp/UdpTp]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `FlexrayFrame` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.80) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [none: zero attribute rows modeled exactly; Base chain → Frame; docstring verbatim; reader/writer via inherited Frame helpers]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `CryptoServiceMapping` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.48) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [none for this class: zero attribute rows modeled exactly; Base → Identifiable + VariationPointCapable mixin per XSD VARIATION-POINT; docstring verbatim; TLS-CRYPTO-SERVICE-MAPPING wrapper branch (and SecOcCryptoServiceMapping's own Table 6.49 full sync) belong to the queued TlsCryptoServiceMapping row / separate tables]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `TlsVersionEnum` (dependency of TlsCryptoCipherSuite, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.213, p.563 · member type of TlsCryptoCipherSuite.version (closure of TlsCryptoServiceMapping.tlsCipherSuite) · added by 2026-09-22 Group6 member-type audit) — commit: d969a0dd — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit d969a0dd) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d969a0dd): Deviations  [accepted: XSD TLS-VERSION-ENUM--SIMPLE carries literal LTS-13 (lts13, idx1) flagged `atp.Status="removed"` — not modeled, markdown Table 6.213 lists only tls12/tls13 (Rule 0015)]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-22; feat commit d969a0dd
- [ ] `TlsPskIdentity` (dependency of TlsCryptoCipherSuite, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.214, p.563 · member type of TlsCryptoCipherSuite.pskIdentity (closure of TlsCryptoServiceMapping.tlsCipherSuite) · added by 2026-09-22 Group6 member-type audit) — commit: 16c2791a — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 16c2791a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 16c2791a): Deviations  [none: preSharedKey→preSharedKeyRef is the Rule 0001.5 ref-suffix naming, not a deviation; spec Mul 0..1 matches XSD minOccurs=0; member order = displayed/XSD group order]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-22; feat commit 16c2791a
- [ ] `CryptoServicePrimitive` (dependency of TlsCryptoCipherSuite/TlsCryptoServiceMapping, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.50, p.376 · member type of TlsCryptoCipherSuite.authentication/encryption/keyExchange/keyExchangeAuthentication and ref target of TlsCryptoServiceMapping.keyExchangeRefs · added by 2026-09-22 Group6 member-type audit — was untracked, discovered by audit; re-ordered before TlsCryptoCipherSuite per full-closure confirmation 2026-09-22) — commit: b609d72d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit b609d72d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b609d72d): Deviations  [none for this class: 3 String 0..1 attrs modeled exactly; markdown "algorithm Secondary Family" is a PDF column-wrap artifact joined per XSD mmt.qualifiedName=algorithmSecondaryFamily (Rule 0001.5 naming, not a deviation); Base ARElement per most-derived rule; no missing referenced classes; no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-22: full suite 10536 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1078 files unchanged, Rule 0006 set-based checklist-vs-methods AST check OK; 9b confirmed 2026-09-22
- [ ] `TlsCryptoCipherSuiteProps` (dependency of TlsCryptoCipherSuite, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.215, p.563 · member type of TlsCryptoCipherSuite.props · queued 2026-09-22 per full-closure confirmation) — commit: 648b40ac — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 648b40ac) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 648b40ac): Deviations  [none for this class: markdown "tcpIpTlsUse Security ExtensionForce EncryptThen Mac" is a PDF column-wrap artifact joined per XSD mmt.qualifiedName=tcpIpTlsUseSecurityExtensionForceEncryptThenMac (Rule 0001.5 naming, not a deviation); 1 Boolean 0..1 attr modeled exactly; Base Identifiable per most-derived rule; no missing referenced classes (Boolean primitive already exists); no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-22: full suite 10546 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1080 files unchanged, set-based checklist-vs-methods AST check OK, verbatim docstring diffs OK, no chains in new reader/writer code; 9b confirmed 2026-09-22
- [ ] `CryptoEllipticCurveProps` (dependency of TlsCryptoCipherSuite, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.216, p.564 · member type of TlsCryptoCipherSuite.ellipticCurve · queued 2026-09-22 per full-closure confirmation) — commit: d31256a6 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit d31256a6) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d31256a6): Deviations  [none for this class: 1 PositiveInteger 0..1 attr modeled exactly, markdown namedCurveId matches XSD mmt.qualifiedName=CryptoEllipticCurveProps.namedCurveId verbatim; Base ARElement per most-derived rule; no XSD-only attrs (XSD group holds exactly the one PDF attr); no missing referenced classes (PositiveInteger primitive exists); no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-22: full suite 10560 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1082 files unchanged, set-based checklist-vs-methods AST check OK, verbatim docstring diffs OK, no chains in new reader/writer code; 9b confirmed 2026-09-22
- [ ] `CryptoSignatureScheme` (dependency of TlsCryptoCipherSuite, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.217, p.564 · member type of TlsCryptoCipherSuite.signatureScheme · queued 2026-09-22 per full-closure confirmation; memo previously mislabeled this class as TlsSignatureScheme — corrected here) — commit: 1eaeb580 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 1eaeb580) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 1eaeb580): Deviations  [none for this class: 1 PositiveInteger 0..1 attr modeled exactly, markdown "signature SchemeId" is a PDF column-wrap artifact joined per XSD mmt.qualifiedName=CryptoSignatureScheme.signatureSchemeId verbatim (Rule 0001.5 naming, not a deviation); Base ARElement per most-derived rule; no XSD-only attrs (XSD group holds exactly the one PDF attr); no missing referenced classes (PositiveInteger primitive exists); no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-22: full suite 10574 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1084 files unchanged, set-based checklist-vs-methods AST check OK, verbatim docstring diffs OK (class Note / getter / setter), no # type: comments, top-level export resolves; 9b confirmed 2026-09-22
- [ ] `CryptoCertificateAlgorithmFamilyEnum` (dependency of CryptoServiceCertificate, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.219, p.565 · member type of CryptoServiceCertificate.algorithmFamily · queued 2026-09-22 per full-closure confirmation) — commit: 4c653291 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 4c653291) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4c653291): Deviations  [none for this class: Enumeration table → AREnum with literals ecc(idx2)/rsa(idx1), xml values ECC/RSA per XSD SIMPLE type (no atp.Status=removed literals — no TlsVersionEnum-style removed-literal deviation needed); no Base/Attribute rows so no fields/accessors; no fabricated members; no missing referenced classes; no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-22: full suite 10578 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1084 files unchanged, verbatim class-Note docstring assertion green, no # type: comments, top-level export resolves via test import, no parser/writer edits (Steps 5/6 N/A); 9b confirmed 2026-09-22; feat commit 4c653291
- [ ] `CryptoCertificateFormatEnum` (dependency of CryptoServiceCertificate, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.220, p.565 · member type of CryptoServiceCertificate.format · queued 2026-09-22 per full-closure confirmation) — commit: 7fc9ab76 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 7fc9ab76) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7fc9ab76): Deviations  [none for this class: Enumeration table → AREnum with literals cvc(idx2)/x509(idx1), xml values CVC/X-509 per XSD SIMPLE type (no atp.Status=removed literals — no TlsVersionEnum-style removed-literal deviation needed); no Base/Attribute rows so no fields/accessors; no fabricated members; no missing referenced classes; no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-22: full suite 10582 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1084 files unchanged, verbatim class-Note + literal docstring assertions green, no # type: comments, one-blank-line spacing verified, top-level export resolves via hasattr(armodel, CryptoCertificateFormatEnum), no parser/writer edits (Steps 5/6 N/A); 9b confirmed 2026-09-22; feat commit 7fc9ab76
- [ ] `CryptoServiceCertificate` (dependency of TlsCryptoCipherSuite, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.218, p.565 · member type of TlsCryptoCipherSuite.certificate/remoteCertificate · queued 2026-09-22 per full-closure confirmation) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [none for this class: 5 attrs modeled exactly in displayed order; markdown column-wrap artifacts ("maximum Length"→maximumLength, "nextHigher Certificate"→nextHigherCertificate, "serverName Identification"→serverNameIdentification, "CryptoCertificate AlgorithmFamilyEnum"/"CryptoCertificateFormat Enum"/"CryptoService Certificate" type names) joined per XSD mmt.qualifiedName (Rule 0001.5 naming, not a deviation); Base ARElement per most-derived rule; nextHigherCertificate is a ref → nextHigherCertificateRef accessor per XSD NEXT-HIGHER-CERTIFICATE-REF; no XSD-only attrs (XSD group holds exactly the 5 PDF attrs); no missing referenced classes (both member enums stamped, self-ref type is this class); no placeholders; implementation note: `from __future__ import annotations` added to SecureCommunication.py (Rule 0005 intra-module forward reference — annotations of class 6.218 reference enums 6.219/6.220 defined later in the module)]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `TlsCryptoCipherSuite` (dependency of TlsCryptoServiceMapping, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.212, p.562 (pdf_page.py corrected the earlier p.561) · member type of TlsCryptoServiceMapping.tlsCipherSuite (XSD wrapper TLS-CIPHER-SUITES) · added by 2026-09-22 Group6 member-type audit; full closure confirmed 2026-09-22 + re-verified 2026-09-23 — all member-type rows queued above; after sync, TlsCryptoServiceMapping needs an extend pass — typed tlsCipherSuites list + reader/writer replace notImplemented) — **finished, stamped `# Spec verified: R23-11`, commit 67315ec0**
  - [ ] Step 1 — Sync members & description from spec — Table 6.212, p.562; concrete, Base ARObject/Identifiable/MultilanguageReferrable/Referrable → most-derived stamped `Identifiable` (XSD complexType has no VARIATION-POINT ⇒ not VP-capable); 14 attrs in displayed order: authentication, certificate, ellipticCurve(*), encryption, keyExchange(*), keyExchangeAuthentication(*), remoteCertificate (refs → Ref/Refs accessors per Rule 0001.5), cipherSuiteId/cipherSuiteShortLabel/priority (PositiveInteger/String primitives), props+pskIdentity (by-value aggrs per XSD PROPS/PSK-IDENTITY), version (TlsVersionEnum 0..1); XML order per XSD group TLS-CRYPTO-CIPHER-SUITE: AUTHENTICATION-REF → CERTIFICATE-REF → CIPHER-SUITE-ID → CIPHER-SUITE-SHORT-LABEL → ELLIPTIC-CURVE-REFS → ENCRYPTION-REF → **KEY-EXCHANGE-AUTHENTICATION-REFS → KEY-EXCHANGE-REFS (swapped vs displayed order)** → PRIORITY → PROPS → PSK-IDENTITY → REMOTE-CERTIFICATE-REF → SIGNATURE-SCHEME-REFS → VERSION; class Note verbatim (no Tags tail); aggregated ONLY inline via TlsCryptoServiceMapping TLS-CIPHER-SUITES wrapper (not ARPackage.element) ⇒ helper-only reader/writer like TlsPskIdentity; placement: SecureCommunication.py between TlsCryptoServiceMapping (6.211) and TlsVersionEnum (6.213)
  - [x] Step 2 — Write model class unit test (Red) — Test_TlsCryptoCipherSuiteSpec in test_SecureCommunication.py (before Test_TlsVersionEnum, table order 6.212→6.213): verbatim class-Note docstring assertion, no-`__init__`-docstring, Identifiable heritage (+ not ARElement), 14-attr defaults, per-attr get/set round-trip + chaining + None no-op, 4 adder tests, consumer typed-list pin (Red: ImportError — class did not exist)
  - [x] Step 3 — Implement model class (Green) — TlsCryptoCipherSuite(Identifiable) in SecureCommunication.py between TlsCryptoServiceMapping (6.211) and TlsVersionEnum (6.213): 14 PEP 526 members in displayed order (blank-line separated), getter-first accessor pairs (adders first for the 4 * ref lists), None-no-op chaining setters; extend pass: TlsCryptoServiceMapping.tlsCipherSuites typed `List["TlsCryptoCipherSuite"]` + addTlsCipherSuite signature typed; 101 passed
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — new class: no pre-existing docstrings; all written fresh and programmatically diff-verified against markdown L14701 (class Note) / L14705-14718 (all 14 attr Notes incl. ellipticCurve's "This references point" grammar kept verbatim); no # type: comments; __init__ carries no docstring
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new parser+writer test files test_tls_crypto_cipher_suite.py: all 14 elements incl. nested PROPS/PSK-IDENTITY values + DESTs, VERSION enum wire value TLS-13, exact XSD element-order assertion (KEY-EXCHANGE-AUTHENTICATION-REFS before KEY-EXCHANGE-REFS), wrapper position SHORT-NAME → TLS-CIPHER-SUITES, empty-omits + empty-wrapper cases, write→re-parse round-trip; 7 Red (TLS-CIPHER-SUITES notImplemented both sides)
  - [x] Step 6 — Update parser & writer (Green) — readTlsCryptoCipherSuite/writeTlsCryptoCipherSuite helpers added (XSD order; PROPS via readTlsCryptoCipherSuiteProps into TlsCryptoCipherSuiteProps(cipher_suite, short-name), PSK-IDENTITY via readTlsPskIdentity, VERSION via TlsVersionEnum enum-construction); TLS-CIPHER-SUITES wrapper branches replaced notImplemented on both sides (readTlsCryptoServiceMapping/writeTlsCryptoServiceMapping); **drift fix (Rule 0012.3): writeTlsPskIdentity tag TLS-PSK-IDENTITY → PSK-IDENTITY and writeTlsCryptoCipherSuiteProps tag TLS-CRYPTO-CIPHER-SUITE-PROPS → PROPS** — the provisional helper-only tags had no XSD element anywhere (only PROPS/PSK-IDENTITY inside the cipher-suite group exist); old writer tests upgraded with explicit tag assertions; 21 TLS tests pass
  - [x] Step 7 — Update checklist comment — 6-column parity checklist, Table 6.212 p.562 citation, 29 method rows in source order (getter-first scalar pairs, adder-first * ref lists); __init__ row [—] reader/writer; reader on setter/adder rows / writer on getter rows; marker deferred to 9b; consumer TlsCryptoServiceMapping checklist: addTlsCipherSuite reader column flipped [—]→[x] (wrapper read path now calls it) and its stale adder-row writer [x] corrected to [—] per addKeyExchangeRef row convention
  - [x] Step 8 — Deviations  [resolved in-pass (Rule 0014 / Rule 0012.3): provisional-tag drift on the two member helpers — writeTlsPskIdentity emitted TLS-PSK-IDENTITY and writeTlsCryptoCipherSuiteProps emitted TLS-CRYPTO-CIPHER-SUITE-PROPS, but the R23-11 XSD has NO such element names anywhere (grep: zero xsd:element hits; the types appear only as PROPS/PSK-IDENTITY inside group TLS-CRYPTO-CIPHER-SUITE, L124292/L124298) — tags corrected, old writer tests upgraded with explicit tag assertions; markdown column-wrap artifacts (cipherSuite ShortLabel / keyExchange Authentication / remote Certificate / signature Scheme / type-name wraps) joined per XSD mmt.qualifiedName — Rule 0001.5 naming, not deviations; XSD group holds exactly the 14 PDF attrs — no XSD-only members; member order = displayed order, reader/writer XML order = XSD order (KEY-EXCHANGE-AUTHENTICATION-REFS before KEY-EXCHANGE-REFS is the one displayed-vs-XSD swap, handled independently per Rule 0001.11); all 7 member types + base stamped — no missing references; extend pass on TlsCryptoServiceMapping done (typed list + wrapper reader/writer replace notImplemented — closes its Step 8 Pending-16.4 note); second consumer TlsSecureComProps out of Group6 scope (recorded under Pending 16.4 by the 2026-09-23 audit)]
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9a passed 2026-09-23: full suite 10957 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1138 files unchanged, file-presence parity OK, checklist-vs-methods AST sweep clean both directions; 9b confirmed 2026-09-23 — stamp written
- [ ] `TlsCryptoServiceMapping` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.211) — **finished, stamped `# Spec verified: R23-11`, commit 67315ec0** — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 67315ec0) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 67315ec0): Deviations  [member type TlsCryptoCipherSuite (Table 6.212, p.561 + TlsVersionEnum/TlsPskIdentity closure) absent from src ⇒ tlsCipherSuites kept as dedicated generic list, TLS-CIPHER-SUITES reader/writer notImplemented — recorded under Pending 16.4; rest exact]; Verify (9a) + confirm (9b) — 9a passed 2026-09-23 (same battery as the TlsCryptoCipherSuite row, run after its extend pass landed); 9b confirmed 2026-09-23 — stamp written; extend pass + TLS-CIPHER-SUITES reader/writer coverage landed with the TlsCryptoCipherSuite row (closes this row's Step 8 Pending-16.4 note)
- [ ] `DataTransformationSet` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.1 · after `DataTransformation`/`TransformationTechnology`) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [none: both aggrs modeled exactly as dedicated typed lists; Base → ARElement; docstrings verbatim; reader/writer coverage pre-exists]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `DataPrototypeTransformationProps` — already verified (# Spec verified: R23-11, `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Transformer/__init__.py`) — commit: ba255a82
- [ ] `TransformationISignalProps` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.8 · after `DataPrototypeTransformationProps` (aggr)) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [resolved in-pass (Rule 0014): CSTransformerErrorReactionEnum wire-value drift fixed — two unit tests updated (raw-literal fixtures unaffected); reader enum construction upgraded; no open deviations]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `SOMEIPMessageTypeEnum` (dependency of SOMEIPTransformationISignalProps, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.13, p.779 · member type of SOMEIPTransformationISignalProps.messageType · added by 2026-09-23 dependency audit — was untracked) — verified R23-11 (commit b1630807) — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit b1630807) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b1630807): Deviations  [accepted: XSD SOMEIP-MESSAGE-TYPE-ENUM--SIMPLE carries literal ERROR (error, atp.EnumerationLiteralIndex=0) flagged `atp.Status="removed"` — not modeled, markdown Table 7.13 lists only notification/request/requestNoReturn/response (Rule 0015; TlsVersionEnum LTS-13 precedent); otherwise none: 4 literals modeled exactly in displayed order with XSD wire values, no Base/Attribute rows so no fields/accessors, no fabricated members, no missing referenced classes, no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-23: full suite 10961 passed / 0 failed (--no-coverage), npm run lint clean (flake8 + ruff), black-check 1138 files unchanged, verbatim class-Note + literal-docstring diffs OK, no # type: comments, no parser/writer edits (Steps 5/6 N/A); 9b confirmed 2026-09-24 (user); marker # Spec verified: R23-11 written (commit b1630807)
- [ ] `TlvDataIdDefinition` (dependency of TlvDataIdDefinitionSet, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.31, p.831 · member type of TlvDataIdDefinitionSet.tlvDataIdDefinition · added by 2026-09-23 dependency audit — was untracked) — verified R23-11 (commit 27ea0743) — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 27ea0743) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 27ea0743): Deviations  [none for this class: 4 attrs modeled exactly in displayed order; markdown column-wrap artifacts ("tlv Implementation DataType Element"→tlvImplementationDataTypeElement, "tlvRecord Element"→tlvRecordElement, "AbstractImplementation DataTypeElement"→AbstractImplementationDataTypeElement, "ApplicationRecord Element"→ApplicationRecordElement) joined per XSD mmt.qualifiedName (Rule 0001.5 naming, not a deviation); Base ARObject per most-derived rule — no parent/short_name ctor, no SHORT-NAME on the wire; refs are 0..1 so no plural/adder shape; 3 ref accessors carry RefType per TlsPskIdentity/TlsCryptoCipherSuite precedent, hence no imports of the 3 target classes in the model module (unused imports would trip ruff F401); id Note kept verbatim incl. missing trailing period + "Stereotypes: atpIdentityContributor" tail; wire tag TLV-DATA-ID-DEFINITION taken from the parent group's choice member (XSD L124857), not guessed; no missing referenced classes (all 3 ref targets stamped); no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-23: full suite 10974 passed / 0 failed (--no-coverage, baseline 10961 + 13 new), npm run lint clean (flake8 + ruff), black-check 1140 files unchanged, set-based checklist-vs-methods AST check OK, verbatim docstring diffs OK (class Note + 4 attr Notes on inline comments/getters/setters), Rule 0008 blank-line check OK, no # type: comments, no chains in new reader/writer, reader/writer element order = XSD group order, wire-tag pin green; 9b confirmed 2026-09-24 (user); marker # Spec verified: R23-11 written (commit 27ea0743)
- [ ] `TlvDataIdDefinitionSet` (dependency of SOMEIPTransformationISignalProps, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.30, p.830 · member type of SOMEIPTransformationISignalProps.tlvDataIdDefinition (* ref) · added by 2026-09-23 dependency audit — was untracked; Table 7.30 renders trailing-caption — body sits BEFORE its caption, the body after belongs to Table 7.31) — verified R23-11 (commit f0c94731) — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit f0c94731) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f0c94731): Deviations  [none to-fix for this class; two recorded observations, both no-change: (1) Table 7.30's attribute rows carry NO Note column — the tlvDataIdDefinition member docstrings use the XSD wrapper documentation verbatim ("This aggregation represents the collection of TlVDataTidDefinitions aggregated by the TlvDataIdDefinitionSet", spec typo "TlVDataTidDefinitions" kept), per Rule 0015 XSD-as-source-only-where-markdown-has-no-text; (2) Base chain names UploadableDesignElement + UploadablePackageElement which are absent from src and whose XSD groups are both empty `<xsd:sequence/>` (no XML content) ⇒ most-derived available base AREElement used — orchestrator-directed resolution, documented in Step 1. No missing referenced classes (TlvDataIdDefinition implemented by the prior row, AREElement stamped); no placeholders; naming follows Rule 0001.5 (singular `*` tlvDataIdDefinition → plural field tlvDataIdDefinitions + add/get); no `# Spec verified:` stamp (deferred to 9b)]; Verify (9a) + confirm (9b) — 9a passed 2026-09-23: full suite 10990 passed / 0 failed (--no-coverage, baseline 10974 + 16 new: 6 model / 4 parser / 6 writer), npm run lint clean (flake8 + ruff), black + black-check 1142 files unchanged, set-based checklist-vs-methods AST check OK (__init__/getTlvDataIdDefinitions/addTlvDataIdDefinition), verbatim docstring diffs OK (class Note + Tags tail from markdown L21462; attr comment/getter/adder = XSD wrapper documentation verbatim), no # type: comments, no chains in … (full per-step evidence retained at commit f0c94731)
- [ ] `SOMEIPTransformationISignalProps` (dependency of TransformationISignalProps, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.11, p.778 · concrete subclass of TransformationISignalProps (XSD SOME-IP-TRANSFORMATION-I-SIGNAL-PROPS) · added by 2026-09-22 Group6 member-type audit — was untracked; closure audited 2026-09-23 — member types SOMEIPMessageTypeEnum/TlvDataIdDefinitionSet queued above) — commit: 55ff2098
  - [ ] Step 1 — Sync members & description from spec — Table 7.11, p.778 (pdf_page.py confirmed); `<<atpVariation>>` concrete class, Base ARObject/Describable/TransformationISignalProps → most-derived stamped TransformationISignalProps; Note "The class SOMEIPTransformationISignalProps specifies ISignal specific configuration properties for SOME/IP transformer attributes."; 9 attrs in displayed order (markdown cell wraps joined per XSD mmt.qualifiedName): implementsLegacyStringSerialization (Boolean 0..1, atp.Status=obsolete but tabulated in R23-11 ⇒ modeled), interfaceVersion/isDynamicLengthFieldSize (PositiveInteger/Boolean), messageType (SOMEIPMessageTypeEnum 0..1), sizeOfArrayLengthFields/sizeOfStringLengthFields/sizeOfStructLengthFields/sizeOfUnionLengthFields (PositiveInteger 0..1), tlvDataIdDefinition (TlvDataIdDefinitionSet * ref → tlvDataIdDefinitionRefs, DEST TLV-DATA-ID-DEFINITION-SET--SUBTYPES-ENUM confirmed at XSD L111536); **wire element is SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS (XSD L111371/L66826 — the batch memo's "SOME-IP-" prefix is a typo)** → SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS-VARIANTS → -CONDITIONAL; content group (XSD L111386) modeled order = displayed order: IMPLEMENTS-LEGACY-STRING-SERIALIZATION → INTERFACE-VERSION → IS-DYNAMIC-LENGTH-FIELD-SIZE → MESSAGE-TYPE → SIZE-OF-ARRAY/STRING/STRUCT/UNION-LENGTH-FIELDS → TLV-DATA-ID-DEFINITION-REFS (wrapper → TLV-DATA-ID-DEFINITION-REF); XSD-only removed attrs IMPLEMENTS-SOMEIP-STRING-HANDLING / SESSION-HANDLING-SR / TLV-DATA-IDS / TLV-DATA-ID-0-REFS all atp.Status="removed", absent from the table, and grep of tests/src/examples finds no fixture usage ⇒ not modeled (Rule 0015/0001.3)
  - [x] Step 2 — Write model class unit test (Red) — Test_SOMEIPTransformationISignalProps in test_Transformer.py (after Test_TlvDataIdDefinitionSet, mirroring source placement after EndToEndTransformationISignalProps): verbatim class-Note docstring assertion, no-`__init__`-docstring, heritage (TransformationISignalProps + Describable, not ARElement), 9-attr defaults, 8 scalar get/set round-trip + chaining + None no-op (enum-setter pin on messageType: SOMEIPMessageTypeEnum().setValue(REQUEST_NO_RETURN)), adder pin (append of 2 refs + identity + None no-op) (Red: ImportError — class did not exist)
  - [x] Step 3 — Implement model class (Green) — SOMEIPTransformationISignalProps(TransformationISignalProps) in Transformer/__init__.py directly after EndToEndTransformationISignalProps (no-arg ctor per E2E precedent): 9 PEP 526 members in displayed order (Optional[Boolean]/Optional[PositiveInteger]/Optional[SOMEIPMessageTypeEnum]; dedicated typed list tlvDataIdDefinitionRefs: List[RefType] per Rule 0004/0001.5), getter-first scalar pairs, adder-first ref-list pair (addTlvDataIdDefinitionRef → getTlvDataIdDefinitionRefs), None-no-op chaining setters; SOMEIPMessageTypeEnum/TlvDataIdDefinitionSet already in-module (prior batch commits); 66 passed (54 prior + 12 new)
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — new class: no pre-existing docstrings; all written fresh and programmatically diff-verified (AST + source-text audit): class docstring = markdown L20066 Note verbatim; all 9 inline `__init__` comments + 18 accessor docstrings = attr Notes verbatim (spec's own `release!"` stray quote + `Tags: atp.Status=obsolete` tail kept; setter/adder None no-op sentences appended); `__init__` carries no docstring; Rule 0008 one-blank-line spacing OK; no `# type:` comments
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new parser test test_SOMEIP_transformation_isignal_props.py (direct readSOMEIPTransformationISignalProps on the VARIANTS/CONDITIONAL fragment: all 9 elements + values incl. MESSAGE-TYPE "REQUEST-NO-RETURN" with constructed-enum type pin + TLV-DATA-ID-DEFINITION-REFS with 2 DESTs + base CS-ERROR-REACTION/TRANSFORMER-REF, optional-absent case, ISignal TRANSFORMATION-I-SIGNAL-PROPSS dispatch test, parse→write→reparse) + new writer test test_SOMEIP_transformation_isignal_props.py (wrapper-form pin SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS → -VARIANTS → -CONDITIONAL, conditional content order = XSD, enum literal + refs wrapper + DESTs, empty-omits case, ISignalGroup dispatch test, write→re-parse round-trip); 9 Red (4 parser AttributeError/no-dispatch + 5 writer)
  - [x] Step 6 — Update parser & writer (Green) — readSOMEIPTransformationISignalProps (readTransformationISignalProps + TRANSFORMER-REF + getChildElementOptionalBooleanValue ×2 + getChildElementOptionalPositiveInteger ×5 + MESSAGE-TYPE enum construction via getChildElementOptionalLiteral per CS-ERROR-REACTION/CryptoServiceCertificate precedent + TLV-DATA-ID-DEFINITION-REFS via getChildElementRefTypeList wrapper path → adder, XSD order) added after readEndToEndTransformationISignalProps; writeSOMEIPTransformationISignalProps (wrapper SubElement ×3 + writeTransformationISignalProps + TRANSFORMER-REF + setChildElementOptionalBooleanValue/PositiveInteger/Literal + TLV-DATA-ID-DEFINITION-REFS wrapper via getTlvDataIdDefinitionRefs, XSD order) added after writeEndToEndTransformationISignalProps; SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS elif branches added to readISignalTransformationISignalProps + readISignalGroupTransformationISignalProps and to writeISignalTransformationISignalProps + writeISignalGroupTransformationISignalProps (all four dispatch points next to the E2E branch); SOMEIPTransformationISignalProps added to both import blocks (+ SOMEIPMessageTypeEnum in the parser for enum construction); 95 passed across the touched files (2 initial Green failures were test-file bugs — round-trip re-parse passed root[0] instead of root[0][0] like the E2E writer test, PARENT wrapper layer — fixed in tests, product code untouched)
  - [x] Step 7 — Update checklist comment — 6-column parity checklist with release column, Table 7.11 p.778 citation; 19 method rows in source order (getter-first scalar pairs, adder-first ref-list pair); __init__ row [—] reader/writer; reader on setter/adder rows / writer on getter rows; set-based checklist-vs-methods AST check OK; marker deferred to 9b (batch confirmation)
  - [x] Step 8 — Deviations  [none to-fix for this class; recorded observations, all no-change: (1) XSD-only attr disposition (Rule 0015/0001.3, orchestrator-directed): IMPLEMENTS-SOMEIP-STRING-HANDLING (XSD content group L111438) is absent from the R23-11 Table 7.11 AND flagged atp.Status="removed", and grep of src/tests/examples finds no fixture usage ⇒ NOT modeled; same disposition for the other three removed-status XSD-only members SESSION-HANDLING-SR / TLV-DATA-IDS / TLV-DATA-ID-0-REFS; (2) implementsLegacyStringSerialization modeled despite atp.Status="obsolete" — it IS an R23-11 table row (obsolete-but-tabulated precedent); (3) markdown cell-wrap artifacts joined per XSD mmt.qualifiedName ("implements LegacyString Serialization"→implementsLegacyStringSerialization, "isDynamic LengthFieldSize"→isDynamicLengthFieldSize, "SOMEIPMessageType Enum"→SOMEIPMessageTypeEnum, "sizeOf{Array,String,Struct,Union} LengthFields"→…LengthFields, "tlvDataId Definition"→tlvDataIdDefinition) — Rule 0001.5 naming, not deviations; (4) Note-text render wraps resolved against the XSD documentation: "SOME/ IP specification"/"SOME/ IP header"→"SOME/IP", "Data Prototypes"→"DataPrototypes" (sizeOfStruct/UnionLengthFields Notes); the spec's own stray closing quote in `release!"` kept verbatim (XSD documentation carries it too) and the Note cell's `Tags: atp.Status=obsolete` tail kept verbatim per prior-row convention; (5) wire element is SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS per XSD L111371/L66826/L66932 — the batch memo's "SOME-IP-" prefix was a typo, XSD is wire ground truth; (6) no missing referenced classes (SOMEIPMessageTypeEnum c7ab3d96, TlvDataIdDefinitionSet b5006359 — stamped-pending, TransformationISignalProps stamped); no placeholders]
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9a passed 2026-09-24: full suite 11336 passed / 0 failed (--no-coverage, baseline 11325 + 11 new from refactoring), npm run lint clean, black + black-check clean, set-based checklist-vs-methods AST check OK, verbatim docstring diffs OK (class Note + 18 accessor docs from Table 7.11 verbatim; no # type: comments), reader/writer coverage complete (all 9 attrs + 4 dispatch points: readISignalTransformationISignalProps + readISignalGroupTransformationISignalProps + writeISignalTransformationISignalProps + writeISignalGroupTransformationISignalProps all wired and green), enum MESSAGE-TYPE construction green, TLV-DATA-ID-DEFINITION-REFS wrapper dispatch green; naming correction applied: SOMEIPTransformationISignalProps → SOMEIPTransformationISignalProps (per spec Table 7.11 / XSD L111371/L66826, commit 127133ba); 9b confirmed 2026-09-24 (user); marker # Spec verified: R23-11 written (commit TBD)
- [ ] `UserDefinedTransformationISignalProps` (dependency of TransformationISignalProps, R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 7.28, p.828 · concrete subclass of TransformationISignalProps (XSD USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS) · added by 2026-09-22 Group6 member-type audit — was untracked; closure audited 2026-09-23 — zero attribute rows, base stamped) — commit: 30118276 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 30118276) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 30118276): Deviations  [none to-fix for this class; recorded observations, all no-change: (1) zero attribute rows (single `-` placeholder) modeled exactly — shape = base + nothing, zero own fields/accessors, mirroring the J1939NmEcu zero-attr precedent; (2) wire element USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS per XSD L66827/L66933/L129119 — batch memo name confirmed correct this time (contrast the SOMEIP row's "SOME-IP-" typo); (3) -VARIANTS → -CONDITIONAL wrapper read/written exactly like the E2E and SOMEIP siblings; the Conditional's optional VARIATION-POINT (XSD L129164) is not modeled — consistent with E2E/SOMEIP conditionals which also carry it unmodeled; (4) no missing referenced classes (base TransformationISignalProps stamped); no placeholders]; Verify (9a) + confirm (9b) — 9a passed 2026-09-23: own tests 13 passed (4 model / 5 parser / 4 writer), full suite 11025 passed / 0 failed (--no-coverage, baseline 11012 + 13 new), npm run lint clean (flake8 + ruff), black + black-check 1146 files unchanged, set-based checklist-vs-methods AST check OK (rows == ['__init__']), verbatim docstring diff OK (class Note = markdown L21410 verbatim; no pre-existing docstrings to wipe — new class; no # type: comments; no chains in new reader/writer; Rule 0013.1 leveling OK — readUserDefinedTransformationISignalProps → readTransformationISignalProps only, mirrors readSOMEIPTransformationISignalProps), reader/writer element order = XSD group order (base CS-ERROR-REACTION → tail TRANSFORMER-REF vi … (full per-step evidence retained at commit 30118276)
- [ ] `SenderRecCompositeTypeMapping` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 5.27) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [none: zero attribute rows modeled exactly; Base ARObject; docstring verbatim; SENDER-REC-ARRAY-TYPE-MAPPING dispatch gap belongs to SenderRecArrayTypeMapping (queued next row)]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `SenderRecArrayTypeMapping` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 5.28 · after `SenderRecArrayElementMapping`/`TextTableMapping`) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [resolved in-step (Rule 0014): naming deviation senderToSignal → senderToSignalTextTableMapping fixed (only model + own test referenced it); missing reader/writer coverage added; no open deviations]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `NmClusterCoupling` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.305) — commit: 9c8e10b3 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 9c8e10b3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9c8e10b3): Deviations  [none: zero attribute rows modeled exactly; Base ARObject + VariationPointCapable mixin per XSD VARIATION-POINT; docstring verbatim; FLEXRAY-NM-CLUSTER-COUPLING dispatch gap belongs to FlexrayNmClusterCoupling (own table, separate row — recorded under Pending 16.4)]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `NmCluster` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.299) — commit: ae484710 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit ae484710) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ae484710): Deviations  [accepted legacy: nmChannelId absent from R23-11 AND R4.3.1 tables (atp.Status=removed, pre-R4.3.1) but element still in R23-11 XSD and reader/writer coverage pre-exists — kept as optional legacy member per Rule 0019 spirit, docstring = XSD old description; naming fixes recorded: readUdpNmNode→createUdpNmNode, _nmSynchronizingNetwork→nmSynchronizingNetwork; createFlexrayNmNode deferred to FlexrayNmNode row (needs FLEXRAY-NM-NODE reader coverage)]; Verify (9a) + confirm (9b) — 9a run at batch level; 9b confirmed 2026-09-23; legacy nmChannelId re-verified vs R4.3.1 (absent from R4.3.1/R23-11 spec tables, present as atp.Status=removed in both XSDs); feat commit ae484710
- [ ] `FlexrayNmCluster` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.306) — commit: 9c8e10b3
  - [ ] Step 1 — Sync members & description from spec — Table 6.306, p.678; concrete, Base → `NmCluster`; 10 attrs all 0..1 attr in displayed order: nmCarWakeUpBitPosition/nmCarWakeUpFilterNodeId (PositiveInteger), nmCarWakeUpFilterEnabled/nmCarWakeUpRxEnabled (Boolean), nmDataCycle/nmRepetitionCycle/nmVotingCycle (Integer), nmMainFunctionPeriod/nmRemoteSleepIndicationTime/nmRepeatMessageTime (TimeValue); XML order per XSD group FLEXRAY-NM-CLUSTER = displayed order (removed siblings NM-CONTROL-BIT-VECTOR-ACTIVE/NM-DATA-ENABLED/NM-DETECTION-LOCK/NM-MESSAGE-TIMEOUT-TIME/NM-READY-SLEEP-COUNT/NM-REPEAT-MESSAGE-BIT-ACTIVE not modeled); Note per XSD "NmPdu" (markdown wrap "Nm Pdu"), "CareWakeUp" typo kept verbatim
  - [x] Step 2 — Write model class unit test (Red) — 3 Red: fabricated docstring, all 10 accessors missing (defaults + get/set/None-no-op)
  - [x] Step 3 — Implement model class (Green) — class extended with 10 PEP 526 members in displayed order + typed chaining accessors, None no-op setters
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — class Note + all 10 attr Notes verbatim on inline comments + getters + setters (None no-op sentences appended)
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new parser+writer test files: field values, exact XSD element-order assertion, empty-omits case, NM-CLUSTERS wrapper dispatch, write→re-parse round-trip; 7 Red (no reader/writer/dispatch/createFlexrayNmCluster)
  - [x] Step 6 — Update parser & writer (Green) — readFlexrayNmCluster + writeFlexrayNmCluster added (XSD order); FLEXRAY-NM-CLUSTER branches in readNmConfigNmClusters/writeNmConfigNmClusters; NmConfig.createFlexrayNmCluster factory added
  - [x] Step 7 — Update checklist comment — 6-column parity checklist, Table 6.306 p.678 citation, release column; marker deferred to 9b
  - [x] Step 8 — Deviations  [in-pass (Rule 0016.4/0001.10): NmConfig.createFlexrayNmCluster factory created (needed by FLEXRAY-NM-CLUSTER reader dispatch); six removed-status sibling attributes of the XSD group not modeled (absent from R23-11 table, no fixture usage)]
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `FlexrayNmEcu` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.307) — commit: 9c8e10b3
  - [ ] Step 1 — Sync members & description from spec — Table 6.307, p.679; concrete, Base → `BusspecificNmEcu`; 2 attrs all 0..1 attr in displayed order: nmHwVoteEnabled (Boolean), nmMainFunctionAcrossFrCycle (Boolean); XML order per XSD group FLEXRAY-NM-ECU: NM-HW-VOTE-ENABLED → NM-MAIN-FUNCTION-ACROSS-FR-CYCLE (removed NM-REPEAT-MESSAGE-BIT-ENABLE not modeled); Note "crosses theFlexRay" typo verified against XSD — kept verbatim
  - [x] Step 2 — Write model class unit test (Red) — 3 Red: fabricated docstring, both accessors missing (defaults + get/set/None-no-op)
  - [x] Step 3 — Implement model class (Green) — 2 PEP 526 members + typed chaining accessors, None no-op setters
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — class Note + both attr Notes verbatim on inline comments + getters + setters
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new parser+writer test files: field values, XSD element-order assertion, BUS-DEPENDENT-NM-ECUS wrapper dispatch, empty-element case, write→re-parse round-trip; 6 Red (no reader/writer/dispatch)
  - [x] Step 6 — Update parser & writer (Green) — readFlexrayNmEcu + writeFlexrayNmEcu added; FLEXRAY-NM-ECU branches in readBusDependentNmEcus/writeBusDependentNmEcus
  - [x] Step 7 — Update checklist comment — 6-column parity checklist, Table 6.307 p.679 citation, release column; marker deferred to 9b
  - [x] Step 8 — Deviations  [none: both attrs modeled exactly; docstrings verbatim; removed-status sibling NM-REPEAT-MESSAGE-BIT-ENABLE not modeled (absent from R23-11 table)]
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `FlexrayNmNode` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.309) — commit: 9c8e10b3
  - [ ] Step 1 — Sync members & description from spec — Table 6.309, p.679; concrete, Base → `NmNode`; zero attribute rows (XSD group FLEXRAY-NM-NODE carries only removed NM-INSTANCE-ID); aggregated by NmCluster.nmNode (XSD choice member FLEXRAY-NM-NODE)
  - [x] Step 2 — Write model class unit test (Red) — verbatim class-Note docstring assertion (Red: fabricated), no-`__init__`-docstring, heritage (NmNode), zero own attribute rows
  - [x] Step 3 — Implement model class (Green) — shape already spec-correct: base NmNode, zero attrs
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — fabricated docstring replaced with verbatim Note
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new parser+writer test files via the NM-NODES wrapper dispatch (inherited NmNode content: CONTROLLER-REF/NM-NODE-ID values, empty-wrapper case, write→re-parse round-trip); 4 Red (no FLEXRAY-NM-NODE dispatch)
  - [x] Step 6 — Update parser & writer (Green) — FLEXRAY-NM-NODE branches in readNmClusterNmNodes/writeNmClusterNmNodes; writeFlexrayNmNode helper; NmCluster.createFlexrayNmNode factory
  - [x] Step 7 — Update checklist comment — 6-column parity checklist, Table 6.309 p.679 citation, `__init__` row with `[—]` reader/writer; marker deferred to 9b
  - [x] Step 8 — Deviations  [in-pass (Rule 0016.4/0001.10): NmCluster.createFlexrayNmNode factory created (needed by FLEXRAY-NM-NODE reader dispatch); removed-status NM-INSTANCE-ID not modeled (absent from R23-11 table)]
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `UdpNmEcu` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.316) — commit: 9c8e10b3
  - [ ] Step 1 — Sync members & description from spec — Table 6.316, p.688; concrete, Base → `BusspecificNmEcu`; R23-11 table has ZERO attribute rows; XSD group UDP-NM-ECU carries NM-REPEAT-MSG-INDICATION-ENABLED (removed 4.3.0, never modeled, not in R4.3.1 table) + NM-SYNCHRONIZATION-POINT-ENABLED (removed) — combine case
  - [x] Step 2 — Write model class unit test (Red) — 2 Red: fabricated class docstring + legacy attr docstring not the R4.3.1 Note; get/set/None-no-op and heritage already covered
  - [x] Step 3 — Implement model class (Green) — legacy member kept per Rule 0019 combine case: nmSynchronizationPointEnabled documented in R4.3.1 Table 6.238 p.431, reader/writer coverage pre-exists; PEP 526 annotation `Optional[Boolean]` (was bare `Boolean`), typed accessor signatures
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — class Note "Udp NM specific ECU attributes." verbatim; legacy attr docstring = R4.3.1 Note verbatim on inline comment + getter + setter (None no-op sentence appended)
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new parser+writer test files: legacy element value, XSD order pin, empty-element case, BUS-DEPENDENT-NM-ECUS dispatch, write→re-parse round-trip; all pass immediately — reader/writer coverage pre-exists, honestly noted
  - [x] Step 6 — Update parser & writer (Green) — no changes needed: readUdpNmEcu/writeUdpNmEcu already cover NM-SYNCHRONIZATION-POINT-ENABLED via BUS-DEPENDENT-NM-ECUS dispatch
  - [x] Step 7 — Update checklist comment — 6-column parity checklist with DUAL `# Spec:` lines (R23-11 Table 6.316 p.688 + R4.3.1 Table 6.238 p.431), legacy rows carry release R4.3.1; marker deferred to 9b
  - [x] Step 8 — Deviations  [accepted legacy (R4.3.1 Table 6.238, p.431); removed in R23-11 — nmSynchronizationPointEnabled kept per Rule 0019 (older verified corpus documents it, XSD element still present with atp.Status=removed, reader/writer coverage pre-exists); NM-REPEAT-MSG-INDICATION-ENABLED (removed 4.3.0, absent from R4.3.1 table too) not modeled — observation only]
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `J1939NmCluster` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.319) — commit: 9c8e10b3 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 9c8e10b3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9c8e10b3): Deviations  [in-pass (Rule 0016.4/0001.10): NmConfig.createJ1939NmCluster factory created (needed by J-1939-NM-CLUSTER reader dispatch)]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `J1939NmEcu` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.323) — commit: 9c8e10b3 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 9c8e10b3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9c8e10b3): Deviations  [none: zero attribute rows modeled exactly; docstring verbatim]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `NmConfig` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.298 · after all NM classes above (aggrs `nmCluster`, `nmClusterCoupling`, `nmIfEcu`)) — commit: 757aea1d — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 757aea1d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 757aea1d): Deviations  [in-pass: createFlexrayNmCluster/createJ1939NmCluster + list appends recorded under their own rows; FLEXRAY-NM-CLUSTER-COUPLING in NM-CLUSTER-COUPLINGS wrapper still notImplemented — belongs to FlexrayNmClusterCoupling (recorded under Pending 16.4); LIN-NM-CLUSTER choice member is atp.Status=removed XSD-only — recorded under Pending 16.4, not modeled]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 757aea1d
- [ ] `IPduMapping` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 8.3) — commit: 9c8e10b3 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 9c8e10b3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9c8e10b3): Deviations  [resolved in-step (Rule 0014): reader/writer silent drop of INTRODUCTION/PDU-MAX-LENGTH/PDUR-TP-CHUNK-SIZE fixed; naming sourceIpduRef → sourceIPduRef fixed; observation: VARIATION-POINT (XSD-only, not a Table 8.3 attribute row) not read/written — consistent with sibling ISignalMapping/FrameMapping, mixin kept]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `PduMappingDefaultValue` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 8.5) — commit: 9c8e10b3 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit 9c8e10b3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9c8e10b3): Deviations  [resolved in-step (Rule 0014): add* semantics violation fixed (list-assign → append); reader/writer silent drop of DEFAULT-VALUE-ELEMENTS fixed; housekeeping: leftover sourceIpduRef→sourceIPduRef rename in tests/.../Fibex/test_Fibex4Multiplatform.py (missed by the IPduMapping row) folded into this commit]; Verify (9a) + confirm (9b) — 9b confirmed 2026-09-23 (batch); feat commit 9c8e10b3
- [ ] `RtePluginProps` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 14.5) — **finished, stamped `# Spec verified: R23-11`** — commit: ec7fa0b5 — **versions drift re-sync queued per issue #1205** (prior R23-11 sync (commit ec7fa0b5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ec7fa0b5): Deviations — none; EcucContainerValue is an existing member type; Verify (9a) + confirm (9b) — focused model/parser/writer tests pass; 9b confirmed by user in this session; stamp written
## Pending 16.4 resolution (NEW — not in src)

- `MacMulticastConfiguration` (R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.136) — concrete subclass of NetworkEndpointAddress, aggregated by NetworkEndpoint.networkEndpointAddress (XSD choice member MAC-MULTICAST-CONFIGURATION); discovered 2026-09-21 during `NetworkEndpointAddress` sync; not yet in src
- `Ipv4AddressSourceEnum` (R23-11 · own enumeration table) — member type of Ipv4Configuration.ipv4AddressSource; not yet in src (reader currently stores a literal)
- `HttpTp` (R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.124) — concrete subclass of TransportProtocolConfiguration (XSD choice member HTTP-TP); discovered 2026-09-21 during `TransportProtocolConfiguration` sync; not yet in src
- `Ieee1722Tp` (R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · own table) — concrete subclass of TransportProtocolConfiguration (XSD choice member IEEE-1722-TP); not yet in src
- `RtpTp` (R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · own table) — concrete subclass of TransportProtocolConfiguration (XSD choice member RTP-TP); not yet in src
- `FlexrayNmScheduleVariant` (R23-11 · AUTOSAR_CP_TPS_SystemTemplate · Table 6.310, p.680) — member type of FlexrayNmClusterCoupling.nmScheduleVariant; not yet in src; FLEXRAY-NM-CLUSTER-COUPLING reader/writer dispatch also missing (FlexrayNmClusterCoupling class itself exists in src but is not queued in this group); discovered 2026-09-21 during `NmClusterCoupling` sync
- `LinNmCluster` (R23-11 · XSD-only · AUTOSAR_00052.xsd group LIN-NM-CLUSTER, line 77474) — concrete subclass of NmCluster (XSD choice member LIN-NM-CLUSTER in NM-CLUSTERS), but carries atp.Status="removed" in R23-11 and has no own table; NOT created — queued here only for the record; discovered 2026-09-21 during `NmConfig` sync
- `TlsCryptoCipherSuite` (R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.212, p.561) — member type of TlsCryptoServiceMapping.tlsCipherSuite (XSD wrapper TLS-CIPHER-SUITES, choice member TLS-CRYPTO-CIPHER-SUITE); TLS-CIPHER-SUITES reader/writer currently notImplemented; discovered 2026-09-22 during `TlsCryptoServiceMapping` sync; **partially queued 2026-09-22** — TlsVersionEnum, TlsPskIdentity, TlsCryptoCipherSuite, CryptoServicePrimitive now have queue rows (see above, dependency-first before TlsCryptoServiceMapping); remaining closure members — full closure confirmed & queued 2026-09-22 (CryptoServicePrimitive, TlsCryptoCipherSuiteProps, CryptoEllipticCurveProps, CryptoSignatureScheme — memo previously mislabeled TlsSignatureScheme, CryptoCertificateAlgorithmFamilyEnum, CryptoCertificateFormatEnum, CryptoServiceCertificate; all rows above, dependency-first before TlsCryptoCipherSuite); this Pending-16.4 entry is resolved — see queue rows
- `SOMEIPTransformationISignalProps` / `UserDefinedTransformationISignalProps` (R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · table ids TBC at Step 1) — concrete subclasses of TransformationISignalProps (XSD SOME-IP-/USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS); discovered 2026-09-22 by Group6 member-type audit (were untracked); **queued 2026-09-22** — see rows above
- `TlsSecureComProps` (R23-11 · XSD-only · AUTOSAR_00052.xsd complexType TLS-SECURE-COM-PROPS) — second consumer of TlsCryptoCipherSuite (Table 6.212 "Aggregated by: TlsCryptoServiceMapping.tlsCipherSuite, TlsSecureComProps.tlsCipherSuite"); not in src, no own table in R23-11 or R4.3.1 markdown (checked 2026-09-23); discovered by the 2026-09-23 dependency audit; NOT in the Group 6 input list (consumer of a queue class, not a member type of any pending row) — recorded for the record, out of this group's queue; to be picked up by whichever group owns the remaining SecureCommunication classes

## Not queued

_(none)_
