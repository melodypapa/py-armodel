"""Writer tests for MsrQueryP1 (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.82)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.Chapters import TopicContent
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryP1, MsrQueryProps
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _build_full_query() -> MsrQueryP1:
    paragraph = MultiLanguageParagraph()
    l1 = LParagraph()
    l1.setL("EN")
    l1.setValue("paragraph content")
    paragraph.addL1(l1)
    block = DocumentationBlock()
    block.addP(paragraph)
    props = MsrQueryProps().setMsrQueryName(String().setValue("paragraph-query"))
    return MsrQueryP1().setMsrQueryProps(props).setMsrQueryResultP1(TopicContent().setBlockLevelContent(block))


class TestMsrQueryP1Writer:
    def test_write_msr_query_p1_writes_members_in_xsd_order(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().writeMsrQueryP1(element, _build_full_query())

        written = element.find("MSR-QUERY-P-1")
        assert written is not None
        assert [child.tag for child in written] == ["MSR-QUERY-PROPS", "P"]
        assert written.find("MSR-QUERY-PROPS/MSR-QUERY-NAME").text == "paragraph-query"

    def test_write_msr_query_p1_empty_omits_optional_children(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().writeMsrQueryP1(element, MsrQueryP1())

        written = element.find("MSR-QUERY-P-1")
        assert written is not None
        assert list(written) == []

    def test_msr_query_p1_write_read_roundtrip(self):
        writer_element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeMsrQueryP1(writer_element, _build_full_query())
        writer_element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        parsed = ET.fromstring(ET.tostring(writer_element, encoding="unicode"))

        parser = ARXMLParser()
        result = MsrQueryP1()
        parser.readMsrQueryP1(parser.find(parsed, "MSR-QUERY-P-1"), result)

        assert result.getMsrQueryProps().getMsrQueryName().getValue() == "paragraph-query"
        assert result.getMsrQueryResultP1().getBlockLevelContent().getPs()[0].getL1s()[0].getValue() == "paragraph content"
