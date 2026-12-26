"""AUTOSAR R23-11 writer."""

import xml.etree.ElementTree as ET
from typing import Optional, cast

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import IcmpRule, Ipv4Rule, Ipv6Rule
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import SignalBasedMethodToISignalTriggeringMapping
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ExecutableEntity
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    DiagnosticEventInfoNeeds,
    DiagnosticEventNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DtcStatusChangeNotificationNeeds,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucConfigurationClassAffection,
    EcucContainerDef,
    EcucParamConfContainerDef,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import EthGlobalTimeDomainProps
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (
    GlobalTimeEthMaster,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import SwcInternalBehavior
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ClientServerArrayElementMapping,
    ClientServerRecordElementMapping,
    ClientServerToSignalGroupMapping,
    ClientServerToSignalMapping,
    DataMapping,
    SenderRecArrayTypeMapping,
    SenderReceiverCompositeElementToSignalMapping,
    SenderReceiverToSignalGroupMapping,
    SenderReceiverToSignalMapping,
    SenderRecRecordTypeMapping,
    TriggerToSignalMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.CddSupport import UserDefinedCommunicationController
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    CouplingPort,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import SocketConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    SignalIPduReplication,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import (
    CanNmNode,
    NmCluster,
    UdpNmEcu,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import CanTpChannel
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

    def writeComFindServiceGrant(self, element: ET.Element, grant: ComFindServiceGrant):
        if grant is not None:
            child_element = ET.SubElement(element, "COM-FIND-SERVICE-GRANT")
            self.writeIdentifiable(child_element, grant)

    def writeComFindServiceGrantDesign(self, element: ET.Element, design: ComFindServiceGrantDesign):
        if design is not None:
            child_element = ET.SubElement(element, "COM-FIND-SERVICE-GRANT-DESIGN")
            self.writeARElement(child_element, design)

    def writeClientServerArrayElementMapping(self, element: ET.Element, mapping: ClientServerArrayElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING")
            self.writeARObject(child_element, mapping)
            self.writeIndexedArrayElement(child_element, mapping.getIndexedArrayElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerRecordElementMapping(self, element: ET.Element, mapping: ClientServerRecordElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-RECORD-ELEMENT-MAPPING")
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-RECORD-ELEMENT-REF", mapping.getApplicationRecordElement())
            self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-RECORD-ELEMENT-REF", mapping.getImplementationRecordElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R23-11
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())

    def writeIcmpRule(self, element: ET.Element, rule: Optional[IcmpRule]):
        """
        Writer for AUTOSAR versions:
          - R23-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalPositiveInteger(element, "CODE", rule.getCode())
            self.setChildElementOptionalPositiveInteger(element, "TYPE", rule.getType())

    def writeIpv4Rule(self, element: ET.Element, rule: Optional[Ipv4Rule]):
        """
        Writer for AUTOSAR versions:
          - R23-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalLiteral(element, "DESTINATION-IP-ADDRESS", rule.getDestinationIpAddress())
            self.setChildElementOptionalLiteral(element, "DESTINATION-NETWORK-MASK", rule.getDestinationNetworkMask())
            self.setChildElementOptionalPositiveInteger(element, "DIFFERENTIATED-SERVICE-CODE-POINT", rule.getDifferentiatedServiceCodePoint())
            self.setChildElementOptionalBooleanValue(element, "DO-NOT-FRAGMENT", rule.getDoNotFragment())
            self.setChildElementOptionalPositiveInteger(element, "EXPLICIT-CONGESTION-NOTIFICATION", rule.getExplicitCongestionNotification())
            icmpRule_value = rule.getIcmpRule()
            if icmpRule_value is not None:
                icmp_rule_tag = ET.SubElement(element, "ICMP-RULE")
                self.writeIcmpRule(icmp_rule_tag, icmpRule_value)
            self.setChildElementOptionalPositiveInteger(element, "INTERNET-HEADER-LENGTH", rule.getInternetHeaderLength())
            self.setChildElementOptionalBooleanValue(element, "MORE-FRAGMENTS", rule.getMoreFragments())
            self.setChildElementOptionalPositiveInteger(element, "PROTOCOL", rule.getProtocol())
            self.setChildElementOptionalLiteral(element, "SOURCE-IP-ADDRESS", rule.getSourceIpAddress())
            self.setChildElementOptionalLiteral(element, "SOURCE-NETWORK-MASK", rule.getSourceNetworkMask())
            self.setChildElementOptionalPositiveInteger(element, "TTL-MAX", rule.getTtlMax())
            self.setChildElementOptionalPositiveInteger(element, "TTL-MIN", rule.getTtlMin())

    def writeIpv6Rule(self, element: ET.Element, rule: Optional[Ipv6Rule]):
        """
        Writer for AUTOSAR versions:
          - R23-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalLiteral(element, "DESTINATION-IP-ADDRESS", rule.getDestinationIpAddress())
            self.setChildElementOptionalLiteral(element, "DESTINATION-NETWORK-MASK", rule.getDestinationNetworkMask())
            self.setChildElementOptionalPositiveInteger(element, "FLOW-LABEL", rule.getFlowLabel())
            self.setChildElementOptionalPositiveInteger(element, "HOP-LIMIT", rule.getHopLimit())
            icmpRule_value = rule.getIcmpRule()
            if icmpRule_value is not None:
                icmp_rule_tag = ET.SubElement(element, "ICMP-RULE")
                self.writeIcmpRule(icmp_rule_tag, icmpRule_value)
            self.setChildElementOptionalPositiveInteger(element, "NEXT-HEADER", rule.getNextHeader())
            self.setChildElementOptionalLiteral(element, "SOURCE-IP-ADDRESS", rule.getSourceIpAddress())
            self.setChildElementOptionalLiteral(element, "SOURCE-NETWORK-MASK", rule.getSourceNetworkMask())
            self.setChildElementOptionalPositiveInteger(element, "TRAFFIC-CLASS", rule.getTrafficClass())

    # BEGIN GENERATED VERSION OVERRIDES
    def writeCanNmNode(self, element: ET.Element, nm_node: CanNmNode):
        self.logger.debug("write CanNmNode %s", nm_node.getShortName())
        child_element = ET.SubElement(element, "CAN-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalBooleanValue(child_element, "ALL-NM-MESSAGES-KEEP-AWAKE", nm_node.getAllNmMessagesKeepAwake())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-FILTER-ENABLED", nm_node.getNmCarWakeUpFilterEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-RX-ENABLED", nm_node.getNmCarWakeUpRxEnabled())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-REDUCED-TIME", nm_node.getNmMsgReducedTime())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeCanTpChannel(self, element: ET.Element, channel: CanTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "CAN-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "CHANNEL-ID", cast(Integer, channel.getChannelId()))

    def writeClientServerToSignalMapping(self, element: ET.Element, mapping: ClientServerToSignalMapping):
        child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())
        self.setChildElementOptionalRefType(child_element, "CALL-SIGNAL-REF", mapping.getCallSignalRef())
        self.setOperationInSystemInstanceRef(child_element, "CLIENT-SERVER-OPERATION-IREF", mapping.getClientServerOperationIRef())
        self.setChildElementOptionalRefType(child_element, "RETURN-SIGNAL-REF", mapping.getReturnSignalRef())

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
        self.setDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
        self.writeVariationPoint(element, mapping.getVariationPoint())

    def writeDiagnosticEventInfoNeeds(self, element: ET.Element, needs: DiagnosticEventInfoNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-INFO-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "OBD-DTC-NUMBER", cast(Integer, needs.getObdDtcNumber()))
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))

    def writeDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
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
        self.setChildElementOptionalBooleanValue(child_element, "USES-MONITOR-DATA", needs.getUsesMonitorData())

    def writeDiagnosticRoutineNeeds(self, element: ET.Element, needs: DiagnosticRoutineNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-NEEDS")
        self.logger.debug("write DiagnosticRoutineNeeds %s", needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType())

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s", needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self.setChildElementOptionalEnumValue(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess())
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self.setChildElementOptionalEnumValue(child_element, "PROCESSING-STYLE", needs.getProcessingStyle())

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "NOTIFICATION-TIME", needs.getNotificationTime())

    def writeEcucContainerDef(self, element: ET.Element, container_def: EcucContainerDef):
        self.writeEcucDefinitionElement(element, container_def)
        self.setEcucDestinationUriRefs(element, "DESTINATION-URI-REFS", container_def.getDestinationUriRefs())
        self.writeEcucMultiplicityConfigurationClasses(element, "MULTIPLICITY-CONFIG-CLASSES", container_def.getMultiplicityConfigClasses())
        self.setChildElementOptionalString(element, "ORIGIN", container_def.getOrigin())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", container_def.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", container_def.getRequiresIndex())

    def writeEcucParamConfContainerDef(self, element: ET.Element, container_def: EcucParamConfContainerDef):
        if container_def is not None:
            child_element = ET.SubElement(element, "ECUC-PARAM-CONF-CONTAINER-DEF")
            self.writeEcucContainerDef(child_element, container_def)
            self.writeEcucContainerDefParameters(child_element, container_def)
            self.writeEcucContainerDefReferences(child_element, container_def)
            self.writeEcucContainerDefSubContainers(child_element, container_def)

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

    def writeExecutableEntity(self, element: ET.Element, entity: ExecutableEntity):
        self.writeIdentifiable(element, entity)
        self.writeActivationReasons(element, entity)
        self.writeExclusiveAreaNestingOrderRefs(element, entity)
        self.setChildElementOptionalTimeValue(element, "MINIMUM-START-INTERVAL", entity.getMinimumStartInterval())
        self.setChildElementOptionalLiteral(element, "REENTRANCY-LEVEL", entity.getReentrancyLevel())
        self.setChildElementOptionalRefType(element, "SW-ADDR-METHOD-REF", entity.getSwAddrMethodRef())

    def writeGlobalTimeEthMaster(self, element: ET.Element, master: GlobalTimeEthMaster):
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())
        self.setChildElementOptionalTimeValue(element, "HOLD-OVER-TIME", master.getHoldOverTime())
        sub_tlv_config = master.getSubTlvConfig()
        if sub_tlv_config is not None:
            sub_tlv_config_element = ET.SubElement(element, "SUB-TLV-CONFIG")
            self.writeARObject(sub_tlv_config_element, sub_tlv_config)

    def writeISignalIPdu(self, element: ET.Element, ipdu: ISignalIPdu):
        self.logger.debug("ISignalIPdu %s", ipdu.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-I-PDU")
        self.writeIPdu(child_element, ipdu)
        self.setISignalIPduIPduTimingSpecification(child_element, "I-PDU-TIMING-SPECIFICATIONS", ipdu.getIPduTimingSpecification())
        self.writeISignalToPduMappings(child_element, ipdu)
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", ipdu.getUnusedBitPattern())

    def writeNmCluster(self, element: ET.Element, cluster: NmCluster):
        self.logger.debug("Write NmCluster <%s>", cluster.getShortName())
        self.writeIdentifiable(element, cluster, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", cluster.getCommunicationClusterRef())
        self.setChildElementOptionalBooleanValue(element, "NM-CHANNEL-SLEEP-MASTER", cluster.getNmChannelSleepMaster())
        self.writeNmClusterNmNodes(element, cluster)
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-DETECTION-ENABLED", cluster.getNmNodeDetectionEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-ID-ENABLED", cluster.getNmNodeIdEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-PNC-PARTICIPATION", cluster.getNmPncParticipation())
        self.setChildElementOptionalBooleanValue(element, "NM-REPEAT-MSG-IND-ENABLED", cluster.getNmRepeatMsgIndEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-SYNCHRONIZING-NETWORK", cluster.getNmSynchronizingNetwork())
        self.setChildElementOptionalPositiveInteger(element, "PNC-CLUSTER-VECTOR-LENGTH", cast(Integer, cluster.getPncClusterVectorLength()))

    def writeSenderReceiverCompositeElementToSignalMapping(self, element: ET.Element, mapping: SenderReceiverCompositeElementToSignalMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-COMPOSITE-ELEMENT-TO-SIGNAL-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())
        type_mapping = mapping.getTypeMapping()
        if type_mapping is not None:
            complex_element = ET.SubElement(child_element, "TYPE-MAPPING")
            if isinstance(type_mapping, SenderRecArrayTypeMapping):
                self.writeSenderRecArrayTypeMapping(complex_element, type_mapping)
            elif isinstance(type_mapping, SenderRecRecordTypeMapping):
                self.writeSenderRecRecordTypeMapping(complex_element, type_mapping)
            else:
                self.notImplemented("Unsupported Type Mapping %s" % type(type_mapping))

    def writeSenderReceiverToSignalGroupMapping(self, element: ET.Element, mapping: SenderReceiverToSignalGroupMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        self.setChildElementOptionalRefType(child_element, "SIGNAL-GROUP-REF", mapping.getSignalGroupRef())
        self.writeSenderReceiverToSignalGroupMappingTypeMapping(child_element, mapping)

    def writeSenderReceiverToSignalMapping(self, element: ET.Element, mapping: SenderReceiverToSignalMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
        if senderToSignalTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
        signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
        if signalToReceiverTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeSignalBasedMethodToISignalTriggeringMapping(self, element: ET.Element, mapping: SignalBasedMethodToISignalTriggeringMapping):
        self.logger.debug("Write SignalBasedMethodToISignalTriggeringMapping <%s>", mapping.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING")
        self.writeIdentifiable(child_element, mapping)

    def writeSignalIPduReplication(self, element: ET.Element, replication: SignalIPduReplication):
        self.logger.debug("Write SignalIPduReplication")
        child_element = ET.SubElement(element, "SIGNAL-I-PDU-REPLICATION")
        self.writeARObject(child_element, replication)
        self.setChildElementOptionalIntegerValue(child_element, "PDU-REPLICATION-VOTING", replication.getPduReplicationVoting())

    def writeSocketConnection(self, element: ET.Element, connection: SocketConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "SOCKET-CONNECTION")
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
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", layout_v.getDesc())
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", layout_v.getBaseTypeRef())
            self.setChildElementOptionalAxisIndexType(child_element, "SW-RECORD-LAYOUT-V-AXIS", layout_v.getSwRecordLayoutVAxis())
            self.setChildElementOptionalNameToken(child_element, "SW-RECORD-LAYOUT-V-PROP", layout_v.getSwRecordLayoutVProp())
            self.setChildElementOptionalNameTokens(child_element, "SW-RECORD-LAYOUT-V-INDEX", layout_v.getSwRecordLayoutVIndex())
            self.setChildElementOptionalRefType(child_element, "SW-GENERIC-AXIS-PARAM-TYPE-REF", layout_v.getSwGenericAxisParamTypeRef())
            self.setChildElementOptionalIntegerValue(child_element, "SW-RECORD-LAYOUT-V-FIX-VALUE", layout_v.getSwRecordLayoutVFixValue())

    def writeSwcInternalBehavior(self, element: ET.Element, behavior: SwcInternalBehavior):
        self.logger.debug("writeSwInternalBehavior %s", behavior.getShortName())
        child_element = ET.SubElement(element, "SWC-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)
        self.writeSwcInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorEvents(child_element, behavior)
        self.writeSwcInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeSwcInternalBehaviorExplicitInterRunnableVariables(child_element, behavior)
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

    def writeTriggerToSignalMapping(self, element: ET.Element, mapping: TriggerToSignalMapping):
        child_element = ET.SubElement(element, "TRIGGER-TO-SIGNAL-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())
        self.writeTriggerInSystemInstanceRef(child_element, mapping.getTriggerIRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeUdpNmEcu(self, element: ET.Element, ecu: UdpNmEcu):
        if ecu is not None:
            ET.SubElement(element, "UDP-NM-ECU")

    def writeUserDefinedCommunicationController(self, element: ET.Element, controller: UserDefinedCommunicationController):
        if controller is not None:
            self.logger.debug("Write UserDefinedCommunicationController %s", controller.getShortName())
            child_element = ET.SubElement(element, "USER-DEFINED-COMMUNICATION-CONTROLLER")
            self.writeIdentifiable(child_element, controller)
            child_element = ET.SubElement(child_element, "USER-DEFINED-COMMUNICATION-CONTROLLER-VARIANTS")

    # END GENERATED VERSION OVERRIDES
