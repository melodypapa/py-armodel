"""
Reader tests for the UdpRule child of FirewallRule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.110, p.721).

Covers the FirewallRule.transportLayerRule choice: the TRANSPORT-LAYER-RULE element wraps a
single UDP-RULE child that owns no attributes of its own (the UDP-RULE group is an empty
sequence; the members it carries are inherited from TransportLayerRule), plus the
absent/childless cases (childless falls back to the abstract TransportLayerRule placeholder).

Round-trip counterpart: tests/test_armodel/writer/r4x/test_udp_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import FirewallRule, TransportLayerRule, UdpRule
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _snip(inner: str) -> ET.Element:
    return ET.fromstring(f"<FIREWALL-RULE xmlns='{NS}'>{inner}</FIREWALL-RULE>")


def _rule() -> FirewallRule:
    return FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")


class TestReadFirewallRuleUdpRule:
    def test_read_udp_rule_element(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip("<SHORT-NAME>Rule1</SHORT-NAME>" "<TRANSPORT-LAYER-RULE><UDP-RULE/></TRANSPORT-LAYER-RULE>")
        rule = _rule()
        parser.readFirewallRule(element, rule)

        transport_rule = rule.getTransportLayerRule()
        assert isinstance(transport_rule, UdpRule)
        assert isinstance(transport_rule, TransportLayerRule)

    def test_read_udp_rule_inherited_transport_layer_members(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip(
            "<SHORT-NAME>Rule1</SHORT-NAME>"
            "<TRANSPORT-LAYER-RULE>"
            "<UDP-RULE>"
            "<CHECKSUM-VERIFICATION>false</CHECKSUM-VERIFICATION>"
            "<MAX-SOURCE-PORT-NUMBER>9090</MAX-SOURCE-PORT-NUMBER>"
            "<MIN-DESTINATION-PORT-NUMBER>1000</MIN-DESTINATION-PORT-NUMBER>"
            "</UDP-RULE>"
            "</TRANSPORT-LAYER-RULE>"
        )
        rule = _rule()
        parser.readFirewallRule(element, rule)

        transport_rule = rule.getTransportLayerRule()
        assert isinstance(transport_rule, UdpRule)
        assert transport_rule.getChecksumVerification().getValue() is False
        assert transport_rule.getMaxSourcePortNumber().getValue() == 9090
        assert transport_rule.getMinDestinationPortNumber().getValue() == 1000

    def test_read_no_transport_layer_rule_element(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip("<SHORT-NAME>Rule1</SHORT-NAME>")
        rule = _rule()
        parser.readFirewallRule(element, rule)

        assert rule.getTransportLayerRule() is None

    def test_read_childless_transport_layer_rule_falls_back_to_abstract(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip("<SHORT-NAME>Rule1</SHORT-NAME>" "<TRANSPORT-LAYER-RULE/>")
        rule = _rule()
        parser.readFirewallRule(element, rule)

        assert type(rule.getTransportLayerRule()) is TransportLayerRule
