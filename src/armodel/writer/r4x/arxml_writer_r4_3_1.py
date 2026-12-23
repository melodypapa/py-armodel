"""AUTOSAR R4.3.1 writer."""

import xml.etree.cElementTree as ET
from typing import Optional, cast

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.CryptoDeployment import CryptoKeySlot
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import SignalBasedMethodToISignalTriggeringMapping
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswDataSendPolicy, BswInternalBehavior, BswTriggerDirectImplementation
from armodel.models.M2.AUTOSARTemplates.CommonStructure import (
    ApplicationRuleBasedValueSpecification,
    ApplicationValueSpecification,
    ArrayValueSpecification,
    CompositeRuleBasedValueSpecification,
    ConstantReference,
    NumericalValueSpecification,
    RecordValueSpecification,
    ReferenceValueSpecification,
    TextValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import NotAvailableValueSpecification, NumericalRuleBasedValueSpecification
from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import FlatInstanceDescriptor
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ImplementationDataType, ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    CryptoServiceNeeds,
    DiagnosticEventInfoNeeds,
    DiagnosticEventNeeds,
    DiagnosticIoControlNeeds,
    DiagnosticOperationCycleNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DtcStatusChangeNotificationNeeds,
    NvBlockNeeds,
    ObdControlServiceNeeds,
    ObdInfoServiceNeeds,
    ObdMonitorServiceNeeds,
    ObdPidServiceNeeds,
    ObdRatioServiceNeeds,
    SecureOnBoardCommunicationNeeds,
    ServiceDependency,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import EOCExecutableEntityRefGroup, ExecutionOrderConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import TimingDescriptionEvent, TimingDescriptionEventChain
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBsw import TDEventBswModeDeclaration, TDEventBswModule
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBswInternalBehavior import TDEventBswInternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDEventFrame,
    TDEventFrameEthernet,
    TDEventFrClusterCycleStart,
    TDEventIPdu,
    TDEventISignal,
    TDEventTTCanCycleStart,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventComplex import TDEventComplex
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSLLET import TDEventSLLETPort
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSwcInternalBehavior import (
    TDEventSwcInternalBehavior,
    TDEventSwcInternalBehaviorReference,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventVfb import (
    TDEventModeDeclaration,
    TDEventOperation,
    TDEventTrigger,
    TDEventVariableDataPrototype,
    TDEventVfb,
    TDEventVfbReference,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import TimingExtension
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticDataElement, DiagnosticParameter
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonService import DiagnosticComControlClass, DiagnosticResponseOnEventClass, DiagnosticSessionControlClass
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm import DiagnosticAccessPermission
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import DataPrototypeInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import EcucAbstractReferenceValue, EcucModuleConfigurationValues
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucAbstractReferenceDef, EcucContainerDef
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwPin
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import (
    DiagnosticComControlSpecificChannel,
    DiagnosticComControlSubNodeChannel,
    DiagnosticMemoryDestination,
    EthGlobalTimeDomainProps,
    EthGlobalTimeManagedCouplingPort,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    ARElement,
    DiagnosticEvent,
    DiagnosticExtendedDataRecord,
    DiagnosticFreezeFrame,
    DiagnosticIOControl,
    DiagnosticIumpr,
    DiagnosticIumprGroup,
    DiagnosticMapping,
    DiagnosticMemoryDestinationPrimary,
    DiagnosticRequestOnBoardMonitoringTestResults,
    DiagnosticResponseOnEvent,
    DiagnosticSecurityAccess,
    DiagnosticServiceDataMapping,
    DiagnosticServiceSwMapping,
    DiagnosticTestResult,
    GlobalTimeDomain,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (
    DiagnosticConnectedIndicator,
    DiagnosticRequestRoutineResults,
    GlobalTimeEthMaster,
    GlobalTimeGateway,
    GlobalTimeMaster,
    GlobalTimeSlave,
    Identifiable,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, Integer
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.TagWithOptionalValue import TagWithOptionalValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import ClientComSpec, NonqueuedSenderComSpec, ReceiverComSpec, SenderComSpec
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import NvBlockSwComponentType, RPortPrototype, SwComponentType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import CompositionSwComponentType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import ApplicationRecordElement
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.NvBlockComponent import ModeSwitchEventTriggeredActivity, NvBlockDataMapping, NvBlockDescriptor
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import ClientServerOperation, DataPrototypeMapping, SenderReceiverInterface
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.AccessCount import AbstractAccessPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.InstantiationDataDefProps import InstantiationDataDefProps
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import TimingEvent, TransformerHardErrorEvent
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServiceMapping import RoleBasedPortAssignment
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import System, SystemMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import SenderReceiverToSignalMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import CanFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import AbstractCanCommunicationControllerAttributes, CanControllerFdConfiguration
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    CouplingElement,
    CouplingPort,
    CouplingPortConnection,
    CouplingPortFifo,
    EthernetCommunicationConnector,
    NetworkEndpoint,
    TcpTp,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import (
    AbstractServiceInstance,
    ConsumedEventGroup,
    ConsumedServiceInstance,
    EventHandler,
    ProvidedServiceInstance,
    SoAdConfig,
    SocketAddress,
    SomeipSdClientEventGroupTimingConfig,
    SomeipSdClientServiceInstanceConfig,
    SomeipSdServerServiceInstanceConfig,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import FlexrayCommunicationConnector
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import LinErrorResponse
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import LinCommunicationConnector, LinPhysicalChannel, LinSlaveConfig
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ttcan.TtcanCommunication import TtcanAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import ContainedIPduProps, ContainerIPdu, ISignalPort, Pdu, PduTriggering, SecuredIPdu
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import TriggerIPduSendCondition
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import CommunicationConnector, EcuInstance, PhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import CanNmNode, J1939NmCluster, J1939NmNode, NmCluster, UdpNmNode
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.PncMapping import PncMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import (
    DataPrototypeTransformationProps,
    EndToEndTransformationComSpecProps,
    EndToEndTransformationDescription,
    SOMEIPTransformationProps,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import DoIpLogicAddress, LinTpConnection, LinTpNode, SomeipTpConfig, SomeipTpConnection
from armodel.models.M2.MSR.AsamHdo.ComputationMethod import CompuScale
from armodel.models.M2.MSR.Documentation.Chapters import TopicContent, TopicContentOrMsrQuery
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_3_1(BaseARXMLWriterR4x):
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
        self.setChildElementOptionalEnumValue(child_element, "DTC-KIND", needs.getDtcKind())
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
    def writeAbstractAccessPoint(self, element: ET.Element, obj: AbstractAccessPoint):
        self.writeIdentifiable(element, obj)
        if obj.getReturnValueProvision() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RETURN-VALUE-PROVISION", "R4.3.1")

    def writeAbstractCanCommunicationControllerAttributes(self, element: ET.Element, attributes: AbstractCanCommunicationControllerAttributes):
        self.writeARObject(element, attributes)
        self.setCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-ATTRIBUTES", attributes.getCanControllerFdAttributes())
        self.writeCanControllerFdConfigurationRequirements(element, attributes.getCanControllerFdRequirements())
        if attributes.getCanControllerXlAttributes() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-CONTROLLER-XL-ATTRIBUTES", "R4.3.1")
        if attributes.getCanControllerXlRequirements() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-CONTROLLER-XL-REQUIREMENTS", "R4.3.1")

    def writeAbstractServiceInstance(self, element: ET.Element, instance: AbstractServiceInstance):
        if instance is not None:
            self.writeIdentifiable(element, instance)
            if instance.getCapabilityRecords() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CAPABILITY-RECORDS", "R4.3.1")
            if cast(Integer, instance.getMajorVersion()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAJOR-VERSION", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "METHOD-ACTIVATION-ROUTING-GROUPS", "R4.3.1")
            refs = instance.getRoutingGroupRefs()
            if len(refs) > 0:
                routing_groups_element = ET.SubElement(element, "ROUTING-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(routing_groups_element, "ROUTING-GROUP-REF", ref)

    def writeApplicationRecordElement(self, element: ET.Element, prototype: ApplicationRecordElement):
        child_element = ET.SubElement(element, "APPLICATION-RECORD-ELEMENT")
        self.writeApplicationCompositeElementDataPrototype(child_element, prototype)
        if prototype.getIsOptional() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IS-OPTIONAL", "R4.3.1")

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
                    self.writeConstantReference(elements_tag, sub_element)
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
        if cast(Integer, value_spec.getIntendedPartialInitializationCount()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INTENDED-PARTIAL-INITIALIZATION-COUNT", "R4.3.1")

    def writeBswDataSendPolicy(self, element: ET.Element, policy: BswDataSendPolicy):
        child_element = ET.SubElement(element, "BSW-DATA-SEND-POLICY")
        self.writeBswApiOptions(child_element, policy)
        if policy.getProvidedDataRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PROVIDED-DATA-REF", "R4.3.1")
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
        self.logger.warning("%s is marked removed in %s; not written", "INCLUDED-MODE-DECLARATION-GROUP-SETS", "R4.3.1")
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

    def writeBswTriggerDirectImplementation(self, element: ET.Element, implementation: BswTriggerDirectImplementation):
        child_element = ET.SubElement(element, "BSW-TRIGGER-DIRECT-IMPLEMENTATION")
        self.writeARObject(child_element, implementation)
        if implementation.getCat2Isr() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAT-2-ISR", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "MASTERED-TRIGGER-REF", implementation.getMasteredTriggerRef())
        self.setChildElementOptionalIdentifier(child_element, "TASK", implementation.getTask())
        self.writeVariationPointCapable(child_element, implementation)

    def setCanControllerFdConfiguration(self, element: ET.Element, key: str, configuration: Optional[CanControllerFdConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, configuration)
            self.setChildElementOptionalPositiveInteger(child_element, "PADDING-VALUE", configuration.getPaddingValue())
            self.setChildElementOptionalPositiveInteger(child_element, "PROP-SEG", configuration.getPropSeg())
            if configuration.getSspOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SSP-OFFSET", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-JUMP-WIDTH", configuration.getSyncJumpWidth())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-1", configuration.getTimeSeg1())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-2", configuration.getTimeSeg2())
            self.setChildElementOptionalBooleanValue(child_element, "TX-BIT-RATE-SWITCH", configuration.getTxBitRateSwitch())

    def writeCanFrameTriggering(self, element: ET.Element, triggering: CanFrameTriggering):
        self.logger.debug("WRite CanFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "CAN-FRAME-TRIGGERING")
        if triggering is not None:
            self.logger.warning("%s is marked removed in %s; not written", "FRAME-PORT-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "FRAME-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PDU-TRIGGERINGS", "R4.3.1")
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
        props = triggering.getCanXlFrameTriggeringProps()
        if props is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-XL-FRAME-TRIGGERING-PROPS", "R4.3.1")
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "J-1939-REQUESTABLE", triggering.getJ1939requestable())
        self.setRxIdentifierRange(child_element, "RX-IDENTIFIER-RANGE", triggering.getRxIdentifierRange())
        self.setChildElementOptionalPositiveInteger(child_element, "RX-MASK", cast(Integer, triggering.getRxMask()))
        self.setChildElementOptionalPositiveInteger(child_element, "TX-MASK", cast(Integer, triggering.getTxMask()))

    def writeCanNmNode(self, element: ET.Element, nm_node: CanNmNode):
        self.logger.debug("write CanNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "CAN-NM-NODE")
        if nm_node is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLER-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORD-CLUSTER", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORDINATOR-ROLE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-IF-ECU-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-NODE-ID", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-PASSIVE-MODE-ENABLED", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "RX-NM-PDU-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "TX-NM-PDU-REFS", "R4.3.1")
        if nm_node.getAllNmMessagesKeepAwake() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALL-NM-MESSAGES-KEEP-AWAKE", "R4.3.1")
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-FILTER-ENABLED", nm_node.getNmCarWakeUpFilterEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-RX-ENABLED", nm_node.getNmCarWakeUpRxEnabled())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-REDUCED-TIME", nm_node.getNmMsgReducedTime())
        nm_range_config = nm_node.getNmRangeConfig()
        if nm_range_config is not None:
            if nm_range_config is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NM-RANGE-CONFIG", "R4.3.1")
        self.writeVariationPointCapable(child_element, nm_node)

    def writeClientComSpec(self, element: ET.Element, com_spec: ClientComSpec):
        self.logger.debug("writeClientComSpec")
        child_element = ET.SubElement(element, "CLIENT-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        if com_spec.getEndToEndCallResponseTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "END-TO-END-CALL-RESPONSE-TIMEOUT", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", com_spec.getOperationRef())
        self.writeTransformationComSpecPropss(child_element, com_spec.getTransformationComSpecProps())

    def writeClientServerOperation(self, element: ET.Element, operation: ClientServerOperation):
        self.logger.debug("writeClientServerOperation %s" % operation.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION")
        self.writeIdentifiable(child_element, operation)
        self.writeClientServerOperationArguments(child_element, operation)
        if operation.getDiagArgIntegrity() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-ARG-INTEGRITY", "R4.3.1")
        self.writeClientServerOperationPossibleErrorRefs(child_element, operation)

    def writeCollection(self, element: ET.Element, collection: Collection):
        if collection is not None:
            child_element = ET.SubElement(element, "COLLECTION")
            self.writeIdentifiable(child_element, collection)
            auto_collect = collection.getAutoCollect()
            if auto_collect is not None:
                auto_collect_element = ET.SubElement(child_element, "AUTO-COLLECT")
                auto_collect_element.text = auto_collect.getValue()
            if collection.getCollectionSemantics() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "COLLECTION-SEMANTICS", "R4.3.1")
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
        if connector.getCreateEcuWakeupSource() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R4.3.1")
        if connector.getDynamicPncToChannelMappingEnabled() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R4.3.1")
        self.writeCommunicationConnectorEcuCommPortInstances(element, connector)
        masks = connector.getPncFilterArrayMasks()
        if len(masks) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R4.3.1")
        self.setChildElementOptionalLiteral(element, "PNC-GATEWAY-TYPE", connector.getPncGatewayType())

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
                        self.writeConstantReference(arguments_tag, argument)
                    else:
                        self.notImplemented("Unsupported argument type of <%s> of CompositeRuleBasedValueSpecification" % type(argument))
            compound_arguments = value_spec.getCompoundPrimitiveArguments()
            if len(compound_arguments) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "COMPOUND-PRIMITIVE-ARGUMENTS", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-SIZE-TO-FILL", value_spec.getMaxSizeToFill())

    def writeCompositionSwComponentType(self, parent: ET.Element, sw_component: CompositionSwComponentType):
        child_element = ET.SubElement(parent, "COMPOSITION-SW-COMPONENT-TYPE")
        self.writeSwComponentType(child_element, sw_component)
        self.writeCompositionSwComponentTypeComponents(child_element, sw_component)
        self.writeCompositionSwComponentTypeSwConnectors(child_element, sw_component)
        self.writeCompositionSwComponentTypeConstantValueMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeDataTypeMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeInstantiationRTEEventProps(child_element, sw_component)
        self.logger.warning("%s is marked removed in %s; not written", "PHYSICAL-DIMENSION-MAPPING-REF", "R4.3.1")

    def writeCompuScale(self, element: ET.Element, compu_scale: CompuScale):
        if compu_scale is not None:
            child_element = ET.SubElement(element, "COMPU-SCALE")
            self.writeARObject(child_element, compu_scale)
            if compu_scale.getA2lDisplayText() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "A-2-L-DISPLAY-TEXT", "R4.3.1")
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", compu_scale.getShortLabel())
            self.setChildElementOptionalLiteral(child_element, "SYMBOL", compu_scale.getSymbol())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", compu_scale.getDesc())
            self.setChildElementOptionalPositiveInteger(child_element, "MASK", cast(Integer, compu_scale.getMask()))
            self.setChildLimitElement(child_element, "LOWER-LIMIT", compu_scale.getLowerLimit())
            self.setChildLimitElement(child_element, "UPPER-LIMIT", compu_scale.getUpperLimit())
            self.setCompuConst(child_element, "COMPU-INVERSE-VALUE", compu_scale.getCompuInverseValue())
            self.writeCompuScaleContents(child_element, compu_scale)

    def writeConsumedEventGroup(self, element: ET.Element, group: ConsumedEventGroup):
        if group is not None:
            child_element = ET.SubElement(element, "CONSUMED-EVENT-GROUP")
            self.writeIdentifiable(child_element, group)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-ENDPOINT-REF", group.getApplicationEndpointRef())
            if group.getAutoRequire() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "AUTO-REQUIRE", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "EVENT-GROUP-IDENTIFIER", cast(Integer, group.getEventGroupIdentifier()))
            refs = group.getEventMulticastAddressRefs()
            if len(refs) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "EVENT-MULTICAST-ADDRESSS", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, group.getPriority()))
            self.writeConsumedEventGroupRoutingGroupRefs(child_element, group)
            self.writeSdClientConfig(child_element, group.getSdClientConfig())

    def writeConsumedServiceInstance(self, element: ET.Element, instance: ConsumedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "CONSUMED-SERVICE-INSTANCE")
            if instance is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CAPABILITY-RECORDS", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "MAJOR-VERSION", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "METHOD-ACTIVATION-ROUTING-GROUPS", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "ROUTING-GROUP-REFS", "R4.3.1")
            refs = instance.getAllowedServiceProviderRefs()
            if len(refs) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "ALLOWED-SERVICE-PROVIDERS", "R4.3.1")
            if instance.getAutoRequire() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "AUTO-REQUIRE", "R4.3.1")
            if instance.getBlocklistedVersions() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "BLOCKLISTED-VERSIONS", "R4.3.1")
            self.writeConsumedServiceInstanceConsumedEventGroups(child_element, instance)
            if instance.getInstanceIdentifier() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "INSTANCE-IDENTIFIER", "R4.3.1")
            refs = instance.getLocalUnicastAddressRefs()
            if instance.getMinorVersion() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MINOR-VERSION", "R4.3.1")
            self.setChildElementOptionalRefType(child_element, "PROVIDED-SERVICE-INSTANCE-REF", instance.getProvidedServiceInstanceRef())
            refs = instance.getRemoteUnicastAddressRefs()
            self.writeSdClientConfig(child_element, instance.getSdClientConfig())
            if instance.getServiceIdentifier() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SERVICE-IDENTIFIER", "R4.3.1")
            if instance.getVersionDrivenFindBehavior() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "VERSION-DRIVEN-FIND-BEHAVIOR", "R4.3.1")

    def writeContainedIPduProps(self, element: ET.Element, props: Optional[ContainedIPduProps]):
        if props is not None:
            child_element = ET.SubElement(element, "CONTAINED-I-PDU-PROPS")
            self.setChildElementOptionalLiteral(child_element, "COLLECTION-SEMANTICS", props.getCollectionSemantics())
            if props.getContainedPduTriggeringRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CONTAINED-PDU-TRIGGERING-REF", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID-LONG-HEADER", cast(Integer, props.getHeaderIdLongHeader()))
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID-SHORT-HEADER", cast(Integer, props.getHeaderIdShortHeader()))
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", cast(Integer, props.getOffset()))
            if cast(Integer, props.getPriority()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "PRIORITY", "R4.3.1")
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", props.getTimeout())
            self.setChildElementOptionalLiteral(child_element, "TRIGGER", props.getTrigger())
            self.setChildElementOptionalPositiveInteger(child_element, "UPDATE-INDICATION-BIT-POSITION", cast(Integer, props.getUpdateIndicationBitPosition()))

    def writeContainerIPdu(self, element: ET.Element, i_pdu: ContainerIPdu):
        self.logger.debug("Write ContainerIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "CONTAINER-I-PDU")
        self.writeIPdu(child_element, i_pdu)
        props = i_pdu.getContainedIPduTriggeringProps()
        if len(props) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "CONTAINED-I-PDU-TRIGGERING-PROPSS", "R4.3.1")
        refs = i_pdu.getContainedPduTriggeringRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "CONTAINED-PDU-TRIGGERING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTAINED-PDU-TRIGGERING-REF", ref)
        self.setChildElementOptionalTimeValue(child_element, "CONTAINER-TIMEOUT", i_pdu.getContainerTimeout())
        self.setChildElementOptionalLiteral(child_element, "CONTAINER-TRIGGER", i_pdu.getContainerTrigger())
        self.setChildElementOptionalLiteral(child_element, "HEADER-TYPE", i_pdu.getHeaderType())
        if cast(Integer, i_pdu.getMinimumRxContainerQueueSize()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MINIMUM-RX-CONTAINER-QUEUE-SIZE", "R4.3.1")
        if cast(Integer, i_pdu.getMinimumTxContainerQueueSize()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MINIMUM-TX-CONTAINER-QUEUE-SIZE", "R4.3.1")
        self.setChildElementOptionalLiteral(child_element, "RX-ACCEPT-CONTAINED-I-PDU", i_pdu.getRxAcceptContainedIPdu())
        self.setChildElementOptionalPositiveInteger(child_element, "THRESHOLD-SIZE", cast(Integer, i_pdu.getThresholdSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "UNUSED-BIT-PATTERN", cast(Integer, i_pdu.getUnusedBitPattern()))

    def writeCouplingElement(self, element: ET.Element, coupling_element: CouplingElement):
        self.logger.debug("Set CouplingElement %s" % coupling_element.getShortName())
        child_element = ET.SubElement(element, "COUPLING-ELEMENT")
        self.writeIdentifiable(child_element, coupling_element)
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CLUSTER-REF", coupling_element.getCommunicationClusterRef())
        details = coupling_element.getCouplingElementDetails()
        if details is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COUPLING-ELEMENT-DETAILS", "R4.3.1")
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
        firewall_rule_refs = coupling_element.getFirewallRuleRefs()
        if len(firewall_rule_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "FIREWALL-RULE-REFS", "R4.3.1")

    def writeCouplingPort(self, element: ET.Element, port: CouplingPort):
        child_element = ET.SubElement(element, "COUPLING-PORT")
        self.writeIdentifiable(child_element, port, write_variation_point=False)
        self.setChildElementOptionalLiteral(child_element, "CONNECTION-NEGOTIATION-BEHAVIOR", port.getConnectionNegotiationBehavior())
        self.writeCouplingPortDetails(child_element, port.getCouplingPortDetails())
        self.setChildElementOptionalLiteral(child_element, "COUPLING-PORT-ROLE", port.getCouplingPortRole())
        self.setChildElementOptionalRefType(child_element, "DEFAULT-VLAN-REF", port.getDefaultVlanRef())
        self.setChildElementOptionalLiteral(child_element, "MAC-LAYER-TYPE", port.getMacLayerType())
        refs = port.getMacMulticastAddressRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "MAC-MULTICAST-ADDRESS-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "MAC-MULTICAST-ADDRESS-REF", ref)
        props_list = port.getMacSecProps()
        if len(props_list) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "MAC-SEC-PROPSS", "R4.3.1")
        self.setChildElementOptionalLiteral(child_element, "PHYSICAL-LAYER-TYPE", port.getPhysicalLayerType())
        if port.getPlcaProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PLCA-LOCAL-NODE-ID", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PLCA-MAX-BURST-COUNT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PLCA-MAX-BURST-TIMER", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PLCA-PROPS", "R4.3.1")
        refs = port.getPncMappingRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "PNC-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "PNC-MAPPING-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "RECEIVE-ACTIVITY", port.getReceiveActivity())
        self.writeCouplingPortVlanMemberships(child_element, port)
        self.setChildElementOptionalRefType(child_element, "VLAN-MODIFIER-REF", port.getVlanModifierRef())
        if port.getWakeupSleepOnDatalineConfigRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "WAKEUP-SLEEP-ON-DATALINE-CONFIG-REF", "R4.3.1")
        self.writeVariationPointCapable(child_element, port)

    def writeCouplingPortConnection(self, element: ET.Element, connection: CouplingPortConnection):
        child_element = ET.SubElement(element, "COUPLING-PORT-CONNECTION")
        self.writeARObject(child_element, connection)
        self.setChildElementOptionalRefType(child_element, "FIRST-PORT-REF", connection.getFirstPortRef())
        node_ports = connection.getNodePortRefs()
        if len(node_ports) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "NODE-PORTS", "R4.3.1")
        if cast(Integer, connection.getPlcaLocalNodeCount()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PLCA-LOCAL-NODE-COUNT", "R4.3.1")
        if cast(Integer, connection.getPlcaTransmitOpportunityTimer()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PLCA-TRANSMIT-OPPORTUNITY-TIMER", "R4.3.1")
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
            self.logger.warning("%s is marked removed in %s; not written", "SHAPER", "R4.3.1")

    def writeCryptoKeySlot(self, element: ET.Element, key_slot: CryptoKeySlot):
        if key_slot is not None:
            self.logger.debug("Write CryptoKeySlot <%s>" % key_slot.getShortName())
            child_element = ET.SubElement(element, "CRYPTO-KEY-SLOT")
            self.writeIdentifiable(child_element, key_slot)
            if key_slot.getAllocateShadowCopy() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "ALLOCATE-SHADOW-COPY", "R4.3.1")
            if key_slot.getCryptoAlgId() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRYPTO-ALG-ID", "R4.3.1")
            if key_slot.getCryptoObjectType() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRYPTO-OBJECT-TYPE", "R4.3.1")
            modification = key_slot.getKeySlotAllowedModification()
            if modification is not None:
                self.logger.warning("%s is marked removed in %s; not written", "KEY-SLOT-ALLOWED-MODIFICATION", "R4.3.1")
            usages = key_slot.getKeySlotContentAllowedUsages()
            if len(usages) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "KEY-SLOT-CONTENT-ALLOWED-USAGES", "R4.3.1")
            if cast(Integer, key_slot.getSlotCapacity()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SLOT-CAPACITY", "R4.3.1")
            if key_slot.getSlotType() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SLOT-TYPE", "R4.3.1")

    def writeCryptoServiceNeeds(self, element: ET.Element, needs: CryptoServiceNeeds):
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        if needs.getAlgorithmFamily() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALGORITHM-FAMILY", "R4.3.1")
        if needs.getAlgorithmMode() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALGORITHM-MODE", "R4.3.1")
        if needs.getCryptoKeyDescription() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CRYPTO-KEY-DESCRIPTION", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-KEY-LENGTH", cast(Integer, needs.getMaximumKeyLength()))

    def writeDataPrototypeInSystemInstanceRef(self, element: ET.Element, iref: DataPrototypeInSystemInstanceRef):
        if iref is not None:
            child_element = ET.SubElement(element, "DATA-PROTOTYPE-IREF")
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-ROOT-COMPOSITION-REF", iref.getContextRootCompositionRef())
            for ref in iref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", iref.getContextPortRef())
            if iref.getRootDataPrototypeRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "ROOT-DATA-PROTOTYPE-REF", "R4.3.1")
            for ref in iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def writeDataPrototypeMapping(self, element: ET.Element, mapping: DataPrototypeMapping):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "FIRST-DATA-PROTOTYPE-REF", mapping.getFirstDataPrototypeRef())
        self.setChildElementOptionalRefType(child_element, "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF", mapping.getFirstToSecondDataTransformationRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-DATA-PROTOTYPE-REF", mapping.getSecondDataPrototypeRef())
        if mapping.getSecondToFirstDataTransformationRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SECOND-TO-FIRST-DATA-TRANSFORMATION-REF", "R4.3.1")
        sub_elements = mapping.getSubElementMappings()
        if len(sub_elements) > 0:
            sub_tag = ET.SubElement(child_element, "SUB-ELEMENT-MAPPINGS")
            for sub_element in sub_elements:
                self.writeSubElementMapping(sub_tag, sub_element)
        text_tables = mapping.getTextTableMappings()
        if len(text_tables) > 0:
            text_tag = ET.SubElement(child_element, "TEXT-TABLE-MAPPINGS")
            for text_table in text_tables:
                self.setTextTableMapping(text_tag, text_table)

    def writeDataPrototypeTransformationProps(self, element: ET.Element, props: DataPrototypeTransformationProps):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-TRANSFORMATION-PROPS")
        self.writeARObject(child_element, props)
        dp_ref = props.getDataPrototypeInPortInterfaceRef()
        if dp_ref is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DATA-PROTOTYPE-IN-PORT-INTERFACE-REF", "R4.3.1")
        self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION-PROPS", props.getNetworkRepresentationProps())
        self.setChildElementOptionalRefType(child_element, "TRANSFORMATION-PROPS-REF", props.getTransformationPropsRef())

    def writeDiagnosticAccessPermission(self, element: ET.Element, permission: DiagnosticAccessPermission):
        self.logger.debug("Write DiagnosticAccessPermission %s" % permission.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ACCESS-PERMISSION")
        self.writeIdentifiable(child_element, permission)
        authenticationEnabled_value = permission.getAuthenticationEnabled()
        if authenticationEnabled_value is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUTHENTICATION-ENABLED", "R4.3.1")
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
        all_physical_channels = com_control_class.getAllPhysicalChannels()
        if len(all_physical_channels) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "ALL-PHYSICAL-CHANNELS", "R4.3.1")

    def writeDiagnosticComControlSpecificChannel(self, element: ET.Element, channel: DiagnosticComControlSpecificChannel):
        self.logger.debug("Write DiagnosticComControlSpecificChannel")
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-SPECIFIC-CHANNEL")
        self.setChildElementOptionalRefType(child_element, "SPECIFIC-CHANNEL-REF", channel.getSpecificChannel())
        if channel.getSpecificPhysicalChannel() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SPECIFIC-PHYSICAL-CHANNEL-REF", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "SUBNET-NUMBER", cast(Integer, channel.getSubnetNumber()))

    def writeDiagnosticComControlSubNodeChannel(self, element: ET.Element, channel: DiagnosticComControlSubNodeChannel):
        self.logger.debug("Write DiagnosticComControlSubNodeChannel")
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-SUB-NODE-CHANNEL")
        self.setChildElementOptionalRefType(child_element, "SUB-NODE-CHANNEL-REF", channel.getSubNodeChannel())
        self.setChildElementOptionalPositiveInteger(child_element, "SUB-NODE-NUMBER", cast(Integer, channel.getSubNodeNumber()))
        if channel.getSubNodePhysicalChannel() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SUB-NODE-PHYSICAL-CHANNEL-REF", "R4.3.1")

    def writeDiagnosticConnectedIndicator(self, element: ET.Element, connected_indicator: DiagnosticConnectedIndicator):
        self.logger.debug("Write DiagnosticConnectedIndicator")
        connected_indicator_element = ET.SubElement(element, "DIAGNOSTIC-CONNECTED-INDICATOR")
        self.writeIdentifiable(connected_indicator_element, connected_indicator)
        self.setChildElementOptionalEnumValue(connected_indicator_element, "BEHAVIOR", connected_indicator.getBehavior())
        if connected_indicator.getHealingCycleCounterThreshold() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HEALING-CYCLE-COUNTER-THRESHOLD", "R4.3.1")
        self.setChildElementOptionalRefType(connected_indicator_element, "HEALING-CYCLE-REF", connected_indicator.getHealingCycleRef())
        if connected_indicator.getIndicatorFailureCycleCounterThreshold() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INDICATOR-FAILURE-CYCLE-COUNTER-THRESHOLD", "R4.3.1")
        self.setChildElementOptionalRefType(connected_indicator_element, "INDICATOR-REF", connected_indicator.getIndicatorRef())

    def writeDiagnosticDataElement(self, element: ET.Element, data_element: DiagnosticDataElement):
        self.logger.debug("Write DiagnosticDataElement %s" % data_element.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-ELEMENT")
        self.writeIdentifiable(child_element, data_element, write_variation_point=False)
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", data_element.getArraySizeSemantics())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUMBER-OF-ELEMENTS", cast(Integer, data_element.getMaxNumberOfElements()))
        if cast(Integer, data_element.getScalingInfoSize()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SCALING-INFO-SIZE", "R4.3.1")
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", data_element.getSwDataDefProps())
        self.writeVariationPoint(child_element, data_element.getVariationPoint())

    def writeDiagnosticEvent(self, element: ET.Element, event: DiagnosticEvent):
        self.logger.debug("Write DiagnosticEvent %s" % event.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT")
        self.writeIdentifiable(child_element, event)
        if event.getAssociatedEventIdentification() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ASSOCIATED-EVENT-IDENTIFICATION", "R4.3.1")
        if event.getClearEventAllowedBehavior() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CLEAR-EVENT-ALLOWED-BEHAVIOR", "R4.3.1")
        if event.getConfirmationThreshold() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONFIRMATION-THRESHOLD", "R4.3.1")
        indicators = event.getConnectedIndicators()
        if len(indicators) > 0:
            indicators_element = ET.SubElement(child_element, "CONNECTED-INDICATORS")
            for indicator in indicators:
                self.writeDiagnosticConnectedIndicator(indicators_element, indicator)
        self.setChildElementOptionalEnumValue(child_element, "EVENT-CLEAR-ALLOWED", event.getEventClearAllowed())
        self.setChildElementOptionalEnumValue(child_element, "EVENT-KIND", event.getEventKind())
        self.setChildElementOptionalBooleanValue(child_element, "PRESTORAGE-FREEZE-FRAME", event.getPrestorageFreezeFrame())
        if event.getPrestoredFreezeframeStoredInNvm() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PRESTORED-FREEZEFRAME-STORED-IN-NVM", "R4.3.1")
        self.setChildElementOptionalBooleanValue(child_element, "RECOVERABLE-IN-SAME-OPERATION-CYCLE", event.getRecoverableInSameOperationCycle())

    def writeDiagnosticEventInfoNeeds(self, element: ET.Element, needs: DiagnosticEventInfoNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-INFO-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalEnumValue(child_element, "DTC-KIND", needs.getDtcKind())
        self.setChildElementOptionalPositiveInteger(child_element, "OBD-DTC-NUMBER", cast(Integer, needs.getObdDtcNumber()))
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))

    def writeDiagnosticExtendedDataRecord(self, element: ET.Element, record: DiagnosticExtendedDataRecord):
        self.logger.debug("Write DiagnosticExtendedDataRecord %s" % record.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EXTENDED-DATA-RECORD")
        self.writeIdentifiable(child_element, record)
        if record.getCustomTrigger() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CUSTOM-TRIGGER", "R4.3.1")
        record_elements = record.getRecordElements()
        if len(record_elements) > 0:
            record_elements_element = ET.SubElement(child_element, "RECORD-ELEMENTS")
            for record_element in record_elements:
                self.writeDiagnosticParameter(record_elements_element, record_element)
        self.setChildElementOptionalPositiveInteger(child_element, "RECORD-NUMBER", record.getRecordNumber())
        self.setChildElementOptionalEnumValue(child_element, "TRIGGER", record.getTrigger())
        self.setChildElementOptionalBooleanValue(child_element, "UPDATE", record.getUpdate())

    def writeDiagnosticFreezeFrame(self, element: ET.Element, freeze_frame: DiagnosticFreezeFrame):
        self.logger.debug("Write DiagnosticFreezeFrame %s" % freeze_frame.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FREEZE-FRAME")
        self.writeIdentifiable(child_element, freeze_frame)
        if freeze_frame.getCustomTrigger() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CUSTOM-TRIGGER", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "RECORD-NUMBER", freeze_frame.getRecordNumber())
        self.setChildElementOptionalEnumValue(child_element, "TRIGGER", freeze_frame.getTrigger())
        self.setChildElementOptionalBooleanValue(child_element, "UPDATE", freeze_frame.getUpdate())

    def writeDiagnosticIOControl(self, element: ET.Element, io_control: DiagnosticIOControl):
        self.logger.debug("Write DiagnosticIOControl %s" % io_control.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL")
        self.writeIdentifiable(child_element, io_control)
        mask_bits = io_control.getControlEnableMaskBits()
        if len(mask_bits) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROL-ENABLE-MASK-BITS", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "DATA-IDENTIFIER-REF", io_control.getDataIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE", io_control.getFreezeCurrentState())
        self.setChildElementOptionalRefType(child_element, "IO-CONTROL-CLASS-REF", io_control.getIoControlClass())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT", io_control.getResetToDefault())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT", io_control.getShortTermAdjustment())

    def writeDiagnosticIoControlNeeds(self, element: ET.Element, needs: DiagnosticIoControlNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "CURRENT-VALUE-REF", needs.getCurrentValueRef())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE-SUPPORTED", needs.getFreezeCurrentStateSupported())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT-SUPPORTED", needs.getResetToDefaultSupported())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT-SUPPORTED", needs.getShortTermAdjustmentSupported())

    def writeDiagnosticIumpr(self, element: ET.Element, iumpr: DiagnosticIumpr):
        self.logger.debug("Write DiagnosticIumpr %s" % iumpr.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR")
        self.writeIdentifiable(child_element, iumpr)
        self.setChildElementOptionalRefType(child_element, "EVENT-REF", iumpr.getEventRef())
        if iumpr.getRatioKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RATIO-KIND", "R4.3.1")

    def writeDiagnosticIumprGroup(self, element: ET.Element, group: DiagnosticIumprGroup):
        self.logger.debug("Write DiagnosticIumprGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR-GROUP")
        self.writeIdentifiable(child_element, group)
        group_identifier = group.getGroupIdentifier()
        if group_identifier is not None:
            self.writeNameTokenValueVariationPoint(child_element, group_identifier, "GROUP-IDENTIFIER")
        identifier = group.getIumprGroupIdentifier()
        if identifier is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IUMPR-GROUP-IDENTIFIERS", "R4.3.1")
        refs = group.getIumprRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "IUMPR-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "IUMPR-REF", ref)

    def writeDiagnosticMapping(self, element: ET.Element, mapping: DiagnosticMapping):
        self.writeIdentifiable(element, mapping)
        if mapping.getProviderSoftwareClusterRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PROVIDER-SOFTWARE-CLUSTER-REF", "R4.3.1")
        if mapping.getRequesterSoftwareClusterRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "REQUESTER-SOFTWARE-CLUSTER-REF", "R4.3.1")

    def writeDiagnosticMemoryDestination(self, element: ET.Element, destination: DiagnosticMemoryDestination):
        if destination.getAgingRequiresTestedCycle() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AGING-REQUIRES-TESTED-CYCLE", "R4.3.1")
        if destination.getClearDtcLimitation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CLEAR-DTC-LIMITATION", "R4.3.1")
        if destination.getDtcStatusAvailabilityMask() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DTC-STATUS-AVAILABILITY-MASK", "R4.3.1")
        if destination.getEventDisplacementStrategy() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-DISPLACEMENT-STRATEGY", "R4.3.1")
        if destination.getMaxNumberOfEventEntries() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-NUMBER-OF-EVENT-ENTRIES", "R4.3.1")
        if destination.getMemoryEntryStorageTrigger() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MEMORY-ENTRY-STORAGE-TRIGGER", "R4.3.1")
        if destination.getStatusBitHandlingTestFailedSinceLastClear() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STATUS-BIT-HANDLING-TEST-FAILED-SINCE-LAST-CLEAR", "R4.3.1")
        if destination.getStatusBitStorageTestFailed() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STATUS-BIT-STORAGE-TEST-FAILED", "R4.3.1")
        if destination.getTypeOfFreezeFrameRecordNumeration() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TYPE-OF-FREEZE-FRAME-RECORD-NUMERATION", "R4.3.1")

    def writeDiagnosticMemoryDestinationPrimary(self, element: ET.Element, primary: DiagnosticMemoryDestinationPrimary):
        self.logger.debug("Write DiagnosticMemoryDestinationPrimary %s" % primary.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-MEMORY-DESTINATION-PRIMARY")
        self.writeIdentifiable(child_element, primary)
        self.writeDiagnosticMemoryDestination(child_element, primary)
        if primary.getTypeOfDtcSupported() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TYPE-OF-DTC-SUPPORTED", "R4.3.1")

    def writeDiagnosticOperationCycleNeeds(self, element: ET.Element, needs: DiagnosticOperationCycleNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-OPERATION-CYCLE-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalLiteral(child_element, "OPERATION-CYCLE", needs.getOperationCycle())

    def writeDiagnosticParameter(self, element: ET.Element, parameter: DiagnosticParameter):
        child_element = ET.SubElement(element, "DIAGNOSTIC-PARAMETER")
        self.writeARObject(child_element, parameter)
        self.setChildElementOptionalPositiveInteger(child_element, "BIT-OFFSET", cast(Integer, parameter.getBitOffset()))
        data_element = parameter.getDataElement()
        if data_element is not None:
            data_elements_tag = ET.SubElement(child_element, "DATA-ELEMENTS")
            self.writeDiagnosticDataElement(data_elements_tag, data_element)
        if cast(Integer, parameter.getParameterSize()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-SIZE", "R4.3.1")
        ident = parameter.getIdent()
        if ident is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IDENT", "R4.3.1")
        supportInfo_value = parameter.getSupportInfo()
        if supportInfo_value is not None:
            self.writeDiagnosticParameterSupportInfo(child_element, supportInfo_value)
        self.writeVariationPointCapable(child_element, parameter)

    def writeDiagnosticRequestOnBoardMonitoringTestResults(self, element: ET.Element, request_on_board_monitoring_test_results: DiagnosticRequestOnBoardMonitoringTestResults):
        self.logger.debug("Write DiagnosticRequestOnBoardMonitoringTestResults %s" % request_on_board_monitoring_test_results.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-ON-BOARD-MONITORING-TEST-RESULTS")
        self.writeIdentifiable(child_element, request_on_board_monitoring_test_results)
        diagnostic_test_result_refs = request_on_board_monitoring_test_results.getDiagnosticTestResultRefs()
        if len(diagnostic_test_result_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "DIAGNOSTIC-TEST-RESULT-REFS", "R4.3.1")
        self.setChildElementOptionalRefType(
            child_element, "REQUEST-ON-BOARD-MONITORING-TEST-RESULTS-CLASS-REF", request_on_board_monitoring_test_results.getRequestOnBoardMonitoringTestResultsClassRef()
        )

    def writeDiagnosticRequestRoutineResults(self, element: ET.Element, request_results: Optional[DiagnosticRequestRoutineResults]):
        if request_results is not None:
            self.logger.debug("Write DiagnosticRequestRoutineResults %s" % request_results.getShortName())
            self.writeIdentifiable(element, request_results)
            self.writeDiagnosticRoutineSubfunction(element, request_results)
            requests = request_results.getRequest()
            if len(requests) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "REQUESTS", "R4.3.1")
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
        if response_on_event.getResponseOnEventAction() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RESPONSE-ON-EVENT-ACTION", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "RESPONSE-ON-EVENT-CLASS-REF", response_on_event.getResponseOnEventClass())

    def writeDiagnosticResponseOnEventClass(self, element: ET.Element, response_on_event_class: DiagnosticResponseOnEventClass):
        self.logger.debug("Write DiagnosticResponseOnEventClass %s" % response_on_event_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-RESPONSE-ON-EVENT-CLASS")
        self.writeIdentifiable(child_element, response_on_event_class)
        if cast(Integer, response_on_event_class.getMaxNumChangeOfDataIdentfierEvents()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-NUM-CHANGE-OF-DATA-IDENTFIER-EVENTS", "R4.3.1")
        if cast(Integer, response_on_event_class.getMaxNumComparisionOfValueEvents()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-NUM-COMPARISION-OF-VALUE-EVENTS", "R4.3.1")
        if cast(Integer, response_on_event_class.getMaxNumberOfStoredDTCStatusChangedEvents()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-NUMBER-OF-STORED-DTC-STATUS-CHANGED-EVENTS", "R4.3.1")
        if cast(Integer, response_on_event_class.getMaxSupportedDIDLength()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-SUPPORTED-DID-LENGTH", "R4.3.1")
        if response_on_event_class.getResponseOnEventSchedulerRate() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RESPONSE-ON-EVENT-SCHEDULER-RATE", "R4.3.1")
        if response_on_event_class.getStoreEventEnabled() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-EVENT-ENABLED", "R4.3.1")

    def writeDiagnosticRoutineNeeds(self, element: ET.Element, needs: DiagnosticRoutineNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-NEEDS")
        self.logger.debug("write DiagnosticRoutineNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalEnumValue(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType())
        self.setChildElementOptionalIntegerValue(child_element, "RID-NUMBER", cast(Integer, needs.getRidNumber()))

    def writeDiagnosticSecurityAccess(self, element: ET.Element, security_access: DiagnosticSecurityAccess):
        self.logger.debug("Write DiagnosticSecurityAccess %s" % security_access.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SECURITY-ACCESS")
        self.writeIdentifiable(child_element, security_access)
        self.setChildElementOptionalPositiveInteger(child_element, "REQUEST-SEED-ID", cast(Integer, security_access.getRequestSeedId()))
        self.setChildElementOptionalRefType(child_element, "SECURITY-ACCESS-CLASS-REF", security_access.getSecurityAccessClass())
        if security_access.getSecurityDelayTimeOnBoot() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-DELAY-TIME-ON-BOOT", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "SECURITY-LEVEL-REF", security_access.getSecurityLevel())

    def writeDiagnosticServiceDataMapping(self, element: ET.Element, service_data_mapping: DiagnosticServiceDataMapping):
        self.logger.debug("Write DiagnosticServiceDataMapping %s" % service_data_mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-DATA-MAPPING")
        self.writeDiagnosticMapping(child_element, service_data_mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", service_data_mapping.getDiagnosticDataElementRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-DATA-ELEMENT-IREF", service_data_mapping.getMappedDataElementIRef())
        parameter_element_access = service_data_mapping.getParameterElementAccess()
        if parameter_element_access is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-ELEMENT-ACCESS", "R4.3.1")
        if service_data_mapping.getDiagnosticParameterRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIAGNOSTIC-PARAMETER-REF", "R4.3.1")

    def writeDiagnosticServiceSwMapping(self, element: ET.Element, mapping: DiagnosticServiceSwMapping):
        self.logger.debug("Write DiagnosticServiceSwMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-SW-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        if mapping.getAccessedDataPrototypeIRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ACCESSED-DATA-PROTOTYPE-IREF", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", mapping.getDiagnosticDataElementRef())
        if mapping.getDiagnosticParameterRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIAGNOSTIC-PARAMETER-REF", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "MAPPED-BSW-SERVICE-DEPENDENCY-REF", mapping.getMappedBswServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-FLAT-SWC-SERVICE-DEPENDENCY-REF", mapping.getMappedFlatSwcServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getMappedSwcServiceDependencyInSystemIRef())
        parameter_element_access = mapping.getParameterElementAccess()
        if parameter_element_access is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-ELEMENT-ACCESS", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "SERVICE-INSTANCE-REF", mapping.getServiceInstanceRef())

    def writeDiagnosticSessionControlClass(self, element: ET.Element, service_class: DiagnosticSessionControlClass):
        self.logger.debug("Write DiagnosticSessionControlClass %s" % service_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SESSION-CONTROL-CLASS")
        self.writeIdentifiable(child_element, service_class)
        if service_class.getS3ServerTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "S-3-SERVER-TIMEOUT", "R4.3.1")

    def writeDiagnosticTestResult(self, element: ET.Element, test_result: DiagnosticTestResult):
        self.logger.debug("Write DiagnosticTestResult %s" % test_result.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TEST-RESULT")
        self.writeIdentifiable(child_element, test_result)
        diagnostic_event_ref = test_result.getDiagnosticEventRef()
        if diagnostic_event_ref is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIAGNOSTIC-EVENTS", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "MONITORED-IDENTIFIER-REF", test_result.getMonitoredIdentifierRef())
        self.writeDiagnosticTestIdentifier(child_element, test_result.getTestIdentifier())
        self.setChildElementOptionalLiteral(child_element, "UPDATE-KIND", test_result.getUpdateKind())

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self.setChildElementOptionalEnumValue(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess())
        self.setChildElementOptionalIntegerValue(child_element, "DID-NUMBER", cast(Integer, needs.getDidNumber()))
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self.setChildElementOptionalEnumValue(child_element, "PROCESSING-STYLE", needs.getProcessingStyle())

    def writeDoIpLogicAddress(self, element: ET.Element, address: DoIpLogicAddress):
        if address is not None:
            child_element = ET.SubElement(element, "DO-IP-LOGIC-ADDRESS")
            self.writeIdentifiable(child_element, address)
            self.setChildElementOptionalIntegerValue(child_element, "ADDRESS", address.getAddress())
            self.logger.warning("%s is marked removed in %s; not written", "DO-IP-LOGIC-ADDRESS-PROPS", "R4.3.1")

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalEnumValue(child_element, "DTC-FORMAT-TYPE", needs.getDtcFormatType())
        if needs.getNotificationTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NOTIFICATION-TIME", "R4.3.1")

    def writeEOCExecutableEntityRefGroup(self, element: ET.Element, group: EOCExecutableEntityRefGroup):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF-GROUP")
        if group is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIRECT-SUCCESSOR-REFS", "R4.3.1")
        if group.getLetDataExchangeParadigm() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "LET-DATA-EXCHANGE-PARADIGM", "R4.3.1")
        let_interval_refs = group.getLetIntervalRefs()
        if len(let_interval_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "LET-INTERVAL-REFS", "R4.3.1")
        if cast(Integer, group.getMaxCycleRepetitions()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-CYCLE-REPETITIONS", "R4.3.1")
        self.setChildElementOptionalIntegerValue(child_element, "MAX-CYCLES", group.getMaxCycles())
        self.setChildElementOptionalIntegerValue(child_element, "MAX-SLOTS", group.getMaxSlots())
        if cast(Integer, group.getMaxSlotsPerCycle()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-SLOTS-PER-CYCLE", "R4.3.1")
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, group.getSuccessorRefs())
        self.setChildElementOptionalRefType(child_element, "TRIGGERING-EVENT-REF", group.getTriggeringEventRef())

    def writeEcuInstance(self, element: ET.Element, instance: EcuInstance):
        self.logger.debug("EcuInstance %s" % instance.getShortName())
        child_element = ET.SubElement(element, "ECU-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.writeEcuInstanceAssociatedComIPduGroupRefs(child_element, instance)
        self.logger.warning("%s is marked removed in %s; not written", "ASSOCIATED-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS", "R4.3.1")
        self.writeEcuInstanceAssociatedPdurIPduGroupRefs(child_element, instance)
        if instance.getChannelSynchronousWakeup() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CHANNEL-SYNCHRONOUS-WAKEUP", "R4.3.1")
        self.writeEcuInstanceClientIdRange(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-GW-TIME-BASE", instance.getComConfigurationGwTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-RX-TIME-BASE", instance.getComConfigurationRxTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-TX-TIME-BASE", instance.getComConfigurationTxTimeBase())
        self.setChildElementOptionalBooleanValue(child_element, "COM-ENABLE-MDT-FOR-CYCLIC-TRANSMISSION", instance.getComEnableMDTForCyclicTransmission())
        self.writeEcuInstanceCommControllers(child_element, instance)
        self.writeEcuInstanceConnectors(child_element, instance)
        self.logger.warning("%s is marked removed in %s; not written", "DLT-CONFIG", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "DO-IP-CONFIG", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "ECU-TASK-PROXY-REFS", "R4.3.1")
        self.setChildElementOptionalBooleanValue(child_element, "ETH-SWITCH-PORT-GROUP-DERIVATION", instance.getEthSwitchPortGroupDerivation())
        self.logger.warning("%s is marked removed in %s; not written", "FIREWALL-RULE-REFS", "R4.3.1")
        self.writeEcuInstancePartitions(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "PN-RESET-TIME", instance.getPnResetTime())
        if instance.getPncNmRequest() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-NM-REQUEST", "R4.3.1")
        self.setChildElementOptionalTimeValue(child_element, "PNC-PREPARE-SLEEP-TIMER", instance.getPncPrepareSleepTimer())
        if instance.getPncSynchronousWakeup() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-SYNCHRONOUS-WAKEUP", "R4.3.1")
        self.setChildElementOptionalBooleanValue(child_element, "SLEEP-MODE-SUPPORTED", instance.getSleepModeSupported())
        if instance.getTcpIpIcmpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-IP-ICMP-PROPS-REF", "R4.3.1")
        if instance.getTcpIpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-IP-PROPS-REF", "R4.3.1")
        self.setChildElementOptionalLiteral(child_element, "V-2-X-SUPPORTED", cast(ARLiteral, instance.getV2xSupported()))
        self.setChildElementOptionalBooleanValue(child_element, "WAKE-UP-OVER-BUS-SUPPORTED", instance.getWakeUpOverBusSupported())

    def writeEcucAbstractReferenceDef(self, element: ET.Element, reference: EcucAbstractReferenceDef):
        self.writeEcucCommonAttributes(element, reference)
        if reference.getWithAuto() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "WITH-AUTO", "R4.3.1")

    def writeEcucAbstractReferenceValue(self, element: ET.Element, value: EcucAbstractReferenceValue):
        self.writeEcucIndexableValue(element, value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", value.getDefinitionRef())
        self.setAnnotations(element, value.getAnnotations())
        if value.getIsAutoValue() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IS-AUTO-VALUE", "R4.3.1")

    def writeEcucContainerDef(self, element: ET.Element, container_def: EcucContainerDef):
        self.writeEcucDefinitionElement(element, container_def)
        self.setEcucDestinationUriRefs(element, container_def.getDestinationUriRefs())
        self.writeEcucMultiplicityConfigurationClasses(element, container_def.getMultiplicityConfigClasses())
        if container_def.getOrigin() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ORIGIN", "R4.3.1")
        if container_def.getPostBuildChangeable() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "POST-BUILD-CHANGEABLE", "R4.3.1")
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
        if values.getPostBuildVariantUsed() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "POST-BUILD-VARIANT-USED", "R4.3.1")
        self.writeEcucModuleConfigurationValuesContainers(child_element, values)

    def writeEndToEndTransformationComSpecProps(self, element: ET.Element, prop: EndToEndTransformationComSpecProps):
        if prop is not None:
            child_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-COM-SPEC-PROPS")
            self.writeTransformationComSpecProps(child_element, prop)
            if prop.getClearFromValidToInvalid() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CLEAR-FROM-VALID-TO-INVALID", "R4.3.1")
            self.setChildElementOptionalBooleanValue(child_element, "DISABLE-END-TO-END-CHECK", prop.getDisableEndToEndCheck())
            if prop.getDisableEndToEndStateMachine() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DISABLE-END-TO-END-STATE-MACHINE", "R4.3.1")
            if prop.getE2eProfileCompatibilityPropsRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "E-2-E-PROFILE-COMPATIBILITY-PROPS-REF", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DELTA-COUNTER", prop.getMaxDeltaCounter())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INIT", prop.getMaxErrorStateInit())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INVALID", prop.getMaxErrorStateInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-VALID", prop.getMaxErrorStateValid())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NO-NEW-OR-REPEATED-DATA", prop.getMaxNoNewOrRepeatedData())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INIT", prop.getMinOkStateInit())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INVALID", prop.getMinOkStateInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-VALID", prop.getMinOkStateValid())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-COUNTER-INIT", prop.getSyncCounterInit())
            if prop.getWindowSizeInit() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WINDOW-SIZE-INIT", "R4.3.1")
            if prop.getWindowSizeInvalid() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WINDOW-SIZE-INVALID", "R4.3.1")
            if prop.getWindowSizeValid() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WINDOW-SIZE-VALID", "R4.3.1")

    def writeEndToEndTransformationDescription(self, element: ET.Element, desc: EndToEndTransformationDescription):
        if desc is not None:
            child_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-DESCRIPTION")
            self.writeTransformationDescription(child_element, desc)
            if desc.getClearFromValidToInvalid() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CLEAR-FROM-VALID-TO-INVALID", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "COUNTER-OFFSET", cast(Integer, desc.getCounterOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "CRC-OFFSET", cast(Integer, desc.getCrcOffset()))
            self.setChildElementOptionalLiteral(child_element, "DATA-ID-MODE", desc.getDataIdMode())
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID-NIBBLE-OFFSET", cast(Integer, desc.getDataIdNibbleOffset()))
            if desc.getE2eProfileCompatibilityPropsRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "E-2-E-PROFILE-COMPATIBILITY-PROPS-REF", "R4.3.1")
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
            if cast(Integer, desc.getWindowSizeInit()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WINDOW-SIZE-INIT", "R4.3.1")
            if cast(Integer, desc.getWindowSizeInvalid()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WINDOW-SIZE-INVALID", "R4.3.1")
            if cast(Integer, desc.getWindowSizeValid()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WINDOW-SIZE-VALID", "R4.3.1")

    def writeEthGlobalTimeDomainProps(self, element: ET.Element, props: EthGlobalTimeDomainProps):
        self.writeAbstractGlobalTimeDomainProps(element, props)
        crc_flags = props.getCrcFlags()
        if crc_flags is not None:
            crc_flags_element = ET.SubElement(element, "CRC-FLAGS")
            self.writeARObject(crc_flags_element, crc_flags)
            if crc_flags.getCrcCorrectionField() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-CORRECTION-FIELD", "R4.3.1")
            if crc_flags.getCrcDomainNumber() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-DOMAIN-NUMBER", "R4.3.1")
            if crc_flags.getCrcMessageLength() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-MESSAGE-LENGTH", "R4.3.1")
            if crc_flags.getCrcPreciseOriginTimestamp() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-PRECISE-ORIGIN-TIMESTAMP", "R4.3.1")
            if crc_flags.getCrcSequenceId() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-SEQUENCE-ID", "R4.3.1")
            if crc_flags.getCrcSourcePortIdentity() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-SOURCE-PORT-IDENTITY", "R4.3.1")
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
        if port.getGlobalTimePortRole() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "GLOBAL-TIME-PORT-ROLE", "R4.3.1")
        if port.getGlobalTimeTxPeriod() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "GLOBAL-TIME-TX-PERIOD", "R4.3.1")
        if port.getPdelayLatencyThreshold() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PDELAY-LATENCY-THRESHOLD", "R4.3.1")
        self.setChildElementOptionalTimeValue(child_element, "PDELAY-REQUEST-PERIOD", port.getPdelayRequestPeriod())
        if port.getPdelayRespAndRespFollowUpTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PDELAY-RESP-AND-RESP-FOLLOW-UP-TIMEOUT", "R4.3.1")
        self.setChildElementOptionalBooleanValue(child_element, "PDELAY-RESPONSE-ENABLED", port.getPdelayResponseEnabled())

    def writeEthernetCommunicationConnector(self, element: ET.Element, connector: EthernetCommunicationConnector):
        self.logger.debug("Write EthernetCommunicationConnector %s" % connector.getShortName())
        if connector is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMM-CONTROLLER-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "ECU-COMM-PORT-INSTANCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "R4.3.1")
        if connector.getEthIpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ETH-IP-PROPS-REF", "R4.3.1")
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
            if cast(Integer, handler.getEventGroupIdentifier()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "EVENT-GROUP-IDENTIFIER", "R4.3.1")
            event_multicast_address_ref = handler.getEventMulticastAddressRef()
            if event_multicast_address_ref is not None:
                self.logger.warning("%s is marked removed in %s; not written", "EVENT-MULTICAST-ADDRESSS", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "MULTICAST-THRESHOLD", cast(Integer, handler.getMulticastThreshold()))
            groups = handler.getPduActivationRoutingGroups()
            if len(groups) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "PDU-ACTIVATION-ROUTING-GROUPS", "R4.3.1")
            refs = handler.getRoutingGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "ROUTING-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "ROUTING-GROUP-REF", ref)
            self.writeSdServerConfig(child_element, handler.getSdServerConfig())

    def writeExecutionOrderConstraint(self, element: ET.Element, constraint: ExecutionOrderConstraint):
        self.logger.debug("writeExecutionOrderConstraint %s" % constraint.getShortName())
        child_element = ET.SubElement(element, "EXECUTION-ORDER-CONSTRAINT")
        self.writeTimingConstraint(child_element, constraint)
        self.setChildElementOptionalRefType(child_element, "BASE-COMPOSITION-REF", constraint.getBaseCompositionRef())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-ORDER-CONSTRAINT-TYPE", constraint.getExecutionOrderConstraintType())
        if constraint.getIgnoreOrderAllowed() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IGNORE-ORDER-ALLOWED", "R4.3.1")
        self.setChildElementOptionalBooleanValue(child_element, "IS-EVENT", constraint.getIsEvent())
        self.writeExecutionOrderConstraintOrderedElement(child_element, constraint)
        self.setChildElementOptionalBooleanValue(child_element, "PERMIT-MULTIPLE-REFERENCES-TO-EE", constraint.getPermitMultipleReferencesToEE())

    def writeFlatInstanceDescriptor(self, element: ET.Element, desc: FlatInstanceDescriptor):
        self.logger.debug("Set FlatInstanceDescriptor %s" % desc.getShortName())
        child_element = ET.SubElement(element, "FLAT-INSTANCE-DESCRIPTOR")
        self.writeIdentifiable(child_element, desc)
        self.setChildElementOptionalIdentifier(child_element, "ROLE", desc.getRole())
        rtePluginProps_value = desc.getRtePluginProps()
        if rtePluginProps_value is not None:
            if rtePluginProps_value is not None:
                self.logger.warning("%s is marked removed in %s; not written", "RTE-PLUGIN-PROPS", "R4.3.1")
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", desc.getSwDataDefProps())
        self.setAnyInstanceRef(child_element, "UPSTREAM-REFERENCE-IREF", desc.getUpstreamReferenceIRef())
        self.setAnyInstanceRef(child_element, "ECU-EXTRACT-REFERENCE-IREF", desc.getEcuExtractReferenceIRef())

    def writeFlexrayCommunicationConnector(self, element: ET.Element, connector: FlexrayCommunicationConnector):
        self.logger.debug("Write FlexrayCommunicationConnector %s" % connector.getShortName())
        if connector is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMM-CONTROLLER-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "ECU-COMM-PORT-INSTANCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "R4.3.1")
        self.setChildElementOptionalFloatValue(element, "NM-READY-SLEEP-TIME", connector.getNmReadySleepTime())
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-CHANNEL", connector.getWakeUpChannel())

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
            if correction_props is not None:
                self.logger.warning("%s is marked removed in %s; not written", "GLOBAL-TIME-CORRECTION-PROPS", "R4.3.1")
        props = domain.getGlobalTimeDomainProperty()
        if props is not None:
            self.logger.warning("%s is marked removed in %s; not written", "GLOBAL-TIME-DOMAIN-PROPERTYS", "R4.3.1")
        segment_id = domain.getNetworkSegmentId()
        if segment_id is not None:
            if segment_id is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NETWORK-SEGMENT-ID", "R4.3.1")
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
            if sub_tlv_config.getOfsSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "OFS-SUB-TLV", "R4.3.1")
            if sub_tlv_config.getStatusSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "STATUS-SUB-TLV", "R4.3.1")
            if sub_tlv_config.getTimeSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TIME-SUB-TLV", "R4.3.1")
            if sub_tlv_config.getUserDataSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "USER-DATA-SUB-TLV", "R4.3.1")

    def writeGlobalTimeGateway(self, element: ET.Element, gateway: GlobalTimeGateway):
        self.writeIdentifiable(element, gateway, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "HOST-REF", gateway.getHostRef())
        self.setChildElementOptionalRefType(element, "MASTER-REF", gateway.getMasterRef())
        self.setChildElementOptionalRefType(element, "SLAVE-REF", gateway.getSlaveRef())
        if gateway.getVariationPoint() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "VARIATION-POINT", "R4.3.1")

    def writeGlobalTimeMaster(self, element: ET.Element, master: GlobalTimeMaster):
        self.writeIdentifiable(element, master, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CONNECTOR-REF", master.getCommunicationConnectorRef())
        if master.getIcvSecured() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ICV-SECURED", "R4.3.1")
        self.setChildElementOptionalTimeValue(element, "IMMEDIATE-RESUME-TIME", master.getImmediateResumeTime())
        self.setChildElementOptionalBooleanValue(element, "IS-SYSTEM-WIDE-GLOBAL-TIME-MASTER", master.getIsSystemWideGlobalTimeMaster())
        self.setChildElementOptionalTimeValue(element, "SYNC-PERIOD", master.getSyncPeriod())
        if master.getVariationPoint() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "VARIATION-POINT", "R4.3.1")

    def writeGlobalTimeSlave(self, element: ET.Element, slave: GlobalTimeSlave):
        self.writeIdentifiable(element, slave, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CONNECTOR-REF", slave.getCommunicationConnectorRef())
        self.setChildElementOptionalTimeValue(element, "FOLLOW-UP-TIMEOUT-VALUE", slave.getFollowUpTimeoutValue())
        if slave.getIcvVerification() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ICV-VERIFICATION", "R4.3.1")
        self.setChildElementOptionalTimeValue(element, "TIME-LEAP-FUTURE-THRESHOLD", slave.getTimeLeapFutureThreshold())
        self.setChildElementOptionalPositiveInteger(element, "TIME-LEAP-HEALING-COUNTER", cast(Integer, slave.getTimeLeapHealingCounter()))
        self.setChildElementOptionalTimeValue(element, "TIME-LEAP-PAST-THRESHOLD", slave.getTimeLeapPastThreshold())
        if slave.getVariationPoint() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "VARIATION-POINT", "R4.3.1")

    def writeHwPin(self, parent: ET.Element, hw_pin: HwPin):
        if hw_pin is not None:
            child_element = ET.SubElement(parent, "HW-PIN")
            self.writeHwDescriptionEntity(child_element, hw_pin, write_variation_point=False)
            function_names = hw_pin.getFunctionNames()
            if len(function_names) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "FUNCTION-NAMES", "R4.3.1")
            packaging_pin_name = hw_pin.getPackagingPinName()
            if packaging_pin_name is not None:
                self.logger.warning("%s is marked removed in %s; not written", "PACKAGING-PIN-NAME", "R4.3.1")
            self.setChildElementOptionalIntegerValue(child_element, "PIN-NUMBER", hw_pin.getPinNumber())
            self.writeVariationPoint(child_element, hw_pin.getVariationPoint())

    def writeISignalPort(self, element: ET.Element, port: ISignalPort):
        child_element = ET.SubElement(element, "I-SIGNAL-PORT")
        self.writeCommConnectorPort(child_element, port)
        self.setDataFilter(child_element, "DATA-FILTER", port.getDataFilter())
        if port.getDdsQosProfileRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DDS-QOS-PROFILE-REF", "R4.3.1")
        self.setChildElementOptionalTimeValue(child_element, "FIRST-TIMEOUT", port.getFirstTimeout())
        if port.getHandleInvalid() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-INVALID", "R4.3.1")
        self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", port.getTimeout())

    def writeImplementationDataType(self, element: ET.Element, data_type: ImplementationDataType):
        self.logger.debug("writeImplementationDataType %s" % data_type.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE")
        self.writeAutosarDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        if data_type.getIsStructWithOptionalElement() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IS-STRUCT-WITH-OPTIONAL-ELEMENT", "R4.3.1")
        self.writeImplementationDataTypeSubElements(child_element, data_type)
        self.writeImplementationDataTypeSymbolProps(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "TYPE-EMITTER", data_type.getTypeEmitter())

    def writeImplementationDataTypeElement(self, element: ET.Element, impl_data_type_element: ImplementationDataTypeElement):
        self.logger.debug("writeImplementationDataTypeElement %s" % impl_data_type_element.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE-ELEMENT")
        self.writeAbstractImplementationDataTypeElement(child_element, impl_data_type_element)
        if impl_data_type_element.getArrayImplPolicy() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ARRAY-IMPL-POLICY", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "ARRAY-SIZE", cast(Integer, impl_data_type_element.getArraySize()))
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-HANDLING", impl_data_type_element.getArraySizeHandling())
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", impl_data_type_element.getArraySizeSemantics())
        if impl_data_type_element.getIsOptional() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IS-OPTIONAL", "R4.3.1")
        self.writeImplementationDataTypeElementSubElements(child_element, impl_data_type_element)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", impl_data_type_element.getSwDataDefProps())

    def writeJ1939NmCluster(self, element: ET.Element, cluster: J1939NmCluster):
        self.logger.debug("Write J1939NmCluster <%s>" % cluster.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-CLUSTER")
        self.writeNmCluster(child_element, cluster)
        self.setChildElementOptionalBooleanValue(child_element, "ADDRESS-CLAIM-ENABLED", cluster.getAddressClaimEnabled())
        if cluster.getUsesDynamicAddressing() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "USES-DYNAMIC-ADDRESSING", "R4.3.1")
        self.writeVariationPointCapable(child_element, cluster)

    def writeJ1939NmNode(self, element: ET.Element, nm_node: J1939NmNode):
        self.logger.debug("write J1939NmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-NODE")
        if nm_node is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLER-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORD-CLUSTER", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORDINATOR-ROLE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-IF-ECU-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-NODE-ID", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-PASSIVE-MODE-ENABLED", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "RX-NM-PDU-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "TX-NM-PDU-REFS", "R4.3.1")
        if nm_node.getAddressConfigurationCapability() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ADDRESS-CONFIGURATION-CAPABILITY", "R4.3.1")
        self.writeJ1939NodeName(child_element, nm_node.getNodeName())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeLinCommunicationConnector(self, element: ET.Element, connector: LinCommunicationConnector):
        self.logger.debug("Write LinCommunicationConnector %s" % connector.getShortName())
        if connector is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMM-CONTROLLER-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "ECU-COMM-PORT-INSTANCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "R4.3.1")
        self.setChildElementOptionalIntegerValue(element, "INITIAL-NAD", connector.getInitialNad())
        frames = connector.getLinConfigurableFrames()
        if len(frames) > 0:
            frames_tag = ET.SubElement(element, "LIN-CONFIGURABLE-FRAMES")
            for frame in frames:
                self.writeLinConfigurableFrame(frames_tag, frame)
        ordered_frames = connector.getLinOrderedConfigurableFrames()
        if len(ordered_frames) > 0:
            ordered_tag = ET.SubElement(element, "LIN-ORDERED-CONFIGURABLE-FRAMES")
            for ordered_frame in ordered_frames:
                self.writeLinOrderedConfigurableFrame(ordered_tag, ordered_frame)
        if connector.getScheduleChangeNextTimeBase() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SCHEDULE-CHANGE-NEXT-TIME-BASE", "R4.3.1")

    def writeLinErrorResponse(self, element: ET.Element, response: Optional[LinErrorResponse]):
        if response is not None:
            child_element = ET.SubElement(element, "LIN-ERROR-RESPONSE")
            self.writeARObject(child_element, response)
            if response.getResponseErrorRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "RESPONSE-ERROR-REF", "R4.3.1")

    def writeLinPhysicalChannel(self, element: ET.Element, channel: LinPhysicalChannel):
        self.logger.debug("Set LinPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "LIN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        if channel.getBusIdleTimeoutPeriod() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BUS-IDLE-TIMEOUT-PERIOD", "R4.3.1")
        self.writeLinPhysicalChannelScheduleTables(child_element, channel)

    def writeLinSlaveConfig(self, element: ET.Element, config: LinSlaveConfig):
        if config is not None:
            child_element = ET.SubElement(element, "LIN-SLAVE-CONFIG")
            self.writeARObject(child_element, config)
            self.setChildElementOptionalIntegerValue(child_element, "CONFIGURED-NAD", config.getConfiguredNad())
            self.setChildElementOptionalPositiveInteger(child_element, "FUNCTION-ID", cast(Integer, config.getFunctionId()))
            slave_ident = config.getIdent()
            if slave_ident is not None:
                ident_element = ET.SubElement(child_element, "IDENT")
                self.writeReferrable(ident_element, slave_ident)
            self.setChildElementOptionalIntegerValue(child_element, "INITIAL-NAD", config.getInitialNad())
            frames = config.getLinConfigurableFrames()
            if len(frames) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "LIN-CONFIGURABLE-FRAMES", "R4.3.1")
            self.writeLinErrorResponse(child_element, config.getLinErrorResponse())
            ordered_frames = config.getLinOrderedConfigurableFrames()
            if len(ordered_frames) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "LIN-ORDERED-CONFIGURABLE-FRAMES", "R4.3.1")
            self.setChildElementOptionalLiteral(child_element, "PROTOCOL-VERSION", config.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "SUPPLIER-ID", cast(Integer, config.getSupplierId()))
            self.setChildElementOptionalPositiveInteger(child_element, "VARIANT-ID", cast(Integer, config.getVariantId()))

    def writeLinTpConnection(self, element: ET.Element, connection: LinTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "LIN-TP-CONNECTION")
            if connection is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IDENT", "R4.3.1")
            self.setChildElementOptionalRefType(child_element, "DATA-PDU-REF", connection.getDataPduRef())
            self.setChildElementOptionalRefType(child_element, "FLOW-CONTROL-REF", connection.getFlowControlRef())
            self.setChildElementOptionalRefType(child_element, "LIN-TP-N-SDU-REF", connection.getLinTpNSduRef())
            self.setChildElementOptionalRefType(child_element, "MULTICAST-REF", connection.getMulticastRef())
            self.writeTpConnectionReceiverRefs(child_element, connection)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AS", connection.getTimeoutAs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CR", connection.getTimeoutCr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CS", connection.getTimeoutCs())
            self.setChildElementOptionalRefType(child_element, "TRANSMITTER-REF", connection.getTransmitterRef())
            self.writeVariationPointCapable(child_element, connection)

    def writeLinTpNode(self, element: ET.Element, tp_node: LinTpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "LIN-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", tp_node.getConnectorRef())
            if tp_node.getDropNotRequestedNad() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DROP-NOT-REQUESTED-NAD", "R4.3.1")
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-RESP-PENDING-FRAMES", tp_node.getMaxNumberOfRespPendingFrames())
            self.setChildElementOptionalTimeValue(child_element, "P-2-MAX", tp_node.getP2Max())
            self.setChildElementOptionalTimeValue(child_element, "P-2-TIMING", tp_node.getP2Timing())
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())

    def writeNetworkEndPoint(self, element: ET.Element, end_point: NetworkEndpoint):
        self.logger.debug("Set NetworkEndpoint %s" % end_point.getShortName())
        child_element = ET.SubElement(element, "NETWORK-ENDPOINT")
        self.writeIdentifiable(child_element, end_point)
        self.setChildElementOptionalString(child_element, "FULLY-QUALIFIED-DOMAIN-NAME", end_point.getFullyQualifiedDomainName())
        self.writeInfrastructureServices(child_element, end_point.getInfrastructureServices())
        ip_sec_config = end_point.getIpSecConfig()
        if ip_sec_config is not None and (ip_sec_config.getIpSecConfigPropsRef() is not None or len(ip_sec_config.getIPSecRules()) > 0):
            if ip_sec_config is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IP-SEC-CONFIG", "R4.3.1")
        self.writeNetworkEndPointNetworkEndPointAddresses(child_element, end_point.getNetworkEndpointAddresses())
        self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, end_point.getPriority()))

    def writeNmCluster(self, element: ET.Element, cluster: NmCluster):
        self.logger.debug("Write NmCluster <%s>" % cluster.getShortName())
        self.writeIdentifiable(element, cluster, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", cluster.getCommunicationClusterRef())
        if cluster.getNmChannelId() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NM-CHANNEL-ID", "R4.3.1")
        self.setChildElementOptionalBooleanValue(element, "NM-CHANNEL-SLEEP-MASTER", cluster.getNmChannelSleepMaster())
        self.writeNmClusterNmNodes(element, cluster)
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-DETECTION-ENABLED", cluster.getNmNodeDetectionEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-ID-ENABLED", cluster.getNmNodeIdEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-PNC-PARTICIPATION", cluster.getNmPncParticipation())
        self.setChildElementOptionalBooleanValue(element, "NM-REPEAT-MSG-IND-ENABLED", cluster.getNmRepeatMsgIndEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-SYNCHRONIZING-NETWORK", cluster.getNmSynchronizingNetwork())
        if cast(Integer, cluster.getPncClusterVectorLength()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-CLUSTER-VECTOR-LENGTH", "R4.3.1")

    def writeNonqueuedSenderComSpec(self, element: ET.Element, com_spec: NonqueuedSenderComSpec):
        child_element = ET.SubElement(element, "NONQUEUED-SENDER-COM-SPEC")
        if com_spec is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMPOSITE-NETWORK-REPRESENTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DATA-ELEMENT-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-OUT-OF-RANGE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NETWORK-REPRESENTATION", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-ACKNOWLEDGE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-PROPS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "USES-END-TO-END-PROTECTION", "R4.3.1")
        if com_spec.getDataFilter() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DATA-FILTER", "R4.3.1")
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())

    def writeNvBlockDataMapping(self, element: ET.Element, mapping: NvBlockDataMapping):
        child_element = ET.SubElement(element, "NV-BLOCK-DATA-MAPPING")
        self.writeARObject(child_element, mapping)
        if cast(Integer, mapping.getBitfieldTextTableMaskNvBlockDescriptor()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BITFIELD-TEXT-TABLE-MASK-NV-BLOCK-DESCRIPTOR", "R4.3.1")
        if cast(Integer, mapping.getBitfieldTextTableMaskPortPrototype()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BITFIELD-TEXT-TABLE-MASK-PORT-PROTOTYPE", "R4.3.1")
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
        strategies = descriptor.getWritingStrategies()
        if len(strategies) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "WRITING-STRATEGYS", "R4.3.1")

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
        if needs.getStoreOnChange() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-ON-CHANGE", "R4.3.1")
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
        bulk_descriptors = sw_component.getBulkNvDataDescriptors()
        if len(bulk_descriptors) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "BULK-NV-DATA-DESCRIPTORS", "R4.3.1")

    def writeObdControlServiceNeeds(self, element: ET.Element, needs: ObdControlServiceNeeds):
        ET.SubElement(element, "OBD-CONTROL-SERVICE-NEEDS")
        self.logger.debug("write ObdControlServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")

    def writeObdInfoServiceNeeds(self, element: ET.Element, needs: ObdInfoServiceNeeds):
        ET.SubElement(element, "OBD-INFO-SERVICE-NEEDS")
        self.logger.debug("write ObdInfoServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")

    def writeObdMonitorServiceNeeds(self, element: ET.Element, needs: ObdMonitorServiceNeeds):
        child_element = ET.SubElement(element, "OBD-MONITOR-SERVICE-NEEDS")
        self.logger.debug("write ObdMonitorServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        if needs.getApplicationDataTypeRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-DATA-TYPE-REF", "R4.3.1")
        if needs.getEventNeedsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-NEEDS-REF", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "UNIT-AND-SCALING-ID", cast(Integer, needs.getUnitAndScalingId()))
        if needs.getUpdateKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "UPDATE-KIND", "R4.3.1")

    def writeObdPidServiceNeeds(self, element: ET.Element, needs: ObdPidServiceNeeds):
        ET.SubElement(element, "OBD-PID-SERVICE-NEEDS")
        self.logger.debug("write ObdPidServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")

    def writeObdRatioServiceNeeds(self, element: ET.Element, needs: ObdRatioServiceNeeds):
        child_element = ET.SubElement(element, "OBD-RATIO-SERVICE-NEEDS")
        self.logger.debug("write ObdRatioServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R4.3.1")
        self.setChildElementOptionalLiteral(child_element, "CONNECTION-TYPE", needs.getConnectionType())
        self.setChildElementOptionalRefType(child_element, "RATE-BASED-MONITORED-EVENT-REF", needs.getRateBasedMonitoredEventRef())
        self.setChildElementOptionalRefType(child_element, "USED-FID-REF", needs.getUsedFidRef())

    def writePdu(self, element: ET.Element, pdu: Pdu):
        self.writeIdentifiable(element, pdu)
        if pdu.getHasDynamicLength() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HAS-DYNAMIC-LENGTH", "R4.3.1")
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
        if triggering.getSecOcCryptoMappingRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SEC-OC-CRYPTO-MAPPING-REF", "R4.3.1")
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
        self.logger.warning("%s is marked removed in %s; not written", "MANAGED-PHYSICAL-CHANNEL-REFS", "R4.3.1")
        self.writePhysicalChannelPduTriggerings(element, channel)

    def writePncMapping(self, element: ET.Element, mapping: PncMapping):
        child_element = ET.SubElement(element, "PNC-MAPPING")
        self.writeDescribable(child_element, mapping)
        self.writeVariationPointCapable(child_element, mapping)
        refs = mapping.getDynamicPncMappingPduGroupRefs()
        if len(refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-MAPPING-PDU-GROUP-REFS", "R4.3.1")
        ident = mapping.getIdent()
        if ident is not None:
            ident_element = ET.SubElement(child_element, "IDENT")
            self.writeReferrable(ident_element, ident)
        refs = mapping.getPhysicalChannelRefs()
        refs = mapping.getPncConsumedProvidedServiceInstanceGroupRefs()
        if len(refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS", "R4.3.1")
        refs = mapping.getPncGroupRefs()
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-IDENTIFIER", mapping.getPncIdentifier())
        refs = mapping.getPncPdurGroupRefs()
        if mapping.getPncWakeupEnable() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-WAKEUP-ENABLE", "R4.3.1")
        refs = mapping.getRelevantForDynamicPncMappingRefs()
        self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", mapping.getShortLabel())
        irefs = mapping.getVfcIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "VFC-IREFS")
            for iref in irefs:
                self.setPortGroupInSystemInstanceRef(irefs_tag, "VFC-IREF", iref)
        refs = mapping.getWakeupFrameRefs()

    def writeProvidedServiceInstance(self, element: ET.Element, instance: ProvidedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "PROVIDED-SERVICE-INSTANCE")
            if instance is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CAPABILITY-RECORDS", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "MAJOR-VERSION", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "METHOD-ACTIVATION-ROUTING-GROUPS", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "ROUTING-GROUP-REFS", "R4.3.1")
            self.writeProvidedServiceInstanceEventHandlers(child_element, instance)
            self.setChildElementOptionalPositiveInteger(child_element, "INSTANCE-IDENTIFIER", instance.getInstanceIdentifier())
            if instance.getLoadBalancingPriority() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "LOAD-BALANCING-PRIORITY", "R4.3.1")
            if instance.getLoadBalancingWeight() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "LOAD-BALANCING-WEIGHT", "R4.3.1")
            refs = instance.getLocalUnicastAddressRefs()
            if len(refs) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "LOCAL-UNICAST-ADDRESSS", "R4.3.1")
            if instance.getMinorVersion() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MINOR-VERSION", "R4.3.1")
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", instance.getPriority())
            refs = instance.getRemoteMulticastSubscriptionAddressRefs()
            refs = instance.getRemoteUnicastAddressRefs()
            self.writeSdServerConfig(child_element, instance.getSdServerConfig())
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-IDENTIFIER", instance.getServiceIdentifier())

    def writeRPortPrototype(self, ports_tag: ET.Element, prototype: RPortPrototype):
        self.logger.debug("write RPortPrototype %s" % prototype.getShortName())
        prototype_tag = ET.SubElement(ports_tag, "R-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        if prototype is not None:
            self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-COM-SPECS", "R4.3.1")
        if prototype.getMayBeUnconnected() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAY-BE-UNCONNECTED", "R4.3.1")
        self.setChildElementOptionalRefType(prototype_tag, "REQUIRED-INTERFACE-TREF", prototype.getRequiredInterfaceTRef())
        if prototype is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CLIENT-SERVER-ANNOTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "DELEGATED-PORT-ANNOTATION", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "IO-HW-ABSTRACTION-SERVER-ANNOTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "MODE-PORT-ANNOTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NV-DATA-PORT-ANNOTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-PORT-ANNOTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SENDER-RECEIVER-ANNOTATIONS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "TRIGGER-PORT-ANNOTATIONS", "R4.3.1")

    def writeReceiverComSpec(self, element: ET.Element, com_spec: ReceiverComSpec):
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            child_element = ET.SubElement(element, "COMPOSITE-NETWORK-REPRESENTATIONS")
            for representation in representations:
                self.writeCompositeNetworkRepresentation(child_element, representation)
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        self.setChildElementOptionalEnumValue(element, "HANDLE-OUT-OF-RANGE", com_spec.getHandleOutOfRange())
        self.setChildElementOptionalLiteral(element, "HANDLE-OUT-OF-RANGE-STATUS", com_spec.getHandleOutOfRangeStatus())
        self.setChildElementOptionalPositiveInteger(element, "MAX-DELTA-COUNTER-INIT", cast(Integer, com_spec.getMaxDeltaCounterInit()))
        self.setChildElementOptionalPositiveInteger(element, "MAX-NO-NEW-OR-REPEATED-DATA", cast(Integer, com_spec.getMaxNoNewOrRepeatedData()))
        self.setSwDataDefProps(element, "NETWORK-REPRESENTATION", com_spec.getNetworkRepresentation())
        if com_spec.getReceptionProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RECEPTION-PROPS", "R4.3.1")
        self.setReceiverReplaceWith(element, "REPLACE-WITH", com_spec.getReplaceWith())
        self.setChildElementOptionalPositiveInteger(element, "SYNC-COUNTER-INIT", com_spec.getSyncCounterInit())
        self.writeTransformationComSpecPropss(element, com_spec.getTransformationComSpecProps())
        self.setChildElementOptionalBooleanValue(element, "USES-END-TO-END-PROTECTION", com_spec.getUsesEndToEndProtection())

    def writeSOMEIPTransformationProps(self, element: ET.Element, props: SOMEIPTransformationProps):
        self.writeTransformationProps(element, props)
        self.setChildElementOptionalPositiveInteger(element, "ALIGNMENT", cast(Integer, props.getAlignment()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-ARRAY-LENGTH-FIELD", cast(Integer, props.getSizeOfArrayLengthField()))
        if cast(Integer, props.getSizeOfStringLengthField()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SIZE-OF-STRING-LENGTH-FIELD", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-STRUCT-LENGTH-FIELD", cast(Integer, props.getSizeOfStructLengthField()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-UNION-LENGTH-FIELD", cast(Integer, props.getSizeOfUnionLengthField()))

    def writeSecureOnBoardCommunicationNeeds(self, element: ET.Element, needs: SecureOnBoardCommunicationNeeds):
        child_element = ET.SubElement(element, "SECURE-ON-BOARD-COMMUNICATION-NEEDS")
        self.logger.debug("write SecureOnBoardCommunicationNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        if needs.getVerificationStatusIndicationMode() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "VERIFICATION-STATUS-INDICATION-MODE", "R4.3.1")

    def writeSecuredIPdu(self, element: ET.Element, i_pdu: SecuredIPdu):
        self.logger.debug("Write SecuredIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "SECURED-I-PDU")
        self.writeIPdu(child_element, i_pdu)
        self.setChildElementOptionalRefType(child_element, "AUTHENTICATION-PROPS-REF", i_pdu.getAuthenticationPropsRef())
        if i_pdu.getDynamicRuntimeLengthHandling() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-RUNTIME-LENGTH-HANDLING", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "FRESHNESS-PROPS-REF", i_pdu.getFreshnessPropsRef())
        self.setChildElementOptionalRefType(child_element, "PAYLOAD-REF", i_pdu.getPayloadRef())
        self.writeSecureCommunicationProps(child_element, i_pdu.getSecureCommunicationProps())
        self.setChildElementOptionalBooleanValue(child_element, "USE-AS-CRYPTOGRAPHIC-I-PDU", i_pdu.getUseAsCryptographicIPdu())
        self.setChildElementOptionalLiteral(child_element, "USE-SECURED-PDU-HEADER", i_pdu.getUseSecuredPduHeader())

    def writeSenderComSpec(self, element: ET.Element, com_spec: SenderComSpec):
        self.writeARObject(element, com_spec)
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            child_element = ET.SubElement(element, "COMPOSITE-NETWORK-REPRESENTATIONS")
            for representation in representations:
                self.writeCompositeNetworkRepresentation(child_element, representation)
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        self.setChildElementOptionalEnumValue(element, "HANDLE-OUT-OF-RANGE", com_spec.getHandleOutOfRange())
        self.setSwDataDefProps(element, "NETWORK-REPRESENTATION", com_spec.getNetworkRepresentation())
        self.writeTransmissionAcknowledgementRequest(element, com_spec.getTransmissionAcknowledge())
        if com_spec.getTransmissionProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-PROPS", "R4.3.1")
        self.setChildElementOptionalBooleanValue(element, "USES-END-TO-END-PROTECTION", com_spec.getUsesEndToEndProtection())

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        self.logger.debug("writeSenderReceiverInterface %s" % sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        self.writePortInterface(child_element, sr_interface)
        self.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        self.writeSenderReceiverInterfaceInvalidationPolicies(child_element, sr_interface)
        self.logger.warning("%s is marked removed in %s; not written", "META-DATA-ITEM-SETS", "R4.3.1")

    def writeSenderReceiverToSignalMapping(self, element: ET.Element, mapping: SenderReceiverToSignalMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-MAPPING")
        if mapping is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMMUNICATION-DIRECTION", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-GROUP-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-HANDLER-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "INTRODUCTION", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "SERVICE-INSTANCE-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "VARIATION-POINT", "R4.3.1")
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
        if senderToSignalTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
        signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
        if signalToReceiverTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeServiceDependency(self, element: ET.Element, dependency: ServiceDependency):
        self.writeIdentifiable(element, cast(Identifiable, dependency))
        self.writeServiceDependencyAssignedDataType(element, dependency)
        if dependency.getDiagnosticRelevance() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIAGNOSTIC-RELEVANCE", "R4.3.1")
        self.writeSymbolicNameProps(element, dependency)

    def writeSignalBasedMethodToISignalTriggeringMapping(self, element: ET.Element, mapping: SignalBasedMethodToISignalTriggeringMapping):
        self.logger.debug("Write SignalBasedMethodToISignalTriggeringMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CALL-SIGNAL-TRIGGERING-REF", mapping.getCallSignalTriggeringRef())
        if mapping.getMethodRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "METHOD-REF", "R4.3.1")
        self.setChildElementOptionalRefType(child_element, "RETURN-SIGNAL-TRIGGERING-REF", mapping.getReturnSignalTriggeringRef())

    def writeSoAdConfig(self, element: ET.Element, config: Optional[SoAdConfig]):
        if config is not None:
            child_element = ET.SubElement(element, "SO-AD-CONFIG")
            self.writeARObject(child_element, config)
            self.logger.warning("%s is marked removed in %s; not written", "CONNECTIONS", "R4.3.1")
            self.writeSoAdConfigConnectionBundles(child_element, config)
            self.writeSoAdConfigSocketAddresses(child_element, config)

    def writeSocketAddress(self, element: ET.Element, address: SocketAddress):
        child_element = ET.SubElement(element, "SOCKET-ADDRESS")
        self.writeIdentifiable(child_element, address)
        if address.getAllowedIPv6ExtHeadersRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALLOWED-I-PV-6-EXT-HEADERS-REF", "R4.3.1")
        if address.getAllowedTcpOptionsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALLOWED-TCP-OPTIONS-REF", "R4.3.1")
        self.writeSocketAddressApplicationEndpoint(child_element, address)
        self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", address.getConnectorRef())
        if cast(Integer, address.getDifferentiatedServiceField()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIFFERENTIATED-SERVICE-FIELD", "R4.3.1")
        if cast(Integer, address.getFlowLabel()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "FLOW-LABEL", "R4.3.1")
        self.writeSocketAddressMulticastConnectorRefs(child_element, address)
        if address.getPathMtuDiscoveryEnabled() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PATH-MTU-DISCOVERY-ENABLED", "R4.3.1")
        if cast(Integer, address.getPduCollectionMaxBufferSize()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PDU-COLLECTION-MAX-BUFFER-SIZE", "R4.3.1")
        if address.getPduCollectionTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PDU-COLLECTION-TIMEOUT", "R4.3.1")
        connections = address.getStaticSocketConnections()
        if len(connections) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "STATIC-SOCKET-CONNECTIONS", "R4.3.1")
        if address.getUdpChecksumHandling() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "UDP-CHECKSUM-HANDLING", "R4.3.1")

    def writeSomeipSdClientEventGroupTimingConfig(self, element: ET.Element, config: SomeipSdClientEventGroupTimingConfig):
        self.logger.debug("Write SomeipSdClientEventGroupTimingConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.writeRequestResponseDelay(child_element, config.getRequestResponseDelay())
        if config.getSubscribeEventgroupRetryDelay() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SUBSCRIBE-EVENTGROUP-RETRY-DELAY", "R4.3.1")
        if cast(Integer, config.getSubscribeEventgroupRetryMax()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SUBSCRIBE-EVENTGROUP-RETRY-MAX", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "TIME-TO-LIVE", cast(Integer, config.getTimeToLive()))

    def writeSomeipSdClientServiceInstanceConfig(self, element: ET.Element, config: SomeipSdClientServiceInstanceConfig):
        self.logger.debug("Write SomeipSdClientServiceInstanceConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setInitialSdDelayConfig(child_element, "INITIAL-FIND-BEHAVIOR", config.getInitialFindBehavior())
        if cast(Integer, config.getPriority()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PRIORITY", "R4.3.1")
        self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-FIND-TIME-TO-LIVE", cast(Integer, config.getServiceFindTimeToLive()))

    def writeSomeipSdServerServiceInstanceConfig(self, element: ET.Element, config: SomeipSdServerServiceInstanceConfig):
        self.logger.debug("Write SomeipSdServerServiceInstanceConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setInitialSdDelayConfig(child_element, "INITIAL-OFFER-BEHAVIOR", config.getInitialOfferBehavior())
        self.setChildElementOptionalTimeValue(child_element, "OFFER-CYCLIC-DELAY", config.getOfferCyclicDelay())
        if cast(Integer, config.getPriority()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PRIORITY", "R4.3.1")
        self.writeRequestResponseDelay(child_element, config.getRequestResponseDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-OFFER-TIME-TO-LIVE", cast(Integer, config.getServiceOfferTimeToLive()))

    def writeSomeipTpConfig(self, element: ET.Element, config: SomeipTpConfig):
        self.logger.debug("Write SomeipTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.logger.warning("%s is marked removed in %s; not written", "TP-CHANNELS", "R4.3.1")
        self.writeSomeipTpConfigTpConnections(child_element, config)

    def writeSomeipTpConnection(self, element: ET.Element, connection: SomeipTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "SOMEIP-TP-CONNECTION")
            self.writeARObject(child_element, connection)
            if connection.getTpChannelRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TP-CHANNEL-REF", "R4.3.1")
            self.setChildElementOptionalRefType(child_element, "TP-SDU-REF", connection.getTpSduRef())
            self.setChildElementOptionalRefType(child_element, "TRANSPORT-PDU-REF", connection.getTransportPduRef())

    def writeSwComponentType(self, element: ET.Element, sw_component: SwComponentType):
        self.writeIdentifiable(element, sw_component)
        self.writeSwComponentTypeSwComponentDocumentation(element, sw_component)
        self.writeSwComponentTypeConsistencyNeeds(element, sw_component)
        self.writeSwComponentTypePorts(element, sw_component)
        self.writeSwComponentTypePortGroups(element, sw_component)
        self.logger.warning("%s is marked removed in %s; not written", "SWC-MAPPING-CONSTRAINT-REFS", "R4.3.1")
        self.writeSwComponentTypeUnitGroups(element, sw_component)

    def writeSystem(self, element: ET.Element, system: System):
        self.logger.debug("Write System %s" % system.getShortName())
        child_element = ET.SubElement(element, "SYSTEM")
        self.writeARElement(child_element, cast(ARElement, system))
        self.writeSystemDocumentations(child_element, system)
        self.writeSystemClientIdDefinitionSetRefs(child_element, system)
        self.setChildElementOptionalEnumValue(child_element, "CONTAINER-I-PDU-HEADER-BYTE-ORDER", system.getContainerIPduHeaderByteOrder())
        self.setChildElementOptionalRevisionLabelString(child_element, "ECU-EXTRACT-VERSION", system.getEcuExtractVersion())
        self.writeSystemFibexElementRefs(child_element, system)
        self.logger.warning("%s is marked removed in %s; not written", "INTERPOLATION-ROUTINE-MAPPING-SET-REFS", "R4.3.1")
        self.writeSystemJ1939SharedAddressClusters(child_element, system)
        self.writeSystemMappings(child_element, system)
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-LENGTH", cast(Integer, system.getPncVectorLength()))
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-OFFSET", cast(Integer, system.getPncVectorOffset()))
        self.writeRootSwCompositionPrototype(child_element, system)
        self.logger.warning("%s is marked removed in %s; not written", "SW-CLUSTERS", "R4.3.1")
        self.setChildElementOptionalRevisionLabelString(child_element, "SYSTEM-VERSION", system.getSystemVersion())

    def writeSystemMapping(self, element: ET.Element, mapping: SystemMapping):
        self.logger.debug("Write SystemMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPINGS", "R4.3.1")
        self.writeSystemMappingApplicationPartitionToEcuPartitionMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "COM-MANAGEMENT-MAPPINGS", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "CRYPTO-SERVICE-MAPPINGS", "R4.3.1")
        self.writeSystemMappingDataMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "DDS-I-SIGNAL-TO-TOPIC-MAPPINGS", "R4.3.1")
        self.writeSystemMappingEcuResourceMappings(child_element, mapping)
        self.writeSystemMappingJ1939ControllerApplicationToJ1939NmNodeMappings(child_element, mapping)
        self.writeSystemMappingMappingConstraints(child_element, mapping)
        self.writeSystemMappingPncMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "PORT-ELEMENT-TO-COM-RESOURCE-MAPPINGS", "R4.3.1")
        self.writeSystemMappingResourceEstimations(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "RESOURCE-TO-APPLICATION-PARTITION-MAPPINGS", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "RTE-EVENT-SEPARATIONS", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "RTE-EVENT-TO-OS-TASK-PROXY-MAPPINGS", "R4.3.1")
        self.writeSystemMappingSignalPathConstraints(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPINGS", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "SOFTWARE-CLUSTER-TO-RESOURCE-MAPPINGS", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "SW-CLUSTER-MAPPINGS", "R4.3.1")
        self.writeSystemMappingSwImplMappings(child_element, mapping)
        self.writeSystemMappingSwMappings(child_element, mapping)
        self.writeSystemMappingSwcToApplicationPartitionMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-GROUP-TO-COM-RESOURCE-MAPPINGS", "R4.3.1")
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-TO-COM-RESOURCE-MAPPINGS", "R4.3.1")

    def writeTDEventFrameEthernet(self, element: ET.Element, event: "TDEventFrameEthernet"):
        self.writeTDEventCom(element, event)
        if event.getStaticSocketConnectionRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STATIC-SOCKET-CONNECTION-REF", "R4.3.1")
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

    def writeTagWithOptionalValue(self, element: ET.Element, tag: TagWithOptionalValue):
        if tag is not None:
            child_element = ET.SubElement(element, "TAG-WITH-OPTIONAL-VALUE")
            self.writeARObject(child_element, tag)
            self.setChildElementOptionalString(child_element, "KEY", tag.getKey())
            if tag.getSequenceOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SEQUENCE-OFFSET", "R4.3.1")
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
        if tp.getTcpRetransmissionTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-RETRANSMISSION-TIMEOUT", "R4.3.1")
        self.setTpPort(child_element, "TCP-TP-PORT", tp.getTcpTpPort())

    def writeTimingDescriptionEvent(self, element: ET.Element, event: TimingDescriptionEvent):
        self.writeIdentifiable(element, event)
        if event.getClockReferenceRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CLOCK-REFERENCE-REF", "R4.3.1")
        expression = event.getOccurrenceExpression()
        if expression is not None:
            self.writeTDEventOccurrenceExpression(ET.SubElement(element, "OCCURRENCE-EXPRESSION"), expression)

    def writeTimingDescriptionEventChain(self, element: ET.Element, chain: TimingDescriptionEventChain):
        self.writeIdentifiable(element, chain)
        if chain.getIsPipeliningPermitted() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IS-PIPELINING-PERMITTED", "R4.3.1")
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
            if event is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DISABLED-MODE-IREFS", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "START-ON-EVENT-REF", "R4.3.1")
            if event.getOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "OFFSET", "R4.3.1")
            self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())

    def writeTimingExtension(self, element: ET.Element, extension: TimingExtension):
        clocks = extension.getTimingClocks()
        if len(clocks) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "TIMING-CLOCKS", "R4.3.1")
        sync_accuracies = extension.getTimingClockSyncAccuracies()
        if len(sync_accuracies) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "TIMING-CLOCK-SYNC-ACCURACYS", "R4.3.1")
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
                else:
                    self.notImplemented("Unsupported TIMING-DESCRIPTIONS item <%s>" % type(description).__name__)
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

    def writeTopicContentOrMsrQuery(self, element: ET.Element, topic_content_or_msr_query: Optional[TopicContentOrMsrQuery]):
        if topic_content_or_msr_query is None:
            return
        msrQueryP1_value = topic_content_or_msr_query.getMsrQueryP1()
        if msrQueryP1_value is not None:
            self.writeMsrQueryP1(element, msrQueryP1_value)
        topicContent_value = topic_content_or_msr_query.getTopicContent()
        if topicContent_value is not None:
            if topicContent_value is not None:
                self.writeDocumentationBlockContent(element, topicContent_value.getBlockLevelContent(), write_ar_object=False)
                table_value = topicContent_value.getTable()
                if table_value is not None:
                    table_element = ET.SubElement(element, "TABLE")
                    self.writeTable(table_element, table_value)
                traceableTable_value = topicContent_value.getTraceableTable()
                if traceableTable_value is not None:
                    if traceableTable_value is not None:
                        self.logger.warning("%s is marked removed in %s; not written", "TRACEABLE-TABLE", "R4.3.1")

    def writeTransformerHardErrorEvent(self, element: ET.Element, event: TransformerHardErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TRANSFORMER-HARD-ERROR-EVENT")
            if event is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DISABLED-MODE-IREFS", "R4.3.1")
                self.logger.warning("%s is marked removed in %s; not written", "START-ON-EVENT-REF", "R4.3.1")
            self.writePOperationInAtomicSwcInstanceRef(child_element, event.getOperationIRef())
            required_trigger_iref = event.getRequiredTriggerIRef()
            if required_trigger_iref is not None:
                self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-TRIGGER-IREF", "R4.3.1")

    def writeUdpNmNode(self, element: ET.Element, nm_node: UdpNmNode):
        self.logger.debug("write UdpNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "UDP-NM-NODE")
        if nm_node is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLER-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORD-CLUSTER", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORDINATOR-ROLE", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-IF-ECU-REF", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-NODE-ID", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "NM-PASSIVE-MODE-ENABLED", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "RX-NM-PDU-REFS", "R4.3.1")
            self.logger.warning("%s is marked removed in %s; not written", "TX-NM-PDU-REFS", "R4.3.1")
        if nm_node.getAllNmMessagesKeepAwake() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALL-NM-MESSAGES-KEEP-AWAKE", "R4.3.1")
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeVariationPoint(self, element: ET.Element, variation_point: Optional[VariationPoint]):
        if variation_point is not None:
            child_element = ET.SubElement(element, "VARIATION-POINT")
            self.writeARObject(child_element, variation_point)
            short_label = variation_point.getShortLabel()
            if short_label is not None:
                label_element = ET.SubElement(child_element, "SHORT-LABEL")
                label_element.text = short_label.getValue()
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", variation_point.getDesc())
            self.setDocumentationBlock(child_element, "BLUEPRINT-CONDITION", variation_point.getBlueprintCondition())
            if variation_point.getFormalBlueprintGenerator() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "FORMAL-BLUEPRINT-GENERATOR", "R4.3.1")
            self.setConditionByFormula(child_element, variation_point.getSwSyscond())
            conditions = variation_point.getPostBuildVariantConditions()
            if len(conditions) > 0:
                conditions_element = ET.SubElement(child_element, "POST-BUILD-VARIANT-CONDITIONS")
                for condition in conditions:
                    self.writePostBuildVariantCondition(conditions_element, condition)
            self.writeSdg(child_element, variation_point.getSdg())

    # END GENERATED VERSION OVERRIDES
    def writeTopicContent(self, element: ET.Element, topic_content: Optional[TopicContent]):
        if topic_content is not None:
            self.writeDocumentationBlockContent(element, topic_content.getBlockLevelContent(), write_ar_object=False)
            table_value = topic_content.getTable()
            if table_value is not None:
                table_element = ET.SubElement(element, "TABLE")
                self.writeTable(table_element, table_value)
            traceableTable_value = topic_content.getTraceableTable()
            if traceableTable_value is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TRACEABLE-TABLE", "R4.3.1")
