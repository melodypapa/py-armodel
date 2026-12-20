"""Writer tests for the ChapterModel class (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.59).

ChapterModel is not an XML element: the CHAPTER-MODEL XSD group is inlined directly into
CHAPTER / PREDEFINED-CHAPTER, so its members are written under the owning element and it has
no ARObject attributes of its own.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.Chapters import ChapterContent, ChapterModel, TopicContent, TopicContentOrMsrQuery
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _parent():
    return AUTOSAR.getInstance().createARPackage("AUTOSAR")


def _full_model() -> ChapterModel:
    model = ChapterModel()
    model.setTimestamp(DateTime().setValue("2024-01-01T00:00:00+00:00"))
    paragraph = MultiLanguageParagraph()
    l1 = LParagraph()
    l1.setL("EN")
    l1.setValue("chapter content")
    paragraph.addL1(l1)
    block = DocumentationBlock()
    block.addP(paragraph)
    model.setChapterContent(ChapterContent().setTopicContent(TopicContentOrMsrQuery().setTopicContent(TopicContent().setBlockLevelContent(block))))
    return model


def _reparse(element: ET.Element) -> ChapterModel:
    element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    parsed = ET.fromstring(ET.tostring(element, encoding="unicode"))
    return ARXMLParser().readChapterModel(parsed, _parent())


class TestChapterModelWriter:
    def test_write_inlines_into_owning_element(self):
        """There is no CHAPTER-MODEL wrapper; members go directly under the owning CHAPTER element."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, _full_model())

        assert element.find("CHAPTER-MODEL") is None
        assert element.find("CHAPTER-CONTENT") is None
        assert element.find("P/L-1").text == "chapter content"

    def test_write_empty_chapter_model(self):
        """An empty ChapterModel writes no children."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel())

        assert list(element) == []

    def test_arobject_is_not_written(self):
        """ChapterModel has no element of its own, so its S/T must not leak onto the owning element."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, _full_model())

        assert element.get("T") is None

    def test_incoming_arobject_is_not_claimed(self):
        """The owning element's T belongs to CHAPTER, not to the inlined ChapterModel."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel())
        element.set("T", "2024-05-05T00:00:00+00:00")

        result = _reparse(element)

        assert result.getTimestamp() is None

    def test_payload_is_split_into_per_member_helpers(self):
        """readChapterModel / writeChapterModel dispatch one helper per aggregated member, in XSD
        sequenceOffset order (chapterContent 30 < topic1 170 < chapter 200) — Rule 0001.7 + 0001.11."""
        for name in ("readChapterModelChapterContent", "readChapterModelTopic1", "readChapterModelChapter"):
            assert callable(getattr(ARXMLParser, name)), name
        for name in ("writeChapterModelChapterContent", "writeChapterModelTopic1", "writeChapterModelChapter"):
            assert callable(getattr(ARXMLWriterR4_0_3, name)), name

    def test_chapter_model_write_read_roundtrip(self):
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, _full_model())

        result = _reparse(element)

        assert result.getChapterContent() is not None
        assert result.getChapterContent().getTopicContent() is not None
        assert result.getTopic1() is None
        assert result.getChapter() is None
