"""AUTOSAR R23-11 writer."""

import xml.etree.cElementTree as ET
from typing import Optional, cast

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import SignalBasedMethodToISignalTriggeringMapping
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ExecutableEntity
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    DiagnosticEventInfoNeeds,
    DiagnosticEventNeeds,
    DiagnosticIoControlNeeds,
    DiagnosticOperationCycleNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DtcStatusChangeNotificationNeeds,
    ObdControlServiceNeeds,
    ObdInfoServiceNeeds,
    ObdMonitorServiceNeeds,
    ObdPidServiceNeeds,
    ObdRatioServiceNeeds,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import EOCExecutableEntityRefGroup
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticParameter
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucConfigurationClassAffection, EcucContainerDef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import EthGlobalTimeDomainProps
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import GlobalTimeEthMaster
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import NonqueuedSenderComSpec
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import RPortPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import SwcInternalBehavior
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import TimingEvent, TransformerHardErrorEvent
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ClientServerArrayElementMapping,
    ClientServerRecordElementMapping,
    ClientServerToSignalGroupMapping,
    DataMapping,
    SenderReceiverToSignalMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import CanFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import CouplingPort, EthernetCommunicationConnector
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import SocketConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import ConsumedServiceInstance, ProvidedServiceInstance
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import FlexrayCommunicationConnector
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import LinCommunicationConnector
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ttcan.TtcanCommunication import TtcanAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    SignalIPduReplication,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import CanNmNode, J1939NmNode, NmCluster, UdpNmEcu, UdpNmNode
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import CanTpChannel, LinTpConnection
from armodel.models.M2.MSR.DataDictionary.RecordLayout import SwRecordLayoutV
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR23_11(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R23-11.

    The base class implements the union of all releases. The generated overrides
    remove the members that R23-11 marks as removed.
    """

    def writeEcucConfigurationClassAffection(self, element: ET.Element, affection: Optional[EcucConfigurationClassAffection]):
        if affection is None:
            return
        child_element = ET.SubElement(element, "CONFIGURATION-CLASS-AFFECTION")
        self.writeARObject(child_element, affection)
        affected_refs = affection.getAffectedRefs()
        if len(affected_refs) > 0:
            refs_element = ET.SubElement(child_element, "AFFECTED-REFS")
            for affected_ref in affected_refs:
                ref_element = ET.SubElement(refs_element, "AFFECTED-REF")
                self.writeARObject(ref_element, affected_ref)
                base = affected_ref.getBase()
                if base is not None:
                    ref_element.attrib["BASE"] = base
                dest = affected_ref.getDest()
                if dest is not None:
                    ref_element.attrib["DEST"] = dest
                if affected_ref.value is not None:
                    ref_element.text = affected_ref.value
        if affection.getAffectionKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AFFECTION-KIND", "R23-11")

    def writeComFindServiceGrant(self, element: ET.Element, grant: ComFindServiceGrant):
        if grant is not None:
            child_element = ET.SubElement(element, "COM-FIND-SERVICE-GRANT")
            self.writeIdentifiable(child_element, grant)
            for tag in ("DESIGN-REF", "SERVICE-INSTANCE-REF"):
                self.logger.warning("%s is marked removed in %s; not written", tag, "R23-11")

    def writeComFindServiceGrantDesign(self, element: ET.Element, design: ComFindServiceGrantDesign):
        if design is not None:
            child_element = ET.SubElement(element, "COM-FIND-SERVICE-GRANT-DESIGN")
            self.writeARElement(child_element, design)
            self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-SERVICE-PORT-IREF", "R23-11")

    def writeClientServerArrayElementMapping(self, element: ET.Element, mapping: ClientServerArrayElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING")
            self.writeARObject(child_element, mapping)
            if mapping.getComplexTypeMapping() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "COMPLEX-TYPE-MAPPING", "R23-11")
            self.writeIndexedArrayElement(child_element, mapping.getIndexedArrayElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerRecordElementMapping(self, element: ET.Element, mapping: ClientServerRecordElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-RECORD-ELEMENT-MAPPING")
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-RECORD-ELEMENT-REF", mapping.getApplicationRecordElement())
            if mapping.getComplexTypeMapping() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "COMPLEX-TYPE-MAPPING", "R23-11")
            self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-RECORD-ELEMENT-REF", mapping.getImplementationRecordElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            for tag in (
                "APPLICATION-ERROR",
                "CLIENT-ID",
                "COMPOSITE-TYPE-MAPPINGS",
                "EMPTY-SIGNAL",
                "PRIMITIVE-TYPE-MAPPINGS",
                "SEQUENCE-COUNTER",
            ):
                self.logger.warning("%s is marked removed in %s; not written", tag, "R23-11")
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())

    # BEGIN GENERATED VERSION OVERRIDES
    def writeCanFrameTriggering(self, element: ET.Element, triggering: CanFrameTriggering):
        self.logger.debug("WRite CanFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "CAN-FRAME-TRIGGERING")
        if triggering is not None:
            self.logger.warning("%s is marked removed in %s; not written", "FRAME-PORT-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "FRAME-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PDU-TRIGGERINGS", "R23-11")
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
            props_element = ET.SubElement(child_element, "CAN-XL-FRAME-TRIGGERING-PROPS")
            self.setChildElementOptionalPositiveInteger(props_element, "ACCEPTANCE-FIELD", cast(Integer, props.getAcceptanceField()))
            self.setChildElementOptionalPositiveInteger(props_element, "PRIORITY-ID", cast(Integer, props.getPriorityId()))
            self.setChildElementOptionalPositiveInteger(props_element, "SDU-TYPE", cast(Integer, props.getSduType()))
            self.setChildElementOptionalPositiveInteger(props_element, "VCID", cast(Integer, props.getVcid()))
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "J-1939-REQUESTABLE", triggering.getJ1939requestable())
        self.setRxIdentifierRange(child_element, "RX-IDENTIFIER-RANGE", triggering.getRxIdentifierRange())
        self.setChildElementOptionalPositiveInteger(child_element, "RX-MASK", cast(Integer, triggering.getRxMask()))
        self.setChildElementOptionalPositiveInteger(child_element, "TX-MASK", cast(Integer, triggering.getTxMask()))

    def writeCanNmNode(self, element: ET.Element, nm_node: CanNmNode):
        self.logger.debug("write CanNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "CAN-NM-NODE")
        if nm_node is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLER-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORD-CLUSTER", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORDINATOR-ROLE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-IF-ECU-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-NODE-ID", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-PASSIVE-MODE-ENABLED", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "RX-NM-PDU-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "TX-NM-PDU-REFS", "R23-11")
        self.setChildElementOptionalBooleanValue(child_element, "ALL-NM-MESSAGES-KEEP-AWAKE", nm_node.getAllNmMessagesKeepAwake())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-FILTER-ENABLED", nm_node.getNmCarWakeUpFilterEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-RX-ENABLED", nm_node.getNmCarWakeUpRxEnabled())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-REDUCED-TIME", nm_node.getNmMsgReducedTime())
        nm_range_config = nm_node.getNmRangeConfig()
        if nm_range_config is not None:
            if nm_range_config is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NM-RANGE-CONFIG", "R23-11")
        self.writeVariationPointCapable(child_element, nm_node)

    def writeCanTpChannel(self, element: ET.Element, channel: CanTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "CAN-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "CHANNEL-ID", cast(Integer, channel.getChannelId()))
            channel_mode = channel.getChannelMode()
            if channel_mode is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CHANNEL-MODE", "R23-11")

    def writeConsumedServiceInstance(self, element: ET.Element, instance: ConsumedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "CONSUMED-SERVICE-INSTANCE")
            if instance is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CAPABILITY-RECORDS", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "MAJOR-VERSION", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "METHOD-ACTIVATION-ROUTING-GROUPS", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "ROUTING-GROUP-REFS", "R23-11")
            refs = instance.getAllowedServiceProviderRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "ALLOWED-SERVICE-PROVIDERS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "NETWORK-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "NETWORK-ENDPOINT-REF", ref)
            self.setChildElementOptionalBooleanValue(child_element, "AUTO-REQUIRE", instance.getAutoRequire())
            self.setSomeipServiceVersions(child_element, "BLOCKLISTED-VERSIONS", instance.getBlocklistedVersions())
            self.writeConsumedServiceInstanceConsumedEventGroups(child_element, instance)
            event_multicast_subscription_address_ref = instance.getEventMulticastSubscriptionAddressRef()
            if event_multicast_subscription_address_ref is not None:
                wrapper = ET.SubElement(child_element, "EVENT-MULTICAST-SUBSCRIPTION-ADDRESSS")
                cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", event_multicast_subscription_address_ref)
            self.setChildElementOptionalLiteral(child_element, "INSTANCE-IDENTIFIER", instance.getInstanceIdentifier())
            refs = instance.getLocalUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "LOCAL-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.setChildElementOptionalLiteral(child_element, "MINOR-VERSION", instance.getMinorVersion())
            self.setChildElementOptionalRefType(child_element, "PROVIDED-SERVICE-INSTANCE-REF", instance.getProvidedServiceInstanceRef())
            refs = instance.getRemoteUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "REMOTE-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.writeSdClientConfig(child_element, instance.getSdClientConfig())
            sd_client_timer_config_ref = instance.getSdClientTimerConfigRef()
            if sd_client_timer_config_ref is not None:
                wrapper = ET.SubElement(child_element, "SD-CLIENT-TIMER-CONFIGS")
                cond_tag = ET.SubElement(wrapper, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG-REF", sd_client_timer_config_ref)
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-IDENTIFIER", instance.getServiceIdentifier())
            self.setChildElementOptionalLiteral(child_element, "VERSION-DRIVEN-FIND-BEHAVIOR", instance.getVersionDrivenFindBehavior())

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
            props_element = ET.SubElement(child_element, "MAC-SEC-PROPSS")
            for props in props_list:
                self.writeMacSecProps(props_element, props)
        self.setChildElementOptionalLiteral(child_element, "PHYSICAL-LAYER-TYPE", port.getPhysicalLayerType())
        _inline_props = port.getPlcaProps()
        if _inline_props is not None:
            child_element = ET.SubElement(child_element, "PLCA-PROPS")
            self.writeARObject(child_element, _inline_props)
            if cast(Integer, _inline_props.getPlcaLocalNodeId()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "PLCA-LOCAL-NODE-ID", "R23-11")
            if cast(Integer, _inline_props.getPlcaMaxBurstCount()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "PLCA-MAX-BURST-COUNT", "R23-11")
            if cast(Integer, _inline_props.getPlcaMaxBurstTimer()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "PLCA-MAX-BURST-TIMER", "R23-11")
        refs = port.getPncMappingRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "PNC-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "PNC-MAPPING-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "RECEIVE-ACTIVITY", port.getReceiveActivity())
        self.writeCouplingPortVlanMemberships(child_element, port)
        self.setChildElementOptionalRefType(child_element, "VLAN-MODIFIER-REF", port.getVlanModifierRef())
        self.setChildElementOptionalRefType(child_element, "WAKEUP-SLEEP-ON-DATALINE-CONFIG-REF", port.getWakeupSleepOnDatalineConfigRef())
        self.writeVariationPointCapable(child_element, port)

    def writeDataMapping(self, element: ET.Element, mapping: DataMapping):
        self.writeARObject(element, mapping)
        if mapping.getCommunicationDirection() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMMUNICATION-DIRECTION", "R23-11")
        event_group_refs = mapping.getEventGroupRefs()
        if len(event_group_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-GROUP-REFS", "R23-11")
        event_handler_refs = mapping.getEventHandlerRefs()
        if len(event_handler_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-HANDLER-REFS", "R23-11")
        self.setDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
        service_instance_refs = mapping.getServiceInstanceRefs()
        if len(service_instance_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "SERVICE-INSTANCE-REFS", "R23-11")
        self.writeVariationPoint(element, mapping.getVariationPoint())

    def writeDiagnosticEventInfoNeeds(self, element: ET.Element, needs: DiagnosticEventInfoNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-INFO-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        if needs.getDtcKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DTC-KIND", "R23-11")
        self.setChildElementOptionalPositiveInteger(child_element, "OBD-DTC-NUMBER", cast(Integer, needs.getObdDtcNumber()))
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))

    def writeDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        refs = needs.getDeferringFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "DEFERRING-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "DEFERRING-FID-REF", ref)
        self.writeDiagEventDebounceAlgorithm(child_element, needs)
        self.setChildElementOptionalRefType(child_element, "INHIBITING-FID-REF", needs.getInhibitingFidRef())
        refs = needs.getInhibitingSecondaryFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "INHIBITING-SECONDARY-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "INHIBITING-SECONDARY-FID-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "PRESTORED-FREEZEFRAME-STORED-IN-NVM", needs.getPrestoredFreezeframeStoredInNvm())
        if cast(Integer, needs.getUdsDtcNumber()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "UDS-DTC-NUMBER", "R23-11")
        self.setChildElementOptionalBooleanValue(child_element, "USES-MONITOR-DATA", needs.getUsesMonitorData())

    def writeDiagnosticIoControlNeeds(self, element: ET.Element, needs: DiagnosticIoControlNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        self.setChildElementOptionalRefType(child_element, "CURRENT-VALUE-REF", needs.getCurrentValueRef())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE-SUPPORTED", needs.getFreezeCurrentStateSupported())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT-SUPPORTED", needs.getResetToDefaultSupported())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT-SUPPORTED", needs.getShortTermAdjustmentSupported())

    def writeDiagnosticOperationCycleNeeds(self, element: ET.Element, needs: DiagnosticOperationCycleNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-OPERATION-CYCLE-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        self.setChildElementOptionalLiteral(child_element, "OPERATION-CYCLE", needs.getOperationCycle())

    def writeDiagnosticParameter(self, element: ET.Element, parameter: DiagnosticParameter):
        child_element = ET.SubElement(element, "DIAGNOSTIC-PARAMETER")
        if parameter is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BIT-OFFSET", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DATA-ELEMENTS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-SIZE", "R23-11")
        ident = parameter.getIdent()
        if ident is not None:
            self.writeDiagnosticParameterIdent(child_element, ident)
        supportInfo_value = parameter.getSupportInfo()
        if supportInfo_value is not None:
            self.writeDiagnosticParameterSupportInfo(child_element, supportInfo_value)
        self.writeVariationPointCapable(child_element, parameter)

    def writeDiagnosticRoutineNeeds(self, element: ET.Element, needs: DiagnosticRoutineNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-NEEDS")
        self.logger.debug("write DiagnosticRoutineNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        self.setChildElementOptionalEnumValue(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType())
        if cast(Integer, needs.getRidNumber()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RID-NUMBER", "R23-11")

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self.setChildElementOptionalEnumValue(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess())
        if cast(Integer, needs.getDidNumber()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DID-NUMBER", "R23-11")
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self.setChildElementOptionalEnumValue(child_element, "PROCESSING-STYLE", needs.getProcessingStyle())

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        if needs.getDtcFormatType() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DTC-FORMAT-TYPE", "R23-11")
        self.setChildElementOptionalEnumValue(child_element, "NOTIFICATION-TIME", needs.getNotificationTime())

    def writeEOCExecutableEntityRefGroup(self, element: ET.Element, group: EOCExecutableEntityRefGroup):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF-GROUP")
        if group is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DIRECT-SUCCESSOR-REFS", "R23-11")
        self.setChildElementOptionalLiteral(child_element, "LET-DATA-EXCHANGE-PARADIGM", group.getLetDataExchangeParadigm())
        let_interval_refs = group.getLetIntervalRefs()
        if len(let_interval_refs) > 0:
            refs_tag = ET.SubElement(child_element, "LET-INTERVAL-REFS")
            for let_interval_ref in let_interval_refs:
                self.setChildElementOptionalRefType(refs_tag, "LET-INTERVAL-REF", let_interval_ref)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-CYCLE-REPETITIONS", cast(Integer, group.getMaxCycleRepetitions()))
        self.setChildElementOptionalIntegerValue(child_element, "MAX-CYCLES", group.getMaxCycles())
        self.setChildElementOptionalIntegerValue(child_element, "MAX-SLOTS", group.getMaxSlots())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-SLOTS-PER-CYCLE", cast(Integer, group.getMaxSlotsPerCycle()))
        nested_element_refs = group.getNestedElementRefs()
        if len(nested_element_refs) > 0:
            refs_tag = ET.SubElement(child_element, "NESTED-ELEMENT-REFS")
            for nested_element_ref in nested_element_refs:
                self.setChildElementOptionalRefType(refs_tag, "NESTED-ELEMENT-REF", nested_element_ref)
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, group.getSuccessorRefs())
        self.setChildElementOptionalRefType(child_element, "TRIGGERING-EVENT-REF", group.getTriggeringEventRef())

    def writeEcucContainerDef(self, element: ET.Element, container_def: EcucContainerDef):
        self.writeEcucDefinitionElement(element, container_def)
        self.setEcucDestinationUriRefs(element, container_def.getDestinationUriRefs())
        self.writeEcucMultiplicityConfigurationClasses(element, container_def.getMultiplicityConfigClasses())
        self.setChildElementOptionalString(element, "ORIGIN", container_def.getOrigin())
        if container_def.getPostBuildChangeable() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "POST-BUILD-CHANGEABLE", "R23-11")
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", container_def.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", container_def.getRequiresIndex())

    def writeEthGlobalTimeDomainProps(self, element: ET.Element, props: EthGlobalTimeDomainProps):
        self.writeAbstractGlobalTimeDomainProps(element, props)
        crc_flags = props.getCrcFlags()
        if crc_flags is not None:
            crc_flags_element = ET.SubElement(element, "CRC-FLAGS")
            self.writeARObject(crc_flags_element, crc_flags)
            if crc_flags.getCrcCorrectionField() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-CORRECTION-FIELD", "R23-11")
            if crc_flags.getCrcDomainNumber() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-DOMAIN-NUMBER", "R23-11")
            if crc_flags.getCrcMessageLength() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-MESSAGE-LENGTH", "R23-11")
            if crc_flags.getCrcPreciseOriginTimestamp() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-PRECISE-ORIGIN-TIMESTAMP", "R23-11")
            if crc_flags.getCrcSequenceId() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-SEQUENCE-ID", "R23-11")
            if crc_flags.getCrcSourcePortIdentity() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CRC-SOURCE-PORT-IDENTITY", "R23-11")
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

    def writeEthernetCommunicationConnector(self, element: ET.Element, connector: EthernetCommunicationConnector):
        self.logger.debug("Write EthernetCommunicationConnector %s" % connector.getShortName())
        if connector is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMM-CONTROLLER-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "ECU-COMM-PORT-INSTANCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "R23-11")
        self.setChildElementOptionalRefType(element, "ETH-IP-PROPS-REF", connector.getEthIpPropsRef())
        self.setChildElementOptionalPositiveInteger(element, "MAXIMUM-TRANSMISSION-UNIT", cast(Integer, connector.getMaximumTransmissionUnit()))
        self.setChildElementOptionalPositiveInteger(element, "NEIGHBOR-CACHE-SIZE", cast(Integer, connector.getNeighborCacheSize()))
        self.setChildElementOptionalBooleanValue(element, "PATH-MTU-ENABLED", connector.getPathMtuEnabled())
        self.setChildElementOptionalTimeValue(element, "PATH-MTU-TIMEOUT", connector.getPathMtuTimeout())

    def writeExecutableEntity(self, element: ET.Element, entity: ExecutableEntity):
        self.writeIdentifiable(element, entity)
        self.writeActivationReasons(element, entity)
        if entity is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-ENTER-EXCLUSIVE-AREA-REFS", "R23-11")
        self.writeExclusiveAreaNestingOrderRefs(element, entity)
        self.setChildElementOptionalTimeValue(element, "MINIMUM-START-INTERVAL", entity.getMinimumStartInterval())
        self.setChildElementOptionalLiteral(element, "REENTRANCY-LEVEL", entity.getReentrancyLevel())
        if entity is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RUNS-INSIDE-EXCLUSIVE-AREA-REFS", "R23-11")
        self.setChildElementOptionalRefType(element, "SW-ADDR-METHOD-REF", entity.getSwAddrMethodRef())

    def writeFlexrayCommunicationConnector(self, element: ET.Element, connector: FlexrayCommunicationConnector):
        self.logger.debug("Write FlexrayCommunicationConnector %s" % connector.getShortName())
        if connector is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMM-CONTROLLER-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "ECU-COMM-PORT-INSTANCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "R23-11")
        self.setChildElementOptionalFloatValue(element, "NM-READY-SLEEP-TIME", connector.getNmReadySleepTime())
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-CHANNEL", connector.getWakeUpChannel())

    def writeGlobalTimeEthMaster(self, element: ET.Element, master: GlobalTimeEthMaster):
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())
        self.setChildElementOptionalTimeValue(element, "HOLD-OVER-TIME", master.getHoldOverTime())
        sub_tlv_config = master.getSubTlvConfig()
        if sub_tlv_config is not None:
            sub_tlv_config_element = ET.SubElement(element, "SUB-TLV-CONFIG")
            self.writeARObject(sub_tlv_config_element, sub_tlv_config)
            if sub_tlv_config.getOfsSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "OFS-SUB-TLV", "R23-11")
            if sub_tlv_config.getStatusSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "STATUS-SUB-TLV", "R23-11")
            if sub_tlv_config.getTimeSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TIME-SUB-TLV", "R23-11")
            if sub_tlv_config.getUserDataSubTlv() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "USER-DATA-SUB-TLV", "R23-11")

    def writeISignalIPdu(self, element: ET.Element, ipdu: ISignalIPdu):
        self.logger.debug("ISignalIPdu %s" % ipdu.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-I-PDU")
        self.writeIPdu(child_element, ipdu)
        self.setISignalIPduIPduTimingSpecification(child_element, ipdu.getIPduTimingSpecification())
        self.writeISignalToPduMappings(child_element, ipdu)
        counter = ipdu.getPduCounter()
        if counter is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PDU-COUNTERS", "R23-11")
        replication = ipdu.getPduReplication()
        if replication is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PDU-REPLICATIONS", "R23-11")
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", ipdu.getUnusedBitPattern())

    def writeJ1939NmNode(self, element: ET.Element, nm_node: J1939NmNode):
        self.logger.debug("write J1939NmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-NODE")
        if nm_node is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLER-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORD-CLUSTER", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORDINATOR-ROLE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-IF-ECU-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-NODE-ID", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-PASSIVE-MODE-ENABLED", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "RX-NM-PDU-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "TX-NM-PDU-REFS", "R23-11")
        self.setChildElementOptionalLiteral(child_element, "ADDRESS-CONFIGURATION-CAPABILITY", nm_node.getAddressConfigurationCapability())
        self.writeJ1939NodeName(child_element, nm_node.getNodeName())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeLinCommunicationConnector(self, element: ET.Element, connector: LinCommunicationConnector):
        self.logger.debug("Write LinCommunicationConnector %s" % connector.getShortName())
        if connector is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMM-CONTROLLER-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "ECU-COMM-PORT-INSTANCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "R23-11")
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
        self.setChildElementOptionalBooleanValue(element, "SCHEDULE-CHANGE-NEXT-TIME-BASE", connector.getScheduleChangeNextTimeBase())

    def writeLinTpConnection(self, element: ET.Element, connection: LinTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "LIN-TP-CONNECTION")
            if connection is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IDENT", "R23-11")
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

    def writeNmCluster(self, element: ET.Element, cluster: NmCluster):
        self.logger.debug("Write NmCluster <%s>" % cluster.getShortName())
        self.writeIdentifiable(element, cluster, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", cluster.getCommunicationClusterRef())
        if cluster.getNmChannelId() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NM-CHANNEL-ID", "R23-11")
        self.setChildElementOptionalBooleanValue(element, "NM-CHANNEL-SLEEP-MASTER", cluster.getNmChannelSleepMaster())
        self.writeNmClusterNmNodes(element, cluster)
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-DETECTION-ENABLED", cluster.getNmNodeDetectionEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-ID-ENABLED", cluster.getNmNodeIdEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-PNC-PARTICIPATION", cluster.getNmPncParticipation())
        self.setChildElementOptionalBooleanValue(element, "NM-REPEAT-MSG-IND-ENABLED", cluster.getNmRepeatMsgIndEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-SYNCHRONIZING-NETWORK", cluster.getNmSynchronizingNetwork())
        self.setChildElementOptionalPositiveInteger(element, "PNC-CLUSTER-VECTOR-LENGTH", cast(Integer, cluster.getPncClusterVectorLength()))

    def writeNonqueuedSenderComSpec(self, element: ET.Element, com_spec: NonqueuedSenderComSpec):
        child_element = ET.SubElement(element, "NONQUEUED-SENDER-COM-SPEC")
        if com_spec is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMPOSITE-NETWORK-REPRESENTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DATA-ELEMENT-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-OUT-OF-RANGE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NETWORK-REPRESENTATION", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-ACKNOWLEDGE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-PROPS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "USES-END-TO-END-PROTECTION", "R23-11")
        self.setDataFilter(child_element, "DATA-FILTER", com_spec.getDataFilter())
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())

    def writeObdControlServiceNeeds(self, element: ET.Element, needs: ObdControlServiceNeeds):
        ET.SubElement(element, "OBD-CONTROL-SERVICE-NEEDS")
        self.logger.debug("write ObdControlServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")

    def writeObdInfoServiceNeeds(self, element: ET.Element, needs: ObdInfoServiceNeeds):
        ET.SubElement(element, "OBD-INFO-SERVICE-NEEDS")
        self.logger.debug("write ObdInfoServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")

    def writeObdMonitorServiceNeeds(self, element: ET.Element, needs: ObdMonitorServiceNeeds):
        child_element = ET.SubElement(element, "OBD-MONITOR-SERVICE-NEEDS")
        self.logger.debug("write ObdMonitorServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        self.setChildElementOptionalRefType(child_element, "APPLICATION-DATA-TYPE-REF", needs.getApplicationDataTypeRef())
        self.setChildElementOptionalRefType(child_element, "EVENT-NEEDS-REF", needs.getEventNeedsRef())
        self.setChildElementOptionalPositiveInteger(child_element, "UNIT-AND-SCALING-ID", cast(Integer, needs.getUnitAndScalingId()))
        self.setChildElementOptionalLiteral(child_element, "UPDATE-KIND", needs.getUpdateKind())

    def writeObdPidServiceNeeds(self, element: ET.Element, needs: ObdPidServiceNeeds):
        ET.SubElement(element, "OBD-PID-SERVICE-NEEDS")
        self.logger.debug("write ObdPidServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")

    def writeObdRatioServiceNeeds(self, element: ET.Element, needs: ObdRatioServiceNeeds):
        child_element = ET.SubElement(element, "OBD-RATIO-SERVICE-NEEDS")
        self.logger.debug("write ObdRatioServiceNeeds %s" % needs.getShortName())
        if needs is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AUDIENCES", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DIAG-REQUIREMENT", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SECURITY-ACCESS-LEVEL", "R23-11")
        self.setChildElementOptionalLiteral(child_element, "CONNECTION-TYPE", needs.getConnectionType())
        self.setChildElementOptionalRefType(child_element, "RATE-BASED-MONITORED-EVENT-REF", needs.getRateBasedMonitoredEventRef())
        self.setChildElementOptionalRefType(child_element, "USED-FID-REF", needs.getUsedFidRef())

    def writeProvidedServiceInstance(self, element: ET.Element, instance: ProvidedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "PROVIDED-SERVICE-INSTANCE")
            if instance is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CAPABILITY-RECORDS", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "MAJOR-VERSION", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "METHOD-ACTIVATION-ROUTING-GROUPS", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "ROUTING-GROUP-REFS", "R23-11")
            self.writeProvidedServiceInstanceEventHandlers(child_element, instance)
            self.setChildElementOptionalPositiveInteger(child_element, "INSTANCE-IDENTIFIER", instance.getInstanceIdentifier())
            self.setChildElementOptionalPositiveInteger(child_element, "LOAD-BALANCING-PRIORITY", instance.getLoadBalancingPriority())
            self.setChildElementOptionalPositiveInteger(child_element, "LOAD-BALANCING-WEIGHT", instance.getLoadBalancingWeight())
            refs = instance.getLocalUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "LOCAL-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.setChildElementOptionalPositiveInteger(child_element, "MINOR-VERSION", instance.getMinorVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", instance.getPriority())
            refs = instance.getRemoteMulticastSubscriptionAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "REMOTE-MULTICAST-SUBSCRIPTION-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            refs = instance.getRemoteUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "REMOTE-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.writeSdServerConfig(child_element, instance.getSdServerConfig())
            timer_config_ref = instance.getSdServerTimerConfigRef()
            if timer_config_ref is not None:
                wrapper = ET.SubElement(child_element, "SD-SERVER-TIMER-CONFIGS")
                cond_tag = ET.SubElement(wrapper, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG-REF", timer_config_ref)
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-IDENTIFIER", instance.getServiceIdentifier())

    def writeRPortPrototype(self, ports_tag: ET.Element, prototype: RPortPrototype):
        self.logger.debug("write RPortPrototype %s" % prototype.getShortName())
        prototype_tag = ET.SubElement(ports_tag, "R-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        if prototype is not None:
            self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-COM-SPECS", "R23-11")
        self.setChildElementOptionalBooleanValue(prototype_tag, "MAY-BE-UNCONNECTED", prototype.getMayBeUnconnected())
        self.setChildElementOptionalRefType(prototype_tag, "REQUIRED-INTERFACE-TREF", prototype.getRequiredInterfaceTRef())
        if prototype is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CLIENT-SERVER-ANNOTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "DELEGATED-PORT-ANNOTATION", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "IO-HW-ABSTRACTION-SERVER-ANNOTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "MODE-PORT-ANNOTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NV-DATA-PORT-ANNOTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-PORT-ANNOTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SENDER-RECEIVER-ANNOTATIONS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "TRIGGER-PORT-ANNOTATIONS", "R23-11")

    def writeSenderReceiverToSignalMapping(self, element: ET.Element, mapping: SenderReceiverToSignalMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-MAPPING")
        if mapping is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COMMUNICATION-DIRECTION", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-GROUP-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "EVENT-HANDLER-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "INTRODUCTION", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "SERVICE-INSTANCE-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "VARIATION-POINT", "R23-11")
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
        if senderToSignalTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
        signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
        if signalToReceiverTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeSignalBasedMethodToISignalTriggeringMapping(self, element: ET.Element, mapping: SignalBasedMethodToISignalTriggeringMapping):
        self.logger.debug("Write SignalBasedMethodToISignalTriggeringMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        if mapping.getCallSignalTriggeringRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CALL-SIGNAL-TRIGGERING-REF", "R23-11")
        if mapping.getMethodRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "METHOD-REF", "R23-11")
        if mapping.getReturnSignalTriggeringRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RETURN-SIGNAL-TRIGGERING-REF", "R23-11")

    def writeSignalIPduReplication(self, element: ET.Element, replication: SignalIPduReplication):
        self.logger.debug("Write SignalIPduReplication")
        child_element = ET.SubElement(element, "SIGNAL-I-PDU-REPLICATION")
        self.writeARObject(child_element, replication)
        self.setChildElementOptionalIntegerValue(child_element, "PDU-REPLICATION-VOTING", replication.getPduReplicationVoting())
        replica_refs = replication.getReplicaPdusRefs()
        if len(replica_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "REPLICA-PDUS-REFS", "R23-11")

    def writeSocketConnection(self, element: ET.Element, connection: SocketConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "SOCKET-CONNECTION")
            if connection.getAllowedIPv6ExtHeadersRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "ALLOWED-I-PV-6-EXT-HEADERS-REF", "R23-11")
            if connection.getAllowedTcpOptionsRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "ALLOWED-TCP-OPTIONS-REF", "R23-11")
            self.setChildElementOptionalBooleanValue(child_element, "CLIENT-IP-ADDR-FROM-CONNECTION-REQUEST", connection.getClientIpAddrFromConnectionRequest())
            self.setChildElementOptionalBooleanValue(child_element, "CLIENT-PORT-FROM-CONNECTION-REQUEST", connection.getClientPortFromConnectionRequest())
            self.setChildElementOptionalRefType(child_element, "CLIENT-PORT-REF", connection.getClientPortRef())
            self.setSocketConnectionPdus(child_element, "PDUS", connection.getPdus())
            self.setChildElementOptionalPositiveInteger(child_element, "PDU-COLLECTION-MAX-BUFFER-SIZE", cast(Integer, connection.getPduCollectionMaxBufferSize()))
            self.setChildElementOptionalTimeValue(child_element, "PDU-COLLECTION-TIMEOUT", connection.getPduCollectionTimeout())
            self.setChildElementOptionalLiteral(child_element, "RUNTIME-IP-ADDRESS-CONFIGURATION", connection.getRuntimeIpAddressConfiguration())
            self.setChildElementOptionalLiteral(child_element, "RUNTIME-PORT-CONFIGURATION", connection.getRuntimePortConfiguration())
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", connection.getShortLabel())

    def writeSwRecordLayoutV(self, element: ET.Element, layout_v: SwRecordLayoutV):
        if layout_v is not None:
            child_element = ET.SubElement(element, "SW-RECORD-LAYOUT-V")
            self.writeARObject(child_element, layout_v)
            self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", layout_v.getShortLabel())
            if layout_v.getCategory() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CATEGORY", "R23-11")
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", layout_v.getDesc())
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", layout_v.getBaseTypeRef())
            self.setChildElementOptionalAxisIndexType(child_element, "SW-RECORD-LAYOUT-V-AXIS", layout_v.getSwRecordLayoutVAxis())
            self.setChildElementOptionalNameToken(child_element, "SW-RECORD-LAYOUT-V-PROP", layout_v.getSwRecordLayoutVProp())
            self.setChildElementOptionalNameTokens(child_element, "SW-RECORD-LAYOUT-V-INDEX", layout_v.getSwRecordLayoutVIndex())
            self.setChildElementOptionalRefType(child_element, "SW-GENERIC-AXIS-PARAM-TYPE-REF", layout_v.getSwGenericAxisParamTypeRef())
            self.setChildElementOptionalIntegerValue(child_element, "SW-RECORD-LAYOUT-V-FIX-VALUE", layout_v.getSwRecordLayoutVFixValue())

    def writeSwcInternalBehavior(self, element: ET.Element, behavior: SwcInternalBehavior):
        self.logger.debug("writeSwInternalBehavior %s" % behavior.getShortName())
        child_element = ET.SubElement(element, "SWC-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)
        self.writeSwcInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorEvents(child_element, behavior)
        self.writeSwcInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeSwcInternalBehaviorExplicitInterRunnableVariables(child_element, behavior)
        if behavior.getHandleTerminationAndRestart() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-TERMINATION-AND-RESTART", "R23-11")
        self.writeSwcInternalBehaviorImplicitInterRunnableVariables(child_element, behavior)
        self.writeIncludedDataTypeSets(child_element, behavior.getIncludedDataTypeSets())
        self.writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(child_element, behavior)
        self.writeSwcInternalBehaviorInstantiationDataDefProps(child_element, behavior)
        self.writeSwcInternalBehaviorPerInstanceMemories(child_element, behavior)
        self.setSwcInternalBehaviorParameterDataPrototypes(child_element, "PER-INSTANCE-PARAMETERS", behavior.getPerInstanceParameters())
        self.writeSwcInternalBehaviorPortAPIOptions(child_element, behavior)
        self.writeSwcInternalBehaviorRunnables(child_element, behavior)
        self.writeSwcInternalBehaviorServiceDependencies(child_element, behavior)
        self.setSwcInternalBehaviorParameterDataPrototypes(child_element, "SHARED-PARAMETERS", behavior.getSharedParameters())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-MULTIPLE-INSTANTIATION", behavior.getSupportsMultipleInstantiation())
        self.writeSwcInternalBehaviorVariationPointProxies(child_element, behavior)

    def writeTimingEvent(self, element: ET.Element, event: TimingEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TIMING-EVENT")
            if event is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DISABLED-MODE-IREFS", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "START-ON-EVENT-REF", "R23-11")
            self.setChildElementOptionalTimeValue(child_element, "OFFSET", event.getOffset())
            self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())

    def writeTransformerHardErrorEvent(self, element: ET.Element, event: TransformerHardErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TRANSFORMER-HARD-ERROR-EVENT")
            if event is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DISABLED-MODE-IREFS", "R23-11")
                self.logger.warning("%s is marked removed in %s; not written", "START-ON-EVENT-REF", "R23-11")
            self.writePOperationInAtomicSwcInstanceRef(child_element, event.getOperationIRef())
            required_trigger_iref = event.getRequiredTriggerIRef()
            if required_trigger_iref is not None:
                iref_element = ET.SubElement(child_element, "REQUIRED-TRIGGER-IREF")
                self.writeARObject(iref_element, required_trigger_iref)
                self.setChildElementOptionalRefType(iref_element, "CONTEXT-R-PORT-REF", required_trigger_iref.getContextRPortRef())
                self.setChildElementOptionalRefType(iref_element, "TARGET-TRIGGER-REF", required_trigger_iref.getTargetTriggerRef())

    def writeUdpNmEcu(self, element: ET.Element, ecu: UdpNmEcu):
        if ecu is not None:
            ET.SubElement(element, "UDP-NM-ECU")
            if ecu.getNmSynchronizationPointEnabled() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NM-SYNCHRONIZATION-POINT-ENABLED", "R23-11")

    def writeUdpNmNode(self, element: ET.Element, nm_node: UdpNmNode):
        self.logger.debug("write UdpNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "UDP-NM-NODE")
        if nm_node is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLER-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORD-CLUSTER", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-COORDINATOR-ROLE", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-IF-ECU-REF", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-NODE-ID", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "NM-PASSIVE-MODE-ENABLED", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "RX-NM-PDU-REFS", "R23-11")
            self.logger.warning("%s is marked removed in %s; not written", "TX-NM-PDU-REFS", "R23-11")
        self.setChildElementOptionalBooleanValue(child_element, "ALL-NM-MESSAGES-KEEP-AWAKE", nm_node.getAllNmMessagesKeepAwake())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.writeVariationPointCapable(child_element, nm_node)

    # END GENERATED VERSION OVERRIDES
