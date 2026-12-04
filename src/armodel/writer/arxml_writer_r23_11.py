"""AUTOSAR R23-11 writer."""

from armodel.writer.arxml_writer import (
    DIAGNOSTIC_CLEAR_DTC_NOTIFICATION_XML_MAP,
    DIAGNOSTIC_PROCESSING_STYLE_XML_MAP,
    DIAGNOSTIC_ROUTINE_TYPE_XML_MAP,
    DIAGNOSTIC_VALUE_ACCESS_XML_MAP,
    ET,
    ARXMLWriter,
    CommunicationController,
    CompuScale,
    DataMapping,
    DiagnosticEventInfoNeeds,
    DiagnosticEventNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DtcStatusChangeNotificationNeeds,
    EthGlobalTimeDomainProps,
    GlobalTimeEthMaster,
    Integer,
    NmCluster,
    Optional,
    Sdg,
    SocketConnection,
    SwcInternalBehavior,
    UdpNmEcu,
    cast,
)


class ARXMLWriterR23_11(ARXMLWriter):
    """Writer for AUTOSAR R23-11.

    The base class already implements the R23-11 behaviour; this class exists so the
    factory can select the release explicitly and host future R23-11-only overrides.
    """

    # BEGIN GENERATED VERSION OVERRIDES
    def writeCommunicationController(self, element: ET.Element, controller: CommunicationController):
        pass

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

    def writeDataMapping(self, element: ET.Element, mapping: DataMapping):
        self.writeARObject(element, mapping)
        self.writeDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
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
        self.logger.debug("write DiagnosticRoutineNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self._writeEnumToken(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType(), DIAGNOSTIC_ROUTINE_TYPE_XML_MAP)

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self._writeEnumToken(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess(), DIAGNOSTIC_VALUE_ACCESS_XML_MAP)
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self._writeEnumToken(child_element, "PROCESSING-STYLE", needs.getProcessingStyle(), DIAGNOSTIC_PROCESSING_STYLE_XML_MAP)

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self._writeEnumToken(child_element, "NOTIFICATION-TIME", needs.getNotificationTime(), DIAGNOSTIC_CLEAR_DTC_NOTIFICATION_XML_MAP)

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

    def writeGlobalTimeEthMaster(self, element: ET.Element, master: GlobalTimeEthMaster):
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())
        self.setChildElementOptionalTimeValue(element, "HOLD-OVER-TIME", master.getHoldOverTime())
        sub_tlv_config = master.getSubTlvConfig()
        if sub_tlv_config is not None:
            sub_tlv_config_element = ET.SubElement(element, "SUB-TLV-CONFIG")
            self.writeARObject(sub_tlv_config_element, sub_tlv_config)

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
        self.setChildElementOptionalPositiveInteger(element, "PNC-CLUSTER-VECTOR-LENGTH", cast(Integer, cluster.getPncClusterVectorLength()))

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

    def setSocketConnection(self, element: ET.Element, connection: SocketConnection):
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

    def writeSwcInternalBehavior(self, element: ET.Element, behavior: SwcInternalBehavior):
        self.logger.debug("writeSwInternalBehavior %s" % behavior.getShortName())
        child_element = ET.SubElement(element, "SWC-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)
        self.writeSwcInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorEvents(child_element, behavior)
        self.writeSwcInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeSwcInternalBehaviorExplicitInterRunnableVariables(child_element, behavior)
        self.writeSwcInternalBehaviorImplicitInterRunnableVariables(child_element, behavior)
        self.setIncludedDataTypeSets(child_element, behavior.getIncludedDataTypeSets())
        self.writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(child_element, behavior)
        self.writeSwcInternalBehaviorInstantiationDataDefProps(child_element, behavior)
        self.writeSwcInternalBehaviorPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorParameterDataPrototypes(child_element, "PER-INSTANCE-PARAMETERS", behavior.getPerInstanceParameters())
        self.writeSwcInternalBehaviorPortAPIOptions(child_element, behavior)
        self.writeSwcInternalBehaviorRunnables(child_element, behavior)
        self.writeSwcInternalBehaviorServiceDependencies(child_element, behavior)
        self.writeSwcInternalBehaviorParameterDataPrototypes(child_element, "SHARED-PARAMETERS", behavior.getSharedParameters())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-MULTIPLE-INSTANTIATION", behavior.getSupportsMultipleInstantiation())
        self.writeSwcInternalBehaviorVariationPointProxies(child_element, behavior)

    def writeUdpNmEcu(self, element: ET.Element, ecu: UdpNmEcu):
        if ecu is not None:
            ET.SubElement(element, "UDP-NM-ECU")

    # END GENERATED VERSION OVERRIDES
