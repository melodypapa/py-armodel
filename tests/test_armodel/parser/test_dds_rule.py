"""
Reader tests for the DdsRule child of FirewallRule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.117, p.726).

Covers the ten filter attributes behind the DDS-RULE element (APP-ID … WRITER-ENTITY-ID), the
absent-element case and the empty-element case.

Round-trip counterpart: tests/test_armodel/writer/r4x/test_dds_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import DdsRule, FirewallRule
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


class TestReadFirewallRuleDdsRule:
    def test_read_all_dds_attributes(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip(
            "<SHORT-NAME>Rule1</SHORT-NAME>"
            "<DDS-RULE>"
            "<APP-ID>1</APP-ID>"
            "<HOST-ID>2</HOST-ID>"
            "<INSTANCE-ID>3</INSTANCE-ID>"
            "<MAJOR-PROTOCOL-VERSION>4</MAJOR-PROTOCOL-VERSION>"
            "<MINOR-PROTOCOL-VERSION>5</MINOR-PROTOCOL-VERSION>"
            "<PRODUCT-ID>6</PRODUCT-ID>"
            "<READER-ENTITY-ID>7</READER-ENTITY-ID>"
            "<SUBMESSAGE-TYPE>8</SUBMESSAGE-TYPE>"
            "<VENDOR-ID>9</VENDOR-ID>"
            "<WRITER-ENTITY-ID>10</WRITER-ENTITY-ID>"
            "</DDS-RULE>"
        )
        rule = _rule()
        parser.readFirewallRule(element, rule)

        dds = rule.getDdsRule()
        assert isinstance(dds, DdsRule)
        assert dds.getAppId().getValue() == 1
        assert dds.getHostId().getValue() == 2
        assert dds.getInstanceId().getValue() == 3
        assert dds.getMajorProtocolVersion().getValue() == 4
        assert dds.getMinorProtocolVersion().getValue() == 5
        assert dds.getProductId().getValue() == 6
        assert dds.getReaderEntityId().getValue() == 7
        assert dds.getSubmessageType().getValue() == 8
        assert dds.getVendorId().getValue() == 9
        assert dds.getWriterEntityId().getValue() == 10

    def test_read_partial_dds_attributes(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip("<SHORT-NAME>Rule1</SHORT-NAME>" "<DDS-RULE>" "<SUBMESSAGE-TYPE>8</SUBMESSAGE-TYPE>" "</DDS-RULE>")
        rule = _rule()
        parser.readFirewallRule(element, rule)

        dds = rule.getDdsRule()
        assert dds.getSubmessageType().getValue() == 8
        assert dds.getAppId() is None
        assert dds.getHostId() is None
        assert dds.getInstanceId() is None
        assert dds.getMajorProtocolVersion() is None
        assert dds.getMinorProtocolVersion() is None
        assert dds.getProductId() is None
        assert dds.getReaderEntityId() is None
        assert dds.getVendorId() is None
        assert dds.getWriterEntityId() is None

    def test_read_no_dds_rule_element(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip("<SHORT-NAME>Rule1</SHORT-NAME>")
        rule = _rule()
        parser.readFirewallRule(element, rule)

        assert rule.getDdsRule() is None

    def test_read_empty_dds_rule_element(self):
        parser = ARXMLParser(options={"warning": True})
        element = _snip("<SHORT-NAME>Rule1</SHORT-NAME>" "<DDS-RULE/>")
        rule = _rule()
        parser.readFirewallRule(element, rule)

        dds = rule.getDdsRule()
        assert isinstance(dds, DdsRule)
        assert dds.getAppId() is None
        assert dds.getWriterEntityId() is None
