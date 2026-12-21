"""Reader tests for MixedContentForParagraph."""

from xml.etree import ElementTree as ET

from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import SlParagraph
from armodel.parser.arxml_parser import ARXMLParser


class TestMixedContentForParagraphParser:
    def test_read_mixed_content_for_paragraph(self):
        content = SlParagraph()
        element = ET.fromstring('<P xmlns="http://autosar.org/schema/r4.0"><BR/><TT>term</TT></P>')

        ARXMLParser().readMixedContentForParagraph(element, content)

        assert content.getBr() is not None
        assert content.getTt().getTerm().getValue() == "term"

    def test_read_mixed_content_for_paragraph_std_and_xdoc_child_elements(self):
        content = SlParagraph()
        element = ET.fromstring(
            '<P xmlns="http://autosar.org/schema/r4.0"><STD><SHORT-NAME>S1</SHORT-NAME><SUBTITLE>standard</SUBTITLE><STATE>final</STATE><DATE>2026-09-12</DATE></STD><XDOC><SHORT-NAME>D1</SHORT-NAME><NUMBER>DOC-1</NUMBER><PUBLISHER>Publisher</PUBLISHER></XDOC></P>'
        )

        ARXMLParser().readMixedContentForParagraph(element, content)

        std = content.getStd()
        xdoc = content.getXdoc()
        assert std.getShortName() == "S1"
        assert std.parent is content
        assert std.getSubtitle().getValue() == "standard"
        assert std.getState().getValue() == "final"
        assert std.getDate().getValue() == "2026-09-12"
        assert xdoc.getShortName() == "D1"
        assert xdoc.parent is content
        assert xdoc.getNumber().getValue() == "DOC-1"
        assert xdoc.getPublisher().getValue() == "Publisher"
