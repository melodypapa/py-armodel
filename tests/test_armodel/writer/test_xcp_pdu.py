"""Writer round-trip tests for XcpPdu (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 6.25,
p.188; R23-11 XSD XCP-PDU, atp.Status="removed"). The XCP-PDU group is empty, so
writeXcpPdu must dispatch to writeIPdu exactly once for the inherited levels.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    DateTime,
    PositiveInteger,
    String,
    UnlimitedInteger,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ContainedIPduCollectionSemanticsEnum,
    ContainedIPduProps,
    XcpPdu,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.arxml_writer import ARXMLWriter

NS = "http://autosar.org/schema/r4.0"
UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"
XSD_CHILD_ORDER = ["HAS-DYNAMIC-LENGTH", "LENGTH", "CONTAINED-I-PDU-PROPS"]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<XCP-PDU>", "<XCP-PDU xmlns='%s'>" % NS, 1))


def _populate(pdu: XcpPdu):
    pdu.setHasDynamicLength(Boolean().setValue(True))
    pdu.setLength(UnlimitedInteger().setValue("8"))
    props = ContainedIPduProps()
    semantics = ContainedIPduCollectionSemanticsEnum()
    semantics.setValue(ContainedIPduCollectionSemanticsEnum.QUEUED)
    props.setCollectionSemantics(semantics)
    props.setHeaderIdShortHeader(PositiveInteger().setValue("4"))
    pdu.setContainedIPduProps(props)


def _write(pdu: XcpPdu) -> ET.Element:
    parent = ET.Element("AR-PACKAGE")
    ARXMLWriter().writeXcpPdu(parent, pdu)
    return parent.find("XCP-PDU")


class TestWriteXcpPdu:
    def test_write_empty(self):
        node = _write(XcpPdu(None, "XcpPdu1"))
        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        pdu = XcpPdu(None, "XcpPdu1")
        _populate(pdu)
        node = _write(pdu)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER
        assert node.find("HAS-DYNAMIC-LENGTH").text == "true"
        assert node.find("LENGTH").text == "8"

    def test_round_trip_full(self):
        pdu = XcpPdu(None, "XcpPdu1")
        _populate(pdu)
        reloaded = XcpPdu(None, "XcpPdu1")
        ARXMLParser().readXcpPdu(_with_ns(_write(pdu)), reloaded)
        assert reloaded.getShortName() == "XcpPdu1"
        assert reloaded.getHasDynamicLength().getValue() is True
        assert reloaded.getLength().getValue() == 8
        props = reloaded.getContainedIPduProps()
        assert isinstance(props, ContainedIPduProps)
        assert props.getCollectionSemantics().getValue() == "QUEUED"
        assert props.getHeaderIdShortHeader().getValue() == 4

    def test_round_trip_base_level_attributes(self):
        pdu = XcpPdu(None, "XcpPdu1")
        pdu.setUuid(String().setValue(UUID_VALUE))
        pdu.setChecksum(String().setValue("5"))
        pdu.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))
        node = _write(pdu)
        assert node.attrib["UUID"] == UUID_VALUE
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"
        reloaded = XcpPdu(None, "XcpPdu1")
        ARXMLParser().readXcpPdu(_with_ns(node), reloaded)
        assert reloaded.getUuid().getValue() == UUID_VALUE
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_arpackage_dispatch_writes_element(self):
        package = AUTOSAR.getInstance().createARPackage("XcpPdus")
        pdu = package.createXcpPdu("XcpPdu1")
        pdu.setLength(UnlimitedInteger().setValue("8"))
        parent = ET.Element("AR-PACKAGE")
        ARXMLWriter().writeARPackageElements(parent, package)
        node = parent.find("ELEMENTS/XCP-PDU")
        assert node is not None
        assert node.find("SHORT-NAME").text == "XcpPdu1"
        assert node.find("LENGTH").text == "8"
