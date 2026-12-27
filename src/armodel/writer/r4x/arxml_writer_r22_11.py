"""AUTOSAR R22-11 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import (
    DataLinkLayerRule,
    DdsRule,
    DoIpRule,
    IcmpRule,
    Ipv4Rule,
    Ipv6Rule,
    PayloadBytePatternRule,
    PayloadBytePatternRulePart,
    SomeipProtocolRule,
    SomeipSdRule,
    TcpRule,
    TransportLayerRule,
    UdpRule,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ReferenceBase
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11


class ARXMLWriterR22_11(ARXMLWriterR21_11):
    """Writer for AUTOSAR R22-11."""

    def writeReferenceBase(self, element: ET.Element, base: Optional[ReferenceBase]):
        """
        Writer for AUTOSAR versions:
          - R22-11 - R24-11
        """
        if base is not None:
            child_element = ET.SubElement(element, "REFERENCE-BASE")
            self.writeARObject(child_element, base)
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", base.getShortLabel())
            is_default = base.getIsDefault()
            if is_default is not None:
                self._warn_obsolete_member("ReferenceBase", "IS-DEFAULT")
                self.setChildElementOptionalBooleanValue(child_element, "IS-DEFAULT", is_default)
            if base.getIsGlobal() is not None:
                self._handle_removed_member("ReferenceBase", "IS-GLOBAL")
            if base.getBaseIsThisPackage() is not None:
                self._handle_removed_member("ReferenceBase", "BASE-IS-THIS-PACKAGE")
            global_in_package_refs = base.getGlobalInPackageRefs()
            if len(global_in_package_refs) > 0:
                refs_tag = ET.SubElement(child_element, "GLOBAL-IN-PACKAGE-REFS")
                for ref in global_in_package_refs:
                    self.setChildElementOptionalRefType(refs_tag, "GLOBAL-IN-PACKAGE-REF", ref)
            global_elements = base.getGlobalElements()
            if len(global_elements) > 0:
                elements_tag = ET.SubElement(child_element, "GLOBAL-ELEMENTS")
                for global_element in global_elements:
                    self.setChildElementOptionalLiteral(elements_tag, "GLOBAL-ELEMENT", global_element)
            self.setChildElementOptionalRefType(child_element, "PACKAGE-REF", base.getPackageRef())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R22-11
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
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalPositiveInteger(element, "CODE", rule.getCode())
            self.setChildElementOptionalPositiveInteger(element, "TYPE", rule.getType())

    def writeIpv4Rule(self, element: ET.Element, rule: Optional[Ipv4Rule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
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
          - R22-11, R23-11, R24-11, R25-11, R26-11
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

    def writeTransportLayerRule(self, element: ET.Element, rule: Optional[TransportLayerRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalPositiveInteger(element, "MAX-DESTINATION-PORT-NUMBER", rule.getMaxDestinationPortNumber())
            self.setChildElementOptionalPositiveInteger(element, "MAX-SOURCE-PORT-NUMBER", rule.getMaxSourcePortNumber())
            self.setChildElementOptionalPositiveInteger(element, "MIN-DESTINATION-PORT-NUMBER", rule.getMinDestinationPortNumber())
            self.setChildElementOptionalPositiveInteger(element, "MIN-SOURCE-PORT-NUMBER", rule.getMinSourcePortNumber())

    def writeTcpRule(self, element: ET.Element, rule: Optional[TcpRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeTransportLayerRule(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "NUMBER-OF-PARALLEL-TCP-SESSIONS", rule.getNumberOfParallelTcpSessions())
            self.setChildElementOptionalBooleanValue(element, "STATE-MANAGEMENT-BASED-ON-TCP-FLAGS", rule.getStateManagementBasedOnTcpFlags())
            self.setChildElementOptionalPositiveInteger(element, "TIMEOUT-CHECK", rule.getTimeoutCheck())

    def writeUdpRule(self, element: ET.Element, rule: Optional[UdpRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeTransportLayerRule(element, rule)

    def writeDataLinkLayerRule(self, element: ET.Element, rule: Optional[DataLinkLayerRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalMacAddressString(element, "DESTINATION-MAC-ADDRESS", rule.getDestinationMacAddress())
            self.setChildElementOptionalMacAddressString(element, "DESTINATION-MAC-ADDRESS-MASK", rule.getDestinationMacAddressMask())
            self.setChildElementOptionalPositiveInteger(element, "ETHER-TYPE", rule.getEtherType())
            self.setChildElementOptionalMacAddressString(element, "SOURCE-MAC-ADDRESS", rule.getSourceMacAddress())
            self.setChildElementOptionalMacAddressString(element, "SOURCE-MAC-ADDRESS-MASK", rule.getSourceMacAddressMask())
            self.setChildElementOptionalPositiveInteger(element, "VLAN-ID", rule.getVlanId())
            self.setChildElementOptionalPositiveInteger(element, "VLAN-PRIORITY", rule.getVlanPriority())

    def writePayloadBytePatternRule(self, element: ET.Element, payload_rule: Optional[PayloadBytePatternRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if payload_rule is not None:
            self.writeARObject(element, payload_rule)
            parts = payload_rule.getPayloadBytePatternRuleParts()
            if len(parts) > 0:
                parts_tag = ET.SubElement(element, "PAYLOAD-BYTE-PATTERN-RULE-PARTS")
                for part in parts:
                    part_tag = ET.SubElement(parts_tag, "PAYLOAD-BYTE-PATTERN-RULE-PART")
                    self.writePayloadBytePatternRulePart(part_tag, part)

    def writePayloadBytePatternRulePart(self, element: ET.Element, part: Optional[PayloadBytePatternRulePart]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if part is not None:
            self.writeARObject(element, part)
            self.setChildElementOptionalPositiveInteger(element, "OFFSET", part.getOffset())
            self.setChildElementOptionalPositiveInteger(element, "VALUE", part.getValue())

    def writeSomeipProtocolRule(self, element: ET.Element, rule: Optional[SomeipProtocolRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "CLIENT-ID", rule.getClientId())
            self.setChildElementOptionalBooleanValue(element, "LENGTH-VERIFICATION", rule.getLengthVerification())
            self.setChildElementOptionalPositiveInteger(element, "MAJOR-VERSION", rule.getMajorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MESSAGE-TYPE", rule.getMessageType())
            self.setChildElementOptionalPositiveInteger(element, "METHOD-ID", rule.getMethodId())
            self.setChildElementOptionalPositiveInteger(element, "PROTOCOL-VERSION", rule.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "RETURN-CODE", rule.getReturnCode())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INTERFACE-ID", rule.getServiceInterfaceId())

    def writeSomeipSdRule(self, element: ET.Element, rule: Optional[SomeipSdRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "ENTRY-TYPE", rule.getEntryType())
            self.setChildElementOptionalPositiveInteger(element, "EVENT-GROUP-ID", rule.getEventGroupId())
            self.setChildElementOptionalPositiveInteger(element, "MAX-MAJOR-VERSION", rule.getMaxMajorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MAX-MINOR-VERSION", rule.getMaxMinorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MIN-MAJOR-VERSION", rule.getMinMajorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MIN-MINOR-VERSION", rule.getMinMinorVersion())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INSTANCE-ID", rule.getServiceInstanceId())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INTERFACE-ID", rule.getServiceInterfaceId())

    def writeDoIpRule(self, element: ET.Element, rule: Optional[DoIpRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "DESTINATION-MAX-ADDRESS", rule.getDestinationMaxAddress())
            self.setChildElementOptionalPositiveInteger(element, "DESTINATION-MIN-ADDRESS", rule.getDestinationMinAddress())
            self.setChildElementOptionalPositiveInteger(element, "INVERSE-PROTOCOL-VERSION", rule.getInverseProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "PAYLOAD-LENGTH", rule.getPayloadLength())
            self.setChildElementOptionalPositiveInteger(element, "PAYLOAD-TYPE", rule.getPayloadType())
            self.setChildElementOptionalPositiveInteger(element, "PROTOCOL-VERSION", rule.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "SOURCE-MAX-ADDRESS", rule.getSourceMaxAddress())
            self.setChildElementOptionalPositiveInteger(element, "SOURCE-MIN-ADDRESS", rule.getSourceMinAddress())
            self.setChildElementOptionalPositiveInteger(element, "UDS-SERVICE", rule.getUdsService())

    def writeDdsRule(self, element: ET.Element, rule: Optional[DdsRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "APP-ID", rule.getAppId())
            self.setChildElementOptionalPositiveInteger(element, "HOST-ID", rule.getHostId())
            self.setChildElementOptionalPositiveInteger(element, "INSTANCE-ID", rule.getInstanceId())
            self.setChildElementOptionalPositiveInteger(element, "MAJOR-PROTOCOL-VERSION", rule.getMajorProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "MINOR-PROTOCOL-VERSION", rule.getMinorProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "PRODUCT-ID", rule.getProductId())
            self.setChildElementOptionalPositiveInteger(element, "READER-ENTITY-ID", rule.getReaderEntityId())
            self.setChildElementOptionalPositiveInteger(element, "SUBMESSAGE-TYPE", rule.getSubmessageType())
            self.setChildElementOptionalPositiveInteger(element, "VENDOR-ID", rule.getVendorId())
            self.setChildElementOptionalPositiveInteger(element, "WRITER-ENTITY-ID", rule.getWriterEntityId())
