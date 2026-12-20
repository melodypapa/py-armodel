"""Writer tests for the ChapterOrMsrQuery class (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.81).

Multiplicity note: the PDF `Mult.` column renders `1` for `chapter`, but XSD group
CHAPTER-OR-MSR-QUERY (00052) declares `pureMM.maxOccurs="-1"` (unbounded) and the wire format
permits N CHAPTER elements per choice. Confirmed by the user at the TopicOrMsrQuery 9b (2026-10-11)
that the XSD-backed list shape is authoritative, so multiple chapters are written and round-tripped.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String
from armodel.models.M2.MSR.Documentation.Chapters import ChapterModel, ChapterOrMsrQuery, TopicOrMsrQuery
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryChapter, MsrQueryProps
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _parent():
    return AUTOSAR.getInstance().createARPackage("AUTOSAR")


def _full_query() -> ChapterOrMsrQuery:
    query = ChapterOrMsrQuery()
    query.setTimestamp(DateTime().setValue("2024-01-01T00:00:00+00:00"))
    query.createChapter("NestedA")
    query.createChapter("NestedB")
    query.setMsrQueryChapter(MsrQueryChapter().setMsrQueryProps(MsrQueryProps().setMsrQueryName(String().setValue("chapter-query"))))
    return query


def _reparse(element: ET.Element) -> ChapterModel:
    element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    parsed = ET.fromstring(ET.tostring(element, encoding="unicode"))
    return ARXMLParser().readChapterModel(parsed, _parent())


class TestChapterOrMsrQueryWriter:
    def test_write_emits_chapters_and_msr_query_in_place(self):
        """ChapterOrMsrQuery owns no wrapper element: XSD complexType CHAPTER-OR-MSR-QUERY is an inline
        choice, so writeChapterModel splices CHAPTER / MSR-QUERY-CHAPTER into the owning element."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setChapter(_full_query()))

        assert [child.tag for child in element] == ["CHAPTER", "CHAPTER", "MSR-QUERY-CHAPTER"]
        assert [c.find("SHORT-NAME").text for c in element.findall("CHAPTER")] == ["NestedA", "NestedB"]

    def test_write_empty_chapter_or_msr_query(self):
        """An empty ChapterOrMsrQuery contributes no payload children."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setChapter(ChapterOrMsrQuery()))

        assert list(element) == []

    def test_chapter_or_msr_query_does_not_write_arobject(self):
        """ChapterOrMsrQuery's inherited ARObject level is deliberately NOT written: the owning
        CHAPTER element already carries its own AR-OBJECT attributes."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setChapter(_full_query()))

        assert element.get("T") is None
        assert element.get("S") is None

    def test_inlined_groups_do_not_overwrite_owner_attributes(self):
        """With a distinct T set on both the ChapterOrMsrQuery and its sibling TopicOrMsrQuery,
        neither may overwrite the owning element's attributes."""
        query = ChapterOrMsrQuery()
        query.setTimestamp(DateTime().setValue("2024-01-01T00:00:00+00:00"))
        query.createChapter("NestedA")
        topic_query = TopicOrMsrQuery()
        topic_query.setTimestamp(DateTime().setValue("2024-02-02T00:00:00+00:00"))
        topic_query.createTopic1("TopicA")

        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setChapter(query).setTopic1(topic_query))

        assert element.get("T") is None

    def test_chapter_or_msr_query_write_read_roundtrip(self):
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setChapter(_full_query()))

        result = _reparse(element)

        query = result.getChapter()
        assert query is not None
        assert [chapter.getShortName() for chapter in query.getChapters()] == ["NestedA", "NestedB"]
        assert query.getMsrQueryChapter() is not None
        assert query.getMsrQueryChapter().getMsrQueryProps().getMsrQueryName().getValue() == "chapter-query"
