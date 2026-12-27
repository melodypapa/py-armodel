"""
Writer tests for the DdsRule child of FirewallRule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.117, p.726).

Checks the child element values and the XSD sequence order (APP-ID, HOST-ID, INSTANCE-ID,
MAJOR-PROTOCOL-VERSION, MINOR-PROTOCOL-VERSION, PRODUCT-ID, READER-ENTITY-ID,
SUBMESSAGE-TYPE, VENDOR-ID, WRITER-ENTITY-ID), the absent-element case and the
write→parse round-trip. Each writer test runs on every supported release writer
(R22-11–R26-11); inactive releases refuse activation (Rule 0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_dds_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import DdsRule, FirewallRule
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
    dds = DdsRule()
    dds.setAppId(_pos_int(1))
    dds.setHostId(_pos_int(2))
    dds.setInstanceId(_pos_int(3))
    dds.setMajorProtocolVersion(_pos_int(4))
    dds.setMinorProtocolVersion(_pos_int(5))
    dds.setProductId(_pos_int(6))
    dds.setReaderEntityId(_pos_int(7))
    dds.setSubmessageType(_pos_int(8))
    dds.setVendorId(_pos_int(9))
    dds.setWriterEntityId(_pos_int(10))
    rule.setDdsRule(dds)
    return rule


class TestWriteFirewallRuleDdsRule:
    def test_write_all_attributes_in_xsd_order(self, writer):
        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, _full_rule())

        dds_el = root.find("FIREWALL-RULE/DDS-RULE")
        assert dds_el is not None
        assert [child.tag for child in dds_el] == [
            "APP-ID",
            "HOST-ID",
            "INSTANCE-ID",
            "MAJOR-PROTOCOL-VERSION",
            "MINOR-PROTOCOL-VERSION",
            "PRODUCT-ID",
            "READER-ENTITY-ID",
            "SUBMESSAGE-TYPE",
            "VENDOR-ID",
            "WRITER-ENTITY-ID",
        ]
        assert dds_el.find("APP-ID").text == "1"
        assert dds_el.find("HOST-ID").text == "2"
        assert dds_el.find("INSTANCE-ID").text == "3"
        assert dds_el.find("MAJOR-PROTOCOL-VERSION").text == "4"
        assert dds_el.find("MINOR-PROTOCOL-VERSION").text == "5"
        assert dds_el.find("PRODUCT-ID").text == "6"
        assert dds_el.find("READER-ENTITY-ID").text == "7"
        assert dds_el.find("SUBMESSAGE-TYPE").text == "8"
        assert dds_el.find("VENDOR-ID").text == "9"
        assert dds_el.find("WRITER-ENTITY-ID").text == "10"

    def test_write_partial_rule_omits_absent_elements(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        dds = DdsRule()
        dds.setSubmessageType(_pos_int(8))
        rule.setDdsRule(dds)

        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        dds_el = root.find("FIREWALL-RULE/DDS-RULE")
        assert dds_el is not None
        assert [child.tag for child in dds_el] == ["SUBMESSAGE-TYPE"]
        assert dds_el.find("SUBMESSAGE-TYPE").text == "8"

    def test_write_no_rule_omits_element(self, writer):
        rule = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, rule)

        assert root.find("FIREWALL-RULE/DDS-RULE") is None

    def test_write_and_reparse_round_trip(self, writer):
        root = ET.Element("AR-PACKAGE")
        writer.writeFirewallRule(root, _full_rule())

        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = FirewallRule(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "Rule1")
        ARXMLParser(options={"warning": True}).readFirewallRule(element, recovered)

        dds = recovered.getDdsRule()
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

    def test_inactive_releases_refuse_activation(self):
        dds = DdsRule()
        for writer_class in (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2, ARXMLWriterR21_11):
            with pytest.raises(NotImplementedError, match="Unsupported DdsRule in releases"):
                writer_class().writeDdsRule(ET.Element("DDS-RULE"), dds)
