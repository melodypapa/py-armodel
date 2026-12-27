"""
Writer tests for the TcpRule child of FirewallRule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.111, p.721).

Checks the FirewallRule.transportLayerRule choice: a TcpRule instance emits
TRANSPORT-LAYER-RULE/TCP-RULE with the inherited TransportLayerRule members followed by its
own 3 members in XSD order (NUMBER-OF-PARALLEL-TCP-SESSIONS →
STATE-MANAGEMENT-BASED-ON-TCP-FLAGS → TIMEOUT-CHECK), a plain abstract TransportLayerRule
keeps the bare identity element (fallback), and the write→parse round-trip recovers the
TcpRule field values. Each writer test runs on every supported release writer
(R22-11–R26-11); inactive releases refuse activation (Rule 0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_tcp_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import FirewallRule, TcpRule, TransportLayerRule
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


def _pos_int(value):
    p = PositiveInteger()
    p.setValue(value)
    return p


def _boolean(value):
    b = Boolean()
    b.setValue(value)
    return b


class TestWriteFirewallRuleTcpRule:
    def test_write_full_tcp_rule_in_xsd_order(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        tcp_rule = TcpRule()
        tcp_rule.setNumberOfParallelTcpSessions(_pos_int(4))
        tcp_rule.setStateManagementBasedOnTcpFlags(_boolean(True))
        tcp_rule.setTimeoutCheck(_pos_int(30))
        rule.setTransportLayerRule(tcp_rule)

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        tcp_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE/TCP-RULE")
        assert tcp_rule_element is not None
        assert [child.tag for child in tcp_rule_element] == ["NUMBER-OF-PARALLEL-TCP-SESSIONS", "STATE-MANAGEMENT-BASED-ON-TCP-FLAGS", "TIMEOUT-CHECK"]
        assert tcp_rule_element.find("NUMBER-OF-PARALLEL-TCP-SESSIONS").text == "4"
        assert tcp_rule_element.find("STATE-MANAGEMENT-BASED-ON-TCP-FLAGS").text == "true"
        assert tcp_rule_element.find("TIMEOUT-CHECK").text == "30"

    def test_write_tcp_rule_inherited_members_in_xsd_order(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        tcp_rule = TcpRule()
        tcp_rule.setChecksumVerification(_boolean(True))
        tcp_rule.setMaxDestinationPortNumber(_pos_int(8080))
        tcp_rule.setTimeoutCheck(_pos_int(30))
        rule.setTransportLayerRule(tcp_rule)

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        tcp_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE/TCP-RULE")
        assert tcp_rule_element is not None
        assert [child.tag for child in tcp_rule_element] == ["CHECKSUM-VERIFICATION", "MAX-DESTINATION-PORT-NUMBER", "TIMEOUT-CHECK"]
        assert tcp_rule_element.find("CHECKSUM-VERIFICATION").text == "true"
        assert tcp_rule_element.find("MAX-DESTINATION-PORT-NUMBER").text == "8080"

    def test_write_partial_tcp_rule_omits_absent_elements(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        tcp_rule = TcpRule()
        tcp_rule.setTimeoutCheck(_pos_int(60))
        rule.setTransportLayerRule(tcp_rule)

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        tcp_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE/TCP-RULE")
        assert tcp_rule_element is not None
        assert [child.tag for child in tcp_rule_element] == ["TIMEOUT-CHECK"]
        assert tcp_rule_element.find("TIMEOUT-CHECK").text == "60"

    def test_write_plain_transport_layer_rule_keeps_identity_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setTransportLayerRule(TransportLayerRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        transport_rule_element = root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE")
        assert transport_rule_element is not None
        assert transport_rule_element.find("TCP-RULE") is None
        assert transport_rule_element.find("UDP-RULE") is None

    def test_write_no_rule_omits_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        assert root.find("FIREWALL-RULE/TRANSPORT-LAYER-RULE") is None

    def test_write_and_reparse_round_trip(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        tcp_rule = TcpRule()
        tcp_rule.setNumberOfParallelTcpSessions(_pos_int(4))
        tcp_rule.setStateManagementBasedOnTcpFlags(_boolean(True))
        tcp_rule.setTimeoutCheck(_pos_int(30))
        rule.setTransportLayerRule(tcp_rule)

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        ARXMLParser(options={"warning": True}).readFirewallRule(element, recovered)

        transport_rule = recovered.getTransportLayerRule()
        assert isinstance(transport_rule, TcpRule)
        assert transport_rule.getNumberOfParallelTcpSessions().getValue() == 4
        assert transport_rule.getStateManagementBasedOnTcpFlags().getValue() is True
        assert transport_rule.getTimeoutCheck().getValue() == 30

    def test_inactive_releases_refuse_activation(self):
        tcp_rule = TcpRule()
        tcp_rule.setTimeoutCheck(_pos_int(30))
        for writer_class in (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2, ARXMLWriterR21_11):
            with pytest.raises(NotImplementedError, match="Unsupported TcpRule"):
                writer_class().writeTcpRule(ET.Element("TCP-RULE"), tcp_rule)
