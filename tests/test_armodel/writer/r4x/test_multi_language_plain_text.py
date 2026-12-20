"""Writer tests for MultiLanguagePlainText (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.95)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LPlainText
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguagePlainText
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

TIMESTAMP = "2024-01-01T00:00:00+00:00"
KEY = "USED-LANGUAGES"


def _build_l10(language: str, text: str) -> LPlainText:
    return LPlainText().setL(language).setValue(text)


def _build_paragraph() -> MultiLanguagePlainText:
    paragraph = MultiLanguagePlainText().addL10(_build_l10("EN", "hello")).addL10(_build_l10("DE", "hallo"))
    paragraph.setTimestamp(DateTime().setValue(TIMESTAMP))
    return paragraph


def _parse(element: ET.Element) -> MultiLanguagePlainText:
    assert element.find(KEY) is not None
    element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    result = ARXMLParser().getMultiLanguagePlainText(ET.fromstring(ET.tostring(element, encoding="unicode")), KEY)
    assert result is not None
    return result


class TestMultiLanguagePlainTextWriter:
    def test_write_emits_wrapper_with_l10_children(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setMultiLanguagePlainText(element, KEY, _build_paragraph())

        written = element.find(KEY)
        assert written is not None
        assert [child.tag for child in written] == ["L-10", "L-10"]

    def test_write_empty_omits_l10_children(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setMultiLanguagePlainText(element, KEY, MultiLanguagePlainText())

        written = element.find(KEY)
        assert written is not None
        assert list(written) == []

    def test_write_none_emits_nothing(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setMultiLanguagePlainText(element, KEY, None)

        assert list(element) == []

    def test_roundtrip_preserves_field_values_and_arobject_level(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setMultiLanguagePlainText(element, KEY, _build_paragraph())

        assert element.find(KEY).attrib["T"] == TIMESTAMP
        result = _parse(element)

        assert result.getTimestamp().getValue() == TIMESTAMP
        assert [(l10.getL(), l10.getValue()) for l10 in result.getL10s()] == [("EN", "hello"), ("DE", "hallo")]

    def test_incoming_wire_is_read(self):
        element = ET.fromstring(f'<ROOT xmlns="http://autosar.org/schema/r4.0"><{KEY} T="{TIMESTAMP}">' '<L-10 L="EN">hello</L-10><L-10 L="DE">hallo</L-10>' f"</{KEY}></ROOT>")

        result = ARXMLParser().getMultiLanguagePlainText(element, KEY)

        assert result is not None
        assert result.getTimestamp().getValue() == TIMESTAMP
        assert [l10.getValue() for l10 in result.getL10s()] == ["hello", "hallo"]
