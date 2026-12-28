"""
Writer tests for FirewallRule (R26-11 AUTOSAR_AP_TPS_ManifestSpecification
Table 12.101, p.715).

Checks the 10 own elements in XSD sequence order, their values, the empty case,
and the write→parse round-trip. Each writer test runs on every supported release
writer (R22-11–R26-11); inactive releases refuse activation (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import (
    DataLinkLayerRule,
    DdsRule,
    DoIpRule,
    FirewallRule,
    Ipv4Rule,
    PayloadBytePatternRule,
    PayloadBytePatternRulePart,
    SomeipProtocolRule,
    SomeipSdRule,
    TcpRule,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

QNS = "http://autosar.org/schema/r4.0"
SUPPORTED_WRITER_CLASSES = (
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
SUPPORTED_RELEASE_IDS = ["R22-11", "R23-11", "R24-11", "R25-11", "R26-11"]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture(params=SUPPORTED_WRITER_CLASSES, ids=SUPPORTED_RELEASE_IDS)
def writer(request) -> ARXMLWriter:
    return request.param(options={"validate": False})


def _pos_int(value):
    p = PositiveInteger()
    p.setValue(value)
    return p


def _full_rule() -> FirewallRule:
    rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
    rule.setBucketSize(_pos_int(10))
    rule.setDataLinkLayerRule(DataLinkLayerRule())
    dds = DdsRule()
    dds.setAppId(_pos_int(7))
    rule.setDdsRule(dds)
    rule.setDoIpRule(DoIpRule())
    ipv4 = Ipv4Rule()
    ipv4.setTtlMin(_pos_int(1))
    rule.setNetworkLayerRule(ipv4)
    payload = PayloadBytePatternRule()
    part = PayloadBytePatternRulePart()
    part.setOffset(_pos_int(2))
    part.setValue(_pos_int(255))
    payload.addPayloadBytePatternRulePart(part)
    rule.addPayloadBytePatternRule(payload)
    rule.setRefillAmount(_pos_int(20))
    someip = SomeipProtocolRule()
    someip.setServiceInterfaceId(_pos_int(42))
    rule.setSomeipRule(someip)
    rule.setSomeipSdRule(SomeipSdRule())
    tcp = TcpRule()
    tcp.setTimeoutCheck(_pos_int(30))
    rule.setTransportLayerRule(tcp)
    return rule


class TestWriteFirewallRule:
    def test_write_full_rule_in_xsd_order(self, writer):
        rule = _full_rule()

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        rule_element = root.find("FIREWALL-RULE")
        assert rule_element is not None
        assert [child.tag for child in rule_element] == [
            "SHORT-NAME",
            "BUCKET-SIZE",
            "DATA-LINK-LAYER-RULE",
            "DDS-RULE",
            "DO-IP-RULE",
            "NETWORK-LAYER-RULE",
            "PAYLOAD-BYTE-PATTERN-RULES",
            "REFILL-AMOUNT",
            "SOMEIP-RULE",
            "SOMEIP-SD-RULE",
            "TRANSPORT-LAYER-RULE",
        ]
        assert rule_element.find("BUCKET-SIZE").text == "10"
        assert rule_element.find("REFILL-AMOUNT").text == "20"
        assert rule_element.find("DDS-RULE/APP-ID").text == "7"
        assert rule_element.find("NETWORK-LAYER-RULE/IPV-4-RULE/TTL-MIN").text == "1"
        assert rule_element.find("PAYLOAD-BYTE-PATTERN-RULES/PAYLOAD-BYTE-PATTERN-RULE/PAYLOAD-BYTE-PATTERN-RULE-PARTS/PAYLOAD-BYTE-PATTERN-RULE-PART/OFFSET").text == "2"
        assert rule_element.find("PAYLOAD-BYTE-PATTERN-RULES/PAYLOAD-BYTE-PATTERN-RULE/PAYLOAD-BYTE-PATTERN-RULE-PARTS/PAYLOAD-BYTE-PATTERN-RULE-PART/VALUE").text == "255"
        assert rule_element.find("SOMEIP-RULE/SERVICE-INTERFACE-ID").text == "42"
        assert rule_element.find("TRANSPORT-LAYER-RULE/TCP-RULE/TIMEOUT-CHECK").text == "30"

    def test_write_empty_rule_omits_optional_elements(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "EmptyRule")

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        rule_element = root.find("FIREWALL-RULE")
        assert [child.tag for child in rule_element] == ["SHORT-NAME"]

    def test_write_and_reparse_round_trip(self, writer):
        rule = _full_rule()

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)
        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        ARXMLParser(options={"warning": True}).readFirewallRule(element, recovered)

        assert recovered.getShortName() == "Rule1"
        assert recovered.getBucketSize().getValue() == 10
        assert recovered.getRefillAmount().getValue() == 20
        assert isinstance(recovered.getDataLinkLayerRule(), DataLinkLayerRule)
        assert recovered.getDdsRule().getAppId().getValue() == 7
        assert isinstance(recovered.getDoIpRule(), DoIpRule)
        assert isinstance(recovered.getNetworkLayerRule(), Ipv4Rule)
        assert recovered.getNetworkLayerRule().getTtlMin().getValue() == 1
        parts = recovered.getPayloadBytePatternRules()[0].getPayloadBytePatternRuleParts()
        assert parts[0].getOffset().getValue() == 2
        assert parts[0].getValue().getValue() == 255
        assert recovered.getSomeipRule().getServiceInterfaceId().getValue() == 42
        assert isinstance(recovered.getSomeipSdRule(), SomeipSdRule)
        assert isinstance(recovered.getTransportLayerRule(), TcpRule)
        assert recovered.getTransportLayerRule().getTimeoutCheck().getValue() == 30

    def test_inactive_releases_refuse_activation(self):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        for writer_class in (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2, ARXMLWriterR21_11):
            with pytest.raises(NotImplementedError, match="Unsupported FirewallRule"):
                writer_class().writeFirewallRule(ET.Element("AR-PACKAGE"), rule)
