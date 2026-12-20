import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, Identifier, TimeValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import UdpNmNode
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


class MockParent(ARObject):
    def __init__(self):
        super().__init__()


def _bool(value):
    boolean = Boolean()
    boolean.setValue(value)
    return boolean


def _time(value):
    time_value = TimeValue()
    time_value.setValue(value)
    return time_value


def _vp(label):
    vp = VariationPoint()
    vp.setShortLabel(Identifier().setValue(label))
    return vp


def _new_node():
    node = UdpNmNode(MockParent(), "UdpNmNode")
    node.setAllNmMessagesKeepAwake(_bool(True))
    node.setNmMsgCycleOffset(_time("0.02"))
    return node


_XSD_ELEMENT_ORDER = [
    "ALL-NM-MESSAGES-KEEP-AWAKE",
    "NM-MSG-CYCLE-OFFSET",
]


class TestWriteUdpNmNode:
    def test_write_udp_nm_node_element_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeUdpNmNode(parent, _new_node())
        node_element = parent.find("UDP-NM-NODE")
        tags = [child.tag for child in node_element if child.tag != "SHORT-NAME"]
        assert tags == _XSD_ELEMENT_ORDER
        assert node_element.find("COMMUNICATION-CONNECTOR-REF") is None
        assert node_element.find("NM-PN-HANDLE-MULTIPLE-NETWORK-REQUESTS") is None

    def test_write_udp_nm_node_empty(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeUdpNmNode(parent, UdpNmNode(MockParent(), "Empty"))
        node_element = parent.find("UDP-NM-NODE")
        tags = [child.tag for child in node_element if child.tag != "SHORT-NAME"]
        assert tags == []

    def test_write_udp_nm_node_round_trip_field_values(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeUdpNmNode(parent, _new_node())
        parent.set("xmlns", NS)
        root = ET.fromstring(ET.tostring(parent, encoding="unicode")).find("{%s}UDP-NM-NODE" % NS)
        node = UdpNmNode(MockParent(), "UdpNmNode")
        ARXMLParser().readUdpNmNode(root, node)
        assert node.getAllNmMessagesKeepAwake().getValue() is True
        assert node.getNmMsgCycleOffset().getValue() == 0.02

    def test_write_udp_nm_node_writes_variation_point_last(self):
        node = _new_node()
        node.setVariationPoint(_vp("VP1"))
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeUdpNmNode(parent, node)
        node_element = parent.find("UDP-NM-NODE")
        tags = [child.tag for child in node_element if child.tag != "SHORT-NAME"]
        assert tags == _XSD_ELEMENT_ORDER + ["VARIATION-POINT"]
        assert node_element.find("VARIATION-POINT/SHORT-LABEL").text == "VP1"

    def test_write_udp_nm_node_round_trips_variation_point(self):
        node = _new_node()
        node.setVariationPoint(_vp("VP1"))
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeUdpNmNode(parent, node)
        parent.set("xmlns", NS)
        root = ET.fromstring(ET.tostring(parent, encoding="unicode")).find("{%s}UDP-NM-NODE" % NS)
        parsed = UdpNmNode(MockParent(), "UdpNmNode")
        ARXMLParser().readUdpNmNode(root, parsed)
        assert parsed.getVariationPoint() is not None
        assert parsed.getVariationPoint().getShortLabel().getValue() == "VP1"
