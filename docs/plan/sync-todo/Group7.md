# Sync todo: Group 7 — ECU resource, Crypto/IDS, DoIP, Firewall, remaining

Input: `Group 7 — ECU resource, Crypto/IDS, DoIP, Firewall, remaining` of `docs/examples/sync_class_groups.md` · Generated: 2026-08-30 · Queue order = row order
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

> **XSD-only re-verification 2026-09-22** (all 25 XSD-only classes src-wide re-checked against every R23-11 + R4.3.1
> markdown table caption/class-header cell and `pdf_page.py` — Rule 0002: `# XSD verified:` only when no table exists):
> - **6 queued candidate rows corrected above** (header citations replaced): `CryptoKeySlot` (SecurityExtract Table B.5),
>   `IdsPlatformInstantiation` (B.13), `IdsmModuleInstantiation` (B.14), `PlatformModuleEthernetEndpointConfiguration`
>   (B.19), `VariableDataPrototypeInSystemInstanceRef` (SystemTemplate Table B.3), `ComponentInSystemInstanceRef`
>   (SystemTemplate Table B.1). All six were appendix letter-numbered tables missed by numeric-regex searches
>   (Group3 E.81/D.17/D.4 class of miss); `pdf_page.py` does not index appendix tables, so page numbers need direct
>   PDF search at Step 1. Sync them from the tables → `# Spec verified: R23-11`, NOT `# XSD verified:`.
> - **2 stamped src classes are MISCLASSIFIED** (`# XSD verified:` but a table exists) — need a Rule 0012.3 drift
>   re-sync before re-stamping:
>   `ComponentInCompositionInstanceRef` (SWComponentTemplate/Composition/InstanceRefs.py — R23-11 swc TPS **Table D.13**
>   + TimingExtensions **Table D.19**; R4.3.1 swc D.14 / TimingExtensions B.14) and
>   `SdClientConfig` (SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py — no R23-11 table; **R4.3.1**
>   AUTOSAR_TPS_SystemTemplate **Table 6.172**, PDF p.356 → sync from R4.3.1 per Rule 0016.3, marker
>   `# Spec verified: R4.3.1`).
> - **Confirmed genuinely XSD-only (17)**: BswClientPolicy, BswDataSendPolicy, BswInternalTriggeringPointPolicy,
>   BswParameterPolicy, BswPerInstanceMemoryPolicy, BswReleasedTriggerPolicy, CanXlProps, DdsRule,
>   ModeInSwcBswInstanceRef, OperationArgumentInComponentInstanceRef, OrientEnum, PortInterfaceBlueprintMapping,
>   PortPrototypeBlueprintMapping, TraceableTable, Url, V2xSupportEnum, VariableInComponentInstanceRef — no own
>   table in either corpus and no PDF caption (appendix limitation noted; their XSD basis stands).

> **Checklist deviation guideline 2026-09-23 (inherited accessors — Rule 0006 batch AST sweep
> finding):** the sweep found one intra-batch inconsistency. `HwAttributeValue`
> (HwElementCategory.py) lists `getVariationPoint`/`setVariationPoint` checklist rows although
> both methods are inherited from `VariationPointCapable` (no in-body definition) — the rows
> carry the reader/writer columns for the VARIATION-POINT element that
> readHwAttributeValue/writeHwAttributeValue serialize (row Step 8, deviation 1). `ECUMapping`
> (ECUResourceMapping.py), same `VariationPointCapable` base and same own-writer
> VARIATION-POINT emission, lists no such rows — its coverage is recorded in the row's Step 6
> note (ComManagementMapping precedent) instead.
> - **Accepted as-is:** HwAttributeValue's two rows stay — they are accurate, tested coverage;
>   removing them would churn a class pending 9b for bookkeeping only. Do not "normalize" either
>   class when touching it again.
> - **Future modification guideline:** parity-checklist rows cover methods defined in the class
>   body; do NOT add rows for purely inherited accessors. When a class's own reader/writer
>   serializes a base-owned element (VARIATION-POINT etc.), record that in the row's Step 6/8
>   notes (ECUMapping form). Note the Rule 0006 sweep compares checklist rows against in-body
>   methods only, so inherited-row checklists keep flagging as false positives.

## Queue (dependency-first)

> **Moved:** `HwPin`, `HwPinGroup`, `HwType`, `HwElement`, `FirewallRule`, `StateDependentFirewall` — wrong-heritage uuid-move blockers — moved into `Group1.md` ahead of the `Identifiable` row
> (dependency-first: the uuid move cannot run until they derive from `Identifiable`).

- [ ] `ComponentInCompositionInstanceRef` (re-sync · **Rule 0012.3 drift — stamped `# XSD verified:` misclassified, spec table found 2026-09-22** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · **Table D.13** (identical sibling copies: TimingExtensions Table D.19; R4.3.1 swc D.14 / TimingExtensions B.14) · in src (SWComponentTemplate/Composition/InstanceRefs.py) — re-run the full 9-step against the table, then re-issue the marker as `# Spec verified: R23-11` · **CORRECTION 2026-09-22: Table D.13 has 3 attrs (base, contextComponent ordered, targetComponent) — the earlier "5 members" note (contextPPort/targetModeGroup) belonged to a neighbouring instance-ref table, not D.13 (all four sibling copies re-checked)** — commit: 02e863a5 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 02e863a5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 02e863a5): Deviations — (1) BASE-REF read/written although the XSD group comments out the atpDerived base association (Table D.13 row + ComponentInSystemInstanceRef Table B.1 / OperationInSystemInstanceRef family precedent); (2) readARObject/writeARObject added to the helpers (previously absent vs siblings — checksum/timestamp attrs now round-trip; VDPIR Step 8 precedent, no fixture carries them); (3) todo header's earlier "5 members" claim corrected (see row note) — real D.13 has 3 attrs; (4) targetComponent table mult 0..1 vs R4.3.1 copies' "1" → Optional per R23-11 (governing release); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `SdClientConfig` (re-sync · **Rule 0012.3 drift — stamped `# XSD verified:` misclassified, spec table found 2026-09-22** · **R4.3.1 fallback** (no R23-11 table) · autosar/R4.3.1/markdown/AUTOSAR_TPS_SystemTemplate.md · **Table 6.172**, PDF p.356 · in src (SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py) — re-run the full 9-step against the R4.3.1 table and re-issue the marker as `# Spec verified: R4.3.1` with release column R4.3.1 (Rule 0016.3) · Step 1 must diff every existing XSD-based member against the R4.3.1 text — drift expected both ways — commit: 8e0c8857 — **versions drift re-sync queued per issue #1206** (prior R4.3.1 sync (commit 8e0c8857) kept as audit trail; previous stamp `# Spec verified: R4.3.1` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8e0c8857): Deviations — (1) ttl table mult "1" vs XSD minOccurs=0 → field stays Optional (repo convention, no code impact); (2) no combine case: both releases' XSD groups match the table exactly — the feared "XSD-built members R4.3.1 lacks" do not exist for this class; (3) existing model test's plain-int setter calls (setClientServiceMajorVersion(1)) kept — pre-existing looser typing in that legacy test, covered by the new identity-typed round-trip test; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `HwAttributeDef` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_ECUResourceTemplate · Table 2.13 · *(existing member)*) — commit: 3912963b — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 3912963b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 3912963b): Deviations — pre-existing drift fixed: (1) markdown word-splits in docstrings corrected to XSD text; (2) addHwAttributeLiteral accepted None (appended None) → guarded; (3) writer child order violated XSD → reordered; setHwAttributeLiterals kept (used by tests, harmless superset of spec); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `HwCategory` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_ECUResourceTemplate · Table 2.11 · after `HwAttributeDef` (aggr `hwAttributeDef`)) — commit: b7e2199a
  - note (2026-12-13, `XSD-BASE`): direct base `ARElement` but the R23-11 complexType sequences `ATP-DEFINITION` (→ `AtpDefinition`) as the parent group — the re-sync must settle the branch and move the members with it. Proposed source: AUTOSAR_CP_TPS_ECUResourceTemplate Table 2.11 (PDF-based, R23-11 corpus).
  - [x] Step 1 — Sync members & description from spec — Table 2.11 p.24: concrete, Base closure (ARElement, ARObject, AtpDefinition, CollectableElement, Identifiable, MultilanguageReferrable, PackageableElement, Referrable) → most-derived existing = `ARElement` (PostBuildVariantCriterion precedent; repo AtpDefinition derives Referrable-only); aggregated by ARPackage.element (createHwCategory dispatch exists both ends); 1 attr: hwAttributeDef (HwAttributeDef * aggr → field `hwAttributeDefs`); XSD group HW-CATEGORY (AUTOSAR_00052.xsd l.65725) = HW-ATTRIBUTE-DEFS wrapper only; Note verbatim incl "Tags: atp.recommendedPackage=HwCategorys"
  - [x] Step 2 — Write model class unit test (Red) — HwCategory section rewritten: verbatim Note docstring, no-`__init__`-docstring, concrete ARElement/Identifiable/CollectableElement subclass checks, defaults, addHwAttributeDef (append/None-noop/self), createHwAttributeDef guard; 4 Red (fabricated docstring, `__init__` docstring, base not ARElement, adder missing)
  - [x] Step 3 — Implement model class (Green) — base `(PackageableElement, AtpDefinition)` double-init → `ARElement` single super() chain (reader/writer already treated it as ARElement via readARElement/writeARElement); addHwAttributeDef added; createHwAttributeDef kept (guard) with `pin_group` local renamed `attribute_def`; unused PackageableElement/AtpDefinition imports removed
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — Note verbatim with Tags suffix on class; attr Note "This aggregation describes particular hardware attribute definition." on inline comment + all three accessors, None-no-op sentence on the adder
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new tests/test_armodel/parser/test_hw_category.py + tests/test_armodel/writer/test_hw_category.py (populated + empty + ns-injected round-trip; asserts HW-ATTRIBUTE-DEFS is last child per XSD complexType order) — passed immediately (no Red): reader/writer coverage and element order already existed correct from the HwCategory batch of the HwDescriptionEntity work
  - [x] Step 6 — Update parser & writer (Green) — none needed: readHwCategory/writeHwCategory + ARPackage HW-CATEGORY dispatch (parser l.13664/writer l.13383) already present and XSD-ordered
  - [x] Step 7 — Update checklist comment — 6-column parity checklist with release column R23-11, no marker
  - [x] Step 8 — Deviations — base-class correction (see Step 3): the old double-inheritance base double-ran Referrable init and contradicted the ARElement read/write chain; semantics preserved (field name `hwAttributeDefs` kept, tests updated)
  - [x] Step 9 — Verify (9a) + confirm (9b) — confirmed by user
- [ ] `HwAttributeValue` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_ECUResourceTemplate · Table 2.2) — commit: 269d34d9 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 269d34d9) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 269d34d9): Deviations — (1) Base per Table 2.2 is ARObject; class keeps VariationPointCapable to carry the XSD VARIATION-POINT element (atpIdentityContributor generated from atpVariation on v, sequenceOffset=10000) with reader/writer coverage; (2) v modeled as Numerical (markdown type), serialized as plain numerical text — the full NUMERICAL-VALUE-VARIATION-POINT mixed-content choice (formulas/SW-SYSCOND) not modeled (established repo pattern from readSwDataDefPropsBits); (3) fabricated `value` member replaced by spec v/vt (XSD HW-ATTRIBUTE-VALUE has no VALUE element); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `HwAttributeLiteralDef` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_ECUResourceTemplate · Table 2.14) — commit: 5d767ace — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 5d767ace) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d767ace): Deviations — fabricated `value` member + reader/writer VALUE handling removed (Rule 0001.3 shape-3); no combine case: R4.3.1 XSD group is equally empty (AUTOSAR_00044.xsd l.45188 `<xsd:sequence/>`) and no fixture carries VALUE inside HW-ATTRIBUTE-LITERAL-DEF; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `CryptoKeySlot` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_SecurityExtractTemplate · **Table B.5** (**spec table found 2026-09-22 re-verification — NOT XSD-only**; appendix letter-numbered table, missed by earlier numeric-regex search; Step 1 Phase 0 correction below)) · **9-step reset 2026-09-22** — the earlier partial pass (Steps 1-8) ran against Table B.5 but created the four member types from XSD; those types are verified genuinely XSD-only (no tables in either corpus) and stand — the CLASS re-sync starts fresh from Step 1 for a clean table-based pass before batch 9b — commit: a02f6175 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit a02f6175) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a02f6175): Deviations — none: the clean Table B.5 pass confirms the a02f6175 class state (the XSD-built member types CryptoObjectTypeEnum/CryptoKeySlotTypeEnum/CryptoKeySlotAllowedModification/CryptoKeySlotContentAllowedUsage verified genuinely XSD-only and stand, unchanged); no drift found in any step — this re-sync is a verification-only record; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `AbstractDoIpLogicAddressProps` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.208) — **stamped `# Spec verified: R23-11` 2026-09-26** (user 9b re-confirmation — stamp commit: 64d125ffa) — commit: bbfb9605 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 64d125ffa, bbfb9605) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 64d125ffa): Deviations — none; Verify (9a) + confirm (9b) — confirmed by user — **stamp written 2026-09-26 (`# Spec verified: R23-11`, stamp commit: 64d125ffa)**
- [ ] `DoIpLogicTargetAddressProps` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.209) — **stamped `# Spec verified: R23-11` 2026-09-26** (user 9b re-confirmation — stamp commit: 64d125ffa) — commit: 603091fa — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 64d125ffa, 603091fa) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 64d125ffa): Deviations — none; Verify (9a) + confirm (9b) — confirmed by user — **stamp written 2026-09-26 (`# Spec verified: R23-11`, stamp commit: 64d125ffa)**
- [ ] `DoIpLogicTesterAddressProps` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.210) — **stamped `# Spec verified: R23-11` 2026-09-26** (user 9b re-confirmation — stamp commit: 64d125ffa) — commit: 0cca7684 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 64d125ffa, 0cca7684) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 64d125ffa): Deviations — none remaining (old singular accessor rename was to-fix, fixed in Step 3); Verify (9a) + confirm (9b) — confirmed by user — **stamp written 2026-09-26 (`# Spec verified: R23-11`, stamp commit: 64d125ffa)**
- [ ] `DoIpTpConfig` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.205 · after the DoIp props classes) — commit: ac63e581 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit ac63e581) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ac63e581): Deviations — none; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `FirewallRuleProps` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 6.235, p.584 (pdf_page.py verified) · after `FirewallRule` (ref target of its `matchingEgressRule`/`matchingIngressRule`) · spec facts (extracted 2026-08-31 from markdown l.15333-15342): Note = "Firewall rule that is defined by an action that is performed if the referenced pattern matches."; Base = ARObject; Aggregated by = StateDependentFirewall.firewallRuleProps (* aggr); 3 attributes: `action` (FirewallActionEnum, 0..1, attr — "Action that is performed by the firewall if the matching Rule is fulfilled."), `matchingEgressRule` (ordered) (FirewallRule, *, ref — "This element defines an egress rule expression against which the network traffic is matched."), `matchingIngressRule` (ordered) (FirewallRule, *, ref — "This element defines an ingress rule expression against which the network traffic is matched.")) — commit: 89039bf2
  - [ ] Step 1 — Sync members & description from spec — DONE with StateDependentFirewall batch 2026-08-31 (dependency-first: StateDependentFirewall.firewallRuleProps requires this class)
  - [x] Step 2 — Write model class unit test (Red) — test___init__.py TestFirewallRuleProps: defaults, action get/set, matchingEgressRuleRef/IngressRuleRef add/get, verbatim docstring
  - [x] Step 3 — Implement model class (Green) — fabricated allowAny/direction/protocol replaced with 3 spec attributes
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — verbatim Table 6.235 Notes
  - [x] Step 5 — Write reader/writer round-trip test (Red) — covered by TestStateDependentFirewallReadWrite.test_round_trip (FIREWALL-RULE-PROPS written inside FIREWALL-RULE-PROPSS wrapper)
  - [x] Step 6 — Update parser & writer (Green) — writeFirewallRuleProps/readFirewallRuleProps (ACTION + MATCHING-EGRESS-RULE-REFS + MATCHING-INGRESS-RULE-REFS)
  - [x] Step 7 — Update checklist comment — 6-col parity checklist all [x]
  - [x] Step 8 — Deviations — none beyond FirewallActionEnum derivation (see below)
  - [x] Step 9 — Verify (9a) + confirm (9b) — 9a: 8307 tests pass, ruff/flake8 clean, black clean; **unstamped** per user decision 2026-08-31 (batch confirmation deferred)
- [ ] `IdsPlatformInstantiation` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_SecurityExtractTemplate · **Table B.13** (**spec table found 2026-09-22 re-verification — NOT XSD-only**; appendix letter-numbered table, missed by earlier numeric-regex search — resolve in per-class Phase 0)) — commit: 5d4cc1c4 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 5d4cc1c4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d4cc1c4): Deviations — (1) TIME-BASES atpSplitable wrapper modeled as single 0..1 ref per Table B.13; the conditional's optional VARIATION-POINT not modeled (TimingClock precedent, no fixture carries it); (2) old `networks`/`timeBases`/`getNetworks`... accessor names replaced (Rule 0014 to-fix, done); (3) base re-parented to AtpStructureElement per spec closure; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `IdsmModuleInstantiation` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_SecurityExtractTemplate · **Table B.14** (**spec table found 2026-09-22 re-verification — NOT XSD-only**; appendix letter-numbered table — resolve in per-class Phase 0)) — commit: 5d4cc1c4 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 5d4cc1c4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d4cc1c4): Deviations — (1) XSD group carries REPORTABLE-SECURITY-EVENT-REFS ("Collection of reportable instances of security events", mmt.RestrictToStandards=AP) but Table B.14 attribute section is '-' → per Rule 0015 the table wins; not modeled; no fixture carries IDSM-MODULE-INSTANTIATION (round-trip unaffected); (2) shared-file rider: class body landed in the IdsPlatformInstantiation commit (5d4cc1c4); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `PlatformModuleEthernetEndpointConfiguration` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_SecurityExtractTemplate · **Table B.19** (**spec table found 2026-09-22 re-verification — NOT XSD-only**; appendix letter-numbered table — resolve in per-class Phase 0)) — commit: 5d4cc1c4 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 5d4cc1c4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d4cc1c4): Deviations — (1) XSD group carries SECURE-COM-PROPS-FOR-TCP-REF / SECURE-COM-PROPS-FOR-UDP-REF / TCP-PORT-REF / UDP-PORT-REF (mmt.RestrictToStandards=AP) absent from Table B.19 → per Rule 0015 the table wins; not modeled; no fixture carries the element; (2) PlatformModuleEndpointConfiguration created in-pass as XSD-only (`# Spec:` cites AUTOSAR_00052.xsd line 91412), added to PlatformModuleDeployment/__init__.py exports and test_model_imports INTENTIONALLY_UNEXPORTED_MODULES; (3) old fabricated member names replaced (Rule 0014 to-fix, done); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `CommunicationControllerMapping` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 3.134 · aggregated by `ECUMapping` · **NOT in src** — class must be created when this row is synced) — commit: 2613747d — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 2613747d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2613747d): Deviations — none; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `HwPortMapping` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 3.135 · aggregated by `ECUMapping` · **NOT in src** — class must be created when this row is synced) — commit: 7d945104 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 7d945104) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7d945104): Deviations — none; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `ECUMapping` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · Table 3.133 · after both NEW classes above (aggrs)) — commit: 34bb50d7 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 34bb50d7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 34bb50d7): Deviations — (1) setCommControllerMappings/setHwPortMappings kept (harmless superset of spec, HwAttributeDef precedent); (2) hwPortMapping 1..* min not enforced in the model (list starts empty — repo convention); (3) writer ECU-INSTANCE-REF before ECU-REF follows XSD group order, differs from table display order (pre-existing writer order kept); (4) previously-dropped COMM-CONTROLLER-MAPPINGS/HW-PORT-MAPPINGS now round-trip (fidelity fix, full integration roundtrip suite green); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `VariableDataPrototypeInSystemInstanceRef` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · **Table B.3** (**spec table found 2026-09-22 re-verification — NOT XSD-only**; appendix letter-numbered table, same class of miss as Group2 D.17/D.4 — resolved in per-class Phase 0: table confirmed at markdown L25407, PDF p.1004 verified by direct pypdf search)) — commit: 1b3d673d — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 1b3d673d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 1b3d673d): Deviations — (1) BASE-REF read/written although the XSD group skips the atpDerived base association (Table B.3 row + OperationInSystemInstanceRef/PortGroupInSystemInstanceRef/AnyInstanceRef Table 9.57 family precedent); (2) readARObject/writeARObject added to the helpers (previously absent vs siblings — checksum/timestamp attributes now round-trip; no fixture carries them inside SENDER-IREF/RECEIVER-IREF); (3) empty spec Note cells → accessors stay docstring-free; (4) class previously NOT exported from SystemTemplate/__init__ (only via the InstanceRefs module) — import + `__all__` entry added (siblings exported there); (5) targetDataPrototype 0..1/contextPort 1 modeled Optional per XSD minOccurs (repo convention); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `ComponentInSystemInstanceRef` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SystemTemplate · **Table B.1** (**spec table found 2026-09-22 re-verification — NOT XSD-only**; appendix letter-numbered table — resolved in per-class Phase 0: table confirmed at markdown L25342, PDF p.1000 verified by direct pypdf search)) — commit: b511fb85 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit b511fb85) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b511fb85): Deviations — (1) BASE-REF read/written although the XSD group skips the atpDerived base association (Table B.1 row + OperationInSystemInstanceRef family precedent, unchanged from prior behavior); (2) pre-existing reader/writer gap fixed: contextComponentRefs existed in the model but the helpers dropped the list entirely (Silent data loss on round-trip) — now read/written; (3) targetComponent table mult "1" vs XSD minOccurs=0 → field stays Optional (OperationInSystemInstanceRef contextPort precedent, no code impact); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `PortPrototypeBlueprintInitValue` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_StandardizationTemplate · Table 4.10 · *(existing member)*) — commit: 57509a2e — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 57509a2e) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 57509a2e): Deviations — (1) XSD VALUE documentation carries two extra sentences ("This aggregation contains a variation point although it is not variant. …") absent from the Table 4.10 Note cell → per Rule 0015 the table wins, docstring = table text; (2) mult 1 in the table vs XSD minOccurs=0 → members stay Optional (repo convention); (3) the 12-subtype VALUE choice round-trips through the shared getValueSpecification/setChildValueSpecification dispatches; Verify (9a) + confirm (9b) — confirmed by user
- [ ] `PortPrototypeBlueprint` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_StandardizationTemplate · Table 4.9 · after `PortPrototypeBlueprintInitValue` (aggr `initValue`)) — commit: 8782a8ff — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 8782a8ff) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8782a8ff): Deviations — (1) setX list setters kept as harmless superset of the spec; (2) XSD PROVIDED-/REQUIRED-COM-SPECS choices include FIELD-SENDER-COM-SPEC / PERSISTENCY-DATA-REQUIRED-COM-SPEC (no model classes; subclass NonqueuedSender/ReceiverComSpec covers their content) — dispatch covers the same 6+6 alternatives as the PPortPrototype/RPortPrototype helpers, unsupported tags raise; (3) interface mult 1 vs XSD minOccurs=0 → Optional (repo convention); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `Keyword` (tracker input · R4.3.1 markdown · AUTOSAR_TPS_StandardizationTemplate · Table 6.2 · *(existing member)*) — commit: 4ed5a2fe — **versions drift re-sync queued per issue #1206** (prior R4.3.1 sync (commit 4ed5a2fe) kept as audit trail; previous stamp `# Spec verified: R4.3.1` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4ed5a2fe): Deviations — none (attribute Notes follow XSD documentation verbatim where the markdown wraps words; markdown word-split "classificati on" is a table-render artifact of "classification"); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `KeywordSet` (tracker input · R4.3.1 markdown · AUTOSAR_TPS_StandardizationTemplate · Table 6.1 · after `Keyword` (aggr `keyword`)) — commit: a6a1d31c — **versions drift re-sync queued per issue #1206** (prior R4.3.1 sync (commit a6a1d31c) kept as audit trail; previous stamp `# Spec verified: R4.3.1` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a6a1d31c): Deviations — none (no addKeyword accessor: createKeyword is the reader mutator for the short-name-bearing Keyword child; "meta--class" double dash is verbatim in both the R4.3.1 markdown table and the XSD documentation); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticServiceInstance` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.26 · ref target of `DiagnosticServiceTable.serviceInstance` · **NOT in src** — class must be created when this row is synced) — commit: 6b514727 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 6b514727) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 6b514727): Deviations — (1) SERVICE-CLASS-REF read/written although the XSD group comments out the atpDerived serviceClass association (Table 4.26 row + ComponentInSystemInstanceRef Table B.1 / OperationInSystemInstanceRef family precedent); (2) DiagnosticServiceClass created in-pass from Table 4.25 (small, no attributes); (3) DiagnosticAccessPermission (accessPermission ref target) NOT created — queued under Pending 16.4 (complex: 4 attrs incl. aggr of missing DiagnosticAuthRoleProxy); no create/add accessors (abstract class, both attrs single-valued refs); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticServiceTable` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.16 · after `DiagnosticServiceInstance` (ref `serviceInstance`)) — commit: 9bd6fada — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 9bd6fada) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9bd6fada): Deviations — (1) naming deviation fixed: diagnosticServiceInstanceRefs → serviceInstanceRefs (Rule 0014 to-fix, done); (2) DIAGNOSTIC-CONNECTION-REF-CONDITIONAL's optional VARIATION-POINT (atpVariation) not modeled — TimingClock/IdsPlatformInstantiation precedent, no fixture carries it; (3) no createServiceInstanceRef accessor (ref target is the abstract DiagnosticServiceInstance — refs only); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticCommonElement` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.1) — commit: e0d022b1 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit e0d022b1) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit e0d022b1): Deviations — none (base, guard, and memberless shape already matched the table; the fabricated docstring was the only drift); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticAuthRoleProxy` (dependency · discovered 2026-09-23 from DiagnosticAccessPermission closure · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.33) — commit: 4579b43f — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 4579b43f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4579b43f): Deviations — none (ref target DiagnosticAuthRole Table 4.34 not in src — refs are untyped RefType, no fixture impact); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticSession` (dependency · discovered 2026-09-23 from DiagnosticAccessPermission closure · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.30 · incl. DiagnosticJumpToBootLoaderEnum Table 4.31 if absent) — commit: 06d4e49a — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 06d4e49a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 06d4e49a): Deviations — (1) enum literal descriptions are inline comments not docstrings (class attributes cannot carry __doc__; FirewallActionEnum precedent) — declaration order asserted instead; (2) SYSTEM-SUPPLIER-BOOT literal comment keeps the XSD's double space ("Bootloader.  In this case") verbatim, markdown single-spaces it; (3) jumpToBootLoader XSD tags carry mmt.RestrictToStandards="CP" (informational only, not modeled); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticSecurityLevel` (dependency · discovered 2026-09-23 from DiagnosticAccessPermission closure · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.32) — commit: f2da1338 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit f2da1338) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f2da1338): Deviations — none (accessDataRecordSize Note keeps XSD "Unit:byte." without space before "byte" — markdown matches); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticEnvironmentalCondition` (dependency · discovered 2026-09-23 from DiagnosticAccessPermission closure · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.35 · closure members DiagnosticEnvConditionFormula Table 4.36 / DiagnosticLogicalOperatorEnum Table 4.37 — create small ones in-pass if needed) — commit: 5bbca5f2 — **versions drift re-sync queued per issue #1206** (prior R23-11 sync (commit 5bbca5f2) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5bbca5f2): Deviations — (1) MODE-ELEMENTS not read/written: XSD choice alternatives are the concrete subclasses DiagnosticEnvSwcModeElement/DiagnosticEnvBswModeElement (Tables 4.45/4.46, not in src; SWC variant carries P-MODE-IN-SYSTEM-INSTANCE-REF) → queued under Pending 16.4; model field + accessors exist (DiagnosticEnvModeElement abstract, in-pass from Table 4.44); (2) PARTS choice alternatives DIAGNOSTIC-ENV-DATA-CONDITION/-DATA-ELEMENT-CONDITION/-MODE-CONDITION (Tables 4.41/4.42/4.43, not in src) → reader notImplemented / writer notImplemented; nested DiagnosticEnvConditionFormula round-trips; (3) formula 0..1 aggr modeled get/set (ARObject-level child, no createXxx — not Referrable/Identifiable); (4) enum literal descriptions are inline comments (class attributes cannot carry __doc__; FirewallActionEnum precedent); Verify (9a) + confirm (9b) — confirmed by user
- [ ] `DiagnosticAccessPermission` (tracker input · missing member class of DiagnosticServiceInstance.accessPermission · R23-11 markdown · AUTOSAR_CP_TPS_DiagnosticExtractTemplate · Table 4.29 · after all 4 dependencies above) — commit: 9cbb4e26
  - [ ] Step 1 — Sync members & description from spec — Table 4.29 p.73 (pdf_page.py verified): concrete, Base closure → most-derived existing = `DiagnosticCommonElement` (new module Dcm.py, spec package Dcm); aggregated by ARPackage.element; 4 attrs displayed order: authenticationEnabled (DiagnosticAuthRoleProxy 0..1 aggr), diagnosticSession (DiagnosticSession * ref), environmentalCondition (DiagnosticEnvironmentalCondition 0..1 ref), securityLevel (DiagnosticSecurityLevel * ref); XSD group (AUTOSAR_00052.xsd l.31480) order AUTHENTICATION-ENABLED → AUTHENTICATION-ROLE-REFS → DIAGNOSTIC-SESSION-REFS → ENVIRONMENTAL-CONDITION-REF → SECURITY-LEVEL-REFS → SOVD-LOCK-REF; Notes verbatim incl Tags/Stereotypes tails (word-splits "authentication Enabled"/"diagnostic Session"/"environmental Condition" corrected)
  - [x] Step 2 — Write model class unit test (Red) — test_Dcm.py extended (14 more tests): instantiation/issubclass/verbatim Note/no-`__init__`-docstring/defaults-in-displayed-order/setAuthenticationEnabled + environmentalConditionRef round-trips + None no-ops/addDiagnosticSessionRef + addSecurityLevelRef append + None no-op + self/accessor docstring verbatim checks; Red = ImportError on the missing class (collection-level)
  - [x] Step 3 — Implement model class (Green) — DiagnosticAccessPermission(DiagnosticCommonElement) appended to Dcm.py; PEP 526 members in displayed order (`authenticationEnabled: Optional[DiagnosticAuthRoleProxy]`, `diagnosticSessionRefs`/`securityLevelRefs: List[RefType]`, `environmentalConditionRef: Optional[RefType]`); typed chaining setters/adders with None no-op guards
  - [x] Step 4 — Sync docstrings (wipe + rewrite) — new class written verbatim from the start (class docstring = Table 4.29 Note incl Tags tail; attr Notes on inline comments + accessor docstrings with None-no-op/"does not extend" sentences); no wipe needed
  - [x] Step 5 — Write reader/writer round-trip test (Red) — new tests/test_armodel/parser/test_diagnostic_access_permission.py (3: full read incl. nested AUTHENTICATION-ENABLED proxy refs, empty, ARPackage ELEMENTS dispatch via createDiagnosticAccessPermission) + tests/test_armodel/writer/test_diagnostic_access_permission.py (3: child order [SHORT-NAME, AUTHENTICATION-ENABLED, DIAGNOSTIC-SESSION-REFS, ENVIRONMENTAL-CONDITION-REF, SECURITY-LEVEL-REFS] per XSD complexType l.31587, empty omits, ns-injected round-trip); 6 Red (helpers + factory missing)
  - [x] Step 6 — Update parser & writer (Green) — readDiagnosticAccessPermission (readIdentifiable + AUTHENTICATION-ENABLED proxy construction via readDiagnosticAuthRoleProxy + 2 ref lists + ENVIRONMENTAL-CONDITION-REF) / writeDiagnosticAccessPermission (writeIdentifiable + AUTHENTICATION-ENABLED tag + writeDiagnosticAuthRoleProxy content + ref lists); ARPackage.createDiagnosticAccessPermission (IsElementExists guard) + parser/writer dispatch branches; writeDiagnosticAuthRoleProxy made content-only (its tag creation moved to the AUTHENTICATION-ENABLED call site, DoIpLogicAddressProps pattern — AuthRoleProxy writer test updated, lands in this commit as its todo noted "wired in that row")
  - [x] Step 7 — Update checklist comment — 6-column parity checklist with release column R23-11, no marker
  - [x] Step 8 — Deviations — (1) XSD group's AUTHENTICATION-ROLE-REFS (atp.Status="removed", doc mentions DiagnosticMemoryDestinationUserDefined) and SOVD-LOCK-REF (atp.Status="candidate", mmt.RestrictToStandards="AP") absent from Table 4.29 → per Rule 0015 the table wins; not modeled; (2) XSD order of the two middle refs vs table display order is identical here (DIAGNOSTIC-SESSION-REFS then ENVIRONMENTAL-CONDITION-REF); (3) authenticationEnabled is a get/set aggr (DiagnosticAuthRoleProxy is ARObject-level, no createXxx — not Referrable/Identifiable)
  - [x] Step 9 — Verify (9a) + confirm (9b) — confirmed by user
