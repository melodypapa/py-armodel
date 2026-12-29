"""Writer/reader round-trip tests for BinaryManifestItemNumericalValue (Table 11.26, p.922)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import BinaryManifestItemNumericalValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Numerical, String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    from armodel.models import AUTOSAR

    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    return ARXMLWriterR4_0_3()


@pytest.fixture
def parser():
    return ARXMLParser()


def _new_value() -> BinaryManifestItemNumericalValue:
    value = BinaryManifestItemNumericalValue()
    value.setChecksum(String().setValue("31"))
    value.setValue(Numerical().setValue("4096"))
    return value


class TestWriteBinaryManifestItemNumericalValue:
    def test_write_value_element_in_xsd_order(self, writer):
        """
        The helper writes the ARObject S attribute (via the base helper) and the Table 11.26 VALUE
        element in the XSD BINARY-MANIFEST-ITEM-NUMERICAL-VALUE group order.
        """
        parent = ET.Element("PARENT")
        writer.writeBinaryManifestItemNumericalValue(parent, _new_value())
        element = parent.find("BINARY-MANIFEST-ITEM-NUMERICAL-VALUE")
        assert element is not None

        assert element.attrib["S"] == "31"
        assert [child.tag for child in element] == ["VALUE"]
        assert element.find("VALUE").text == "4096"

    def test_write_empty_element(self, writer):
        """
        With no attribute content, no child elements and no S attribute are emitted.
        """
        parent_2 = ET.Element("PARENT")
        writer.writeBinaryManifestItemNumericalValue(parent_2, BinaryManifestItemNumericalValue())
        element = parent_2.find("BINARY-MANIFEST-ITEM-NUMERICAL-VALUE")
        assert element is not None

        assert len(element) == 0
        assert "S" not in element.attrib


class TestBinaryManifestItemNumericalValueRoundTrip:
    def test_round_trip_preserves_field_values(self, writer, parser):
        """
        Write -> serialize -> parse keeps the checksum and the numerical value.
        """
        parent_3 = ET.Element("PARENT")
        writer.writeBinaryManifestItemNumericalValue(parent_3, _new_value())
        element = parent_3.find("BINARY-MANIFEST-ITEM-NUMERICAL-VALUE")
        assert element is not None
        xml = ET.tostring(element, encoding="unicode")

        parsed_element = ET.fromstring("<WRAP xmlns='%s'>%s</WRAP>" % (NS, xml))[0]
        value = parser.readBinaryManifestItemNumericalValue(parsed_element, BinaryManifestItemNumericalValue())

        assert value.getChecksum().getValue() == "31"
        assert value.getValue().getValue() == 4096

    def test_round_trip_empty_element(self, writer, parser):
        """
        A numerical value without content round-trips unset (no VALUE tag emitted).
        """
        parent_4 = ET.Element("PARENT")
        writer.writeBinaryManifestItemNumericalValue(parent_4, BinaryManifestItemNumericalValue())
        element = parent_4.find("BINARY-MANIFEST-ITEM-NUMERICAL-VALUE")
        assert element is not None
        xml = ET.tostring(element, encoding="unicode")

        assert "<VALUE>" not in xml

        parsed_element = ET.fromstring("<WRAP xmlns='%s'>%s</WRAP>" % (NS, xml))[0]
        value = parser.readBinaryManifestItemNumericalValue(parsed_element, BinaryManifestItemNumericalValue())

        assert value.getValue() is None
