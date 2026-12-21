"""Writer round-trip tests for XcpPdu (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.25, p.188; R23-11 XSD XCP-PDU, atp.Status="removed").

Serialized through writeXcpPdu; XcpPdu adds no own children (the XCP-PDU group
of AUTOSAR_00052.xsd, l.130950, is an empty <xsd:sequence/>; the XCP-PDU
complexType, l.130962, stacks AR-OBJECT .. PDU, I-PDU, XCP-PDU). The tests
exercise writeXcpPdu, which must dispatch to writeIPdu (Base = IPdu) exactly
once for the inherited levels — the Pdu level (HAS-DYNAMIC-LENGTH, LENGTH), the
IPdu level (CONTAINED-I-PDU-PROPS) and the ARObject/Identifiable base attributes
(S/T, UUID). XCP-PDU is a package-level element (AR-PACKAGE choice, l.5519), so
writeARPackageElement must emit it.
"""

import os
import tempfile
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
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"

XSD_CHILD_ORDER = [
    "HAS-DYNAMIC-LENGTH",
    "LENGTH",
    "CONTAINED-I-PDU-PROPS",
]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<XCP-PDU>", "<XCP-PDU xmlns='%s'>" % NS, 1))


def _populate_props() -> ContainedIPduProps:
    props = ContainedIPduProps()
    semantics = ContainedIPduCollectionSemanticsEnum()
    semantics.setValue(ContainedIPduCollectionSemanticsEnum.QUEUED)
    props.setCollectionSemantics(semantics)

    header_id = PositiveInteger()
    header_id.setValue("4")
    props.setHeaderIdShortHeader(header_id)
    return props


def _populate(pdu: XcpPdu):
    has_dynamic_length = Boolean()
    has_dynamic_length.setValue(True)
    pdu.setHasDynamicLength(has_dynamic_length)

    length = UnlimitedInteger()
    length.setValue("8")
    pdu.setLength(length)

    pdu.setContainedIPduProps(_populate_props())


def _write(pdu: XcpPdu) -> ET.Element:
    parent = ET.Element("AR-PACKAGE")
    ARXMLWriterR4_0_3().writeXcpPdu(parent, pdu)
    return parent.find("XCP-PDU")


class TestWriteXcpPdu:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_empty(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        node = _write(pdu)

        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        _populate(pdu)

        node = _write(pdu)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER

    def test_write_full_field_values(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        _populate(pdu)

        node = _write(pdu)
        assert node.find("HAS-DYNAMIC-LENGTH").text == "true"
        assert node.find("LENGTH").text == "8"

        props_node = node.find("CONTAINED-I-PDU-PROPS")
        assert props_node.find("COLLECTION-SEMANTICS").text == "QUEUED"
        assert props_node.find("HEADER-ID-SHORT-HEADER").text == "4"

    def test_round_trip_full(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        _populate(pdu)

        node = _write(pdu)
        reloaded = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        ARXMLParser().readXcpPdu(_with_ns(node), reloaded)

        assert reloaded.getShortName() == "XcpPdu1"
        assert reloaded.getHasDynamicLength().getValue() is True
        assert reloaded.getLength().getValue() == 8

        props = reloaded.getContainedIPduProps()
        assert isinstance(props, ContainedIPduProps)
        assert props.getCollectionSemantics().getValue() == "QUEUED"
        assert props.getHeaderIdShortHeader().getValue() == 4

    def test_round_trip_base_level_attributes(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        pdu.setUuid(String().setValue(UUID_VALUE))
        pdu.setChecksum(String().setValue("5"))
        pdu.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))

        node = _write(pdu)
        assert node.attrib["UUID"] == UUID_VALUE
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"

        reloaded = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        ARXMLParser().readXcpPdu(_with_ns(node), reloaded)

        assert reloaded.getUuid().getValue() == UUID_VALUE
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_round_trip_empty(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")

        node = _write(pdu)
        reloaded = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        ARXMLParser().readXcpPdu(_with_ns(node), reloaded)

        assert reloaded.getHasDynamicLength() is None
        assert reloaded.getLength() is None
        assert reloaded.getContainedIPduProps() is None

    def test_write_ar_package_element_dispatch(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        _populate(pdu)

        parent = ET.Element("AR-PACKAGE")
        ARXMLWriterR4_0_3().writeARPackageElement(parent, pdu)

        node = parent.find("XCP-PDU")
        assert node is not None
        assert node.find("LENGTH").text == "8"


class TestXcpPduDocumentRoundTrip:
    def test_round_trip_xcp_pdu_in_ar_package(self):
        AUTOSAR.getInstance().new()
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        document.schema_location = "http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd"
        pkg = document.createARPackage("Pdus")
        pdu = pkg.createXcpPdu("XcpPdu1")
        _populate(pdu)
        pdu.setUuid(String().setValue(UUID_VALUE))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            pdu_2 = document_2.getARPackages()[0].getReferrableElement("XcpPdu1", XcpPdu)
            assert isinstance(pdu_2, XcpPdu)
            assert pdu_2.getUuid().getValue() == UUID_VALUE
            assert pdu_2.getHasDynamicLength().getValue() is True
            assert pdu_2.getLength().getValue() == 8
            props = pdu_2.getContainedIPduProps()
            assert props is not None
            assert props.getCollectionSemantics().getValue() == "QUEUED"
            assert props.getHeaderIdShortHeader().getValue() == 4
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
