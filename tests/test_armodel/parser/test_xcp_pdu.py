"""Parser tests for XcpPdu (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 6.25, p.188;
R23-11 XSD XCP-PDU, atp.Status="removed"). The XCP-PDU group (AUTOSAR_00052.xsd
L130950) is empty, so readXcpPdu must dispatch to readIPdu exactly once for the
inherited Pdu / IPdu / Identifiable / ARObject levels.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, UnlimitedInteger
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import ContainedIPduProps, XcpPdu
from armodel.parser.arxml_parser import ARXMLParser
from tests.test_armodel.parser._helpers import _snip

NS = "http://autosar.org/schema/r4.0"
UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestReadXcpPdu:
    def test_read_full(self):
        xml = f"""<XCP-PDU xmlns='{NS}' UUID='{UUID_VALUE}'>
            <SHORT-NAME>XcpPdu1</SHORT-NAME>
            <HAS-DYNAMIC-LENGTH>true</HAS-DYNAMIC-LENGTH>
            <LENGTH>8</LENGTH>
            <CONTAINED-I-PDU-PROPS>
                <COLLECTION-SEMANTICS>QUEUED</COLLECTION-SEMANTICS>
                <HEADER-ID-SHORT-HEADER>4</HEADER-ID-SHORT-HEADER>
            </CONTAINED-I-PDU-PROPS>
        </XCP-PDU>"""
        pdu = XcpPdu(None, "XcpPdu1")
        ARXMLParser().readXcpPdu(ET.fromstring(xml), pdu)

        assert pdu.getShortName() == "XcpPdu1"
        assert isinstance(pdu.getHasDynamicLength(), Boolean)
        assert pdu.getHasDynamicLength().getValue() is True
        assert isinstance(pdu.getLength(), UnlimitedInteger)
        assert pdu.getLength().getValue() == 8
        props = pdu.getContainedIPduProps()
        assert isinstance(props, ContainedIPduProps)
        assert props.getCollectionSemantics().getValue() == "QUEUED"
        assert props.getHeaderIdShortHeader().getValue() == 4

    def test_read_base_level_attributes(self):
        xml = f"<XCP-PDU xmlns='{NS}' UUID='{UUID_VALUE}' S='5' T='2025-04-04T00:00:00Z'><SHORT-NAME>XcpPdu1</SHORT-NAME></XCP-PDU>"
        pdu = XcpPdu(None, "XcpPdu1")
        ARXMLParser().readXcpPdu(ET.fromstring(xml), pdu)

        assert pdu.getUuid().getValue() == UUID_VALUE
        assert pdu.getChecksum().getValue() == "5"
        assert pdu.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_read_minimal(self):
        pdu = XcpPdu(None, "XcpPdu1")
        ARXMLParser().readXcpPdu(_snip("<SHORT-NAME>XcpPdu1</SHORT-NAME>", root_tag="XCP-PDU"), pdu)

        assert pdu.getShortName() == "XcpPdu1"
        assert pdu.getHasDynamicLength() is None
        assert pdu.getLength() is None
        assert pdu.getContainedIPduProps() is None

    def test_arpackage_dispatch_reads_element(self):
        package = AUTOSAR.getInstance().createARPackage("XcpPdus")
        element = _snip("<ELEMENTS><XCP-PDU><SHORT-NAME>XcpPdu1</SHORT-NAME><LENGTH>8</LENGTH></XCP-PDU></ELEMENTS>", root_tag="AR-PACKAGE")
        ARXMLParser().readARPackageElements(element, package)
        pdu = package.getReferrableElement("XcpPdu1", XcpPdu)
        assert pdu is not None
        assert pdu.getLength().getValue() == 8
