"""Writer tests for the LanguageSpecific abstract-class helpers (Table 9.97)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LanguageSpecific
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

TIMESTAMP = "2024-01-01T00:00:00+00:00"


class _ConcreteLanguageSpecific(LanguageSpecific):
    def __init__(self):
        super().__init__()


def _build() -> _ConcreteLanguageSpecific:
    item = _ConcreteLanguageSpecific().setL("EN").setValue("hello")
    item.setTimestamp(DateTime().setValue(TIMESTAMP))
    return item


def _parse(element: ET.Element) -> _ConcreteLanguageSpecific:
    written = element.find("L-2")
    assert written is not None
    written.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    result = _ConcreteLanguageSpecific()
    ARXMLParser().readLanguageSpecificContent(ET.fromstring(ET.tostring(written, encoding="unicode")), result)
    return result


class TestLanguageSpecificHelpers:
    def test_write_emits_l_attribute_and_text_under_caller_key(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setLanguageSpecific(element, "L-2", _build())

        written = element.find("L-2")
        assert written is not None
        assert written.attrib["L"] == "EN"
        assert written.text == "hello"
        assert list(written) == []

    def test_write_without_l_omits_attribute(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setLanguageSpecific(element, "L-2", _ConcreteLanguageSpecific().setValue("text"))

        written = element.find("L-2")
        assert written is not None
        assert "L" not in written.attrib
        assert written.text == "text"

    def test_language_specific_write_read_roundtrip(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setLanguageSpecific(element, "L-2", _build())

        result = _parse(element)

        assert result.getL() == "EN"
        assert result.getValue() == "hello"
        assert result.getTimestamp().getValue() == TIMESTAMP

    def test_arobject_level_round_trips(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setLanguageSpecific(element, "L-2", _build())

        assert element.find("L-2").attrib["T"] == TIMESTAMP

    def test_incoming_wire_is_read(self):
        element = ET.fromstring('<L-2 xmlns="http://autosar.org/schema/r4.0" T="2024-01-01T00:00:00+00:00" L="DE">Hallo</L-2>')

        result = _ConcreteLanguageSpecific()
        ARXMLParser().readLanguageSpecificContent(element, result)

        assert result.getL() == "DE"
        assert result.getValue() == "Hallo"
        assert result.getTimestamp().getValue() == TIMESTAMP
