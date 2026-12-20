"""Writer tests for MultiLanguageOverviewParagraph (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.90)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LOverviewParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageOverviewParagraph
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

TIMESTAMP = "2024-01-01T00:00:00+00:00"
KEY = "DESC"


def _build_l2(language: str, text: str) -> LOverviewParagraph:
    return LOverviewParagraph().setL(language).setValue(text)


def _build_paragraph() -> MultiLanguageOverviewParagraph:
    paragraph = MultiLanguageOverviewParagraph().addL2(_build_l2("EN", "first")).addL2(_build_l2("DE", "second"))
    paragraph.setTimestamp(DateTime().setValue(TIMESTAMP))
    return paragraph


def _parse(element: ET.Element) -> MultiLanguageOverviewParagraph:
    assert element.find(KEY) is not None
    element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    result = ARXMLParser().getMultiLanguageOverviewParagraph(ET.fromstring(ET.tostring(element, encoding="unicode")), KEY)
    assert result is not None
    return result


class TestMultiLanguageOverviewParagraphWriter:
    def test_write_emits_wrapper_with_l2_children(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setMultiLanguageOverviewParagraph(element, KEY, _build_paragraph())

        written = element.find(KEY)
        assert written is not None
        assert [child.tag for child in written] == ["L-2", "L-2"]

    def test_write_empty_omits_l2_children(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setMultiLanguageOverviewParagraph(element, KEY, MultiLanguageOverviewParagraph())

        written = element.find(KEY)
        assert written is not None
        assert list(written) == []

    def test_write_none_emits_nothing(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setMultiLanguageOverviewParagraph(element, KEY, None)

        assert list(element) == []

    def test_roundtrip_preserves_field_values_and_arobject_level(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setMultiLanguageOverviewParagraph(element, KEY, _build_paragraph())

        assert element.find(KEY).attrib["T"] == TIMESTAMP
        result = _parse(element)

        assert result.getTimestamp().getValue() == TIMESTAMP
        assert [(l2.getL(), l2.getValue()) for l2 in result.getL2s()] == [("EN", "first"), ("DE", "second")]

    def test_incoming_wire_is_read(self):
        element = ET.fromstring(f'<ROOT xmlns="http://autosar.org/schema/r4.0"><{KEY} T="{TIMESTAMP}">' '<L-2 L="EN">first</L-2><L-2 L="DE">second</L-2>' f"</{KEY}></ROOT>")

        result = ARXMLParser().getMultiLanguageOverviewParagraph(element, KEY)

        assert result is not None
        assert result.getTimestamp().getValue() == TIMESTAMP
        assert [l2.getValue() for l2 in result.getL2s()] == ["first", "second"]
