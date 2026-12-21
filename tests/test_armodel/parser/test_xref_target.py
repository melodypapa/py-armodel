"""Reader tests for the XrefTarget inline text element."""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import XrefTarget
from armodel.parser.arxml_parser import ARXMLParser


class TestXrefTargetParser:
    def test_read_xref_target_parses_inherited_content(self):
        parent = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"><XREF-TARGET><SHORT-NAME>TARGET</SHORT-NAME><LONG-NAME-1>Target label</LONG-NAME-1></XREF-TARGET></PARENT>')
        parser = ARXMLParser()
        element = parser.find(parent, "XREF-TARGET")
        target = XrefTarget(AUTOSAR.getInstance(), parser.getShortName(element))

        parser.readXrefTarget(element, target)

        assert target.getShortName() == "TARGET"
        assert target.getLongName1().getMixedString() == "Target label"

    def test_read_xref_target_without_element_returns_none(self):
        parent = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"/>')

        assert ARXMLParser().find(parent, "XREF-TARGET") is None
