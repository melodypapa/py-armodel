"""AUTOSAR R22-11 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import (
    DataLinkLayerRule,
    DdsRule,
    DoIpRule,
    FirewallRule,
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
            child_element = ET.SubElement(element, "ICMP-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalBooleanValue(child_element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalPositiveInteger(child_element, "CODE", rule.getCode())
            self.setChildElementOptionalPositiveInteger(child_element, "TYPE", rule.getType())

    def writeIpv4Rule(self, element: ET.Element, rule: Optional[Ipv4Rule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            child_element = ET.SubElement(element, "IPV-4-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalBooleanValue(child_element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-IP-ADDRESS", rule.getDestinationIpAddress())
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-NETWORK-MASK", rule.getDestinationNetworkMask())
            self.setChildElementOptionalPositiveInteger(child_element, "DIFFERENTIATED-SERVICE-CODE-POINT", rule.getDifferentiatedServiceCodePoint())
            self.setChildElementOptionalBooleanValue(child_element, "DO-NOT-FRAGMENT", rule.getDoNotFragment())
            self.setChildElementOptionalPositiveInteger(child_element, "EXPLICIT-CONGESTION-NOTIFICATION", rule.getExplicitCongestionNotification())
            icmpRule_value = rule.getIcmpRule()
            if icmpRule_value is not None:
                self.writeIcmpRule(child_element, icmpRule_value)
            self.setChildElementOptionalPositiveInteger(child_element, "INTERNET-HEADER-LENGTH", rule.getInternetHeaderLength())
            self.setChildElementOptionalBooleanValue(child_element, "MORE-FRAGMENTS", rule.getMoreFragments())
            self.setChildElementOptionalPositiveInteger(child_element, "PROTOCOL", rule.getProtocol())
            self.setChildElementOptionalLiteral(child_element, "SOURCE-IP-ADDRESS", rule.getSourceIpAddress())
            self.setChildElementOptionalLiteral(child_element, "SOURCE-NETWORK-MASK", rule.getSourceNetworkMask())
            self.setChildElementOptionalPositiveInteger(child_element, "TTL-MAX", rule.getTtlMax())
            self.setChildElementOptionalPositiveInteger(child_element, "TTL-MIN", rule.getTtlMin())

    def writeIpv6Rule(self, element: ET.Element, rule: Optional[Ipv6Rule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            child_element = ET.SubElement(element, "IPV-6-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-IP-ADDRESS", rule.getDestinationIpAddress())
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-NETWORK-MASK", rule.getDestinationNetworkMask())
            self.setChildElementOptionalPositiveInteger(child_element, "FLOW-LABEL", rule.getFlowLabel())
            self.setChildElementOptionalPositiveInteger(child_element, "HOP-LIMIT", rule.getHopLimit())
            icmpRule_value = rule.getIcmpRule()
            if icmpRule_value is not None:
                self.writeIcmpRule(child_element, icmpRule_value)
            self.setChildElementOptionalPositiveInteger(child_element, "NEXT-HEADER", rule.getNextHeader())
            self.setChildElementOptionalLiteral(child_element, "SOURCE-IP-ADDRESS", rule.getSourceIpAddress())
            self.setChildElementOptionalLiteral(child_element, "SOURCE-NETWORK-MASK", rule.getSourceNetworkMask())
            self.setChildElementOptionalPositiveInteger(child_element, "TRAFFIC-CLASS", rule.getTrafficClass())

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
            child_element = ET.SubElement(element, "TCP-RULE")
            self.writeTransportLayerRule(child_element, rule)
            self.setChildElementOptionalPositiveInteger(child_element, "NUMBER-OF-PARALLEL-TCP-SESSIONS", rule.getNumberOfParallelTcpSessions())
            self.setChildElementOptionalBooleanValue(child_element, "STATE-MANAGEMENT-BASED-ON-TCP-FLAGS", rule.getStateManagementBasedOnTcpFlags())
            self.setChildElementOptionalPositiveInteger(child_element, "TIMEOUT-CHECK", rule.getTimeoutCheck())

    def writeUdpRule(self, element: ET.Element, rule: Optional[UdpRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            child_element = ET.SubElement(element, "UDP-RULE")
            self.writeTransportLayerRule(child_element, rule)

    def writeDataLinkLayerRule(self, element: ET.Element, rule: Optional[DataLinkLayerRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            child_element = ET.SubElement(element, "DATA-LINK-LAYER-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalMacAddressString(child_element, "DESTINATION-MAC-ADDRESS", rule.getDestinationMacAddress())
            self.setChildElementOptionalMacAddressString(child_element, "DESTINATION-MAC-ADDRESS-MASK", rule.getDestinationMacAddressMask())
            self.setChildElementOptionalPositiveInteger(child_element, "ETHER-TYPE", rule.getEtherType())
            self.setChildElementOptionalMacAddressString(child_element, "SOURCE-MAC-ADDRESS", rule.getSourceMacAddress())
            self.setChildElementOptionalMacAddressString(child_element, "SOURCE-MAC-ADDRESS-MASK", rule.getSourceMacAddressMask())
            self.setChildElementOptionalPositiveInteger(child_element, "VLAN-ID", rule.getVlanId())
            self.setChildElementOptionalPositiveInteger(child_element, "VLAN-PRIORITY", rule.getVlanPriority())

    def writePayloadBytePatternRule(self, element: ET.Element, payload_rule: Optional[PayloadBytePatternRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if payload_rule is not None:
            child_element = ET.SubElement(element, "PAYLOAD-BYTE-PATTERN-RULE")
            self.writeARObject(child_element, payload_rule)
            parts = payload_rule.getPayloadBytePatternRuleParts()
            if len(parts) > 0:
                parts_tag = ET.SubElement(child_element, "PAYLOAD-BYTE-PATTERN-RULE-PARTS")
                for part in parts:
                    self.writePayloadBytePatternRulePart(parts_tag, part)

    def writePayloadBytePatternRulePart(self, element: ET.Element, part: Optional[PayloadBytePatternRulePart]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if part is not None:
            child_element = ET.SubElement(element, "PAYLOAD-BYTE-PATTERN-RULE-PART")
            self.writeARObject(child_element, part)
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", part.getOffset())
            self.setChildElementOptionalPositiveInteger(child_element, "VALUE", part.getValue())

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
            child_element = ET.SubElement(element, "SOMEIP-SD-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalPositiveInteger(child_element, "ENTRY-TYPE", rule.getEntryType())
            self.setChildElementOptionalPositiveInteger(child_element, "EVENT-GROUP-ID", rule.getEventGroupId())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-MAJOR-VERSION", rule.getMaxMajorVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-MINOR-VERSION", rule.getMaxMinorVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-MAJOR-VERSION", rule.getMinMajorVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-MINOR-VERSION", rule.getMinMinorVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-INSTANCE-ID", rule.getServiceInstanceId())
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-INTERFACE-ID", rule.getServiceInterfaceId())

    def writeDoIpRule(self, element: ET.Element, rule: Optional[DoIpRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            child_element = ET.SubElement(element, "DO-IP-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalPositiveInteger(child_element, "DESTINATION-MAX-ADDRESS", rule.getDestinationMaxAddress())
            self.setChildElementOptionalPositiveInteger(child_element, "DESTINATION-MIN-ADDRESS", rule.getDestinationMinAddress())
            self.setChildElementOptionalPositiveInteger(child_element, "INVERSE-PROTOCOL-VERSION", rule.getInverseProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "PAYLOAD-LENGTH", rule.getPayloadLength())
            self.setChildElementOptionalPositiveInteger(child_element, "PAYLOAD-TYPE", rule.getPayloadType())
            self.setChildElementOptionalPositiveInteger(child_element, "PROTOCOL-VERSION", rule.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "SOURCE-MAX-ADDRESS", rule.getSourceMaxAddress())
            self.setChildElementOptionalPositiveInteger(child_element, "SOURCE-MIN-ADDRESS", rule.getSourceMinAddress())
            self.setChildElementOptionalPositiveInteger(child_element, "UDS-SERVICE", rule.getUdsService())

    def writeDdsRule(self, element: ET.Element, rule: Optional[DdsRule]):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            child_element = ET.SubElement(element, "DDS-RULE")
            self.writeARObject(child_element, rule)
            self.setChildElementOptionalPositiveInteger(child_element, "APP-ID", rule.getAppId())
            self.setChildElementOptionalPositiveInteger(child_element, "HOST-ID", rule.getHostId())
            self.setChildElementOptionalPositiveInteger(child_element, "INSTANCE-ID", rule.getInstanceId())
            self.setChildElementOptionalPositiveInteger(child_element, "MAJOR-PROTOCOL-VERSION", rule.getMajorProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "MINOR-PROTOCOL-VERSION", rule.getMinorProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "PRODUCT-ID", rule.getProductId())
            self.setChildElementOptionalPositiveInteger(child_element, "READER-ENTITY-ID", rule.getReaderEntityId())
            self.setChildElementOptionalPositiveInteger(child_element, "SUBMESSAGE-TYPE", rule.getSubmessageType())
            self.setChildElementOptionalPositiveInteger(child_element, "VENDOR-ID", rule.getVendorId())
            self.setChildElementOptionalPositiveInteger(child_element, "WRITER-ENTITY-ID", rule.getWriterEntityId())

    def writeFirewallRule(self, element: ET.Element, rule: FirewallRule):
        """
        Writer for AUTOSAR versions:
          - R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if rule is not None:
            self.logger.debug("Write FirewallRule %s", rule.getShortName())
            rule_tag = ET.SubElement(element, "FIREWALL-RULE")
            self.writeIdentifiable(rule_tag, rule)
            self.setChildElementOptionalPositiveInteger(rule_tag, "BUCKET-SIZE", rule.getBucketSize())
            dataLinkLayerRule_value = rule.getDataLinkLayerRule()
            if dataLinkLayerRule_value is not None:
                self.writeDataLinkLayerRule(rule_tag, dataLinkLayerRule_value)
            ddsRule_value = rule.getDdsRule()
            if ddsRule_value is not None:
                self.writeDdsRule(rule_tag, ddsRule_value)
            doIpRule_value = rule.getDoIpRule()
            if doIpRule_value is not None:
                self.writeDoIpRule(rule_tag, doIpRule_value)
            networkLayerRule_value = rule.getNetworkLayerRule()
            if networkLayerRule_value is not None:
                network_layer_rule = networkLayerRule_value
                if isinstance(network_layer_rule, Ipv4Rule):
                    network_layer_rule_tag = ET.SubElement(rule_tag, "NETWORK-LAYER-RULE")
                    self.writeIpv4Rule(network_layer_rule_tag, network_layer_rule)
                elif isinstance(network_layer_rule, Ipv6Rule):
                    network_layer_rule_tag = ET.SubElement(rule_tag, "NETWORK-LAYER-RULE")
                    self.writeIpv6Rule(network_layer_rule_tag, network_layer_rule)
                else:
                    network_layer_rule_tag = ET.SubElement(rule_tag, "NETWORK-LAYER-RULE")
                    self.writeARObject(network_layer_rule_tag, network_layer_rule)
            payload_rules = rule.getPayloadBytePatternRules()
            if len(payload_rules) > 0:
                rules_tag = ET.SubElement(rule_tag, "PAYLOAD-BYTE-PATTERN-RULES")
                for payload_rule in payload_rules:
                    self.writePayloadBytePatternRule(rules_tag, payload_rule)
            self.setChildElementOptionalPositiveInteger(rule_tag, "REFILL-AMOUNT", rule.getRefillAmount())
            someipRule_value = rule.getSomeipRule()
            if someipRule_value is not None:
                someip_rule_tag = ET.SubElement(rule_tag, "SOMEIP-RULE")
                self.writeSomeipProtocolRule(someip_rule_tag, someipRule_value)
            someipSdRule_value = rule.getSomeipSdRule()
            if someipSdRule_value is not None:
                self.writeSomeipSdRule(rule_tag, someipSdRule_value)
            transportLayerRule_value = rule.getTransportLayerRule()
            if transportLayerRule_value is not None:
                transport_rule = transportLayerRule_value
                if isinstance(transport_rule, TcpRule):
                    transport_layer_rule_tag = ET.SubElement(rule_tag, "TRANSPORT-LAYER-RULE")
                    self.writeTcpRule(transport_layer_rule_tag, transport_rule)
                elif isinstance(transport_rule, UdpRule):
                    transport_layer_rule_tag = ET.SubElement(rule_tag, "TRANSPORT-LAYER-RULE")
                    self.writeUdpRule(transport_layer_rule_tag, transport_rule)
                else:
                    transport_layer_rule_tag = ET.SubElement(rule_tag, "TRANSPORT-LAYER-RULE")
                    self.writeTransportLayerRule(transport_layer_rule_tag, transport_rule)
            self.writeVariationPointCapable(rule_tag, rule)
