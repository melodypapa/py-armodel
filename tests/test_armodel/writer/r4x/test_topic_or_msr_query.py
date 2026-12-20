"""Writer tests for the TopicOrMsrQuery class (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.80).

Multiplicity note: the PDF `Mult.` column renders `1` for `topic1`, but XSD group
TOPIC-OR-MSR-QUERY (00052) declares `pureMM.maxOccurs="-1"` (unbounded) and the wire format
permits N TOPIC-1 elements per choice. Confirmed by the user at 9b (2026-10-11) that the
XSD-backed list shape is authoritative, so multiple topics are written and round-tripped here.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String
from armodel.models.M2.MSR.Documentation.Chapters import ChapterModel, TopicOrMsrQuery
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryProps, MsrQueryTopic1
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _parent():
    return AUTOSAR.getInstance().createARPackage("AUTOSAR")


def _full_query() -> TopicOrMsrQuery:
    query = TopicOrMsrQuery()
    query.setTimestamp(DateTime().setValue("2024-01-01T00:00:00+00:00"))
    query.createTopic1("TopicA")
    query.createTopic1("TopicB")
    query.setMsrQueryTopic1(MsrQueryTopic1().setMsrQueryProps(MsrQueryProps().setMsrQueryName(String().setValue("topic-query"))))
    return query


def _reparse(element: ET.Element) -> ChapterModel:
    element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    parsed = ET.fromstring(ET.tostring(element, encoding="unicode"))
    return ARXMLParser().readChapterModel(parsed, _parent())


class TestTopicOrMsrQueryWriter:
    def test_write_emits_topics_and_msr_query_in_place(self):
        """TopicOrMsrQuery owns no wrapper element: XSD complexType TOPIC-OR-MSR-QUERY is an inline
        choice, so writeChapterModel splices TOPIC-1 / MSR-QUERY-TOPIC-1 into the owning element."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setTopic1(_full_query()))

        assert [child.tag for child in element] == ["TOPIC-1", "TOPIC-1", "MSR-QUERY-TOPIC-1"]
        assert [t.find("SHORT-NAME").text for t in element.findall("TOPIC-1")] == ["TopicA", "TopicB"]

    def test_write_empty_topic_or_msr_query(self):
        """An empty TopicOrMsrQuery contributes no payload children."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setTopic1(TopicOrMsrQuery()))

        assert list(element) == []

    def test_topic_or_msr_query_does_not_write_arobject(self):
        """TopicOrMsrQuery's inherited ARObject level is deliberately NOT written: there is no
        CHAPTER-MODEL element in either release, so the owning CHAPTER element's AR-OBJECT
        attributes must not be overwritten by an inlined group."""
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setTopic1(_full_query()))

        assert element.get("T") is None
        assert element.get("S") is None

    def test_topic_or_msr_query_write_read_roundtrip(self):
        element = ET.Element("CHAPTER")
        ARXMLWriterR4_0_3().writeChapterModel(element, ChapterModel().setTopic1(_full_query()))

        result = _reparse(element)

        query = result.getTopic1()
        assert query is not None
        assert [topic.getShortName() for topic in query.getTopic1s()] == ["TopicA", "TopicB"]
        assert query.getMsrQueryTopic1() is not None
        assert query.getMsrQueryTopic1().getMsrQueryProps().getMsrQueryName().getValue() == "topic-query"
