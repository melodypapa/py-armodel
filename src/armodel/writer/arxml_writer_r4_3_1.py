"""AUTOSAR R4.3.1 writer."""

import xml.etree.cElementTree as ET
from typing import cast

from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.parser.arxml_parser import DTC_KIND_XML_MAP
from armodel.writer.arxml_writer import (
    ARRAY_SIZE_HANDLING_XML_MAP,
    ARRAY_SIZE_SEMANTICS_XML_MAP,
    AUTO_COLLECT_XML_MAP,
    BYTE_ORDER_XML_MAP,
    DIAGNOSTIC_CONNECTED_INDICATOR_BEHAVIOR_XML_MAP,
    DIAGNOSTIC_EVENT_CLEAR_ALLOWED_XML_MAP,
    DIAGNOSTIC_EVENT_KIND_XML_MAP,
    DIAGNOSTIC_RECORD_TRIGGER_XML_MAP,
    DTC_FORMAT_TYPE_XML_MAP,
    HANDLE_OUT_OF_RANGE_XML_MAP,
    AbstractCanCommunicationControllerAttributes,
    AbstractServiceInstance,
    ApplicationRecordElement,
    ApplicationRuleBasedValueSpecification,
    ApplicationValueSpecification,
    ARElement,
    ARLiteral,
    ArrayValueSpecification,
    ARXMLWriter,
    BswDataSendPolicy,
    BswInternalBehavior,
    BswTriggerDirectImplementation,
    CanControllerFdConfiguration,
    CanFrameTriggering,
    CanNmNode,
    ClientComSpec,
    ClientServerOperation,
    Collection,
    CommunicationConnector,
    CommunicationController,
    CompositeRuleBasedValueSpecification,
    CompositionSwComponentType,
    CompuScale,
    ConstantReference,
    ConsumedEventGroup,
    ConsumedServiceInstance,
    ContainedIPduProps,
    ContainerIPdu,
    CouplingElement,
    CouplingPort,
    CouplingPortConnection,
    CouplingPortFifo,
    CryptoKeySlot,
    CryptoServiceNeeds,
    DataPrototypeMapping,
    DataPrototypeTransformationProps,
    DiagnosticAccessPermission,
    DiagnosticComControlClass,
    DiagnosticComControlSpecificChannel,
    DiagnosticComControlSubNodeChannel,
    DiagnosticConnectedIndicator,
    DiagnosticDataElement,
    DiagnosticEvent,
    DiagnosticExtendedDataRecord,
    DiagnosticFreezeFrame,
    DiagnosticIOControl,
    DiagnosticIumpr,
    DiagnosticIumprGroup,
    DiagnosticMapping,
    DiagnosticMemoryDestination,
    DiagnosticMemoryDestinationPrimary,
    DiagnosticParameter,
    DiagnosticRequestOnBoardMonitoringTestResults,
    DiagnosticRequestRoutineResults,
    DiagnosticResponseOnEvent,
    DiagnosticResponseOnEventClass,
    DiagnosticSecurityAccess,
    DiagnosticServiceDataMapping,
    DiagnosticServiceSwMapping,
    DiagnosticSessionControlClass,
    DiagnosticTestResult,
    DoIpLogicAddress,
    DtcStatusChangeNotificationNeeds,
    EcucAbstractReferenceDef,
    EcucAbstractReferenceValue,
    EcucContainerDef,
    EcucModuleConfigurationValues,
    EcuInstance,
    EndToEndTransformationComSpecProps,
    EndToEndTransformationDescription,
    EOCExecutableEntityRefGroup,
    EthernetCommunicationConnector,
    EthGlobalTimeDomainProps,
    EthGlobalTimeManagedCouplingPort,
    EventHandler,
    ExecutionOrderConstraint,
    GlobalTimeDomain,
    GlobalTimeEthMaster,
    GlobalTimeMaster,
    GlobalTimeSlave,
    HwPin,
    Identifiable,
    ImplementationDataType,
    ImplementationDataTypeElement,
    InstantiationDataDefProps,
    ISignalPort,
    J1939NmCluster,
    J1939NmNode,
    LinCommunicationConnector,
    LinErrorResponse,
    LinPhysicalChannel,
    LinSlaveConfig,
    LinTpNode,
    ModeSwitchEventTriggeredActivity,
    NmCluster,
    NonqueuedSenderComSpec,
    NotAvailableValueSpecification,
    NumericalRuleBasedValueSpecification,
    NumericalValueSpecification,
    NvBlockDataMapping,
    NvBlockDescriptor,
    NvBlockNeeds,
    NvBlockSwComponentType,
    ObdMonitorServiceNeeds,
    Optional,
    Pdu,
    PduTriggering,
    PhysicalChannel,
    PncMapping,
    ProvidedServiceInstance,
    ReceiverComSpec,
    RecordValueSpecification,
    ReferenceValueSpecification,
    RoleBasedPortAssignment,
    RPortPrototype,
    Sdg,
    SecuredIPdu,
    SecureOnBoardCommunicationNeeds,
    SenderReceiverInterface,
    ServiceDependency,
    SoAdConfig,
    SocketAddress,
    SomeipSdClientEventGroupTimingConfig,
    SomeipSdClientServiceInstanceConfig,
    SomeipSdServerServiceInstanceConfig,
    SomeipTpConfig,
    SomeipTpConnection,
    SOMEIPTransformationProps,
    SwComponentType,
    System,
    SystemMapping,
    TagWithOptionalValue,
    TcpTp,
    TDEventBswInternalBehavior,
    TDEventBswModeDeclaration,
    TDEventBswModule,
    TDEventComplex,
    TDEventFrame,
    TDEventFrameEthernet,
    TDEventFrClusterCycleStart,
    TDEventIPdu,
    TDEventISignal,
    TDEventModeDeclaration,
    TDEventOperation,
    TDEventSLLETPort,
    TDEventSwcInternalBehavior,
    TDEventSwcInternalBehaviorReference,
    TDEventTrigger,
    TDEventTTCanCycleStart,
    TDEventVariableDataPrototype,
    TDEventVfb,
    TDEventVfbReference,
    TextValueSpecification,
    TimingDescriptionEvent,
    TimingDescriptionEventChain,
    TimingEvent,
    TimingExtension,
    TransformerHardErrorEvent,
    TriggerIPduSendCondition,
    TtcanAbsolutelyScheduledTiming,
    UdpNmNode,
)


class ARXMLWriterR4_3_1(ARXMLWriter):
    """Writer for AUTOSAR R4.3.1."""

    def writeDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "CONSIDER-PTO-STATUS", needs.getConsiderPtoStatus())
        refs = needs.getDeferringFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "DEFERRING-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "DEFERRING-FID-REF", ref)
        self.writeDiagEventDebounceAlgorithm(child_element, needs)
        self._writeEnumToken(child_element, "DTC-KIND", needs.getDtcKind(), DTC_KIND_XML_MAP)
        self.setChildElementOptionalRefType(child_element, "INHIBITING-FID-REF", needs.getInhibitingFidRef())
        refs = needs.getInhibitingSecondaryFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "INHIBITING-SECONDARY-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "INHIBITING-SECONDARY-FID-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))

    def writeSignalServiceTranslationPropsSet(self, element: ET.Element, props_set: SignalServiceTranslationPropsSet):
        self.logger.warning("Skipping SignalServiceTranslationPropsSet <%s>: not defined in AUTOSAR R4.3.1" % props_set.getShortName())

    # BEGIN GENERATED VERSION OVERRIDES
    def writeAbstractCanCommunicationControllerAttributes(self, element: ET.Element, attributes: AbstractCanCommunicationControllerAttributes):
        self.writeARObject(element, attributes)
        self.setCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-ATTRIBUTES", attributes.getCanControllerFdAttributes())
        self.setCanControllerFdConfigurationRequirements(element, "CAN-CONTROLLER-FD-REQUIREMENTS", attributes.getCanControllerFdRequirements())

    def writeAbstractServiceInstance(self, element: ET.Element, instance: AbstractServiceInstance):
        if instance is not None:
            self.writeIdentifiable(element, instance)
            refs = instance.getRoutingGroupRefs()
            if len(refs) > 0:
                routing_groups_element = ET.SubElement(element, "ROUTING-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(routing_groups_element, "ROUTING-GROUP-REF", ref)

    def writeApplicationRecordElement(self, element: ET.Element, prototype: ApplicationRecordElement):
        child_element = ET.SubElement(element, "APPLICATION-RECORD-ELEMENT")
        self.writeApplicationCompositeElementDataPrototype(child_element, prototype)

    def writeArrayValueSpecification(self, element: ET.Element, value_spec: ArrayValueSpecification):
        value_spec_tag = ET.SubElement(element, "ARRAY-VALUE-SPECIFICATION")
        self.writeValueSpecification(value_spec_tag, value_spec)
        sub_elements = value_spec.getElements()
        if len(sub_elements) > 0:
            elements_tag = ET.SubElement(value_spec_tag, "ELEMENTS")
            for sub_element in sub_elements:
                if isinstance(sub_element, NumericalValueSpecification):
                    self.writeNumericalValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ApplicationValueSpecification):
                    self.writeApplicationValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ApplicationRuleBasedValueSpecification):
                    self.writeApplicationRuleBasedValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, CompositeRuleBasedValueSpecification):
                    self.writeCompositeRuleBasedValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, NumericalRuleBasedValueSpecification):
                    self.writeNumericalRuleBasedValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, TextValueSpecification):
                    self.writeTextValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ConstantReference):
                    self.setConstantReference(elements_tag, sub_element)
                elif isinstance(sub_element, ArrayValueSpecification):
                    self.writeArrayValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, RecordValueSpecification):
                    self.writeRecordValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ReferenceValueSpecification):
                    self.writeReferenceValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, NotAvailableValueSpecification):
                    self.writeNotAvailableValueSpecification(elements_tag, sub_element)
                else:
                    self.notImplemented("Unsupported element type of <%s> of ArrayValueSpecification" % type(sub_element))

    def writeBswDataSendPolicy(self, element: ET.Element, policy: BswDataSendPolicy):
        child_element = ET.SubElement(element, "BSW-DATA-SEND-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "PROVIEDE-DATA-REF", policy.getProviedeDataRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehavior(self, element: ET.Element, behavior: BswInternalBehavior):
        child_element = ET.SubElement(element, "BSW-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)
        self.writeBswInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeBswInternalBehaviorBswPerInstanceMemoryPolicies(child_element, behavior)
        self.writeBswInternalBehaviorClientPolicies(child_element, behavior)
        self.writeBswInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeBswInternalBehaviorIncludedDataTypeSets(child_element, behavior)
        self.writeBswInternalBehaviorInternalTriggeringPointPolicies(child_element, behavior)
        self.writeBswInternalBehaviorParameterPolicies(child_element, behavior)
        self.writeBswInternalBehaviorReleasedTriggerPolicies(child_element, behavior)
        self.writeBswInternalBehaviorDataSendPolicies(child_element, behavior)
        self.writeBswInternalBehaviorVariationPointProxies(child_element, behavior)
        self.writeBswInternalBehaviorInternalTriggeringPoints(child_element, behavior)
        self.writeBswInternalBehaviorEntities(child_element, behavior)
        self.writeBswInternalBehaviorEvents(child_element, behavior)
        self.writeBswInternalBehaviorTriggerDirectImplementations(child_element, behavior)
        self.writeBswInternalBehaviorModeSenderPolicy(child_element, behavior)
        self.writeBswInternalBehaviorModeReceiverPolicies(child_element, behavior)
        self.writeBswInternalBehaviorServiceDependencies(child_element, behavior)
        self.writeBswInternalBehaviorPerInstanceParameters(child_element, behavior)
        self.writeBswInternalBehaviorSchedulerNamePrefixes(child_element, behavior)
        self.writeBswInternalBehaviorReceptionPolicies(child_element, behavior)
        self.writeBswInternalBehaviorDistinguishedPartitions(child_element, behavior)

    def setBswTriggerDirectImplementation(self, element: ET.Element, implementation: BswTriggerDirectImplementation):
        child_element = ET.SubElement(element, "BSW-TRIGGER-DIRECT-IMPLEMENTATION")
        self.setChildElementOptionalRefType(child_element, "MASTERED-TRIGGER-REF", implementation.getMasteredTriggerRef())
        self.setChildElementOptionalIdentifier(child_element, "TASK", implementation.getTask())
        self.writeVariationPointCapable(child_element, implementation)

    def setCanControllerFdConfiguration(self, element: ET.Element, key: str, configuration: Optional[CanControllerFdConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, configuration)
            self.setChildElementOptionalPositiveInteger(child_element, "PADDING-VALUE", configuration.getPaddingValue())
            self.setChildElementOptionalPositiveInteger(child_element, "PROP-SEG", configuration.getPropSeg())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-JUMP-WIDTH", configuration.getSyncJumpWidth())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-1", configuration.getTimeSeg1())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-2", configuration.getTimeSeg2())
            self.setChildElementOptionalBooleanValue(child_element, "TX-BIT-RATE-SWITCH", configuration.getTxBitRateSwitch())

    def writeCanFrameTriggering(self, element: ET.Element, triggering: CanFrameTriggering):
        self.logger.debug("WRite CanFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "CAN-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        timings = triggering.getAbsolutelyScheduledTimings()
        if len(timings) > 0:
            timings_element = ET.SubElement(child_element, "ABSOLUTELY-SCHEDULED-TIMINGS")
            for timing in timings:
                if isinstance(timing, TtcanAbsolutelyScheduledTiming):
                    self.writeTtcanAbsolutelyScheduledTiming(timings_element, timing)
                else:
                    self.notImplemented("Unsupported AbsolutelyScheduledTiming <%s>" % type(timing))
        addressing_mode = triggering.getCanAddressingMode()
        if addressing_mode is not None:
            addressing_mode_element = ET.SubElement(child_element, "CAN-ADDRESSING-MODE")
            addressing_mode_element.text = addressing_mode.getValue()
        rx_behavior = triggering.getCanFrameRxBehavior()
        if rx_behavior is not None:
            rx_behavior_element = ET.SubElement(child_element, "CAN-FRAME-RX-BEHAVIOR")
            rx_behavior_element.text = rx_behavior.getValue()
        tx_behavior = triggering.getCanFrameTxBehavior()
        if tx_behavior is not None:
            tx_behavior_element = ET.SubElement(child_element, "CAN-FRAME-TX-BEHAVIOR")
            tx_behavior_element.text = tx_behavior.getValue()
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "J-1939-REQUESTABLE", triggering.getJ1939requestable())
        self.setRxIdentifierRange(child_element, "RX-IDENTIFIER-RANGE", triggering.getRxIdentifierRange())
        self.setChildElementOptionalPositiveInteger(child_element, "RX-MASK", cast(Integer, triggering.getRxMask()))
        self.setChildElementOptionalPositiveInteger(child_element, "TX-MASK", cast(Integer, triggering.getTxMask()))

    def writeCanNmNode(self, element: ET.Element, nm_node: CanNmNode):
        self.logger.debug("write CanNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "CAN-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-FILTER-ENABLED", nm_node.getNmCarWakeUpFilterEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-RX-ENABLED", nm_node.getNmCarWakeUpRxEnabled())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-REDUCED-TIME", nm_node.getNmMsgReducedTime())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeClientComSpec(self, element: ET.Element, com_spec: ClientComSpec):
        self.logger.debug("writeClientComSpec")
        child_element = ET.SubElement(element, "CLIENT-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", com_spec.getOperationRef())
        self.writeTransformationComSpecPropss(child_element, com_spec.getTransformationComSpecProps())

    def writeClientServerOperation(self, element: ET.Element, operation: ClientServerOperation):
        self.logger.debug("writeClientServerOperation %s" % operation.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION")
        self.writeIdentifiable(child_element, operation)
        self.writeClientServerOperationArguments(child_element, operation)
        self.writeClientServerOperationPossibleErrorRefs(child_element, operation)

    def writeCollection(self, element: ET.Element, collection: Collection):
        if collection is not None:
            child_element = ET.SubElement(element, "COLLECTION")
            self.writeIdentifiable(child_element, collection)
            auto_collect = collection.getAutoCollect()
            if auto_collect is not None:
                token = AUTO_COLLECT_XML_MAP.get(auto_collect.getValue())
                if token is None:
                    self.notImplemented("Unsupported AUTO-COLLECT <%s>" % auto_collect.getValue())
                else:
                    auto_collect_element = ET.SubElement(child_element, "AUTO-COLLECT")
                    auto_collect_element.text = token
            self.setChildElementOptionalIdentifier(child_element, "ELEMENT-ROLE", collection.getElementRole())
            self.writeCollectionElementRefs(child_element, collection)
            self.writeCollectionSourceElementRefs(child_element, collection)
            collected_instance_irefs = collection.getCollectedInstanceIRefs()
            if len(collected_instance_irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "COLLECTED-INSTANCE-IREFS")
                for instance_ref in collected_instance_irefs:
                    self.setAnyInstanceRef(irefs_tag, "COLLECTED-INSTANCE-IREF", instance_ref)
            source_instance_irefs = collection.getSourceInstanceIRefs()
            if len(source_instance_irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "SOURCE-INSTANCE-IREFS")
                for instance_ref in source_instance_irefs:
                    self.setAnyInstanceRef(irefs_tag, "SOURCE-INSTANCE-IREF", instance_ref)
            return child_element

    def writeCommunicationConnector(self, element: ET.Element, connector: CommunicationConnector):
        self.writeIdentifiable(element, connector)
        self.setChildElementOptionalRefType(element, "COMM-CONTROLLER-REF", connector.getCommControllerRef())
        self.writeCommunicationConnectorEcuCommPortInstances(element, connector)
        self.setChildElementOptionalLiteral(element, "PNC-GATEWAY-TYPE", connector.getPncGatewayType())

    def writeCommunicationController(self, element: ET.Element, controller: CommunicationController):
        pass

    def writeCompositeRuleBasedValueSpecification(self, element: ET.Element, value_spec: CompositeRuleBasedValueSpecification):
        if value_spec is not None:
            child_element = ET.SubElement(element, "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION")
            self.writeValueSpecification(child_element, value_spec)
            self.setChildElementOptionalIdentifier(child_element, "RULE", value_spec.getRule())
            arguments = value_spec.getArguments()
            if len(arguments) > 0:
                arguments_tag = ET.SubElement(child_element, "ARGUMENTS")
                for argument in arguments:
                    if isinstance(argument, CompositeRuleBasedValueSpecification):
                        self.writeCompositeRuleBasedValueSpecification(arguments_tag, argument)
                    elif isinstance(argument, ArrayValueSpecification):
                        self.writeArrayValueSpecification(arguments_tag, argument)
                    elif isinstance(argument, RecordValueSpecification):
                        self.writeRecordValueSpecification(arguments_tag, argument)
                    elif isinstance(argument, ConstantReference):
                        self.setConstantReference(arguments_tag, argument)
                    else:
                        self.notImplemented("Unsupported argument type of <%s> of CompositeRuleBasedValueSpecification" % type(argument))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-SIZE-TO-FILL", value_spec.getMaxSizeToFill())

    def writeCompositionSwComponentType(self, parent: ET.Element, sw_component: CompositionSwComponentType):
        child_element = ET.SubElement(parent, "COMPOSITION-SW-COMPONENT-TYPE")
        self.writeSwComponentType(child_element, sw_component)
        self.writeCompositionSwComponentTypeComponents(child_element, sw_component)
        self.writeCompositionSwComponentTypeSwConnectors(child_element, sw_component)
        self.writeCompositionSwComponentTypeConstantValueMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeDataTypeMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeInstantiationRTEEventProps(child_element, sw_component)

    def writeCompuScale(self, element: ET.Element, key: str, compu_scale: CompuScale):
        if compu_scale is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu_scale)
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", compu_scale.getShortLabel())
            self.setChildElementOptionalLiteral(child_element, "SYMBOL", compu_scale.getSymbol())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", compu_scale.getDesc())
            self.setChildElementOptionalPositiveInteger(child_element, "MASK", cast(Integer, compu_scale.getMask()))
            self.setChildLimitElement(child_element, "LOWER-LIMIT", compu_scale.getLowerLimit())
            self.setChildLimitElement(child_element, "UPPER-LIMIT", compu_scale.getUpperLimit())
            self.setCompuConst(child_element, "COMPU-INVERSE-VALUE", compu_scale.getCompuInverseValue())

    def writeConsumedEventGroup(self, element: ET.Element, group: ConsumedEventGroup):
        if group is not None:
            child_element = ET.SubElement(element, "CONSUMED-EVENT-GROUP")
            self.writeIdentifiable(child_element, group)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-ENDPOINT-REF", group.getApplicationEndpointRef())
            self.setChildElementOptionalPositiveInteger(child_element, "EVENT-GROUP-IDENTIFIER", cast(Integer, group.getEventGroupIdentifier()))
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, group.getPriority()))
            self.writeConsumedEventGroupRoutingGroupRefs(child_element, group)
            self.setSdClientConfig(child_element, "SD-CLIENT-CONFIG", group.getSdClientConfig())

    def writeConsumedServiceInstance(self, element: ET.Element, instance: ConsumedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "CONSUMED-SERVICE-INSTANCE")
            self.writeAbstractServiceInstance(child_element, instance)
            self.writeConsumedServiceInstanceConsumedEventGroups(child_element, instance)
            self.setChildElementOptionalRefType(child_element, "PROVIDED-SERVICE-INSTANCE-REF", instance.getProvidedServiceInstanceRef())
            self.setSdClientConfig(child_element, "SD-CLIENT-CONFIG", instance.getSdClientConfig())

    def writeContainedIPduProps(self, element: ET.Element, props: Optional[ContainedIPduProps]):
        if props is not None:
            child_element = ET.SubElement(element, "CONTAINED-I-PDU-PROPS")
            self.setChildElementOptionalLiteral(child_element, "COLLECTION-SEMANTICS", props.getCollectionSemantics())
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID-LONG-HEADER", cast(Integer, props.getHeaderIdLongHeader()))
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID-SHORT-HEADER", cast(Integer, props.getHeaderIdShortHeader()))
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", cast(Integer, props.getOffset()))
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", props.getTimeout())
            self.setChildElementOptionalLiteral(child_element, "TRIGGER", props.getTrigger())
            self.setChildElementOptionalPositiveInteger(child_element, "UPDATE-INDICATION-BIT-POSITION", cast(Integer, props.getUpdateIndicationBitPosition()))

    def writeContainerIPdu(self, element: ET.Element, i_pdu: ContainerIPdu):
        self.logger.debug("Write ContainerIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "CONTAINER-I-PDU")
        self.writeIPdu(child_element, i_pdu)
        refs = i_pdu.getContainedPduTriggeringRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "CONTAINED-PDU-TRIGGERING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTAINED-PDU-TRIGGERING-REF", ref)
        self.setChildElementOptionalTimeValue(child_element, "CONTAINER-TIMEOUT", i_pdu.getContainerTimeout())
        self.setChildElementOptionalLiteral(child_element, "CONTAINER-TRIGGER", i_pdu.getContainerTrigger())
        self.setChildElementOptionalLiteral(child_element, "HEADER-TYPE", i_pdu.getHeaderType())
        self.setChildElementOptionalLiteral(child_element, "RX-ACCEPT-CONTAINED-I-PDU", i_pdu.getRxAcceptContainedIPdu())
        self.setChildElementOptionalPositiveInteger(child_element, "THRESHOLD-SIZE", cast(Integer, i_pdu.getThresholdSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "UNUSED-BIT-PATTERN", cast(Integer, i_pdu.getUnusedBitPattern()))

    def writeCouplingElement(self, element: ET.Element, coupling_element: CouplingElement):
        self.logger.debug("Set CouplingElement %s" % coupling_element.getShortName())
        child_element = ET.SubElement(element, "COUPLING-ELEMENT")
        self.writeIdentifiable(child_element, coupling_element)
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CLUSTER-REF", coupling_element.getCommunicationClusterRef())
        ports = coupling_element.getCouplingPorts()
        if len(ports) > 0:
            ports_element = ET.SubElement(child_element, "COUPLING-PORTS")
            for port in ports:
                if isinstance(port, CouplingPort):
                    self.writeCouplingPort(ports_element, port)
                else:
                    self.notImplemented("Unsupported CouplingPort <%s>" % type(port))
        self.setChildElementOptionalLiteral(child_element, "COUPLING-TYPE", coupling_element.getCouplingType())
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", coupling_element.getEcuInstanceRef())

    def writeCouplingPort(self, element: ET.Element, port: CouplingPort):
        child_element = ET.SubElement(element, "COUPLING-PORT")
        self.writeIdentifiable(child_element, port, write_variation_point=False)
        self.setChildElementOptionalLiteral(child_element, "CONNECTION-NEGOTIATION-BEHAVIOR", port.getConnectionNegotiationBehavior())
        self.setCouplingPortDetails(child_element, "COUPLING-PORT-DETAILS", port.getCouplingPortDetails())
        self.setChildElementOptionalLiteral(child_element, "COUPLING-PORT-ROLE", port.getCouplingPortRole())
        self.setChildElementOptionalRefType(child_element, "DEFAULT-VLAN-REF", port.getDefaultVlanRef())
        self.setChildElementOptionalLiteral(child_element, "MAC-LAYER-TYPE", port.getMacLayerType())
        refs = port.getMacMulticastAddressRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "MAC-MULTICAST-ADDRESS-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "MAC-MULTICAST-ADDRESS-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "PHYSICAL-LAYER-TYPE", port.getPhysicalLayerType())
        refs = port.getPncMappingRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "PNC-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "PNC-MAPPING-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "RECEIVE-ACTIVITY", port.getReceiveActivity())
        self.writeCouplingPortVlanMemberships(child_element, port)
        self.setChildElementOptionalRefType(child_element, "VLAN-MODIFIER-REF", port.getVlanModifierRef())
        self.writeVariationPointCapable(child_element, port)

    def writeCouplingPortConnection(self, element: ET.Element, connection: CouplingPortConnection):
        child_element = ET.SubElement(element, "COUPLING-PORT-CONNECTION")
        self.writeARObject(child_element, connection)
        self.setChildElementOptionalRefType(child_element, "FIRST-PORT-REF", connection.getFirstPortRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-PORT-REF", connection.getSecondPortRef())

    def writeCouplingPortFifo(self, element: ET.Element, fifo: CouplingPortFifo):
        if fifo is not None:
            child_element = ET.SubElement(element, "COUPLING-PORT-FIFO")
            self.writeIdentifiable(child_element, fifo)
            classes = fifo.getAssignedTrafficClasses()
            if len(classes) > 0:
                classes_element = ET.SubElement(child_element, "ASSIGNED-TRAFFIC-CLASSS")
                for value in classes:
                    self.setChildElementOptionalPositiveInteger(classes_element, "ASSIGNED-TRAFFIC-CLASS", cast(Integer, value))
            self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-FIFO-LENGTH", cast(Integer, fifo.getMinimumFifoLength()))

    def writeCryptoKeySlot(self, element: ET.Element, key_slot: CryptoKeySlot):
        if key_slot is not None:
            self.logger.debug("Write CryptoKeySlot <%s>" % key_slot.getShortName())
            child_element = ET.SubElement(element, "CRYPTO-KEY-SLOT")
            self.writeIdentifiable(child_element, key_slot)

    def writeCryptoServiceNeeds(self, element: ET.Element, needs: CryptoServiceNeeds):
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-KEY-LENGTH", cast(Integer, needs.getMaximumKeyLength()))

    def setDataPrototypeMapping(self, element: ET.Element, mapping: DataPrototypeMapping):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "FIRST-DATA-PROTOTYPE-REF", mapping.getFirstDataPrototypeRef())
        self.setChildElementOptionalRefType(child_element, "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF", mapping.getFirstToSecondDataTransformationRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-DATA-PROTOTYPE-REF", mapping.getSecondDataPrototypeRef())
        sub_elements = mapping.getSubElementMappings()
        if len(sub_elements) > 0:
            sub_tag = ET.SubElement(child_element, "SUB-ELEMENT-MAPPINGS")
            for sub_element in sub_elements:
                self.setSubElementMapping(sub_tag, sub_element)
        text_tables = mapping.getTextTableMappings()
        if len(text_tables) > 0:
            text_tag = ET.SubElement(child_element, "TEXT-TABLE-MAPPINGS")
            for text_table in text_tables:
                self.setTextTableMapping(text_tag, text_table)

    def writeDataPrototypeTransformationProps(self, element: ET.Element, props: DataPrototypeTransformationProps):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-TRANSFORMATION-PROPS")
        self.writeARObject(child_element, props)
        self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION-PROPS", props.getNetworkRepresentationProps())
        self.setChildElementOptionalRefType(child_element, "TRANSFORMATION-PROPS-REF", props.getTransformationPropsRef())

    def writeDiagnosticAccessPermission(self, element: ET.Element, permission: DiagnosticAccessPermission):
        self.logger.debug("Write DiagnosticAccessPermission %s" % permission.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ACCESS-PERMISSION")
        self.writeIdentifiable(child_element, permission)
        session_refs = permission.getDiagnosticSessionRefs()
        if len(session_refs) > 0:
            refs_tag = ET.SubElement(child_element, "DIAGNOSTIC-SESSION-REFS")
            for ref in session_refs:
                self.setChildElementOptionalRefType(refs_tag, "DIAGNOSTIC-SESSION-REF", ref)
        self.setChildElementOptionalRefType(child_element, "ENVIRONMENTAL-CONDITION-REF", permission.getEnvironmentalConditionRef())
        level_refs = permission.getSecurityLevelRefs()
        if len(level_refs) > 0:
            refs_tag = ET.SubElement(child_element, "SECURITY-LEVEL-REFS")
            for ref in level_refs:
                self.setChildElementOptionalRefType(refs_tag, "SECURITY-LEVEL-REF", ref)

    def writeDiagnosticComControlClass(self, element: ET.Element, com_control_class: DiagnosticComControlClass):
        self.logger.debug("Write DiagnosticComControlClass %s" % com_control_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-CLASS")
        self.writeIdentifiable(child_element, com_control_class)
        all_channels = com_control_class.getAllChannels()
        if len(all_channels) > 0:
            channels_tag = ET.SubElement(child_element, "ALL-CHANNELS-REFS")
            for ref in all_channels:
                self.setChildElementOptionalRefType(channels_tag, "ALL-CHANNELS-REF", ref)

    def writeDiagnosticComControlSpecificChannel(self, element: ET.Element, channel: DiagnosticComControlSpecificChannel):
        self.logger.debug("Write DiagnosticComControlSpecificChannel")
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-SPECIFIC-CHANNEL")
        self.setChildElementOptionalRefType(child_element, "SPECIFIC-CHANNEL-REF", channel.getSpecificChannel())
        self.setChildElementOptionalPositiveInteger(child_element, "SUBNET-NUMBER", cast(Integer, channel.getSubnetNumber()))

    def writeDiagnosticComControlSubNodeChannel(self, element: ET.Element, channel: DiagnosticComControlSubNodeChannel):
        self.logger.debug("Write DiagnosticComControlSubNodeChannel")
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-SUB-NODE-CHANNEL")
        self.setChildElementOptionalRefType(child_element, "SUB-NODE-CHANNEL-REF", channel.getSubNodeChannel())
        self.setChildElementOptionalPositiveInteger(child_element, "SUB-NODE-NUMBER", cast(Integer, channel.getSubNodeNumber()))

    def writeDiagnosticConnectedIndicator(self, element: ET.Element, connected_indicator: DiagnosticConnectedIndicator):
        self.logger.debug("Write DiagnosticConnectedIndicator")
        connected_indicator_element = ET.SubElement(element, "DIAGNOSTIC-CONNECTED-INDICATOR")
        self._writeEnumToken(connected_indicator_element, "BEHAVIOR", connected_indicator.getBehavior(), DIAGNOSTIC_CONNECTED_INDICATOR_BEHAVIOR_XML_MAP)
        self.setChildElementOptionalRefType(connected_indicator_element, "HEALING-CYCLE-REF", connected_indicator.getHealingCycleRef())
        self.setChildElementOptionalRefType(connected_indicator_element, "INDICATOR-REF", connected_indicator.getIndicatorRef())

    def writeDiagnosticDataElement(self, element: ET.Element, data_element: DiagnosticDataElement):
        self.logger.debug("Write DiagnosticDataElement %s" % data_element.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-ELEMENT")
        self.writeIdentifiable(child_element, data_element, write_variation_point=False)
        self._writeEnumToken(child_element, "ARRAY-SIZE-SEMANTICS", data_element.getArraySizeSemantics(), ARRAY_SIZE_SEMANTICS_XML_MAP)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUMBER-OF-ELEMENTS", cast(Integer, data_element.getMaxNumberOfElements()))
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", data_element.getSwDataDefProps())
        self.writeVariationPoint(child_element, data_element.getVariationPoint())

    def writeDiagnosticEvent(self, element: ET.Element, event: DiagnosticEvent):
        self.logger.debug("Write DiagnosticEvent %s" % event.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT")
        self.writeIdentifiable(child_element, event)
        indicators = event.getConnectedIndicators()
        if len(indicators) > 0:
            indicators_element = ET.SubElement(child_element, "CONNECTED-INDICATORS")
            for indicator in indicators:
                self.writeDiagnosticConnectedIndicator(indicators_element, indicator)
        self._writeEnumToken(child_element, "EVENT-CLEAR-ALLOWED", event.getEventClearAllowed(), DIAGNOSTIC_EVENT_CLEAR_ALLOWED_XML_MAP)
        self._writeEnumToken(child_element, "EVENT-KIND", event.getEventKind(), DIAGNOSTIC_EVENT_KIND_XML_MAP)
        self.setChildElementOptionalBooleanValue(child_element, "PRESTORAGE-FREEZE-FRAME", event.getPrestorageFreezeFrame())
        self.setChildElementOptionalBooleanValue(child_element, "RECOVERABLE-IN-SAME-OPERATION-CYCLE", event.getRecoverableInSameOperationCycle())

    def writeDiagnosticExtendedDataRecord(self, element: ET.Element, record: DiagnosticExtendedDataRecord):
        self.logger.debug("Write DiagnosticExtendedDataRecord %s" % record.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EXTENDED-DATA-RECORD")
        self.writeIdentifiable(child_element, record)
        record_elements = record.getRecordElements()
        if len(record_elements) > 0:
            record_elements_element = ET.SubElement(child_element, "RECORD-ELEMENTS")
            for record_element in record_elements:
                self.writeDiagnosticParameter(record_elements_element, record_element)
        self.setChildElementOptionalPositiveInteger(child_element, "RECORD-NUMBER", record.getRecordNumber())
        self._writeEnumToken(child_element, "TRIGGER", record.getTrigger(), DIAGNOSTIC_RECORD_TRIGGER_XML_MAP)
        self.setChildElementOptionalBooleanValue(child_element, "UPDATE", record.getUpdate())

    def writeDiagnosticFreezeFrame(self, element: ET.Element, freeze_frame: DiagnosticFreezeFrame):
        self.logger.debug("Write DiagnosticFreezeFrame %s" % freeze_frame.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FREEZE-FRAME")
        self.writeIdentifiable(child_element, freeze_frame)
        record_number = freeze_frame.getRecordNumber()
        if record_number is not None:
            record_number_element = ET.SubElement(child_element, "RECORD-NUMBER")
            avp_element = ET.SubElement(record_number_element, "POSITIVE-INTEGER-VALUE-VARIATION-POINT")
            if record_number._text is not None:
                avp_element.text = record_number._text
            elif record_number._value is not None:
                avp_element.text = str(record_number._value)
        self._writeEnumToken(child_element, "TRIGGER", freeze_frame.getTrigger(), DIAGNOSTIC_RECORD_TRIGGER_XML_MAP)
        self.setChildElementOptionalBooleanValue(child_element, "UPDATE", freeze_frame.getUpdate())

    def writeDiagnosticIOControl(self, element: ET.Element, io_control: DiagnosticIOControl):
        self.logger.debug("Write DiagnosticIOControl %s" % io_control.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL")
        self.writeIdentifiable(child_element, io_control)
        self.setChildElementOptionalRefType(child_element, "DATA-IDENTIFIER-REF", io_control.getDataIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE", io_control.getFreezeCurrentState())
        self.setChildElementOptionalRefType(child_element, "IO-CONTROL-CLASS-REF", io_control.getIoControlClass())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT", io_control.getResetToDefault())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT", io_control.getShortTermAdjustment())

    def writeDiagnosticIumpr(self, element: ET.Element, iumpr: DiagnosticIumpr):
        self.logger.debug("Write DiagnosticIumpr %s" % iumpr.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR")
        self.writeIdentifiable(child_element, iumpr)
        self.setChildElementOptionalRefType(child_element, "EVENT-REF", iumpr.getEventRef())

    def writeDiagnosticIumprGroup(self, element: ET.Element, group: DiagnosticIumprGroup):
        self.logger.debug("Write DiagnosticIumprGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR-GROUP")
        self.writeIdentifiable(child_element, group)
        refs = group.getIumprRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "IUMPR-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "IUMPR-REF", ref)

    def writeDiagnosticMapping(self, element: ET.Element, mapping: DiagnosticMapping):
        self.writeIdentifiable(element, mapping)

    def writeDiagnosticMemoryDestination(self, element: ET.Element, destination: DiagnosticMemoryDestination):
        pass

    def writeDiagnosticMemoryDestinationPrimary(self, element: ET.Element, primary: DiagnosticMemoryDestinationPrimary):
        self.logger.debug("Write DiagnosticMemoryDestinationPrimary %s" % primary.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-MEMORY-DESTINATION-PRIMARY")
        self.writeIdentifiable(child_element, primary)
        self.writeDiagnosticMemoryDestination(child_element, primary)

    def writeDiagnosticParameter(self, element: ET.Element, parameter: DiagnosticParameter):
        child_element = ET.SubElement(element, "DIAGNOSTIC-PARAMETER")
        self.writeDiagnosticAbstractParameter(child_element, parameter)
        supportInfo_value = parameter.getSupportInfo()
        if supportInfo_value is not None:
            self.writeDiagnosticParameterSupportInfo(child_element, supportInfo_value)
        self.writeVariationPointCapable(child_element, parameter)

    def writeDiagnosticRequestOnBoardMonitoringTestResults(self, element: ET.Element, request_on_board_monitoring_test_results: DiagnosticRequestOnBoardMonitoringTestResults):
        self.logger.debug("Write DiagnosticRequestOnBoardMonitoringTestResults %s" % request_on_board_monitoring_test_results.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-ON-BOARD-MONITORING-TEST-RESULTS")
        self.writeIdentifiable(child_element, request_on_board_monitoring_test_results)
        self.setChildElementOptionalRefType(
            child_element, "REQUEST-ON-BOARD-MONITORING-TEST-RESULTS-CLASS-REF", request_on_board_monitoring_test_results.getRequestOnBoardMonitoringTestResultsClassRef()
        )

    def writeDiagnosticRequestRoutineResults(self, element: ET.Element, request_results: Optional[DiagnosticRequestRoutineResults]):
        if request_results is not None:
            self.logger.debug("Write DiagnosticRequestRoutineResults %s" % request_results.getShortName())
            self.writeIdentifiable(element, request_results)
            self.writeDiagnosticRoutineSubfunction(element, request_results)
            responses = request_results.getResponse()
            if len(responses) > 0:
                responses_tag = ET.SubElement(element, "RESPONSES")
                for response in responses:
                    self.writeDiagnosticParameter(responses_tag, response)

    def writeDiagnosticResponseOnEvent(self, element: ET.Element, response_on_event: DiagnosticResponseOnEvent):
        self.logger.debug("Write DiagnosticResponseOnEvent %s" % response_on_event.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-RESPONSE-ON-EVENT")
        self.writeIdentifiable(child_element, response_on_event)
        event_windows = response_on_event.getEventWindows()
        if len(event_windows) > 0:
            event_windows_tag = ET.SubElement(child_element, "EVENT-WINDOWS")
            for event_window in event_windows:
                self.writeDiagnosticEventWindow(event_windows_tag, event_window)
        self.setChildElementOptionalRefType(child_element, "RESPONSE-ON-EVENT-CLASS-REF", response_on_event.getResponseOnEventClass())

    def writeDiagnosticResponseOnEventClass(self, element: ET.Element, response_on_event_class: DiagnosticResponseOnEventClass):
        self.logger.debug("Write DiagnosticResponseOnEventClass %s" % response_on_event_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-RESPONSE-ON-EVENT-CLASS")
        self.writeIdentifiable(child_element, response_on_event_class)

    def writeDiagnosticSecurityAccess(self, element: ET.Element, security_access: DiagnosticSecurityAccess):
        self.logger.debug("Write DiagnosticSecurityAccess %s" % security_access.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SECURITY-ACCESS")
        self.writeIdentifiable(child_element, security_access)
        self.setChildElementOptionalPositiveInteger(child_element, "REQUEST-SEED-ID", cast(Integer, security_access.getRequestSeedId()))
        self.setChildElementOptionalRefType(child_element, "SECURITY-ACCESS-CLASS-REF", security_access.getSecurityAccessClass())
        self.setChildElementOptionalRefType(child_element, "SECURITY-LEVEL-REF", security_access.getSecurityLevel())

    def writeDiagnosticServiceDataMapping(self, element: ET.Element, service_data_mapping: DiagnosticServiceDataMapping):
        self.logger.debug("Write DiagnosticServiceDataMapping %s" % service_data_mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-DATA-MAPPING")
        self.writeDiagnosticMapping(child_element, service_data_mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", service_data_mapping.getDiagnosticDataElementRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-DATA-ELEMENT-IREF", service_data_mapping.getMappedDataElementIRef())

    def writeDiagnosticServiceSwMapping(self, element: ET.Element, mapping: DiagnosticServiceSwMapping):
        self.logger.debug("Write DiagnosticServiceSwMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-SW-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", mapping.getDiagnosticDataElementRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-BSW-SERVICE-DEPENDENCY-REF", mapping.getMappedBswServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-FLAT-SWC-SERVICE-DEPENDENCY-REF", mapping.getMappedFlatSwcServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getMappedSwcServiceDependencyInSystemIRef())
        self.setChildElementOptionalRefType(child_element, "SERVICE-INSTANCE-REF", mapping.getServiceInstanceRef())

    def writeDiagnosticSessionControlClass(self, element: ET.Element, service_class: DiagnosticSessionControlClass):
        self.logger.debug("Write DiagnosticSessionControlClass %s" % service_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SESSION-CONTROL-CLASS")
        self.writeIdentifiable(child_element, service_class)

    def writeDiagnosticTestResult(self, element: ET.Element, test_result: DiagnosticTestResult):
        self.logger.debug("Write DiagnosticTestResult %s" % test_result.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TEST-RESULT")
        self.writeIdentifiable(child_element, test_result)
        self.setChildElementOptionalRefType(child_element, "MONITORED-IDENTIFIER-REF", test_result.getMonitoredIdentifierRef())
        self.setDiagnosticTestIdentifier(child_element, "TEST-IDENTIFIER", test_result.getTestIdentifier())
        self.setChildElementOptionalLiteral(child_element, "UPDATE-KIND", test_result.getUpdateKind())

    def writeDoIpLogicAddress(self, element: ET.Element, address: DoIpLogicAddress):
        if address is not None:
            child_element = ET.SubElement(element, "DO-IP-LOGIC-ADDRESS")
            self.writeIdentifiable(child_element, address)
            self.setChildElementOptionalIntegerValue(child_element, "ADDRESS", address.getAddress())

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self._writeEnumToken(child_element, "DTC-FORMAT-TYPE", needs.getDtcFormatType(), DTC_FORMAT_TYPE_XML_MAP)

    def writeEOCExecutableEntityRefGroup(self, element: ET.Element, group: EOCExecutableEntityRefGroup):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF-GROUP")
        self.writeEOCExecutableEntityRefAbstract(child_element, group)
        self.setChildElementOptionalIntegerValue(child_element, "MAX-CYCLES", group.getMaxCycles())
        self.setChildElementOptionalIntegerValue(child_element, "MAX-SLOTS", group.getMaxSlots())
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, group.getSuccessorRefs())
        self.setChildElementOptionalRefType(child_element, "TRIGGERING-EVENT-REF", group.getTriggeringEventRef())

    def writeEcuInstance(self, element: ET.Element, instance: EcuInstance):
        self.logger.debug("EcuInstance %s" % instance.getShortName())
        child_element = ET.SubElement(element, "ECU-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.writeEcuInstanceAssociatedComIPduGroupRefs(child_element, instance)
        self.writeEcuInstanceAssociatedPdurIPduGroupRefs(child_element, instance)
        self.writeEcuInstanceClientIdRange(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-GW-TIME-BASE", instance.getComConfigurationGwTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-RX-TIME-BASE", instance.getComConfigurationRxTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-TX-TIME-BASE", instance.getComConfigurationTxTimeBase())
        self.setChildElementOptionalBooleanValue(child_element, "COM-ENABLE-MDT-FOR-CYCLIC-TRANSMISSION", instance.getComEnableMDTForCyclicTransmission())
        self.writeEcuInstanceCommControllers(child_element, instance)
        self.writeEcuInstanceConnectors(child_element, instance)
        self.writeEcuInstanceDltConfig(child_element, instance)
        self.writeEcuInstanceDoIpConfig(child_element, instance)
        self.setChildElementOptionalBooleanValue(child_element, "ETH-SWITCH-PORT-GROUP-DERIVATION", instance.getEthSwitchPortGroupDerivation())
        self.writeEcuInstancePartitions(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "PN-RESET-TIME", instance.getPnResetTime())
        self.setChildElementOptionalTimeValue(child_element, "PNC-PREPARE-SLEEP-TIMER", instance.getPncPrepareSleepTimer())
        self.setChildElementOptionalBooleanValue(child_element, "SLEEP-MODE-SUPPORTED", instance.getSleepModeSupported())
        self.setChildElementOptionalLiteral(child_element, "V-2-X-SUPPORTED", cast(ARLiteral, instance.getV2xSupported()))
        self.setChildElementOptionalBooleanValue(child_element, "WAKE-UP-OVER-BUS-SUPPORTED", instance.getWakeUpOverBusSupported())

    def writeEcucAbstractReferenceDef(self, element: ET.Element, reference: EcucAbstractReferenceDef):
        self.writeEcucCommonAttributes(element, reference)

    def writeEcucAbstractReferenceValue(self, element: ET.Element, value: EcucAbstractReferenceValue):
        self.writeEcucIndexableValue(element, value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", value.getDefinitionRef())
        self.setAnnotations(element, value.getAnnotations())

    def writeEcucContainerDef(self, element: ET.Element, container_def: EcucContainerDef):
        self.writeEcucDefinitionElement(element, container_def)
        self.setEcucDestinationUriRefs(element, container_def.getDestinationUriRefs())
        self.setEcucMultiplicityConfigClasses(element, container_def.getMultiplicityConfigClasses())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", container_def.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", container_def.getRequiresIndex())

    def writeEcucModuleConfigurationValues(self, element: ET.Element, values: EcucModuleConfigurationValues):
        self.logger.debug("EcucModuleConfigurationValues %s" % values.getShortName())
        child_element = ET.SubElement(element, "ECUC-MODULE-CONFIGURATION-VALUES")
        self.writeIdentifiable(child_element, values)
        self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", values.getDefinitionRef())
        self.setChildElementOptionalRevisionLabelString(child_element, "ECUC-DEF-EDITION", values.getEcucDefEdition())
        self.setChildElementOptionalLiteral(child_element, "IMPLEMENTATION-CONFIG-VARIANT", values.getImplementationConfigVariant())
        self.setChildElementOptionalRefType(child_element, "MODULE-DESCRIPTION-REF", values.getModuleDescriptionRef())
        self.writeEcucModuleConfigurationValuesContainers(child_element, values)

    def writeEndToEndTransformationComSpecProps(self, element: ET.Element, prop: EndToEndTransformationComSpecProps):
        if prop is not None:
            child_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-COM-SPEC-PROPS")
            self.writeTransformationComSpecProps(child_element, prop)
            self.setChildElementOptionalBooleanValue(child_element, "DISABLE-END-TO-END-CHECK", prop.getDisableEndToEndCheck())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DELTA-COUNTER", prop.getMaxDeltaCounter())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INIT", prop.getMaxErrorStateInit())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INVALID", prop.getMaxErrorStateInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-VALID", prop.getMaxErrorStateValid())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NO-NEW-OR-REPEATED-DATA", prop.getMaxNoNewOrRepeatedData())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INIT", prop.getMinOkStateInit())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INVALID", prop.getMinOkStateInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-VALID", prop.getMinOkStateValid())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-COUNTER-INIT", prop.getSyncCounterInit())

    def writeEndToEndTransformationDescription(self, element: ET.Element, desc: EndToEndTransformationDescription):
        if desc is not None:
            child_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-DESCRIPTION")
            self.writeTransformationDescription(child_element, desc)
            self.setChildElementOptionalPositiveInteger(child_element, "COUNTER-OFFSET", cast(Integer, desc.getCounterOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "CRC-OFFSET", cast(Integer, desc.getCrcOffset()))
            self.setChildElementOptionalLiteral(child_element, "DATA-ID-MODE", desc.getDataIdMode())
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID-NIBBLE-OFFSET", cast(Integer, desc.getDataIdNibbleOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DELTA-COUNTER", cast(Integer, desc.getMaxDeltaCounter()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INIT", cast(Integer, desc.getMaxErrorStateInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INVALID", cast(Integer, desc.getMaxErrorStateInvalid()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-VALID", cast(Integer, desc.getMaxErrorStateValid()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NO-NEW-OR-REPEATED-DATA", cast(Integer, desc.getMaxNoNewOrRepeatedData()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INIT", cast(Integer, desc.getMinOkStateInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INVALID", cast(Integer, desc.getMinOkStateInvalid()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-VALID", cast(Integer, desc.getMinOkStateValid()))
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", cast(Integer, desc.getOffset()))
            self.setChildElementOptionalLiteral(child_element, "PROFILE-BEHAVIOR", desc.getProfileBehavior())
            self.setChildElementOptionalLiteral(child_element, "PROFILE-NAME", desc.getProfileName())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-COUNTER-INIT", cast(Integer, desc.getSyncCounterInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "UPPER-HEADER-BITS-TO-SHIFT", cast(Integer, desc.getUpperHeaderBitsToShift()))

    def writeEthGlobalTimeDomainProps(self, element: ET.Element, props: EthGlobalTimeDomainProps):
        self.writeAbstractGlobalTimeDomainProps(element, props)
        crc_flags = props.getCrcFlags()
        if crc_flags is not None:
            crc_flags_element = ET.SubElement(element, "CRC-FLAGS")
            self.writeARObject(crc_flags_element, crc_flags)
        self.setChildElementOptionalMacAddressString(element, "DESTINATION-PHYSICAL-ADDRESS", props.getDestinationPhysicalAddress())
        fup_data_id_lists = props.getFupDataIDLists()
        if len(fup_data_id_lists) > 0:
            wrapper = ET.SubElement(element, "FUP-DATA-ID-LISTS")
            for value in fup_data_id_lists:
                self.setChildElementOptionalPositiveInteger(wrapper, "FUP-DATA-ID-LIST", cast(Integer, value))
        managed_coupling_ports = props.getManagedCouplingPorts()
        if len(managed_coupling_ports) > 0:
            wrapper = ET.SubElement(element, "MANAGED-COUPLING-PORTS")
            for port in managed_coupling_ports:
                self.writeEthGlobalTimeManagedCouplingPort(wrapper, port)
        self.setChildElementOptionalLiteral(element, "MESSAGE-COMPLIANCE", props.getMessageCompliance())
        self.setChildElementOptionalPositiveInteger(element, "VLAN-PRIORITY", cast(Integer, props.getVlanPriority()))

    def writeEthGlobalTimeManagedCouplingPort(self, element: ET.Element, port: EthGlobalTimeManagedCouplingPort):
        child_element = ET.SubElement(element, "ETH-GLOBAL-TIME-MANAGED-COUPLING-PORT")
        self.writeARObject(child_element, port)
        self.setChildElementOptionalRefType(child_element, "COUPLING-PORT-REF", port.getCouplingPortRef())
        self.setChildElementOptionalTimeValue(child_element, "PDELAY-REQUEST-PERIOD", port.getPdelayRequestPeriod())
        self.setChildElementOptionalBooleanValue(child_element, "PDELAY-RESPONSE-ENABLED", port.getPdelayResponseEnabled())

    def writeEthernetCommunicationConnector(self, element: ET.Element, connector: EthernetCommunicationConnector):
        self.logger.debug("Write EthernetCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalPositiveInteger(element, "MAXIMUM-TRANSMISSION-UNIT", cast(Integer, connector.getMaximumTransmissionUnit()))
        self.setChildElementOptionalPositiveInteger(element, "NEIGHBOR-CACHE-SIZE", cast(Integer, connector.getNeighborCacheSize()))
        self.setChildElementOptionalBooleanValue(element, "PATH-MTU-ENABLED", connector.getPathMtuEnabled())
        self.setChildElementOptionalTimeValue(element, "PATH-MTU-TIMEOUT", connector.getPathMtuTimeout())

    def writeEventHandler(self, element: ET.Element, handler: EventHandler):
        if handler is not None:
            child_element = ET.SubElement(element, "EVENT-HANDLER")
            self.writeIdentifiable(child_element, handler)
            refs = handler.getConsumedEventGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "CONSUMED-EVENT-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "CONSUMED-EVENT-GROUP-REF", ref)
            self.setChildElementOptionalPositiveInteger(child_element, "MULTICAST-THRESHOLD", cast(Integer, handler.getMulticastThreshold()))
            refs = handler.getRoutingGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "ROUTING-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "ROUTING-GROUP-REF", ref)
            self.setSdServerConfig(child_element, "SD-SERVER-CONFIG", handler.getSdServerConfig())

    def writeExecutionOrderConstraint(self, element: ET.Element, constraint: ExecutionOrderConstraint):
        self.logger.debug("writeExecutionOrderConstraint %s" % constraint.getShortName())
        child_element = ET.SubElement(element, "EXECUTION-ORDER-CONSTRAINT")
        self.writeTimingConstraint(child_element, constraint)
        self.setChildElementOptionalRefType(child_element, "BASE-COMPOSITION-REF", constraint.getBaseCompositionRef())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-ORDER-CONSTRAINT-TYPE", constraint.getExecutionOrderConstraintType())
        self.setChildElementOptionalBooleanValue(child_element, "IS-EVENT", constraint.getIsEvent())
        self.writeExecutionOrderConstraintOrderedElement(child_element, constraint)
        self.setChildElementOptionalBooleanValue(child_element, "PERMIT-MULTIPLE-REFERENCES-TO-EE", constraint.getPermitMultipleReferencesToEE())

    def writeGlobalTimeDomain(self, element: ET.Element, domain: GlobalTimeDomain):
        self.logger.debug("GlobalTimeDomain %s" % domain.getShortName())
        child_element = ET.SubElement(element, "GLOBAL-TIME-DOMAIN")
        self.writeIdentifiable(child_element, domain)
        self.setChildElementOptionalTimeValue(child_element, "DEBOUNCE-TIME", domain.getDebounceTime())
        self.setChildElementOptionalPositiveInteger(child_element, "DOMAIN-ID", cast(Integer, domain.getDomainId()))
        gateways = domain.getGateways()
        if len(gateways) > 0:
            wrapper_element = ET.SubElement(child_element, "GATEWAYS")
            for gateway in gateways:
                self.writeGlobalTimeGateway(ET.SubElement(wrapper_element, "GLOBAL-TIME-GATEWAY"), gateway)
        correction_props = domain.getGlobalTimeCorrectionProps()
        if correction_props is not None:
            self.writeGlobalTimeCorrectionProps(child_element, correction_props)
        segment_id = domain.getNetworkSegmentId()
        if segment_id is not None:
            self.writeNetworkSegmentIdentification(child_element, segment_id)
        self.setChildElementOptionalRefType(child_element, "OFFSET-TIME-DOMAIN-REF", domain.getOffsetTimeDomainRef())
        self.setChildElementOptionalTimeValue(child_element, "SYNC-LOSS-TIMEOUT", domain.getSyncLossTimeout())

    def writeGlobalTimeEthMaster(self, element: ET.Element, master: GlobalTimeEthMaster):
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())
        self.setChildElementOptionalTimeValue(element, "HOLD-OVER-TIME", master.getHoldOverTime())
        sub_tlv_config = master.getSubTlvConfig()
        if sub_tlv_config is not None:
            sub_tlv_config_element = ET.SubElement(element, "SUB-TLV-CONFIG")
            self.writeARObject(sub_tlv_config_element, sub_tlv_config)

    def writeGlobalTimeMaster(self, element: ET.Element, master: GlobalTimeMaster):
        self.writeIdentifiable(element, master, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CONNECTOR-REF", master.getCommunicationConnectorRef())
        self.setChildElementOptionalTimeValue(element, "IMMEDIATE-RESUME-TIME", master.getImmediateResumeTime())
        self.setChildElementOptionalBooleanValue(element, "IS-SYSTEM-WIDE-GLOBAL-TIME-MASTER", master.getIsSystemWideGlobalTimeMaster())
        self.setChildElementOptionalTimeValue(element, "SYNC-PERIOD", master.getSyncPeriod())
        self.writeVariationPoint(element, master.getVariationPoint())

    def writeGlobalTimeSlave(self, element: ET.Element, slave: GlobalTimeSlave):
        self.writeIdentifiable(element, slave, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CONNECTOR-REF", slave.getCommunicationConnectorRef())
        self.setChildElementOptionalTimeValue(element, "FOLLOW-UP-TIMEOUT-VALUE", slave.getFollowUpTimeoutValue())
        self.setChildElementOptionalTimeValue(element, "TIME-LEAP-FUTURE-THRESHOLD", slave.getTimeLeapFutureThreshold())
        self.setChildElementOptionalPositiveInteger(element, "TIME-LEAP-HEALING-COUNTER", cast(Integer, slave.getTimeLeapHealingCounter()))
        self.setChildElementOptionalTimeValue(element, "TIME-LEAP-PAST-THRESHOLD", slave.getTimeLeapPastThreshold())
        self.writeVariationPoint(element, slave.getVariationPoint())

    def writeHwPin(self, parent: ET.Element, hw_pin: HwPin):
        if hw_pin is not None:
            child_element = ET.SubElement(parent, "HW-PIN")
            self.writeHwDescriptionEntity(child_element, hw_pin)
            self.setChildElementOptionalIntegerValue(child_element, "PIN-NUMBER", hw_pin.getPinNumber())

    def writeISignalPort(self, element: ET.Element, port: ISignalPort):
        child_element = ET.SubElement(element, "I-SIGNAL-PORT")
        self.writeCommConnectorPort(child_element, port)
        self.setDataFilter(child_element, "DATA-FILTER", port.getDataFilter())
        self.setChildElementOptionalTimeValue(child_element, "FIRST-TIMEOUT", port.getFirstTimeout())
        self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", port.getTimeout())

    def writeImplementationDataType(self, element: ET.Element, data_type: ImplementationDataType):
        self.logger.debug("writeImplementationDataType %s" % data_type.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE")
        self.writeAutosarDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        self.writeImplementationDataTypeSubElements(child_element, data_type)
        self.writeImplementationDataTypeSymbolProps(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "TYPE-EMITTER", data_type.getTypeEmitter())

    def writeImplementationDataTypeElement(self, element: ET.Element, impl_data_type_element: ImplementationDataTypeElement):
        self.logger.debug("writeImplementationDataTypeElement %s" % impl_data_type_element.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE-ELEMENT")
        self.writeAbstractImplementationDataTypeElement(child_element, impl_data_type_element)
        self.setChildElementOptionalPositiveInteger(child_element, "ARRAY-SIZE", cast(Integer, impl_data_type_element.getArraySize()))
        self._writeEnumToken(child_element, "ARRAY-SIZE-HANDLING", impl_data_type_element.getArraySizeHandling(), ARRAY_SIZE_HANDLING_XML_MAP)
        self._writeEnumToken(child_element, "ARRAY-SIZE-SEMANTICS", impl_data_type_element.getArraySizeSemantics(), ARRAY_SIZE_SEMANTICS_XML_MAP)
        self.writeImplementationDataTypeElementSubElements(child_element, impl_data_type_element)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", impl_data_type_element.getSwDataDefProps())

    def writeJ1939NmCluster(self, element: ET.Element, cluster: J1939NmCluster):
        self.logger.debug("Write J1939NmCluster <%s>" % cluster.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-CLUSTER")
        self.writeNmCluster(child_element, cluster)
        self.setChildElementOptionalBooleanValue(child_element, "ADDRESS-CLAIM-ENABLED", cluster.getAddressClaimEnabled())
        self.writeVariationPointCapable(child_element, cluster)

    def writeJ1939NmNode(self, element: ET.Element, nm_node: J1939NmNode):
        self.logger.debug("write J1939NmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setJ1939NodeName(child_element, "NODE-NAME", nm_node.getNodeName())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeLinCommunicationConnector(self, element: ET.Element, connector: LinCommunicationConnector):
        self.logger.debug("Write LinCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalIntegerValue(element, "INITIAL-NAD", connector.getInitialNad())
        frames = connector.getLinConfigurableFrames()
        if len(frames) > 0:
            frames_tag = ET.SubElement(element, "LIN-CONFIGURABLE-FRAMES")
            for frame in frames:
                self.setLinConfigurableFrame(frames_tag, "LIN-CONFIGURABLE-FRAME", frame)
        ordered_frames = connector.getLinOrderedConfigurableFrames()
        if len(ordered_frames) > 0:
            ordered_tag = ET.SubElement(element, "LIN-ORDERED-CONFIGURABLE-FRAMES")
            for ordered_frame in ordered_frames:
                self.setLinOrderedConfigurableFrame(ordered_tag, "LIN-ORDERED-CONFIGURABLE-FRAME", ordered_frame)

    def setLinErrorResponse(self, element: ET.Element, key: str, response: Optional[LinErrorResponse]):
        if response is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, response)

    def writeLinPhysicalChannel(self, element: ET.Element, channel: LinPhysicalChannel):
        self.logger.debug("Set LinPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "LIN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.writeLinPhysicalChannelScheduleTables(child_element, channel)

    def setLinSlaveConfig(self, element: ET.Element, key: str, config: LinSlaveConfig):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.setChildElementOptionalIntegerValue(child_element, "CONFIGURED-NAD", config.getConfiguredNad())
            self.setChildElementOptionalPositiveInteger(child_element, "FUNCTION-ID", cast(Integer, config.getFunctionId()))
            slave_ident = config.getIdent()
            if slave_ident is not None:
                ident_element = ET.SubElement(child_element, "IDENT")
                self.writeReferrable(ident_element, slave_ident)
            self.setChildElementOptionalIntegerValue(child_element, "INITIAL-NAD", config.getInitialNad())
            self.setLinErrorResponse(child_element, "LIN-ERROR-RESPONSE", config.getLinErrorResponse())
            self.setChildElementOptionalLiteral(child_element, "PROTOCOL-VERSION", config.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "SUPPLIER-ID", cast(Integer, config.getSupplierId()))
            self.setChildElementOptionalPositiveInteger(child_element, "VARIANT-ID", cast(Integer, config.getVariantId()))

    def writeLinTpNode(self, element: ET.Element, tp_node: LinTpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "LIN-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", tp_node.getConnectorRef())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-RESP-PENDING-FRAMES", tp_node.getMaxNumberOfRespPendingFrames())
            self.setChildElementOptionalTimeValue(child_element, "P-2-MAX", tp_node.getP2Max())
            self.setChildElementOptionalTimeValue(child_element, "P-2-TIMING", tp_node.getP2Timing())
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())

    def writeNmCluster(self, element: ET.Element, cluster: NmCluster):
        self.logger.debug("Write NmCluster <%s>" % cluster.getShortName())
        self.writeIdentifiable(element, cluster, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", cluster.getCommunicationClusterRef())
        self.setChildElementOptionalBooleanValue(element, "NM-CHANNEL-SLEEP-MASTER", cluster.getNmChannelSleepMaster())
        self.writeNmClusterNmNodes(element, cluster)
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-DETECTION-ENABLED", cluster.getNmNodeDetectionEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-ID-ENABLED", cluster.getNmNodeIdEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-PNC-PARTICIPATION", cluster.getNmPncParticipation())
        self.setChildElementOptionalBooleanValue(element, "NM-REPEAT-MSG-IND-ENABLED", cluster.getNmRepeatMsgIndEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-SYNCHRONIZING-NETWORK", cluster.getNmSynchronizingNetwork())

    def writeNonqueuedSenderComSpec(self, element: ET.Element, com_spec: NonqueuedSenderComSpec):
        child_element = ET.SubElement(element, "NONQUEUED-SENDER-COM-SPEC")
        self.writeSenderComSpec(child_element, com_spec)
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())

    def writeNvBlockDataMapping(self, element: ET.Element, mapping: NvBlockDataMapping):
        child_element = ET.SubElement(element, "NV-BLOCK-DATA-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setAutosarVariableRef(child_element, "NV-RAM-BLOCK-ELEMENT", mapping.getNvRamBlockElement())
        self.setAutosarVariableRef(child_element, "READ-NV-DATA", mapping.getReadNvData())
        self.setAutosarVariableRef(child_element, "WRITTEN-NV-DATA", mapping.getWrittenNvData())
        self.setAutosarVariableRef(child_element, "WRITTEN-READ-NV-DATA", mapping.getWrittenReadNvData())
        self.writeVariationPointCapable(child_element, mapping)

    def writeNvBlockDescriptor(self, element: ET.Element, descriptor: NvBlockDescriptor):
        child_element = ET.SubElement(element, "NV-BLOCK-DESCRIPTOR")
        self.writeIdentifiable(child_element, descriptor)
        client_server_ports = descriptor.getClientServerPorts()
        if len(client_server_ports) > 0:
            ports_element = ET.SubElement(child_element, "CLIENT-SERVER-PORTS")
            for assignment in client_server_ports:
                if isinstance(assignment, RoleBasedPortAssignment):
                    self.writeRoleBasedPortAssignment(ports_element, assignment)
                else:
                    self.notImplemented("Unsupported Client Server Port <%s>" % type(assignment))
        constant_mapping_refs = descriptor.getConstantValueMappingRefs()
        if len(constant_mapping_refs) > 0:
            refs_element = ET.SubElement(child_element, "CONSTANT-VALUE-MAPPING-REFS")
            for ref in constant_mapping_refs:
                self.setChildElementOptionalRefType(refs_element, "CONSTANT-VALUE-MAPPING-REF", ref)
        data_type_mapping_refs = descriptor.getDataTypeMappingRefs()
        if len(data_type_mapping_refs) > 0:
            refs_element = ET.SubElement(child_element, "DATA-TYPE-MAPPING-REFS")
            for ref in data_type_mapping_refs:
                self.setChildElementOptionalRefType(refs_element, "DATA-TYPE-MAPPING-REF", ref)
        props_list = descriptor.getInstantiationDataDefProps()
        if len(props_list) > 0:
            props_tag = ET.SubElement(child_element, "INSTANTIATION-DATA-DEF-PROPSS")
            for props in props_list:
                if isinstance(props, InstantiationDataDefProps):
                    props_element = ET.SubElement(props_tag, "INSTANTIATION-DATA-DEF-PROPS")
                    self.writeARObject(props_element, props)
                    self.setAutosarParameterRef(props_element, "PARAMETER-INSTANCE", props.getParameterInstance())
                    self.setSwDataDefProps(props_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
                    self.setAutosarVariableRef(props_element, "VARIABLE-INSTANCE", props.getVariableInstance())
                    self.writeVariationPointCapable(props_element, props)
                else:
                    self.notImplemented("Unsupported InstantiationDataDefProps <%s>" % type(props))
        activities = descriptor.getModeSwitchEventTriggeredActivities()
        if len(activities) > 0:
            activities_element = ET.SubElement(child_element, "MODE-SWITCH-EVENT-TRIGGERED-ACTIVITYS")
            for activity in activities:
                if isinstance(activity, ModeSwitchEventTriggeredActivity):
                    self.writeModeSwitchEventTriggeredActivity(activities_element, activity)
                else:
                    self.notImplemented("Unsupported ModeSwitchEventTriggeredActivity <%s>" % type(activity))
        mappings = descriptor.getNvBlockDataMappings()
        if len(mappings) > 0:
            mappings_element = ET.SubElement(child_element, "NV-BLOCK-DATA-MAPPINGS")
            for mapping in mappings:
                self.writeNvBlockDataMapping(mappings_element, mapping)
        needs = descriptor.getNvBlockNeeds()
        if needs is not None:
            self.writeNvBlockNeeds(child_element, needs)
        ram_block = descriptor.getRamBlock()
        if ram_block is not None:
            ram_block_element = ET.SubElement(child_element, "RAM-BLOCK")
            self.writeAutosarDataPrototype(ram_block_element, ram_block)
        rom_block = descriptor.getRomBlock()
        if rom_block is not None:
            rom_block_element = ET.SubElement(child_element, "ROM-BLOCK")
            self.writeAutosarDataPrototype(rom_block_element, rom_block)
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORT-DIRTY-FLAG", descriptor.getSupportDirtyFlag())
        self.setChildElementOptionalRefType(child_element, "TIMING-EVENT-REF", descriptor.getTimingEventRef())

    def writeNvBlockNeeds(self, element: ET.Element, needs: NvBlockNeeds):
        child_element = ET.SubElement(element, "NV-BLOCK-NEEDS")
        self.logger.debug("write NvBlockNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "CALC-RAM-BLOCK-CRC", needs.getCalcRamBlockCrc())
        self.setChildElementOptionalBooleanValue(child_element, "CHECK-STATIC-BLOCK-ID", needs.getCheckStaticBlockId())
        self.setChildElementOptionalTimeValue(child_element, "CYCLIC-WRITING-PERIOD", needs.getCyclicWritingPeriod())
        self.setChildElementOptionalPositiveInteger(child_element, "N-DATA-SETS", cast(Integer, needs.getNDataSets()))
        self.setChildElementOptionalPositiveInteger(child_element, "N-ROM-BLOCKS", cast(Integer, needs.getNRomBlocks()))
        self.setChildElementOptionalLiteral(child_element, "RAM-BLOCK-STATUS-CONTROL", needs.getRamBlockStatusControl())
        self.setChildElementOptionalBooleanValue(child_element, "READONLY", needs.getReadonly())
        self.setChildElementOptionalLiteral(child_element, "RELIABILITY", needs.getReliability())
        self.setChildElementOptionalBooleanValue(child_element, "RESISTANT-TO-CHANGED-SW", needs.getResistantToChangedSw())
        self.setChildElementOptionalBooleanValue(child_element, "RESTORE-AT-START", needs.getRestoreAtStart())
        self.setChildElementOptionalBooleanValue(child_element, "SELECT-BLOCK-FOR-FIRST-INIT-ALL", needs.getSelectBlockForFirstInitAll())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-AT-SHUTDOWN", needs.getStoreAtShutdown())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-CYCLIC", needs.getStoreCyclic())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-EMERGENCY", needs.getStoreEmergency())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-IMMEDIATE", needs.getStoreImmediate())
        self.setChildElementOptionalBooleanValue(child_element, "USE-AUTO-VALIDATION-AT-SHUT-DOWN", needs.getUseAutoValidationAtShutDown())
        self.setChildElementOptionalBooleanValue(child_element, "USE-CRC-COMP-MECHANISM", needs.getUseCRCCompMechanism())
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-ONLY-ONCE", needs.getWriteOnlyOnce())
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-VERIFICATION", needs.getWriteVerification())
        self.setChildElementOptionalPositiveInteger(child_element, "WRITING-FREQUENCY", cast(Integer, needs.getWritingFrequency()))
        self.setChildElementOptionalLiteral(child_element, "WRITING-PRIORITY", needs.getWritingPriority())

    def writeNvBlockSwComponentType(self, element: ET.Element, sw_component: NvBlockSwComponentType):
        self.logger.debug("writeNvBlockSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "NV-BLOCK-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)

    def writeObdMonitorServiceNeeds(self, element: ET.Element, needs: ObdMonitorServiceNeeds):
        child_element = ET.SubElement(element, "OBD-MONITOR-SERVICE-NEEDS")
        self.logger.debug("write ObdMonitorServiceNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "UNIT-AND-SCALING-ID", cast(Integer, needs.getUnitAndScalingId()))

    def writePdu(self, element: ET.Element, pdu: Pdu):
        self.writeIdentifiable(element, pdu)
        self.setChildElementOptionalUnlimitedInteger(element, "LENGTH", pdu.getLength())

    def writePduTriggering(self, element: ET.Element, triggering: PduTriggering):
        self.logger.debug("Write PduTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "PDU-TRIGGERING")
        self.writeIdentifiable(child_element, triggering, write_variation_point=False)
        ref_list = triggering.getIPduPortRefs()
        if len(ref_list) > 0:
            i_pdu_port_refs_tag = ET.SubElement(child_element, "I-PDU-PORT-REFS")
            for ref in ref_list:
                self.setChildElementOptionalRefType(i_pdu_port_refs_tag, "I-PDU-PORT-REF", ref)
        self.setChildElementOptionalRefType(child_element, "I-PDU-REF", triggering.getIPduRef())
        refs = triggering.getISignalTriggeringRefs()
        if len(refs) > 0:
            triggerings_tag = ET.SubElement(child_element, "I-SIGNAL-TRIGGERINGS")
            for ref in refs:
                conditional_tag = ET.SubElement(triggerings_tag, "I-SIGNAL-TRIGGERING-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "I-SIGNAL-TRIGGERING-REF", ref)
        conditions = triggering.getTriggerIPduSendConditions()
        if len(conditions) > 0:
            conditions_tag = ET.SubElement(child_element, "TRIGGER-I-PDU-SEND-CONDITIONS")
            for condition in conditions:
                if isinstance(condition, TriggerIPduSendCondition):
                    self.writeTriggerIPduSendCondition(conditions_tag, condition)
                else:
                    self.notImplemented("Unsupported TriggerIPduSendCondition <%s>" % type(condition))
        self.writeVariationPointCapable(child_element, triggering)

    def writePhysicalChannel(self, element: ET.Element, channel: PhysicalChannel):
        self.writeIdentifiable(element, channel)
        self.writePhysicalChannelCommConnectorRefs(element, channel)
        self.writePhysicalChannelFrameTriggerings(element, channel)
        self.writePhysicalChannelISignalTriggerings(element, channel)
        self.writePhysicalChannelPduTriggerings(element, channel)

    def writePncMapping(self, element: ET.Element, mapping: PncMapping):
        child_element = ET.SubElement(element, "PNC-MAPPING")
        self.writeDescribable(child_element, mapping)
        self.writeVariationPointCapable(child_element, mapping)
        ident = mapping.getIdent()
        if ident is not None:
            ident_element = ET.SubElement(child_element, "IDENT")
            self.writeReferrable(ident_element, ident)
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-IDENTIFIER", mapping.getPncIdentifier())
        self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", mapping.getShortLabel())
        irefs = mapping.getVfcIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "VFC-IREFS")
            for iref in irefs:
                self.setPortGroupInSystemInstanceRef(irefs_tag, "VFC-IREF", iref)

    def writeProvidedServiceInstance(self, element: ET.Element, instance: ProvidedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "PROVIDED-SERVICE-INSTANCE")
            self.writeAbstractServiceInstance(child_element, instance)
            self.writeProvidedServiceInstanceEventHandlers(child_element, instance)
            self.setChildElementOptionalPositiveInteger(child_element, "INSTANCE-IDENTIFIER", instance.getInstanceIdentifier())
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", instance.getPriority())
            self.setSdServerConfig(child_element, "SD-SERVER-CONFIG", instance.getSdServerConfig())
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-IDENTIFIER", instance.getServiceIdentifier())

    def writeRPortPrototype(self, ports_tag: ET.Element, prototype: RPortPrototype):
        self.logger.debug("write RPortPrototype %s" % prototype.getShortName())
        prototype_tag = ET.SubElement(ports_tag, "R-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.setAbstractRequiredPortPrototype(prototype_tag, prototype)
        self.setChildElementOptionalRefType(prototype_tag, "REQUIRED-INTERFACE-TREF", prototype.getRequiredInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def writeReceiverComSpec(self, element: ET.Element, com_spec: ReceiverComSpec):
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            child_element = ET.SubElement(element, "COMPOSITE-NETWORK-REPRESENTATIONS")
            for representation in representations:
                self.writeCompositeNetworkRepresentation(child_element, representation)
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        self._writeEnumToken(element, "HANDLE-OUT-OF-RANGE", com_spec.getHandleOutOfRange(), HANDLE_OUT_OF_RANGE_XML_MAP)
        self.setChildElementOptionalLiteral(element, "HANDLE-OUT-OF-RANGE-STATUS", com_spec.getHandleOutOfRangeStatus())
        self.setChildElementOptionalPositiveInteger(element, "MAX-DELTA-COUNTER-INIT", cast(Integer, com_spec.getMaxDeltaCounterInit()))
        self.setChildElementOptionalPositiveInteger(element, "MAX-NO-NEW-OR-REPEATED-DATA", cast(Integer, com_spec.getMaxNoNewOrRepeatedData()))
        self.setSwDataDefProps(element, "NETWORK-REPRESENTATION", com_spec.getNetworkRepresentation())
        self.writeReceiverReplaceWith(element, "REPLACE-WITH", com_spec.getReplaceWith())
        self.setChildElementOptionalPositiveInteger(element, "SYNC-COUNTER-INIT", com_spec.getSyncCounterInit())
        self.writeTransformationComSpecPropss(element, com_spec.getTransformationComSpecProps())
        self.setChildElementOptionalBooleanValue(element, "USES-END-TO-END-PROTECTION", com_spec.getUsesEndToEndProtection())

    def writeSOMEIPTransformationProps(self, element: ET.Element, props: SOMEIPTransformationProps):
        self.writeTransformationProps(element, props)
        self.setChildElementOptionalPositiveInteger(element, "ALIGNMENT", cast(Integer, props.getAlignment()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-ARRAY-LENGTH-FIELD", cast(Integer, props.getSizeOfArrayLengthField()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-STRUCT-LENGTH-FIELD", cast(Integer, props.getSizeOfStructLengthField()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-UNION-LENGTH-FIELD", cast(Integer, props.getSizeOfUnionLengthField()))

    def setSdg(self, element: ET.Element, sdg: Optional[Sdg]):
        if sdg is not None:
            child_element = ET.SubElement(element, "SDG")
            self.writeARObject(child_element, sdg)
            gid = sdg.getGID()
            if gid is not None:
                child_element.attrib["GID"] = gid.getValue()
            self.writeSdgCaption(child_element, sdg)
            contents = sdg.getSdgContentsType()
            if contents is not None:
                for sdg_item in contents.getSdgs():
                    self.setSdg(child_element, sdg_item)
                self.writeSds(child_element, contents)
                self.writeSdfs(child_element, contents)

    def writeSecureOnBoardCommunicationNeeds(self, element: ET.Element, needs: SecureOnBoardCommunicationNeeds):
        child_element = ET.SubElement(element, "SECURE-ON-BOARD-COMMUNICATION-NEEDS")
        self.logger.debug("write SecureOnBoardCommunicationNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeSecuredIPdu(self, element: ET.Element, i_pdu: SecuredIPdu):
        self.logger.debug("Write SecuredIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "SECURED-I-PDU")
        self.writeIPdu(child_element, i_pdu)
        self.setChildElementOptionalRefType(child_element, "AUTHENTICATION-PROPS-REF", i_pdu.getAuthenticationPropsRef())
        self.setChildElementOptionalRefType(child_element, "FRESHNESS-PROPS-REF", i_pdu.getFreshnessPropsRef())
        self.setChildElementOptionalRefType(child_element, "PAYLOAD-REF", i_pdu.getPayloadRef())
        self.setSecureCommunicationProps(child_element, "SECURE-COMMUNICATION-PROPS", i_pdu.getSecureCommunicationProps())
        self.setChildElementOptionalBooleanValue(child_element, "USE-AS-CRYPTOGRAPHIC-I-PDU", i_pdu.getUseAsCryptographicIPdu())
        self.setChildElementOptionalLiteral(child_element, "USE-SECURED-PDU-HEADER", i_pdu.getUseSecuredPduHeader())

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        self.logger.debug("writeSenderReceiverInterface %s" % sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        self.writePortInterface(child_element, sr_interface)
        self.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        self.writeSenderReceiverInterfaceInvalidationPolicies(child_element, sr_interface)

    def writeServiceDependency(self, element: ET.Element, dependency: ServiceDependency):
        self.writeIdentifiable(element, cast(Identifiable, dependency))
        self.writeServiceDependencyAssignedDataType(element, dependency)
        self.writeSymbolicNameProps(element, dependency)

    def writeSoAdConfig(self, element: ET.Element, key: str, config: Optional[SoAdConfig]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.writeSoAdConfigConnectionBundles(child_element, config)
            self.writeSoAdConfigSocketAddresses(child_element, config)

    def writeSocketAddress(self, element: ET.Element, address: SocketAddress):
        child_element = ET.SubElement(element, "SOCKET-ADDRESS")
        self.writeIdentifiable(child_element, address)
        self.writeSocketAddressApplicationEndpoint(child_element, address)
        self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", address.getConnectorRef())
        self.writeSocketAddressMulticastConnectorRefs(child_element, address)

    def writeSomeipSdClientEventGroupTimingConfig(self, element: ET.Element, config: SomeipSdClientEventGroupTimingConfig):
        self.logger.debug("Write SomeipSdClientEventGroupTimingConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "TIME-TO-LIVE", cast(Integer, config.getTimeToLive()))

    def writeSomeipSdClientServiceInstanceConfig(self, element: ET.Element, config: SomeipSdClientServiceInstanceConfig):
        self.logger.debug("Write SomeipSdClientServiceInstanceConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setInitialSdDelayConfig(child_element, "INITIAL-FIND-BEHAVIOR", config.getInitialFindBehavior())
        self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-FIND-TIME-TO-LIVE", cast(Integer, config.getServiceFindTimeToLive()))

    def writeSomeipSdServerServiceInstanceConfig(self, element: ET.Element, config: SomeipSdServerServiceInstanceConfig):
        self.logger.debug("Write SomeipSdServerServiceInstanceConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setInitialSdDelayConfig(child_element, "INITIAL-OFFER-BEHAVIOR", config.getInitialOfferBehavior())
        self.setChildElementOptionalTimeValue(child_element, "OFFER-CYCLIC-DELAY", config.getOfferCyclicDelay())
        self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-OFFER-TIME-TO-LIVE", cast(Integer, config.getServiceOfferTimeToLive()))

    def writeSomeipTpConfig(self, element: ET.Element, config: SomeipTpConfig):
        self.logger.debug("Write SomeipTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeSomeipTpConfigTpConnections(child_element, config)

    def writeSomeipTpConnection(self, element: ET.Element, connection: SomeipTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "SOMEIP-TP-CONNECTION")
            self.writeARObject(child_element, connection)
            self.setChildElementOptionalRefType(child_element, "TP-SDU-REF", connection.getTpSduRef())
            self.setChildElementOptionalRefType(child_element, "TRANSPORT-PDU-REF", connection.getTransportPduRef())

    def writeSwComponentType(self, element: ET.Element, sw_component: SwComponentType):
        self.writeIdentifiable(element, sw_component)
        self.writeSwComponentTypeSwComponentDocumentation(element, sw_component)
        self.writeSwComponentTypeConsistencyNeeds(element, sw_component)
        self.writeSwComponentTypePorts(element, sw_component)
        self.writeSwComponentTypePortGroups(element, sw_component)
        self.writeSwComponentTypeUnitGroups(element, sw_component)

    def writeSystem(self, element: ET.Element, system: System):
        self.logger.debug("Write System %s" % system.getShortName())
        child_element = ET.SubElement(element, "SYSTEM")
        self.writeARElement(child_element, cast(ARElement, system))
        self.writeSystemDocumentations(child_element, system)
        self.writeSystemClientIdDefinitionSetRefs(child_element, system)
        self._writeEnumToken(child_element, "CONTAINER-I-PDU-HEADER-BYTE-ORDER", system.getContainerIPduHeaderByteOrder(), BYTE_ORDER_XML_MAP)
        self.setChildElementOptionalRevisionLabelString(child_element, "ECU-EXTRACT-VERSION", system.getEcuExtractVersion())
        self.writeSystemFibexElementRefs(child_element, system)
        self.writeSystemJ1939SharedAddressClusters(child_element, system)
        self.writeSystemMappings(child_element, system)
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-LENGTH", cast(Integer, system.getPncVectorLength()))
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-OFFSET", cast(Integer, system.getPncVectorOffset()))
        self.writeRootSwCompositionPrototype(child_element, system)
        self.setChildElementOptionalRevisionLabelString(child_element, "SYSTEM-VERSION", system.getSystemVersion())

    def writeSystemMapping(self, element: ET.Element, mapping: SystemMapping):
        self.logger.debug("Write SystemMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.writeSystemMappingApplicationPartitionToEcuPartitionMappings(child_element, mapping)
        self.writeSystemMappingDataMappings(child_element, mapping)
        self.writeSystemMappingEcuResourceMappings(child_element, mapping)
        self.writeSystemMappingJ1939ControllerApplicationToJ1939NmNodeMappings(child_element, mapping)
        self.writeSystemMappingMappingConstraints(child_element, mapping)
        self.writeSystemMappingPncMappings(child_element, mapping)
        self.writeSystemMappingResourceEstimations(child_element, mapping)
        self.writeSystemMappingSignalPathConstraints(child_element, mapping)
        self.writeSystemMappingSwImplMappings(child_element, mapping)
        self.writeSystemMappingSwMappings(child_element, mapping)
        self.writeSystemMappingSwcToApplicationPartitionMappings(child_element, mapping)

    def writeTDEventFrameEthernet(self, element: ET.Element, event: "TDEventFrameEthernet"):
        self.writeTDEventCom(element, event)
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-TYPE", enum)
        ranges = event.getTdHeaderIdFilter()
        if len(ranges) > 0:
            filters_element = ET.SubElement(element, "TD-HEADER-ID-FILTERS")
            for header_id_range in ranges:
                range_tag = ET.SubElement(filters_element, "TD-HEADER-ID-RANGE")
                self.writeTDHeaderIdRange(range_tag, header_id_range)
        refs = event.getTdPduTriggeringFilterRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "TD-PDU-TRIGGERING-FILTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "TD-PDU-TRIGGERING-FILTER-REF", ref)

    def setTagWithOptionalValue(self, element: ET.Element, key: str, tag: TagWithOptionalValue):
        if tag is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, tag)
            self.setChildElementOptionalString(child_element, "KEY", tag.getKey())
            self.setChildElementOptionalString(child_element, "VALUE", tag.getValue())

    def writeTcpTp(self, element: ET.Element, tp: TcpTp):
        child_element = ET.SubElement(element, "TCP-TP")
        self.writeARObject(child_element, tp)
        self.setChildElementOptionalTimeValue(child_element, "KEEP-ALIVE-INTERVAL", tp.getKeepAliveInterval())
        self.setChildElementOptionalPositiveInteger(child_element, "KEEP-ALIVE-PROBES-MAX", cast(Integer, tp.getKeepAliveProbesMax()))
        self.setChildElementOptionalTimeValue(child_element, "KEEP-ALIVE-TIME", tp.getKeepAliveTime())
        self.setChildElementOptionalBooleanValue(child_element, "KEEP-ALIVES", tp.getKeepAlives())
        self.setChildElementOptionalLiteral(child_element, "NAGLES-ALGORITHM", cast(ARLiteral, tp.getNaglesAlgorithm()))
        self.setChildElementOptionalPositiveInteger(child_element, "RECEIVE-WINDOW-MIN", cast(Integer, tp.getReceiveWindowMin()))
        self.setTpPort(child_element, "TCP-TP-PORT", tp.getTcpTpPort())

    def writeTimingDescriptionEvent(self, element: ET.Element, event: TimingDescriptionEvent):
        self.writeIdentifiable(element, event)
        expression = event.getOccurrenceExpression()
        if expression is not None:
            self.writeTDEventOccurrenceExpression(ET.SubElement(element, "OCCURRENCE-EXPRESSION"), expression)

    def writeTimingDescriptionEventChain(self, element: ET.Element, chain: TimingDescriptionEventChain):
        self.writeIdentifiable(element, chain)
        self.setChildElementOptionalRefType(element, "STIMULUS-REF", chain.getStimulusRef())
        self.setChildElementOptionalRefType(element, "RESPONSE-REF", chain.getResponseRef())
        segments = chain.getSegmentRefs()
        if len(segments) > 0:
            segments_tag = ET.SubElement(element, "SEGMENT-REFS")
            for segment in segments:
                self.setChildElementOptionalRefType(segments_tag, "SEGMENT-REF", segment)

    def writeTimingEvent(self, element: ET.Element, event: TimingEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TIMING-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())

    def writeTimingExtension(self, element: ET.Element, extension: TimingExtension):
        conditions = extension.getTimingConditions()
        if len(conditions) > 0:
            conditions_tag = ET.SubElement(element, "TIMING-CONDITIONS")
            for condition in conditions:
                condition_tag = ET.SubElement(conditions_tag, "TIMING-CONDITION")
                self.writeTimingCondition(condition_tag, condition)
        descriptions = extension.getTimingDescriptions()
        if len(descriptions) > 0:
            descriptions_tag = ET.SubElement(element, "TIMING-DESCRIPTIONS")
            for description in descriptions:
                if isinstance(description, TDEventVfbReference):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-VFB-REFERENCE")
                    self.writeTDEventVfbReference(description_tag, description)
                elif isinstance(description, TDEventVariableDataPrototype):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-VARIABLE-DATA-PROTOTYPE")
                    self.writeTDEventVariableDataPrototype(description_tag, description)
                elif isinstance(description, TDEventOperation):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-OPERATION")
                    self.writeTDEventOperation(description_tag, description)
                elif isinstance(description, TDEventModeDeclaration):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-MODE-DECLARATION")
                    self.writeTDEventModeDeclaration(description_tag, description)
                elif isinstance(description, TDEventTrigger):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-TRIGGER")
                    self.writeTDEventTrigger(description_tag, description)
                elif isinstance(description, TDEventSwcInternalBehavior):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-SWC-INTERNAL-BEHAVIOR")
                    self.writeTDEventSwcInternalBehavior(description_tag, description)
                elif isinstance(description, TDEventSwcInternalBehaviorReference):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-SWC-INTERNAL-BEHAVIOR-REFERENCE")
                    self.writeTDEventSwcInternalBehaviorReference(description_tag, description)
                elif isinstance(description, TDEventBswInternalBehavior):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-BSW-INTERNAL-BEHAVIOR")
                    self.writeTDEventBswInternalBehavior(description_tag, description)
                elif isinstance(description, TDEventBswModule):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-BSW-MODULE")
                    self.writeTDEventBswModule(description_tag, description)
                elif isinstance(description, TDEventBswModeDeclaration):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-BSW-MODE-DECLARATION")
                    self.writeTDEventBswModeDeclaration(description_tag, description)
                elif isinstance(description, TDEventComplex):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-COMPLEX")
                    self.writeTDEventComplex(description_tag, description)
                elif isinstance(description, TDEventISignal):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-I-SIGNAL")
                    self.writeTDEventISignal(description_tag, description)
                elif isinstance(description, TDEventIPdu):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-I-PDU")
                    self.writeTDEventIPdu(description_tag, description)
                elif isinstance(description, TDEventFrame):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-FRAME")
                    self.writeTDEventFrame(description_tag, description)
                elif isinstance(description, TDEventFrameEthernet):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-FRAME-ETHERNET")
                    self.writeTDEventFrameEthernet(description_tag, description)
                elif isinstance(description, TDEventFrClusterCycleStart):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-FR-CLUSTER-CYCLE-START")
                    self.writeTDEventFrClusterCycleStart(description_tag, description)
                elif isinstance(description, TDEventTTCanCycleStart):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-TT-CAN-CYCLE-START")
                    self.writeTDEventTTCanCycleStart(description_tag, description)
                elif isinstance(description, TDEventSLLETPort):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-SLLET-PORT")
                    self.writeTDEventSLLETPort(description_tag, description)
                elif isinstance(description, TimingDescriptionEventChain):
                    description_tag = ET.SubElement(descriptions_tag, "TIMING-DESCRIPTION-EVENT-CHAIN")
                    self.writeTimingDescriptionEventChain(description_tag, description)
                elif isinstance(description, TDEventVfb):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-VFB")
                    self.writeTDEventVfb(description_tag, description)
        guarantees = extension.getTimingGuarantees()
        if len(guarantees) > 0:
            guarantees_tag = ET.SubElement(element, "TIMING-GUARANTEES")
            for guarantee in guarantees:
                self.writeTimingConstraintItem(guarantees_tag, guarantee)
        requirements = extension.getTimingRequirements()
        if len(requirements) > 0:
            requirements_tag = ET.SubElement(element, "TIMING-REQUIREMENTS")
            for requirement in requirements:
                self.writeTimingConstraintItem(requirements_tag, requirement)
        resource = extension.getTimingResource()
        if resource is not None:
            resource_tag = ET.SubElement(element, "TIMING-RESOURCE")
            self.writeTimingExtensionResource(resource_tag, resource)

    def writeTransformerHardErrorEvent(self, element: ET.Element, event: TransformerHardErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TRANSFORMER-HARD-ERROR-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setPOperationInAtomicSwcInstanceRef(child_element, "OPERATION-IREF", event.getOperationIRef())

    def writeUdpNmNode(self, element: ET.Element, nm_node: UdpNmNode):
        self.logger.debug("write UdpNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "UDP-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.writeVariationPointCapable(child_element, nm_node)

    # END GENERATED VERSION OVERRIDES
