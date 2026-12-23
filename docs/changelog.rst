Changelog
=========

Version 1.10.0 (Current)
------------------------

* Completed the single-key keyed-helper sweep (#1139): the remaining keyed
  ``get<Cls>(element, key)`` / ``set<Cls>(element, key, value)`` helpers whose
  ``key`` was the same literal tag at every call site were converted to
  whole-object ``read<Cls>(element, obj)`` / ``write<Cls>(element, obj)`` with
  the tag hardcoded (e.g. ``readUrl``/``writeUrl``, ``readDoIpEntity``/
  ``writeDoIpEntity``, ``readTagWithOptionalValue``/``writeTagWithOptionalValue``).
  ``audit_class.py`` gained the ``KEYCOUNT`` FAIL gate under Rule 0037, which
  rejects any new single-literal-key class helper; writer output is unchanged.
  ``generate_version_writer_overrides.py`` now resolves fixed-tag ``write<Cls>``
  helper calls, so the regenerated R4.3.1/R23-11 overrides cover the elements
  those releases removed
* Synced a batch of Group37 legacy ``atp.Status="removed"`` classes against the
  newest spec corpus carrying each table (PR #1130): ``SoAdProtocolType`` and
  ``SoAdConnectorType`` (R4.0.3 external PDF-only corpus),
  ``SoftwareClusterDoipDiagnosticAddress`` (R22-11), ``SignalIPduReplication``
  and ``SignalIPduCounter`` (R4.3.1),
  ``SignalBasedMethodToISignalTriggeringMapping`` (R22-11),
  ``SerializationTechnology`` (R4.2.1), ``ReportBehaviorEnum`` (R4.3.1),
  ``RemotingTechnologyEnum`` and ``RemotingTechnology`` (R4.2.1), and
  ``NameTokenValueVariationPoint`` (R19-11 external PDF-only corpus)
* Added Rule 0019 legacy combine members for the removed parent associations:
  ``ApplicationEndpoint.remotingTechnology`` and
  ``DiagnosticIumprGroup.groupIdentifier``, with dual spec citations, reader and
  writer dispatch and XSD-validated round-trips
* Corrected the provenance of ``NameTokenValueVariationPoint`` from
  ``# XSD verified:`` to ``# Spec verified: R19-11`` after a cross-corpus check
  found Table 7.22 (p.232) in the external R19-11 Generic Structure Template
  PDF; no repo markdown or repo PDF carries that table
* The sync audit now requires external PDF-only corpora to be searched before a
  class may be declared XSD-only, and the spec-table Package row outranks an
  XSD ``mmt.packagePath`` tag when resolving the module

* Added the abstract ``BaseARXMLWriterR4x`` and a concrete
  ``ARXMLWriterR4_0_3``; R4.0.3 documents now use a dedicated writer.
  ``ARXMLWriter`` is abstract: code that constructed it directly must use
  ``ARXMLWriterFactory.create_for_document(document)`` or a release-specific
  writer instead
* Renamed 29 writer methods from ``set<Name>`` to ``write<Name>`` where the
  method writes a class-named child element without a ``key`` parameter
  (e.g. ``setStructuredReq`` → ``writeStructuredReq``, ``setAdminData`` →
  ``writeAdminData``). Model setters are unchanged; writer output is identical
* Completed the reader/writer naming alignment: the remaining class writers
  named ``set<Name>`` became ``write<Name>``, keyed child helpers named
  ``write<Name>(element, key, value)`` became ``set<Name>``, the four mismatched
  parser helpers were renamed (``readDefList`` → ``getDefList``,
  ``readCompuNominatorDenominator`` → ``getCompuNominatorDenominator``,
  ``readDependencyOnArtifact`` → ``getDependencyOnArtifact`` and
  ``getBswServiceDependencyIdent`` → ``readBswServiceDependencyIdent``), and
  ``getAdminData(element, key)`` became ``readAdminData(element, adminData)``
  to mirror ``writeAdminData``. The sync audit enforces the four prefix/shape
  pairs mechanically (Rule 0033). Writer output is unchanged
* Added the abstract ``BaseARXMLWriterLegacy`` and a concrete writer for every
  AUTOSAR 2.x and 3.x release (2.0–3.2.3), registered in ``ARXMLWriterFactory``.
  The 13 writer methods for the classes exclusive to 2.x/3.x (the ECUC value and
  container family, ``ModuleConfiguration`` and ``ConfigReferenceValue``) live in
  the new base; shared helpers were moved back into ``ARXMLWriter`` so both the
  legacy and 4.x writers see them. Schema-location sniffing cannot distinguish
  the 2.x/3.x releases, so use ``setARRelease()`` to select one explicitly
* Bundled and registered the R19-03 ``AUTOSAR_00047.xsd``, R26-11
  ``AUTOSAR_00055.xsd`` and the plain R25-11 ``AUTOSAR_00054.xsd`` variants for
  XSD validation, so ``setARRelease()`` and release sniffing work for those
  releases and their documents are validated on load and save; the obsolete
  ``autosar/R4.4.0/xsd/xml.xsd`` mirror is removed while the shared bundled copy
  remains available to the resolver
* Fixed the release-specific writers (``ARXMLWriterR4_3_1`` and
  ``ARXMLWriterR23_11``) dropping the computed contents of ``COMPU-SCALE`` and
  the ``SDX-REF``/``SDXF`` of ``SDG``; the override generator now reads schema
  members declared through ``xsd:choice`` and group references
* Added release-aware ``load()``/``save()`` facades and factories that select the
  reader and writer from the release declared in the file (PR #1052)
* ``AREnum`` values are validated in the ``value`` setter, so every assignment
  path is checked; ``setValue`` raises ``ValueError`` for a value outside the
  enumeration, and an empty value is no longer accepted. Reading an empty enum
  element raises in strict mode and leaves the member unset in warning mode
  (PR #1054)
* ``CalprmAxisCategoryEnum`` values are the XSD literals (``COM_AXIS``,
  ``FIX_AXIS``, ``RES_AXIS``, ``STD_AXIS``)
* ``TOPIC-CONTENT`` and ``CHAPTER-CONTENT`` contents are written and read inline
  under their owning element (both are XSD groups, not elements), and the
  ``CHAPTER-MODEL`` group is likewise inlined; the schema-less
  ``TOPIC-CONTENT`` / ``CHAPTER-CONTENT`` / ``CHAPTER-MODEL`` wrappers are no
  longer produced, so chapters and topics round-trip against the XSD
* The A2L display text element is written and read as ``A-2-L-DISPLAY-TEXT``;
  the R4.3.1 override now drops it automatically
* ``SwcInternalBehavior.handleTerminationAndRestart`` is typed as the new
  ``HandleTerminationAndRestartEnum`` (R4.3.1-only; the R23-11 writer drops it)
* The enum gate compares every ``AREnum`` against the R4.3.1 and R23-11 XSD
  enumerations per type and in both directions; the model is their union
* Validation parses untrusted XML with ``resolve_entities=False`` and
  ``no_network=True``; a known schema with a mismatching document namespace now
  raises in strict mode and warns in warning mode
* The command-line tools select the writer by the document's release

Version 1.9.9
-------------

* Completed the Group21 sync queue against the AUTOSAR R23-11 spec: documentation
  text model (``Note``, ``MlFormula``, ``DefList``/``DefItem``, ``EmphasisText``,
  ``IndexEntry``, ``Superscript``, ``Tt``, ``DocumentationContext``), inline
  attribute enums (``EEnum``, ``EEnumFont``, ``ExtIdClassEnum``, ``NoteTypeEnum``),
  and the ``Traceable`` base corrected to ``MultilanguageReferrable`` (PRs #1025,
  #1027)
* Split ``Identifiable``/``Traceable`` parser and writer helpers into level-only
  variants so the corrected base can be shared without ``isinstance`` dispatch
* Synced ``AclObjectSet`` (Group22) and registered the bundled R4.0.3/R4.1.3/
  R4.2.2/R4.3.1/R4.4.0 XSDs with the validator (PR #1029)
* Preserved model insertion order on round-trip for ``ARPackage``, ``AUTOSAR``,
  ``ResourceConsumption`` and ``SwcInternalBehavior``; fixed ``BswM``/
  ``SwcInternalBehavior`` writer element order to XSD sequence
* Added Rule 0029 (``WRITE-ORDER``) to the sync skill audit, checking writer
  element emission against the XSD ``xsd:sequence`` order
* Restored ``UDS-DTC-NUMBER`` on ``DIAGNOSTIC-EVENT-NEEDS`` for pre-R23-11
  releases via a Rule 0019 legacy merge on ``DiagnosticEventNeeds`` (optional
  R4.3.1 member, dual spec citations, full parser/writer coverage)
* Closed the Group27 deferred-9b rows: stamped ``ClientServerOperation``,
  ``ArgumentDataPrototype`` and ``ApplicationError``; documented that empty
  wrapper tags (``POSSIBLE-ERROR-REFS``, ``POSSIBLE-ERRORS``, ``ARGUMENTS``,
  ``ELEMENTS``) are XSD-valid and semantically identical to absent wrappers
* Made round-trip file comparison tolerant of formatting-only differences
  (BOM, XML comments, empty wrapper tags, vendor ``SW-ADDRMETHOD-REF``/
  ``OPTIONS`` ordering)
* Pinned the CI build matrix to ``ubuntu-24.04`` for Python 3.8/3.9
* Bumped project version metadata to 1.9.9

Version 1.9.8
-------------

* Synced the remaining Group19–Group22 queue classes to the AUTOSAR R23-11
  spec: 35 classes, including the 12-class ``SdgDef`` family (new
  ``SpecialDataDef`` module) and the new ``ModelRestrictionTypes`` module
  (``FullBindingTimeEnum``, ``AbstractValueRestriction``,
  ``AbstractVariationRestriction``), ``EvaluatedVariantSet``, ``EEnumFont``/
  ``EEnum`` (rehoused to ``InlineAttributeEnums``), and 14 ``PrimitiveTypes``
  literal classes; ``SymbolString`` gained its table's ``blueprintValue``/
  ``namePattern`` attributes (PR #871)
* Added SDG-DEF and EVALUATED-VARIANT-SET parser/writer coverage with
  ``ARPackage`` dispatch (``createSdgDef``, ``createEvaluatedVariantSet``)
* Flipped already-verified Group19–Group22 queue rows via the already-verified
  short-circuit rule; replaced fabricated docstrings on ``RegularExpression``,
  ``UriString`` and ``ReferrableSubtypesEnum`` with the verbatim spec Notes
* Retyped ``EcucUriReferenceDef.destinationUriRef`` and
  ``EcucContainerDef.destinationUriRefs`` to ``RefType`` (the
  ``EcucDestinationUriDefRefType`` phantom arbitration)
* Completed the Group1–Group12 sync queue (491 classes) against the AUTOSAR R23-11 spec: framework and ARPackage classes (``ReferenceBase``, ``MultilanguageReferrable``, ``Identifiable``, ``ShortNameFragment``), SWC components, port prototypes/interfaces and the full ComSpec family, RTE events, server call and mode access points, BSW behavior policies
* Synced the MSR data-model families: constants and value specifications, computation methods (``CompuConst`` family, ``CompuGenericMath``), data constraints, record layouts, calibration classes (``Prms``/``GeneralParameter`` family, ``SwCalprmAxisSet``, ``SwRecordLayout``), MSR query chapters and the documentation text model (``LParagraph``/``SlParagraph``, ``MixedContent*`` carriers, OASIS tables, figures, lists)
* Synced the variation-point family (``VariationPoint``, attribute-value variation points, ``PostBuildVariantCondition``/``Criterion``/``CriterionValue``, ``SwSystemconstValue``, ``ConditionByFormula``, ``FormulaExpression``) and timing classes (``OffsetTimingConstraint``, ``SynchronizationTimingConstraint``, ``TimingDescriptionEventChain``, ``MultidimensionalTime``, ``TDEventVfb``); retired the fabricated ``ConcreteTDEventVfb`` subclass and moved direct-use support onto ``TDEventVfb`` (PRs #806, #823, #827, #841)
* Synced the instance-reference families (composition, atomic SWC, system and ECU instance refs) and the mapping-set family (``DataTypeMappingSet``, ``PortInterfaceMappingSet``, ``ModeDeclarationMappingSet``, ``InterpolationRoutineMappingSet``, ``SwcBswMapping``) (PRs #818, #856, #860, #862, #869)
* Synced the system/communication families: network management (``NmConfig``, ``NmCluster`` family), Ethernet topology and TCP/IP props, frames and PDUs, NvBlock cluster, End-to-End protection, transformer (SOMEIP/TLV), diagnostics (``Dcm`` family, ``DiagnosticServiceInstance``), DLT/Log-and-Trace, DoIP, secure communication (TLS/crypto services, ``FirewallRule``, ``CryptoKeySlot``), blueprints, feature model, hardware resources and life cycles
* Unified the ``atpMixedString`` stereotype handling: interface-level ``AtpMixedString`` mixin redesign with the new ``StereotypeMixins`` module and ``MixedContentForUnitNames``; merged ``ARNumerical`` into ``Numerical`` (PRs #785, #798, #808, #823)
* Retyped ``VariableAccess.scope`` to the new ``VariableAccessScopeEnum`` and completed Group12 (``ParameterAccess`` gained its table's ``swDataDefProps``); fixed ``xml:space`` and VARIATION-POINT round-trip losses (PRs #812, #816, #841, #856)
* Bumped project version metadata to 1.9.8

Version 1.9.7
-------------

* Synced EcuInstance TCP/IP stack props classes to AUTOSAR R23-11 spec: ``TcpProps``
  (Table 3.111), ``UdpProps`` (Table 3.110), ``EthTcpIpProps`` (Table 3.109),
  ``TcpIpIcmpv4Props`` (Table 3.113), ``TcpIpIcmpv6Props`` (Table 3.114) with
  parser/writer coverage and ARPackage dispatch for ``EthTcpIpProps`` (PR #746)
* Corrected Group5 sync queue row statuses (deferred-9b classes remain unchecked
  until batch stamp confirmation)
* Bumped project version metadata to 1.9.7

Version 1.9.6
-------------

* Synced Group5 ServiceNeeds classes to R23-11 spec and renamed Ecuc RefType
  members (PR #739)

Version 1.9.5
-------------

* Added ``VariationPointCapable`` mixin; ``Identifiable`` reverted to spec (PR #714)

Version 1.9.4
-----------------------

* Synced SWC template classes to AUTOSAR R23-11 spec: ``AtomicSwComponentType``,
  ``SwcServiceDependency``, ``RunnableEntity``, ``WaitPoint``, ``ExternalTriggeringPoint``,
  ``ConsistencyNeeds``, ``RunnableEntityGroup``, ``Chapter``, ``PortPrototype`` annotations
* Synced ECUC template classes to AUTOSAR R23-11 spec: ``ECUCParameterDefTemplate``,
  ``EcucParameterDef``, ``EcucStringParamDef``, ``EcucFunctionNameDef``,
  ``EcucReferenceDef``, ``EcucDestinationUriPolicy``, ``EcucDerivation``, ``EcucQuery``,
  ``EcucConditionFormula``, doc block element classes, ``ModeInBswModuleDescriptionInstanceRef``
* Synced MSR text/data model classes: ``TextModel``, ``SwDataDefProps`` (full spec
  verification), ``SignalServiceTranslation``, ``NumericalOrText``
* Synced System/Network classes: ``Pdu``, ``FibexElement``, ``PackageableElement``,
  ``ISignal`` and Communication specs, ``NmNode``, ``J1939NmNode``, ``ObdControlServiceNeeds``
* Synced ``ImplementationDataType`` (Table D.37), ``DataPrototypeGroup``, InstanceRefs,
  ``ServiceNeeds``/``ServiceMapping``, ``ClientServerInterface`` accessors, ``AtpBlueprint``,
  ``BaseTypes``, ``Composition`` instance refs, ``InstantiationRTEEventProps``
* Added ``ShortNameFragment`` read/write support
* Added ``ExecutableEntityActivationReason`` support
* Added ``sync-autosar-class`` agent skill and AUTOSAR spec PDF reorganization
* Achieved full model test parity and fixed source import paths
* Bumped project version metadata to 1.9.4

Version 1.9.3
-------------

* Added parse/write support for ``NvDataInterface`` (PR #485)
* Added ``--unescape-entities`` parameter to ``arxml-format`` CLI to normalize
  ``&quot;`` / ``&apos;`` entities in attribute values (PR #495)
* Bumped project version metadata to 1.9.3

Version 1.9.2
-------------

* Added parse/write support for ``PREDEFINED-VARIANT`` and related reference
  lists under variant handling (PR #481)
* Added ``PredefinedVariant`` model reference and suffix APIs

Version 1.9.1
-------------

* Added ``SW-SYSTEMCONSTANT-VALUE-SET`` ARXML input/output support (PR #479)
* Added ``ARPackage`` APIs and tests for system constant value sets

Version 1.9.0
-------------

* Established baseline of the 1.9.x series

Version 1.8.7
-------------

* Corrected the base class of BswEvent
* Exported RunnableEntity class
* Added more class support for getDestType

Version 1.8.6
-------------

* Added support for NvProvideComSpec and NvRequireComSpec
* Improved ParameterAccess

Version 1.8.5
-------------

* Reorganized SwConnector class
* Raise error if short name of rootSwCompositionPrototype is invalid
* Added support for NvProvideComSpec
* Fixed duplicate short name of ARPackage and Other ARElements

Version 1.8.4
-------------

* Added support for BSW-SYNCHRONOUS-SERVER-CALL-POINT and RETURN-TYPE
* Added armodel-uuid-checker CLI tool
* Removed spaces in boolean type

Version 1.8.3
-------------

* Added support for SHORT-LABEL for VALUE
* Added support for MAX-DELTA-COUNTER-INIT, MAX-NO-NEW-OR-REPEATED-DATA, USER-DEFINED-TRANSFORMATION-COM-SPEC-PROPS, MASK

Version 1.8.2
-------------

* Fixed AUTOSAR XML schema issue

Version 1.8.1
-------------

* Added support for MODE-DECLARATION-MAPPING-SET, MODE-INTERFACE-MAPPING
* Added support for ECUC-MODULE-DEF, DOC-REVISION
* Added support for ECUC parameter definitions (Boolean, String, Integer, Float, Enumeration)
* Enabled same short name with different type to be added and located

Version 1.8.0
-------------

* Added support for DLT-USER-NEEDS
* Improved UUID check
* Improved find method of AbstractAUTOSAR to support validation of dest
* Added findXXX methods: findAtomicSwComponentType, findSystemSignal, findSystemSignalGroup, findPort, findVariableDataPrototype, findImplementationDataType

Version 1.7.9
-------------

* Improved BSW-MODULE-DESCRIPTION, BSW-INTERNAL-BEHAVIOR, LIFE-CYCLE-INFO-SET, PHYSICAL-DIMENSION
* Added support for ACTIVATION-POINTS, CALL-POINTS, LIFE-CYCLE-INFO, COLLECTION, KEYWORD-SET, FIGURE
* Added support for CLIENT-SERVER-INTERFACE-MAPPING, DTC-STATUS-CHANGE-NOTIFICATION-NEEDS
* Added test case for AUTOSAR_MOD_AISpecification_BaseTypes_Standard.arxml
* Added API to set AUTOSAR release version and correct schema will be set (AUTOSAR::setARRelease())
* Fixed conversion for float number in scientific notation

Version 1.7.8
-------------

* Added support for STATIC-MEMORYS, RECEPTION-POLICYS, VENDOR-API-INFIX, INCLUDED-MODE-DECLARATION-GROUP-SET, HW-ELEMENT
* Added support for FLEXRAY-FRAME, TYPE-MAPPING, DATA-TRANSFORMATION-SET
* Added support for FLEXRAY-COMMUNICATION-CONTROLLER, FLEXRAY-COMMUNICATION-CONNECTOR, FLEXRAY-PHYSICAL-CHANNEL, FLEXRAY-CLUSTER
* Added support for BSW-OPERATION-INVOKED-EVENT
* Improved SW-DATA-DEF-PROPS, SW-RECORD-LAYOUT-GROUP, BSW-MODULE-DESCRIPTION, BSW-CALLED-ENTITY
* Improved BSW-SCHEDULABLE-ENTITY, SW-SERVICE-ARG, RUNNABLE-ENTITY, I-SIGNAL-GROUP
* Improved END-TO-END-PROTECTION, BSW-INTERNAL-TRIGGER-OCCURRED-EVENT
* Fixed PROVIDED-MODE-GROUPS, MANAGED-MODE-GROUPS
* Enabled Flake8 and fixed Flake8 issues
* Added CompositionSwComponentType in AUTOSAR root model (getCompositionSwComponentTypes, getCompositionSwComponentType, addCompositionSwComponentType)
* Added duplicate UUID check

Version 1.7.7
-------------

* Added support for UDP-NM-CLUSTER, UDP-NM-CLUSTER-COUPLING, NM-IF-ECUS, UDP-NM-ECU
* Added support for TRANSMISSION-MODE-FALSE-TIMING, SECURED-I-PDU, MULTIPLEXED-I-PDU
* Added support for NM-PDU, SECURE-COMMUNICATION-PROPS-SET, SO-AD-ROUTING-GROUP
* Added support for ECU-RESOURCE-MAPPINGS, SW-IMPL-MAPPINGS, CAN-TP-CONFIG, DO-IP-TP-CONFIG
* Added support for LIN-TP-CONFIG, BSW-BACKGROUND-EVENT, BSW-DATA-RECEIVED-EVENT
* Added support for BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT, MODE-SWITCHED-ACK-EVENT, BACKGROUND-EVENT
* Improved ETHERNET-COMMUNICATION-CONNECTOR, ECU-INSTANCE, CAN-NM-NODE, NM-NODE
* Improved SDG, DATA-FILTER, USER-DEFINED-PDU, APPLICATION-ARRAY-DATA-TYPE
* Improved MODE-SWITCH-SENDER-COM-SPEC
* Access RootSwCompositionPrototype directly from AUTOSAR instance
* Created mapping for Implementation and InternalBehavior (AUTOSAR::getBehavior(), AUTOSAR::getImplementation())
* Improved Identifiable::setCategory with Raw String

Version 1.7.6
-------------

* Added support for PROVIDED-SERVICE-INSTANCE, MAC-MULTICAST-GROUP
* Added support for ASSOCIATED-COM-I-PDU-GROUP-REF, CAN-CONTROLLER-CONFIGURATION-REQUIREMENTS
* Added support for CAN-CONTROLLER-FD-REQUIREMENTS
* Improved AR-PACKAGE, LIN-TP-CONFIG, DIAGNOSTIC-SERVICE-TABLE, LIN-MASTER
* Improved IMPLEMENTATION-DATA-TYPE, ETHERNET-COMMUNICATION-CONTROLLER
* Improved I-SIGNAL-PORT, SYMBOL-PROPS, I-PDU-PORT
* Fixed I-PDU-MAPPING

Version 1.7.5
-------------

* Added support for DIAGNOSTIC-CONNECTION, DIAGNOSTIC-SERVICE-TABLE
* Added support for LIN-MASTER, LIN-COMMUNICATION-CONNECTOR, UDP-NM-CLUSTER, UDP-NM-NODE
* Added support for MULTIPLEXED-I-PDU, USER-DEFINED-I-PDU, USER-DEFINED-PDU
* Added support for GENERAL-PURPOSE-I-PDU, GENERAL-PURPOSE-PDU
* Added support for SECURE-COMMUNICATION-PROPS-SET, SO-AD-ROUTING-GROUP
* Added support for BUS-OFF-RECOVERY, SCHEDULE-TABLES, INFRASTRUCTURE-SERVICES
* Added support for GENERIC-TP, TCP-TP, UDP-TP, CONSUMED-SERVICE-INSTANCES
* Fixed SW-RECORD-LAYOUT-V-AXIS, SW-RECORD-LAYOUT-GROUP-AXIS
* Improved SOCKET-CONNECTION, SOCKET-ADDRESS

Version 1.7.4
-------------

* Added support for DIAGNOSTIC-EVENT-INFO-NEEDS, AR-TYPED-PER-INSTANCE-MEMORYS
* Added support for USED-DATA-ELEMENT, ETHERNET-COMMUNICATION-CONTROLLER
* Added support for ETHERNET-COMMUNICATION-CONNECTOR, ETHERNET-PHYSICAL-CHANNEL
* Added support for PHYSICAL-PROPS, SO-AD-CONFIG
* Improved MODE-SWITCH-RECEIVER-COM-SPEC, APPLICATION-ARRAY-DATA-TYPE

Version 1.7.3
-------------

* Added support for MEM-CLASS-SYMBOL, ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS
* Added support for STEP-SIZE, BSW-INTERRUPT-ENTITY, FLAT-MAP
* Added support for VARIABLE-AND-PARAMETER-INTERFACE-MAPPING, PORT-INTERFACE-MAPPING-SET
* Added support for DATA-MAPPINGS, ECU-STATE-MGR-USER-NEEDS, STACK-USAGES
* Added support for ROUGH-ESTIMATE-STACK-USAGE
* Improved PARAMETER-INTERFACE

Version 1.7.2
-------------

* Fixed invalidationPolicy of SenderReceiverInterface cannot be written in ARXML
* Added support for SW-ADDR-METHOD, DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS
* Added support for DIAGNOSTIC-ROUTINE-NEEDS, DIAGNOSTIC-VALUE-NEEDS
* Added support for DIAGNOSTIC-EVENT-NEEDS, CRYPTO-SERVICE-NEEDS
* Added support for DIAG-EVENT-DEBOUNCE-MONITOR-INTERNAL, ROLE-BASED-DATA-TYPE-ASSIGNMENT
* Added support for ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT, PR-PORT-PROTOTYPE

Version 1.7.1
-------------

* Added support for INTRODUCTION, LIST, SW-INTENDED-RESOLUTION, REFERENCE-BASE

Version 1.7.0
-------------

* Added support for SWC-TO-ECU-MAPPING, SW-MAPPINGS, ROOT-SOFTWARE-COMPOSITIONS
* Added support for SPEED, ECU-INSTANCE, COMM-CONTROLLERS
* Added support for CAN-COMMUNICATION-CONNECTOR, I-PDU-TIMING, DATA-FILTER
* Added support for EVENT-CONTROLLED-TIMING

Version 1.6.4
-------------

* Refactored the Implementation
* Fixed the Binary value
* Refactored the SwComponentType

Version 1.6.3
-------------

* Changed the Package structure according to AUTOSAR standard

Version 1.6.2
-------------

* Changed the AUTOSAR.clear() to AUTOSAR.new()
* Fixed several refactor methods issue

Version 1.6.1
-------------

* Organized the armodel package
* Added the Get/Set method for several classes

Version 1.6.0
-------------

* Added annotation support for Identifiable class
* Added ECUC support (EcucValueCollection, EcucModuleConfigurationValues, EcucContainerValue, EcucParameterValue, EcucAbstractReferenceValue)
* Added support for I-SIGNAL-GROUP, I-SIGNAL-I-PDU-GROUP, NM-CONFIG, NM-NODE, NM-CLUSTER
* Added support for CAN-NM-MODE, NM-ECU, SECURED-I-PDU, MODE-SWITCH-POINTS
* Created CLI (armodel-system-signal) to list all system signals

Version 1.5.0
-------------

* Fixed old ARElement (InitEvent, SwcTiming, ConstantMemory, ModeSwitchReceiverComSpec, MODE-ACCESS-POINTS)
* Added timestamp to AUTOSAR-VARIABLE-IREF, MODE-REQUEST-TYPE-MAP
* Added timing extension (TIMING-REQUIREMENTS, EXECUTION-ORDER-CONSTRAINT, EOC-EXECUTABLE-ENTITY-REF)
* Added communication support (LIN-CLUSTER, NM-PDU, LIN-UNCONDITIONAL-FRAME, CAN-FRAME, GATEWAY, I-SIGNAL)

Version 1.4.3
-------------

* Added support for writing BswCalledEntity, BswSchedulableEntity, BswImplementation
* Added support for writing ServiceSwComponentType, DataTypeMappingSet, ModeRequestTypeMap, PortInterface, ModeInterface
* Added support for reading ServiceSwComponentType, ModeRequestTypeMap, PortInterface, ModeInterface
* Refactored base ARType (ARFloat, ARNumerical, ARLiteral)
* Fixed Issue #22 - raise wrong Exception: Invalid ResourceConsumption of Implementation

Version 1.4.2
-------------

* Added support for reading EndToEndProtectionSet, EndToEndProtection, EndToEndProtectionVariablePrototype
* Added support for reading EndToEndDescription, ApplicationArrayDataType, SwRecordLayout
* Added support for reading SwCalprmAxisSet, SwCalprmAxis, ApplicationArrayElement, SwRecordLayoutGroup
* Added support for reading SwRecordLayoutGroupContent
* Added support for writing EndToEndProtectionSet, EndToEndProtection, EndToEndProtectionVariablePrototype
* Added support for writing EndToEndDescription, ApplicationArrayDataType, SwRecordLayout
* Added support for writing SwCalprmAxisSet, SwCalprmAxis, ApplicationArrayElement, SwRecordLayoutGroup
* Added support for writing SwRecordLayoutGroupContent, ImplementationDataType

Version 1.4.1
-------------

* Added support for reading ServerComSpec, PerInstanceMemory, PortDefinedArgumentValue
* Added support for reading DataWriteAccesses, NvBlockNeeds, CompositeNetworkRepresentation, PortGroup
* Added support for writing ServerComSpec, PerInstanceMemory, ServerCallPoint, ReadLocalVariable
* Added support for writing WrittenLocalVariable, PortDefinedArgumentValue, RVariableInAtomicSwcInstanceRef
* Added support for writing DataWriteAccesses, NvBlockNeeds, RecordValueSpecification
* Added support for writing CompositeNetworkRepresentation, PortGroup
* Moved ARPackage from the Elements

Version 1.4.0
-------------

* Added support for writing AUTOSAR model to arxml file (ARPackage, CompositionSwComponentType, CompuMethod, DataConstr, Unit)
* Added support for reading AUTOSAR model from arxml file (ConstantSpecification, DataConstr, Unit)

Version 1.3.0
-------------

* Added support to list all SwComponentType
* Added support to parse DelegationSwConnector
* Corrected class definitions of PPortInCompositionInstanceRef and RPortInCompositionInstanceRef

Version 1.2.0
-------------

* Added SwcImplementation support
* Added integer value for memory section alignment
* Removed required attributes for Implementation according to AUTOSAR standard 23R-11
* Changed START-ON-EVENT-REF to optional according to AUTOSAR standard 23R-11
* Changed HANDLE-OUT-OF-RANGE to optional according to AUTOSAR standard 23R-11
* Added SensorActuatorSwComponentType support
* Changed CATEGORY of COMPU-METHOD to optional
* Changed CAN-BE-INVOKED-CONCURRENTLY to optional

Version 1.1.0
-------------

* Added InitEvent support
* Added DataReceiveEvent support
* Added SwcModeSwitchEvent support

Version 1.0.0
-------------

* Added logging support
* Added <warning> option to disable exception raised
* Added BswMD support

Version 0.1.3
-------------

* Fixed attribute intervalType of Limit is empty issue

Version 0.1.2
-------------

* Added AsynchronousServerCallPoint support for ARXML

Version 0.1.1
-------------

* Added ARRAY category support for ImplementationDataType
