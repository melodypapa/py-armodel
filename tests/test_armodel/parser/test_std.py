"""Reader tests for the Std inline text element."""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Std
from armodel.parser.arxml_parser import ARXMLParser


class TestStdParser:
    def test_read_std_parses_all_child_elements(self):
        parent = ET.fromstring(
            '<PARENT xmlns="http://autosar.org/schema/r4.0"><STD><SHORT-NAME>S1</SHORT-NAME><SUBTITLE>standard</SUBTITLE><STATE>final</STATE><DATE>2026-09-12</DATE><URL>https://example.com/std</URL><POSITION>section 1</POSITION></STD></PARENT>'
        )
        parser = ARXMLParser()
        element = parser.find(parent, "STD")
        std = Std(AUTOSAR.getInstance(), parser.getShortName(element))

        parser.readStd(element, std)

        assert std.getShortName() == "S1"
        assert std.getSubtitle().getValue() == "standard"
        assert std.getState().getValue() == "final"
        assert std.getDate().getValue() == "2026-09-12"
        assert std.getUrl().getValue().getText() == "https://example.com/std"
        assert std.getPosition().getValue() == "section 1"

    def test_read_std_ignores_attribute_form(self):
        parent = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"><STD DATE="2026-09-12" POSITION="section 1" STATE="final" SUBTITLE="standard"/></PARENT>')
        parser = ARXMLParser()
        element = parser.find(parent, "STD")
        std = Std(AUTOSAR.getInstance(), "STD")

        parser.readStd(element, std)

        assert std.getDate() is None
        assert std.getPosition() is None
        assert std.getState() is None
        assert std.getSubtitle() is None

    def test_read_std_without_element_returns_none(self):
        parent = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"/>')

        assert ARXMLParser().find(parent, "STD") is None
