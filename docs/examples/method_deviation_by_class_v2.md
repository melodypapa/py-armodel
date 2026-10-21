# Method/Attribute Deviations by Class (v2)

Regenerated from the markdown class attribute tables of all 15 AUTOSAR spec
pairs (`autosar/R23-11/markdown/*.md`, mirroring the R23-11 PDF attribute tables) against
the Python sources. Classes whose checklist carries `# Spec verified: R<YY>-<MM>` or
`# XSD verified: <xsd-file>` are considered OK and skipped. The PDF reference `Kind` suffix (`Ref`/`TRef`/`IRef`/
`Refs`) is appended to the member name and recognised in matching. `shortLabel` is
excluded as framework-level. `variationPoint` is no longer excluded as framework-level:
since the 2026-09-03 `VariationPointCapable` mixin refactor it is not a member of
`Identifiable` at all — VP capability is granted per class by the mixin, anchored on the
335 XSD atpVariation anchor classes (`docs/superpowers/plans/vp_anchors.txt`), and the
reader/writer gate on `isinstance(obj, VariationPointCapable)`.

- Py classes scanned: **1069**
- Skipped (spec verified stamp): **410**
- Classes with deviations: **184**
- No spec table found (appendix): **133**
- Missing accessors: **196**
- Naming deviations: **32**
- Type deviations (list/single multiplicity): **52**

## `Implementation`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 621  | **table:** Table 8.1
- **Package:** `M2::AUTOSARTemplates::CommonStructure::Implementation`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/Implementation.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `buildActionManifestRef` | `RefType` | `buildActionManifest` | ``BuildActionManifest`` | ref | naming (Ref suffix) |
| `codeDescriptors` | `List[Code]` | `codeDescriptor` | ``Code`` | aggr | naming (plural) |
| `compilers` | `List[Compiler]` | `compiler` | ``Compiler`` | aggr | naming (plural) |
| `generatedArtifacts` | `List[DependencyOnArtifact]` | `generatedArtifact` | ``DependencyOnArtifact`` | aggr | naming (plural) |
| `hwElementRefs` | `List[RefType]` | `hwElement` | ``HwElement`` | ref | naming (plural + Ref suffix) |
| `linkers` | `List[Linker]` | `linker` | ``Linker`` | aggr | naming (plural) |
| `requiredArtifacts` | `List[DependencyOnArtifact]` | `requiredArtifact` | ``DependencyOnArtifact`` | aggr | naming (plural) |
| `requiredGeneratorTools` | `List[DependencyOnArtifact]` | `requiredGeneratorTool` | ``DependencyOnArtifact`` | aggr | naming (plural) |
| `swcBswMappingRef` | `RefType` | `swcBswMapping` | ``SwcBswMapping`` | ref | naming (Ref suffix) |
| `getCodeDescriptors` | `List[Code]` | `codeDescriptor` | ``Code`` | aggr | getter filters `self.elements` (isinstance Code) instead of returning dedicated `codeDescriptors` field |
| `create*` methods | — | `-` | ``-`` | - | guard `if short_name not in self.elements` compares str against ARObject list (always truthy) — duplicate element created on repeated same-name call |

## `ARPackage`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 54  | **table:** Table 4.1
- **Package:** `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ARPackage`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `createARPackage`/`getARPackages` | `List[ARPackage]` | `arPackage` | ``ARPackage`` | aggr | none (2026-08-30 sync: stale "missing" row replaced — `List` typed field per Table 4.1 `*`, create-or-return + plural getter) |
| `elements` (inherited CollectableElement) | `List[Referrable]` | `element` | ``PackageableElement`` | aggr | none (2026-08-30 sync: stale "type" row replaced — spec-many carried by the inherited elements list; ARPackage.getElement override) |
| `referenceBases` | `List[ReferenceBase]` | `referenceBase` | ``ReferenceBase`` | aggr | none (2026-08-30 sync: dedicated typed list per Table 4.1; writer IS-GLOBAL cross-pair bug fixed) |

## `SwcInternalBehavior`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 518
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `arTypedPerInstanceMemory` | ``VariableDataPrototype`` | aggr | missing |

## `System`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 42
- **Package:** `M2::AUTOSARTemplates::SystemTemplate`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/__init__.py`

No deviations — synced to AUTOSAR_CP_TPS_SystemTemplate Table 2.1 (p.42, R23-11): all 13 attributes have typed fields, accessor pairs, and reader/writer coverage; the former `fibexelementrefs`/`j1939SharedAddressCluster`/`mapping` rows are resolved (list field, `createJ1939SharedAddressCluster`, `createSystemMapping` + dedicated `mappings` field). Interim note resolved: `J1939SharedAddressCluster` own-content sync (Group5 Table 6.324) has landed — children are now read/written via `readJ1939SharedAddressCluster`/`writeJ1939SharedAddressCluster`, not at Identifiable level.

## `SenderReceiverInterface`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `dataelement` | `—` | `dataElement` | ``VariableDataPrototype`` | aggr | type (spec many vs py single) |

## `ApplicationDataType`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Datatype::Datatypes`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Datatype/Datatypes.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `AsynchronousServerCallResultPoint`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `asynchronousServerCallPointRef` | `RefType` | `asynchronousServerCallPoint` | ``AsynchronousServer CallPoint`` | ref | type (PDF AsynchronousServer CallPoint vs py RefType) |

## `ARElement`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 55  | **table:** Table 4.3
- **Package:** `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ARPackage`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no own members)* | `—` | — | — | - | none (2026-08-30 sync: Table 4.3 has no Attribute rows — abstract marker class; all members inherited from the PackageableElement chain) |

## `BswInternalBehavior`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 68  | **table:** Table 5.2 (page-split pp.67-68)
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`
- **Full sync 2026-09-17:** all 22 own attributes typed (`List[T]` PEP 526); missing accessors added (`addArTypedPerInstanceMemory`, `addExclusiveAreaPolicy`, `addModeReceiverPolicy`, `setModeReceiverPolicies`, `addPerInstanceParameter`, `addTriggerDirectImplementation`, `addVariationPointProxy`); the 7 previously BSW-missing wrappers (`AR-TYPED-PER-INSTANCE-MEMORYS`, `EXCLUSIVE-AREA-POLICYS`, `INCLUDED-DATA-TYPE-SETS`, `MODE-RECEIVER-POLICYS`, `PER-INSTANCE-PARAMETERS`, `VARIATION-POINT-PROXYS`, `TRIGGER-DIRECT-IMPLEMENTATIONS`) now have reader+writer coverage; docstrings rewritten verbatim from Table 5.2 notes; reader fixed to read VARIATION-POINT-PROXYS exactly once

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `arTypedPerInstanceMemories` | `List[VariableDataPrototype]` | `arTypedPerInstanceMemory` | ``VariableDataPrototype`` | aggr | naming (plural) |
| `bswPerInstanceMemoryPolicies` | `List[BswPerInstanceMemoryPolicy]` | `bswPerInstanceMemoryPolicy` | ``BswPerInstanceMemoryPolicy`` | aggr | naming (plural) |
| `clientPolicies` | `List[BswClientPolicy]` | `clientPolicy` | ``BswClientPolicy`` | aggr | naming (plural) |
| `distinguishedPartitions` | `List[BswDistinguishedPartition]` | `distinguishedPartition` | ``BswDistinguishedPartition`` | aggr | naming (plural) |
| `entities` | `List[BswModuleEntity]` | `entity` | ``BswModuleEntity`` | aggr | naming (plural) |
| `events` | `List[BswEvent]` | `event` | ``BswEvent`` | aggr | naming (plural) |
| `exclusiveAreaPolicies` | `List[BswExclusiveAreaPolicy]` | `exclusiveAreaPolicy` | ``BswExclusiveAreaPolicy`` | aggr | naming (plural) |
| `includedDataTypeSets` | `List[IncludedDataTypeSet]` | `includedDataTypeSet` | ``IncludedDataTypeSet`` | aggr | naming (plural) |
| `includedModeDeclarationGroupSets` | `List[IncludedModeDeclarationGroupSet]` | `includedModeDeclarationGroupSet` | ``IncludedModeDeclarationGroupSet`` | aggr | naming (plural) |
| `internalTriggeringPoints` | `List[BswInternalTriggeringPoint]` | `internalTriggeringPoint` | ``BswInternalTriggeringPoint`` | aggr | naming (plural) |
| `internalTriggeringPointPolicies` | `List[BswInternalTriggeringPointPolicy]` | `internalTriggeringPointPolicy` | ``BswInternalTriggeringPointPolicy`` | aggr | naming (plural) |
| `modeReceiverPolicies` | `List[BswModeReceiverPolicy]` | `modeReceiverPolicy` | ``BswModeReceiverPolicy`` | aggr | naming (plural) |
| `modeSenderPolicies` | `List[BswModeSenderPolicy]` | `modeSenderPolicy` | ``BswModeSenderPolicy`` | aggr | naming (plural) |
| `parameterPolicies` | `List[BswParameterPolicy]` | `parameterPolicy` | ``BswParameterPolicy`` | aggr | naming (plural) |
| `perInstanceParameters` | `List[ParameterDataPrototype]` | `perInstanceParameter` | ``ParameterDataPrototype`` | aggr | naming (plural) |
| `receptionPolicies` | `List[BswDataReceptionPolicy]` | `receptionPolicy` | ``BswDataReceptionPolicy`` | aggr | naming (plural) |
| `releasedTriggerPolicies` | `List[BswReleasedTriggerPolicy]` | `releasedTriggerPolicy` | ``BswReleasedTriggerPolicy`` | aggr | naming (plural) |
| `schedulerNamePrefixes` | `List[BswSchedulerNamePrefix]` | `schedulerNamePrefix` | ``BswSchedulerNamePrefix`` | aggr | naming (plural) |
| `sendPolicies` | `List[BswDataSendPolicy]` | `sendPolicy` | ``BswDataSendPolicy`` | aggr | naming (plural) |
| `serviceDependencies` | `List[BswServiceDependency]` | `serviceDependency` | ``BswServiceDependency`` | aggr | naming (plural) |
| `triggerDirectImplementations` | `List[BswTriggerDirectImplementation]` | `triggerDirectImplementation` | ``BswTriggerDirectImplementation`` | aggr | naming (plural) |
| `variationPointProxies` | `List[VariationPointProxy]` | `variationPointProxy` | ``VariationPointProxy`` | aggr | naming (plural) |
| `addModeSenderPolicy`/`getModeSenderPolicies` | — | `modeSenderPolicy` | ``BswModeSenderPolicy`` | aggr | **fixed** — previously operated on `modeReceiverPolicies`; now uses `modeSenderPolicies` |

## `BswApiOptions`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 9379
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-25 sync: XSD-only **group** class `BSW-API-OPTIONS` (R23-11 `AUTOSAR_00052.xsd` L9379 = R4.3.1 `AUTOSAR_00044.xsd` L7279, no own table in either corpus); single attr `enableTakeAddress` `Boolean` 0..1 with element `ENABLE-TAKE-ADDRESS`; field/accessors re-typed `Optional[Boolean]` and docstrings rewritten verbatim from the XSD documentation; pre-existing `readBswApiOptions`/`writeBswApiOptions` helpers verified matched and called by all policy subclasses; stamp deferred to batch confirmation) |

## `BswDirectCallPoint`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 78
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-26 sync: R23-11 Table 5.11 p.78; both attrs 0..1 ref → `calledEntryRef` (BswModuleEntry) + `calledFromWithinExclusiveAreaRef` (ExclusiveAreaNestingOrder), both retyped `Optional[RefType]` from bare `RefType = None`, accessors typed, None no-op kept; Base most-derived `BswModuleCallPoint` (stamped this batch); VP capability inherited from base — no VARIATION-POINT element in XSD group `BSW-DIRECT-CALL-POINT` (AUTOSAR_00052.xsd L9901), arrives via the base group ref L9950 (Rule 0020); reader/writer coverage ADDED this pass — `readBswDirectCallPoint`/`writeBswDirectCallPoint` (wire order `CALLED-ENTRY-REF` then `CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF` per XSD), `BSW-DIRECT-CALL-POINT` dispatch branches in `readBswModuleEntityCallPoints`/`writeBswModuleEntityCallPoints`, `createBswDirectCallPoint` factory on `BswModuleEntity` (5-place pattern, Rule 0001.7); old paraphrased docstrings + `__init__` docstring wiped, rewritten verbatim from the Table 5.11 Notes; stamp deferred to batch confirmation) |

## `BswModuleCallPoint`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 77
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-26 sync: R23-11 Table 5.10 p.77; single attr `contextLimitation` (BswDistinguishedPartition, `*`, ref) → `contextLimitationRefs: List[RefType]` + `addContextLimitationRef`/`getContextLimitationRefs` (reordered mutator-first, None no-op added, accessors typed); abstract class, Base most-derived `Referrable`, VP-capable via `VariationPointCapable` mixin (Rule 0020 — VARIATION-POINT in XSD group `BSW-MODULE-CALL-POINT`, AUTOSAR_00052.xsd L11283); shared `readBswModuleCallPoint`/`writeBswModuleCallPoint` helpers extended with `CONTEXT-LIMITATION-REFS`/`CONTEXT-LIMITATION-REF` wrapper read/write plus VARIATION-POINT read/write gated on `VariationPointCapable`; old paraphrased docstrings wiped + rewritten verbatim; stamp deferred to batch confirmation) |

## `BswPerInstanceMemoryPolicy`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 12370
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-17 sync: XSD-only class, complexType `BSW-PER-INSTANCE-MEMORY-POLICY`; attr `arTypedPerInstanceMemory` → `arTypedPerInstanceMemoryRef` RefType 0..1 with full reader/writer coverage incl. VARIATION-POINT; `enableTakeAddress` inherited from `BswApiOptions` — base class synced 2026-09-25 (XSD-only group class, AUTOSAR_00052.xsd L9379; stamp deferred to batch confirmation)) |

## `BswSynchronousServerCallPoint`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 79
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-26 sync: R23-11 Table 5.12 p.79; both attrs 0..1 ref → `calledEntryRef` (BswModuleClientServerEntry) + `calledFromWithinExclusiveAreaRef` (ExclusiveAreaNestingOrder), both retyped `Optional[RefType]` from bare `RefType = None`, accessors typed, None no-op kept; Base most-derived `BswModuleCallPoint` (stamped this batch); VP capability inherited from base — no VARIATION-POINT element in XSD group `BSW-SYNCHRONOUS-SERVER-CALL-POINT` (AUTOSAR_00052.xsd L12705), arrives via the base group ref L12750 (Rule 0020); reader/writer drift FIXED this pass — `readBswSynchronousServerCallPoint`/`writeBswSynchronousServerCallPoint` already existed but dropped `CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF`; now write both refs in XSD wire order `CALLED-ENTRY-REF` then `CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF`; `BSW-SYNCHRONOUS-SERVER-CALL-POINT` dispatch branches and `createBswSynchronousServerCallPoint` factory on `BswModuleEntity` pre-existed; fabricated class docstring, `__init__` docstring, paraphrased member docstrings and old glued `__init__` member blocks wiped, rewritten verbatim from the Table 5.12 Notes; stamp deferred to batch confirmation) |

## `BswClientPolicy`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 9616
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-17 sync: XSD-only class, complexType `BSW-CLIENT-POLICY`; attr `requiredClientServerEntry` → `requiredClientServerEntryRef` RefType 0..1 with full reader/writer coverage incl. VARIATION-POINT; `enableTakeAddress` inherited from `BswApiOptions` — base class synced 2026-09-25 (XSD-only group class, AUTOSAR_00052.xsd L9379; stamp deferred to batch confirmation)) |

## `BswInternalTriggeringPointPolicy`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 10850
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-17 sync: XSD-only class, complexType `BSW-INTERNAL-TRIGGERING-POINT-POLICY`; attr `bswInternalTriggeringPoint` → `bswInternalTriggeringPointRef` RefType 0..1 with full reader/writer coverage incl. VARIATION-POINT; `enableTakeAddress` inherited from `BswApiOptions` — base class synced 2026-09-25 (XSD-only group class, AUTOSAR_00052.xsd L9379; stamp deferred to batch confirmation)) |

## `BswInternalTriggeringPoint` (BSW Module Template)
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 91  | **table:** Table 5.28
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`
- **Note:** BSW-domain class of Table 5.28 — distinct from the SWC-domain `InternalTriggeringPoint`
  (`SwcInternalBehavior/Trigger.py`, Swc TPS), which keeps its own spec table and class.

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-26 sync: R23-11 Table 5.28; orphan-intake drift fixed — fabricated class docstring replaced with the Note verbatim, `__init__` docstring removed, bare `SwImplPolicyEnum = None` field retyped `Optional[SwImplPolicyEnum]`, accessors typed, old 4-col checklist rebuilt 6-col; attr `swImplPolicy` SwImplPolicyEnum 0..1 with full reader/writer coverage (`SW-IMPL-POLICY`, shared `SW_IMPL_POLICY_XML_MAP`) + VARIATION-POINT via the shared Identifiable helpers; Base `Identifiable` (most-derived, XSD chain AR-OBJECT→REFERRABLE→MULTILANGUAGE-REFERRABLE→IDENTIFIABLE) + `VariationPointCapable` mixin kept per Rule 0020 (XSD group AUTOSAR_00052.xsd L10773); reader/writer XML element order SW-IMPL-POLICY then VARIATION-POINT — writer uses `write_variation_point=False` idiom. No pre-existing fake intake marker found (nothing removed). Stamp deferred to batch confirmation. |

## `BswInterruptEntity`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 75  | **table:** Table 5.8
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-26 sync: R23-11 Table 5.8; orphan-intake drift fixed — fabricated class docstring replaced with the Note verbatim, `__init__` docstring removed, bare `BswInterruptCategory = None` / `String = None` fields retyped `Optional[BswInterruptCategory]` / `Optional[String]`, accessors typed, None no-op added, old 4-col fake intake checklist removed and rebuilt 6-col (no pre-existing `# Spec verified:`/`# XSD verified:` marker found); attrs `interruptCategory` (BswInterruptCategory, 0..1, XSD element `INTERRUPT-CATEGORY`, tokens `CAT-1`/`CAT-2` via new `BSW_INTERRUPT_CATEGORY_XML_MAP`) + `interruptSource` (String, 0..1, XSD element `INTERRUPT-SOURCE`, typed `getChildElementOptionalString`/`setChildElementOptionalString`); Base most-derived `BswModuleEntity` (already correct); VP capability inherited from base — no VARIATION-POINT element in XSD group `BSW-INTERRUPT-ENTITY` (AUTOSAR_00052.xsd L10907), arrives via the base group ref L10941 (Rule 0020); reader drift FIXED — `readBswInterruptEntity` produced generic `ARLiteral` for both attrs, now maps the enum token to `BswInterruptCategory` and reads `String`; writer drift FIXED — `setBswInterruptEntity` renamed `writeBswInterruptEntity` (matched pair with the reader, siblings `writeBswCalledEntity`/`writeBswSchedulableEntity`), enum written via the token map, source via the typed helper. Member type `BswInterruptCategory` exists with correct Table 5.9 literals (`cat1`/`cat2`) — its own stale checklist/docstrings are deferred to its own pass. Stamp deferred to batch confirmation.) |

## `BswParameterPolicy`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 12325
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-17 sync: XSD-only class, complexType `BSW-PARAMETER-POLICY`; attr `perInstanceParameter` → `perInstanceParameterRef` RefType 0..1 with full reader/writer coverage incl. VARIATION-POINT; `enableTakeAddress` inherited from `BswApiOptions` — base class synced 2026-09-25 (XSD-only group class, AUTOSAR_00052.xsd L9379; stamp deferred to batch confirmation)) |

## `BswReleasedTriggerPolicy`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 12446
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(no deviations)* | — | — | — | - | none (2026-09-17 sync: XSD-only class, complexType `BSW-RELEASED-TRIGGER-POLICY`; attr `releasedTrigger` → `releasedTriggerRef` RefType 0..1 with full reader/writer coverage incl. VARIATION-POINT; `enableTakeAddress` inherited from `BswApiOptions` — base class synced 2026-09-25 (XSD-only group class, AUTOSAR_00052.xsd L9379; stamp deferred to batch confirmation)) |

## `BswDataSendPolicy`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf` (upstream document; class XSD-only)  | **XSD:** `AUTOSAR_00052.xsd` line 9802
- **Package:** `M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `proviedeDataRef` | `Optional[RefType]` | `proviedeData` | ``VariableDataPrototype`` | ref | **accepted legacy** — `PROVIEDE-DATA-REF` carries `atp.Status="obsolete"` in R23-11 (old misspelling of providedData); modeled as optional member with full reader/writer coverage for legacy ARXML compatibility, per Rule 0019 combine-case pattern |
| — *(otherwise no deviations)* | — | — | — | - | none (2026-09-17 sync: XSD-only class, complexType `BSW-DATA-SEND-POLICY`; attr `providedData` → `providedDataRef` RefType 0..1 with full reader/writer coverage incl. VARIATION-POINT; `enableTakeAddress` inherited from `BswApiOptions` — base class synced 2026-09-25 (XSD-only group class, AUTOSAR_00052.xsd L9379; stamp deferred to batch confirmation)) |

## `FlatMap`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::FlatMap`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/FlatMap.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `instance` | ``FlatInstanceDescriptor`` | aggr | missing |

## `ServiceNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagEventDebounceAlgorithm`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —  | **table:** Table 12.32
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagEventDebounceMonitorInternal`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagEventDebounceTimeBased`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** 260  | **table:** Table 12.34
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

No deviations — all three Table 12.34 attributes (`timeBasedFdcThresholdStorageValue`, `timeFailedThreshold`, `timePassedThreshold`, TimeValue 0..1 attr) are modeled as `Optional[TimeValue]` PEP 526 fields with typed getter/setter pairs (None-no-op, chaining); Base most-derived = `DiagEventDebounceAlgorithm` (stamped); reader `readDiagEventDebounceTimeBased` / writer `setDiagEventDebounceTimeBased` cover all three in XSD group order (TIME-BASED-FDC-THRESHOLD-STORAGE-VALUE → TIME-FAILED-THRESHOLD → TIME-PASSED-THRESHOLD, AUTOSAR_00052.xsd group line 31344) with dispatch in `readDiagEventDebounceAlgorithm` / `writeDiagEventDebounceAlgorithm`; in-pass fixes (not deviations): fabricated pre-sync docstrings/comments wiped and rewritten verbatim from the spec (Rule 0012.2.3), bare `TimeValue` annotations retyped `Optional[TimeValue]` (Rule 0001.4), None no-op guards added to all setters (Rule 0004), `__init__` docstring removed. Member type `TimeValue` exists (PrimitiveTypes, stamped).

## `EcuStateMgrUserNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —  | **table:** Table 12.15
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DltUserNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —  | **table:** Table 12.16
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticComponentNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticEventInfoNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf` (R23-11)  | **page:** 761  | **table:** Table 13.23
- **Legacy corpus:** `AUTOSAR_TPS_SoftwareComponentTemplate.pdf` (R4.3.1)  | **page:** 767  | **table:** Table 13.22
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `dtcKind` | `Optional[DtcKindEnum]` | `dtcKind` | `DtcKindEnum` | attr | **accepted legacy** — `dtcKind` is documented in R4.3.1 Table 13.22 (p.767) but removed from the R23-11 Table 13.23; modeled as optional member with full reader/writer coverage (DTC-KIND, DtcKindEnum tokens), per Rule 0019 combine-case pattern |

## `DtcStatusChangeNotificationNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf` (R23-11)  | **page:** 776  | **table:** Table 13.32
- **Legacy corpus:** `AUTOSAR_TPS_SoftwareComponentTemplate.pdf` (R4.3.1)  | **page:** 769  | **table:** Table 13.29
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `dtcFormatType` | `Optional[DtcFormatTypeEnum]` | `dtcFormatType` | `DtcFormatTypeEnum` | attr | **accepted legacy** — `dtcFormatType` is documented in R4.3.1 Table 13.29 (p.769) but removed from the R23-11 Table 13.32; modeled as optional member with full reader/writer coverage (DTC-FORMAT-TYPE, DtcFormatTypeEnum tokens), per Rule 0019 combine-case pattern |

## `DiagnosticRoutineNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf` (R23-11)  | **page:** 780  | **table:** Table 13.36
- **Legacy corpus:** `AUTOSAR_TPS_SoftwareComponentTemplate.pdf` (R4.3.1)  | **page:** 780  | **table:** Table 13.33
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `ridNumber` | `Optional[PositiveInteger]` | `ridNumber` | `PositiveInteger` | attr | **accepted legacy** — `ridNumber` is documented in R4.3.1 Table 13.33 (p.780) but removed from the R23-11 Table 13.36; modeled as optional member with full reader/writer coverage (RID-NUMBER), per Rule 0019 combine-case pattern; src field renamed `RidNumber` → `ridNumber` (spec lowerCamel member name) |

## `DiagnosticValueNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf` (R23-11)  | **page:** 782  | **table:** Table 13.39
- **Legacy corpus:** `AUTOSAR_TPS_SoftwareComponentTemplate.pdf` (R4.3.1)  | **page:** 783  | **table:** Table 13.36
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `didNumber` | `Optional[PositiveInteger]` | `didNumber` | `PositiveInteger` | attr | **accepted legacy** — `didNumber` is documented in R4.3.1 Table 13.36 (p.783) but removed from the R23-11 Table 13.39; modeled as optional member with full reader/writer coverage (DID-NUMBER), per Rule 0019 combine-case pattern; src field renamed `DidNumber` → `didNumber` (spec lowerCamel member name) |

## `DiagnosticUploadDownloadNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticsCommunicationSecurityNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —  | **table:** Table 12.28
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `FunctionInhibitionNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —  | **table:** Table 12.20
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `GlobalSupervisionNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `HardwareTestNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `SupervisedEntityCheckpointNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `SyncTimeBaseMgrUserNeeds`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —  | **table:** Table 12.17
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `RecordValueSpecification`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::Constants`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/Constants/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `field(ordered)` | ``ValueSpecification`` | aggr | missing |

## `ArrayValueSpecification`
- **PDF:** `AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::Constants`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/Constants/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `element(ordered)` | ``ValueSpecification`` | aggr | missing |

## `CompositionSwComponentType`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 307
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Composition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Composition/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `component` | ``SwComponent Prototype`` | aggr | missing |
| — *(missing)* | `—` | `connector` | ``SwConnector`` | aggr | missing |
| `constantvaluemappingrefs` | `—` | `constantValueMapping` | ``ConstantSpecification MappingSet`` | ref | type (spec many vs py single) |

## `EcuInstance`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 52 (Table 3.1; page-split render pp.50-52)
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreTopology.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `clientIdRange` | `Optional["ClientIdRange"]` | `clientIdRange` | `ClientIdRange` | aggr | class not yet implemented (Rule 0001.10 placeholder); reader/writer deferred (own table Table 3.2, Base ARObject) |
| `dltConfig` | `Optional["DltConfig"]` | `dltConfig` | `DltConfig` | aggr | class not yet implemented (Rule 0001.10 placeholder); reader/writer deferred (own table Table 6.335, Base ARObject) |
| `doIpConfig` | `Optional["DoIpConfig"]` | `doIpConfig` | `DoIpConfig` | aggr | class not yet implemented (Rule 0001.10 placeholder); reader/writer deferred (own table Table 6.202, Base ARObject) |
| `v2xSupported` | `Optional["V2xSupportEnum"]` | `v2xSupported` | `V2xSupportEnum` | attr | class not yet implemented (Rule 0001.10 placeholder); parser stores a generic `ARLiteral` per the stamped literal-reader convention |

Stale row removed 2026-09-18: `associatedcomipdugrouprefs` / `type (spec many vs py single)` — the field is the spec-many list `associatedComIPduGroupRefs: List[RefType]`. Placeholder resolved 2026-09-20: `partition` / `EcuPartition` (Table 5.7) implemented — factory `createEcuPartition(short_name)` per the spec shape, reader `readEcuInstancePartitions` (`PARTITIONS`/`ECU-PARTITION` wrapper per AUTOSAR_00052.xsd group line 50252) + writer `writeEcuInstancePartitions` wired; `addPartition` kept as an added convenience mutator (no reader/writer route; row marked `[—]`/`[—]`). No other deviations; all 26 Table 3.1 attributes are modeled (assoc. refs via `RefType` lists, controllers/connectors via dedicated typed list fields + per-subtype factories), reader/writer cover every attribute whose child classes exist, wrapper `ASSOCIATED-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS` + `CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP-REF-CONDITIONAL` and refs `TCP-IP-ICMP-PROPS-REF`/`TCP-IP-PROPS-REF` follow the R23-11 XSD (AUTOSAR_00052.xsd group line 50252). XSD-only legacy elements (CAN-TP-ADDRESS-REFS, DIAGNOSTIC-ADDRESS, DIAGNOSTIC-PROPS, ECU-INSTANCE-PROPSS, LIN-SLAVE, TTCAN-*, USER-DEFINED-*, TP-ADDRESS-REFS) are not modeled per Rule 0015 (absent from the PDF table; carried by no integration fixture).

## `EcuPartition`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 201 (Table 5.7)
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::SWmapping`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/SWmapping.py`

No deviations — the single Table 5.7 attribute `execInUserMode` (Boolean, 0..1, attr) is modeled as `Optional[Boolean]` + getter/setter (None-no-op, chaining); reader `readEcuPartition` (`EXEC-IN-USER-MODE` via `getChildElementOptionalBooleanValue`) and writer `writeEcuPartition` cover it; aggregated by `EcuInstance.partition` with the `PARTITIONS`/`ECU-PARTITION` wrapper per the R23-11 XSD (AUTOSAR_00052.xsd group line 50782); Base ARObject/Identifiable/MultilanguageReferrable/Referrable → Python base `Identifiable`; not VP-capable (no VARIATION-POINT anchor in group/complexType).

## `DiagnosticConnection`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::DiagnosticConnection`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DiagnosticConnection.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `functionalrequestrefs` | `—` | `functionalRequest` | ``TpConnectionIdent`` | ref | type (spec many vs py single) |

## `EthernetPhysicalChannel`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 105  | **table:** Table 3.49
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`

No deviations — all three Table 3.49 attributes (`networkEndpoint` NetworkEndpoint `*` aggr, `soAdConfig` SoAdConfig 0..1 aggr, `vlan` VlanConfig 0..1 aggr) are modeled with typed fields + accessor pairs (aggregated mutator-first per Rule 0001.11); Base most-derived = `PhysicalChannel` (stamped); reader `readEthernetPhysicalChannel`/writer `writeEthernetPhysicalChannel` cover all three in XSD order (NETWORK-ENDPOINTS→SO-AD-CONFIG→VLAN, AUTOSAR_00052.xsd group line 56571) with dispatch in read/writeCommunicationClusterPhysicalChannels. In-pass fixes (not deviations): `createNetworkEndPoint`→`createNetworkEndpoint` rename (Rule 0001.5), `soAdConfig`/`vlan` retyped `Optional[...]` PEP 526 (Rule 0001.4), None no-op added to `setSoAdConfig`. Member types all exist in src (NetworkEndpoint, VlanConfig same file — unstamped, stamps deferred to their own passes per batch constraint; SoAdConfig stamped). Stale tracker row removed 2026-09-20 (claimed `networkEndpoint` missing / wrong package CoreTopology — pre-dates this sync).

## `DataInterface`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `NvDataInterface`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `nvdata` | `—` | `nvData` | ``VariableDataPrototype`` | aggr | type (spec many vs py single) |

## `ApplicationPrimitiveDataType`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —  | **table:** Table 5.6
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Datatype::Datatypes`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Datatype/Datatypes.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `PPortPrototype`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `providedInterfaceTRef` | `TRefType` | `providedInterface` | ``PortInterface`` | tref | type (PDF PortInterface vs py TRefType) |

## `DiagnosticContributionSet`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 57  | **table:** Table 4.14
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticContribution`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | — | `ecuInstance` | `EcuInstance` | ref | deprecated (atp.Status=removed), not implemented (XSD ECU-INSTANCE-REFS, AUTOSAR_00052.xsd l.33732; absent from Table 4.14 rendering) |

Base most-derived = `ARElement` (Table 4.14 Base chain — FIXED from the queued stub's `ARObject`, Rule 0001.2; module relocated ArObject.py → ARPackage.py accordingly). All three Table 4.14 attributes modeled: `commonProperties` (DiagnosticCommonProps 0..1 aggr → set/get pair, child Base `ARObject` so no createXxx), `element` (DiagnosticCommonElement `*` ref → `elementRefs: List[RefType]` + addElementRef/getElementRefs), `serviceTable` (DiagnosticServiceTable `*` ref → `serviceTableRefs: List[RefType]` + addServiceTableRef/getServiceTableRefs); ref rows carry atpVariation → capability lands on the generated REF-CONDITIONAL wrapper classes, not on DiagnosticContributionSet (Rule 0020 NOT-indicator); XSD group order COMMON-PROPERTIES, ELEMENTS, SERVICE-TABLES (AUTOSAR_00052.xsd l.33717) with wrapper lists emitted only when non-empty; ARPackage element dispatch (createDiagnosticContributionSet + readARPackageElements/writeARPackageElement branches). Pending debt (Rule 0001.7 identity-only child serialization): `COMMON-PROPERTIES` is emitted/read as identity-only until DiagnosticCommonProps syncs (this batch, Table 4.19) — value-asserting coverage lands with that sync. (Resolved: the DiagnosticCommonProps sync replaced the placeholders with the real readDiagnosticCommonProps/writeDiagnosticCommonProps calls.)

## `DiagnosticProtocol`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 58  | **table:** Table 4.15
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticContribution`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — all five Table 4.15 attributes modeled: `diagnosticConnection` (DiagnosticConnection `*` ref → `diagnosticConnectionRefs: List[RefType]` + addDiagnosticConnectionRef/getDiagnosticConnectionRefs), `priority` (PositiveInteger 0..1 attr), `protocolKind` (NameToken 0..1 attr), `sendRespPendOnTransToBoot` (Boolean 0..1 attr), `serviceTable` (DiagnosticServiceTable 0..1 ref → `serviceTableRef: Optional[RefType]`); Base most-derived = `ARElement`; attr rows carry atpVariation → attribute-value variation only (PRIORITY/POSITIVE-INTEGER-VALUE-VARIATION-POINT, SEND-RESP-PEND-ON-TRANS-TO-BOOT/BOOLEAN-VALUE-VARIATION-POINT wrappers absorbed by the reader/writer, model keeps the PDF types — DiagnosticAbstractDataIdentifier precedent), ref rows' atpVariation lands on the REF-CONDITIONAL wrappers (Rule 0020 NOT-indicator); XSD group order DIAGNOSTIC-CONNECTIONS, PRIORITY, PROTOCOL-KIND, SEND-RESP-PEND-ON-TRANS-TO-BOOT, SERVICE-TABLES (AUTOSAR_00052.xsd l.41010); ARPackage element dispatch (createDiagnosticProtocol + readARPackageElements/writeARPackageElement branches).

## `DiagnosticOccurrenceCounterProcessingEnum`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 66  | **table:** Table 4.20
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticCommonProps`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/PrimitiveTypes.py`

No deviations — both Table 4.20 literals modeled in displayed order (`CONFIRMED_DTC_BIT = "confirmedDtcBit"` atp.EnumerationLiteralIndex=0, `TEST_FAILED_BIT = "testFailedBit"` atp.EnumerationLiteralIndex=1); class Note verbatim in the docstring, literal Notes as inline comments; instantiable via the AREnum literal tuple. Standalone enum — Steps 5/6 N/A (no own XML element); the XML token map `DIAGNOSTIC_OCCURRENCE_COUNTER_PROCESSING_XML_MAP` (confirmedDtcBit→CONFIRMED-DTC-BIT, testFailedBit→TEST-FAILED-BIT, AR:DIAGNOSTIC-OCCURRENCE-COUNTER-PROCESSING-ENUM--SIMPLE) is registered in the parser and writer map blocks for the consuming class DiagnosticCommonProps.occurrenceCounterProcessing.

## `DiagnosticTypeOfDtcSupportedEnum`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 66  | **table:** Table 4.21
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dem::DiagnosticTroubleCode`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/PrimitiveTypes.py`

No deviations — all five Table 4.21 literals modeled in displayed order (`ISO11992_4 = "iso11992_4"` atp.EnumerationLiteralIndex=0, `ISO14229_1 = "iso14229_1"` =1, `ISO15031_6 = "iso15031_6"` =2, `SAEJ1939_73 = "saeJ1939_73"` =3, `SAEJ2012_DA = "saeJ2012_da"` =4); class Note verbatim in the docstring, literal Notes as inline comments; instantiable via the AREnum literal tuple. Standalone enum — Steps 5/6 N/A (no own XML element); no XML token map registered yet: the Table 4.21 consuming attribute DiagnosticMemoryDestinationPrimary.typeOfDtcSupported is not modeled (DiagnosticMemoryDestinationPrimary still a queued stub; the DiagnosticCommonProps.typeOfDtcSupported XSD twin carries atp.Status="removed" — Rule 0015, per the DiagnosticCommonProps deviation row) — the map (iso11992_4→ISO-11992--4, iso14229_1→ISO-14229--1, iso15031_6→ISO-15031--6, saeJ1939_73→SAE-J-1939--73, saeJ2012_da→SAE-J-2012--DA, AR:DIAGNOSTIC-TYPE-OF-DTC-SUPPORTED-ENUM--SIMPLE) lands with the consuming class's sync.

## `DiagnosticEventCombinationBehaviorEnum`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 67  | **table:** Table 4.23
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticCommonProps`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/PrimitiveTypes.py`

No deviations — both Table 4.23 literals modeled in displayed order (`EVENT_COMBINATION_ON_RETRIEVAL = "eventCombinationOnRetrieval"` atp.EnumerationLiteralIndex=1, `EVENT_COMBINATION_ON_STORAGE = "eventCombinationOnStorage"` atp.EnumerationLiteralIndex=0 — displayed order differs from the index order, the markdown row order wins, Rule 0001.11); class Note verbatim in the docstring, literal Notes as inline comments; instantiable via the AREnum literal tuple. Standalone enum — Steps 5/6 N/A (no own XML element); the XML token map `DIAGNOSTIC_EVENT_COMBINATION_BEHAVIOR_XML_MAP` (eventCombinationOnRetrieval→EVENT-COMBINATION-ON-RETRIEVAL, eventCombinationOnStorage→EVENT-COMBINATION-ON-STORAGE, AR:DIAGNOSTIC-EVENT-COMBINATION-BEHAVIOR-ENUM--SIMPLE) was pre-registered in the parser and writer map blocks by the DiagnosticCommonProps sync (0b2c7c2fa); this pass landed the deferred typed-value coverage — DiagnosticCommonProps.setTypeOfEventCombinationSupported model test plus TYPE-OF-EVENT-COMBINATION-SUPPORTED field-value and round-trip assertions in the DiagnosticCommonProps parser/writer tests.

## `DiagnosticEventCombinationReportingBehaviorEnum`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 67  | **table:** Table 4.24
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticCommonProps`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/PrimitiveTypes.py`

No deviations — the single Table 4.24 literal modeled (`REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST = "reportingInChronlogicalOrderOldestFirst"` atp.EnumerationLiteralIndex=0; the spec's own "Chronlogical" spelling is kept verbatim in the literal, member value and wire token); class Note verbatim in the docstring, literal Note as inline comment; instantiable via the AREnum literal tuple. Standalone enum — Steps 5/6 N/A (no own XML element); the XML token map `DIAGNOSTIC_EVENT_COMBINATION_REPORTING_BEHAVIOR_XML_MAP` (reportingInChronlogicalOrderOldestFirst→REPORTING-IN-CHRONLOGICAL-ORDER-OLDEST-FIRST, AR:DIAGNOSTIC-EVENT-COMBINATION-REPORTING-BEHAVIOR-ENUM--SIMPLE) was pre-registered in the parser and writer map blocks by the DiagnosticCommonProps sync (0b2c7c2fa); this pass landed the deferred typed-value coverage — DiagnosticCommonProps.setEventCombinationReportingBehavior model test plus EVENT-COMBINATION-REPORTING-BEHAVIOR field-value and round-trip assertions in the DiagnosticCommonProps parser/writer tests.

## `DiagnosticCustomServiceInstance`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 70  | **table:** Table 4.27
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::CustomServiceInstance`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — the single Table 4.27 attribute (`customServiceClass` DiagnosticCustomServiceClass 0..1 ref) modeled as `customServiceClassRef: Optional[RefType]` + get/set pair (None no-op, chaining), sibling shape to the stamped base DiagnosticServiceInstance refs; Base most-derived = `DiagnosticServiceInstance` (Table 4.27 Base chain — FIXED from the queued stub's `ARElement`, Rule 0001.2; module kept at the queue-hint ARPackage.py per the stub's existing placement and `__all__` registration); wire order per the XSD complexType groups: identifiable content, DIAGNOSTIC-COMMON-ELEMENT (empty group), DIAGNOSTIC-SERVICE-INSTANCE (ACCESS-PERMISSION-REF inherited via the shared read/writeDiagnosticServiceInstance helpers), then own CUSTOM-SERVICE-CLASS-REF (AUTOSAR_00052.xsd group l.34019, DEST DIAGNOSTIC-CUSTOM-SERVICE-CLASS--SUBTYPES-ENUM); ARPackage element dispatch per the 5-place pattern (createDiagnosticCustomServiceInstance factory + DIAGNOSTIC-CUSTOM-SERVICE-INSTANCE readARPackageElements branch + writeARPackageElement isinstance branch + reader/writer dispatch tests). Report-only notes: (1) ref target DiagnosticCustomServiceClass exists as a stub subclass of the stamped DiagnosticServiceClass (Table 4.28 queued) — not a Rule 0001.10 placeholder, the ref is RefType-typed and touches none of its fields; (2) the XSD DIAGNOSTIC-SERVICE-INSTANCE group comments `Association <<atpDerived>>serviceClass skipped` while the stamped base DiagnosticServiceInstance (Table 4.26) still reads/writes SERVICE-CLASS-REF — pre-existing base-class behavior out of this pass's scope (harmless no-op for this class: the element never appears on its wire format and serviceClassRef defaults to None).

## `DiagnosticCustomServiceClass`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 71  | **table:** Table 4.28
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::CommonService`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/CommonService.py`

No deviations — the single Table 4.28 attribute (`customServiceId` PositiveInteger 0..1 attr) modeled as `customServiceId: Optional[PositiveInteger]` + get/set pair (None no-op, chaining), field/accessor types all `Optional[PositiveInteger]`; Base most-derived = `DiagnosticServiceClass` (stub base already correct, kept); class Note verbatim in the docstring with constr_1330 appended; not VP-capable (XSD group l.33976 carries no VARIATION-POINT); XSD DIAGNOSTIC-SERVICE-CLASS base group carries only an `atp.Status="removed"` ACCESS-PERMISSION-REF — deprecated, not modeled (no readDiagnosticServiceClass helper needed); ARPackage element dispatch per the 5-place pattern (createDiagnosticCustomServiceClass factory + DIAGNOSTIC-CUSTOM-SERVICE-CLASS readARPackageElements branch + writeARPackageElement isinstance branch + reader/writer dispatch tests); wire: plain CUSTOM-SERVICE-ID text via getChildElementOptionalPositiveInteger / setChildElementOptionalPositiveInteger. This sync also resolves the DiagnosticCustomServiceInstance report-only note (1) — the ref target is now fully synced.

## `DiagnosticSessionControl`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 93  | **table:** Table 4.47
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::SessionControl`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — both Table 4.47 attributes in displayed order (`diagnosticSession` DiagnosticSession 0..1 ref, `sessionControlClass` DiagnosticSessionControlClass 0..1 ref) modeled as `Optional[RefType]` fields `diagnosticSessionRef` / `sessionControlClassRef` + get/set pairs (None no-op, chaining), sibling shape to the stamped base DiagnosticServiceInstance refs (Rule 0001.5 Ref suffix); Base most-derived = `ARElement` (stub base already correct, kept); class Note verbatim in the docstring (Tags tail dropped); not VP-capable (XSD group l.44381 carries no VARIATION-POINT); base groups DIAGNOSTIC-COMMON-ELEMENT and DIAGNOSTIC-SERVICE-INSTANCE serialize nothing on this wire format (the <<atpDerived>> serviceClass association is skipped by the XSD group; ARElement-derived service instances keep the DiagnosticProtocol precedent of not calling the DiagnosticServiceInstance helpers); ARPackage element dispatch per the 5-place pattern (createDiagnosticSessionControl factory + DIAGNOSTIC-SESSION-CONTROL readARPackageElements branch + writeARPackageElement isinstance branch + reader/writer dispatch tests); wire: DIAGNOSTIC-SESSION-REF (DEST DIAGNOSTIC-SESSION--SUBTYPES-ENUM) then SESSION-CONTROL-CLASS-REF (DEST DIAGNOSTIC-SESSION-CONTROL-CLASS--SUBTYPES-ENUM) via getChildElementOptionalRefType / setChildElementOptionalRefType. Report-only note: ref target DiagnosticSessionControlClass is still a stub subclass of the stamped DiagnosticServiceClass (Table 4.48, this batch) — the ref is RefType-typed and touches none of its fields.

## `DiagnosticEnvSwcModeElement`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 89  | **table:** Table 4.45
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::EnvironmentalCondition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/EnvironmentalCondition.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `modeIRef` | `Optional[RefType]` | `mode` | `ModeDeclaration` (InstanceRef implemented by `PModeInSystemInstanceRef`) | iref | class not yet implemented (`PModeInSystemInstanceRef`; XSD complexType l.87429, group l.87359) — placeholder `RefType` per Rule 0001.10; `MODE-IREF` reader/writer deferred until the child class syncs (Referrable identity SHORT-NAME/AR-OBJECT attrs read/written now) |

The single Table 4.45 attribute otherwise modeled verbatim: class Note in the docstring with constr_1805 appended; Base most-derived = `DiagnosticEnvModeElement` (stamped abstract; XSD complexType sequence AR-OBJECT + REFERRABLE + DIAGNOSTIC-ENV-MODE-ELEMENT + own group); concrete class (no instantiation guard). NOT VP-capable (the XSD group carries no VARIATION-POINT element, Rule 0020). MODE-ELEMENTS choice dispatch WIRED on the DiagnosticEnvironmentalCondition aggregator (this resolves the stamped class's "Pending 16.4" MODE-ELEMENTS reader/writer gap — its getModeElements/addModeElement checklist rows now carry reader/writer coverage): DIAGNOSTIC-ENV-SWC-MODE-ELEMENT branch in readDiagnosticEnvironmentalCondition (construct-with-short-name + readReferrable + addModeElement) + writeDiagnosticEnvSwcModeElement helper in the writeDiagnosticEnvironmentalCondition MODE-ELEMENTS loop (wrapper emitted only when non-empty) + reader/writer dispatch tests. The sibling alternative DIAGNOSTIC-ENV-BSW-MODE-ELEMENT still warns notImplemented until its own sync.

## `DiagnosticEnvModeCondition`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 89  | **table:** Table 4.43
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::EnvironmentalCondition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/EnvironmentalCondition.py`

No deviations — the single Table 4.43 attribute (`modeElement` DiagnosticEnvModeElement 0..1 ref) modeled as `modeElementRef: Optional[RefType]` + get/set pair (None no-op, chaining; MODE-ELEMENT-REF, DEST DIAGNOSTIC-ENV-MODE-ELEMENT--SUBTYPES-ENUM). Class Note verbatim in the docstring with constr_1804 appended. Base CORRECTION: the queue row said `ARObject`, but the Table 4.43 Base cell reads `ARObject , DiagnosticEnvCompareCondition , DiagnosticEnvConditionFormulaPart` — most-derived = `DiagnosticEnvCompareCondition` (Rule 0001.2), matching the sibling compare conditions; placement follows the base into EnvironmentalCondition.py (Rule 0007), not the queue's ArObject.py hint. Not VP-capable (the XSD group DIAGNOSTIC-ENV-MODE-CONDITION carries no VARIATION-POINT element, Rule 0020). Concrete-subclass dispatch WIRED per the 5-place pattern on the DiagnosticEnvConditionFormula aggregator: DIAGNOSTIC-ENV-MODE-CONDITION branch in the readDiagnosticEnvConditionFormula PARTS loop + `isinstance(part, DiagnosticEnvModeCondition)` branch in the writeDiagnosticEnvConditionFormula PARTS loop + reader/writer dispatch tests. Report-only: the class-level prose constraints constr_1466 (compareType limited to isEqual/isNotEqual) and constr_1467 (modeElement shall point to an aggregated DiagnosticEnvModeElement) sit in the section prose outside the table block (the Note already states the isEqual/isNotEqual restriction); they are recorded here, not appended to the docstring.

## `DiagnosticEnvDataElementCondition`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 85  | **table:** Table 4.42
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::EnvironmentalCondition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/EnvironmentalCondition.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `dataPrototypeIRef` | `Optional[RefType]` | `dataPrototype` | `DataPrototype` (InstanceRef implemented by `DataPrototypeInSystemInstanceRef`) | iref | class not yet implemented (`DataPrototypeInSystemInstanceRef`; XSD complexType l.27809) — placeholder `RefType` per Rule 0001.10; `DATA-PROTOTYPE-IREF` reader/writer deferred until the child class syncs |

The other two Table 4.42 attributes in displayed order have no deviations: `compareValue` (ValueSpecification 0..1 aggr) as `compareValue: Optional[ValueSpecification]` + get/set pair (None no-op, chaining; non-Referrable child → setXxx shape per Rule 0001.6) serialized via the shared `getChildValueSpecification`/`setChildValueSpecification` choice dispatch; `swDataDefProps` (SwDataDefProps 0..1 aggr) as `swDataDefProps: Optional[SwDataDefProps]` + get/set pair serialized via the shared `getSwDataDefProps`/`setSwDataDefProps` helpers (atpSplitable VARIANTS/CONDITIONAL wrapper absorbed by the shared helpers). Class Note verbatim in the docstring with constr_10115 + constr_10116 + constr_10117 appended; Base most-derived = `DiagnosticEnvCompareCondition`; not VP-capable (compareValue carries `vh.variationPointApplicable="false"` — the XSD group carries no VARIATION-POINT element, Rule 0020). XSD group DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION carries two further elements absent from the PDF table — `P-PORT-PROTOTYPE-IREF` (`pPortPrototype`) and `PROCESS-REF` (`process`), both `mmt.RestrictToStandards="AP"` — not modeled per Rule 0015 (PDF/markdown attribute set is authoritative). Concrete-subclass dispatch WIRED per the 5-place pattern on the DiagnosticEnvConditionFormula aggregator: DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION branch in the readDiagnosticEnvConditionFormula PARTS loop + `isinstance(part, DiagnosticEnvDataElementCondition)` branch in the writeDiagnosticEnvConditionFormula PARTS loop + reader/writer dispatch tests. SwDataDefProps imported top-level from `M2.MSR.DataDictionary.DataDefProperties` (stamped, no cycle).

## `DiagnosticEnvDataCondition`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 84  | **table:** Table 4.41
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::EnvironmentalCondition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/EnvironmentalCondition.py`

No deviations — the two Table 4.41 attributes in displayed order modeled: `compareValue` (ValueSpecification 0..1 aggr) as `compareValue: Optional[ValueSpecification]` + get/set pair (None no-op, chaining; non-Referrable child → setXxx shape per Rule 0001.6) typed against the stamped `CommonStructure.Constants.ValueSpecification` abstract base, serialized via the shared `getChildValueSpecification`/`setChildValueSpecification` choice dispatch (XSD COMPARE-VALUE choice has 12 alternatives); `dataElement` (DiagnosticDataElement 0..1 ref) as `dataElementRef: Optional[RefType]` + get/set pair (DATA-ELEMENT-REF, DEST DIAGNOSTIC-DATA-ELEMENT--SUBTYPES-ENUM); class Note verbatim in the docstring with constr_1802 + constr_1803 appended; Base most-derived = `DiagnosticEnvCompareCondition` (stub base already correct, kept); not VP-capable (compareValue carries `vh.variationPointApplicable="false"` — the XSD group carries no VARIATION-POINT element, Rule 0020); ValueSpecification imported bottom-of-module `# noqa: E402` (Rule 0001.8 cycle-breaker). Concrete-subclass dispatch WIRED per the 5-place pattern on the DiagnosticEnvConditionFormula aggregator: DIAGNOSTIC-ENV-DATA-CONDITION branch in the readDiagnosticEnvConditionFormula PARTS loop + `isinstance(part, DiagnosticEnvDataCondition)` branch in the writeDiagnosticEnvConditionFormula PARTS loop + reader/writer dispatch tests (this retires the Group14 "concrete subclasses were not modeled — not dispatched from the formula loop" note for this subclass). Report-only: the COMPARE-VALUE choice alternative APPLICATION-ASSOC-MAP-VALUE-SPECIFICATION has no model class — the shared dispatchers `notImplemented`-warn on it (Rule 0001.10, class not yet implemented; the other 11 alternatives are covered by the shared helpers).

## `DiagnosticCompareTypeEnum`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 83  | **table:** Table 4.40
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::EnvironmentalCondition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/EnvironmentalCondition.py`

No deviations — all six Table 4.40 literals modeled 1:1 in markdown displayed order (`isEqual` idx0, `isGreaterOrEqual` idx5, `isGreaterThan` idx4, `isLessOrEqual` idx3, `isLessThan` idx2, `isNotEqual` idx1 — displayed order is alphabetical and differs from the EnumerationLiteralIndex order; the markdown row order wins, Rule 0001.11). Synced FROM SCRATCH per Rule 0012.2.3 (unstamped content): drift found and repaired — the pre-existing member/`__init__` tuple order was operator-logical (IS_EQUAL, IS_NOT_EQUAL, IS_LESS_THAN, IS_LESS_OR_EQUAL, IS_GREATER_THAN, IS_GREATER_OR_EQUAL), reordered to the markdown displayed order; literal set, member values (spec camelCase verbatim), class Note and literal descriptions verified correct and rewritten fresh. Wire tokens via the pre-registered `DIAGNOSTIC_COMPARE_TYPE_XML_MAP` (isEqual→IS-EQUAL … isGreaterOrEqual→IS-GREATER-OR-EQUAL, AR:DIAGNOSTIC-COMPARE-TYPE-ENUM--SIMPLE, AUTOSAR_00052.xsd l.134030) verified against the XSD; reader/writer branches on DiagnosticEnvCompareCondition.compareType pre-wired (`_readEnumToken`/`_writeEnumToken` COMPARE-TYPE). Standalone enum — Steps 5/6 N/A (no own XML element).

## `DiagnosticAuthRole`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 77  | **table:** Table 4.34
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — the two Table 4.34 attributes in displayed order (`bitPosition` PositiveInteger 0..1 attr, `isDefault` Boolean 0..1 attr) modeled as `Optional[PositiveInteger]` / `Optional[Boolean]` fields + get/set pairs (None no-op, chaining); Base most-derived = `ARElement` (stub base already correct, kept); class Note verbatim in the docstring (Tags tail dropped); no constr rows for this class (the markdown constr after the table targets DiagnosticAccessPermission.authenticationEnabled — not appended); not VP-capable (XSD group l.31670 carries no VARIATION-POINT); ARPackage element dispatch per the 5-place pattern (createDiagnosticAuthRole factory + DIAGNOSTIC-AUTH-ROLE readARPackageElements branch + writeARPackageElement isinstance branch + reader/writer dispatch tests); wire: BIT-POSITION text via getChildElementOptionalPositiveInteger / setChildElementOptionalPositiveInteger, IS-DEFAULT text via getChildElementOptionalBooleanValue / setChildElementOptionalBooleanValue.

## `DiagnosticCommonProps`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 65  | **table:** Table 4.19
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticCommonProps`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ArObject.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | — | `agingRequiresTestedCycle`, `clearDtcLimitation`, `dtcStatusAvailabilityMask`, `environmentDataCapture`, `eventDisplacementStrategy`, `maxNumberOfEventEntries`, `memoryEntryStorageTrigger`, `securityDelayTimeOnBoot`, `statusBitHandlingTestFailedSinceLastClear`, `statusBitStorageTestFailed`, `typeOfDtcSupported`, `typeOfFreezeFrameRecordNumeration` | various | various | XSD-only/removed in Table 4.19 rendering; most carry atp.Status="removed" (AUTOSAR_00052.xsd group DIAGNOSTIC-COMMON-PROPS-CONDITIONAL) — not modeled (Rule 0015; no fixture carries them) |

All eleven Table 4.19 attributes modeled in displayed order (authenticationTimeout TimeValue, debounceAlgorithmProps `*` aggr → dedicated list + createDebounceAlgorithmProps/getDebounceAlgorithmProps (child Base Identifiable → createXxx), defaultEndianness ByteOrderEnum, eventCombinationReportingBehavior, maxNumberOfRequestCorrectlyReceivedResponsePending PositiveInteger, occurrenceCounterProcessing DiagnosticOccurrenceCounterProcessingEnum, resetConfirmedBitOnOverflow/resetPendingBitOnOverflow/responseOnAllRequestSids/responseOnSecondDeclinedRequest Boolean, typeOfEventCombinationSupported); Base = `ARObject`; class-level `<<atpVariation>>` → attributes serialize inside the DIAGNOSTIC-COMMON-PROPS-VARIANTS/DIAGNOSTIC-COMMON-PROPS-CONDITIONAL wrapper, read/written transparently into the owning object (no Conditional model); enum attributes serialize via the registered token maps (BYTE_ORDER_XML_MAP, DIAGNOSTIC_EVENT_COMBINATION_BEHAVIOR_XML_MAP, DIAGNOSTIC_EVENT_COMBINATION_REPORTING_BEHAVIOR_XML_MAP, DIAGNOSTIC_OCCURRENCE_COUNTER_PROCESSING_XML_MAP); class-level diagnosticCommonPropsVariant split wrapper has no PDF attribute row — not modeled (Rule 0015). Pending debt (Rule 0001.7): `DEBOUNCE-ALGORITHM-PROPSS` items are written/read at identity level (SHORT-NAME) until DiagnosticDebounceAlgorithmProps syncs (queued Group25 Table 4.187); `EVENT-COMBINATION-REPORTING-BEHAVIOR` / `TYPE-OF-EVENT-COMBINATION-SUPPORTED` read/write via _readEnumToken/_writeEnumToken but their enum classes are un-synced stubs (queued Group23 Tables 4.24/4.23) — typed-value coverage and setter value tests land with those syncs.

## `DiagnosticAbstractDataIdentifier`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 34  | **table:** Table 4.4
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — the single Table 4.4 attribute (`id`, PositiveInteger 0..1 attr, atpVariation stereotype) is modeled as `Optional[PositiveInteger]` with a typed get/set pair (None-no-op, chaining); Base most-derived = `ARElement` (abstract, instantiation guard); the XSD serializes ID wrapped in POSITIVE-INTEGER-VALUE-VARIATION-POINT (attribute-value variation, AUTOSAR_00052.xsd group DIAGNOSTIC-ABSTRACT-DATA-IDENTIFIER line 31403) — the wrapper is absorbed by the reusable reader/writer helpers `readDiagnosticAbstractDataIdentifier`/`writeDiagnosticAbstractDataIdentifier`, the model keeps the PDF type PositiveInteger; Kind=attr with atpVariation → attribute-value variation only, no class VP capability (Rule 0020); subclasses DiagnosticDataIdentifier/DiagnosticDynamicDataIdentifier (queued this batch) call the helpers at their own syncs.

## `DiagnosticDataIdentifier`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 34  | **table:** Table 4.2
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — all four Table 4.2 attributes modeled: `dataElement` (DiagnosticParameter `*` aggr → `dataElements: List[DiagnosticParameter]` + addDataElement/getDataElements, spec-singular → plural per Rule 0001.4), `didSize` (PositiveInteger 0..1 attr), `representsVin` (Boolean 0..1 attr), `supportInfoByte` (DiagnosticSupportInfoByte 0..1 aggr → set/get pair); Base most-derived = `DiagnosticAbstractDataIdentifier` (inherits its id + reusable helpers, Rule 0001.7); reader/writer cover DATA-ELEMENTS (wrapper list, empty-wrapper omitted), DID-SIZE, REPRESENTS-VIN, SUPPORT-INFO-BYTE in XSD group order (AUTOSAR_00052.xsd group DIAGNOSTIC-DATA-IDENTIFIER line 34234) with ARPackage element dispatch (createDiagnosticDataIdentifier + readARPackageElements/writeARPackageElement branches). Pending debt (Rule 0001.7 identity-only child serialization): `DIAGNOSTIC-PARAMETER` items and `SUPPORT-INFO-BYTE` are emitted/read as identity-only until their classes sync (DiagnosticParameter this batch; DiagnosticSupportInfoByte queued Group25 Table 4.129) — value-asserting coverage lands with the child syncs.

## `DiagnosticDynamicDataIdentifier`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 34  | **table:** Table 4.3
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — the Table 4.3 attribute table renders no rows (`-`), matching the XSD group DIAGNOSTIC-DYNAMIC-DATA-IDENTIFIER (AUTOSAR_00052.xsd line 35097, empty sequence); the class defines only `__init__(parent, short_name)` and inherits the `DiagnosticAbstractDataIdentifier` id + reusable read/write helpers (Rule 0001.7); Base most-derived = `DiagnosticAbstractDataIdentifier`; full 5-place dispatch (createDiagnosticDynamicDataIdentifier + readARPackageElements DIAGNOSTIC-DYNAMIC-DATA-IDENTIFIER branch + writeARPackageElement isinstance branch).

## `DiagnosticParameter`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 36  | **table:** Table 4.5
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ArObject.py`

Both Table 4.5 attributes modeled: `ident` (DiagnosticParameterIdent 0..1 aggr, Referrable child → `createIdent(short_name)`/`getIdent` per Rule 0001.6, duplicate short name returns the existing ident) and `supportInfo` (DiagnosticParameterSupportInfo 0..1 aggr → `setSupportInfo`/`getSupportInfo`); VP-capable per Rule 0020 (XSD group DIAGNOSTIC-PARAMETER carries VARIATION-POINT, "Applicable for: DiagnosticDataIdentifier.dataElement") → `VariationPointCapable` mixin, no per-class checklist rows. Base most-derived = `DiagnosticAbstractParameter` (was an un-synced stub at this sync — only DiagnosticParameter's own rows modeled, no base members fabricated; resolved by the Table 4.8 sync: the reader/writer now call the reusable `readDiagnosticAbstractParameter`/`writeDiagnosticAbstractParameter` helpers, which also serialize the inherited bitOffset/dataElement/parameterSize group before IDENT/SUPPORT-INFO/VARIATION-POINT per the XSD complexType order). Identity-only child serialization pending the child syncs (Rule 0001.7): IDENT carried SHORT-NAME only (resolved by the DiagnosticParameterIdent sync, Group23 Table 4.7 — IDENT now dispatches ident + SUB-ELEMENTS with field values); SUPPORT-INFO emitted empty (DiagnosticParameterSupportInfo stub, Group24 Table 4.128, still pending). Recorded deviation (Rule 0005): `DiagnosticParameterIdent` lives in SWComponentTemplate/RPTScenario (import cycle); the Rule 0005 bottom-of-module import is unachievable here — ArObject.py is the model-graph root (imported first by AdminData) and an eager RPTScenario import executes the SWComponentTemplate/CommonStructure package chain mid-bootstrap (ImportError on partially-initialized CommonStructure) — replaced by a deterministic function-local import inside `createIdent` plus a TYPE_CHECKING import for the annotation name (PEP 563 keeps annotations lazy; nothing pins them at runtime); `from __future__ import annotations` added to ArObject.py for the intra-module forward ref to DiagnosticParameterSupportInfo (defined later in the module).

## `DiagnosticParameterElement`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 36  | **table:** Table 4.6
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/Identifiable.py`

No deviations — both Table 4.6 attributes modeled: `arraySize` (PositiveInteger 0..1 attr → get/set pair, None-no-op, chaining) and `subElement` (DiagnosticParameterElement `*` aggr, Identifiable child → `createSubElement(short_name)`/`getSubElements()` per Rule 0001.6, duplicate short name returns the existing element via the elements registry); spec-singular `subElement` → plural `subElements` field per Rule 0001.4. Base = `DiagnosticAbstractParameter, Identifiable` multiple inheritance (Table 4.6 Base row names both chains; Rule 0001.3 inherited-attribute relocation keeps bitOffset/dataElement/parameterSize on the Table 4.8 base — queued within this batch, currently a bare stub, so no base members duplicated); NOT VP-capable (XSD group DIAGNOSTIC-PARAMETER-ELEMENT line 40629 carries no VARIATION-POINT). Reader/writer cover ARRAY-SIZE + recursive SUB-ELEMENTS (wrapper list, empty-wrapper omitted) in XSD group order (AUTOSAR_00052.xsd complexType line 40656); base-group serialization landed with the Table 4.8 sync — the reader/writer call readIdentifiable/writeIdentifiable plus the reusable readDiagnosticAbstractParameter/writeDiagnosticAbstractParameter helpers (BIT-OFFSET/DATA-ELEMENTS/PARAMETER-SIZE between the identity and own groups); document-level dispatch through DiagnosticParameterIdent SUB-ELEMENTS landed with the Table 4.7 sync.

## `DiagnosticParameterIdent`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 37  | **table:** Table 4.7
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/RPTScenario.py`

No deviations — the single Table 4.7 attribute modeled: `subElement` (DiagnosticParameterElement `*` aggr, Identifiable child → `createSubElement(short_name)`/`getSubElements()` per Rule 0001.6, duplicate short name returns the existing element via the elements registry); spec-singular `subElement` → plural `subElements` field per Rule 0001.4. Base most-derived = `IdentCaption` (XSD groups ATP-CLASSIFIER/ATP-FEATURE/ATP-STRUCTURE-ELEMENT/IDENT-CAPTION/DIAGNOSTIC-SERVICE-MAPPING-DIAG-TARGET are empty sequences — only the Identifiable identity groups plus SUB-ELEMENTS serialize, AUTOSAR_00052.xsd complexType l.40756); NOT VP-capable (no VARIATION-POINT in any referenced group). Reader/writer cover SUB-ELEMENTS (wrapper omitted when empty) via the reusable `readDiagnosticParameterIdent`/`writeDiagnosticParameterIdent` helpers (ModeAccessPointIdent precedent); B01 debt partially resolved — the DiagnosticParameter IDENT branch now dispatches ident + SUB-ELEMENTS with field values instead of the identity-only SHORT-NAME read/write.

## `DiagnosticAbstractParameter`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 37  | **table:** Table 4.8
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ArObject.py`

No deviations — all three Table 4.8 attributes modeled in displayed row order: `bitOffset` (PositiveInteger 0..1 attr), `dataElement` (DiagnosticDataElement 0..1 aggr, Identifiable child → `createDataElement(short_name)`/`getDataElement()` per Rule 0001.6) and `parameterSize` (PositiveInteger 0..1 attr); abstract per the table header → ABC + instantiation guard. PDF `dataElement` Mult 0..1 vs XSD DATA-ELEMENTS wrapper (atpVariation/atpSplitable resolution, unbounded choice, group doc "previous value was 1"): the single optional field stays PDF-correct (Rule 0001.4); the wrapper is absorbed by the reusable helpers `readDiagnosticAbstractParameter`/`writeDiagnosticAbstractParameter` (Rule 0001.7 abstract-XML-bearing-base rule) — emitted only when set, single item, extra read items warn. Base = ARObject → `__init__()`; `__init__` calls `ARObject.__init__` directly (Referrable precedent) because cooperative super() dispatches to `Identifiable.__init__(parent, short_name)` under the DiagnosticParameterElement MRO. B01 debt resolved — DiagnosticParameter's reader/writer now call the base helpers (replacing `readARObject`/`writeARObject`), and DiagnosticParameterElement's call them after `readIdentifiable`/`writeIdentifiable` (readARObject is idempotent — registration lives in readIdentifiable, called once). Recorded deviations (Rule 0005): `PositiveInteger` is bound by a bottom-of-module runtime import (cycle-breaker, `# noqa: E402` — PrimitiveTypes imports ARObject from this module; safe in both bootstrap orders because ARObject is defined above the import), and `DiagnosticDataElement` uses a TYPE_CHECKING annotation name plus a function-local import in `createDataElement` (Identifiable.py may itself be mid-import when this module loads, so neither a top-level nor an order-dependent bottom import is deterministic; nothing pins that annotation at runtime).

## `DiagnosticDataElement`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 41  | **table:** Table 4.9
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::CommonDiagnostics`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/Identifiable.py`

No deviations — all four Table 4.9 attributes modeled in displayed row order: `arraySizeSemantics` (ArraySizeSemanticsEnum 0..1 attr — the shared enum, Table 5.10 SWC TPS), `maxNumberOfElements` (PositiveInteger 0..1 attr), `scalingInfoSize` (PositiveInteger 0..1 attr) and `swDataDefProps` (SwDataDefProps 0..1 aggr, plain ARObject child → set/get pair per Rule 0001.6, serialized through the shared getSwDataDefProps/setSwDataDefProps SW-DATA-DEF-PROPS-VARIANTS/CONDITIONAL helpers); constr_1394 appended to the class docstring. VP-capable per Rule 0020 (XSD group DIAGNOSTIC-DATA-ELEMENT l.34124 carries VARIATION-POINT, "Applicable for: DiagnosticAbstractParameter.dataElement", sequenceOffset=10000 → last) → VariationPointCapable mixin, no per-class checklist rows; writeIdentifiable's default VP write is suppressed (write_variation_point=False, StackUsage precedent) and the VARIATION-POINT is emitted last per the XSD offset. arraySizeSemantics round-trips the raw XML literal (parser converts to ArraySizeSemanticsEnum via setValue, DiagnosticSession JUMP-TO-BOOT-LOADER precedent). Base most-derived = Identifiable (XSD complexType l.34167: AR-OBJECT/REFERRABLE/MULTILANGUAGE-REFERRABLE/IDENTIFIABLE groups + empty DIAGNOSTIC-SERVICE-MAPPING-DIAG-TARGET). Recorded deviation (Rule 0005): `ArraySizeSemanticsEnum`/`SwDataDefProps` are cross-package types imported back into GeneralTemplateClasses — a bottom-of-module runtime import explodes the bootstrap (Identifiable loads mid-GenericStructure-hub from the AdminData chain; the bottom import triggers the CommonStructure hub whose Constants → ARPackage bottom imports → BswModuleTemplate → SWComponentTemplate chain re-enters the partially-initialized CommonStructure with an ImportError), so the file-wide TYPE_CHECKING annotation pattern (AdminData/Annotation precedent) applies and nothing pins those two annotations at runtime. Table 4.8 debt resolved — the DiagnosticAbstractParameter DATA-ELEMENTS branch now dispatches full readDiagnosticDataElement/writeDiagnosticDataElement with field values instead of the identity-only SHORT-NAME read/write.

## `DiagnosticCommonElement`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticCommonElement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/DiagnosticCommonElement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticMapping`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 223  | **table:** Table 5.1
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticMapping`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

No deviations — both Table 5.1 attributes modeled (`providerSoftwareCluster` / `requesterSoftwareCluster`, CpSoftwareCluster `0..1` ref → `Optional[RefType]` fields `providerSoftwareClusterRef` / `requesterSoftwareClusterRef` with get/set pairs, Rule 0001.5 Ref suffix); Base most-derived = `ARElement` (abstract, instantiation guard); reusable reader/writer helpers `readDiagnosticMapping`/`writeDiagnosticMapping` cover both refs in XSD order (PROVIDER-SOFTWARE-CLUSTER-REF → REQUESTER-SOFTWARE-CLUSTER-REF, AUTOSAR_00052.xsd group DIAGNOSTIC-MAPPING line 39242); subclasses (stubs, queued in Group26) call the helpers at their own syncs. Member types: `ref` → core RefType; `CpSoftwareCluster` exists (SystemTemplate/SoftwareCluster.py) as ref target only.

## `DiagnosticServiceTable`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::DiagnosticContribution`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/DiagnosticContribution.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `serviceInstance` | ``DiagnosticService Instance`` | ref | missing |

## `FrameTriggering`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 418
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py`

No deviations — all 3 spec attributes modeled (frame/framePort/pduTriggering refs; Rule 0001.5 Ref/Refs suffixes), most-derived base Identifiable + VariationPointCapable per Rule 0020 XSD anchor, full reader/writer coverage via readFrameTriggering/writeFrameTriggering (shared helper reused by Can/Lin/Flexray subclasses). Stale to-fix row `pdutriggeringrefs type (spec many vs py single)` removed 2026-09-20 — member is now `List[RefType]` with addPduTriggeringRef/getPduTriggeringRefs.

## `HwAttributeValue`
- **PDF:** `AUTOSAR_CP_TPS_ECUResourceTemplate.pdf`  | **page:** 16
- **Package:** `M2::AUTOSARTemplates::EcuResourceTemplate::HwAttributeValue`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/EcuResourceTemplate/HwAttributeValue.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `annotation` | ``Annotation`` | aggr | missing |
| — *(missing)* | `—` | `v` | ``Numerical`` | attr | missing |
| — *(missing)* | `—` | `vt` | ``VerbatimString`` | attr | missing |

## `HwAttributeLiteralDef`
- **PDF:** `AUTOSAR_CP_TPS_ECUResourceTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::EcuResourceTemplate::HwAttributeValue`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/EcuResourceTemplate/HwAttributeValue.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `HwType`
- **PDF:** `AUTOSAR_CP_TPS_ECUResourceTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::EcuResourceTemplate::HwElementCategory`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/EcuResourceTemplate/HwElementCategory.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `HwCategory`
- **PDF:** `AUTOSAR_CP_TPS_ECUResourceTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::EcuResourceTemplate::HwElementCategory`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/EcuResourceTemplate/HwElementCategory.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `hwAttributeDef` | ``HwAttributeDef`` | aggr | missing |

## `SwRecordLayoutV`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 421
- **Package:** `M2::MSR::DataDictionary::RecordLayout`
- **Source:** `src/armodel/models/M2/MSR/DataDictionary/RecordLayout.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `baseTypeRef` | `RefType` | `baseType` | ``SwBaseType`` | ref | type (PDF SwBaseType vs py RefType) |
| `swGenericAxisParamTypeRef` | `RefType` | `swGenericAxisParamType` | ``SwGenericAxisParam Type`` | ref | type (PDF SwGenericAxisParam Type vs py RefType) |

## `CompositeRuleBasedValueSpecification`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 471
- **Package:** `M2::AUTOSARTemplates::CommonStructure::Constants`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/Constants/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `argument(ordered)` | ``CompositeValue Specification`` | aggr | missing |
| — *(missing)* | `—` | `compoundPrimitiveArgument(ordered)` | ``CompositeRuleBased ValueArgument`` | aggr | missing |
| — *(missing)* | `—` | `maxSizeToFill` | ``PositiveInteger`` | attr | missing |
| — *(missing)* | `—` | `rule` | ``Identifier`` | attr | missing |

## `ApplicationCompositeElementInPortInterfaceInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 952
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface::InstanceRefs`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/InstanceRefs.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `contextDataPrototype(ordered)` | ``ApplicationComposite ElementDataPrototype`` | ref | missing |

## `GeneralAnnotation`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 4.57
- **Package:** `M2::MSR::Documentation::Annotation`
- **Source:** `src/armodel/models/M2/MSR/Documentation/Annotation.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `annotationOrigin` | `ARLiteral` | `annotationOrigin` | ``String`` | attr | type (PDF String vs py ARLiteral) |

## `CompuContent`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.63
- **Package:** `M2::MSR::AsamHdo::ComputationMethod`
- **Source:** `src/armodel/models/M2/MSR/AsamHdo/ComputationMethod.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CompuConstContent`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.72
- **Package:** `M2::MSR::AsamHdo::ComputationMethod`
- **Source:** `src/armodel/models/M2/MSR/AsamHdo/ComputationMethod.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CompuScaleContents`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.67
- **Package:** `M2::MSR::AsamHdo::ComputationMethod`
- **Source:** `src/armodel/models/M2/MSR/AsamHdo/ComputationMethod.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CompuNominatorDenominator`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::MSR::AsamHdo::ComputationMethod`
- **Source:** `src/armodel/models/M2/MSR/AsamHdo/ComputationMethod.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `v(ordered)` | ``Numerical`` | attr | missing |

## `CompuScales`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.65
- **Package:** `M2::MSR::AsamHdo::ComputationMethod`
- **Source:** `src/armodel/models/M2/MSR/AsamHdo/ComputationMethod.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `compuScale(ordered)` | ``CompuScale`` | aggr | missing |

## `DataConstrRule`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::MSR::AsamHdo::Constraints::GlobalConstraints`
- **Source:** `src/armodel/models/M2/MSR/AsamHdo/Constraints/GlobalConstraints.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `constrLevel` | ``Integer`` | attr | missing |

## `SwValueCont`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::MSR::CalibrationData::CalibrationValue`
- **Source:** `src/armodel/models/M2/MSR/CalibrationData/CalibrationValue.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `swArraysize` | `ValueList` | `swArraysize` | ``ValueList`` | aggr | type (spec one vs py list) |
| `unitRef` | `RefType` | `unit` | ``Unit`` | ref | type (PDF Unit vs py RefType) |

## `SwAxisIndividual`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::MSR::DataDictionary::Axis`
- **Source:** `src/armodel/models/M2/MSR/DataDictionary/Axis.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `compuMethodRef` | `RefType` | `compuMethod` | ``CompuMethod`` | ref | type (PDF CompuMethod vs py RefType) |
| `dataConstrRef` | `RefType` | `dataConstr` | ``DataConstr`` | ref | type (PDF DataConstr vs py RefType) |
| `inputVariableTypeRef` | `RefType` | `inputVariableType` | ``ApplicationPrimitive DataType`` | ref | type (PDF ApplicationPrimitive DataType vs py RefType) |
| `swMaxAxisPoints` | `ARNumerical` | `swMaxAxisPoints` | ``Integer`` | attr | type (PDF Integer vs py ARNumerical) |
| `swMinAxisPoints` | `ARNumerical` | `swMinAxisPoints` | ``Integer`` | attr | type (PDF Integer vs py ARNumerical) |
| `swVariableRefs` | `List` | `swVariableRef(ordered)` | ``SwVariableRefProxy`` | aggr | naming |

## `SwAxisGrouped`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::MSR::DataDictionary::Axis`
- **Source:** `src/armodel/models/M2/MSR/DataDictionary/Axis.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `sharedAxisTypeRef` | `RefType` | `sharedAxisType` | ``ApplicationPrimitive DataType`` | ref | type (PDF ApplicationPrimitive DataType vs py RefType) |
| `swAxisIndex` | `ARNumerical` | `swAxisIndex` | ``AxisIndexType`` | attr | type (PDF AxisIndexType vs py ARNumerical) |
| `swCalprmRef` | `RefType` | `swCalprmRef` | ``SwCalprmRefProxy`` | aggr | type (PDF SwCalprmRefProxy vs py RefType) |

## `SwCalprmAxisSet`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.46
- **Package:** `M2::MSR::DataDictionary::CalibrationParameter`
- **Source:** `src/armodel/models/M2/MSR/DataDictionary/CalibrationParameter.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `_swCalprmAxis` | `List[SwCalprmAxis]` | `swCalprmAxis` | ``SwCalprmAxis`` | aggr | type (PDF SwCalprmAxis vs py List[SwCalprmAxis]) |

## `SwRecordLayoutGroup`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::MSR::DataDictionary::RecordLayout`
- **Source:** `src/armodel/models/M2/MSR/DataDictionary/RecordLayout.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `category` | `ARLiteral` | `category` | ``AsamRecordLayout Semantics`` | attr | type (PDF AsamRecordLayout Semantics vs py ARLiteral) |
| `swGenericAxisParamTypeRef` | `RefType` | `swGenericAxisParamType` | ``SwGenericAxisParam Type`` | ref | type (PDF SwGenericAxisParam Type vs py RefType) |
| `swRecordLayoutComponent` | `ARLiteral` | `swRecordLayoutComponent` | ``Identifier`` | attr | type (PDF Identifier vs py ARLiteral) |
| `swRecordLayoutGroupFrom` | `ARLiteral` | `swRecordLayoutGroupFrom` | ``RecordLayoutIterator Point`` | attr | type (PDF RecordLayoutIterator Point vs py ARLiteral) |

## `QueuedSenderComSpec`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 179  | **table:** Table 4.68
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Communication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Communication.py`

No deviations — the Table 4.68 attribute column is `-` (zero own attributes; concrete Class, XSD complexType `QUEUED-SENDER-COM-SPEC` `abstract="false"`, AUTOSAR_00052.xsd line 95021, group line 95012 `<xsd:sequence/>` empty); most-derived base `SenderComSpec` (Table 4.67) per the Base row — all seven inherited attributes (`compositeNetworkRepresentation`, `dataElement`, `handleOutOfRange`, `networkRepresentation`, `transmissionAcknowledge`, `transmissionProps`, `usesEndToEndProtection`) and their reader/writer coverage live on the stamped base; full reader/writer coverage via the polymorphic dispatch (`getQueuedSenderComSpec`/`writeQueuedSenderComSpec` + QUEUED-SENDER-COM-SPEC elif branches in `readProvidedComSpec`/`writePPortComSpec`, tested at dispatch level); former `missing` row built on the table's `-` placeholder resolved as stale in the 2026-09 sync.

## `UserDefinedTransformationComSpecProps`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 200  | **table:** Table 4.91
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Communication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Communication.py`

No deviations — the Table 4.91 attribute column is `-` (zero own attributes; concrete Class, XSD complexType `USER-DEFINED-TRANSFORMATION-COM-SPEC-PROPS` `abstract="false"`, AUTOSAR_00052.xsd line 129080, group line 129071 `<xsd:sequence/>` empty); most-derived base `TransformationComSpecProps` (Table 4.86) per the Base row (`ARObject, Describable, TransformationComSpecProps`); full reader/writer coverage via the polymorphic dispatch (`readUserDefinedTransformationComSpecProps`/`writeUserDefinedTransformationComSpecProps` + USER-DEFINED-TRANSFORMATION-COM-SPEC-PROPS branches in `getTransformationComSpecProps`/`readTransformationComSpecPropss`/`writeTransformationComSpecPropss`/the RECEIVER-COM-SPEC inline site, tested at dispatch level); the readReceiverComSpec transformation-props loop was fixed this pass to the XSD shape (subtype elements directly under the TRANSFORMATION-COM-SPEC-PROPSS wrapper — l.16771/96109/105153); former `missing` row built on the table's `-` placeholder resolved as stale in the 2026-09 sync.

## `EndToEndProtectionVariablePrototype`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 216  | **table:** Table 4.98
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::EndToEndProtection`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/EndToEndProtection.py`

No deviations — all three Table 4.98 attributes modeled with full reader/writer coverage (`receiver` iref `*` → `receiverIRefs` + `addReceiverIref`/`getReceiverIrefs` via the RECEIVER-IREFS wrapper; `sender` iref 0..1 → `senderIRef` + `getSenderIref`/`setSenderIref`; `shortLabel` attr 0..1 → `Optional[Identifier]` + `getShortLabel`/`setShortLabel`); concrete Class (XSD complexType `END-TO-END-PROTECTION-VARIABLE-PROTOTYPE` `abstract="false"`, AUTOSAR_00052.xsd line 54457, group line 54411); most-derived base `ARObject` per the Base row, VP-capable per the XSD (VARIATION-POINT element in the group, sequenceOffset 10000) via the VariationPointCapable mixin; XML element order RECEIVER-IREFS→SENDER-IREF→SHORT-LABEL→VARIATION-POINT; this pass also fixed the writer's SENDER-IREF-inside-RECEIVER-IREFS mis-nesting (the wrapper loop reassigned `child_element`) and added the missing SHORT-LABEL/VARIATION-POINT reader/writer coverage; former `missing` row for `sender` built on the pre-sync stub (no accessor pair) resolved in the 2026-09 sync.

## `EndToEndProtectionSet`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 214  | **table:** Table 4.96
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::EndToEndProtection`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/EndToEndProtection.py`

No deviations — the single Table 4.96 attribute modeled with full reader/writer coverage (`endToEndProtection` aggr `*` → dedicated typed list field `endToEndProtections` + `createEndToEndProtection`/`getEndToEndProtections` via the END-TO-END-PROTECTIONS wrapper element, emitted only when non-empty per the XSD group); concrete Class (XSD complexType `END-TO-END-PROTECTION-SET` `abstract="false"`, AUTOSAR_00052.xsd line 54391, group line 54369); most-derived base `ARElement` per the Base row; class itself not VP-capable (no VARIATION-POINT element in its group — the child row's atpVariation tag lands on PartClass `EndToEndProtection`, which carries the VariationPointCapable mixin); this pass replaced the registry filter+sort getter with the dedicated field (Rule 0004) so the writer preserves document order; former `missing` row for `endToEndProtection` built on the pre-sync stub (no dedicated field, fabricated docstrings) resolved in the 2026-09 sync.

## `ParameterInterface`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `parameter` | ``ParameterData Prototype`` | aggr | missing |

## `MetaDataItemSet`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `metaDataItem(ordered)` | ``MetaDataItem`` | aggr | missing |

## `PortInterfaceMapping`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `SubElementMapping`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `texttablemapping` | `—` | `textTableMapping` | ``TextTableMapping`` | aggr | type (spec one vs py list) |

## `ModeDeclarationMappingSet`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 132  | **table:** Table 4.28
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `modeDeclarationMappings` | `List[ModeDeclarationMapping]` | `modeDeclarationMapping` | ``ModeDeclarationMapping`` | aggr | naming |

## `PortInterfaceMappingSet`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 4.20
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::PortInterface`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `portInterfaceMappings` | `List[PortInterfaceMapping]` | `portInterfaceMapping` | ``PortInterfaceMapping`` | aggr | naming |

## `ApplicationCompositeDataType`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Datatype::Datatypes`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Datatype/Datatypes.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `ApplicationRecordDataType`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 261
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Datatype::Datatypes`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Datatype/Datatypes.py`

No deviations — Table 5.12's sole Attribute row `element (ordered)` (`ApplicationRecordElement`, `*`, `aggr`) is modeled as the dedicated typed list field `elements` (Rule 0001.5 verbatim base name, pluralized per Rule 0001.4) with `createApplicationRecordElement` / `getElements` (Rule 0001.6 create shape for a `Referrable` child, mutator first per Rule 0001.11) and full reader (`readApplicationRecordDataTypeElements`) + writer (`writeApplicationRecordDataTypeElements`) coverage on the `ELEMENTS/APPLICATION-RECORD-ELEMENT` wrapper. Resolved 2026-10-10 — the former `missing` row was the deviation recorded by Group2.md:387 when the class was skipped rather than renamed.

## `DelegationSwConnector`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Composition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Composition/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `innerPort` | ``PortPrototype`` | iref | missing |

## `VariableInAtomicSwcInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components::InstanceRefs`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `abstractTargetDataElement` | ``VariableDataPrototype`` | ref | missing |
| — *(missing)* | `—` | `base` | ``AtomicSwComponent Type`` | ref | missing |
| — *(missing)* | `—` | `contextPort` | ``PortPrototype`` | ref | missing |

## `InnerPortGroupInCompositionInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components::InstanceRefs`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/InstanceRefs.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `context(ordered)` | ``SwComponent Prototype`` | ref | missing |

## `SymbolProps`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `PPortPrototype`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 3.6
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `providedInterfaceTRef` | `TRefType` | `providedInterface` | ``PortInterface`` | tref | type (PDF PortInterface vs py TRefType) |

## `RPortPrototype`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 3.5
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `mayBeUnconnected` | `Boolean` | `mayBeUnconnected` | ``Boolean`` | attr | — |
| `requiredInterfaceTRef` | `TRefType` | `requiredInterface` | ``PortInterface`` | tref | type (PDF PortInterface vs py TRefType) |

## `PortGroup`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** 203 (R23-11, Table 4.94)
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::Components`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Components/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — | — | — | — | — | No deviations (synced R23-11 Table 4.94) |

## `ArVariableInImplementationDataInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::InstanceRefsUsage`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/InstanceRefsUsage.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `contextDataPrototype(ordered)` | ``AbstractImplementation DataTypeElement`` | ref | missing |

## `VariableInAtomicSWCTypeInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::InstanceRefsUsage`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/InstanceRefsUsage.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `contextDataPrototype(ordered)` | ``ApplicationComposite ElementDataPrototype`` | ref | missing |

## `IncludedModeDeclarationGroupSet`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::ModeDeclarationGroup`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/ModeDeclarationGroup.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `modedeclarationgrouprefs` | `—` | `modeDeclarationGroup` | ``ModeDeclarationGroup`` | ref | type (spec many vs py single) |

## `PortAPIOption`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 7.43
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::PortAPIOptions`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/PortAPIOptions.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `portArgValue(ordered)` | ``PortDefinedArgument Value`` | aggr | missing |

## `InitEvent`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 7.23
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::RTEEvents`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/RTEEvents.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `BackgroundEvent`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 7.17
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::RTEEvents`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/RTEEvents.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `ExternalTriggeringPointIdent`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior::Trigger`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/Trigger.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `RunnableEntityArgument`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `symbol` | `ARLiteral` | `symbol` | ``CIdentifier`` | attr | type (PDF CIdentifier vs py ARLiteral) |

## `AsynchronousServerCallPoint`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 7.38
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `SynchronousServerCallPoint`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SWComponentTemplate::SwcInternalBehavior`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/SwcInternalBehavior/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `calledFromWithinExclusiveAreaRef` | `RefType` | `calledFromWithinExclusiveArea` | ``ExclusiveAreaNesting Order`` | ref | type (PDF ExclusiveAreaNesting Order vs py RefType) |

## `AbstractImplementationDataTypeElement`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.16
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ImplementationDataTypes`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ImplementationDataTypes.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `AbstractImplementationDataType`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.15
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ImplementationDataTypes`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ImplementationDataTypes.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `BswMgrNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CryptoKeyManagementNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CryptoServiceJobNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticControlNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticEventManagerNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 13.14
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DiagnosticRequestFileTransferNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DoIpActivationLineNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DoIpGidNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 13.55
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DoIpGidSynchronizationNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 13.56
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DoIpPowerModeStatusNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 13.58
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `FurtherActionByteNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `IdsMgrCustomTimestampNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `J1939DcmDm19Support`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `J1939RmIncomingRequestServiceNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `J1939RmOutgoingRequestServiceNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 13.71
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `V2xDataManagerNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `V2xFacUserNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `V2xMUserNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `VendorSpecificServiceNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `WarningIndicatorRequestedBitNeeds`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CompositeValueSpecification`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —  | **table:** Table 5.111
- **Package:** `M2::AUTOSARTemplates::CommonStructure::Constants`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/Constants/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CompositeRuleBasedValueArgument`
- **PDF:** `AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::Constants`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/Constants/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `SenderRecArrayTypeMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 235  | **table:** Table 5.28
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::DataMapping`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DataMapping.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `arrayElementMapping` | ``SenderRecArray ElementMapping`` | aggr | missing |
| — *(missing)* | `—` | `senderToSignalTextTableMapping` | ``TextTableMapping`` | aggr | missing |

## `ComManagementMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 282  | **table:** Table 5.46
- **Package:** `M2::AUTOSARTemplates::SystemTemplate`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `comManagementPortGroupIRefs` | `List[RefType]` | `comManagementPortGroup` | `PortGroup` (InstanceRef implemented by `PortGroupInSystemInstanceRef`) | iref | class not yet implemented (`PortGroupInSystemInstanceRef`, Table B.5 image-only render; XSD group line 92195) — placeholder `RefType` per Rule 0001.10; `COM-MANAGEMENT-PORT-GROUP-IREFS` wrapper reader/writer deferred until the child class syncs |

Former rows removed as resolved in-pass: `commanagementportgrouprefs` renamed to `comManagementPortGroupIRefs` (Kind iref → IRefs suffix, Rule 0001.5) and `physicalchannelref` converted to the spec-many list `physicalChannelRefs` with `addPhysicalChannelRef`/`getPhysicalChannelRefs` (Table 5.46 Mult. `*`).

## `ContainedIPduProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 355
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `containedPduTriggering` | ``PduTriggering`` | ref | missing |

## `ModeDrivenTransmissionModeCondition`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 393
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::Timing`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/Timing.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `modedeclarationref` | `—` | `modeDeclaration` | ``ModeDeclaration`` | ref | type (spec many vs py single) |

## `DoIpLogicTesterAddressProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 556
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::DoIp`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DoIp.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `doiptesterroutingactivationref` | `—` | `doIpTesterRoutingActivation` | ``DoIpRoutingActivation`` | ref | type (spec many vs py single) |

## `TlsCryptoServiceMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 559
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::SecureCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/SecureCommunication.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `keyexchangeref` | `—` | `keyExchange` | ``CryptoServicePrimitive`` | ref | type (spec many vs py single) |

## `FirewallRule`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 584
- **Package:** `M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::Firewall::FirewallRule`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AdaptivePlatform/PlatformModuleDeployment/Firewall/FirewallRule.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `bucketSize` | ``PositiveInteger`` | attr | missing |

## `FirewallRuleProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 584  | **table:** Table 6.235
- **Package:** `M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::Firewall::FirewallRuleProps`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AdaptivePlatform/PlatformModuleDeployment/Firewall/FirewallRuleProps.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `action` | ``FirewallActionEnum`` | attr | missing |
| — *(missing)* | `—` | `matchingEgressRule(ordered)` | ``FirewallRule`` | ref | missing |
| — *(missing)* | `—` | `matchingIngressRule(ordered)` | ``FirewallRule`` | ref | missing |

## `NmCluster`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 672
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `communicationClusterRef` | `RefType` | `communicationCluster` | ``CommunicationCluster`` | ref | type (PDF CommunicationCluster vs py RefType) |
| `nmNodes` | `List[NmNode]` | `nmNode` | ``NmNode`` | aggr | naming |

## `FlexrayNmCluster`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 678
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `nmCarWakeUpBitPosition` | ``PositiveInteger`` | attr | missing |
| — *(missing)* | `—` | `nmCarWakeUpFilterEnabled` | ``Boolean`` | attr | missing |
| — *(missing)* | `—` | `nmCarWakeUpFilterNodeId` | ``PositiveInteger`` | attr | missing |
| — *(missing)* | `—` | `nmCarWakeUpRxEnabled` | ``Boolean`` | attr | missing |
| — *(missing)* | `—` | `nmDataCycle` | ``Integer`` | attr | missing |
| — *(missing)* | `—` | `nmMainFunctionPeriod` | ``TimeValue`` | attr | missing |
| — *(missing)* | `—` | `nmRemoteSleepIndicationTime` | ``TimeValue`` | attr | missing |
| — *(missing)* | `—` | `nmRepeatMessageTime` | ``TimeValue`` | attr | missing |
| — *(missing)* | `—` | `nmRepetitionCycle` | ``Integer`` | attr | missing |
| — *(missing)* | `—` | `nmVotingCycle` | ``Integer`` | attr | missing |

## `FlexrayNmEcu`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 679  | **table:** Table 6.308
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `nmHwVoteEnabled` | ``Boolean`` | attr | missing |
| — *(missing)* | `—` | `nmMainFunctionAcrossFrCycle` | ``Boolean`` | attr | missing |

## `FlexrayNmNode`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 679  | **table:** Table 6.310
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `UdpNmEcu`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 688  | **table:** Table 6.316
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `J1939NmCluster`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 691  | **table:** Table 6.319
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `addressClaimEnabled` | ``Boolean`` | attr | missing |
| — *(missing)* | `—` | `usesDynamicAddressing` | ``Boolean`` | attr | missing |

## `IPduMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 840
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Multiplatform`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Multiplatform.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `pduMaxLength` | ``PositiveInteger`` | attr | missing |

## `RtePluginProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 971
- **Package:** `M2::AUTOSARTemplates::CommonStructure::FlatMap`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/FlatMap.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `associatedCrossSwClusterComRtePlugin` | ``EcucContainerValue`` | ref | missing |
| — *(missing)* | `—` | `associatedRtePlugin` | ``EcucContainerValue`` | ref | missing |

## `SenderRecCompositeTypeMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 5.27
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::DataMapping`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DataMapping.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `AbstractDoIpLogicAddressProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.208
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::DoIp`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DoIp.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DoIpLogicTargetAddressProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.209
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::DoIp`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DoIp.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `ECUMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::ECUResourceMapping`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/ECUResourceMapping.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `commControllerMappings` | `List[CommunicationControllerMapping]` | `commControllerMapping` | ``Communication ControllerMapping`` | aggr | naming |
| `ecuRef` | `RefType` | `ecu` | ``HwElement`` | ref | type (PDF HwElement vs py RefType) |
| `ecuInstanceRef` | `RefType` | `ecuInstance` | ``EcuInstance`` | ref | type (PDF EcuInstance vs py RefType) |
| `hwPortMappings` | `List[HwPortMapping]` | `hwPortMapping` | ``HwPortMapping`` | aggr | naming |

## `VariableDataPrototypeInSystemInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::InstanceRefs`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/InstanceRefs.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `contextComponent(ordered)` | ``SwComponent Prototype`` | ref | missing |

## `ComponentInSystemInstanceRef`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::InstanceRefs`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/InstanceRefs.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `contextComponent(ordered)` | ``SwComponent Prototype`` | ref | missing |

## `NmClusterCoupling`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `J1939NmEcu`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `NmConfig`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.298
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `nmCluster` | ``NmCluster`` | aggr | missing |
| — *(missing)* | `—` | `nmClusterCoupling` | ``NmClusterCoupling`` | aggr | missing |
| — *(missing)* | `—` | `nmIfEcu` | ``NmEcu`` | aggr | missing |

## `CryptoServiceMapping`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::SecureCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/SecureCommunication.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DoIpTpConfig`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.205
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::TransportProtocols`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/TransportProtocols.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `doIpLogicAddress` | ``DoIpLogicAddress`` | aggr | missing |

## `J1939SharedAddressCluster`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 694  | **table:** Table 6.324
- **Package:** `M2::AUTOSARTemplates::SystemTemplate`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/__init__.py`

No deviations — synced to AUTOSAR_CP_TPS_SystemTemplate Table 6.324 (p.694, R23-11): the single attribute `participatingJ1939Cluster` (`*`, ref) has the dedicated typed list field `participatingJ1939ClusterRefs: List[RefType]` with accessor pair and full reader/writer coverage (`PARTICIPATING-J-1939-CLUSTER-REFS` wrapper + VARIATION-POINT per XSD group order); the former `participatingj1939clusterrefs` `type (spec many vs py single)` row is stale and removed — the field is a list.

## `PduMappingDefaultValue`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 841  | **table:** Table 8.5
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Multiplatform`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Multiplatform.py`

No deviations — the single Table 8.5 attribute `defaultValueElement` (DefaultValueElement, Mult `*`, Kind `aggr`) is covered by the dedicated typed list field `defaultValueElements: List[DefaultValueElement]` with `getDefaultValueElements`/`addDefaultValueElement` (plural accessors per the singular spec-`*` name rule) and full reader/writer coverage (`DEFAULT-VALUE-ELEMENTS` wrapper + `DEFAULT-VALUE-ELEMENT` items per XSD order); the former `missing` row is resolved as stale in the 2026-09 DefaultValueElement sync (the member type is now itself spec-synced, Table 8.6 p.841).

## `StaticPart`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 410  | **table:** Table 6.73
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py`

No deviations — the single Table 6.73 attribute `iPdu` (ISignalIPdu, Mult `0..1`, Kind `ref`) modeled as `iPduRef: Optional[RefType]` with `getIPduRef`/`setIPduRef` per the Kind `ref`→`Ref` suffix (the PDF Type column names the ref *target* — for a `ref` attribute the model type is `RefType`; the target type constrains the DEST enum only); most-derived base MultiplexedPart + VariationPointCapable mixin (VP-capable per the STATIC-PART XSD group); full reader/writer coverage via `readStaticPart`/`writeStaticPart` incl. VARIATION-POINT; former `type (PDF ISignalIPdu vs py RefType)` row resolved as stale in the 2026-09 sync.

## `DynamicPartAlternative`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 411  | **table:** Table 6.75
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py`

No deviations — the three Table 6.75 attributes modeled in displayed order: `initialDynamicPart` (Boolean, Mult `0..1`, Kind `attr`) as `initialDynamicPart: Optional[Boolean]`, `iPdu` (ISignalIPdu, Mult `0..1`, Kind `ref`) as `iPduRef: Optional[RefType]` with `getIPduRef`/`setIPduRef` per the Kind `ref`→`Ref` suffix (the PDF Type column names the ref *target* — for a `ref` attribute the model type is `RefType`; the target type constrains the DEST enum only), `selectorFieldCode` (Integer, Mult `0..1`, Kind `attr`) as `selectorFieldCode: Optional[Integer]`; base `ARObject` per the Base row; full reader/writer coverage via `readDynamicPartAlternative`/`writeDynamicPartAlternative` in XSD group order I-PDU-REF → INITIAL-DYNAMIC-PART → SELECTOR-FIELD-CODE with spec-typed helpers; former `type (PDF ISignalIPdu vs py RefType)` row resolved as stale in the 2026-09 sync.

## `GeneralPurposePdu`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 344  | **table:** Table 6.25
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py`

No deviations — the Table 6.25 attribute column is `-` (zero own attributes; XSD group `GENERAL-PURPOSE-PDU` `<xsd:sequence/>` empty); concrete class on the most-derived base `Pdu` per the Base row (the chain has NO `IPdu` — unlike sibling NPdu/DcmIPdu/GeneralPurposeIPdu); full reader/writer coverage via the pre-existing 5-place dispatch (`ARPackage.createGeneralPurposePdu` factory + parser `GENERAL-PURPOSE-PDU` branch + `readGeneralPurposePdu`/`writeGeneralPurposePdu` delegating to `readPdu`/`writePdu` for the inherited HAS-DYNAMIC-LENGTH/LENGTH elements); former `missing` row built on the table's `-` placeholder resolved as stale in the 2026-09 sync.

## `GeneralPurposeIPdu`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 345  | **table:** Table 6.26
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py`

No deviations — the Table 6.26 attribute column is `-` (zero own attributes; XSD group `GENERAL-PURPOSE-I-PDU` `<xsd:sequence/>` empty); concrete class on the most-derived base `IPdu` per the Base row (the chain INCLUDES `IPdu` — unlike sibling GeneralPurposePdu, DcmIPdu/NPdu precedent); full reader/writer coverage via the pre-existing 5-place dispatch (`ARPackage.createGeneralPurposeIPdu` factory + parser `GENERAL-PURPOSE-I-PDU` branch + `readGeneralPurposeIPdu`/`writeGeneralPurposeIPdu` delegating to `readIPdu`/`writeIPdu` for the inherited I-PDU group elements); former `missing` row built on the table's `-` placeholder resolved as stale in the 2026-09 sync.

## `CommunicationCycle`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 424  | **table:** Table 6.83
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreTopology.py`

No deviations — the Table 6.83 attribute column is `-` (zero own attributes; abstract Class, XSD has no complexType named `COMMUNICATION-CYCLE` — only group line 20494 `<xsd:sequence/>` empty); abstract base on `ARObject` per the Base row (concrete, instantiable only via subclasses `CycleCounter` Table 6.84 / `CycleRepetition` Table 6.85, both synced this pass); full reader/writer coverage via the polymorphic dispatch (`readCommunicationCycle`/`writeCommunicationCycle` called by both subtype helpers; CYCLE-COUNTER + CYCLE-REPETITION elif branches in all four aggregator dispatch helpers `readFlexrayAbsolutelyScheduledTimingCommunicationCycle` / `readTtcanAbsolutelyScheduledTimingCommunicationCycle` / writer counterparts, tested at dispatch level); former `missing` row built on the table's `-` placeholder resolved as stale in the 2026-09 sync.

## `FramePort`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 304  | **table:** Table 6.2
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreCommunication/__init__.py`

No deviations — the Table 6.2 attribute column is `-` (zero own attributes; concrete Class, XSD complexType `FRAME-PORT` `abstract="false"`, AUTOSAR_00052.xsd line 63127, group line 63118 `<xsd:sequence/>` empty); most-derived base `CommConnectorPort` (Table 6.1) per the Base row — the inherited `communicationDirection` attribute and its reader/writer coverage live on the stamped base; full reader/writer coverage via the polymorphic dispatch (`readFramePort`/`writeFramePort` + FRAME-PORT elif branches in `readCommunicationConnectorEcuCommPortInstances`/`writeCommunicationConnectorEcuCommPortInstances` + `createFramePort` factory, tested at dispatch level); former `missing` row built on the table's `-` placeholder resolved as stale in the 2026-09 sync (it also cited Table 6.3 — IPduPort's table — and a `CoreCommunication.py` path; both corrected here).

## `AbstractEthernetFrame`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.229
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetFrame`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetFrame.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `GenericEthernetFrame`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.231
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetFrame`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetFrame.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CouplingPortStructuralElement`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `CouplingPortScheduler`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 3.65
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `predecessorRefs` | `List[RefType]` | `predecessor(ordered)` | ``CouplingPortStructural Element`` | ref | naming |

## `VlanMembership`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `vlanRef` | `RefType` | `vlan` | ``EthernetPhysical Channel`` | ref | type (PDF EthernetPhysical Channel vs py RefType) |

## `NetworkEndpointAddress`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`
- **Note:** the earlier `Package: …::Fibex4Ethernet::NetworkEndpoint` / `Source: …/NetworkEndpoint.py` rows were stale — no such package exists in the R23-11 corpus and no such module exists in `src`; Table 6.135 puts the class in `EthernetTopology`.

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `TimeSyncClientConfiguration`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.146
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/EthernetTopology.py`
- **Note:** the earlier `Package: …::Fibex4Ethernet::NetworkEndpoint` / `Source: …/NetworkEndpoint.py` rows were stale — no such package exists in the R23-11 corpus and no such module exists in `src`; Table 6.146 puts the class in `EthernetTopology`.

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `orderedMaster(ordered)` | ``OrderedMaster`` | aggr | missing |

## `TransportProtocolConfiguration`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::ServiceInstances`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/ServiceInstances.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `TcpUdpConfig`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.128
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::ServiceInstances`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Ethernet/ServiceInstances.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `FlexrayFrame`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 6.80
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Flexray::FlexrayCommunication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/Fibex4Flexray/FlexrayCommunication.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `DataTransformationSet`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —  | **table:** Table 7.2
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Transformer`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Transformer/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `dataTransformation` | ``DataTransformation`` | aggr | missing |
| — *(missing)* | `—` | `transformationTechnology` | ``Transformation Technology`` | aggr | missing |

## `TransformationISignalProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 772  | **table:** Table 7.8
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::Transformer`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Transformer/__init__.py`

- **Note:** Rule 0001.10 placeholder resolved — `dataPrototypeTransformationProps` is now a dedicated typed `List[DataPrototypeTransformationProps]` with `get/set/addDataPrototypeTransformationProps` and full reader/writer coverage (member class synced separately); `# Spec verified` stamp pending re-sync.

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `dataPrototypeTransformationProps` | `List[DataPrototypeTransformationProps]` | `dataPrototypeTransformationProps` | ``DataPrototypeTransformationProps`` | aggr | — |

## `Collection`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ElementCollection`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ElementCollection.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `collectedInstance` | ``AtpFeature`` | iref | missing |
| `elementrefs` | `—` | `element` | ``Identifiable`` | ref | type (spec many vs py single) |
| `sourceelementrefs` | `—` | `sourceElement` | ``Identifiable`` | ref | type (spec many vs py single) |
| — *(missing)* | `—` | `sourceInstance` | ``AtpFeature`` | iref | missing |

## `PortPrototypeBlueprint`
- **PDF:** `AUTOSAR_CP_TPS_TimingExtensions.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::StandardizationTemplate::BlueprintDedicated::PortPrototypeBlueprint`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/StandardizationTemplate/BlueprintDedicated/PortPrototypeBlueprint.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `initValue` | ``PortPrototypeBlueprint InitValue`` | aggr | missing |
| — *(missing)* | `—` | `providedComSpec` | ``PPortComSpec`` | aggr | missing |
| — *(missing)* | `—` | `requiredComSpec` | ``RPortComSpec`` | aggr | missing |

## `ApplicationDeferredDataType`
- **PDF:** `AUTOSAR_FO_TPS_AbstractPlatformSpecification.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::AbstractPlatform::ApplicationDeferredDataType`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AbstractPlatform/ApplicationDeferredDataType.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `MsrQueryChapter`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 343
- **Package:** `M2::MSR::Documentation::Chapters`
- **Source:** `src/armodel/models/M2/MSR/Documentation/Chapters.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `msrQueryResultChapter` | ``MsrQueryResult Chapter`` | aggr | missing |

## `MsrQueryTopic1`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 343  | **table:** Table 9.84
- **Package:** `M2::MSR::Documentation::Chapters`
- **Source:** `src/armodel/models/M2/MSR/Documentation/Chapters.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `msrQueryResultTopic1` | ``MsrQueryResultTopic1`` | aggr | missing |

## `BlueprintMappingSet`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 48
- **Package:** `M2::AUTOSARTemplates::CommonStructure::StandardizationTemplate::BlueprintMapping::BlueprintMappingSet`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/StandardizationTemplate/BlueprintMapping/BlueprintMappingSet.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `blueprintMap` | ``AtpBlueprintMapping`` | aggr | missing |

## `MultiLanguageParagraph`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 290
- **Package:** `M2::MSR::Documentation::TextModel::MultilanguageData`
- **Source:** `src/armodel/models/M2/MSR/Documentation/TextModel/MultilanguageData.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `helpEntry` | ``String`` | attr | missing |

## `Map`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 305
- **Package:** `M2::MSR::Documentation::BlockElements::Figure`
- **Source:** `src/armodel/models/M2/MSR/Documentation/BlockElements/Figure.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `area` | ``Area`` | aggr | missing |
| — *(missing)* | `—` | `class` | ``String`` | attr | missing |
| — *(missing)* | `—` | `name` | ``NameToken`` | attr | missing |
| — *(missing)* | `—` | `onclick` | ``String`` | attr | missing |
| — *(missing)* | `—` | `ondblclick` | ``String`` | attr | missing |

## `MlFigure`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 307  | **table:** Table 9.24
- **Package:** `M2::MSR::Documentation::BlockElements::Figure`
- **Source:** `src/armodel/models/M2/MSR/Documentation/BlockElements/Figure.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `frame` | ``FrameEnum`` | attr | missing |
| `lGraphics` | `List[LGraphic]` | `lGraphic` | ``LGraphic`` | aggr | naming |

## `DocumentViewSelectable`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 340  | **table:** Table 9.78
- **Package:** `M2::MSR::Documentation::TextModel::BlockElements::PaginationAndView`
- **Source:** `src/armodel/models/M2/MSR/Documentation/TextModel/BlockElements/PaginationAndView.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `si` | ``NameTokens`` | attr | missing |
| — *(missing)* | `—` | `view` | ``ViewTokens`` | attr | missing |

## `MsrQueryP1`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —  | **table:** Table 9.82
- **Package:** `M2::MSR::Documentation::TextModel::MsrQuery`
- **Source:** `src/armodel/models/M2/MSR/Documentation/TextModel/MsrQuery.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `msrQueryProps` | ``MsrQueryProps`` | aggr | missing |
| — *(missing)* | `—` | `msrQueryResultP1` | ``TopicContent`` | aggr | missing |

## `AtpBlueprintable`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::GenericStructure::AbstractStructure`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/AbstractStructure.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `AtpType`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::GenericStructure::AbstractStructure`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/AbstractStructure.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `AtpPrototype`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —  | **table:** Table 5.4
- **Package:** `M2::AUTOSARTemplates::GenericStructure::AbstractStructure`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/AbstractStructure.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `atpType` | ``AtpType`` | ref | missing |

## `AtpStructureElement`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —  | **table:** Table 5.6
- **Package:** `M2::AUTOSARTemplates::GenericStructure::AbstractStructure`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/AbstractStructure.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `AtpDefinition`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::GenericStructure::RolesAndRights::AtpDefinition`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/RolesAndRights/AtpDefinition.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `ARObject`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** 192
- **Package:** `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ArObject`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ArObject.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `checksum` | `Optional[String]` | `checksum` | `String` | attr | resolved (2026-08-30 sync: accessors + S attribute read/write added) |
| `timestamp` | `Optional[DateTime]` | `timestamp` | `DateTime` | attr | resolved (2026-08-30 sync: accessors + T attribute typed conversion added) |

- **Note:** `parent` and `getTagName` are py-armodel internal infrastructure members with no
  AUTOSAR meta-class counterpart (structural link / parser helper), kept as-is per the same
  decision as `CollectableElement`. `checksum`/`timestamp` round-trip as the XSD global
  attributes `S`/`T` (AUTOSAR_00052.xsd lines 4901/4907).
- **uuid ownership (resolved 2026-08-31):** `uuid` is spec'd on `Identifiable`
  (AUTOSAR_FO_TPS_GenericStructureTemplate Table 4.4) and the XSD defines it inside the
  `IDENTIFIABLE` attributeGroup (AUTOSAR_00052.xsd l.67791-67803), not in `AR-OBJECT`
  (l.4900-4913). The uuid move has **landed**: the field and its accessors now live on
  `Identifiable`, the parser reads it inside `readIdentifiable` (together with the
  UUID-manager registration), and the writer emits it in `writeIdentifiable`. This
  ARObject section no longer carries a `uuid` deviation row.
- **ARType heritage (user decision 2026-08-31):** per TPS_GST_00091 all AUTOSAR
  meta-classes — including the PrimitiveTypes "Primitive" rows — inherit from ARObject,
  so primitives are ARObjects but not Identifiables (S/T yes, UUID no). py-armodel keeps
  `ARType(ABC)` as a deliberate lightweight value-object hierarchy (plain-string
  `timestamp`, no parent/checksum machinery); it does **not** derive from ARObject.
  Consequence: the parser/writer have dedicated `readARType` /
  `writeARType` (T only, no uuid) alongside `readARObjectAttributes` /
  `writeARObjectAttributes` (S/T). User decision: keep this split, do not unify.

## `CollectableElement`
- **PDF:** — *(no spec counterpart)*
- **Package:** `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/Identifiable.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — | — | — | — | — | internal helper class (no AUTOSAR meta-class) |

- **Note:** `CollectableElement` is a py-armodel internal abstract base that provides collection/lookup management (`elements`, `element_mappings`, `getElement`/`addElement`/`removeElement`/`getTotalElement`/`IsElementExists`) for classes such as `Identifiable` and `ARElement`. It does not correspond to any AUTOSAR meta-class and is deliberately kept as-is (per 2026-08-20 decision; NO `# Spec verified` stamp).

## `FileInfoComment`
- **PDF:** `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::AutosarTopLevelStructure`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/__init__.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `sdgs` | `List[Sdg]` | `sdg` | ``Sdg`` | aggr | naming |

## `CryptoKeySlot`
- **PDF:** `AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf`  | **page:** 57
- **Package:** `M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::CryptoDeployment::CryptoKeySlot`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AdaptivePlatform/PlatformModuleDeployment/CryptoDeployment/CryptoKeySlot.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `allocateShadowCopy` | ``Boolean`` | attr | missing |
| — *(missing)* | `—` | `cryptoAlgId` | ``String`` | attr | missing |

## `IdsPlatformInstantiation`
- **PDF:** `AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf`  | **page:** 63
- **Package:** `M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::IntrusionDetectionSystem::IdsPlatformInstantiation`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AdaptivePlatform/PlatformModuleDeployment/IntrusionDetectionSystem/IdsPlatformInstantiation.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `networkInterface` | ``PlatformModule EthernetEndpoint Configuration`` | ref | missing |
| — *(missing)* | `—` | `timeBase` | ``TimeBaseResource`` | ref | missing |

## `IdsmModuleInstantiation`
- **PDF:** `AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf`  | **page:** 63
- **Package:** `M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::IntrusionDetectionSystem::IdsmModuleInstantiation`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AdaptivePlatform/PlatformModuleDeployment/IntrusionDetectionSystem/IdsmModuleInstantiation.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `-` | ``-`` | - | missing |

## `PlatformModuleEthernetEndpointConfiguration`
- **PDF:** `AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf`  | **page:** 65
- **Package:** `M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::AdaptiveModule::PlatformModuleEthernetEndpointConfiguration`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/AdaptivePlatform/PlatformModuleDeployment/AdaptiveModule/PlatformModuleEthernetEndpointConfiguration.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `communicationConnector` | ``EthernetCommunication Connector`` | ref | missing |
| — *(missing)* | `—` | `ipv4MulticastIpAddress` | ``Ip4AddressString`` | attr | missing |
| — *(missing)* | `—` | `ipv6MulticastIpAddress` | ``Ip6AddressString`` | attr | missing |

## `AtpBlueprintMapping`
- **PDF:** `AUTOSAR_FO_TPS_StandardizationTemplate.pdf`  | **Table C.13, page:** 162 (R23-11)
- **Package:** `M2::AUTOSARTemplates::CommonStructure::StandardizationTemplate::AbstractBlueprintStructure`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/StandardizationTemplate/AbstractBlueprintStructure/__init__.py`
- **Status:** `# Spec verified: R23-11` (abstract shell: Base = ARObject, no own serialized attributes). The PDF C.13 `atpBlueprint`/`atpBlueprintedElement` refs are `<<atpDerived>>` (skipped in XSD `ATP-BLUEPRINT-MAPPING`); they are realized on concrete subclasses (`BlueprintMapping.blueprint`/`derivedObject` per XSD `BLUEPRINT-MAPPING` group) and are NOT a deviation on this abstract base.

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(n/a)* | `—` | `atpBlueprint` | ``AtpBlueprint`` | ref | atpDerived (skipped) — not serialized on abstract base |
| — *(n/a)* | `—` | `atpBlueprintedElement` | ``AtpBlueprintable`` | ref | atpDerived (skipped) — not serialized on abstract base |

## `KeywordSet`
- **PDF:** `AUTOSAR_FO_TPS_StandardizationTemplate.pdf`  | **page:** —
- **Package:** `M2::AUTOSARTemplates::CommonStructure::StandardizationTemplate::Keyword`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/StandardizationTemplate/Keyword.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| — *(missing)* | `—` | `keyword` | ``Keyword`` | aggr | missing |

## Appendix: classes without a spec attribute table

- `TopicContent` (`M2::MSR::Documentation::Chapters`)
- `TopicContentOrMsrQuery` (`M2::MSR::Documentation::Chapters`)
- `GraphicFitEnum` (`M2::MSR::Documentation::BlockElements::Figure`)
- `LOverviewParagraph` (`M2::MSR::Documentation::TextModel::LanguageDataModel`)
- `LParagraph` (`M2::MSR::Documentation::TextModel::LanguageDataModel`)
- `ListEnum` (`M2::MSR::Documentation::TextModel::BlockElements::ListElements`)
- `SingleLanguageUnitNames` (`M2::MSR::AsamHdo::Units`)
- `SwValues` (`M2::MSR::CalibrationData::CalibrationValue`)
- `ValueList` (`M2::MSR::DataDictionary::DataDefProperties`)
- `AxisIndexType` (`M2::MSR::DataDictionary::RecordLayout`)
- `SwRecordLayoutGroupContent` (`M2::MSR::DataDictionary::RecordLayout`)
- `EcucScopeEnum` (`M2::AUTOSARTemplates::ECUCParameterDefTemplate`)
- `EcucDestinationUriDefRefType` (`M2::AUTOSARTemplates::ECUCParameterDefTemplate`)
- `EcucConfigurationClassEnum` (`M2::AUTOSARTemplates::ECUCParameterDefTemplate`)
- `EcucSymbolicNameReferenceDef` (`M2::AUTOSARTemplates::ECUCParameterDefTemplate`)
- `EcucLinkerSymbolDef` (`M2::AUTOSARTemplates::ECUCParameterDefTemplate`)
- `PduToFrameMapping` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreCommunication`)
- `CycleRepetitionType` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `FlexrayChannelName` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `CommunicationCluster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `AbstractCanCluster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `CanCluster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `LinCluster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Lin::LinTopology`)
- `CommunicationController` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `PncGatewayTypeEnum` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `CommunicationDirectionType` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `IPduSignalProcessingEnum` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::FibexCore::CoreTopology`)
- `SocketConnectionIpduIdentifier` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetCommunication`)
- `SocketConnectionBundle` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetCommunication`)
- `EthernetCluster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`)
- `EthernetCommunicationController` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`)
- `SdClientConfig` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::EthernetTopology`)
- `SdServerConfig` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Ethernet::ServiceInstances`)
- `AbstractCanCommunicationController` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Can::CanTopology`)
- `CanCommunicationController` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Can::CanTopology`)
- `FlexrayCommunicationController` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Flexray::FlexrayTopology`)
- `FlexrayCluster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Flexray::FlexrayTopology`)
- `ResumePosition` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Lin::LinCommunication`)
- `LinCommunicationController` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Lin::LinTopology`)
- `LinMaster` (`M2::AUTOSARTemplates::SystemTemplate::Fibex::Fibex4Lin::LinTopology`)
- `DataTransformationKindEnum` (`M2::AUTOSARTemplates::SystemTemplate::Transformer`)
- `DataIdModeEnum` (`M2::AUTOSARTemplates::SystemTemplate::Transformer`)
- `EndToEndProfileBehaviorEnum` (`M2::AUTOSARTemplates::SystemTemplate::Transformer`)
- `TransformationISignalProps` (`M2::AUTOSARTemplates::SystemTemplate::Transformer`)
- `HandleInvalidEnum` (`M2::AUTOSARTemplates::SWComponentTemplate::Communication`)
- `NumericalValueVariationPoint` (`M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints`)
- `AutoCollectEnum` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Enumerations`)
- `BindingTimeEnum` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Enumerations`)
- `XmlSpaceEnum` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Enumerations`)
- `ARType` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `ARNumerical` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `Float` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `TimeValue` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `ARLiteral` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `AREnum` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `AlignmentType` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `CseCodeType` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `ReferrableSubtypesEnum` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `NameToken` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `PositiveInteger` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `PositiveUnlimitedInteger` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `Integer` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `UnlimitedInteger` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `Boolean` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `CIdentifier` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `RevisionLabelString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `Limit` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `RefType` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `TRefType` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `DiagRequirementIdString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `Ip4AddressString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `Ip6AddressString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `MacAddressString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `CategoryString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `DateTime` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `VerbatimString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `VerbatimStringPlain` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `RegularExpression` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `SymbolString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `McdIdentifier` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `StrongRevisionLabelString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `UriString` (`M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`)
- `BswEntryKindEnum` (`M2::AUTOSARTemplates::BswModuleTemplate::BswInterfaces`)
- `BswCallType` (`M2::AUTOSARTemplates::BswModuleTemplate::BswInterfaces`)
- `BswExecutionContext` (`M2::AUTOSARTemplates::BswModuleTemplate::BswInterfaces`)
- `SwServiceImplPolicyEnum` (`M2::AUTOSARTemplates::BswModuleTemplate::BswInterfaces`)
- `BswEntryRelationshipEnum` (`M2::AUTOSARTemplates::BswModuleTemplate::BswInterfaces`)
- `BswInterruptCategory` (`M2::AUTOSARTemplates::BswModuleTemplate::BswBehavior`)
- `AbstractAUTOSAR` (`M2::AUTOSARTemplates::AutosarTopLevelStructure`)
- `AUTOSARDoc` (`M2::AUTOSARTemplates::AutosarTopLevelStructure`)
- `CryptoKeySlotContent` (`M2::AUTOSARTemplates::AdaptivePlatform::PlatformModuleDeployment::CryptoDeployment::CryptoKeySlotContent`)
- `DataFilterTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::Filter`)
- `DependencyUsageEnum` (`M2::AUTOSARTemplates::CommonStructure::Implementation`)
- `ProgramminglanguageEnum` (`M2::AUTOSARTemplates::CommonStructure::Implementation`)
- `ArrayImplPolicyEnum` (`M2::AUTOSARTemplates::CommonStructure::ImplementationDataTypes`)
- `ArraySizeSemanticsEnum` (`M2::AUTOSARTemplates::CommonStructure::ImplementationDataTypes`)
- `ReentrancyLevelEnum` (`M2::AUTOSARTemplates::CommonStructure::InternalBehavior`)
- `ApiPrincipleEnum` (`M2::AUTOSARTemplates::CommonStructure::InternalBehavior`)
- `ModeActivationKind` (`M2::AUTOSARTemplates::CommonStructure::ModeDeclaration`)
- `ModeErrorReactionPolicyEnum` (`M2::AUTOSARTemplates::CommonStructure::ModeDeclaration`)
- `RamBlockStatusControlEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `NvBlockNeedsReliabilityEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `NvBlockNeedsWritingPriorityEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `ServiceDiagnosticRelevanceEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticAudienceEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticServiceRequestCallbackTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticRoutineTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticValueAccessEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticProcessingStyleEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DtcKindEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticClearDtcNotificationEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DtcFormatTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `DiagnosticDenominatorConditionEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `ObdRatioConnectionKindEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `PossibleErrorReaction` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `VerificationStatusIndicationModeEnum` (`M2::AUTOSARTemplates::CommonStructure::ServiceNeeds`)
- `RteEventInEcuInstanceRef` (`M2::AUTOSARTemplates::CommonStructure::MeasurementCalibrationSupport`)
- `VariableAccessInEcuInstanceRef` (`M2::AUTOSARTemplates::CommonStructure::MeasurementCalibrationSupport`)
- `TimingConditionFormula` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingCondition::TimingConditionFormula`)
- `ExecutionOrderConstraintTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingConstraint::ExecutionOrderConstraint`)
- `LetDataExchangeParadigmEnum` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingConstraint::ExecutionOrderConstraint`)
- `ExecutionTimeTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingConstraint::ExecutionTimeConstraint`)
- `LatencyConstraintTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingConstraint::LatencyTimingConstraint`)
- `SynchronizationTypeEnum` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingConstraint::SynchronizationTiming`)
- `EventOccurrenceKindEnum` (`M2::AUTOSARTemplates::CommonStructure::Timing::TimingConstraint::SynchronizationTiming`)
- `HwPinGroupContent` (`M2::AUTOSARTemplates::EcuResourceTemplate`)

## Appendix: Rule 0007 — package location & file shape deviations

Remediated 2026-08-30 (see `docs/plan/2026-08-30-rule-0007-package-location-remediation.md`).

### Status

- **A. Module does not match the spec `Package` row** — RESOLVED for 102 of 104
  classes. Remaining accepted deviation: `PortPrototypeBlueprint` /
  `PortPrototypeBlueprintInitValue` live in `…::BlueprintDedicated::PortPrototypeBlueprint`
  (corrected spelling); the spec package is spelled `PortProtoypeBlueprint` (spec typo).
- **B. Case-only package/module mismatch** — RESOLVED (`SystemTemplate/DoIP.py`).
- **C. Leaf packages hosting classes in `__init__.py`** — OPEN (candidates only;
  judgement calls deferred to a follow-up plan).
- **D. `X/` beside `X.py`** — RESOLVED earlier (commit 86764353); verified gone.
- **E. Top-level export chain** — RESOLVED: the 26 synced classes are importable as
  `armodel.<ClassName>` and dropped from `INTENTIONALLY_UNEXPORTED_MODULES`;
  3 stale `BswEntryRelationship*` entries removed from `KNOWN_NAME_COLLISION_CLASSES`.
  Remaining real export gap: `ModeInBswModuleDescriptionInstanceRef` (depends on C).


## `NmEcu`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 674
- **Package:** `M2::AUTOSARTemplates::SystemTemplate::NetworkManagement`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/NetworkManagement.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `nmCoordinator` | `Optional[ARObject]` | `nmCoordinator` | `NmCoordinator` | aggr | placeholder — aggregated child class `NmCoordinator` (Table 6.302) not yet implemented; reader/writer coverage deferred (Rule 0001.10 / 0001.7) |
| XSD `BUS-SPECIFIC-NM-ECU` group | — | — | — | — | not modeled — XSD-only (AUTOSAR_00052.xsd group NM-ECU), absent from R23-11 Table 6.300; PDF is authoritative (Rule 0015) |


## `DiagnosticSecurityAccessClass`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 96
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::SecurityAccess`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/DiagnosticExtract/CommonService.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| XSD `SHARED-TIMER` | — | — | — | — | not modeled — XSD-only (AUTOSAR_00052.xsd group DIAGNOSTIC-SECURITY-ACCESS-CLASS, `mmt.RestrictToStandards="AP"`), absent from R23-11 Table 4.50 (attribute row is "-"); PDF is authoritative (Rule 0015) |


## `DiagnosticAuthentication`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 99
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::Authentication`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ARPackage.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| XSD `AUTHENTICATION-TIMEOUT` | — | — | — | — | not modeled — XSD-only (AUTOSAR_00052.xsd group DIAGNOSTIC-AUTHENTICATION, `atp.Status="removed"`), absent from R23-11 Table 4.51; PDF is authoritative (Rule 0015) |
| — | — | ARPackage.element dispatch | — | — | none — abstract class (Table 4.51 marks it abstract): no create factory, no AR-PACKAGE element dispatch; Rule 0001.7 reusable helpers readDiagnosticAuthentication/writeDiagnosticAuthentication provided for the subclass readers/writers queued in later batches |


## `DiagnosticResponseToEcuResetEnum`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 102  | **table:** Table 4.62
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::EcuReset`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/PrimitiveTypes.py`

No deviations — both Table 4.62 literals modeled in displayed order (`RESPOND_AFTER_RESET = "respondAfterReset"` atp.EnumerationLiteralIndex=0, `RESPOND_BEFORE_RESET = "respondBeforeReset"` atp.EnumerationLiteralIndex=1); class Note verbatim in the docstring, literal Notes as inline comments; instantiable via the AREnum literal tuple. Standalone enum — Steps 5/6 N/A (no own XML element); the XML token map `DIAGNOSTIC_RESPONSE_TO_ECU_RESET_XML_MAP` (respondAfterReset→RESPOND-AFTER-RESET, respondBeforeReset→RESPOND-BEFORE-RESET, AR:DIAGNOSTIC-RESPONSE-TO-ECU-RESET-ENUM--SIMPLE) was already pre-registered in the parser and writer map blocks by the consuming class DiagnosticEcuResetClass.respondToReset (092a0c7cf) — verified, not duplicated; this sync extended the consumer's tests (RESPOND-TO-RESET field-value reads, token emission, full round-trip) instead.

## `DiagnosticComControlSpecificChannel`
- **PDF:** `AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf`  | **page:** 109  | **table:** Table 4.65
- **Package:** `M2::AUTOSARTemplates::DiagnosticExtract::Dcm::DiagnosticService::CommunicationControl`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/ArObject.py`

No deviations — the three Table 4.65 attributes in displayed order (`specificChannel` CommunicationCluster 0..1 ref → `Optional[RefType]`, `specificPhysicalChannel` EthernetPhysicalChannel 0..1 ref → `Optional[RefType]`, `subnetNumber` PositiveInteger 0..1 attr) modeled as PEP 526 fields + get/set pairs (None no-op, chaining); Base most-derived = `ARObject` (stub base already correct, kept — no-arg ctor); class Note verbatim in the docstring; attribute docstrings verbatim from the XSD group DIAGNOSTIC-COM-CONTROL-SPECIFIC-CHANNEL (AUTOSAR_00052.xsd l.32704) per family idiom (markdown attribute table carries no Note column); wire: SPECIFIC-CHANNEL-REF / SPECIFIC-PHYSICAL-CHANNEL-REF via getChildElementOptionalRefType/setChildElementOptionalRefType (DEST COMMUNICATION-CLUSTER / ETHERNET-PHYSICAL-CHANNEL), SUBNET-NUMBER via PositiveInteger helpers; not VP-capable (no VARIATION-POINT in the XSD group); aggregator `DiagnosticComControlClass.specificChannel` (Table 4.66) not modeled yet — reusable read/writeDiagnosticComControlSpecificChannel helpers verified directly (Rule 0001.7), the aggregator dispatches them when synced (no ARPackage dispatch: the class is not an ARPackage element).


## `SignalServiceTranslationElementProps`
- **PDF:** `AUTOSAR_CP_TPS_SystemTemplate.pdf`  | **page:** 735
- **Package:** `M2::AUTOSARTemplates::CommonStructure::SignalServiceTranslation`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/SignalServiceTranslation.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `element` | `Optional[DataPrototypeReference]` | `element` | ``DataPrototypeReference`` | aggr | — (typed to the spec Type column; the ELEMENT wire wrapper holds the choice DATA-PROTOTYPE-IN-PORT-INTERFACE-REF / IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-PORT-INTERFACE-REF, both variants round-trip) |
| `filter` | `Optional[DataFilter]` | `filter` | ``DataFilter`` | aggr | — |
| `transmissionTrigger` | `Optional[Boolean]` | `transmissionTrigger` | ``Boolean`` | attr | — |
