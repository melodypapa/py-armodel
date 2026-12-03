# Stamped model class member audit - names and types vs AUTOSAR spec

Date: 2026-12-03  
Scope: every class under `src/armodel/models/M2` carrying `# Spec verified:` or `# XSD verified:` (941 classes).  
Method: for each class, parse its cited `Table N.M` from the matching markdown corpus (R23-11, R4.3.1, R3.2.3), then compare every `Attribute` row (name, kind, multiplicity, type) with the class's `__init__`/`clear` members and getter/setter/adder signatures.

## Summary

- Clean: **773**
- Classes with findings: **56** (core name/type/shape/missing in **31**, accessor gaps in **44**)
- XSD-only classes skipped: 49
- Primitive wrapper tables skipped: 32
- Citation unresolved: 2 + 1
- Warning-only classes: 28

Finding totals: ACCESSOR=108, EXTRA=3, MISSING=6, NAME=21, SHAPE=16, TYPE=8.

> Findings are automated and need a human pass: a few rows are known framework exceptions or PDF-extraction artifacts (noted per class). No source files were modified.

Most likely defects to triage first:

1. `BuildAction.createdDatas/inputDatas/modifiedDatas` - spec bases are already plural (`...Data`).
2. `NvBlockDescriptor.instantiationDataDefPropss` (double-s) and `modeSwitchEventTriggeredActivitys` -> `...Activities`.
3. `BswServiceDependency.assignedEntryRole` list field/accessors are singular.
4. `DataConstr` uses snake_case `data_constr_rule`.
5. `FormulaExpression.atpReferences/atpStringReferences` are `List[Referrable]`; spec is `ref *` -> `List[RefType]`.
6. `SwComponentPrototype.typeTRef` is `RefType`; spec `tref` -> `TRefType`.
7. `SignalServiceTranslationElementProps.element` type differs (`DataPrototypeInPortInterfaceRef` vs `DataPrototypeReference`).
8. `DocumentationBlock` (`figure`/`list`/`p`) and `SdgContents` (`sd`/`sdf`/`sdg`/`sdx`/`sdxf`) model lists where the table says 0..1.
9. Bare `RefType` annotations where spec multiplicity is `0..1`/`1` (Rule 0022): `DiagnosticConnection`, `PostBuildVariantCriterionValue`, `SwSystemconstValue`, `PostBuildVariantCondition`.

## A. Member name / type / shape / missing findings

### BswServiceDependency

- File: `src/armodel/models/M2/AUTOSARTemplates/BswModuleTemplate/BswBehavior.py`
- Spec: R23-11/AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.md Table 12.2
- Note: List field/accessors use the singular `assignedEntryRole`; spec attr is `assignedEntry Role` (aggr *).
- `NAME assignedEntry Role [aggr *]: expected `assignedEntryRoles`, found `assignedEntryRole``

### DtcFormatTypeEnum

- File: `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`
- Spec: R4.3.1/AUTOSAR_TPS_SoftwareComponentTemplate.md Table 13.29
- Note: Model has `UDS`; the R4.3.1 enum table is split across a page image, so this is likely a parser gap, not a defect.
- `EXTRA enum literal `UDS` not in cited table`

### DiagnosticEventNeeds

- File: `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py`
- Spec: R23-11/AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.md Table 12.31; R4.3.1/AUTOSAR_TPS_BSWModuleDescriptionTemplate.md Table 13.32
- Note: `considerPtoStatus` and `dtcKind` are absent from the class (they come from the R4.3.1 legacy table).
- `MISSING considerPt oStatus [attr 0..1 Boolean]: no field `considerPtoStatus``
- `MISSING dtcKind [attr 0..1 DtcKindEnum]: no field `dtcKind``

### SignalServiceTranslationElementProps

- File: `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/SignalServiceTranslation.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.md Table 6.342
- Note: Spec Type is `DataPrototypeReference`; model uses `DataPrototypeInPortInterfaceRef`.
- `TYPE `element`: annotation type `DataPrototypeInPortInterfaceRef` != spec `DataPrototypeReference``

### BuildAction

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/BuildActionManifest.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 10.2
- Note: Spec bases `createdData`/`inputData`/`modifiedData` are already plural (data); model appends `s`.
- `NAME createdData [aggr *]: expected `createdData`, found `createdDatas``
- `NAME inputData [aggr *]: expected `inputData`, found `inputDatas``
- `NAME modifiedData [aggr *]: expected `modifiedData`, found `modifiedDatas``

### FormulaExpression

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/FormulaLanguage.py`
- Spec: R23-11/AUTOSAR_FO_TPS_FeatureModelExchangeFormat.md Table C.4
- Note: Spec kind is `ref *` -> `...Refs` with `List[RefType]`; model uses `...References` typed `Referrable`.
- `NAME atpReference [ref *]: expected `atpReferenceRefs`, found `atpReferences``
- `TYPE `atpReferences`: annotation type `Referrable` != spec `RefType``
- `NAME atpString Reference [ref *]: expected `atpStringReferenceRefs`, found `atpStringReferences``
- `TYPE `atpStringReferences`: annotation type `Referrable` != spec `RefType``

### Referrable

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/Identifiable.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 4.10
- Note: Framework exception: `shortName` is `str`; spec table says `Identifier` / multiplicity 1.
- `SHAPE `shortName`: annotation `str` (Bare) != spec 1 (Optional)`
- `TYPE `shortName`: annotation type `str` != spec `Identifier``

### AbstractEnumerationValueVariationPoint

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/VariantHandling/AttributeValueVariationPoints/__init__.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table E.2
- Note: Spec `enumTable` (attr 0..1); model stores `enumTableRef` (`RefType`).
- `NAME enumTable [attr 0..1]: expected `enumTable`, found `enumTableRef``

### PostBuildVariantCriterionValue

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/VariantHandling/__init__.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 7.26
- Note: Bare `RefType` where spec multiplicity is `1` -> `Optional[RefType]`.
- `SHAPE `variantCriterionRef`: annotation `RefType` (Bare) != spec 1 (Optional)`

### SwSystemconstValue

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/VariantHandling/__init__.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 7.9
- Note: Bare `RefType` where spec multiplicity is `1` -> `Optional[RefType]`.
- `SHAPE `swSystemconstRef`: annotation `RefType` (Bare) != spec 1 (Optional)`

### PostBuildVariantCondition

- File: `src/armodel/models/M2/AUTOSARTemplates/GenericStructure/VariantHandling/__init__.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 7.6
- Note: Bare `RefType` where spec multiplicity is `1` -> `Optional[RefType]`.
- `SHAPE `matchingCriterionRef`: annotation `RefType` (Bare) != spec 1 (Optional)`

### SwComponentPrototype

- File: `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/Composition/__init__.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.md Table 3.11
- Note: Spec kind `tref` -> `TRefType`; model annotates `RefType`.
- `TYPE `typeTRef`: annotation type `RefType` != spec `TRefType``

### NvBlockDescriptor

- File: `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/NvBlockComponent.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.md Table 11.6
- Note: Field is `instantiationDataDefPropss` (double-s); list `modeSwitchEventTriggeredActivitys` should be `...Activities`.
- `MISSING instantiation DataDefProps [aggr * InstantiationDataDefProps]: no field `instantiationDataDefProps``
- `NAME modeSwitch EventTriggered Activity [aggr *]: expected `modeSwitchEventTriggeredActivities`, found `modeSwitchEventTriggeredActivitys``

### NvDataInterface

- File: `src/armodel/models/M2/AUTOSARTemplates/SWComponentTemplate/PortInterface/__init__.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.md Table 11.5
- Note: Spec base `nvData` is already plural; model field is `nvDatas`.
- `NAME nvData [aggr *]: expected `nvData`, found `nvDatas``

### DiagnosticConnection

- File: `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/DiagnosticConnection.py`
- Spec: R23-11/AUTOSAR_CP_TPS_DiagnosticExtractTemplate.md Table 4.17
- Note: Bare `RefType` members where spec multiplicity is `0..1` (Rule 0022 shape).
- `SHAPE `physicalRequestRef`: annotation `RefType` (Bare) != spec 0..1 (Optional)`
- `SHAPE `responseRef`: annotation `RefType` (Bare) != spec 0..1 (Optional)`
- `SHAPE `responseOnEventRef`: annotation `RefType` (Bare) != spec 0..1 (Optional)`

### CommunicationCluster

- File: `src/armodel/models/M2/AUTOSARTemplates/SystemTemplate/Fibex/FibexCore/CoreTopology.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.md Table 3.6
- Note: List field `physicalChannel` is singular; spec attr `physical Channel` (aggr *).
- `NAME physical Channel [aggr *]: expected `physicalChannels`, found `physicalChannel``

### CompuNominatorDenominator

- File: `src/armodel/models/M2/MSR/AsamHdo/ComputationMethod.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.md Table 5.75
- Note: List field `v`; spec `v (ordered)` (attr *) -> `vs` (rule: plural field name).
- `NAME v (ordered) [attr *]: expected `vs`, found `v``

### DataConstr

- File: `src/armodel/models/M2/MSR/AsamHdo/Constraints/GlobalConstraints.py`
- Spec: R23-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.md Table 5.82
- Note: Field is snake_case `data_constr_rule` (getter `getDataConstrRules`); spec attr `dataConstrRule`.
- `MISSING dataConstrRule [aggr * DataConstrRule]: no field `dataConstrRules``

### SdgContents

- File: `src/armodel/models/M2/MSR/AsamHdo/SpecialData.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 4.19
- Note: Spec models `sd`/`sdf`/`sdg`/`sdx`/`sdxf` as 0..1; model uses lists (`List`, `...Refs`).
- `SHAPE `sd`: annotation `List[Sd]` (List) != spec 0..1 (Optional)`
- `SHAPE `sdf`: annotation `List[Sdf]` (List) != spec 0..1 (Optional)`
- `SHAPE `sdg`: annotation `List[Sdg]` (List) != spec 0..1 (Optional)`
- `NAME sdx [ref 0..1]: expected `sdxRef`, found `sdxRefs``
- `SHAPE `sdxRefs`: annotation `List[RefType]` (List) != spec 0..1 (Optional)`
- `NAME sdxf [ref 0..1]: expected `sdxfRef`, found `sdxfRefs``
- `SHAPE `sdxfRefs`: annotation `List[RefType]` (List) != spec 0..1 (Optional)`

### Prms

- File: `src/armodel/models/M2/MSR/Documentation/BlockElements/GerneralParameters.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.74
- Note: List field `prm`; spec `prm` (aggr 1..*) -> `prms`.
- `NAME prm [aggr 1..*]: expected `prms`, found `prm``

### DefItem

- File: `src/armodel/models/M2/MSR/Documentation/BlockElements/ListElements.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.16
- Note: Member exists as `def_doc` (getter `getDef`); spec attr is `def` (keyword-safe `def_`).
- `MISSING def [aggr 1 DocumentationBlock]: no field `def_``

### KeepWithPreviousEnum

- File: `src/armodel/models/M2/MSR/Documentation/BlockElements/PaginationAndView.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.76
- Note: Model literals `KEEP`/`NO_KEEP`; cited table parsing did not yield matching literals - verify manually.
- `EXTRA enum literal `KEEP` not in cited table`
- `EXTRA enum literal `NO_KEEP` not in cited table`

### Paginateable

- File: `src/armodel/models/M2/MSR/Documentation/BlockElements/PaginationAndView.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.75
- Note: Member exists as `chapterBreak` (getter `getBreak`); spec attr is `break`.
- `MISSING break [attr 0..1 ChapterEnumBreak]: no field `break_``

### StructuredReq

- File: `src/armodel/models/M2/MSR/Documentation/BlockElements/RequirementsTracing.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.30
- Note: Spec `appliesTo` (attr *); model keeps singular name `appliesTo` (rule wants plural `appliesTos`; low confidence).
- `NAME appliesTo [attr *]: expected `appliesTos`, found `appliesTo``

### DocumentationBlock

- File: `src/armodel/models/M2/MSR/Documentation/BlockElements/__init__.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.1
- Note: Spec models `figure`/`list`/`p` as 0..1; model uses lists (`figures`, `lists`, `ps`).
- `NAME figure [aggr 0..1]: expected `figure`, found `figures``
- `SHAPE `figures`: annotation `List[MlFigure]` (List) != spec 0..1 (Optional)`
- `NAME list [aggr 0..1]: expected `list`, found `lists``
- `SHAPE `lists`: annotation `List[ARList]` (List) != spec 0..1 (Optional)`
- `TYPE `lists`: annotation type `ARList` != spec `List``
- `NAME p [aggr 0..1]: expected `p`, found `ps``
- `SHAPE `ps`: annotation `List[MultiLanguageParagraph]` (List) != spec 0..1 (Optional)`

### MsrQueryResultTopic1

- File: `src/armodel/models/M2/MSR/Documentation/MsrQuery.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.88
- Note: List field `topic1`; spec `topic1 (ordered)` (aggr *) -> `topic1s`.
- `NAME topic1 (ordered) [aggr *]: expected `topic1s`, found `topic1``

### Tt

- File: `src/armodel/models/M2/MSR/Documentation/TextModel/InlineTextElements.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.38
- Note: `term` is bare `String`; spec multiplicity `1` -> `Optional[String]`.
- `SHAPE `term`: annotation `String` (Bare) != spec 1 (Optional)`

### MixedContentForOverviewParagraph

- File: `src/armodel/models/M2/MSR/Documentation/TextModel/LanguageDataModel.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.2
- Note: `traceRef` typed `Traceable`; spec kind `ref` -> `RefType`.
- `TYPE `traceRef`: annotation type `Traceable` != spec `RefType``

### MixedContentForParagraph

- File: `src/armodel/models/M2/MSR/Documentation/TextModel/LanguageDataModel.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.2
- Note: `traceRef` typed `Traceable`; spec kind `ref` -> `RefType`.
- `TYPE `traceRef`: annotation type `Traceable` != spec `RefType``

### MultiLanguageParagraph

- File: `src/armodel/models/M2/MSR/Documentation/TextModel/MultilanguageData.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 9.4
- Note: List field `l1`; spec `l1` (aggr 1..*) -> `l1s`.
- `NAME l1 [aggr 1..*]: expected `l1s`, found `l1``

### MultilanguageLongName

- File: `src/armodel/models/M2/MSR/Documentation/TextModel/MultilanguageData.py`
- Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.md Table 4.6
- Note: List field `l4`; spec `l4` (aggr 1..*) -> `l4s`.
- `NAME l4 [aggr 1..*]: expected `l4s`, found `l4``

## B. Accessor gaps (getter / setter / adder missing or type-mismatched)

44 classes, 108 findings.

- **AbstractEnumerationValueVariationPoint**
  - ACCESSOR missing `getEnumTable` for `enumTable`
  - ACCESSOR missing one of ['setEnumTable'] for `enumTable`
- **BswInternalBehavior**
  - ACCESSOR missing `getEntities` for `entities`
  - ACCESSOR missing one of ['addEntity', 'createEntity', 'setEntities', 'createBswModuleEntity'] for list `entities`
  - ACCESSOR missing `getEvents` for `events`
  - ACCESSOR missing one of ['addEvent', 'createEvent', 'setEvents', 'createBswEvent'] for list `events`
- **BswServiceDependency**
  - ACCESSOR missing `getAssignedEntryRoles` for `assignedEntryRoles`
- **BuildAction**
  - ACCESSOR missing `getCreatedData` for `createdData`
  - ACCESSOR missing `getInputData` for `inputData`
  - ACCESSOR missing `getModifiedData` for `modifiedData`
- **CommunicationCluster**
  - ACCESSOR missing one of ['addPhysicalChannel', 'createPhysicalChannel', 'setPhysicalChannels', 'createPhysicalChannel'] for list `physicalChannels`
- **CompositionSwComponentType**
  - ACCESSOR missing `getConnectors` for `connectors`
  - ACCESSOR missing one of ['addConnector', 'createConnector', 'setConnectors', 'createSwConnector'] for list `connectors`
  - ACCESSOR missing one of ['addInstantiationRTEEventProp', 'createInstantiationRTEEventProp', 'setInstantiationRTEEventProps', 'createInstantiationRTEEventProps'] for list `instantiationRTEEventProps`
- **CompuRationalCoeffs**
  - ACCESSOR `setCompuDenominator`: param `CompuNominatorDenominator` (Bare) != spec Optional
  - ACCESSOR `setCompuNumerator`: param `CompuNominatorDenominator` (Bare) != spec Optional
- **CompuScale**
  - ACCESSOR `setA2lDisplayText`: param `String` (Bare) != spec Optional
  - ACCESSOR `setCompuInverseValue`: param `CompuConst` (Bare) != spec Optional
  - ACCESSOR `setCompuScaleContents`: param `CompuScaleContents` (Bare) != spec Optional
  - ACCESSOR `setDesc`: param `MultiLanguageOverviewParagraph` (Bare) != spec Optional
  - ACCESSOR `setLowerLimit`: param `Limit` (Bare) != spec Optional
  - ACCESSOR `setMask`: param `PositiveUnlimitedInteger` (Bare) != spec Optional
  - ACCESSOR `setShortLabel`: param `Identifier` (Bare) != spec Optional
  - ACCESSOR `setSymbol`: param `CIdentifier` (Bare) != spec Optional
  - ACCESSOR `setUpperLimit`: param `Limit` (Bare) != spec Optional
- **CompuScaleConstantContents**
  - ACCESSOR `setCompuConst`: param `CompuConst` (Bare) != spec Optional
- **CompuScaleRationalFormula**
  - ACCESSOR `setCompuRationalCoeffs`: param `CompuRationalCoeffs` (Bare) != spec Optional
- **DiagnosticEventNeeds**
  - ACCESSOR missing one of ['setDiagEventDebounceAlgorithm', 'createDiagEventDebounceAlgorithm', 'createDiagEventDebounceAlgorithm'] for `diagEventDebounceAlgorithm`
- **DoIpLogicAddress**
  - ACCESSOR missing one of ['setDoIpLogicAddressProps', 'createAbstractDoIpLogicAddressProps', 'createDoIpLogicAddressProps'] for `doIpLogicAddressProps`
- **DocumentationBlock**
  - ACCESSOR missing `getFigure` for `figure`
  - ACCESSOR missing one of ['setFigure', 'createMlFigure', 'createFigure'] for `figure`
  - ACCESSOR missing `getList` for `list`
  - ACCESSOR missing one of ['setList', 'createList', 'createList'] for `list`
  - ACCESSOR missing `getP` for `p`
  - ACCESSOR missing one of ['setP', 'createMultiLanguageParagraph', 'createP'] for `p`
- **EcuInstance**
  - ACCESSOR missing one of ['addCommController', 'createCommController', 'setCommControllers', 'createCommunicationController'] for list `commControllers`
  - ACCESSOR missing one of ['addConnector', 'createConnector', 'setConnectors', 'createCommunicationConnector'] for list `connectors`
- **ErrorTracerNeeds**
  - ACCESSOR missing one of ['addTracedFailure', 'createTracedFailure', 'setTracedFailures', 'createTracedFailure'] for list `tracedFailures`
- **FormulaExpression**
  - ACCESSOR missing `getAtpReferenceRefs` for `atpReferenceRefs`
  - ACCESSOR missing one of ['addAtpReferenceRef', 'createAtpReferenceRef', 'setAtpReferenceRefs', 'createRefType'] for list `atpReferenceRefs`
  - ACCESSOR missing `getAtpStringReferenceRefs` for `atpStringReferenceRefs`
  - ACCESSOR missing one of ['addAtpStringReferenceRef', 'createAtpStringReferenceRef', 'setAtpStringReferenceRefs', 'createRefType'] for list `atpStringReferenceRefs`
- **HwAttributeDef**
  - ACCESSOR `setIsRequired`: param `Boolean` (Bare) != spec Optional
  - ACCESSOR `setUnitRef`: param `RefType` (Bare) != spec Optional
- **HwAttributeValue**
  - ACCESSOR `setAnnotation`: param `Annotation` (Bare) != spec Optional
  - ACCESSOR `setHwAttributeDefRef`: param `RefType` (Bare) != spec Optional
  - ACCESSOR `setV`: param `Numerical` (Bare) != spec Optional
  - ACCESSOR `setVt`: param `VerbatimString` (Bare) != spec Optional
- **HwPin**
  - ACCESSOR `setPackagingPinName`: param `String` (Bare) != spec Optional
  - ACCESSOR `setPinNumber`: param `Integer` (Bare) != spec Optional
- **HwPinGroup**
  - ACCESSOR `setHwPinGroupContent`: param `HwPinGroupContent` (Bare) != spec Optional
- **Identifiable**
  - ACCESSOR `setCategory`: type `Union[CategoryString, str]` != spec `CategoryString`
- **MixedContentForOverviewParagraph**
  - ACCESSOR `getTraceRef`: type `Traceable` != spec `RefType`
  - ACCESSOR `setTraceRef`: type `Traceable` != spec `RefType`
- **MixedContentForParagraph**
  - ACCESSOR `getTraceRef`: type `Traceable` != spec `RefType`
  - ACCESSOR `setTraceRef`: type `Traceable` != spec `RefType`
- **MlFigure**
  - ACCESSOR missing one of ['addLGraphic', 'createLGraphic', 'setLGraphics', 'createLGraphic'] for list `lGraphics`
- **NmCluster**
  - ACCESSOR missing one of ['addNmNode', 'createNmNode', 'setNmNodes', 'createNmNode'] for list `nmNodes`
- **NmConfig**
  - ACCESSOR missing one of ['addNmCluster', 'createNmCluster', 'setNmClusters', 'createNmCluster'] for list `nmClusters`
  - ACCESSOR missing one of ['addNmClusterCoupling', 'createNmClusterCoupling', 'setNmClusterCouplings', 'createNmClusterCoupling'] for list `nmClusterCouplings`
- **NvBlockDescriptor**
  - ACCESSOR missing `getModeSwitchEventTriggeredActivities` for `modeSwitchEventTriggeredActivities`
- **NvDataInterface**
  - ACCESSOR `getNvData`: returns `VariableDataPrototype` (Bare) != spec List
- **PortInterfaceMappingSet**
  - ACCESSOR missing one of ['addPortInterfaceMapping', 'createPortInterfaceMapping', 'setPortInterfaceMappings', 'createPortInterfaceMapping'] for list `portInterfaceMappings`
- **PostBuildVariantCondition**
  - ACCESSOR `getMatchingCriterionRef`: returns `RefType` (Bare) != spec Optional
  - ACCESSOR `setMatchingCriterionRef`: param `RefType` (Bare) != spec Optional
- **PostBuildVariantCriterion**
  - ACCESSOR `getCompuMethodRef`: returns `RefType` (Bare) != spec Optional
  - ACCESSOR `setCompuMethodRef`: param `RefType` (Bare) != spec Optional
- **PostBuildVariantCriterionValue**
  - ACCESSOR `getVariantCriterionRef`: returns `RefType` (Bare) != spec Optional
  - ACCESSOR `setVariantCriterionRef`: param `RefType` (Bare) != spec Optional
- **Referrable**
  - ACCESSOR `getShortName`: returns `str` (Bare) != spec Optional
  - ACCESSOR `getShortName`: type `str` != spec `Identifier`
  - ACCESSOR missing one of ['setShortName'] for `shortName`
- **ResourceConsumption**
  - ACCESSOR missing one of ['addExecutionTime', 'createExecutionTime', 'setExecutionTimes', 'createExecutionTime'] for list `executionTimes`
  - ACCESSOR missing one of ['addHeapUsage', 'createHeapUsage', 'setHeapUsages', 'createHeapUsage'] for list `heapUsages`
  - ACCESSOR missing one of ['addStackUsage', 'createStackUsage', 'setStackUsages', 'createStackUsage'] for list `stackUsages`
- **SdgContents**
  - ACCESSOR missing `getSd` for `sd`
  - ACCESSOR missing one of ['setSd', 'createSd', 'createSd'] for `sd`
  - ACCESSOR missing `getSdf` for `sdf`
  - ACCESSOR missing one of ['setSdf', 'createSdf', 'createSdf'] for `sdf`
  - ACCESSOR missing `getSdg` for `sdg`
  - ACCESSOR missing one of ['setSdg', 'createSdg', 'createSdg'] for `sdg`
  - ACCESSOR missing `getSdxRef` for `sdxRef`
  - ACCESSOR missing one of ['setSdxRef', 'createRefType', 'createSdxRef'] for `sdxRef`
  - ACCESSOR missing `getSdxfRef` for `sdxfRef`
  - ACCESSOR missing one of ['setSdxfRef', 'createRefType', 'createSdxfRef'] for `sdxfRef`
- **SignalServiceTranslationElementProps**
  - ACCESSOR `getElement`: type `DataPrototypeInPortInterfaceRef` != spec `DataPrototypeReference`
  - ACCESSOR `setElement`: type `DataPrototypeInPortInterfaceRef` != spec `DataPrototypeReference`
- **SwCalprmAxisSet**
  - ACCESSOR missing `getSwCalprmAxis` for `swCalprmAxis`
  - ACCESSOR missing one of ['addSwCalprmAxi', 'createSwCalprmAxi', 'setSwCalprmAxis', 'createSwCalprmAxis'] for list `swCalprmAxis`
- **SwComponentPrototype**
  - ACCESSOR `getTypeTRef`: type `RefType` != spec `TRefType`
  - ACCESSOR `setTypeTRef`: type `RefType` != spec `TRefType`
- **SwSystemconstValue**
  - ACCESSOR `getSwSystemconstRef`: returns `RefType` (Bare) != spec Optional
  - ACCESSOR `setSwSystemconstRef`: param `RefType` (Bare) != spec Optional
- **SwcImplementation**
  - ACCESSOR missing one of ['addPerInstanceMemorySiz', 'createPerInstanceMemorySiz', 'setPerInstanceMemorySizes', 'createPerInstanceMemorySize'] for list `perInstanceMemorySizes`
- **SwcInternalBehavior**
  - ACCESSOR missing `getEvents` for `events`
  - ACCESSOR missing one of ['addEvent', 'createEvent', 'setEvents', 'createRTEEvent'] for list `events`
  - ACCESSOR missing `getInstantiationDataDefProps` for `instantiationDataDefProps`
  - ACCESSOR missing one of ['addInstantiationDataDefProp', 'createInstantiationDataDefProp', 'setInstantiationDataDefProps', 'createInstantiationDataDefProps'] for list `instantiationDataDefProps`
  - ACCESSOR missing `getRunnables` for `runnables`
  - ACCESSOR missing `getServiceDependencies` for `serviceDependencies`
- **SynchronizationTimingConstraint**
  - ACCESSOR missing `getScopeRefs` for `scopeRefs`
  - ACCESSOR missing one of ['addScopeRef', 'createScopeRef', 'setScopeRefs', 'createRefType'] for list `scopeRefs`
  - ACCESSOR missing `getScopeEventRefs` for `scopeEventRefs`
  - ACCESSOR missing one of ['addScopeEventRef', 'createScopeEventRef', 'setScopeEventRefs', 'createRefType'] for list `scopeEventRefs`
- **TimingExtension**
  - ACCESSOR missing one of ['addTimingClock', 'createTimingClock', 'setTimingClocks', 'createTimingClock'] for list `timingClocks`
- **Tt**
  - ACCESSOR `getTerm`: returns `String` (Bare) != spec Optional
  - ACCESSOR `setTerm`: param `String` (Bare) != spec Optional

## C. Warnings worth a look

Warning totals: ACCESSOR=52, ACCESSOR-CASE=18, EXTRA=33, KNOWN-DEVIATION:=10, NAME-CASE=2, table=3.

Categories:
- `EXTRA` - model member absent from the cited table (often internal helpers; review only).
- `NAME-CASE` - only letter casing differs between spec name and accessor/member (`swAddrmethod` vs `swAddrMethod`, `docRevision` vs `DocRevisions`).
- `ACCESSOR` - accessor exists but lacks a return annotation.
- `KNOWN-DEVIATION` - finding already documented as a deviation in the class comment.
- `table` - cited table captioned for another class (`AbstractAUTOSAR` -> `AUTOSAR`, `AUTOSARDoc` -> `AUTOSAR`).

## D. Coverage exceptions

- **ConfigReferenceValue** (`src/armodel/models/M2/AUTOSARTemplates/ECUCDescriptionTemplate.py`): no-spec-citation - []
- **ModuleConfiguration** (`src/armodel/models/M2/AUTOSARTemplates/ECUCDescriptionTemplate.py`): no-spec-citation - []
- **ARList** (`src/armodel/models/M2/MSR/Documentation/BlockElements/ListElements.py`): no-table-resolved - ['table not found: AUTOSAR_FO_TPS_GenericStructureTemplate Table 9.8 (R23-11)']

## E. Caveats

- Spec tables extracted from PDF markdown can be split across page images; rows lost that way show up as `MISSING`/`EXTRA`.
- `ref` members are expected to be `RefType` (kind suffix `Ref`/`Refs`); `iref` uses the concrete `<X>InstanceRef` type; `tref` uses `TRefType`.
- Multiplicity `1` and `0..1` both map to `Optional[T]`; `*`/`1..*`/bounded ranges map to `List[T]` (skill Rule 0022).
- Classes with a documented `DEVIATION` comment are downgraded to warnings (`KNOWN-DEVIATION`).
- Primitive wrapper classes (`String`, `UriString`, ...) and XSD-only classes have no attribute rows to compare and were skipped.
