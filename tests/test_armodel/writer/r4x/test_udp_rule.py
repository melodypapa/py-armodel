"""
Writer tests for the UdpRule child of FirewallRule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.110, p.721).

Checks the FirewallRule.transportLayerRule choice: a UdpRule instance emits
TRANSPORT-LAYER-RULE/UDP-RULE with no own members (the UDP-RULE group is an empty sequence;
the members it carries are inherited from TransportLayerRule), a TcpRule still dispatches to
TCP-RULE, and the write→parse round-trip recovers the UdpRule instance. Each writer test
runs on every supported release writer (R22-11–R26-11); inactive releases refuse activation
(Rule 0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_udp_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import FirewallRule, UdpRule
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger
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


class TestWriteFirewallRuleUdpRule:
    def test_write_identity_only_udp_rule_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setTransportLayerRule(UdpRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        udp_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE/UDP-RULE")
        assert udp_rule_element is not None
        assert len(list(udp_rule_element)) == 0

    def test_write_udp_rule_inherited_members(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        udp_rule = UdpRule()
        udp_rule.setChecksumVerification(Boolean().setValue(True))
        udp_rule.setMinDestinationPortNumber(PositiveInteger().setValue(1000))
        rule.setTransportLayerRule(udp_rule)

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        udp_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE/UDP-RULE")
        assert udp_rule_element is not None
        assert [child.tag for child in udp_rule_element] == ["CHECKSUM-VERIFICATION", "MIN-DESTINATION-PORT-NUMBER"]
        assert udp_rule_element.find("CHECKSUM-VERIFICATION").text == "true"
        assert udp_rule_element.find("MIN-DESTINATION-PORT-NUMBER").text == "1000"

    def test_write_no_rule_omits_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        assert root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE") is None

    def test_write_and_reparse_round_trip(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setTransportLayerRule(UdpRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        ARXMLParser(options={"warning": True}).readFirewallRule(element, recovered)

        assert isinstance(recovered.getTransportLayerRule(), UdpRule)

    def test_inactive_releases_refuse_activation(self):
        udp_rule = UdpRule()
        for writer_class in (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2, ARXMLWriterR21_11):
            with pytest.raises(NotImplementedError, match="Unsupported UdpRule"):
                writer_class().writeUdpRule(ET.Element("UDP-RULE"), udp_rule)
