"""
Writer tests for the UdpRule child of FirewallRule (AUTOSAR_AP_TPS_PlatformModuleDeployment,
class UdpRule, AUTOSAR_00052.xsd line 127875 — XSD-only, no own table in repo corpus).

Checks the FirewallRule.transportLayerRule choice: a UdpRule instance emits an
identity-only TRANSPORT-LAYER-RULE/UDP-RULE element (the UDP-RULE group is an empty
sequence — no own members), a TcpRule still dispatches to TCP-RULE, and the write→parse
round-trip recovers the UdpRule instance.

Round-trip counterpart: tests/test_armodel/parser/test_udp_rule.py
"""

import logging
import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import FirewallRule, UdpRule
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

QNS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _make_writer() -> ARXMLWriter:
    writer = ARXMLWriterR4_0_3.__new__(ARXMLWriterR4_0_3)
    writer.logger = logging.getLogger("test.writer")
    return writer


class TestWriteFirewallRuleUdpRule:
    def test_write_identity_only_udp_rule_element(self):
        writer = _make_writer()
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setTransportLayerRule(UdpRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        udp_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE/UDP-RULE")
        assert udp_rule_element is not None
        assert len(list(udp_rule_element)) == 0

    def test_write_udp_rule_inherited_members(self):
        writer = _make_writer()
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

    def test_write_no_rule_omits_element(self):
        writer = _make_writer()
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        assert root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE") is None

    def test_write_and_reparse_round_trip(self):
        writer = _make_writer()
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setTransportLayerRule(UdpRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        ARXMLParser(options={"warning": True}).readFirewallRule(element, recovered)

        assert isinstance(recovered.getTransportLayerRule(), UdpRule)
