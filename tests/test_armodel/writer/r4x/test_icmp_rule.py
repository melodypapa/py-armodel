"""
Writer tests for the IcmpRule nested child of Ipv4Rule/Ipv6Rule (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table 12.108, p.720).

The ICMP-RULE element never appears standalone: it is a child of IPV-4-RULE / IPV-6-RULE,
which wrap the FirewallRule.networkLayerRule choice. Coverage exercises the writeIcmpRule
helper directly: it emits the members in XSD order (CHECKSUM-VERIFICATION → CODE → TYPE)
inside a caller-created ICMP-RULE element, omits absent members, and the write→parse round-trip
recovers the values — each exercised on every supported release writer (R22-11–R26-11); inactive
releases refuse activation (Rule 0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_icmp_rule.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import IcmpRule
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


class TestWriteIcmpRule:
    def test_write_full_icmp_rule_in_xsd_order(self, writer):
        icmp_rule = IcmpRule()
        icmp_rule.setChecksumVerification(_boolean(True))
        icmp_rule.setCode(_pos_int(3))
        icmp_rule.setType(_pos_int(8))

        parent = ET.Element("PARENT")
        writer.writeIcmpRule(parent, icmp_rule)
        element = parent.find("ICMP-RULE")
        assert element is not None

        assert [child.tag for child in element] == ["CHECKSUM-VERIFICATION", "CODE", "TYPE"]
        assert element.find("CHECKSUM-VERIFICATION").text == "true"
        assert element.find("CODE").text == "3"
        assert element.find("TYPE").text == "8"

    def test_write_partial_icmp_rule_omits_absent_elements(self, writer):
        icmp_rule = IcmpRule()
        icmp_rule.setCode(_pos_int(0))

        parent_2 = ET.Element("PARENT")
        writer.writeIcmpRule(parent_2, icmp_rule)
        element = parent_2.find("ICMP-RULE")
        assert element is not None

        assert [child.tag for child in element] == ["CODE"]
        assert element.find("CODE").text == "0"

    def test_write_and_reparse_round_trip(self, writer):
        icmp_rule = IcmpRule()
        icmp_rule.setChecksumVerification(_boolean(True))
        icmp_rule.setCode(_pos_int(3))
        icmp_rule.setType(_pos_int(8))

        parent_3 = ET.Element("PARENT")
        writer.writeIcmpRule(parent_3, icmp_rule)
        element = parent_3.find("ICMP-RULE")
        assert element is not None

        inner = ET.tostring(element).decode("utf-8")
        parsed = ET.fromstring(f"<WRAP xmlns='{QNS}'>{inner}</WRAP>")[0]

        recovered = IcmpRule()
        ARXMLParser(options={"warning": True}).readIcmpRule(parsed, recovered)

        assert recovered.getChecksumVerification().getValue() is True
        assert recovered.getCode().getValue() == 3
        assert recovered.getType().getValue() == 8

    def test_inactive_releases_refuse_activation(self):
        icmp_rule = IcmpRule()
        icmp_rule.setCode(_pos_int(3))
        for writer_class in (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2, ARXMLWriterR21_11):
            with pytest.raises(NotImplementedError, match="Unsupported IcmpRule"):
                writer_class().writeIcmpRule(ET.Element("ICMP-RULE"), icmp_rule)
