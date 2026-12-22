"""Writer round-trip tests for NPdu (Table 6.21, p.343).

Serialized through writeNPdu; NPdu adds no own children (the N-PDU group of
AUTOSAR_00052.xsd, l.83999, is an empty <xsd:sequence/>; the N-PDU complexType,
l.84009, stacks the inherited groups AR-OBJECT .. PDU, I-PDU, N-PDU). The tests
exercise writeNPdu, which must dispatch to writeIPdu (Base = IPdu) exactly once
for the inherited levels — the Pdu level (HAS-DYNAMIC-LENGTH, LENGTH), the IPdu
level (CONTAINED-I-PDU-PROPS) and the ARObject/Identifiable base attributes
(S/T, UUID).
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
    NPdu,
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
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<N-PDU>", "<N-PDU xmlns='%s'>" % NS, 1))


def _populate_props() -> ContainedIPduProps:
    props = ContainedIPduProps()
    semantics = ContainedIPduCollectionSemanticsEnum()
    semantics.setValue(ContainedIPduCollectionSemanticsEnum.QUEUED)
    props.setCollectionSemantics(semantics)

    header_id = PositiveInteger()
    header_id.setValue("4")
    props.setHeaderIdShortHeader(header_id)
    return props


def _populate(pdu: NPdu):
    has_dynamic_length = Boolean()
    has_dynamic_length.setValue(True)
    pdu.setHasDynamicLength(has_dynamic_length)

    length = UnlimitedInteger()
    length.setValue("8")
    pdu.setLength(length)

    pdu.setContainedIPduProps(_populate_props())


def _write(pdu: NPdu) -> ET.Element:
    parent = ET.Element("AR-PACKAGE")
    ARXMLWriterR4_0_3().writeNPdu(parent, pdu)
    return parent.find("N-PDU")


class TestWriteNPdu:
    def test_write_empty(self):
        pdu = NPdu(AUTOSAR.getInstance(), "NPdu1")
        node = _write(pdu)

        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        pdu = NPdu(AUTOSAR.getInstance(), "NPdu1")
        _populate(pdu)

        node = _write(pdu)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER

    def test_write_full_field_values(self):
        pdu = NPdu(AUTOSAR.getInstance(), "NPdu1")
        _populate(pdu)

        node = _write(pdu)
        assert node.find("HAS-DYNAMIC-LENGTH").text == "true"
        assert node.find("LENGTH").text == "8"

        props_node = node.find("CONTAINED-I-PDU-PROPS")
        assert props_node.find("COLLECTION-SEMANTICS").text == "QUEUED"
        assert props_node.find("HEADER-ID-SHORT-HEADER").text == "4"

    def test_round_trip_full(self):
        pdu = NPdu(AUTOSAR.getInstance(), "NPdu1")
        _populate(pdu)

        node = _write(pdu)
        reloaded = NPdu(AUTOSAR.getInstance(), "NPdu1")
        ARXMLParser().readNPdu(_with_ns(node), reloaded)

        assert reloaded.getShortName() == "NPdu1"
        assert reloaded.getHasDynamicLength().getValue() is True
        assert reloaded.getLength().getValue() == 8

        props = reloaded.getContainedIPduProps()
        assert isinstance(props, ContainedIPduProps)
        assert props.getCollectionSemantics().getValue() == "QUEUED"
        assert props.getHeaderIdShortHeader().getValue() == 4

    def test_round_trip_base_level_attributes(self):
        pdu = NPdu(AUTOSAR.getInstance(), "NPdu1")
        pdu.setUuid(String().setValue(UUID_VALUE))
        pdu.setChecksum(String().setValue("5"))
        pdu.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))

        node = _write(pdu)
        assert node.attrib["UUID"] == UUID_VALUE
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"

        reloaded = NPdu(AUTOSAR.getInstance(), "NPdu1")
        ARXMLParser().readNPdu(_with_ns(node), reloaded)

        assert reloaded.getUuid().getValue() == UUID_VALUE
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_round_trip_empty(self):
        pdu = NPdu(AUTOSAR.getInstance(), "NPdu1")

        node = _write(pdu)
        reloaded = NPdu(AUTOSAR.getInstance(), "NPdu1")
        ARXMLParser().readNPdu(_with_ns(node), reloaded)

        assert reloaded.getHasDynamicLength() is None
        assert reloaded.getLength() is None
        assert reloaded.getContainedIPduProps() is None
