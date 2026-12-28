"""
Writer tests for the NetworkLayerRule child of FirewallRule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.105, p.718).

The abstract class owns an empty group (no own attributes), so a plain
NetworkLayerRule keeps the bare identity NETWORK-LAYER-RULE element (fallback),
and concrete subtypes Ipv4Rule/Ipv6Rule emit their subtype wrapper. Each writer
test runs on every supported release writer (R22-11–R26-11); inactive releases
refuse activation (Rule 0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_network_layer_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import FirewallRule, NetworkLayerRule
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


class TestWriteFirewallRuleNetworkLayerRule:
    def test_write_network_layer_rule_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setNetworkLayerRule(NetworkLayerRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        assert root.find("FIREWALL-RULE/NETWORK-LAYER-RULE") is not None

    def test_write_no_rule_omits_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        assert root.find("FIREWALL-RULE/NETWORK-LAYER-RULE") is None

    def test_write_and_reparse_round_trip(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        rule.setNetworkLayerRule(NetworkLayerRule())

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        ARXMLParser(options={"warning": True}).readFirewallRule(element, recovered)

        assert isinstance(recovered.getNetworkLayerRule(), NetworkLayerRule)

    def test_inactive_releases_refuse_activation(self):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        for writer_class in (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2, ARXMLWriterR21_11):
            with pytest.raises(NotImplementedError, match="Unsupported FirewallRule"):
                writer_class().writeFirewallRule(ET.Element("AR-PACKAGE"), rule)
