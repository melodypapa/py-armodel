"""AUTOSAR R23-11 writer."""

import xml.etree.cElementTree as ET
from typing import Optional, cast

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import SignalBasedMethodToISignalTriggeringMapping
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    DiagnosticEventInfoNeeds,
    DiagnosticEventNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DtcStatusChangeNotificationNeeds,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucConfigurationClassAffection, EcucContainerDef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import EthGlobalTimeDomainProps
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import GlobalTimeEthMaster
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import SwcInternalBehavior
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerArrayElementMapping, ClientServerRecordElementMapping, ClientServerToSignalGroupMapping, DataMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import SocketConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import ISignalIPdu, SignalIPduReplication
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import NmCluster, UdpNmEcu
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
    def writeCanTpChannel(self, element: ET.Element, channel: CanTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "CAN-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "CHANNEL-ID", cast(Integer, channel.getChannelId()))
            channel_mode = channel.getChannelMode()
            if channel_mode is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CHANNEL-MODE", "R23-11")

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
        self.writeDiagnosticCapabilityElement(child_element, needs)
        if needs.getDtcKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DTC-KIND", "R23-11")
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
        if cast(Integer, needs.getUdsDtcNumber()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "UDS-DTC-NUMBER", "R23-11")
        self.setChildElementOptionalBooleanValue(child_element, "USES-MONITOR-DATA", needs.getUsesMonitorData())

    def writeDiagnosticRoutineNeeds(self, element: ET.Element, needs: DiagnosticRoutineNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-NEEDS")
        self.logger.debug("write DiagnosticRoutineNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType())
        if cast(Integer, needs.getRidNumber()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RID-NUMBER", "R23-11")

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self.setChildElementOptionalEnumValue(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess())
        if cast(Integer, needs.getDidNumber()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DID-NUMBER", "R23-11")
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self.setChildElementOptionalEnumValue(child_element, "PROCESSING-STYLE", needs.getProcessingStyle())

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        if needs.getDtcFormatType() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DTC-FORMAT-TYPE", "R23-11")
        self.setChildElementOptionalEnumValue(child_element, "NOTIFICATION-TIME", needs.getNotificationTime())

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

    def setSwRecordLayoutV(self, element: ET.Element, key: str, layout_v: SwRecordLayoutV):
        if layout_v is not None:
            child_element = ET.SubElement(element, key)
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

    def writeUdpNmEcu(self, element: ET.Element, ecu: UdpNmEcu):
        if ecu is not None:
            ET.SubElement(element, "UDP-NM-ECU")
            if ecu.getNmSynchronizationPointEnabled() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NM-SYNCHRONIZATION-POINT-ENABLED", "R23-11")

    # END GENERATED VERSION OVERRIDES
