# All Sync Todo Classes by Group

Generated from all Group files in `docs/plan/sync-todo/` — Classes ordered by group, then by appearance order within each group.

Status `*` (or an explicit `Deferred` status) = sync complete (Steps 1–8) but the `# Spec verified:` stamp is **deferred to a batch 9b user confirmation** (audited 2026-09-27 against the src stamps). `# XSD verified:` alone does **not** count as Done — those classes are shown as `Implemented` until verified against an AUTOSAR standard.
Class-availability lifecycle: `Created` = the class exists in src as an empty stub (dependency placeholder — e.g. the Group21–36 stub pass) but implementation has not started · `Implemented` = the class exists in src with members but the queued 9-step sync is not complete · `Pending` = the class is not available (not defined in src at all).

Column `Standard / XSD` = the AUTOSAR standard version (e.g. `R23-11`) to synchronize against; XSD-only classes show their XSD filename (e.g. `AUTOSAR_00052.xsd`) instead of a release label (`—` = none detectable).

## Group1

Status: **75/76** completed

| Class Name                              | Standard / XSD    | Status          | Commit ID  |
| --------------------------------------- | ----------------- | --------------- | ---------- |
| `ARObject`                              | R23-11            | [x] Done        | 78ae363c75 |
| `ARElement`                             | R23-11            | [x] Done        | 61c85fa794 |
| `ReferenceBase`                         | R23-11            | [x] Done        | 192dfd9467 |
| `MultilanguageReferrable`               | R23-11            | [x] Done        | 7c7157a02b |
| `HwPin`                                 | R23-11            | [x] Done        | ff5b0e0865 |
| `HwPinGroup`                            | R23-11            | [x] Done        | 13ea807cbe |
| `HwType`                                | R23-11            | [x] Done        | 80b2b9dd8a |
| `HwElement`                             | R23-11            | [x] Done        | a5a77d03fb |
| `FirewallRule`                          | R23-11            | [x] Done*       | 00d011d4ad |
| `PortInterfaceBlueprintMapping`         | R4.1.3            | [x] Done        | aec046b9cc |
| `PortPrototypeBlueprintMapping`         | AUTOSAR_00052.xsd | [ ] Implemented | f87babf31b |
| `BlueprintMappingSet`                   | R23-11            | [x] Done        | aec046b9cc |
| `ConstantSpecificationMappingSet`       | R23-11            | [x] Done        | 8e5acbb2b1 |
| `StandardNameEnum`                      | R23-11            | [x] Done        | 9a9ffdae8d |
| `StructuredReq`                         | R23-11            | [x] Done        | d311fc7ce0 |
| `TraceableText`                         | R23-11            | [x] Done        | 9e80479bda |
| `Identifiable`                          | R23-11            | [x] Done        | c17bfbf60f |
| `CollectableElement`                    | R23-11            | [x] Done        | 3b31b7c402 |
| `PackageableElement`                    | R23-11            | [x] Done        | bb032ddd55 |
| `ARPackage`                             | R23-11            | [x] Done        | 92542a5907 |
| `AUTOSAR`                               | R23-11            | [x] Done        | 74f4d3c80a |
| `FileInfoComment`                       | R23-11            | [x] Done        | c62e1c8943 |
| `AutoCollectEnum`                       | R23-11            | [x] Done        | 75f4005552 |
| `Collection`                            | R23-11            | [x] Done        | 75f4005552 |
| `AtpType`                               | R23-11            | [x] Done        | 451ad38330 |
| `AtpPrototype`                          | R23-11            | [x] Done        | eb4c4bf308 |
| `PortPrototype`                         | R23-11            | [x] Done        | 74e4c8242f |
| `DataPrototype`                         | R23-11            | [x] Done        | 9175595d88 |
| `ModeDeclarationGroupPrototype`         | R23-11            | [x] Done        | 51f2e1155f |
| `RootSwCompositionPrototype`            | R23-11            | [x] Done        | 671dfc3835 |
| `SwComponentPrototype`                  | R23-11            | [x] Done        | ff993a74c8 |
| `AtpStructureElement`                   | R23-11            | [x] Done        | 5eff088fa5 |
| `AtpDefinition`                         | R23-11            | [x] Done        | 38eb1e817c |
| `BlueprintPolicy`                       | R23-11            | [x] Done        | f5f5084e36 |
| `AtpBlueprint`                          | R23-11            | [x] Done        | 043de7436d |
| `AtpBlueprintable`                      | R23-11            | [x] Done        | b7cf03094f |
| `AtpBlueprintMapping`                   | R23-11            | [x] Done        | 493e272da6 |
| `ApplicationDeferredDataType`           | R23-11            | [x] Done        | abdfbf1d96 |
| `PortInterfaceMapping`                  | R23-11            | [x] Done        | ca6a372382 |
| `AutosarDataType`                       | R23-11            | [x] Done        | a5f99df464 |
| `AbstractImplementationDataType`        | R23-11            | [x] Done        | 9b5379d3e3 |
| `AbstractImplementationDataTypeElement` | R23-11            | [x] Done        | cabd5469e9 |
| `DataInterface`                         | R23-11            | [x] Done        | d838fd43f4 |
| `ParameterInterface`                    | R23-11            | [x] Done        | 6bf99879eb |
| `NvDataInterface`                       | R23-11            | [x] Done        | 1d666bc11b |
| `HandleInvalidEnum`                     | R23-11            | [x] Done        | 18271ddd84 |
| `InvalidationPolicy`                    | R23-11            | [x] Done        | 1000053d88 |
| `SenderReceiverInterface`               | R23-11            | [x] Done        | e4e4770fb7 |
| `Trigger`                               | R23-11            | [x] Done        | 131473204c |
| `TriggerInterface`                      | R23-11            | [x] Done        | cf9c6ac4cc |
| `TriggerMapping`                        | R23-11            | [x] Done        | 905c48d323 |
| `TriggerInterfaceMapping`               | R23-11            | [x] Done        | 49f19e8feb |
| `IdentCaption`                          | R23-11            | [x] Done        | 2dd2f91845 |
| `ModeAccessPointIdent`                  | R23-11            | [x] Done        | 918013a6ce |
| `ModeDeclarationMappingSet`             | R23-11            | [x] Done        | eeec29b637 |
| `SubElementRef`                         | R23-11            | [x] Done        | 47b3052188 |
| `TextTableMapping`                      | R23-11            | [x] Done        | be79d7993b |
| `SubElementMapping`                     | R23-11            | [x] Done        | 5eadca7853 |
| `FlatInstanceDescriptor`                | R23-11            | [x] Done        | 9db34796eb |
| `FlatMap`                               | R23-11            | [x] Done        | b66ac23aca |
| `ProgramminglanguageEnum`               | R23-11            | [x] Done        | be79d7993b |
| `Compiler`                              | R23-11            | [x] Done        | 3fce597322 |
| `Linker`                                | R23-11            | [x] Done        | 20003dc3cc |
| `Code`                                  | R23-11            | [x] Done        | 9f470606b5 |
| `DependencyOnArtifact`                  | R23-11            | [x] Done        | 25211e56ca |
| `ResourceConsumption`                   | R23-11            | [x] Done        | 0404020952 |
| `SwcBswMapping`                         | R23-11            | [x] Done        | 58b2c68a57 |
| `BuildActionInvocator`                  | R23-11            | [x] Done        | 7008d5e857 |
| `BuildActionEntity`                     | R23-11            | [x] Done        | d7717e736a |
| `BuildEngineeringObject`                | R23-11            | [x] Done        | 96d176ed20 |
| `GenericModelReference`                 | R23-11            | [x] Done        | 1f04a2941b |
| `BuildActionIoElement`                  | R23-11            | [x] Done        | fea6866859 |
| `BuildActionEnvironment`                | R23-11            | [x] Done        | 92fc56496f |
| `BuildAction`                           | R23-11            | [x] Done        | 6c9ef66b40 |
| `BuildActionManifest`                   | R23-11            | [x] Done        | 2a19a39e4e |
| `Implementation`                        | R23-11            | [x] Done        | e7dfb875d9 |

## Group2

Status: **44/44** completed

| Class Name                                              | Standard / XSD | Status   | Commit ID  |
| ------------------------------------------------------- | -------------- | -------- | ---------- |
| `PortInterfaceMappingSet`                               | R23-11         | [x] Done | 5aa1b7460c |
| `MetaDataItem`                                          | R23-11         | [x] Done | e69a025254 |
| `MetaDataItemSet`                                       | R23-11         | [x] Done | e69a025254 |
| `ApplicationCompositeElementInPortInterfaceInstanceRef` | R23-11         | [x] Done | 399b647757 |
| `SymbolProps`                                           | R23-11         | [x] Done | 2d21a9108b |
| `PPortPrototype`                                        | R23-11         | [x] Done | 0927333086 |
| `RPortPrototype`                                        | R23-11         | [x] Done | 2cd6f3c46e |
| `PRPortPrototype`                                       | R23-11         | [x] Done | 043de7436d |
| `PortGroup`                                             | R23-11         | [x] Done | d6512dbbec |
| `InnerPortGroupInCompositionInstanceRef`                | R23-11         | [x] Done | 919fbc0d11 |
| `RTEEvent`                                              | R23-11         | [x] Done | f0483d5732 |
| `ServerCallPoint`                                       | R23-11         | [x] Done | 774620a3b1 |
| `VariableDataPrototype`                                 | R23-11         | [x] Done | d3b5d680e2 |
| `PerInstanceMemory`                                     | R23-11         | [x] Done | f35aa0cd0a |
| `PortInCompositionTypeInstanceRef`                      | R23-11         | [x] Done | a6d84b2601 |
| `AssemblySwConnector`                                   | R23-11         | [x] Done | 2a104a061c |
| `DataTypeMappingSet`                                    | R23-11         | [x] Done | 21ab486b53 |
| `ApplicationDataType`                                   | R23-11         | [x] Done | b8d0878d98 |
| `ApplicationCompositeElementDataPrototype`              | R23-11         | [x] Done | 031d5c7848 |
| `InitEvent`                                             | R23-11         | [x] Done | 64ab725d50 |
| `BackgroundEvent`                                       | R23-11         | [x] Done | 27b88a942c |
| `SynchronousServerCallPoint`                            | R23-11         | [x] Done | 9182987d97 |
| `AsynchronousServerCallPoint`                           | R23-11         | [x] Done | 3223dde420 |
| `AsynchronousServerCallResultPoint`                     | R23-11         | [x] Done | 724f490c7a |
| `VariableInAtomicSwcInstanceRef`                        | R23-11         | [x] Done | 0369005450 |
| `VariableInAtomicSWCTypeInstanceRef`                    | R23-11         | [x] Done | c8ac9ef7de |
| `ArVariableInImplementationDataInstanceRef`             | R23-11         | [x] Done | 910009eecc |
| `DelegationSwConnector`                                 | R23-11         | [x] Done | 503344170e |
| `ApplicationPrimitiveDataType`                          | R23-11         | [x] Done | 4a9ccae9b8 |
| `ApplicationCompositeDataType`                          | R23-11         | [x] Done | de9d3fe0a4 |
| `ApplicationRecordElement`                              | R23-11         | [x] Done | ae4ed75065 |
| `RunnableEntityArgument`                                | R23-11         | [x] Done | 3857c2a435 |
| `ExternalTriggeringPointIdent`                          | R23-11         | [x] Done | c04ca0f5b3 |
| `PortDefinedArgumentValue`                              | R23-11         | [x] Done | 7fc79e4b73 |
| `CompositionSwComponentType`                            | R23-11         | [x] Done | 6b46fb26a9 |
| `ApplicationRecordDataType`                             | R23-11         | [x] Done | 0a06e0fae3 |
| `DataTransformationErrorHandlingEnum`                   | R23-11         | [x] Done | 7fc79e4b73 |
| `DataTransformationStatusForwardingEnum`                | R23-11         | [x] Done | 7c67628122 |
| `SwcSupportedFeature`                                   | R23-11         | [x] Done | 7c67628122 |
| `CommunicationBufferLocking`                            | R23-11         | [x] Done | 7c67628122 |
| `SupportBufferLockingEnum`                              | R23-11         | [x] Done | 7c67628122 |
| `PortAPIOption`                                         | R23-11         | [x] Done | 7c67628122 |
| `IncludedModeDeclarationGroupSet`                       | R23-11         | [x] Done | b9ac782d1e |
| `SwcInternalBehavior`                                   | R23-11         | [x] Done | 4043dc013a |

## Group3

Status: **93/95** completed

| Class Name                             | Standard / XSD    | Status          | Commit ID  |
| -------------------------------------- | ----------------- | --------------- | ---------- |
| `ChapterEnumBreak`                     | R23-11            | [x] Done        | 20e6ee88d0 |
| `KeepWithPreviousEnum`                 | R23-11            | [x] Done        | d447cf2a51 |
| `Paginateable`                         | R23-11            | [x] Done        | 20e6ee88d0 |
| `MultilanguageLongName`                | R23-11            | [x] Done        | 87855dea47 |
| `GraphicFitEnum`                       | R23-11            | [x] Done        | 5b543a21d4 |
| `GraphicNotationEnum`                  | R23-11            | [x] Done        | f25e765d8b |
| `Graphic`                              | R23-11            | [x] Done        | 06b46f32ba |
| `SingleLanguageLongName`               | R23-11            | [x] Done        | 8aaa2657f3 |
| `SingleLanguageReferrable`             | R23-11            | [x] Done        | a5910c1bf5 |
| `MimeTypeString`                       | R23-11            | [x] Done        | 01cc23df4e |
| `Url`                                  | R26-11            | [x] Done        | 2c9ac2f8de |
| `Br`                                   | R23-11            | [x] Done        | c2a85e6f8f |
| `Std`                                  | R23-11            | [x] Done        | 701ec32dc1 |
| `Xdoc`                                 | R23-11            | [x] Done        | 701ec32dc1 |
| `Xfile`                                | R23-11            | [x] Done        | 7038ce5574 |
| `XrefTarget`                           | R23-11            | [x] Done        | 8c9df6638a |
| `ResolutionPolicyEnum`                 | R23-11            | [x] Done        | f0a7460898 |
| `ShowContentEnum`                      | R23-11            | [x] Done        | e89003bb5b |
| `ShowResourceAliasNameEnum`            | R23-11            | [x] Done        | 3a68e97234 |
| `ShowResourceCategoryEnum`             | R23-11            | [x] Done        | d7cd8c5881 |
| `ShowResourceLongNameEnum`             | R23-11            | [x] Done        | 835b8aa103 |
| `ShowResourceNumberEnum`               | R23-11            | [x] Done        | 6f56251392 |
| `ShowResourcePageEnum`                 | R23-11            | [x] Done        | 54f4f3e5d6 |
| `ShowResourceShortNameEnum`            | R23-11            | [x] Done        | e2e2c300e5 |
| `ShowResourceTypeEnum`                 | R23-11            | [x] Done        | 447709b7f1 |
| `ShowSeeEnum`                          | R23-11            | [x] Done        | 5d48c2a6f3 |
| `Xref`                                 | R23-11            | [x] Done        | db2b4fe059 |
| `MixedContentForParagraph`             | R23-11            | [x] Done        | bf9114cb01 |
| `SlParagraph`                          | R23-11            | [x] Done        | b7748b3e50 |
| `LParagraph`                           | R23-11            | [x] Done        | 7fa4a01f74 |
| `FrameEnum`                            | R23-11            | [x] Done        | 531991e029 |
| `AlignEnum`                            | R23-11            | [x] Done        | fa74a474a5 |
| `ValignEnum`                           | R23-11            | [x] Done        | 52d3272bbb |
| `OrientEnum`                           | R26-11            | [x] Done        | 9223f504b5 |
| `TableSeparatorString`                 | R23-11            | [x] Done        | 211031ea0f |
| `NameTokens`                           | R23-11            | [x] Done        | c8a3ff507d |
| `ViewTokens`                           | R23-11            | [x] Done        | 82c86af789 |
| `DocumentViewSelectable`               | R23-11            | [x] Done        | ba2c324b39 |
| `Colspec`                              | R23-11            | [x] Done        | 2bd0d07503 |
| `Entry`                                | R23-11            | [x] Done        | 9005f6228e |
| `Row`                                  | R23-11            | [x] Done        | b43b860105 |
| `Tbody`                                | R23-11            | [x] Done        | 004d3f1259 |
| `Tgroup`                               | R23-11            | [x] Done        | 278d4674f3 |
| `Table`                                | R23-11            | [x] Done        | e347fbbfa2 |
| `TraceableTable`                       | AUTOSAR_00052.xsd | [ ] Implemented | fa79c73df5 |
| `TopicContent`                         | R23-11            | [x] Done        | 6d7e325736 |
| `MultiLanguageParagraph`               | R23-11            | [x] Done        | 77074563dc |
| `AreaEnumNohref`                       | R23-11            | [x] Done        | 1d6f8c0aa9 |
| `AreaEnumShape`                        | R23-11            | [x] Done        | 966320f6a7 |
| `Area`                                 | R23-11            | [x] Done        | c9f2464902 |
| `Map`                                  | R23-11            | [x] Done        | 43ec8ade8c |
| `LGraphic`                             | R23-11            | [x] Done        | e4b1acf6c9 |
| `MlFigure`                             | R23-11            | [x] Done        | 9225ed1572 |
| `MsrQueryResultChapter`                | R23-11            | [x] Done        | fb505d3551 |
| `MsrQueryChapter`                      | R23-11            | [x] Done        | 50103018c3 |
| `MsrQueryResultTopic1`                 | R23-11            | [x] Done        | 09314bd3ad |
| `MsrQueryTopic1`                       | R23-11            | [x] Done        | a09f0cdfbf |
| `MsrQueryP1`                           | R23-11            | [x] Done        | 8da723c461 |
| `CompuContent`                         | R23-11            | [x] Done        | 9f67b3e297 |
| `CompuConstContent`                    | R23-11            | [x] Done        | b473f52422 |
| `CompuConstTextContent`                | R23-11            | [x] Done        | 4cb828510e |
| `CompuConstNumericContent`             | R23-11            | [x] Done        | 4b82220e02 |
| `CompuConstFormulaContent`             | R23-11            | [x] Done        | 045d6fb522 |
| `CompuConst`                           | R23-11            | [x] Done        | eddddc9982 |
| `CompuScaleContents`                   | R23-11            | [x] Done        | 88acf483f8 |
| `CompuNominatorDenominator`            | R23-11            | [x] Done        | ff6ef18624 |
| `CompuRationalCoeffs`                  | R23-11            | [x] Done        | 26100b4c69 |
| `CompuScaleRationalFormula`            | R23-11            | [x] Done        | 5a21470cd7 |
| `CompuScaleConstantContents`           | R23-11            | [x] Done        | 3d859c8074 |
| `Compu`                                | R23-11            | [x] Done        | dac94a9ffe |
| `CompuMethod`                          | R23-11            | [x] Done        | 135f42e555 |
| `CompuScale`                           | R23-11            | [x] Done        | 057a103913 |
| `CompuScales`                          | R23-11            | [x] Done        | 64d125ffae |
| `DataConstrRule`                       | R23-11            | [x] Done        | fa640a0d86 |
| `DataConstr`                           | R23-11            | [x] Done        | 9927cc9e89 |
| `CompositeValueSpecification`          | R23-11            | [x] Done        | cc842d74c1 |
| `ArrayValueSpecification`              | R23-11            | [x] Done        | 043de7436d |
| `RecordValueSpecification`             | R23-11            | [x] Done        | b1c7030b10 |
| `CompositeRuleBasedValueArgument`      | R23-11            | [x] Done        | 0c916371eb |
| `CompositeRuleBasedValueSpecification` | R23-11            | [x] Done        | 13a010bf81 |
| `SwValueCont`                          | R23-11            | [x] Done        | 6db47de6aa |
| `SwCalprmAxisSet`                      | R23-11            | [x] Done        | 9209b83ea0 |
| `SwAxisIndividual`                     | R23-11            | [x] Done        | 842e1e4227 |
| `SwAxisGrouped`                        | R23-11            | [x] Done        | 12a2e0170b |
| `SwRecordLayoutGroupContent`           | R23-11            | [x] Done        | 0f19d490d3 |
| `SwGenericAxisParamType`               | R23-11            | [x] Done        | 1eacd1a7a7 |
| `SwRecordLayoutV`                      | R23-11            | [x] Done        | ab363c687a |
| `SwRecordLayout`                       | R23-11            | [x] Done        | f8149880de |
| `AsamRecordLayoutSemantics`            | R23-11            | [x] Done        | d434df8d4f |
| `RecordLayoutIteratorPoint`            | R23-11            | [x] Done        | 2acaf7a45f |
| `SwRecordLayoutGroup`                  | R23-11            | [x] Done        | 2acaf7a45f |
| `GeneralAnnotation`                    | R23-11            | [x] Done        | ab2daa7785 |
| `FirewallActionEnum`                   | AUTOSAR_00052.xsd | [ ] Implemented | ab2daa7785 |
| `CompuGenericMath`                     | R23-11            | [x] Done        | 1de6c0ef23 |
| `Ref`                                  | R23-11            | [x] Done        | 0518a7bca2 |

## Group4

Status: **23/29** completed

| Class Name                              | Standard / XSD    | Status          | Commit ID  |
| --------------------------------------- | ----------------- | --------------- | ---------- |
| `BswPerInstanceMemoryPolicy`            | AUTOSAR_00052.xsd | [ ] Implemented | b89ad783a3 |
| `BswClientPolicy`                       | AUTOSAR_00052.xsd | [ ] Implemented | 3141824107 |
| `BswInternalTriggeringPointPolicy`      | AUTOSAR_00052.xsd | [ ] Implemented | 2bb8413910 |
| `BswParameterPolicy`                    | AUTOSAR_00052.xsd | [ ] Implemented | eceaef9296 |
| `BswReleasedTriggerPolicy`              | AUTOSAR_00052.xsd | [ ] Implemented | 04498e5b27 |
| `BswDataSendPolicy`                     | AUTOSAR_00052.xsd | [ ] Implemented | ccacff4a64 |
| `BswInternalBehavior`                   | R23-11            | [x] Done        | 89a7231799 |
| `ServiceNeeds`                          | R23-11            | [x] Done        | 5fd6271d70 |
| `DiagEventDebounceAlgorithm`            | R23-11            | [x] Done        | 4f246ae62d |
| `DiagEventDebounceMonitorInternal`      | R23-11            | [x] Done        | 103cfd4316 |
| `EcuStateMgrUserNeeds`                  | R23-11            | [x] Done        | 6b31696dff |
| `DltUserNeeds`                          | R23-11            | [x] Done        | cc86c1002b |
| `DiagnosticComponentNeeds`              | R23-11            | [x] Done        | 5c4c0963af |
| `DiagnosticUploadDownloadNeeds`         | R23-11            | [x] Done        | fe8a0a1a6d |
| `DiagnosticsCommunicationSecurityNeeds` | R23-11            | [x] Done        | d24a66632e |
| `FunctionInhibitionNeeds`               | R23-11            | [x] Done        | 5c4c0963af |
| `GlobalSupervisionNeeds`                | R23-11            | [x] Done        | 5c4c0963af |
| `HardwareTestNeeds`                     | R23-11            | [x] Done        | 5c4c0963af |
| `SupervisedEntityCheckpointNeeds`       | R23-11            | [x] Done        | 67640c8035 |
| `SyncTimeBaseMgrUserNeeds`              | R23-11            | [x] Done        | 609f148a93 |
| `BswMgrNeeds`                           | R23-11            | [x] Done        | 628464ed64 |
| `CryptoKeyManagementNeeds`              | R23-11            | [x] Done        | dc49a71665 |
| `CryptoServiceJobNeeds`                 | R23-11            | [x] Done        | 2ec474677a |
| `DiagnosticControlNeeds`                | R23-11            | [x] Done        | d0a1134e3b |
| `DiagnosticEventManagerNeeds`           | R23-11            | [x] Done        | dc34774429 |
| `DiagnosticRequestFileTransferNeeds`    | R23-11            | [x] Done        | f084c4328c |
| `DoIpActivationLineNeeds`               | R23-11            | [x] Done        | bf846cce70 |
| `DoIpGidNeeds`                          | R23-11            | [x] Done        | 6c31e0057f |
| `DoIpGidSynchronizationNeeds`           | R23-11            | [x] Done        | c64cb6318c |

## Group5

Status: **66/70** completed

| Class Name                              | Standard / XSD | Status          | Commit ID  |
| --------------------------------------- | -------------- | --------------- | ---------- |
| `DoIpPowerModeStatusNeeds`              | R23-11         | [x] Done        | 4350642e77 |
| `FurtherActionByteNeeds`                | R23-11         | [x] Done        | 30e266fd91 |
| `IdsMgrCustomTimestampNeeds`            | R23-11         | [x] Done        | b65fe94222 |
| `J1939DcmDm19Support`                   | R23-11         | [x] Done        | 839c29d67e |
| `J1939RmIncomingRequestServiceNeeds`    | R23-11         | [x] Done        | 9784766a6d |
| `J1939RmOutgoingRequestServiceNeeds`    | R23-11         | [x] Done        | 2b39e92976 |
| `V2xDataManagerNeeds`                   | R23-11         | [x] Done        | e02dc71234 |
| `V2xFacUserNeeds`                       | R23-11         | [x] Done        | 029aa70113 |
| `V2xMUserNeeds`                         | R23-11         | [x] Done        | d45912e177 |
| `VendorSpecificServiceNeeds`            | R23-11         | [x] Done        | a25f9a7718 |
| `WarningIndicatorRequestedBitNeeds`     | R23-11         | [ ] Pending*    | 1cd8edd8fd |
| `OperationInSystemInstanceRef`          | R23-11         | [x] Done        | 4e0c3cbe68 |
| `ClientIdDefinition`                    | R23-11         | [x] Done        | 8618ec8872 |
| `ClientIdDefinitionSet`                 | R23-11         | [x] Done        | 01759771dd |
| `InterpolationRoutine`                  | R23-11         | [x] Done        | 992a894be3 |
| `InterpolationRoutineMapping`           | R23-11         | [x] Done        | d00d57b42d |
| `InterpolationRoutineMappingSet`        | R23-11         | [x] Done        | f3152abb23 |
| `SwComponentPrototypeAssignment`        | R23-11         | [x] Done        | 88070878ea |
| `CpSoftwareCluster`                     | R23-11         | [x] Done        | 1194e00ca2 |
| `System`                                | R23-11         | [x] Done        | ccfb528daf |
| `J1939Cluster`                          | R23-11         | [x] Done        | 44a70c3256 |
| `J1939SharedAddressCluster`             | R23-11         | [x] Done        | d3dc82098e |
| `PortGroupInSystemInstanceRef`          | R23-11         | [x] Done        | 19c327cca6 |
| `ComManagementMapping`                  | R23-11         | [x] Done        | 19c327cca6 |
| `TcpProps`                              | R23-11         | [x] Done        | d2d5c40a16 |
| `UdpProps`                              | R23-11         | [x] Done        | ecb15e901f |
| `EthTcpIpProps`                         | R23-11         | [x] Done        | db98d8ff29 |
| `TcpIpIcmpv4Props`                      | R23-11         | [x] Done        | 2cf38be61d |
| `TcpIpIcmpv6Props`                      | R23-11         | [x] Done        | c53a7febdc |
| `EthTcpIpIcmpProps`                     | R23-11         | [x] Done        | c53a7febdc |
| `EcuPartition`                          | R23-11         | [x] Done        | c53a7febdc |
| `OsTaskPreemptabilityEnum`              | R23-11         | [x] Done        | c53a7febdc |
| `OsTaskProxy`                           | R23-11         | [x] Done        | 61ccaa68eb |
| `PdurIPduGroup`                         | R23-11         | [x] Done        | c53a7febdc |
| `DoIpRoutingActivation`                 | R23-11         | [x] Done        | c53a7febdc |
| `DoIpInterface`                         | R23-11         | [x] Done        | c53a7febdc |
| `DoIpConfig`                            | R23-11         | [x] Done        | fce66955f5 |
| `ConsumedProvidedServiceInstanceGroup`  | R23-11         | [x] Done        | fce66955f5 |
| `ClientIdRange`                         | R23-11         | [x] Done        | fce66955f5 |
| `PrivacyLevel`                          | R23-11         | [x] Done        | fb222ae5b2 |
| `DltArgument`                           | R23-11         | [x] Done        | 64d125ffae |
| `DltMessage`                            | R23-11         | [x] Done        | c42f8ae9a2 |
| `DltContext`                            | R23-11         | [x] Done        | c42f8ae9a2 |
| `DltApplication`                        | R23-11         | [x] Done        | c42f8ae9a2 |
| `DltEcu`                                | R23-11         | [x] Done        | c42f8ae9a2 |
| `DltDefaultTraceStateEnum`              | R23-11         | [x] Done        | f1eb819e47 |
| `LogTraceDefaultLogLevelEnum`           | R23-11         | [x] Done        | f1eb819e47 |
| `DltLogChannel`                         | R23-11         | [ ] Implemented | f1eb819e47 |
| `DltConfig`                             | R23-11         | [ ] Implemented | f1eb819e47 |
| `EcuInstance`                           | R23-11         | [ ] Implemented | 206e89be41 |
| `DiagnosticConnection`                  | R23-11         | [x] Done        | e96086c12f |
| `EthernetPhysicalChannel`               | R23-11         | [x] Done        | 206cf29517 |
| `FrameTriggering`                       | R23-11         | [x] Done        | 206cf29517 |
| `ContainedIPduCollectionSemanticsEnum`  | R23-11         | [x] Done        | 64d125ffae |
| `PduCollectionTriggerEnum`              | R23-11         | [x] Done        | 64d125ffae |
| `ContainedIPduProps`                    | R23-11         | [x] Done        | 206cf29517 |
| `ModeDrivenTransmissionModeCondition`   | R23-11         | [x] Done        | 206cf29517 |
| `StaticPart`                            | R23-11         | [x] Done        | 206cf29517 |
| `DynamicPartAlternative`                | R23-11         | [x] Done        | 206cf29517 |
| `GeneralPurposePdu`                     | R23-11         | [x] Done        | 75683a2ede |
| `GeneralPurposeIPdu`                    | R23-11         | [x] Done        | 75683a2ede |
| `CycleCounter`                          | R23-11         | [x] Done        | 75683a2ede |
| `CycleRepetitionType`                   | R23-11         | [x] Done        | bf6cb0f022 |
| `CycleRepetition`                       | R23-11         | [x] Done        | 75683a2ede |
| `CommunicationCycle`                    | R23-11         | [x] Done        | 75683a2ede |
| `FramePort`                             | R23-11         | [x] Done        | 75683a2ede |
| `QueuedSenderComSpec`                   | R23-11         | [x] Done        | 4a7d82ffc7 |
| `UserDefinedTransformationComSpecProps` | R23-11         | [x] Done        | 4a7d82ffc7 |
| `EndToEndProtectionVariablePrototype`   | R23-11         | [x] Done        | 4a7d82ffc7 |
| `EndToEndProtectionSet`                 | R23-11         | [x] Done        | 4a7d82ffc7 |

## Group6

Status: **38/45** completed

| Class Name                              | Standard / XSD | Status          | Commit ID  |
| --------------------------------------- | -------------- | --------------- | ---------- |
| `AbstractEthernetFrame`                 | R23-11         | [x] Done        | cba67817b3 |
| `GenericEthernetFrame`                  | R23-11         | [x] Done        | 675a97e967 |
| `CouplingPortStructuralElement`         | R23-11         | [x] Done        | 8404bbb94a |
| `CouplingPortScheduler`                 | R23-11         | [x] Done        | 0f61040c0c |
| `VlanMembership`                        | R23-11         | [x] Done        | ed6ed2a65f |
| `NetworkEndpointAddress`                | R23-11         | [x] Done        | c052de0226 |
| `OrderedMaster`                         | R23-11         | [x] Done        | 5d62450236 |
| `TimeSyncClientConfiguration`           | R23-11         | [x] Done        | a032fa05dc |
| `TransportProtocolConfiguration`        | R23-11         | [x] Done        | 0014960828 |
| `TcpUdpConfig`                          | R23-11         | [x] Done        | 757aea1d17 |
| `FlexrayFrame`                          | R23-11         | [x] Done        | 757aea1d17 |
| `CryptoServiceMapping`                  | R23-11         | [x] Done        | 757aea1d17 |
| `TlsVersionEnum`                        | R23-11         | [x] Done        | d969a0ddc1 |
| `TlsPskIdentity`                        | R23-11         | [x] Done        | 16c2791a2b |
| `CryptoServicePrimitive`                | R23-11         | [x] Done        | b609d72d59 |
| `TlsCryptoCipherSuiteProps`             | R23-11         | [x] Done        | 648b40acaf |
| `CryptoEllipticCurveProps`              | R23-11         | [x] Done        | d31256a6bc |
| `CryptoSignatureScheme`                 | R23-11         | [x] Done        | 1eaeb5800b |
| `CryptoCertificateAlgorithmFamilyEnum`  | R23-11         | [x] Done        | 4c65329125 |
| `CryptoCertificateFormatEnum`           | R23-11         | [x] Done        | 7fc9ab7674 |
| `CryptoServiceCertificate`              | R23-11         | [x] Done        | 757aea1d17 |
| `TlsCryptoCipherSuite`                  | R23-11         | [ ] Implemented | 67315ec0a9 |
| `TlsCryptoServiceMapping`               | R23-11         | [x] Done        | 67315ec0a9 |
| `DataTransformationSet`                 | R23-11         | [x] Done        | 757aea1d17 |
| `DataPrototypeTransformationProps`      | R23-11         | [ ] Implemented | ba255a82cc |
| `TransformationISignalProps`            | R23-11         | [x] Done        | 757aea1d17 |
| `SOMEIPMessageTypeEnum`                 | R23-11         | [x] Done        | b163080753 |
| `TlvDataIdDefinition`                   | R23-11         | [x] Done        | 27ea0743dc |
| `TlvDataIdDefinitionSet`                | R23-11         | [x] Done        | f0c9473162 |
| `SOMEIPTransformationISignalProps`      | R23-11         | [ ] Implemented | 55ff2098b4 |
| `UserDefinedTransformationISignalProps` | R23-11         | [x] Done        | 301182769c |
| `SenderRecCompositeTypeMapping`         | R23-11         | [x] Done        | 757aea1d17 |
| `SenderRecArrayTypeMapping`             | R23-11         | [x] Done        | 757aea1d17 |
| `NmClusterCoupling`                     | R23-11         | [x] Done        | 9c8e10b37f |
| `NmCluster`                             | R23-11         | [x] Done        | ae48471063 |
| `FlexrayNmCluster`                      | R23-11         | [ ] Implemented | 9c8e10b37f |
| `FlexrayNmEcu`                          | R23-11         | [ ] Implemented | 9c8e10b37f |
| `FlexrayNmNode`                         | R23-11         | [ ] Implemented | 9c8e10b37f |
| `UdpNmEcu`                              | R23-11         | [ ] Implemented | 9c8e10b37f |
| `J1939NmCluster`                        | R23-11         | [x] Done        | 9c8e10b37f |
| `J1939NmEcu`                            | R23-11         | [x] Done        | 9c8e10b37f |
| `NmConfig`                              | R23-11         | [x] Done        | 757aea1d17 |
| `IPduMapping`                           | R23-11         | [x] Done        | 9c8e10b37f |
| `PduMappingDefaultValue`                | R23-11         | [x] Done        | 9c8e10b37f |
| `RtePluginProps`                        | R23-11         | [x] Done        | ec7fa0b5df |

## Group7

Status: **29/32** completed

| Class Name                                    | Standard / XSD | Status          | Commit ID  |
| --------------------------------------------- | -------------- | --------------- | ---------- |
| `ComponentInCompositionInstanceRef`           | R23-11         | [x] Done        | 02e863a567 |
| `SdClientConfig`                              | R4.3.1         | [x] Done        | 8e0c8857ad |
| `HwAttributeDef`                              | R23-11         | [x] Done        | 3912963bfd |
| `HwCategory`                                  | R23-11         | [ ] Pending*    | b7e2199ac8 |
| `HwAttributeValue`                            | R23-11         | [x] Done        | 269d34d90f |
| `HwAttributeLiteralDef`                       | R23-11         | [x] Done        | 5d767ace9e |
| `CryptoKeySlot`                               | R23-11         | [x] Done        | a02f617547 |
| `AbstractDoIpLogicAddressProps`               | R23-11         | [x] Done        | 64d125ffae |
| `DoIpLogicTargetAddressProps`                 | R23-11         | [x] Done        | 64d125ffae |
| `DoIpLogicTesterAddressProps`                 | R23-11         | [x] Done        | 64d125ffae |
| `DoIpTpConfig`                                | R23-11         | [x] Done        | ac63e581b9 |
| `FirewallRuleProps`                           | R23-11         | [ ] Implemented | 89039bf2bb |
| `IdsPlatformInstantiation`                    | R23-11         | [x] Done        | 5d4cc1c454 |
| `IdsmModuleInstantiation`                     | R23-11         | [x] Done        | 5d4cc1c454 |
| `PlatformModuleEthernetEndpointConfiguration` | R23-11         | [x] Done        | 5d4cc1c454 |
| `CommunicationControllerMapping`              | R23-11         | [x] Done        | 2613747d22 |
| `HwPortMapping`                               | R23-11         | [x] Done        | 7d94510497 |
| `ECUMapping`                                  | R23-11         | [x] Done        | 34bb50d75e |
| `VariableDataPrototypeInSystemInstanceRef`    | R23-11         | [x] Done        | 1b3d673dac |
| `ComponentInSystemInstanceRef`                | R23-11         | [x] Done        | b511fb85b0 |
| `PortPrototypeBlueprintInitValue`             | R23-11         | [x] Done        | 57509a2e7d |
| `PortPrototypeBlueprint`                      | R23-11         | [x] Done        | 8782a8ffe8 |
| `Keyword`                                     | R4.3.1         | [x] Done        | 4ed5a2fe2d |
| `KeywordSet`                                  | R4.3.1         | [x] Done        | a6a1d31ccc |
| `DiagnosticServiceInstance`                   | R23-11         | [x] Done        | 6b514727f9 |
| `DiagnosticServiceTable`                      | R23-11         | [x] Done        | 9bd6fadae5 |
| `DiagnosticCommonElement`                     | R23-11         | [x] Done        | e0d022b1aa |
| `DiagnosticAuthRoleProxy`                     | R23-11         | [x] Done        | 4579b43f0d |
| `DiagnosticSession`                           | R23-11         | [x] Done        | 06d4e49a26 |
| `DiagnosticSecurityLevel`                     | R23-11         | [x] Done        | f2da1338fc |
| `DiagnosticEnvironmentalCondition`            | R23-11         | [x] Done        | 5bbca5f217 |
| `DiagnosticAccessPermission`                  | R23-11         | [ ] Implemented | 9cbb4e26e7 |

## Group8

Status: **41/47** completed

| Class Name                               | Standard / XSD    | Status          | Commit ID  |
| ---------------------------------------- | ----------------- | --------------- | ---------- |
| `BindingTimeEnum`                        | R23-11            | [x] Done        | 53bf180881 |
| `XmlSpaceEnum`                           | AUTOSAR_00052.xsd | [ ] Implemented | ec544e7988 |
| `ShortNameFragment`                      | R23-11            | [x] Done        | 519d505393 |
| `MultidimensionalTime`                   | R23-11            | [x] Done        | b572582c11 |
| `LifeCyclePeriod`                        | R23-11            | [x] Done        | b572582c11 |
| `AttributeValueVariationPoint`           | R23-11            | [x] Done        | d5c96fd954 |
| `FormulaExpression`                      | R23-11            | [x] Done        | 88ed82bed3 |
| `SwSystemconstDependentFormula`          | R23-11            | [x] Done        | f05e21d49e |
| `ConditionByFormula`                     | R23-11            | [x] Done        | 18b494eba5 |
| `MixedContentForOverviewParagraph`       | R23-11            | [x] Done        | 18b494eba5 |
| `WhitespaceControlled`                   | R23-11            | [x] Done        | a78d444afb |
| `MixedContentForPlainText`               | R23-11            | [x] Done        | 4a95d1d305 |
| `MixedContentForVerbatim`                | R23-11            | [x] Done        | 74549e6a51 |
| `SlOverviewParagraph`                    | R23-11            | [x] Done        | 951209dbab |
| `MixedContentForUnitNames`               | R23-11            | [x] Done        | 3d47eb65c8 |
| `SingleLanguageUnitNames`                | R23-11            | [x] Done        | d42795c169 |
| `SwSystemconstValue`                     | R23-11            | [x] Done        | 5333bec027 |
| `PostBuildVariantCondition`              | R23-11            | [x] Done        | 5333bec027 |
| `PostBuildVariantCriterion`              | R23-11            | [ ] Pending*    | 5333bec027 |
| `PostBuildVariantCriterionValue`         | R23-11            | [x] Done        | 8af1088fd2 |
| `OffsetTimingConstraint`                 | R23-11            | [x] Done        | e305e80e2a |
| `SynchronizationTimingConstraint`        | R23-11            | [x] Done        | e305e80e2a |
| `TimingDescriptionEventChain`            | R23-11            | [x] Done        | ea1a75e5b9 |
| `AutosarOperationArgumentInstance`       | R23-11            | [x] Done        | b8cce0057f |
| `TDEventVfb`                             | R23-11            | [x] Done        | 18eb225f40 |
| `BlueprintGenerator`                     | R23-11            | [x] Done        | 246fc98452 |
| `BlueprintMapping`                       | R23-11            | [x] Done        | a6fa7b8c18 |
| `LifeCycleInfo`                          | R23-11            | [x] Done        | 5836e6eb08 |
| `LifeCycleInfoSet`                       | R23-11            | [x] Done        | 11bd9cd848 |
| `VariationPoint`                         | R23-11            | [ ] Implemented | d4fce975d6 |
| `ModeInSwcBswInstanceRef`                | AUTOSAR_00052.xsd | [ ] Implemented | 71ca6a5415 |
| `ModeInSwcInstanceRef`                   | R23-11            | [ ] Pending*    | 70dcc26975 |
| `AbstractEnumerationValueVariationPoint` | R23-11            | [x] Done        | 0518a7bca2 |
| `AbstractNumericalVariationPoint`        | R23-11            | [x] Done        | d5c96fd954 |
| `BooleanValueVariationPoint`             | R23-11            | [x] Done        | d5c96fd954 |
| `FloatValueVariationPoint`               | R23-11            | [x] Done        | d5c96fd954 |
| `IntegerValueVariationPoint`             | R23-11            | [x] Done        | d5c96fd954 |
| `LimitValueVariationPoint`               | R23-11            | [x] Done        | d5c96fd954 |
| `NumericalValueVariationPoint`           | R23-11            | [x] Done        | d5c96fd954 |
| `PositiveIntegerValueVariationPoint`     | R23-11            | [x] Done        | d5c96fd954 |
| `TimeValueValueVariationPoint`           | R23-11            | [x] Done        | d5c96fd954 |
| `UnlimitedIntegerValueVariationPoint`    | R23-11            | [x] Done        | d5c96fd954 |
| `BlueprintFormula`                       | R23-11            | [ ] Implemented | 6d8ace0288 |
| `FMConditionByFeaturesAndAttributes`     | R23-11            | [x] Done        | d69232bdf4 |
| `FMConditionByFeaturesAndSwSystemconsts` | R23-11            | [x] Done        | d69232bdf4 |
| `FMFormulaByFeaturesAndAttributes`       | R23-11            | [x] Done        | d69232bdf4 |
| `FMFormulaByFeaturesAndSwSystemconsts`   | R23-11            | [x] Done        | d69232bdf4 |

## Group9

Status: **19/28** completed

| Class Name                    | Standard / XSD    | Status          | Commit ID  |
| ----------------------------- | ----------------- | --------------- | ---------- |
| `NumericalValueSpecification` | R23-11            | [x] Done        | b16a369151 |
| `TextValueSpecification`      | R23-11            | [x] Done        | 81588f449e |
| `ConstantReference`           | R23-11            | [x] Done        | 4853348ea0 |
| `ConstantSpecification`       | R23-11            | [x] Done        | 265721a764 |
| `DataFilterTypeEnum`          | R23-11            | [x] Done        | b59bd6ebbe |
| `DataFilter`                  | R23-11            | [x] Done        | ed2a073e76 |
| `Modification`                | R23-11            | [x] Done        | 008307967e |
| `ScaleConstrValidityEnum`     | R4.3.1            | [x] Done        | 1bc8904eee |
| `UnitGroup`                   | R23-11            | [x] Done        | e7fdb07f2b |
| `SwImplPolicyEnum`            | R23-11            | [x] Done        | d6945a4c8a |
| `SwSystemconst`               | R23-11            | [ ] Pending*    | 984387dd0c |
| `ListEnum`                    | R23-11            | [x] Done        | 0623068af8 |
| `Item`                        | R23-11            | [x] Done        | cf8b43c369 |
| `TopicContentOrMsrQuery`      | R23-11            | [x] Done        | 460218682e |
| `LOverviewParagraph`          | R23-11            | [x] Done        | 764ef1c589 |
| `LPlainText`                  | R23-11            | [x] Done        | 1de91de480 |
| `LVerbatim`                   | R23-11            | [x] Done        | d616f3d1ef |
| `ChapterContent`              | R23-11            | [x] Done        | dee07d0a3a |
| `ChapterModel`                | R23-11            | [x] Done        | 6a3f858082 |
| `PrmCharContents`             | AUTOSAR_00052.xsd | [ ] Implemented | 9494a593a2 |
| `PrmCharNumericalValue`       | AUTOSAR_00052.xsd | [ ] Implemented | 2f1c852dbb |
| `PrmCharAbsTol`               | AUTOSAR_00052.xsd | [ ] Implemented | e6c467d5f8 |
| `PrmCharMinTypMax`            | AUTOSAR_00052.xsd | [ ] Implemented | 376f43f648 |
| `PrmCharNumericalContents`    | AUTOSAR_00052.xsd | [ ] Implemented | 51ded41bf8 |
| `PrmCharTextualContents`      | AUTOSAR_00052.xsd | [ ] Implemented | 83a56461a1 |
| `PrmChar`                     | AUTOSAR_00052.xsd | [ ] Implemented | 8be54a00d1 |
| `GeneralParameter`            | AUTOSAR_00052.xsd | [ ] Implemented | b622d5b424 |
| `Prms`                        | R23-11            | [x] Done        | f05d3afdfa |

## Group10

Status: **31/32** completed

| Class Name                         | Standard / XSD | Status          | Commit ID  |
| ---------------------------------- | -------------- | --------------- | ---------- |
| `DependencyUsageEnum`              | R23-11         | [x] Done        | 9a8c86ae9a |
| `ArrayImplPolicyEnum`              | R23-11         | [x] Done        | 700b032789 |
| `ApiPrincipleEnum`                 | R23-11         | [x] Done        | c6d2e83f74 |
| `ReentrancyLevelEnum`              | R23-11         | [x] Done        | 286c7c5870 |
| `ImplementationProps`              | R23-11         | [x] Done        | 3166f6e5d0 |
| `PerInstanceMemorySize`            | R23-11         | [x] Done        | df36bbb1fa |
| `SwcImplementation`                | R23-11         | [x] Done        | 6eae95f556 |
| `ImplementationDataTypeElement`    | R23-11         | [x] Done        | 8e9b2db86b |
| `ReceptionComSpecProps`            | R23-11         | [x] Done        | 0ba890ba88 |
| `CompositeNetworkRepresentation`   | R23-11         | [x] Done        | b1e81e17d6 |
| `ModeSwitchedAckRequest`           | R23-11         | [x] Done        | f587d873eb |
| `ModeSwitchReceiverComSpec`        | R23-11         | [x] Done        | 67324d240c |
| `ModeSwitchSenderComSpec`          | R23-11         | [x] Done        | 3fbf07cc78 |
| `NvProvideComSpec`                 | R23-11         | [x] Done        | a5c437cc82 |
| `NvRequireComSpec`                 | R23-11         | [x] Done        | cbdf05b372 |
| `ParameterRequireComSpec`          | R23-11         | [x] Done        | 6cf8476adb |
| `QueuedReceiverComSpec`            | R23-11         | [x] Done        | bb5804989f |
| `DataTypeMap`                      | R23-11         | [x] Done        | 0731ff4f68 |
| `EndToEndDescription`              | R23-11         | [x] Done        | d3db89bb98 |
| `ModeSwitchEventTriggeredActivity` | R23-11         | [x] Done        | 8fa7710539 |
| `AutosarVariableRef`               | R23-11         | [x] Done        | d1b9384acc |
| `RoleBasedPortAssignment`          | R23-11         | [x] Done        | f94da3dd92 |
| `AutosarParameterRef`              | R23-11         | [x] Done        | b530f7e446 |
| `NvBlockNeedsReliabilityEnum`      | R23-11         | [x] Done        | 90b381db32 |
| `NvBlockNeedsWritingPriorityEnum`  | R23-11         | [x] Done        | 5a36c87687 |
| `RamBlockStatusControlEnum`        | R23-11         | [x] Done        | 343d2af672 |
| `NvBlockDataMapping`               | R23-11         | [x] Done        | cf9621f708 |
| `BulkNvDataDescriptor`             | R23-11         | [x] Done        | 14a0a9cc5b |
| `RoleBasedDataAssignment`          | R23-11         | [x] Done        | 5989355419 |
| `InstantiationDataDefProps`        | R23-11         | [x] Done        | e2aa88eb41 |
| `NvBlockNeeds`                     | R23-11         | [x] Done        | 72d998faaa |
| `NvBlockDescriptor`                | R23-11         | [ ] Implemented | e5d43e9b06 |

## Group11

Status: **24/24** completed

| Class Name                             | Standard / XSD | Status   | Commit ID  |
| -------------------------------------- | -------------- | -------- | ---------- |
| `ModeActivationKind`                   | R23-11         | [x] Done | 1625966930 |
| `ModeDeclarationGroupPrototypeMapping` | R23-11         | [x] Done | 96e9f073a2 |
| `ModeRequestTypeMap`                   | R23-11         | [x] Done | 2b824ca5f8 |
| `ClientServerApplicationErrorMapping`  | R23-11         | [x] Done | bc933575fd |
| `ClientServerOperationMapping`         | R23-11         | [x] Done | e301de1df9 |
| `ClientServerInterfaceMapping`         | R23-11         | [x] Done | cae5a51c92 |
| `ModeInterfaceMapping`                 | R23-11         | [x] Done | a598489544 |
| `VariableAndParameterInterfaceMapping` | R23-11         | [x] Done | 0e87cc4bb9 |
| `Field`                                | R23-11         | [x] Done | d31cad4d7e |
| `AbstractProvidedPortPrototype`        | R23-11         | [x] Done | 510d31dd57 |
| `AbstractRequiredPortPrototype`        | R23-11         | [x] Done | bbacb3368c |
| `ServiceProxySwComponentType`          | R23-11         | [x] Done | 74e821ccb8 |
| `ModeGroupInAtomicSwcInstanceRef`      | R23-11         | [x] Done | cdb0951050 |
| `OperationInAtomicSwcInstanceRef`      | R23-11         | [x] Done | 5d9a9f9600 |
| `RModeInAtomicSwcInstanceRef`          | R23-11         | [x] Done | 5a3a7d14c0 |
| `TriggerInAtomicSwcInstanceRef`        | R23-11         | [x] Done | 839264b3a6 |
| `PModeGroupInAtomicSwcInstanceRef`     | R23-11         | [x] Done | f517d795f6 |
| `RModeGroupInAtomicSWCInstanceRef`     | R23-11         | [x] Done | 7dd87307dd |
| `POperationInAtomicSwcInstanceRef`     | R23-11         | [x] Done | b6b0ea8cf7 |
| `ROperationInAtomicSwcInstanceRef`     | R23-11         | [x] Done | d7c9455251 |
| `RVariableInAtomicSwcInstanceRef`      | R23-11         | [x] Done | 2014bb1a51 |
| `PTriggerInAtomicSwcTypeInstanceRef`   | R23-11         | [x] Done | dc2297cba8 |
| `PPortInCompositionInstanceRef`        | R23-11         | [x] Done | b36a560be9 |
| `RPortInCompositionInstanceRef`        | R23-11         | [x] Done | 6056133191 |

## Group12

Status: **13/15** completed

| Class Name                           | Standard / XSD    | Status          | Commit ID  |
| ------------------------------------ | ----------------- | --------------- | ---------- |
| `ParameterAccess`                    | R23-11            | [x] Done        | 3b9f111270 |
| `VariableAccessScopeEnum`            | R23-11            | [x] Done        | 12e743cc9b |
| `VariableAccess`                     | R23-11            | [x] Done        | 12e743cc9b |
| `InternalTriggeringPoint`            | R23-11            | [x] Done        | 96033eb3fe |
| `ModeAccessPoint`                    | R23-11            | [x] Done        | 543d9df4e7 |
| `ModeSwitchPoint`                    | R23-11            | [x] Done        | 1037222ee7 |
| `AsynchronousServerCallReturnsEvent` | R23-11            | [x] Done        | a706fd368b |
| `DataReceiveErrorEvent`              | R23-11            | [x] Done        | b5ead83e20 |
| `DataReceivedEvent`                  | R23-11            | [x] Done        | 5d23170856 |
| `DataSendCompletedEvent`             | R23-11            | [x] Done        | 57e1abeea2 |
| `DataWriteCompletedEvent`            | R23-11            | [x] Done        | df2a6b3a70 |
| `InternalTriggerOccurredEvent`       | R23-11            | [x] Done        | ac0bbe5799 |
| `OperationInvokedEvent`              | R23-11            | [x] Done        | e607622c82 |
| `RteEventInEcuInstanceRef`           | AUTOSAR_00052.xsd | [ ] Implemented | dd76ebd8bf |
| `VariableAccessInEcuInstanceRef`     | AUTOSAR_00052.xsd | [ ] Implemented | b52183a6b4 |

## Group13

Status: **20/23** completed

| Class Name                              | Standard / XSD    | Status          | Commit ID  |
| --------------------------------------- | ----------------- | --------------- | ---------- |
| `BswApiOptions`                         | AUTOSAR_00052.xsd | [ ] Implemented | 816c64f3d0 |
| `BswModuleCallPoint`                    | R23-11            | [x] Done        | 879aacf8c4 |
| `BswDirectCallPoint`                    | R23-11            | [x] Done        | 518ebf6a09 |
| `BswSynchronousServerCallPoint`         | R23-11            | [x] Done        | f23ec00417 |
| `BswInternalTriggeringPoint`            | R23-11            | [x] Done        | f67e3865ef |
| `BswInterruptEntity`                    | R23-11            | [x] Done        | f19be09d07 |
| `BswModeSwitchAckRequest`               | R23-11            | [x] Done        | 8d9cad6b3c |
| `BswDataReceptionPolicy`                | R23-11            | [x] Done        | 893f5df32e |
| `BswQueuedDataReceptionPolicy`          | R23-11            | [x] Done        | 254de705ea |
| `BswAsynchronousServerCallReturnsEvent` | R23-11            | [x] Done        | f2df52d4b5 |
| `BswDataReceivedEvent`                  | R23-11            | [x] Done        | e316f1e6ea |
| `BswInternalTriggerOccurredEvent`       | R23-11            | [x] Done        | caffd21921 |
| `BswModeManagerErrorEvent`              | R23-11            | [x] Done        | 91083c1916 |
| `BswModeSwitchedAckEvent`               | R23-11            | [x] Done        | a250dbe4b5 |
| `BswTimingEvent`                        | R23-11            | [x] Done        | 361ab10d5e |
| `BswEntryRelationshipEnum`              | R23-11            | [x] Done        | ff1903b513 |
| `BswEntryRelationship`                  | R23-11            | [x] Done        | 1872edcae1 |
| `BswEntryRelationshipSet`               | R23-11            | [ ] Pending*    | cdbfc4ebf0 |
| `BswModuleClientServerEntry`            | R23-11            | [x] Done        | f57417a6a2 |
| `BswModuleDependency`                   | R23-11            | [ ] Implemented | 7686874a67 |
| `SwcBswRunnableMapping`                 | R23-11            | [x] Done        | 4f1681d55f |
| `SwcBswSynchronizedModeGroupPrototype`  | R23-11            | [x] Done        | d024ea8472 |
| `SwcBswSynchronizedTrigger`             | R23-11            | [x] Done        | c7756e2bea |

## Group14

Status: **23/25** completed

| Class Name                                 | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------ | -------------- | --------------- | ---------- |
| `DiagnosticAudienceEnum`                   | R23-11         | [x] Done        | 80d64e8f15 |
| `DiagnosticClearDtcNotificationEnum`       | R23-11         | [x] Done        | 2415d2157a |
| `DiagnosticProcessingStyleEnum`            | R23-11         | [x] Done        | d07b0d0144 |
| `DiagnosticRoutineTypeEnum`                | R23-11         | [x] Done        | f9dc536d57 |
| `DiagnosticServiceRequestCallbackTypeEnum` | R23-11         | [x] Done        | 77c7312cc8 |
| `DiagnosticValueAccessEnum`                | R23-11         | [x] Done        | 85e9c3f3be |
| `DtcFormatTypeEnum`                        | R4.3.1         | [x] Done        | f376d8339f |
| `DtcKindEnum`                              | R4.3.1         | [x] Done        | 8b62eec625 |
| `ServiceDiagnosticRelevanceEnum`           | R23-11         | [x] Done        | da3a2d3532 |
| `DiagnosticCapabilityElement`              | R23-11         | [x] Done        | caf7dc3419 |
| `DiagnosticCommunicationManagerNeeds`      | R23-11         | [x] Done        | 8c487102b9 |
| `DiagnosticEventInfoNeeds`                 | R23-11         | [ ] Implemented | 99f3db39c4 |
| `DiagnosticRoutineNeeds`                   | R23-11         | [x] Done        | 9f1a4310b7 |
| `DiagnosticValueNeeds`                     | R23-11         | [x] Done        | 475d150577 |
| `DtcStatusChangeNotificationNeeds`         | R23-11         | [x] Done        | 89407b6f0f |
| `CryptoServiceNeeds`                       | R23-11         | [x] Done        | bea3457ed5 |
| `DiagEventDebounceCounterBased`            | R23-11         | [x] Done        | f41b486233 |
| `SignalServiceTranslationElementProps`     | R23-11         | [x] Done        | 8b6384cb3f |
| `DiagnosticServiceClass`                   | R23-11         | [ ] Implemented | d19685ff4f |
| `DiagnosticJumpToBootLoaderEnum`           | R23-11         | [x] Done        | d901d9ee70 |
| `DiagnosticLogicalOperatorEnum`            | R23-11         | [x] Done        | a70421898e |
| `DiagnosticEnvConditionFormulaPart`        | R23-11         | [x] Done        | 66e22b5a41 |
| `DiagnosticEnvConditionFormula`            | R23-11         | [x] Done        | 9f4e1849ac |
| `DiagnosticEnvCompareCondition`            | R23-11         | [x] Done        | e2c6fe29bb |
| `DiagnosticEnvModeElement`                 | R23-11         | [x] Done        | 513c78a4a8 |

## Group15

Status: **23/24** completed

| Class Name                    | Standard / XSD    | Status          | Commit ID  |
| ----------------------------- | ----------------- | --------------- | ---------- |
| `CommunicationDirectionType`  | R23-11            | [x] Done        | 7aa197e046 |
| `TransferPropertyEnum`        | R23-11            | [x] Done        | f3a9dc08dd |
| `MultiplexedPart`             | R23-11            | [x] Done        | 9ed9d78782 |
| `DynamicPart`                 | R23-11            | [x] Done        | 82138518f9 |
| `SegmentPosition`             | R23-11            | [x] Done        | 6c2d8befb2 |
| `ISignalPort`                 | R23-11            | [x] Done        | 7a508bea29 |
| `ISignalIPduGroup`            | R23-11            | [x] Done        | 4658ff431a |
| `MultiplexedIPdu`             | R23-11            | [x] Done        | 2c2e102933 |
| `TriggerMode`                 | R23-11            | [x] Done        | 2c2e102933 |
| `SecuredIPdu`                 | R23-11            | [x] Done        | 2c2e102933 |
| `SecuredPduHeaderEnum`        | R23-11            | [x] Done        | 2c2e102933 |
| `UserDefinedIPdu`             | R23-11            | [x] Done        | 2c2e102933 |
| `UserDefinedPdu`              | R23-11            | [x] Done        | 2c2e102933 |
| `SystemSignal`                | R23-11            | [x] Done        | 7828064475 |
| `TimeRangeType`               | R23-11            | [x] Done        | 7aa197e046 |
| `TimeRangeTypeTolerance`      | AUTOSAR_00052.xsd | [ ] Implemented | ba8d04cbb4 |
| `TransmissionModeCondition`   | R23-11            | [x] Done        | 7a7ff3c5af |
| `TriggerIPduSendCondition`    | R23-11            | [x] Done        | d2dbe59bf6 |
| `CyclicTiming`                | R23-11            | [x] Done        | 7aa197e046 |
| `EventControlledTiming`       | R23-11            | [x] Done        | 1649678501 |
| `FlexrayChannelName`          | R23-11            | [x] Done        | f4ffa771cf |
| `PncGatewayTypeEnum`          | R23-11            | [x] Done        | f4ffa771cf |
| `TransmissionModeTiming`      | R23-11            | [x] Done        | f4ffa771cf |
| `TransmissionModeDeclaration` | R23-11            | [x] Done        | f4ffa771cf |

## Group16

Status: **27/29** completed

| Class Name                              | Standard / XSD    | Status          | Commit ID  |
| --------------------------------------- | ----------------- | --------------- | ---------- |
| `RuntimeAddressConfigurationEnum`       | R4.3.1            | [x] Done        | f24d8b53ba |
| `IpAddressKeepEnum`                     | R23-11            | [x] Done        | 161a1b8215 |
| `Ipv6AddressSourceEnum`                 | R23-11            | [x] Done        | a8fad12113 |
| `Ipv4AddressSourceEnum`                 | R23-11            | [x] Done        | 8c0771cafd |
| `DoIpEntity`                            | R23-11            | [x] Done        | a20bd931eb |
| `TpPort`                                | R23-11            | [x] Done        | 0f6b1c9bfd |
| `InitialSdDelayConfig`                  | R23-11            | [x] Done        | 84dc59b646 |
| `EthernetPriorityRegeneration`          | R23-11            | [x] Done        | a513bd3ec3 |
| `TimeSyncServerConfiguration`           | R23-11            | [x] Done        | 155cc2f7f9 |
| `CouplingPortAbstractShaper`            | AUTOSAR_00052.xsd | [ ] Implemented | f02e111f65 |
| `CouplingPortAsynchronousTrafficShaper` | R23-11            | [x] Done        | 929cee7081 |
| `CouplingPortCreditBasedShaper`         | R23-11            | [x] Done        | 929cee7081 |
| `MacMulticastGroup`                     | R23-11            | [x] Done        | 9ee3f1b66a |
| `IPSecConfig`                           | R23-11            | [x] Done        | d75eb10bff |
| `NetworkEndpoint`                       | R23-11            | [x] Done        | 84587c11f6 |
| `VlanConfig`                            | R23-11            | [x] Done        | eb32bcdeea |
| `Ipv4Configuration`                     | R23-11            | [x] Done        | dcebacccb1 |
| `GenericTp`                             | R23-11            | [x] Done        | 627b5c3a94 |
| `TcpTp`                                 | R23-11            | [x] Done        | c59e3404da |
| `UdpTp`                                 | R23-11            | [x] Done        | 5336dd0eae |
| `PduCollectionSemanticsEnum`            | R23-11            | [x] Done        | 5d4adec228 |
| `SocketConnectionIpduIdentifier`        | R4.3.1            | [ ] Implemented | c02cad3bb9 |
| `SocketConnectionBundle`                | R4.3.1            | [x] Done        | 01f37f105c |
| `RequestResponseDelay`                  | R23-11            | [x] Done        | 1c556f35b4 |
| `SdServerConfig`                        | R4.3.1            | [x] Done        | f509df9d94 |
| `TcpOptionFilterList`                   | R23-11            | [x] Done        | fd11862858 |
| `TcpOptionFilterSet`                    | R23-11            | [x] Done        | 4b1494b6d2 |
| `IPv6ExtHeaderFilterList`               | R23-11            | [x] Done        | d8127416ac |
| `TimeSynchronization`                   | R23-11            | [x] Done        | f4a1df5bcb |

## Group17

Status: **25/26** completed

| Class Name                                 | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------ | -------------- | --------------- | ---------- |
| `CanClusterBusOffRecovery`                 | R23-11         | [x] Done        | 9c4a146ff0 |
| `CanCommunicationConnector`                | R23-11         | [x] Done        | 6e9794500d |
| `CanControllerConfiguration`               | R23-11         | [x] Done        | 5de9869ed6 |
| `CanControllerConfigurationRequirements`   | R23-11         | [x] Done        | cd843bee26 |
| `CanControllerFdConfigurationRequirements` | R23-11         | [x] Done        | a115435650 |
| `ResumePosition`                           | R23-11         | [x] Done        | 40c0abb9b1 |
| `ApplicationEntry`                         | R23-11         | [x] Done        | 8a6c27cb1c |
| `LinScheduleTable`                         | R23-11         | [x] Done        | 0215ceb16a |
| `RunMode`                                  | R23-11         | [x] Done        | 0215ceb16a |
| `LinCommunicationConnector`                | R23-11         | [x] Done        | da0534323b |
| `FlexrayFrameTriggering`                   | R23-11         | [x] Done        | 3ab64d2b03 |
| `FlexrayAbsolutelyScheduledTiming`         | R23-11         | [x] Done        | 3ab64d2b03 |
| `FlexrayCommunicationConnector`            | R23-11         | [ ] Implemented | 73bba1d58a |
| `FlexrayCommunicationController`           | R23-11         | [x] Done        | 0c1ff9a927 |
| `FlexrayPhysicalChannel`                   | R23-11         | [x] Done        | 7774a8ec9b |
| `DataMapping`                              | R23-11         | [x] Done        | dc0553786f |
| `IndexedArrayElement`                      | R23-11         | [x] Done        | 9eb93f743f |
| `SenderRecRecordElementMapping`            | R23-11         | [x] Done        | dc019f9575 |
| `SenderRecRecordTypeMapping`               | R23-11         | [x] Done        | abbfc40109 |
| `SenderReceiverToSignalMapping`            | R23-11         | [x] Done        | 44442b8b6a |
| `SenderReceiverToSignalGroupMapping`       | R23-11         | [x] Done        | f921dd6fb4 |
| `DefaultValueElement`                      | R23-11         | [x] Done        | 721cca6400 |
| `FrameMapping`                             | R23-11         | [x] Done        | a5f62ee06d |
| `ISignalMapping`                           | R23-11         | [x] Done        | ba0f1a12a8 |
| `TargetIPduRef`                            | R23-11         | [x] Done        | 4d2c155383 |
| `Gateway`                                  | R23-11         | [x] Done        | a00d99f993 |

## Group18

Status: **9/17** completed

| Class Name                                  | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------- | -------------- | --------------- | ---------- |
| `NmEcu`                                     | R23-11         | [ ] Implemented | c5eafef533 |
| `CanNmCluster`                              | R23-11         | [ ] Implemented | 97b3ffb12e |
| `UdpNmCluster`                              | R23-11         | [ ] Implemented | c32d27a505 |
| `CanNmNode`                                 | R23-11         | [ ] Implemented | 3d406b5e98 |
| `UdpNmNode`                                 | R23-11         | [x] Done        | f933ce83ac |
| `CanNmClusterCoupling`                      | R23-11         | [x] Done        | 8561fbb806 |
| `UdpNmClusterCoupling`                      | R23-11         | [ ] Implemented | a1ffa0b85a |
| `FlexrayNmClusterCoupling`                  | R23-11         | [ ] Implemented | 50b09ee73b |
| `SecOcCryptoServiceMapping`                 | R23-11         | [x] Done        | eec98574a9 |
| `EndToEndTransformationISignalProps`        | R23-11         | [x] Done        | 4c91e36810 |
| `TpAddress`                                 | R23-11         | [x] Done        | cedb8f8498 |
| `LinTpConnection`                           | R23-11         | [ ] Implemented | fa26bba13a |
| `EndToEndProtectionISignalIPdu`             | R23-11         | [x] Done        | 7426eaaa52 |
| `SwcToEcuMapping`                           | R23-11         | [ ] Implemented | fc5c1e2c39 |
| `ApplicationPartitionToEcuPartitionMapping` | R23-11         | [x] Done        | baccb40d25 |
| `SwcToImplMapping`                          | R23-11         | [x] Done        | 7fbdba572b |
| `AppOsTaskProxyToEcuTaskProxyMapping`       | R23-11         | [x] Done        | 860f23a95c |

## Group19

Status: **16/17** completed

| Class Name                       | Standard / XSD    | Status          | Commit ID  |
| -------------------------------- | ----------------- | --------------- | ---------- |
| `ConfigReferenceValue`           | R3.2.3            | [x] Done        | 7ed4c9a4a4 |
| `EcucValueCollection`            | R23-11            | [x] Done        | b65b2313a2 |
| `ConfigurationVariant`           | R3.2.3            | [x] Done        | 0d9b523a22 |
| `ModuleConfiguration`            | R3.2.3            | [x] Done        | 5cedb145b9 |
| `EcucConfigurationClassEnum`     | R23-11            | [x] Done        | eb890b899c |
| `EcucScopeEnum`                  | R23-11            | [x] Done        | 096c9544fc |
| `EcucDestinationUriDefRefType`   | AUTOSAR_00052.xsd | [ ] Implemented | 7047c575f7 |
| `EcucBooleanParamDef`            | R23-11            | [x] Done        | b40b99238a |
| `EcucFloatParamDef`              | R23-11            | [x] Done        | 454e47206b |
| `EcucForeignReferenceDef`        | R23-11            | [x] Done        | 958007001d |
| `EcucLinkerSymbolDef`            | R23-11            | [x] Done        | 776f61b1df |
| `EcucReferenceDef`               | R23-11            | [x] Done        | 0d45067479 |
| `EcucSymbolicNameReferenceDef`   | R4.3.1            | [x] Done        | 0d45067479 |
| `EcucUriReferenceDef`            | R23-11            | [x] Done        | 0d45067479 |
| `EcucConditionFormula`           | R23-11            | [x] Done        | 86096857ad |
| `EcucParameterDerivationFormula` | R23-11            | [x] Done        | 16bd8cd3d0 |
| `EcucQueryExpression`            | R23-11            | [x] Done        | a6ca958629 |

## Group20

Status: **12/29** completed

| Class Name                         | Standard / XSD    | Status          | Commit ID  |
| ---------------------------------- | ----------------- | --------------- | ---------- |
| `DoIpLogicAddress`                 | R23-11            | [x] Done        | 20e0dbf1db |
| `DoIpTpConnection`                 | R23-11            | [x] Done        | b71da200f5 |
| `CryptoKeySlotTypeEnum`            | AUTOSAR_00052.xsd | [ ] Implemented | cda30aac65 |
| `CryptoObjectTypeEnum`             | AUTOSAR_00052.xsd | [ ] Implemented | 4ee3d9b33c |
| `CryptoKeySlotAllowedModification` | AUTOSAR_00052.xsd | [ ] Implemented | 1b9c5d5f92 |
| `CryptoKeySlotContentAllowedUsage` | AUTOSAR_00052.xsd | [ ] Implemented | 0b871a8e8c |
| `DataLinkLayerRule`                | AUTOSAR_00052.xsd | [ ] Implemented | e65b8c621c |
| `NetworkLayerRule`                 | AUTOSAR_00052.xsd | [ ] Implemented | 68f8744c75 |
| `TransportLayerRule`               | AUTOSAR_00052.xsd | [ ] Implemented | 39d8f23c1d |
| `PayloadBytePatternRule`           | AUTOSAR_00052.xsd | [ ] Implemented | d77a6727fc |
| `SomeipProtocolRule`               | AUTOSAR_00052.xsd | [ ] Implemented | ebb82db445 |
| `SomeipSdRule`                     | AUTOSAR_00052.xsd | [ ] Implemented | 16c6ec4955 |
| `DoIpRule`                         | AUTOSAR_00052.xsd | [ ] Implemented | e1ebf1c4c5 |
| `MemorySection`                    | R23-11            | [x] Done        | 6d92ecd979 |
| `SectionNamePrefix`                | R23-11            | [x] Done        | bc26545b98 |
| `HardwareConfiguration`            | R23-11            | [x] Done        | 3f0dca5050 |
| `SoftwareContext`                  | R23-11            | [x] Done        | 45cf952f36 |
| `SoAdRoutingGroup`                 | R23-11            | [x] Done        | 24f9dd86bd |
| `StackUsage`                       | R23-11            | [x] Done        | 85a243308b |
| `MeasuredStackUsage`               | R23-11            | [x] Done        | 05f494e759 |
| `RoughEstimateStackUsage`          | R23-11            | [x] Done        | 575bb536fe |
| `WorstCaseStackUsage`              | R23-11            | [x] Done        | 5692e873a3 |
| `MacAddressString`                 | R23-11            | [x] Done        | 8b633b6dd3 |
| `PayloadBytePatternRulePart`       | AUTOSAR_00052.xsd | [ ] Implemented | 0cc195ce8e |
| `TcpRule`                          | AUTOSAR_00052.xsd | [ ] Implemented | 06d3147f65 |
| `IcmpRule`                         | AUTOSAR_00052.xsd | [ ] Implemented | c839e30e0e |
| `Ipv4Rule`                         | AUTOSAR_00052.xsd | [ ] Implemented | 817cf1a5de |
| `Ipv6Rule`                         | AUTOSAR_00052.xsd | [ ] Implemented | 38bc83357c |
| `UdpRule`                          | AUTOSAR_00052.xsd | [ ] Implemented | c871945ce1 |

## Group21

Status: **54/59** completed

| Class Name                           | Standard / XSD | Status       | Commit ID  |
| ------------------------------------ | -------------- | ------------ | ---------- |
| `Identifier`                         | R23-11         | [x] Done     | 6336d00e15 |
| `LLongName`                          | R23-11         | [x] Done     | c09bc8067d |
| `MixedContentForLongName`            | R23-11         | [x] Done     | fdc7811f86 |
| `Referrable`                         | R23-11         | [x] Done     | 4e60d3a344 |
| `ReferrableSubtypesEnum`             | R23-11         | [x] Done     | a097cb3d4f |
| `SdgDef`                             | R23-11         | [x] Done     | c7d3958065 |
| `SdgElementWithGid`                  | R23-11         | [x] Done     | f7d552948b |
| `SdgClass`                           | R23-11         | [ ] Pending* | cfa7402dec |
| `SdgAttribute`                       | R23-11         | [x] Done     | 41952ae2fd |
| `SdgAbstractPrimitiveAttribute`      | R23-11         | [x] Done     | 1b8f818050 |
| `SdgPrimitiveAttribute`              | R23-11         | [x] Done     | 1297ebe97b |
| `SdgPrimitiveAttributeWithVariation` | R23-11         | [ ] Pending* | e8e6234b2d |
| `SdgAggregationWithVariation`        | R23-11         | [ ] Pending* | 207e9e3241 |
| `SdgReference`                       | R23-11         | [x] Done     | e9ff581c2c |
| `SdgAbstractForeignReference`        | R23-11         | [x] Done     | 47b29adc7d |
| `SdgForeignReference`                | R23-11         | [x] Done     | 13929a0060 |
| `SdgForeignReferenceWithVariation`   | R23-11         | [ ] Pending* | b9f42c0d6e |
| `MetaClassName`                      | R23-11         | [x] Done     | a8f36cd56b |
| `AbstractValueRestriction`           | R23-11         | [x] Done     | 638ddf100c |
| `AbstractVariationRestriction`       | R23-11         | [x] Done     | 731dacd640 |
| `FullBindingTimeEnum`                | R23-11         | [x] Done     | fdd8e3841d |
| `CIdentifier`                        | R23-11         | [x] Done     | 8467b508ba |
| `CIdentifierWithIndex`               | R23-11         | [x] Done     | a81628868d |
| `CategoryString`                     | R23-11         | [x] Done     | 0608c23528 |
| `DateTime`                           | R23-11         | [x] Done     | ca33022d0b |
| `DiagRequirementIdString`            | R23-11         | [x] Done     | 14d04253a4 |
| `Ip4AddressString`                   | R23-11         | [x] Done     | 6262697a38 |
| `Ip6AddressString`                   | R23-11         | [x] Done     | 9abf35e87e |
| `McdIdentifier`                      | R23-11         | [x] Done     | 44ba9b8654 |
| `RegularExpression`                  | R23-11         | [x] Done     | 50da7d5e2a |
| `RevisionLabelString`                | R23-11         | [x] Done     | 2b739f4066 |
| `StrongRevisionLabelString`          | R23-11         | [x] Done     | 953a92b70d |
| `SymbolString`                       | R23-11         | [x] Done     | cd5f8c7ace |
| `UriString`                          | R23-11         | [x] Done     | 932196e6c6 |
| `VerbatimStringPlain`                | R23-11         | [x] Done     | afa307b282 |
| `CseCodeType`                        | R23-11         | [x] Done     | 33e3524e31 |
| `EvaluatedVariantSet`                | R23-11         | [x] Done     | 2497bb0d7f |
| `PredefinedVariant`                  | R23-11         | [x] Done     | f3c6350ab5 |
| `DocumentationBlock`                 | R23-11         | [x] Done     | 7edaa72c74 |
| `MultiLanguageVerbatim`              | R23-11         | [x] Done     | e3087c471e |
| `List`                               | R23-11         | [x] Done     | dbf3446b07 |
| `LabeledList`                        | R23-11         | [x] Done     | 0a6cf6b09d |
| `LabeledItem`                        | R23-11         | [x] Done     | b414c541ec |
| `IndentSample`                       | R23-11         | [x] Done     | 6d7514db32 |
| `ItemLabelPosEnum`                   | R23-11         | [x] Done     | b207c8f910 |
| `DefList`                            | R23-11         | [x] Done     | 2e0c250abe |
| `DefItem`                            | R23-11         | [ ] Pending* | 6305ab39b4 |
| `MlFormula`                          | R23-11         | [x] Done     | dfa614ebb7 |
| `Note`                               | R23-11         | [x] Done     | a97985b777 |
| `NoteTypeEnum`                       | R23-11         | [x] Done     | 056015f057 |
| `Traceable`                          | R23-11         | [x] Done     | 842b840835 |
| `EmphasisText`                       | R23-11         | [x] Done     | 9690fd4ba9 |
| `ExtIdClassEnum`                     | R23-11         | [x] Done     | 3e2f765316 |
| `IndexEntry`                         | R23-11         | [x] Done     | 5f586df14c |
| `Superscript`                        | R23-11         | [x] Done     | 150aff5acf |
| `Tt`                                 | R23-11         | [x] Done     | 8e22590f3d |
| `EEnumFont`                          | R23-11         | [x] Done     | ef95741467 |
| `EEnum`                              | R23-11         | [x] Done     | 98f5842753 |
| `DocumentationContext`               | R23-11         | [x] Done     | 3fb4aa869c |

## Group22

Status: **63/74** completed

| Class Name                             | Standard / XSD | Status          | Commit ID  |
| -------------------------------------- | -------------- | --------------- | ---------- |
| `AnyInstanceRef`                       | R23-11         | [x] Done        | c7880fd7ac |
| `Chapter`                              | R23-11         | [ ] Pending*    | bfaef7d30e |
| `PredefinedChapter`                    | R23-11         | [x] Done        | 0af25ab2e5 |
| `FloatEnum`                            | R23-11         | [x] Done        | 1649678501 |
| `Topic1`                               | R23-11         | [x] Done        | 948fa1096b |
| `TopicOrMsrQuery`                      | R23-11         | [x] Done        | 75eaee6e46 |
| `ChapterOrMsrQuery`                    | R23-11         | [x] Done        | 53f6d29561 |
| `MsrQueryProps`                        | R23-11         | [x] Done        | 7f2d943237 |
| `MsrQueryArg`                          | R23-11         | [x] Done        | 4566d4d4f7 |
| `MultiLanguageOverviewParagraph`       | R23-11         | [x] Done        | 8294e5eeab |
| `PgwideEnum`                           | R23-11         | [x] Done        | 1649678501 |
| `MultiLanguagePlainText`               | R23-11         | [x] Done        | 53af1b9a63 |
| `LanguageSpecific`                     | R23-11         | [x] Done        | 4566d4d4f7 |
| `LEnum`                                | R23-11         | [x] Done        | 4566d4d4f7 |
| `AclPermission`                        | R23-11         | [ ] Pending*    | 98b8e859a6 |
| `AclObjectSet`                         | R23-11         | [ ] Implemented | dfa3b7fe4c |
| `AclOperation`                         | R23-11         | [ ] Pending*    | f92ac0b7e1 |
| `AclRole`                              | R23-11         | [ ] Pending*    | 8d5c387889 |
| `AclScopeEnum`                         | R23-11         | [x] Done        | dfa53c4352 |
| `LifeCycleStateDefinitionGroup`        | R23-11         | [ ] Pending*    | 0c87fdbee4 |
| `LifeCycleState`                       | R23-11         | [ ] Pending*    | 8f363946f9 |
| `ViewMapSet`                           | R23-11         | [x] Done        | e1545de7b3 |
| `ViewMap`                              | R23-11         | [x] Done        | 92ba51c0c1 |
| `BswModuleDescription`                 | R23-11         | [ ] Implemented | 813d532890 |
| `BswModuleEntry`                       | R23-11         | [x] Done        | f2031b304f |
| `BswEntryKindEnum`                     | R23-11         | [x] Done        | 037ebab46a |
| `BswExecutionContext`                  | R23-11         | [x] Done        | 743569b7f6 |
| `BswCallType`                          | R23-11         | [x] Done        | 260a149c35 |
| `SwServiceArg`                         | R23-11         | [x] Done        | 545a9b0622 |
| `SwPointerTargetProps`                 | R23-11         | [x] Done        | c746333e24 |
| `ArgumentDirectionEnum`                | R23-11         | [x] Done        | 8b7ab62280 |
| `ModeDeclarationGroup`                 | R23-11         | [x] Done        | e3d79f89ca |
| `ModeDeclaration`                      | R23-11         | [x] Done        | e3d79f89ca |
| `ModeTransition`                       | R23-11         | [x] Done        | e3d79f89ca |
| `ModeErrorBehavior`                    | R23-11         | [x] Done        | e3d79f89ca |
| `ModeErrorReactionPolicyEnum`          | R23-11         | [x] Done        | e3d79f89ca |
| `AccessCountSet`                       | R23-11         | [x] Done        | e3d1262da1 |
| `AccessCount`                          | R23-11         | [x] Done        | e3d1262da1 |
| `AbstractAccessPoint`                  | R23-11         | [x] Done        | e3d1262da1 |
| `InternalBehavior`                     | R23-11         | [x] Done        | 68e390b39e |
| `ExecutableEntity`                     | R23-11         | [ ] Implemented | 88b336bfe9 |
| `BswModuleEntity`                      | R23-11         | [ ] Implemented | 88b336bfe9 |
| `BswCalledEntity`                      | R23-11         | [x] Done        | bd96645681 |
| `BswSchedulableEntity`                 | R23-11         | [x] Done        | d2e2d7903d |
| `BswInterruptCategory`                 | R23-11         | [x] Done        | 87a572d24b |
| `BswAsynchronousServerCallPoint`       | R23-11         | [x] Done        | 80c7276bff |
| `BswAsynchronousServerCallResultPoint` | R23-11         | [x] Done        | e1150436c3 |
| `BswVariableAccess`                    | R23-11         | [x] Done        | d4d386b5c4 |
| `ExclusiveArea`                        | R23-11         | [x] Done        | aae3890b67 |
| `BswExclusiveAreaPolicy`               | R23-11         | [x] Done        | eb307c9898 |
| `ExclusiveAreaNestingOrder`            | R23-11         | [x] Done        | af5498712f |
| `BswSchedulerNamePrefix`               | R23-11         | [x] Done        | 2a4f60c8c4 |
| `BswEvent`                             | R23-11         | [x] Done        | af5498712f |
| `BswScheduleEvent`                     | R23-11         | [x] Done        | 46ce237162 |
| `BswInterruptEvent`                    | R23-11         | [x] Done        | acf1e772ac |
| `BswBackgroundEvent`                   | R23-11         | [x] Done        | 584344d2e4 |
| `BswOsTaskExecutionEvent`              | R23-11         | [x] Done        | 2b4b89810a |
| `BswExternalTriggerOccurredEvent`      | R23-11         | [x] Done        | a52b41da2c |
| `BswModeSwitchEvent`                   | R23-11         | [x] Done        | af5498712f |
| `BswOperationInvokedEvent`             | R23-11         | [x] Done        | dc465f6b33 |
| `BswTriggerDirectImplementation`       | R23-11         | [x] Done        | 0626aec9ca |
| `BswModeSenderPolicy`                  | R23-11         | [x] Done        | af6d69bbfa |
| `BswModeReceiverPolicy`                | R23-11         | [x] Done        | 2b15f92b16 |
| `ParameterDataPrototype`               | R23-11         | [x] Done        | 70ce06f500 |
| `BswDistinguishedPartition`            | R23-11         | [x] Done        | 80d341994f |
| `BswImplementation`                    | R23-11         | [ ] Implemented | 46ce237162 |
| `AutosarEngineeringObject`             | R23-11         | [x] Done        | e485a5bcb2 |
| `AlignmentType`                        | R23-11         | [x] Done        | 6133a30b31 |
| `SwAddrMethod`                         | R23-11         | [x] Done        | 70ce06f500 |
| `MemoryAllocationKeywordPolicyType`    | R23-11         | [x] Done        | 70ce06f500 |
| `SectionInitializationPolicyType`      | R23-11         | [x] Done        | 70ce06f500 |
| `MemorySectionType`                    | R23-11         | [x] Done        | 70ce06f500 |
| `HeapUsage`                            | R23-11         | [x] Done        | a55d2092d0 |
| `WorstCaseHeapUsage`                   | R23-11         | [x] Done        | a55d2092d0 |

## Group23

Status: **66/75** completed

| Class Name                                        | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------------- | -------------- | --------------- | ---------- |
| `MeasuredHeapUsage`                               | R23-11         | [x] Done        | dc01a58a50 |
| `RoughEstimateHeapUsage`                          | R23-11         | [x] Done        | dc01a58a50 |
| `ExecutionTime`                                   | R23-11         | [x] Done        | dc01a58a50 |
| `MemorySectionLocation`                           | R23-11         | [x] Done        | dc01a58a50 |
| `AnalyzedExecutionTime`                           | R23-11         | [x] Done        | dc01a58a50 |
| `MeasuredExecutionTime`                           | R23-11         | [x] Done        | dc01a58a50 |
| `SimulatedExecutionTime`                          | R23-11         | [x] Done        | dc01a58a50 |
| `RoughEstimateOfExecutionTime`                    | R23-11         | [x] Done        | dc01a58a50 |
| `McSupportData`                                   | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `AliasNameSet`                                    | R23-11         | [ ] Implemented | fdcd87110f |
| `AliasNameAssignment`                             | R23-11         | [x] Done        | fdcd87110f |
| `McDataInstance`                                  | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `McSwEmulationMethodSupport`                      | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `McParameterElementGroup`                         | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `ImplementationElementInParameterInstanceRef`     | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `McFunction`                                      | R23-11         | [ ] Implemented | e3b602904a |
| `McFunctionDataRefSet`                            | R23-11         | [x] Done        | e3b602904a |
| `McGroup`                                         | R23-11         | [x] Done        | fe2e714841 |
| `McGroupDataRefSet`                               | R23-11         | [x] Done        | fe2e714841 |
| `McDataAccessDetails`                             | R23-11         | [x] Done        | 12970d1222 |
| `RptSupportData`                                  | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptSwPrototypingAccess`                          | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptComponent`                                    | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptExecutableEntity`                             | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptExecutableEntityEvent`                        | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptImplPolicy`                                   | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptEnablerImplTypeEnum`                          | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptPreparationEnum`                              | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptExecutableEntityProperties`                   | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptExecutionControlEnum`                         | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptServicePointEnum`                             | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptExecutionContext`                             | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptAccessEnum`                                   | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `RptServicePoint`                                 | R23-11         | [x] Done        | 4e4c0b8ca6 |
| `ServiceDependency`                               | R23-11         | [x] Done        | 3f39ed1e47 |
| `BswServiceDependency`                            | R23-11         | [x] Done        | 16ed72ebe2 |
| `RoleBasedBswModuleEntryAssignment`               | R23-11         | [x] Done        | 16ed72ebe2 |
| `RoleBasedDataTypeAssignment`                     | R23-11         | [x] Done        | 98ada7cb9e |
| `MaxCommModeEnum`                                 | R23-11         | [x] Done        | 97bc6fa076 |
| `SupervisedEntityNeeds`                           | R23-11         | [x] Done        | 97bc6fa076 |
| `ComMgrUserNeeds`                                 | R23-11         | [x] Done        | 97bc6fa076 |
| `DoIpServiceNeeds`                                | R23-11         | [x] Done        | ed19e28c58 |
| `DiagnosticIoControlNeeds`                        | R23-11         | [ ] Implemented | 21bb1840e1 |
| `DiagnosticEventNeeds`                            | R23-11         | [ ] Implemented | 30ed84fd9e |
| `DiagEventDebounceTimeBased`                      | R23-11         | [x] Done        | eb9e198676 |
| `ErrorTracerNeeds`                                | R23-11         | [x] Done        | 8d3c14f9ce |
| `TracedFailure`                                   | R23-11         | [x] Done        | 8d3c14f9ce |
| `DevelopmentError`                                | R23-11         | [x] Done        | 8d3c14f9ce |
| `RuntimeError`                                    | R23-11         | [x] Done        | 8d3c14f9ce |
| `DiagnosticDataIdentifier`                        | R23-11         | [x] Done        | c2b240c786 |
| `DiagnosticDynamicDataIdentifier`                 | R23-11         | [x] Done        | 0c273e83f6 |
| `DiagnosticAbstractDataIdentifier`                | R23-11         | [x] Done        | 41b6041330 |
| `DiagnosticParameter`                             | R23-11         | [x] Done        | d3d99786e6 |
| `DiagnosticParameterElement`                      | R23-11         | [ ] Pending*    | ce1d504e34 |
| `DiagnosticParameterIdent`                        | R23-11         | [ ] Pending*    | 097301c776 |
| `DiagnosticAbstractParameter`                     | R23-11         | [x] Done        | 59a05fadb1 |
| `DiagnosticDataElement`                           | R23-11         | [ ] Pending*    | 38af8d9723 |
| `DiagnosticContributionSet`                       | R23-11         | [ ] Implemented | 2d069e6182 |
| `DiagnosticProtocol`                              | R23-11         | [x] Done        | 0794b07002 |
| `TpConnectionIdent`                               | R23-11         | [x] Done        | 99f16acc57 |
| `DiagnosticCommonProps`                           | R23-11         | [ ] Implemented | bf46388bdf |
| `DiagnosticOccurrenceCounterProcessingEnum`       | R23-11         | [x] Done        | fd440f5c79 |
| `DiagnosticTypeOfDtcSupportedEnum`                | R23-11         | [x] Done        | 4b7d1d2779 |
| `DiagnosticEventCombinationBehaviorEnum`          | R23-11         | [x] Done        | 6551f74f21 |
| `DiagnosticEventCombinationReportingBehaviorEnum` | R23-11         | [x] Done        | 6fc691b221 |
| `DiagnosticCustomServiceInstance`                 | R23-11         | [x] Done        | eaaa35969b |
| `DiagnosticCustomServiceClass`                    | R23-11         | [x] Done        | 9ec705dd3d |
| `DiagnosticAuthRole`                              | R23-11         | [x] Done        | 4bbe50304e |
| `DiagnosticCompareTypeEnum`                       | R23-11         | [x] Done        | 6c2bc4a2ee |
| `DiagnosticEnvDataCondition`                      | R23-11         | [x] Done        | 27088a4207 |
| `DiagnosticEnvDataElementCondition`               | R23-11         | [x] Done        | 7530d95780 |
| `DiagnosticEnvModeCondition`                      | R23-11         | [x] Done        | 8c3d4efc43 |
| `DiagnosticEnvSwcModeElement`                     | R23-11         | [x] Done        | d778812102 |
| `DiagnosticEnvBswModeElement`                     | R23-11         | [x] Done        | d3bf11c125 |
| `DiagnosticSessionControl`                        | R23-11         | [x] Done        | 44743c978a |

## Group24

Status: **0/75** completed

| Class Name                                                 | Standard / XSD | Status          | Commit ID  |
| ---------------------------------------------------------- | -------------- | --------------- | ---------- |
| `DiagnosticSessionControlClass`                            | R23-11         | [ ] Pending*    | 8145a0178a |
| `DiagnosticSecurityAccess`                                 | R23-11         | [ ] Pending*    | 4b106b2461 |
| `DiagnosticSecurityAccessClass`                            | R23-11         | [ ] Pending*    | 17ef969f39 |
| `DiagnosticAuthentication`                                 | R23-11         | [ ] Pending*    | 13ac1a6b3d |
| `DiagnosticAuthenticationClass`                            | R23-11         | [ ] Pending*    | 50e51bce63 |
| `DiagnosticAuthenticationConfiguration`                    | R23-11         | [ ] Pending*    | 3d83a383d7 |
| `DiagnosticVerifyCertificateBidirectional`                 | R23-11         | [ ] Pending*    | 5f62e6dbb3 |
| `DiagnosticVerifyCertificateUnidirectional`                | R23-11         | [ ] Pending*    | 682e50a2dd |
| `DiagnosticDeAuthentication`                               | R23-11         | [ ] Pending*    | 66e8ab9738 |
| `DiagnosticProofOfOwnership`                               | R23-11         | [ ] Pending*    | 3ef2fb8c98 |
| `DiagnosticAuthTransmitCertificate`                        | R23-11         | [ ] Pending*    | 94a9c9715c |
| `DiagnosticAuthTransmitCertificateEvaluation`              | R23-11         | [ ] Pending*    | 4a21071b3d |
| `DiagnosticEcuReset`                                       | R23-11         | [ ] Pending*    | 4a568086da |
| `DiagnosticEcuResetClass`                                  | R23-11         | [ ] Pending*    | 092a0c7cf2 |
| `DiagnosticResponseToEcuResetEnum`                         | R23-11         | [ ] Pending*    | 4c37389432 |
| `CommunicationCluster`                                     | R23-11         | [ ] Implemented | bc4f9eded5 |
| `DiagnosticComControl`                                     | R23-11         | [ ] Pending*    | ed6ddee3af |
| `DiagnosticComControlSpecificChannel`                      | R23-11         | [ ] Pending*    | c4bee1d353 |
| `DiagnosticComControlClass`                                | R23-11         | [ ] Pending*    | cd8cd8c462 |
| `DiagnosticComControlSubNodeChannel`                       | R23-11         | [ ] Pending*    | f0a80d0b50 |
| `DiagnosticControlDTCSetting`                              | R23-11         | [ ] Pending*    | a4ebfc734f |
| `DiagnosticControlDTCSettingClass`                         | R23-11         | [ ] Pending*    | 88c545f303 |
| `DiagnosticReadDataByIdentifier`                           | R23-11         | [ ] Pending*    | e21b844ed0 |
| `DiagnosticWriteDataByIdentifier`                          | R23-11         | [ ] Pending*    | 699b751820 |
| `DiagnosticWriteDataByIdentifierClass`                     | R23-11         | [ ] Pending*    | 6f777e6bd6 |
| `DiagnosticDataByIdentifier`                               | R23-11         | [ ] Pending*    | 06afa0fffc |
| `DiagnosticReadDataByIdentifierClass`                      | R23-11         | [ ] Pending*    | 01e18bd76d |
| `DiagnosticReadScalingDataByIdentifier`                    | R23-11         | [ ] Pending*    | d8d4379d16 |
| `DiagnosticReadScalingDataByIdentifierClass`               | R23-11         | [ ] Pending*    | 6c6eadab3d |
| `DiagnosticIOControl`                                      | R23-11         | [ ] Pending*    | 3e204165ec |
| `DiagnosticIoControlClass`                                 | R23-11         | [ ] Pending*    | a6a5ff87e4 |
| `DiagnosticControlEnableMaskBit`                           | R23-11         | [ ] Pending*    | e7a05b899d |
| `DiagnosticRoutineSubfunction`                             | R23-11         | [ ] Pending*    | 1b16d614ce |
| `DiagnosticRoutine`                                        | R23-11         | [ ] Pending*    | 5f356c335d |
| `DiagnosticStartRoutine`                                   | R23-11         | [ ] Pending*    | 30d5576f71 |
| `DiagnosticStopRoutine`                                    | R23-11         | [ ] Pending*    | 35e0590e6f |
| `DiagnosticRequestRoutineResults`                          | R23-11         | [ ] Pending*    | c5c5cddd74 |
| `DiagnosticRoutineControl`                                 | R23-11         | [ ] Pending*    | b7485f7941 |
| `DiagnosticRoutineControlClass`                            | R23-11         | [ ] Pending*    | 4605fa8439 |
| `DiagnosticDynamicallyDefineDataIdentifier`                | R23-11         | [ ] Pending*    | 4988b642d4 |
| `DiagnosticDynamicallyDefineDataIdentifierClass`           | R23-11         | [ ] Pending*    | 32e309baac |
| `DiagnosticHandleDDDIConfigurationEnum`                    | R23-11         | [ ] Pending*    | 3cde2dacdd |
| `DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum` | R23-11         | [ ] Pending*    | aa69f0bd9f |
| `DiagnosticReadDataByPeriodicID`                           | R23-11         | [ ] Pending*    | 825e744a07 |
| `DiagnosticReadDataByPeriodicIDClass`                      | R23-11         | [ ] Pending*    | d9cdc58eb4 |
| `DiagnosticPeriodicRate`                                   | R23-11         | [ ] Pending*    | c3a080fdc4 |
| `DiagnosticPeriodicRateCategoryEnum`                       | R23-11         | [ ] Pending*    | 051ec169f1 |
| `DiagnosticResponseOnEvent`                                | R23-11         | [ ] Pending*    | cd643b2b96 |
| `DiagnosticResponseOnEventClass`                           | R23-11         | [ ] Pending*    | e39a10b0d8 |
| `DiagnosticEventWindow`                                    | R23-11         | [ ] Pending*    | e449ef97af |
| `DiagnosticEventWindowTimeEnum`                            | R23-11         | [ ] Pending*    | 2de5f4a019 |
| `DiagnosticResponseOnEventActionEnum`                      | R23-11         | [ ] Pending*    | 96ca415327 |
| `DiagnosticReadDTCInformation`                             | R23-11         | [ ] Pending*    | 9ac51b650d |
| `DiagnosticReadDTCInformationClass`                        | R23-11         | [ ] Pending*    | 4b113a2dec |
| `DiagnosticClearDiagnosticInformation`                     | R23-11         | [ ] Pending*    | 3165f87844 |
| `DiagnosticClearDiagnosticInformationClass`                | R23-11         | [ ] Pending*    | b797bc6514 |
| `DiagnosticMemoryByAddress`                                | R23-11         | [ ] Pending*    | 97eb7a99d9 |
| `DiagnosticMemoryAddressableRangeAccess`                   | R23-11         | [ ] Pending*    | e6d1099722 |
| `DiagnosticMemoryIdentifier`                               | R23-11         | [ ] Pending*    | 39631ea784 |
| `DiagnosticWriteMemoryByAddress`                           | R23-11         | [ ] Pending*    | 3400bec9c3 |
| `DiagnosticWriteMemoryByAddressClass`                      | R23-11         | [ ] Pending*    | 223a5cbba7 |
| `DiagnosticReadMemoryByAddress`                            | R23-11         | [ ] Pending*    | e0b6796763 |
| `DiagnosticReadMemoryByAddressClass`                       | R23-11         | [ ] Pending*    | 314e86ace0 |
| `DiagnosticTransferExit`                                   | R23-11         | [ ] Pending*    | 1461a0d679 |
| `DiagnosticTransferExitClass`                              | R23-11         | [ ] Pending*    | 4c14a1b1d3 |
| `DiagnosticDataTransfer`                                   | R23-11         | [ ] Pending*    | 8d1719c7a9 |
| `DiagnosticDataTransferClass`                              | R23-11         | [ ] Pending*    | 8d1719c7a9 |
| `DiagnosticRequestDownload`                                | R23-11         | [ ] Pending*    | b24aedab49 |
| `DiagnosticRequestDownloadClass`                           | R23-11         | [ ] Pending*    | 16a6c77acf |
| `DiagnosticRequestUpload`                                  | R23-11         | [ ] Pending*    | 4c29de936a |
| `DiagnosticRequestUploadClass`                             | R23-11         | [ ] Pending*    | a5bf545f08 |
| `DiagnosticRequestFileTransfer`                            | R23-11         | [ ] Pending*    | d34685d2ab |
| `DiagnosticRequestFileTransferClass`                       | R23-11         | [ ] Pending*    | 46f42c1284 |
| `DiagnosticParameterIdentifier`                            | R23-11         | [ ] Pending*    | 69777441f4 |
| `DiagnosticParameterSupportInfo`                           | R23-11         | [ ] Pending*    | 86cc1e2205 |

## Group25

Status: **1/75** completed

| Class Name                                                | Standard / XSD | Status       | Commit ID  |
| --------------------------------------------------------- | -------------- | ------------ | ---------- |
| `DiagnosticSupportInfoByte`                               | R23-11         | [ ] Pending* | 80af808a62 |
| `DiagnosticRequestCurrentPowertrainData`                  | R23-11         | [ ] Pending* | 37165c5751 |
| `DiagnosticRequestCurrentPowertrainDataClass`             | R23-11         | [ ] Pending* | b278ba1550 |
| `DiagnosticRequestPowertrainFreezeFrameData`              | R23-11         | [ ] Pending* | 1d44c26c8d |
| `DiagnosticRequestPowertrainFreezeFrameDataClass`         | R23-11         | [ ] Pending* | 0f9475a2f5 |
| `DiagnosticPowertrainFreezeFrame`                         | R23-11         | [ ] Pending* | b742a3633b |
| `DiagnosticRequestEmissionRelatedDTC`                     | R23-11         | [ ] Pending* | 6e6de52f5d |
| `DiagnosticRequestEmissionRelatedDTCClass`                | R23-11         | [ ] Pending* | 6112add0b4 |
| `DiagnosticClearResetEmissionRelatedInfo`                 | R23-11         | [ ] Pending* | 1d583075c7 |
| `DiagnosticClearResetEmissionRelatedInfoClass`            | R23-11         | [ ] Pending* | 95c27f01ee |
| `DiagnosticRequestOnBoardMonitoringTestResults`           | R23-11         | [ ] Pending* | 5d8bb0b9aa |
| `DiagnosticRequestOnBoardMonitoringTestResultsClass`      | R23-11         | [ ] Pending* | 445d4e053f |
| `DiagnosticRequestControlOfOnBoardDevice`                 | R23-11         | [ ] Pending* | a14b698533 |
| `DiagnosticRequestControlOfOnBoardDeviceClass`            | R23-11         | [ ] Pending* | a919e664e8 |
| `DiagnosticTestRoutineIdentifier`                         | R23-11         | [ ] Pending* | 95790f92b8 |
| `DiagnosticRequestVehicleInfo`                            | R23-11         | [ ] Pending* | a1dca9869b |
| `DiagnosticRequestVehicleInfoClass`                       | R23-11         | [ ] Pending* | 4a2725a98e |
| `DiagnosticInfoType`                                      | R23-11         | [ ] Pending* | 87a45b092d |
| `DiagnosticRequestEmissionRelatedDTCPermanentStatus`      | R23-11         | [ ] Pending* | c50712427c |
| `DiagnosticRequestEmissionRelatedDTCPermanentStatusClass` | R23-11         | [ ] Pending* | bc59ec221e |
| `DiagnosticEvent`                                         | R23-11         | [ ] Pending* | b1378989c8 |
| `DiagnosticClearEventAllowedBehaviorEnum`                 | R23-11         | [ ] Pending* | 3ad75e1261 |
| `DiagnosticConnectedIndicator`                            | R23-11         | [x] Done     | b2e6b63410 |
| `DiagnosticEventClearAllowedEnum`                         | R23-11         | [ ] Pending* | 2bae144488 |
| `DiagnosticEventKindEnum`                                 | R23-11         | [ ] Pending* | aa744716cf |
| `DiagnosticConnectedIndicatorBehaviorEnum`                | R23-11         | [ ] Pending* | faf9703711 |
| `DiagnosticTroubleCodeUds`                                | R23-11         | [ ] Pending* | fbead45f73 |
| `DiagnosticTroubleCodeObd`                                | R23-11         | [ ] Pending* | 5c4cbcc4b5 |
| `EventObdReadinessGroup`                                  | R23-11         | [ ] Pending* | 51dbeac91d |
| `DiagnosticTroubleCode`                                   | R23-11         | [ ] Pending* | 086b29c68d |
| `DiagnosticTroubleCodeGroup`                              | R23-11         | [ ] Pending* | 6e16251e8a |
| `DiagnosticMemoryDestination`                             | R23-11         | [ ] Pending* | be5b392c44 |
| `DiagnosticMemoryEntryStorageTriggerEnum`                 | R23-11         | [ ] Pending* | e550cdfbd3 |
| `DiagnosticClearDtcLimitationEnum`                        | R23-11         | [ ] Pending* | 6b187ebfae |
| `DiagnosticEventDisplacementStrategyEnum`                 | R23-11         | [ ] Pending* | 4a5813b099 |
| `DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum` | R23-11         | [ ] Pending* | c97cedd4d1 |
| `DiagnosticTypeOfFreezeFrameRecordNumerationEnum`         | R23-11         | [ ] Pending* | 4e24dc1bed |
| `DiagnosticMemoryDestinationPrimary`                      | R23-11         | [ ] Pending* | 9d32504d97 |
| `DiagnosticMemoryDestinationUserDefined`                  | R23-11         | [ ] Pending* | 570c9983ad |
| `DiagnosticTroubleCodeProps`                              | R23-11         | [ ] Pending* | 39f801ec7e |
| `DiagnosticSignificanceEnum`                              | R23-11         | [ ] Pending* | 9d20f1f7ce |
| `DiagnosticUdsSeverityEnum`                               | R23-11         | [ ] Pending* | 056b7c5e0c |
| `DiagnosticDataIdentifierSet`                             | R23-11         | [ ] Pending* | 303f7cf31d |
| `DiagnosticWwhObdDtcClassEnum`                            | R23-11         | [ ] Pending* | 5663344175 |
| `DiagnosticTroubleCodeUdsToTroubleCodeObdMapping`         | R23-11         | [ ] Pending* | 1f194826e7 |
| `DiagnosticExtendedDataRecord`                            | R23-11         | [ ] Pending* | a200a96695 |
| `DiagnosticRecordTriggerEnum`                             | R23-11         | [ ] Pending* | 38bfd94d4b |
| `DiagnosticFreezeFrame`                                   | R23-11         | [ ] Pending* | 6c6c31d224 |
| `DiagnosticCondition`                                     | R23-11         | [ ] Pending* | 48dbae418f |
| `DiagnosticEnableCondition`                               | R23-11         | [ ] Pending* | 3acb287717 |
| `DiagnosticStorageCondition`                              | R23-11         | [ ] Pending* | bd5949a41b |
| `DiagnosticDebounceAlgorithmProps`                        | R23-11         | [ ] Pending* | 4a6604c7b5 |
| `DiagnosticDebounceBehaviorEnum`                          | R23-11         | [ ] Pending* | 165e554f17 |
| `DiagnosticConditionGroup`                                | R23-11         | [ ] Pending* | c04fdb8f07 |
| `DiagnosticEnableConditionGroup`                          | R23-11         | [ ] Pending* | ceea3ebd37 |
| `DiagnosticStorageConditionGroup`                         | R23-11         | [ ] Pending* | 7b05bc91b8 |
| `DiagnosticOperationCycle`                                | R23-11         | [ ] Pending* | b5e7e1ec12 |
| `DiagnosticOperationCycleTypeEnum`                        | R23-11         | [ ] Pending* | 03a924f74f |
| `DiagnosticAging`                                         | R23-11         | [ ] Pending* | c4704e8f01 |
| `DiagnosticIndicator`                                     | R23-11         | [ ] Pending* | e603f3f050 |
| `DiagnosticTestResultUpdateEnum`                          | R23-11         | [ ] Pending* | af61dd3966 |
| `DiagnosticTestIdentifier`                                | R23-11         | [ ] Pending* | f7cd643add |
| `DiagnosticMeasurementIdentifier`                         | R23-11         | [ ] Pending* | 5d908b94d8 |
| `DiagnosticEcuInstanceProps`                              | R23-11         | [ ] Pending* | 84408cb8c9 |
| `DiagnosticObdSupportEnum`                                | R23-11         | [ ] Pending* | bfaab4368c |
| `DiagnosticIumpr`                                         | R23-11         | [ ] Pending* | 3dce1b74b0 |
| `DiagnosticIumprKindEnum`                                 | R23-11         | [ ] Pending* | 015af36ca8 |
| `DiagnosticIumprGroup`                                    | R23-11         | [ ] Pending* | 02133e7e76 |
| `DiagnosticIumprGroupIdentifier`                          | R23-11         | [ ] Pending* | 0b26bf6ac0 |
| `DiagnosticIumprDenominatorGroup`                         | R23-11         | [ ] Pending* | e1a516d394 |
| `DiagnosticFimAliasEvent`                                 | R23-11         | [ ] Pending* | ea393b05d8 |
| `DiagnosticAbstractAliasEvent`                            | R23-11         | [ ] Pending* | 5ff78dec55 |
| `DiagnosticFunctionIdentifier`                            | R23-11         | [ ] Pending* | dc026145a3 |
| `DiagnosticFunctionIdentifierInhibit`                     | R23-11         | [ ] Pending* | 27e01b0795 |
| `DiagnosticFunctionInhibitSource`                         | R23-11         | [ ] Pending* | fd3444a79c |

## Group26

Status: **21/78** completed

| Class Name                                      | Standard / XSD | Status       | Commit ID  |
| ----------------------------------------------- | -------------- | ------------ | ---------- |
| `DiagnosticInhibitionMaskEnum`                  | R23-11         | [x] Done     | a626eec5da |
| `DiagnosticFimEventGroup`                       | R23-11         | [x] Done     | 6b99b8560e |
| `DiagnosticJ1939Spn`                            | R23-11         | [x] Done     | 7ae5a4c0f1 |
| `DiagnosticJ1939FreezeFrame`                    | R23-11         | [x] Done     | 8a3e70dbb0 |
| `DiagnosticJ1939ExpandedFreezeFrame`            | R23-11         | [ ] Pending* | 0314338bf5 |
| `DiagnosticTroubleCodeJ1939DtcKindEnum`         | R23-11         | [ ] Pending* | e51e632f04 |
| `DiagnosticTroubleCodeJ1939`                    | R23-11         | [ ] Pending* | e51e632f04 |
| `DiagnosticMapping`                             | R23-11         | [ ] Pending* | fd3e548259 |
| `DiagnosticServiceDataMapping`                  | R23-11         | [ ] Pending* | 80105a7831 |
| `DiagnosticParameterElementAccess`              | R23-11         | [ ] Pending* | 80105a7831 |
| `DiagnosticServiceMappingDiagTarget`            | R23-11         | [ ] Pending* | 80105a7831 |
| `DiagnosticSwMapping`                           | R23-11         | [ ] Pending* | 80105a7831 |
| `DiagnosticServiceSwMapping`                    | R23-11         | [ ] Pending* | 0f2a3876e3 |
| `BswServiceDependencyIdent`                     | R23-11         | [x] Done     | d488a5e4a8 |
| `DiagnosticAuthTransmitCertificateMapping`      | R23-11         | [ ] Pending* | 531da6dd58 |
| `DiagnosticSecurityEventReportingModeMapping`   | R23-11         | [ ] Pending* | 531da6dd58 |
| `DiagnosticEventToTroubleCodeUdsMapping`        | R23-11         | [ ] Pending* | 664519e02e |
| `DiagnosticEventToOperationCycleMapping`        | R23-11         | [ ] Pending* | 664519e02e |
| `DiagnosticEventToDebounceAlgorithmMapping`     | R23-11         | [ ] Pending* | 664519e02e |
| `DiagnosticEventToEnableConditionGroupMapping`  | R23-11         | [ ] Pending* | 664519e02e |
| `DiagnosticEventToStorageConditionGroupMapping` | R23-11         | [ ] Pending* | 664519e02e |
| `DiagnosticEventPortMapping`                    | R23-11         | [ ] Pending* | 266d4f7aa4 |
| `DiagnosticOperationCyclePortMapping`           | R23-11         | [ ] Pending* | 266d4f7aa4 |
| `DiagnosticEnableConditionPortMapping`          | R23-11         | [ ] Pending* | 266d4f7aa4 |
| `DiagnosticStorageConditionPortMapping`         | R23-11         | [ ] Pending* | 266d4f7aa4 |
| `DiagnosticDemProvidedDataMapping`              | R23-11         | [ ] Pending* | 531da6dd58 |
| `DiagnosticMasterToSlaveEventMapping`           | R23-11         | [ ] Pending* | 531da6dd58 |
| `DiagnosticEventToSecurityEventMapping`         | R23-11         | [ ] Pending* | 531da6dd58 |
| `DiagnosticInhibitSourceEventMapping`           | R23-11         | [ ] Pending* | d488a5e4a8 |
| `DiagnosticFimAliasEventMapping`                | R23-11         | [ ] Pending* | d488a5e4a8 |
| `DiagnosticFimAliasEventGroup`                  | R23-11         | [ ] Pending* | d488a5e4a8 |
| `DiagnosticFimAliasEventGroupMapping`           | R23-11         | [ ] Pending* | d488a5e4a8 |
| `DiagnosticFimFunctionMapping`                  | R23-11         | [ ] Pending* | 86bff0a4f2 |
| `DiagnosticIumprToFunctionIdentifierMapping`    | R23-11         | [ ] Pending* | 86bff0a4f2 |
| `DiagnosticJ1939SpnMapping`                     | R23-11         | [ ] Pending* | 86bff0a4f2 |
| `DiagnosticJ1939Node`                           | R23-11         | [ ] Pending* | 86bff0a4f2 |
| `DiagnosticJ1939SwMapping`                      | R23-11         | [ ] Pending* | 86bff0a4f2 |
| `DiagnosticEventToTroubleCodeJ1939Mapping`      | R23-11         | [ ] Pending* | 86bff0a4f2 |
| `CpSoftwareClusterResource`                     | R23-11         | [ ] Pending* | 9c0046237b |
| `RoleBasedResourceDependency`                   | R23-11         | [ ] Pending* | 9c0046237b |
| `CpSwClusterToDiagEventMapping`                 | R23-11         | [ ] Pending* | 9c0046237b |
| `CpSwClusterResourceToDiagDataElemMapping`      | R23-11         | [ ] Pending* | 9c0046237b |
| `CpSwClusterToDiagRoutineSubfunctionMapping`    | R23-11         | [ ] Pending* | 9c0046237b |
| `CpSwClusterResourceToDiagFunctionIdMapping`    | R23-11         | [ ] Pending* | 9c0046237b |
| `EcucDefinitionCollection`                      | R23-11         | [x] Done     | cd577e1361 |
| `EcucModuleDef`                                 | R23-11         | [x] Done     | 738f8349b9 |
| `EcucContainerDef`                              | R23-11         | [x] Done     | 581f062be1 |
| `EcucParamConfContainerDef`                     | R23-11         | [x] Done     | 6dc8854301 |
| `EcucChoiceContainerDef`                        | R23-11         | [x] Done     | cab73ea931 |
| `EcucDefinitionElement`                         | R23-11         | [x] Done     | 2c5a076a86 |
| `EcucCommonAttributes`                          | R23-11         | [x] Done     | b5ba9d4e2f |
| `EcucImplementationConfigurationClass`          | R4.1.3         | [x] Done     | 07d2c46c79 |
| `EcucAbstractConfigurationClass`                | R23-11         | [x] Done     | b0870a85cc |
| `EcucValueConfigurationClass`                   | R23-11         | [x] Done     | 67856a32f2 |
| `EcucMultiplicityConfigurationClass`            | R23-11         | [x] Done     | 0f2e607869 |
| `EcucConfigurationClassAffection`               | R4.1.3         | [x] Done     | d3c9306512 |
| `EcucConfigurationVariantEnum`                  | R23-11         | [ ] Pending* | b05cdb098b |
| `EcucParameterDef`                              | R23-11         | [x] Done     | f2325fc689 |
| `EcucIntegerParamDef`                           | R23-11         | [x] Done     | 9fa33b845a |
| `EcucAbstractStringParamDef`                    | R23-11         | [x] Done     | 15d68dd169 |
| `EcucStringParamDef`                            | R23-11         | [ ] Pending* | 0e1c4660e5 |
| `EcucMultilineStringParamDef`                   | R23-11         | [ ] Pending* | fdee6f9a41 |
| `EcucFunctionNameDef`                           | R23-11         | [ ] Pending* | e44edd9d6d |
| `EcucEnumerationParamDef`                       | R23-11         | [ ] Pending* | 5085d038de |
| `EcucEnumerationLiteralDef`                     | R23-11         | [ ] Pending* | 48d98b4b49 |
| `EcucAddInfoParamDef`                           | R23-11         | [ ] Pending* | cf5c0e3618 |
| `EcucAbstractReferenceDef`                      | R23-11         | [ ] Pending* | 1475d37c0d |
| `EcucAbstractInternalReferenceDef`              | R23-11         | [ ] Pending* | 0035a3d952 |
| `EcucAbstractExternalReferenceDef`              | R23-11         | [ ] Pending* | af8e9109c7 |
| `EcucChoiceReferenceDef`                        | R23-11         | [ ] Pending* | b85e3d5202 |
| `EcucInstanceReferenceDef`                      | R23-11         | [ ] Pending* | c27549b512 |
| `EcucDestinationUriDefSet`                      | R23-11         | [ ] Pending* | f580ebdeec |
| `EcucDestinationUriDef`                         | R23-11         | [ ] Pending* | 2f69e3cc20 |
| `EcucDestinationUriPolicy`                      | R23-11         | [ ] Pending* | 37330e12c0 |
| `EcucDestinationUriNestingContractEnum`         | R23-11         | [ ] Pending* | 9a8cb02be7 |
| `EcucDerivationSpecification`                   | R23-11         | [ ] Pending* | 91a9e3ee35 |
| `EcucQuery`                                     | R23-11         | [ ] Pending* | 8bb9dbd181 |
| `EcucAffectionEnum`                             | R4.1.3         | [x] Done     | a8b0287cd1 |

## Group27

Status: **2/75** completed

| Class Name                                  | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------- | -------------- | --------------- | ---------- |
| `EcucConditionSpecification`                | R23-11         | [ ] Pending*    | 901e5bb4c3 |
| `EcucValidationCondition`                   | R23-11         | [ ] Pending*    | 401e19fd2d |
| `EcucIndexableValue`                        | R23-11         | [ ] Pending*    | 7fa66d34f9 |
| `EcucModuleConfigurationValues`             | R23-11         | [ ] Pending*    | 963ae8fcfc |
| `EcucContainerValue`                        | R23-11         | [ ] Pending*    | 319fcf7080 |
| `EcucParameterValue`                        | R23-11         | [ ] Pending*    | de8db969b1 |
| `EcucTextualParamValue`                     | R23-11         | [ ] Pending*    | b4a24a5d87 |
| `EcucNumericalParamValue`                   | R23-11         | [ ] Pending*    | c2eb1c04d2 |
| `EcucAddInfoParamValue`                     | R23-11         | [ ] Pending*    | 0c30fe6b6b |
| `EcucAbstractReferenceValue`                | R23-11         | [ ] Pending*    | b5f9232413 |
| `EcucReferenceValue`                        | R23-11         | [ ] Pending*    | 5986011aa6 |
| `EcucInstanceReferenceValue`                | R23-11         | [ ] Pending*    | 9d34a15176 |
| `HwDescriptionEntity`                       | R23-11         | [ ] Pending*    | 8a55380861 |
| `HwPinGroupContent`                         | R23-11         | [ ] Pending*    | cb322b20cb |
| `HwElementConnector`                        | R23-11         | [ ] Pending*    | f48bef4731 |
| `HwPinGroupConnector`                       | R23-11         | [ ] Pending*    | acdd47866a |
| `HwPinConnector`                            | R23-11         | [ ] Pending*    | 2bf0929ad2 |
| `CommunicationController`                   | R23-11         | [ ] Pending*    | f3e797c458 |
| `ParameterSwComponentType`                  | R23-11         | [ ] Pending*    | e82f0ed83e |
| `SwComponentType`                           | R23-11         | [ ] Pending*    | 9e3500a78f |
| `AtomicSwComponentType`                     | R23-11         | [ ] Pending*    | 184f2d7e82 |
| `ApplicationSwComponentType`                | R23-11         | [ ] Pending*    | 31ce617eb9 |
| `SwConnector`                               | R23-11         | [ ] Pending*    | 9c9cfd33ef |
| `PassThroughSwConnector`                    | R23-11         | [ ] Pending*    | 1c0ee7d639 |
| `InstantiationTimingEventProps`             | R23-11         | [ ] Pending*    | 38df536d98 |
| `InstantiationRTEEventProps`                | R23-11         | [ ] Pending*    | aaffe85cbf |
| `PortInterface`                             | R23-11         | [ ] Pending*    | ea81891ead |
| `ServiceProviderEnum`                       | R23-11         | [ ] Pending*    | 5935adb517 |
| `ClientServerInterface`                     | R23-11         | [ ] Pending*    | d1b24784a9 |
| `ClientServerOperation`                     | R23-11         | [x] Done        | 15345a61f7 |
| `ArgumentDataPrototype`                     | R23-11         | [ ] Implemented | 6f30a16016 |
| `ServerArgumentImplPolicyEnum`              | R23-11         | [ ] Pending*    | f045532a3c |
| `ApplicationError`                          | R23-11         | [x] Done        | 10a69b5248 |
| `ModeSwitchInterface`                       | R23-11         | [ ] Pending*    | a16d0c351f |
| `DataPrototypeMapping`                      | R23-11         | [ ] Pending*    | 2b08d90f5a |
| `ModeDeclarationMapping`                    | R23-11         | [ ] Pending*    | 9df12a627d |
| `ImplementationDataTypeSubElementRef`       | R23-11         | [ ] Pending*    | 048dfdbb1f |
| `ApplicationCompositeDataTypeSubElementRef` | R23-11         | [ ] Pending*    | 46a5c6be3e |
| `MappingDirectionEnum`                      | R23-11         | [ ] Pending*    | 9ed89eb9e6 |
| `TextTableValuePair`                        | R23-11         | [ ] Pending*    | ee2a8edc68 |
| `DataTransformation`                        | R23-11         | [ ] Pending*    | e34755cfd8 |
| `DataTransformationKindEnum`                | R23-11         | [ ] Pending*    | 19d7d01e4d |
| `SenderReceiverAnnotation`                  | R23-11         | [ ] Pending*    | 21808a1f74 |
| `SenderAnnotation`                          | R23-11         | [ ] Pending*    | f0a69daa65 |
| `ReceiverAnnotation`                        | R23-11         | [ ] Pending*    | f2020f54b4 |
| `ProcessingKindEnum`                        | R23-11         | [ ] Pending*    | 97030aba64 |
| `DataLimitKindEnum`                         | R23-11         | [ ] Pending*    | 87507e7bed |
| `ClientServerAnnotation`                    | R23-11         | [ ] Pending*    | a5e2f7c628 |
| `IoHwAbstractionServerAnnotation`           | R23-11         | [ ] Pending*    | 315b01de98 |
| `FilterDebouncingEnum`                      | R23-11         | [ ] Pending*    | c23b544607 |
| `PulseTestEnum`                             | R23-11         | [ ] Pending*    | b532d9a217 |
| `ParameterPortAnnotation`                   | R23-11         | [ ] Pending*    | 9d56752e39 |
| `ModePortAnnotation`                        | R23-11         | [ ] Pending*    | 2849ecb9cd |
| `TriggerPortAnnotation`                     | R23-11         | [ ] Pending*    | f2d78fca39 |
| `NvDataPortAnnotation`                      | R23-11         | [ ] Pending*    | b0ec28fdd3 |
| `DelegatedPortAnnotation`                   | R23-11         | [ ] Pending*    | 1461e45c24 |
| `SignalFanEnum`                             | R23-11         | [ ] Pending*    | 332ce34385 |
| `PPortComSpec`                              | R23-11         | [ ] Pending*    | N/A        |
| `RPortComSpec`                              | R23-11         | [ ] Pending*    | N/A        |
| `ReceiverComSpec`                           | R23-11         | [ ] Pending*    | N/A        |
| `HandleOutOfRangeStatusEnum`                | R23-11         | [ ] Pending*    | N/A        |
| `NonqueuedReceiverComSpec`                  | R23-11         | [ ] Pending*    | 4179558606 |
| `HandleTimeoutEnum`                         | R23-11         | [ ] Pending*    | cd413d6680 |
| `TimeValue`                                 | R23-11         | [ ] Pending*    | e079162eb7 |
| `SenderComSpec`                             | R23-11         | [ ] Pending*    | a598c3519b |
| `NonqueuedSenderComSpec`                    | R23-11         | [ ] Pending*    | f6f67d00a4 |
| `TransmissionComSpecProps`                  | R23-11         | [ ] Pending*    | 3c8b18ca27 |
| `TransmissionAcknowledgementRequest`        | R23-11         | [ ] Pending*    | 1dbcef9926 |
| `HandleOutOfRangeEnum`                      | R23-11         | [ ] Pending*    | fd8d9ec9f7 |
| `TransmissionModeDefinitionEnum`            | R23-11         | [ ] Pending*    | f13828d9d5 |
| `ClientComSpec`                             | R23-11         | [ ] Pending*    | 1a86c955e2 |
| `ServerComSpec`                             | R23-11         | [ ] Pending*    | c0dcb9aff0 |
| `ParameterProvideComSpec`                   | R23-11         | [ ] Pending*    | e41ac253ae |
| `TransformationComSpecProps`                | R23-11         | [ ] Pending*    | 720b97ba6d |
| `TransformationTechnology`                  | R23-11         | [ ] Pending*    | fecff00ac5 |

## Group28

Status: **0/75** completed

| Class Name                                   | Standard / XSD | Status       | Commit ID  |
| -------------------------------------------- | -------------- | ------------ | ---------- |
| `BufferProperties`                           | R23-11         | [ ] Pending* | N/A        |
| `TransformationDescription`                  | R23-11         | [ ] Pending* | N/A        |
| `TransformerClassEnum`                       | R23-11         | [ ] Pending* | N/A        |
| `EndToEndTransformationComSpecProps`         | R23-11         | [ ] Pending* | N/A        |
| `E2EProfileCompatibilityProps`               | R23-11         | [ ] Pending* | N/A        |
| `EndToEndProtection`                         | R23-11         | [ ] Pending* | N/A        |
| `ConsistencyNeeds`                           | R23-11         | [ ] Pending* | N/A        |
| `RunnableEntityGroup`                        | R23-11         | [ ] Pending* | N/A        |
| `DataPrototypeGroup`                         | R23-11         | [ ] Pending* | N/A        |
| `SwTextProps`                                | R23-11         | [ ] Pending* | N/A        |
| `ApplicationArrayDataType`                   | R23-11         | [ ] Pending* | N/A        |
| `ApplicationArrayElement`                    | R23-11         | [ ] Pending* | N/A        |
| `ArraySizeSemanticsEnum`                     | R23-11         | [ ] Pending* | N/A        |
| `ArraySizeHandlingEnum`                      | R23-11         | [ ] Pending* | N/A        |
| `ImplementationDataType`                     | R23-11         | [ ] Pending* | N/A        |
| `SwBaseType`                                 | R23-11         | [ ] Pending* | N/A        |
| `BaseTypeDefinition`                         | R23-11         | [ ] Pending* | N/A        |
| `BaseTypeDirectDefinition`                   | R23-11         | [ ] Pending* | N/A        |
| `BaseType`                                   | R23-11         | [ ] Pending* | N/A        |
| `ByteOrderEnum`                              | R23-11         | [ ] Pending* | N/A        |
| `AutosarDataPrototype`                       | R23-11         | [ ] Pending* | N/A        |
| `ParameterInAtomicSWCTypeInstanceRef`        | R23-11         | [ ] Pending* | N/A        |
| `ArParameterInImplementationDataInstanceRef` | R23-11         | [ ] Pending* | N/A        |
| `SwDataDefProps`                             | R23-11         | [ ] Pending* | N/A        |
| `SwBitRepresentation`                        | R23-11         | [ ] Pending* | N/A        |
| `SwCalibrationAccessEnum`                    | R23-11         | [ ] Pending* | N/A        |
| `SwCalprmAxis`                               | R23-11         | [ ] Pending* | N/A        |
| `CalprmAxisCategoryEnum`                     | R23-11         | [ ] Pending* | N/A        |
| `SwCalprmAxisTypeProps`                      | R23-11         | [ ] Pending* | N/A        |
| `SwAxisGeneric`                              | R23-11         | [ ] Pending* | N/A        |
| `SwAxisType`                                 | R23-11         | [ ] Pending* | N/A        |
| `SwGenericAxisParam`                         | R23-11         | [ ] Pending* | 13be19a5bd |
| `SwCalprmRefProxy`                           | R23-11         | [ ] Pending* | 3e551e7678 |
| `SwVariableRefProxy`                         | R23-11         | [ ] Pending* | 7664cf6255 |
| `SwDataDependency`                           | R23-11         | [ ] Pending* | 31a72c8fa3 |
| `SwDataDependencyArgs`                       | R23-11         | [ ] Pending* | 31a3396687 |
| `PhysicalDimension`                          | R23-11         | [ ] Pending* | 995b22a850 |
| `PhysicalDimensionMapping`                   | R23-11         | [ ] Pending* | e8c89613ff |
| `PhysicalDimensionMappingSet`                | R23-11         | [ ] Pending* | 262eb0db3d |
| `Unit`                                       | R23-11         | [ ] Pending* | f801a63d13 |
| `PhysConstrs`                                | R23-11         | [ ] Pending* | cad9e2a340 |
| `InternalConstrs`                            | R23-11         | [ ] Pending* | 1469822986 |
| `Limit`                                      | R23-11         | [ ] Pending* | 953b4ee68c |
| `MonotonyEnum`                               | R23-11         | [ ] Pending* | 2386d18780 |
| `IntervalTypeEnum`                           | R23-11         | [ ] Pending* | 016c698ca5 |
| `DisplayPresentationEnum`                    | R23-11         | [ ] Pending* | c6c6c85d80 |
| `ValueSpecification`                         | R23-11         | [ ] Pending* | ac709a6d45 |
| `ReferenceValueSpecification`                | R23-11         | [ ] Pending* | 8186029562 |
| `NotAvailableValueSpecification`             | R23-11         | [ ] Pending* | 83ab0d13f3 |
| `ConstantSpecificationMapping`               | R23-11         | [ ] Pending* | 3c11d90872 |
| `ApplicationValueSpecification`              | R23-11         | [ ] Pending* | a53eb77d97 |
| `NumericalOrText`                            | R23-11         | [ ] Pending* | 0388290c04 |
| `SwAxisCont`                                 | R23-11         | [ ] Pending* | ea8b13a1bf |
| `SwValues`                                   | R23-11         | [ ] Pending* | 42073daa2a |
| `ValueGroup`                                 | R23-11         | [ ] Pending* | c247077e81 |
| `ValueList`                                  | R23-11         | [ ] Pending* | bc05b153d3 |
| `AbstractRuleBasedValueSpecification`        | R23-11         | [ ] Pending* | a9f7a78876 |
| `ApplicationRuleBasedValueSpecification`     | R23-11         | [ ] Pending* | 1e72f8e31d |
| `RuleBasedAxisCont`                          | R23-11         | [ ] Pending* | ebe56c922e |
| `RuleBasedValueCont`                         | R23-11         | [ ] Pending* | 1c8cba3d46 |
| `NumericalRuleBasedValueSpecification`       | R23-11         | [ ] Pending* | 0448eee2d6 |
| `RuleBasedValueSpecification`                | R23-11         | [ ] Pending* | 01d5ffb425 |
| `RuleArguments`                              | R23-11         | [ ] Pending* | 571398195f |
| `CalibrationParameterValueSet`               | R23-11         | [ ] Pending* | 92d3b31318 |
| `CalibrationParameterValue`                  | R23-11         | [ ] Pending* | 253d938ab0 |
| `RunnableEntity`                             | R23-11         | [ ] Pending* | ba3d6ff8b5 |
| `TimingEvent`                                | R23-11         | [ ] Pending* | da8bfb1cf1 |
| `ExecutableEntityActivationReason`           | R23-11         | [ ] Pending* | 12b2493a29 |
| `AbstractEvent`                              | R23-11         | [ ] Pending* | 7d8fb2e207 |
| `SwcModeSwitchEvent`                         | R23-11         | [ ] Pending* | 8ea809a12f |
| `ModeSwitchedAckEvent`                       | R23-11         | [ ] Pending* | d3d54a566d |
| `ExternalTriggerOccurredEvent`               | R23-11         | [ ] Pending* | 84453723ad |
| `TransformerHardErrorEvent`                  | R23-11         | [ ] Pending* | 8f21cc9672 |
| `OsTaskExecutionEvent`                       | R23-11         | [ ] Pending* | 5958e809f2 |
| `WaitPoint`                                  | R23-11         | [ ] Pending* | ce4966a549 |

## Group29

Status: **15/74** completed

| Class Name                                     | Standard / XSD | Status          | Commit ID  |
| ---------------------------------------------- | -------------- | --------------- | ---------- |
| `SwcExclusiveAreaPolicy`                       | R23-11         | [x] Done        | 95119649ae |
| `RteApiReturnValueProvisionEnum`               | R23-11         | [x] Done        | e3d1262da1 |
| `ExternalTriggeringPoint`                      | R23-11         | [ ] Pending*    | 49038a9617 |
| `IncludedDataTypeSet`                          | R23-11         | [ ] Pending*    | 7ddafb5f11 |
| `SwcServiceDependency`                         | R23-11         | [ ] Pending*    | 38630f7a82 |
| `SymbolicNameProps`                            | R23-11         | [x] Done        | 16ed72ebe2 |
| `VariationPointProxy`                          | R23-11         | [ ] Pending*    | 128ce8e538 |
| `SwcModeManagerErrorEvent`                     | R23-11         | [ ] Pending*    | 545278ad92 |
| `SensorActuatorSwComponentType`                | R23-11         | [ ] Pending*    | 5395714191 |
| `EcuAbstractionSwComponentType`                | R23-11         | [ ] Pending*    | 7d89ea80c0 |
| `ComplexDeviceDriverSwComponentType`           | R23-11         | [ ] Pending*    | fa1d819e9d |
| `ServiceSwComponentType`                       | R23-11         | [ ] Pending*    | f5ecdcb0a4 |
| `NvBlockSwComponentType`                       | R23-11         | [ ] Pending*    | d70be3bb2d |
| `SwComponentDocumentation`                     | R23-11         | [ ] Pending*    | 35074e8030 |
| `AdditionalBindingTimeEnum`                    | R23-11         | [ ] Pending*    | b72807df62 |
| `FunctionInhibitionAvailabilityNeeds`          | R23-11         | [x] Done        | b41f6ecacf |
| `DiagnosticOperationCycleNeeds`                | R23-11         | [ ] Implemented | b41f6ecacf |
| `OperationCycleTypeEnum`                       | R23-11         | [x] Done        | b41f6ecacf |
| `DiagnosticEnableConditionNeeds`               | R23-11         | [x] Done        | b41f6ecacf |
| `EventAcceptanceStatusEnum`                    | R23-11         | [x] Done        | b41f6ecacf |
| `DiagnosticStorageConditionNeeds`              | R23-11         | [x] Done        | b41f6ecacf |
| `StorageConditionStatusEnum`                   | R23-11         | [x] Done        | 89407b6f0f |
| `IndicatorStatusNeeds`                         | R23-11         | [x] Done        | 28746ce3cc |
| `DiagnosticIndicatorTypeEnum`                  | R23-11         | [x] Done        | b41f6ecacf |
| `ObdRatioServiceNeeds`                         | R23-11         | [ ] Pending*    | 86d72d7d2c |
| `ObdControlServiceNeeds`                       | R23-11         | [ ] Implemented | 7df83dbc96 |
| `ObdRatioConnectionKindEnum`                   | R23-11         | [x] Done        | ed19e28c58 |
| `ObdPidServiceNeeds`                           | R23-11         | [ ] Implemented | 4a01b231fd |
| `ObdInfoServiceNeeds`                          | R23-11         | [ ] Implemented | 4a01b231fd |
| `ObdMonitorServiceNeeds`                       | R23-11         | [ ] Implemented | 4a01b231fd |
| `DiagnosticMonitorUpdateKindEnum`              | R23-11         | [x] Done        | 4a01b231fd |
| `ObdRatioDenominatorNeeds`                     | R23-11         | [ ] Pending*    | c4b99a4cf3 |
| `DiagnosticDenominatorConditionEnum`           | R23-11         | [x] Done        | ed19e28c58 |
| `DiagnosticTestResult`                         | R23-11         | [ ] Pending*    | 30d1bea627 |
| `DoIpRoutingActivationAuthenticationNeeds`     | R23-11         | [ ] Pending*    | ee01eb9e60 |
| `DoIpRoutingActivationConfirmationNeeds`       | R23-11         | [ ] Pending*    | ca6b7d152b |
| `SecureOnBoardCommunicationNeeds`              | R23-11         | [ ] Pending*    | 294106f57d |
| `VerificationStatusIndicationModeEnum`         | R23-11         | [x] Done        | ed19e28c58 |
| `IdsMgrNeeds`                                  | R23-11         | [ ] Pending*    | 4c1801ebf6 |
| `RapidPrototypingScenario`                     | R23-11         | [ ] Pending*    | dcf4255cac |
| `RptContainer`                                 | R23-11         | [ ] Pending*    | 8c7d753249 |
| `RptHook`                                      | R23-11         | [ ] Pending*    | 81bd63ac93 |
| `RptProfile`                                   | R23-11         | [ ] Pending*    | 917a9b7dfa |
| `CommunicationConnector`                       | R23-11         | [ ] Pending*    | 7b29ffc2ba |
| `PhysicalChannel`                              | R23-11         | [ ] Pending*    | 13ae27c195 |
| `AbstractCanCluster`                           | R23-11         | [ ] Pending*    | b9599507f4 |
| `CanCluster`                                   | R23-11         | [ ] Pending*    | ec69750f14 |
| `CanCommunicationController`                   | R23-11         | [ ] Pending*    | 250fded7cd |
| `AbstractCanCommunicationController`           | R23-11         | [ ] Pending*    | b115cca55e |
| `AbstractCanCommunicationControllerAttributes` | R23-11         | [ ] Pending*    | a7b009e6e7 |
| `CanControllerFdConfiguration`                 | R23-11         | [ ] Pending*    | 3cd3adcdc4 |
| `CanControllerXlConfiguration`                 | R23-11         | [ ] Pending*    | 55877d3a96 |
| `CanControllerXlConfigurationRequirements`     | R23-11         | [ ] Pending*    | 4e35a9d3b4 |
| `AbstractCanPhysicalChannel`                   | R23-11         | [ ] Pending*    | d5b7c507aa |
| `CanPhysicalChannel`                           | R23-11         | [ ] Pending*    | 10e6b6aab3 |
| `AbstractCanCommunicationConnector`            | R23-11         | [ ] Pending*    | b6aaf97f5d |
| `TtcanCluster`                                 | R23-11         | [ ] Pending*    | 4c24b5ae37 |
| `TtcanCommunicationController`                 | R23-11         | [ ] Pending*    | 20da1fc7f6 |
| `TtcanPhysicalChannel`                         | R23-11         | [ ] Pending*    | d6edfeef67 |
| `TtcanCommunicationConnector`                  | R23-11         | [ ] Pending*    | 20db1869a0 |
| `FlexrayCluster`                               | R23-11         | [ ] Pending*    | 00edf04e32 |
| `FlexrayFifoConfiguration`                     | R23-11         | [ ] Pending*    | d4975bcfb7 |
| `FlexrayFifoRange`                             | R23-11         | [ ] Pending*    | a2965515fb |
| `LinCluster`                                   | R23-11         | [ ] Pending*    | d8a563e1f0 |
| `LinCommunicationController`                   | R23-11         | [ ] Pending*    | f19185283e |
| `LinMaster`                                    | R23-11         | [ ] Pending*    | 35db48e9b0 |
| `LinSlaveConfig`                               | R23-11         | [ ] Pending*    | 81ac1ac2a0 |
| `LinSlaveConfigIdent`                          | R23-11         | [ ] Pending*    | 5e4ae9f277 |
| `LinSlave`                                     | R23-11         | [ ] Pending*    | c8f1e00c47 |
| `LinErrorResponse`                             | R23-11         | [ ] Pending*    | 6439b6cbd5 |
| `LinConfigurableFrame`                         | R23-11         | [ ] Pending*    | eb075693c2 |
| `LinOrderedConfigurableFrame`                  | R23-11         | [ ] Pending*    | 15a63a22ae |
| `LinPhysicalChannel`                           | R23-11         | [ ] Pending*    | a60d5418a2 |
| `EthernetCluster`                              | R23-11         | [ ] Pending*    | 4b9d113878 |

## Group30

Status: **0/75** completed

| Class Name                                       | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------------ | -------------- | --------------- | ---------- |
| `CouplingElement`                                | R23-11         | [ ] Pending*    | dccd25955a |
| `CouplingElementEnum`                            | R23-11         | [ ] Pending*    | cc75a503b1 |
| `CouplingPort`                                   | R23-11         | [ ] Pending*    | 51836c9a37 |
| `EthernetConnectionNegotiationEnum`              | R23-11         | [ ] Pending*    | bc3d3386a2 |
| `EthernetMacLayerTypeEnum`                       | R23-11         | [ ] Pending*    | d526c8ebcf |
| `EthernetPhysicalLayerTypeEnum`                  | R23-11         | [ ] Pending*    | 5eba7c6ad9 |
| `EthernetSwitchVlanIngressTagEnum`               | R23-11         | [ ] Pending*    | 0d682b9798 |
| `CouplingPortConnection`                         | R23-11         | [ ] Pending*    | 7543596588 |
| `EthernetCommunicationController`                | R23-11         | [ ] Pending*    | 01e4db429e |
| `EthernetCommunicationConnector`                 | R23-11         | [ ] Pending*    | d22193a7d7 |
| `CouplingPortDetails`                            | R23-11         | [ ] Pending*    | 7a56601b37 |
| `EthernetCouplingPortSchedulerEnum`              | R23-11         | [ ] Pending*    | 909eb0ddcc |
| `CouplingPortShaper`                             | R23-11         | [ ] Pending*    | 5d3549490d |
| `CouplingPortFifo`                               | R23-11         | [ ] Pending*    | 365e7aec38 |
| `CouplingPortRatePolicy`                         | R23-11         | [ ] Pending*    | 9fafd3ebc2 |
| `CouplingPortRatePolicyActionEnum`               | R23-11         | [ ] Pending*    | 3f2c27ef2d |
| `CouplingPortTrafficClassAssignment`             | R23-11         | [ ] Pending*    | aacc9860e9 |
| `EthernetSwitchVlanEgressTaggingEnum`            | R23-11         | [ ] Pending*    | 41795ad4b3 |
| `DhcpServerConfiguration`                        | R23-11         | [ ] Pending*    | 64d337c40c |
| `Ipv4DhcpServerConfiguration`                    | R23-11         | [ ] Pending*    | 920dc732db |
| `Ipv6DhcpServerConfiguration`                    | R23-11         | [ ] Pending*    | 49ad95dd43 |
| `CouplingElementAbstractDetails`                 | R23-11         | [ ] Pending*    | 9c78940aa9 |
| `CouplingElementSwitchDetails`                   | R23-11         | [ ] Pending*    | d20dc66668 |
| `SwitchStreamIdentification`                     | R23-11         | [ ] Pending*    | aa06ec8a24 |
| `SwitchStreamFilterRule`                         | R23-11         | [ ] Pending*    | 4f467314cf |
| `StreamFilterRuleDataLinkLayer`                  | R23-11         | [ ] Pending*    | 65ab0bd89a |
| `StreamFilterMACAddress`                         | R23-11         | [ ] Pending*    | c74b8e553a |
| `StreamFilterRuleIpTp`                           | R23-11         | [ ] Pending*    | 8989307d08 |
| `StreamFilterIpv4Address`                        | R23-11         | [ ] Pending*    | da459aa3b7 |
| `StreamFilterIpv6Address`                        | R23-11         | [ ] Pending*    | ac34699c4a |
| `StreamFilterPortRange`                          | R23-11         | [ ] Pending*    | c97f9dd4ee |
| `StreamFilterIEEE1722Tp`                         | R23-11         | [ ] Pending*    | cc74587e4b |
| `SwitchStreamFilterActionDestPortModification`   | R23-11         | [ ] Pending*    | cbe98badf5 |
| `SwitchStreamFilterActionPortModificationEnum`   | R23-11         | [ ] Pending*    | 8ca63a75f0 |
| `SwitchStreamFilterEntry`                        | R23-11         | [ ] Pending*    | 8bc4f911fe |
| `SwitchAsynchronousTrafficShaperGroupEntry`      | R23-11         | [ ] Pending*    | dc9e5d6ce4 |
| `SwitchStreamGateEntry`                          | R23-11         | [ ] Pending*    | ac22e340e2 |
| `SwitchFlowMeteringEntry`                        | R23-11         | [ ] Pending*    | 29385d65d2 |
| `FlowMeteringColorModeEnum`                      | R23-11         | [ ] Pending*    | c140322c44 |
| `EthIpProps`                                     | R23-11         | [ ] Pending*    | 324da359ae |
| `Ipv4Props`                                      | R23-11         | [ ] Pending*    | 614927b0c4 |
| `Ipv4ArpProps`                                   | R23-11         | [ ] Pending*    | fbb86c3fcf |
| `Ipv4AutoIpProps`                                | R23-11         | [ ] Pending*    | 926b146bca |
| `Ipv4FragmentationProps`                         | R23-11         | [ ] Pending*    | e16eb379e5 |
| `Ipv6Props`                                      | R23-11         | [ ] Pending*    | 05891c9038 |
| `Ipv6FragmentationProps`                         | R23-11         | [ ] Pending*    | 772f5b9b2b |
| `Dhcpv6Props`                                    | R23-11         | [ ] Pending*    | 58cbdb9815 |
| `Ipv6NdpProps`                                   | R23-11         | [ ] Pending*    | f3c622bd64 |
| `EthernetWakeupSleepOnDatalineConfig`            | R23-11         | [ ] Pending*    | e795dd3dc6 |
| `EthernetWakeupSleepOnDatalineConfigSet`         | R23-11         | [ ] Pending*    | 2065193be7 |
| `PlcaProps`                                      | R23-11         | [ ] Pending*    | 227f0810e3 |
| `MacSecProps`                                    | R23-11         | [ ] Pending*    | N/A        |
| `MacSecLocalKayProps`                            | R23-11         | [ ] Implemented | 506d255bd5 |
| `MacSecGlobalKayProps`                           | R23-11         | [ ] Pending*    | edc1d0ae3c |
| `MacSecParticipantSet`                           | R23-11         | [ ] Pending*    | 66ee2a8948 |
| `MacSecKayParticipant`                           | R23-11         | [ ] Pending*    | 006a38a1cd |
| `MacSecCryptoAlgoConfig`                         | R23-11         | [ ] Pending*    | 6ce66d34dc |
| `MacSecCipherSuiteConfig`                        | R23-11         | [ ] Pending*    | 21ec4784ed |
| `MacSecConfidentialityOffsetEnum`                | R23-11         | [ ] Pending*    | e609bd9264 |
| `MacSecCapabilityEnum`                           | R23-11         | [ ] Pending*    | bc28f5ecb0 |
| `MacSecRoleEnum`                                 | R23-11         | [ ] Pending*    | 38c1935eff |
| `MacSecFailPermissiveModeEnum`                   | R23-11         | [ ] Pending*    | e4ec644192 |
| `UserDefinedCluster`                             | R23-11         | [ ] Pending*    | 60a130c7b2 |
| `UserDefinedPhysicalChannel`                     | R23-11         | [ ] Pending*    | 0d446c837a |
| `UserDefinedCommunicationConnector`              | R23-11         | [ ] Pending*    | ff537256be |
| `UserDefinedCommunicationController`             | R23-11         | [ ] Pending*    | acba63082a |
| `SystemMapping`                                  | R23-11         | [ ] Pending*    | 1fa8787ea5 |
| `SwcToApplicationPartitionMapping`               | R23-11         | [ ] Pending*    | 8323feb0a2 |
| `ApplicationPartition`                           | R23-11         | [ ] Pending*    | 9241a3d9f5 |
| `MappingConstraint`                              | R23-11         | [ ] Pending*    | a678eca673 |
| `ComponentClustering`                            | R23-11         | [ ] Pending*    | 6ddfdbb3f5 |
| `MappingScopeEnum`                               | R23-11         | [ ] Pending*    | b42864d264 |
| `ComponentSeparation`                            | R23-11         | [ ] Pending*    | 525ff2c22c |
| `J1939ControllerApplicationToJ1939NmNodeMapping` | R23-11         | [ ] Pending*    | 7ffd517014 |
| `J1939ControllerApplication`                     | R23-11         | [ ] Pending*    | bf314fe2fe |

## Group31

Status: **15/75** completed

| Class Name                                               | Standard / XSD | Status          | Commit ID  |
| -------------------------------------------------------- | -------------- | --------------- | ---------- |
| `RteEventInCompositionToOsTaskProxyMapping`              | R23-11         | [ ] Pending*    | N/A        |
| `RteEventInCompositionSeparation`                        | R23-11         | [ ] Pending*    | N/A        |
| `RteEventInSystemToOsTaskProxyMapping`                   | R23-11         | [ ] Pending*    | N/A        |
| `RteEventInSystemSeparation`                             | R23-11         | [ ] Pending*    | N/A        |
| `SenderRecArrayElementMapping`                           | R23-11         | [ ] Pending*    | N/A        |
| `ClientServerToSignalMapping`                            | R23-11         | [ ] Pending*    | N/A        |
| `SenderReceiverCompositeElementToSignalMapping`          | R23-11         | [ ] Pending*    | N/A        |
| `TriggerToSignalMapping`                                 | R23-11         | [ ] Pending*    | N/A        |
| `CommonSignalPath`                                       | R23-11         | [ ] Pending*    | N/A        |
| `SwcToSwcSignal`                                         | R23-11         | [ ] Pending*    | N/A        |
| `SwcToSwcOperationArguments`                             | R23-11         | [ ] Pending*    | N/A        |
| `SwcToSwcOperationArgumentsDirectionEnum`                | R23-11         | [ ] Pending*    | N/A        |
| `ForbiddenSignalPath`                                    | R23-11         | [ ] Pending*    | N/A        |
| `PermissibleSignalPath`                                  | R23-11         | [ ] Pending*    | N/A        |
| `SeparateSignalPath`                                     | R23-11         | [ ] Pending*    | N/A        |
| `EcuResourceEstimation`                                  | R23-11         | [ ] Pending*    | N/A        |
| `PncMapping`                                             | R23-11         | [ ] Pending*    | N/A        |
| `CpSoftwareClusterToEcuInstanceMapping`                  | R23-11         | [ ] Pending*    | N/A        |
| `CpSoftwareClusterResourceToApplicationPartitionMapping` | R23-11         | [ ] Pending*    | N/A        |
| `CpSoftwareClusterMappingSet`                            | R23-11         | [ ] Pending*    | N/A        |
| `CpSoftwareClusterToApplicationPartitionMapping`         | R23-11         | [ ] Pending*    | N/A        |
| `SystemSignalToCommunicationResourceMapping`             | R23-11         | [ ] Pending*    | N/A        |
| `SystemSignalGroupToCommunicationResourceMapping`        | R23-11         | [ ] Pending*    | N/A        |
| `DdsCpISignalToDdsTopicMapping`                          | R23-11         | [ ] Pending*    | N/A        |
| `CommConnectorPort`                                      | R23-11         | [ ] Pending*    | ca22bc0a86 |
| `IPduPort`                                               | R23-11         | [ ] Pending*    | 5809b8408f |
| `IPduSignalProcessingEnum`                               | R23-11         | [ ] Pending*    | e34ab3e1ad |
| `ISignal`                                                | R23-11         | [x] Done*       | e260b39286 |
| `DataTypePolicyEnum`                                     | R23-11         | [ ] Implemented | N/A        |
| `ISignalTypeEnum`                                        | R23-11         | [x] Done*       | 3bf0b50440 |
| `ISignalProps`                                           | R23-11         | [ ] Pending*    | 724ee746c9 |
| `ISignalGroup`                                           | R23-11         | [x] Done*       | 9e6350c7c6 |
| `SystemSignalGroup`                                      | R23-11         | [x] Done*       | bf1e679967 |
| `ISignalToIPduMapping`                                   | R23-11         | [x] Done*       | 036440b90e |
| `ISignalTriggering`                                      | R23-11         | [x] Done*       | 96695d8a34 |
| `Pdu`                                                    | R23-11         | [ ] Implemented | b51f649ba4 |
| `IPdu`                                                   | R23-11         | [x] Done*       | 6d2c23610d |
| `ISignalIPdu`                                            | R23-11         | [ ] Implemented | e9cdc05065 |
| `NmPdu`                                                  | R23-11         | [x] Done*       | 462941c124 |
| `NPdu`                                                   | R23-11         | [x] Done*       | 5cff010b1a |
| `DcmIPdu`                                                | R23-11         | [x] Done*       | edf35e5e2a |
| `DiagPduType`                                            | R23-11         | [x] Done*       | de6338d747 |
| `J1939DcmIPdu`                                           | R23-11         | [x] Done*       | 75a272e532 |
| `PduToFrameMapping`                                      | R23-11         | [x] Done*       | a8e5ac35ee |
| `IPduTiming`                                             | R23-11         | [x] Done*       | 028e487683 |
| `PduTriggering`                                          | R23-11         | [x] Done*       | cb8a7e121b |
| `ContainerIPdu`                                          | R23-11         | [ ] Pending*    | N/A        |
| `ContainerIPduTriggerEnum`                               | R23-11         | [ ] Pending*    | N/A        |
| `ContainerIPduHeaderTypeEnum`                            | R23-11         | [ ] Pending*    | N/A        |
| `RxAcceptContainedIPduEnum`                              | R23-11         | [ ] Pending*    | N/A        |
| `SecureCommunicationProps`                               | R23-11         | [ ] Pending*    | e744b793f0 |
| `SecureCommunicationPropsSet`                            | R23-11         | [ ] Pending*    | ac09333846 |
| `SecureCommunicationFreshnessProps`                      | R23-11         | [ ] Pending*    | 748ee0ad2c |
| `SecureCommunicationAuthenticationProps`                 | R23-11         | [ ] Pending*    | 56bcc7567c |
| `CryptoServiceKey`                                       | R23-11         | [ ] Pending*    | 7f0ee10676 |
| `CryptoServiceKeyGenerationEnum`                         | R23-11         | [ ] Pending*    | 0ad977989f |
| `CryptoServiceQueue`                                     | R23-11         | [ ] Pending*    | eeb832d638 |
| `GeneralPurposeConnection`                               | R23-11         | [ ] Pending*    | a8e970f876 |
| `RelativeTolerance`                                      | R23-11         | [ ] Pending*    | 358656e2a4 |
| `AbsoluteTolerance`                                      | R23-11         | [ ] Pending*    | a371d1ab84 |
| `Frame`                                                  | R23-11         | [ ] Pending*    | 417c1d0055 |
| `LinFrame`                                               | R23-11         | [ ] Pending*    | d72398ba5a |
| `LinFrameTriggering`                                     | R23-11         | [ ] Pending*    | 63e2caeb11 |
| `LinChecksumType`                                        | R23-11         | [ ] Pending*    | e03844e729 |
| `LinUnconditionalFrame`                                  | R23-11         | [ ] Pending*    | b9e186e5a4 |
| `LinSporadicFrame`                                       | R23-11         | [ ] Pending*    | db8b2fb950 |
| `LinEventTriggeredFrame`                                 | R23-11         | [ ] Pending*    | db8b2fb950 |
| `ScheduleTableEntry`                                     | R23-11         | [ ] Pending*    | e36b881da1 |
| `FreeFormatEntry`                                        | R23-11         | [ ] Pending*    | e36b881da1 |
| `LinConfigurationEntry`                                  | R23-11         | [ ] Pending*    | e36b881da1 |
| `AssignFrameId`                                          | R23-11         | [ ] Pending*    | e36b881da1 |
| `UnassignFrameId`                                        | R23-11         | [ ] Pending*    | e36b881da1 |
| `AssignFrameIdRange`                                     | R23-11         | [ ] Pending*    | e36b881da1 |
| `FramePid`                                               | R23-11         | [ ] Pending*    | e36b881da1 |
| `AssignNad`                                              | R23-11         | [ ] Pending*    | e36b881da1 |

## Group32

Status: **0/74** completed

| Class Name                             | Standard / XSD | Status       | Commit ID  |
| -------------------------------------- | -------------- | ------------ | ---------- |
| `ConditionalChangeNad`                 | R23-11         | [ ] Pending* | N/A        |
| `SaveConfigurationEntry`               | R23-11         | [ ] Pending* | N/A        |
| `DataDumpEntry`                        | R23-11         | [ ] Pending* | N/A        |
| `FreeFormat`                           | R23-11         | [ ] Pending* | N/A        |
| `CanFrame`                             | R23-11         | [ ] Pending* | N/A        |
| `CanFrameTriggering`                   | R23-11         | [ ] Pending* | N/A        |
| `CanAddressingModeType`                | R23-11         | [ ] Pending* | N/A        |
| `RxIdentifierRange`                    | R23-11         | [ ] Pending* | N/A        |
| `CanFrameRxBehaviorEnum`               | R23-11         | [ ] Pending* | N/A        |
| `CanFrameTxBehaviorEnum`               | R23-11         | [ ] Pending* | N/A        |
| `TtcanAbsolutelyScheduledTiming`       | R23-11         | [ ] Pending* | N/A        |
| `TtcanTriggerType`                     | R23-11         | [ ] Pending* | N/A        |
| `SoAdConfig`                           | R23-11         | [ ] Pending* | N/A        |
| `SocketAddress`                        | R23-11         | [ ] Pending* | N/A        |
| `UdpChecksumCalculationEnum`           | R23-11         | [ ] Pending* | N/A        |
| `IPv6ExtHeaderFilterSet`               | R23-11         | [ ] Pending* | N/A        |
| `ApplicationEndpoint`                  | R23-11         | [ ] Pending* | N/A        |
| `RtpTp`                                | R23-11         | [ ] Pending* | N/A        |
| `Ieee1722Tp`                           | R23-11         | [ ] Pending* | N/A        |
| `HttpTp`                               | R23-11         | [ ] Pending* | N/A        |
| `Ipv6Configuration`                    | R23-11         | [ ] Pending* | N/A        |
| `MacMulticastConfiguration`            | R23-11         | [ ] Pending* | N/A        |
| `InfrastructureServices`               | R23-11         | [ ] Pending* | N/A        |
| `TimeSyncTechnologyEnum`               | R23-11         | [ ] Pending* | N/A        |
| `DoIpEntityRoleEnum`                   | R23-11         | [ ] Pending* | N/A        |
| `DdsCpServiceInstance`                 | R23-11         | [ ] Pending* | N/A        |
| `DdsCpProvidedServiceInstance`         | R23-11         | [ ] Pending* | N/A        |
| `DdsCpConsumedServiceInstance`         | R23-11         | [ ] Pending* | N/A        |
| `DdsCpServiceInstanceEvent`            | R23-11         | [ ] Pending* | N/A        |
| `DdsCpServiceInstanceOperation`        | R23-11         | [ ] Pending* | N/A        |
| `ServiceInstanceCollectionSet`         | R23-11         | [ ] Pending* | N/A        |
| `AbstractServiceInstance`              | R23-11         | [ ] Pending* | N/A        |
| `ProvidedServiceInstance`              | R23-11         | [ ] Pending* | N/A        |
| `PduActivationRoutingGroup`            | R23-11         | [ ] Pending* | 5cb5ddacc2 |
| `EventGroupControlTypeEnum`            | R23-11         | [ ] Pending* | N/A        |
| `SoConIPduIdentifier`                  | R23-11         | [ ] Pending* | N/A        |
| `SocketConnectionIpduIdentifierSet`    | R23-11         | [ ] Pending* | N/A        |
| `EventHandler`                         | R23-11         | [ ] Pending* | N/A        |
| `ConsumedServiceInstance`              | R23-11         | [ ] Pending* | N/A        |
| `ConsumedEventGroup`                   | R23-11         | [ ] Pending* | N/A        |
| `SomeipSdServerServiceInstanceConfig`  | R23-11         | [ ] Pending* | N/A        |
| `SomeipSdServerEventGroupTimingConfig` | R23-11         | [ ] Pending* | N/A        |
| `SomeipSdClientEventGroupTimingConfig` | R23-11         | [ ] Pending* | N/A        |
| `DdsCpConfig`                          | R23-11         | [ ] Pending* | N/A        |
| `DdsCpTopic`                           | R23-11         | [ ] Pending* | N/A        |
| `DdsCpPartition`                       | R23-11         | [ ] Pending* | N/A        |
| `DdsCpQosProfile`                      | R23-11         | [ ] Pending* | N/A        |
| `DdsTopicData`                         | R23-11         | [ ] Pending* | N/A        |
| `DdsDurability`                        | R23-11         | [ ] Pending* | N/A        |
| `DdsDurabilityKindEnum`                | R23-11         | [ ] Pending* | N/A        |
| `DdsDurabilityService`                 | R23-11         | [ ] Pending* | N/A        |
| `DdsDurabilityServiceHistoryKindEnum`  | R23-11         | [ ] Pending* | N/A        |
| `DdsDeadline`                          | R23-11         | [ ] Pending* | N/A        |
| `DdsLatencyBudget`                     | R23-11         | [ ] Pending* | N/A        |
| `DdsOwnership`                         | R23-11         | [ ] Pending* | N/A        |
| `DdsOwnershipKindEnum`                 | R23-11         | [ ] Pending* | N/A        |
| `DdsOwnershipStrength`                 | R23-11         | [ ] Pending* | N/A        |
| `DdsLiveliness`                        | R23-11         | [ ] Pending* | N/A        |
| `DdsLivenessKindEnum`                  | R23-11         | [ ] Pending* | N/A        |
| `DdsReliability`                       | R23-11         | [ ] Pending* | N/A        |
| `DdsReliabilityKindEnum`               | R23-11         | [ ] Pending* | N/A        |
| `DdsTransportPriority`                 | R23-11         | [ ] Pending* | N/A        |
| `DdsLifespan`                          | R23-11         | [ ] Pending* | N/A        |
| `DdsDestinationOrder`                  | R23-11         | [ ] Pending* | N/A        |
| `DdsDestinationOrderKindEnum`          | R23-11         | [ ] Pending* | N/A        |
| `DdsHistory`                           | R23-11         | [ ] Pending* | N/A        |
| `DdsHistoryKindEnum`                   | R23-11         | [ ] Pending* | N/A        |
| `DdsResourceLimits`                    | R23-11         | [ ] Pending* | N/A        |
| `StaticSocketConnection`               | R23-11         | [ ] Pending* | N/A        |
| `IPSecRule`                            | R23-11         | [ ] Pending* | N/A        |
| `IPSecConfigProps`                     | R23-11         | [ ] Pending* | N/A        |
| `IPsecIpProtocolEnum`                  | R23-11         | [ ] Pending* | N/A        |
| `IPsecPolicyEnum`                      | R23-11         | [ ] Pending* | N/A        |
| `IPsecModeEnum`                        | R23-11         | [ ] Pending* | N/A        |

## Group33

Status: **0/75** completed

| Class Name                                  | Standard / XSD | Status       | Commit ID |
| ------------------------------------------- | -------------- | ------------ | --------- |
| `IPsecHeaderTypeEnum`                       | R23-11         | [ ] Pending* | N/A       |
| `IPsecDpdActionEnum`                        | R23-11         | [ ] Pending* | N/A       |
| `EthernetFrameTriggering`                   | R23-11         | [ ] Pending* | N/A       |
| `UserDefinedEthernetFrame`                  | R23-11         | [ ] Pending* | N/A       |
| `Ieee1722TpEthernetFrame`                   | R23-11         | [ ] Pending* | N/A       |
| `StateDependentFirewall`                    | R23-11         | [ ] Pending* | N/A       |
| `TpConfig`                                  | R23-11         | [ ] Pending* | N/A       |
| `FlexrayTpConfig`                           | R23-11         | [ ] Pending* | N/A       |
| `FlexrayTpConnectionControl`                | R23-11         | [ ] Pending* | N/A       |
| `FlexrayTpConnection`                       | R23-11         | [ ] Pending* | N/A       |
| `FlexrayTpPduPool`                          | R23-11         | [ ] Pending* | N/A       |
| `FlexrayTpNode`                             | R23-11         | [ ] Pending* | N/A       |
| `FlexrayTpEcu`                              | R23-11         | [ ] Pending* | N/A       |
| `FlexrayArTpConfig`                         | R23-11         | [ ] Pending* | N/A       |
| `FlexrayArTpChannel`                        | R23-11         | [ ] Pending* | N/A       |
| `FlexrayArTpNode`                           | R23-11         | [ ] Pending* | N/A       |
| `FlexrayArTpConnection`                     | R23-11         | [ ] Pending* | N/A       |
| `FrArTpAckType`                             | R23-11         | [ ] Pending* | N/A       |
| `MaximumMessageLengthType`                  | R23-11         | [ ] Pending* | N/A       |
| `CanTpConfig`                               | R23-11         | [ ] Pending* | N/A       |
| `CanTpChannel`                              | R23-11         | [ ] Pending* | N/A       |
| `CanTpConnection`                           | R23-11         | [ ] Pending* | N/A       |
| `CanTpAddressingFormatType`                 | R23-11         | [ ] Pending* | N/A       |
| `CanTpAddress`                              | R23-11         | [ ] Pending* | N/A       |
| `CanTpEcu`                                  | R23-11         | [ ] Pending* | N/A       |
| `CanTpNode`                                 | R23-11         | [ ] Pending* | N/A       |
| `NetworkTargetAddressType`                  | R23-11         | [ ] Pending* | N/A       |
| `LinTpConfig`                               | R23-11         | [ ] Pending* | N/A       |
| `LinTpNode`                                 | R23-11         | [ ] Pending* | N/A       |
| `EthTpConfig`                               | R23-11         | [ ] Pending* | N/A       |
| `EthTpConnection`                           | R23-11         | [ ] Pending* | N/A       |
| `SomeipTpConfig`                            | R23-11         | [ ] Pending* | N/A       |
| `SomeipTpConnection`                        | R23-11         | [ ] Pending* | N/A       |
| `SomeipTpChannel`                           | R23-11         | [ ] Pending* | N/A       |
| `J1939TpConfig`                             | R23-11         | [ ] Pending* | N/A       |
| `J1939TpConnection`                         | R23-11         | [ ] Pending* | N/A       |
| `J1939TpPg`                                 | R23-11         | [ ] Pending* | N/A       |
| `J1939TpNode`                               | R23-11         | [ ] Pending* | N/A       |
| `TpConnection`                              | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpConfig`                          | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpConnection`                      | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAvConnection`                    | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpCrfConnection`                   | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpCrfTypeEnum`                     | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpCrfPullEnum`                     | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAafConnection`                   | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAafNominalRateEnum`              | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAafFormatEnum`                   | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAafAes3DataTypeEnum`             | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpIidcConnection`                  | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpRvfConnection`                   | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpRvfPixelDepthEnum`               | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpRvfPixelFormatEnum`              | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpRvfColorSpaceEnum`               | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpRvfFrameRateEnum`                | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfConnection`                   | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfBus`                          | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfBusPart`                      | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfCan`                          | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfCanPart`                      | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfCanMessageTypeEnum`           | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfLin`                          | R23-11         | [ ] Pending* | N/A       |
| `IEEE1722TpAcfLinPart`                      | R23-11         | [ ] Pending* | N/A       |
| `BusspecificNmEcu`                          | R23-11         | [ ] Pending* | N/A       |
| `NmCoordinator`                             | R23-11         | [ ] Pending* | N/A       |
| `NmNode`                                    | R23-11         | [ ] Pending* | N/A       |
| `NmCoordinatorRoleEnum`                     | R23-11         | [ ] Pending* | N/A       |
| `FlexrayNmScheduleVariant`                  | R23-11         | [ ] Pending* | N/A       |
| `CanNmEcu`                                  | R23-11         | [ ] Pending* | N/A       |
| `J1939NmNode`                               | R23-11         | [ ] Pending* | N/A       |
| `J1939NodeName`                             | R23-11         | [ ] Pending* | N/A       |
| `J1939NmAddressConfigurationCapabilityEnum` | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorChannelMapping`                   | R23-11         | [ ] Pending* | N/A       |
| `MirroringProtocolEnum`                     | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorChannel`                          | R23-11         | [ ] Pending* | N/A       |

## Group34

Status: **0/75** completed

| Class Name                                          | Standard / XSD | Status       | Commit ID |
| --------------------------------------------------- | -------------- | ------------ | --------- |
| `BusMirrorChannelMappingCan`                        | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorCanIdRangeMapping`                        | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorCanIdToCanIdMapping`                      | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorLinPidToCanIdMapping`                     | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorChannelMappingFlexray`                    | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorChannelMappingIp`                         | R23-11         | [ ] Pending* | N/A       |
| `BusMirrorChannelMappingUserDefined`                | R23-11         | [ ] Pending* | N/A       |
| `SignalServiceTranslationPropsSet`                  | R23-11         | [ ] Pending* | N/A       |
| `SignalServiceTranslationProps`                     | R23-11         | [ ] Pending* | N/A       |
| `SignalServiceTranslationEventProps`                | R23-11         | [ ] Pending* | N/A       |
| `SignalServiceTranslationControlEnum`               | R23-11         | [ ] Pending* | N/A       |
| `UserDefinedTransformationDescription`              | R23-11         | [ ] Pending* | N/A       |
| `CSTransformerErrorReactionEnum`                    | R23-11         | [ ] Pending* | N/A       |
| `SOMEIPTransformationDescription`                   | R23-11         | [ ] Pending* | N/A       |
| `TransformationPropsSet`                            | R23-11         | [ ] Pending* | N/A       |
| `TransformationProps`                               | R23-11         | [ ] Pending* | N/A       |
| `SOMEIPTransformationProps`                         | R23-11         | [ ] Pending* | N/A       |
| `DataPrototypeReference`                            | R23-11         | [ ] Pending* | N/A       |
| `DataPrototypeInPortInterfaceRef`                   | R23-11         | [ ] Pending* | N/A       |
| `DataPrototypeInSenderReceiverInterfaceInstanceRef` | R23-11         | [ ] Pending* | N/A       |
| `DataPrototypeInClientServerInterfaceInstanceRef`   | R23-11         | [ ] Pending* | N/A       |
| `ImplementationDataTypeElementInPortInterfaceRef`   | R23-11         | [ ] Pending* | N/A       |
| `EndToEndTransformationDescription`                 | R23-11         | [ ] Pending* | N/A       |
| `DataIdModeEnum`                                    | R23-11         | [ ] Pending* | N/A       |
| `EndToEndProfileBehaviorEnum`                       | R23-11         | [ ] Pending* | N/A       |
| `UserDefinedTransformationProps`                    | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeDomain`                                  | R23-11         | [ ] Pending* | N/A       |
| `AbstractGlobalTimeDomainProps`                     | R23-11         | [ ] Pending* | N/A       |
| `NetworkSegmentIdentification`                      | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeMaster`                                  | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeSlave`                                   | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeGateway`                                 | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeCorrectionProps`                         | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeCanMaster`                               | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeCanSlave`                                | R23-11         | [ ] Pending* | N/A       |
| `CanGlobalTimeDomainProps`                          | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeEthMaster`                               | R23-11         | [ ] Pending* | N/A       |
| `EthTSynSubTlvConfig`                               | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeEthSlave`                                | R23-11         | [ ] Pending* | N/A       |
| `EthGlobalTimeDomainProps`                          | R23-11         | [ ] Pending* | N/A       |
| `EthTSynCrcFlags`                                   | R23-11         | [ ] Pending* | N/A       |
| `EthGlobalTimeMessageFormatEnum`                    | R23-11         | [ ] Pending* | N/A       |
| `EthGlobalTimeManagedCouplingPort`                  | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeCouplingPortProps`                       | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimePortRoleEnum`                            | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeFrMaster`                                | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeFrSlave`                                 | R23-11         | [ ] Pending* | N/A       |
| `FrGlobalTimeDomainProps`                           | R23-11         | [ ] Pending* | N/A       |
| `UserDefinedGlobalTimeMaster`                       | R23-11         | [ ] Pending* | N/A       |
| `UserDefinedGlobalTimeSlave`                        | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeCrcSupportEnum`                          | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeCrcValidationEnum`                       | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeIcvSupportEnum`                          | R23-11         | [ ] Pending* | N/A       |
| `GlobalTimeIcvVerificationEnum`                     | R23-11         | [ ] Pending* | N/A       |
| `CpSoftwareClusterResourcePool`                     | R23-11         | [ ] Pending* | N/A       |
| `CpSoftwareClusterCommunicationResource`            | R23-11         | [ ] Pending* | N/A       |
| `CpSoftwareClusterCommunicationResourceProps`       | R23-11         | [ ] Pending* | N/A       |
| `DataComProps`                                      | R23-11         | [ ] Pending* | N/A       |
| `DataConsistencyPolicyEnum`                         | R23-11         | [ ] Pending* | N/A       |
| `ClientServerOperationComProps`                     | R23-11         | [ ] Pending* | N/A       |
| `SendIndicationEnum`                                | R23-11         | [ ] Pending* | N/A       |
| `CpSoftwareClusterServiceResource`                  | R23-11         | [ ] Pending* | N/A       |
| `PortElementToCommunicationResourceMapping`         | R23-11         | [ ] Pending* | N/A       |
| `CpSoftwareClusterToResourceMapping`                | R23-11         | [ ] Pending* | N/A       |
| `CpSoftwareClusterBinaryManifestDescriptor`         | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestProvideResource`                     | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestResource`                            | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestRequireResource`                     | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestResourceDefinition`                  | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestItem`                                | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestItemDefinition`                      | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestAddressableObject`                   | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestItemValue`                           | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestItemNumericalValue`                  | R23-11         | [ ] Pending* | N/A       |
| `BinaryManifestItemPointerValue`                    | R23-11         | [ ] Pending* | N/A       |

## Group35

Status: **0/75** completed

| Class Name                             | Standard / XSD | Status       | Commit ID |
| -------------------------------------- | -------------- | ------------ | --------- |
| `BinaryManifestMetaDataField`          | R23-11         | [ ] Pending* | N/A       |
| `VfbTiming`                            | R23-11         | [ ] Pending* | N/A       |
| `SwcTiming`                            | R23-11         | [ ] Pending* | N/A       |
| `SystemTiming`                         | R23-11         | [ ] Pending* | N/A       |
| `BswModuleTiming`                      | R23-11         | [ ] Pending* | N/A       |
| `BswCompositionTiming`                 | R23-11         | [ ] Pending* | N/A       |
| `EcuTiming`                            | R23-11         | [ ] Pending* | N/A       |
| `TimingCondition`                      | R23-11         | [ ] Pending* | N/A       |
| `TimingConditionFormula`               | R23-11         | [ ] Pending* | N/A       |
| `TimingExtensionResource`              | R23-11         | [ ] Pending* | N/A       |
| `TimingModeInstance`                   | R23-11         | [ ] Pending* | N/A       |
| `ModeInBswInstanceRef`                 | R23-11         | [ ] Pending* | N/A       |
| `TDEventVfbReference`                  | R23-11         | [ ] Pending* | N/A       |
| `TDEventVfbPort`                       | R23-11         | [ ] Pending* | N/A       |
| `TDEventVariableDataPrototype`         | R23-11         | [ ] Pending* | N/A       |
| `TDEventVariableDataPrototypeTypeEnum` | R23-11         | [ ] Pending* | N/A       |
| `TDEventOperation`                     | R23-11         | [ ] Pending* | N/A       |
| `TDEventOperationTypeEnum`             | R23-11         | [ ] Pending* | N/A       |
| `TDEventModeDeclaration`               | R23-11         | [ ] Pending* | N/A       |
| `TDEventModeDeclarationTypeEnum`       | R23-11         | [ ] Pending* | N/A       |
| `TDEventTrigger`                       | R23-11         | [ ] Pending* | N/A       |
| `TDEventTriggerTypeEnum`               | R23-11         | [ ] Pending* | N/A       |
| `TDEventSwc`                           | R23-11         | [ ] Pending* | N/A       |
| `TDEventSwcInternalBehavior`           | R23-11         | [ ] Pending* | N/A       |
| `TDEventSwcInternalBehaviorTypeEnum`   | R23-11         | [ ] Pending* | N/A       |
| `TDEventSwcInternalBehaviorReference`  | R23-11         | [ ] Pending* | N/A       |
| `TDEventCom`                           | R23-11         | [ ] Pending* | N/A       |
| `TDEventISignal`                       | R23-11         | [ ] Pending* | N/A       |
| `TDEventISignalTypeEnum`               | R23-11         | [ ] Pending* | N/A       |
| `TDEventIPdu`                          | R23-11         | [ ] Pending* | N/A       |
| `TDEventIPduTypeEnum`                  | R23-11         | [ ] Pending* | N/A       |
| `TDEventFrame`                         | R23-11         | [ ] Pending* | N/A       |
| `TDEventFrameTypeEnum`                 | R23-11         | [ ] Pending* | N/A       |
| `TDEventFrameEthernet`                 | R23-11         | [ ] Pending* | N/A       |
| `TDEventFrameEthernetTypeEnum`         | R23-11         | [ ] Pending* | N/A       |
| `TDHeaderIdRange`                      | R23-11         | [ ] Pending* | N/A       |
| `TDEventCycleStart`                    | R23-11         | [ ] Pending* | N/A       |
| `TDEventFrClusterCycleStart`           | R23-11         | [ ] Pending* | N/A       |
| `TDEventTTCanCycleStart`               | R23-11         | [ ] Pending* | N/A       |
| `TDEventBswInternalBehavior`           | R23-11         | [ ] Pending* | N/A       |
| `TDEventBswInternalBehaviorTypeEnum`   | R23-11         | [ ] Pending* | N/A       |
| `TDEventBswModule`                     | R23-11         | [ ] Pending* | N/A       |
| `TDEventBswModuleTypeEnum`             | R23-11         | [ ] Pending* | N/A       |
| `TDEventBswModeDeclaration`            | R23-11         | [ ] Pending* | N/A       |
| `TDEventBswModeDeclarationTypeEnum`    | R23-11         | [ ] Pending* | N/A       |
| `TDEventComplex`                       | R23-11         | [ ] Pending* | N/A       |
| `TDEventSLLETPort`                     | R23-11         | [ ] Pending* | N/A       |
| `TDEventOccurrenceExpression`          | R23-11         | [ ] Pending* | N/A       |
| `TDEventOccurrenceExpressionFormula`   | R23-11         | [ ] Pending* | N/A       |
| `AutosarVariableInstance`              | R23-11         | [ ] Pending* | N/A       |
| `SynchronizationTypeEnum`              | R23-11         | [ ] Pending* | N/A       |
| `EventOccurrenceKindEnum`              | R23-11         | [ ] Pending* | N/A       |
| `LatencyTimingConstraint`              | R23-11         | [ ] Pending* | N/A       |
| `LatencyConstraintTypeEnum`            | R23-11         | [ ] Pending* | N/A       |
| `EventTriggeringConstraint`            | R23-11         | [ ] Pending* | N/A       |
| `PeriodicEventTriggering`              | R23-11         | [ ] Pending* | N/A       |
| `SporadicEventTriggering`              | R23-11         | [ ] Pending* | N/A       |
| `ConcretePatternEventTriggering`       | R23-11         | [ ] Pending* | N/A       |
| `BurstPatternEventTriggering`          | R23-11         | [ ] Pending* | N/A       |
| `ArbitraryEventTriggering`             | R23-11         | [ ] Pending* | N/A       |
| `ConfidenceInterval`                   | R23-11         | [ ] Pending* | N/A       |
| `AgeConstraint`                        | R23-11         | [ ] Pending* | N/A       |
| `ExecutionOrderConstraint`             | R23-11         | [ ] Pending* | N/A       |
| `ExecutionOrderConstraintTypeEnum`     | R23-11         | [ ] Pending* | N/A       |
| `EOCExecutableEntityRefAbstract`       | R23-11         | [ ] Pending* | N/A       |
| `EOCExecutableEntityRefGroup`          | R23-11         | [ ] Pending* | N/A       |
| `EOCExecutableEntityRef`               | R23-11         | [ ] Pending* | N/A       |
| `EOCEventRef`                          | R23-11         | [ ] Pending* | N/A       |
| `ExecutionTimeConstraint`              | R23-11         | [ ] Pending* | N/A       |
| `ExecutionTimeTypeEnum`                | R23-11         | [ ] Pending* | N/A       |
| `SynchronizationPointConstraint`       | R23-11         | [ ] Pending* | N/A       |
| `LetDataExchangeParadigmEnum`          | R23-11         | [ ] Pending* | N/A       |
| `TDCpSoftwareClusterMappingSet`        | R23-11         | [ ] Pending* | N/A       |
| `TDCpSoftwareClusterMapping`           | R23-11         | [ ] Pending* | N/A       |
| `TDCpSoftwareClusterResourceMapping`   | R23-11         | [ ] Pending* | N/A       |

## Group36

Status: **0/81** completed

| Class Name                                        | Standard / XSD | Status          | Commit ID  |
| ------------------------------------------------- | -------------- | --------------- | ---------- |
| `ApplicationInterface`                            | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureModel`                                  | R23-11         | [ ] Pending*    | N/A        |
| `FMFeature`                                       | R23-11         | [ ] Pending*    | N/A        |
| `FMAttributeDef`                                  | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureDecomposition`                          | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureRestriction`                            | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureRelation`                               | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureSelection`                              | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureSelectionState`                         | R23-11         | [ ] Pending*    | N/A        |
| `FMAttributeValue`                                | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureSelectionSet`                           | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureMap`                                    | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureMapElement`                             | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureMapCondition`                           | R23-11         | [ ] Pending*    | N/A        |
| `FMFeatureMapAssertion`                           | R23-11         | [ ] Pending*    | N/A        |
| `SwSystemconstantValueSet`                        | R23-11         | [ ] Pending*    | N/A        |
| `PostBuildVariantCriterionValueSet`               | R23-11         | [ ] Pending*    | N/A        |
| `LogAndTraceMessageCollectionSet`                 | R23-11         | [ ] Pending*    | N/A        |
| `IdsDesign`                                       | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventDefinition`                         | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventFilterChain`                        | R23-11         | [ ] Pending*    | N/A        |
| `AbstractSecurityEventFilter`                     | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventStateFilter`                        | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventOneEveryNFilter`                    | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventAggregationFilter`                  | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextDataSourceEnum`              | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventThresholdFilter`                    | R23-11         | [ ] Pending*    | N/A        |
| `IdsmRateLimitation`                              | R23-11         | [ ] Pending*    | N/A        |
| `IdsmTrafficLimitation`                           | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextMapping`                     | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextProps`                       | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventReportingModeEnum`                  | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextMappingBswModule`            | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextMappingFunctionalCluster`    | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextMappingCommConnector`        | R23-11         | [ ] Pending*    | N/A        |
| `SecurityEventContextMappingApplication`          | R23-11         | [ ] Pending*    | N/A        |
| `IdsmInstance`                                    | R23-11         | [ ] Pending*    | N/A        |
| `BlockState`                                      | R23-11         | [ ] Pending*    | N/A        |
| `ClientServerOperationBlueprintMapping`           | R23-11         | [ ] Pending*    | N/A        |
| `DataExchangePoint`                               | R23-11         | [ ] Pending*    | N/A        |
| `Baseline`                                        | R23-11         | [ ] Pending*    | N/A        |
| `DataExchangePointKind`                           | R23-11         | [ ] Pending*    | N/A        |
| `SpecElementReference`                            | R23-11         | [ ] Pending*    | N/A        |
| `SpecElementScope`                                | R23-11         | [ ] Pending*    | N/A        |
| `RestrictionWithSeverity`                         | R23-11         | [ ] Pending*    | N/A        |
| `SeverityEnum`                                    | R23-11         | [ ] Pending*    | N/A        |
| `ValueRestrictionWithSeverity`                    | R23-11         | [ ] Pending*    | N/A        |
| `MultiplicityRestrictionWithSeverity`             | R23-11         | [ ] Pending*    | N/A        |
| `AbstractMultiplicityRestriction`                 | R23-11         | [ ] Pending*    | N/A        |
| `VariationRestrictionWithSeverity`                | R23-11         | [ ] Pending*    | N/A        |
| `DataFormatElementReference`                      | R23-11         | [ ] Pending*    | N/A        |
| `DataFormatElementScope`                          | R23-11         | [ ] Pending*    | N/A        |
| `SpecificationScope`                              | R23-11         | [ ] Pending*    | N/A        |
| `SpecificationDocumentScope`                      | R23-11         | [ ] Pending*    | N/A        |
| `DocumentElementScope`                            | R23-11         | [ ] Pending*    | N/A        |
| `AbstractClassTailoring`                          | R23-11         | [ ] Pending*    | N/A        |
| `AbstractCondition`                               | R23-11         | [ ] Pending*    | N/A        |
| `AggregationCondition`                            | R23-11         | [ ] Pending*    | N/A        |
| `AttributeCondition`                              | R23-11         | [ ] Pending*    | N/A        |
| `ClassTailoring`                                  | R23-11         | [ ] Pending*    | N/A        |
| `ClassContentConditional`                         | R23-11         | [ ] Pending*    | N/A        |
| `ConcreteClassTailoring`                          | R23-11         | [ ] Pending*    | N/A        |
| `InvertCondition`                                 | R23-11         | [ ] Pending*    | N/A        |
| `PrimitiveAttributeCondition`                     | R23-11         | [ ] Pending*    | N/A        |
| `ReferenceCondition`                              | R23-11         | [ ] Pending*    | N/A        |
| `TextualCondition`                                | R23-11         | [ ] Pending*    | N/A        |
| `AttributeTailoring`                              | R23-11         | [ ] Pending*    | N/A        |
| `PrimitiveAttributeTailoring`                     | R23-11         | [ ] Pending*    | N/A        |
| `DefaultValueApplicationStrategyEnum`             | R23-11         | [ ] Pending*    | N/A        |
| `AggregationTailoring`                            | R23-11         | [ ] Pending*    | N/A        |
| `ReferenceTailoring`                              | R23-11         | [ ] Pending*    | N/A        |
| `ConstraintTailoring`                             | R23-11         | [ ] Pending*    | N/A        |
| `SdgTailoring`                                    | R23-11         | [ ] Pending*    | N/A        |
| `IdsCommonElement`                                | R23-11         | [ ] Pending*    | ecb37c71eb |
| `IdsMapping`                                      | R23-11         | [ ] Pending*    | ecb37c71eb |
| `IdsmProperties`                                  | R23-11         | [ ] Pending*    | 023395a0a6 |
| `IdsmSignatureSupportAp`                          | R23-11         | [ ] Pending*    | 023395a0a6 |
| `IdsmSignatureSupportCp`                          | R23-11         | [ ] Pending*    | 023395a0a6 |
| `SecurityEventContextData`                        | R23-11         | [ ] Pending*    | 023395a0a6 |
| `FunctionGroupStateInFunctionGroupSetInstanceRef` | R23-11         | [ ] Implemented | 48a3dcb2fa |
| `DataFormatTailoring`                             | R23-11         | [ ] Pending*    | b4ee0768b9 |

## Group37

Status: **22/59** completed

| Class Name                                             | Standard / XSD    | Status          | Commit ID  |
| ------------------------------------------------------ | ----------------- | --------------- | ---------- |
| `ApplicationDataPrototypeInSystemInstanceRef`          | R4.3.1            | [x] Done        | 9743bd6287 |
| `ApplicationErrorMapping`                              | R4.1.3            | [x] Done        | 9fb6d8b27d |
| `BswDebugInfo`                                         | R4.1.3            | [x] Done        | 0949c1468b |
| `CanNmRangeConfig`                                     | R4.1.3            | [x] Done        | 4c00292328 |
| `CanTpChannelModeType`                                 | R4.3.1            | [x] Done        | e756200e96 |
| `ClientIdMapping`                                      | R4.1.3            | [x] Done        | d26d125221 |
| `ClientServerArrayElementMapping`                      | R4.1.3            | [x] Done        | 68ae87bd2c |
| `ClientServerArrayTypeMapping`                         | R4.1.3            | [x] Done        | 68ae87bd2c |
| `ClientServerCompositeTypeMapping`                     | R4.1.3            | [x] Done        | 68ae87bd2c |
| `ClientServerPrimitiveTypeMapping`                     | R4.1.3            | [x] Done        | 6477d66faf |
| `ClientServerRecordElementMapping`                     | R4.1.3            | [x] Done        | 68ae87bd2c |
| `ClientServerRecordTypeMapping`                        | R4.1.3            | [x] Done        | 68ae87bd2c |
| `ClientServerToSignalGroupMapping`                     | R4.1.3            | [x] Done        | 4e623c2775 |
| `ComFindServiceGrant`                                  | AUTOSAR_00051.xsd | [ ] Implemented | e64f43713a |
| `ComFindServiceGrantDesign`                            | R22-11            | [ ] Implemented | N/A        |
| `DataPrototypeInSystemRef`                             | R4.3.1            | [ ] Pending     | N/A        |
| `DataPrototypeWithApplicationDataTypeInSystemRef`      | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticAccessPermissionValidityEnum`               | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticClearEventBehaviorEnum`                     | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticDataCaptureEnum`                            | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticDataChangeTrigger`                          | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticDtcChangeTrigger`                           | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticEcuProps`                                   | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticInitialEventStatusEnum`                     | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticMasterToSlaveEventMappingSet`               | R23-11            | [ ] Pending     | N/A        |
| `DiagnosticMemoryDestinationMirror`                    | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticResponseOnEventNeeds`                       | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticResponseOnEventTrigger`                     | R4.3.1            | [ ] Pending     | N/A        |
| `DiagnosticStoreEventSupportEnum`                      | R23-11            | [ ] Pending     | N/A        |
| `DiscoveryTechnology`                                  | R4.1.3            | [ ] Pending     | N/A        |
| `DiscoveryTechnologyEnum`                              | R4.1.3            | [ ] Pending     | N/A        |
| `DltMessageCollectionSet`                              | R23-11            | [ ] Pending     | N/A        |
| `EcuInstanceProps`                                     | R23-11            | [ ] Pending     | N/A        |
| `EmptySignalMapping`                                   | R4.1.3            | [x] Done        | 4e623c2775 |
| `EnvironmentCaptureToReportingEnum`                    | R23-11            | [ ] Pending     | N/A        |
| `EthernetFrame`                                        | R4.1.3            | [ ] Pending     | N/A        |
| `IkeAuthenticationMethodEnum`                          | R23-11            | [ ] Pending     | N/A        |
| `ImplementationDataTypeElementInSystemRef`             | R4.3.1            | [ ] Pending     | N/A        |
| `KeyUsageRestrictionEnum`                              | R23-11            | [ ] Pending     | N/A        |
| `LinNmCluster`                                         | R4.3.1            | [ ] Pending     | N/A        |
| `LogicAddress`                                         | R4.1.3            | [ ] Pending     | N/A        |
| `ModeDeclarationGroupPrototypeInExecutableInstanceRef` | R22-11            | [ ] Pending     | N/A        |
| `NameTokenValueVariationPoint`                         | R23-11            | [ ] Pending     | N/A        |
| `RemotingTechnology`                                   | R4.1.3            | [ ] Pending     | N/A        |
| `RemotingTechnologyEnum`                               | R4.1.3            | [ ] Pending     | N/A        |
| `ReportBehaviorEnum`                                   | R4.3.1            | [ ] Pending     | N/A        |
| `SequenceCounterMapping`                               | R4.1.3            | [x] Done        | 4e623c2775 |
| `SerializationTechnology`                              | R4.1.3            | [ ] Pending     | N/A        |
| `SignalBasedMethodToISignalTriggeringMapping`          | R23-11            | [ ] Pending     | N/A        |
| `SignalIPduCounter`                                    | R4.3.1            | [ ] Pending     | N/A        |
| `SignalIPduReplication`                                | R4.3.1            | [ ] Pending     | N/A        |
| `SoAdConnectorType`                                    | R4.0.3            | [x] Done        | 7a6988e197 |
| `SoAdProtocolType`                                     | R4.0.3            | [x] Done        | c0af49ef6c |
| `SoftwareClusterDoipDiagnosticAddress`                 | AUTOSAR_00052.xsd | [ ] Implemented | f433dec79d |
| `SOMEIPTransformerSessionHandlingEnum`                 | R22-11            | [x] Done        | 13c93371be |
| `SwcServiceDependencyInCompositionInstanceRef`         | R4.2.1            | [x] Done        | 51be1ba297 |
| `SwcToEcuMappingConstraint`                            | R4.2.1            | [x] Done        | 13dce50f8b |
| `SwcToEcuMappingConstraintType`                        | R4.1.3            | [x] Done        | 0a88bb0253 |
| `XcpPdu`                                               | R4.1.3            | [x] Done        | e6a21251e2 |
