"""Reader tests for DefList (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.15).

The reader entry point readDefList must populate the DEF-ITEM list and the inherited
ARObject / DocumentViewSelectable / Paginateable attributes (S, T, VIEW, SI, BREAK,
KEEP-WITH-PREVIOUS) — asserting field values and the concrete type, not just wrapper
presence.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import DefList
from armodel.parser.arxml_parser import ARXMLParser


def _block(inner):
    return ET.fromstring('<DOCUMENTATION-BLOCK xmlns="http://autosar.org/schema/r4.0">' + inner + "</DOCUMENTATION-BLOCK>")


class TestDefListParser:
    def test_read_full_def_list_populates_all_members(self):
        """S/T/VIEW/SI/BREAK/KEEP-WITH-PREVIOUS and both DEF-ITEMs land on the model (field values, not wrapper presence)."""
        parser = ARXMLParser()
        element = _block(
            '<DEF-LIST S="CSUM" T="2020-01-01T00:00:00+00:00" VIEW="FIBEX" SI="SI1" BREAK="NO-BREAK" KEEP-WITH-PREVIOUS="KEEP">'
            '<DEF-ITEM HELP-ENTRY="d1-help"><SHORT-NAME>d1</SHORT-NAME><DEF><P><L-1 L="EN">first</L-1></P></DEF></DEF-ITEM>'
            '<DEF-ITEM><SHORT-NAME>d2</SHORT-NAME><DEF><P><L-1 L="EN">second</L-1></P></DEF></DEF-ITEM>'
            "</DEF-LIST>"
        )

        def_list = DefList()
        parser.readDefList(parser.find(element, "DEF-LIST"), def_list)

        assert isinstance(def_list, DefList)
        assert def_list.getChecksum().getValue() == "CSUM"
        assert def_list.getTimestamp().getValue() == "2020-01-01T00:00:00+00:00"
        assert def_list.getView().getValue() == "FIBEX"
        assert def_list.getSi().getValue() == "SI1"
        assert def_list.getBreak().getValue() == "NO-BREAK"
        assert def_list.getKeepWithPrevious().getValue() == "KEEP"
        assert [item.getShortName() for item in def_list.getDefItems()] == ["d1", "d2"]
        assert def_list.getDefItems()[0].getHelpEntry().getValue() == "d1-help"
        assert [item.getDef().getPs()[0].getL1s()[0].getValue() for item in def_list.getDefItems()] == ["first", "second"]

    def test_read_def_list_reads_its_own_variation_point(self):
        """The XSD-declared VARIATION-POINT on the DEF-LIST element itself (mmt.qualifiedName="DefList.variationPoint") is read onto the DefList — not onto a DEF-ITEM."""
        parser = ARXMLParser()
        element = _block("<DEF-LIST><VARIATION-POINT><SHORT-LABEL>LISTVP</SHORT-LABEL></VARIATION-POINT></DEF-LIST>")

        def_list = DefList()
        parser.readDefList(parser.find(element, "DEF-LIST"), def_list)

        assert def_list.getVariationPoint().getShortLabel().getValue() == "LISTVP"
        assert def_list.getDefItems() == []

    def test_read_empty_def_list_leaves_optional_members_unset(self):
        """An empty <DEF-LIST/> reads with no entries and unset inherited attributes (all are minOccurs=0 in the XSD)."""
        parser = ARXMLParser()

        element = _block("<DEF-LIST/>")
        def_list = DefList()
        parser.readDefList(parser.find(element, "DEF-LIST"), def_list)

        assert isinstance(def_list, DefList)
        assert def_list.getDefItems() == []
        assert def_list.getChecksum() is None
        assert def_list.getTimestamp() is None
        assert def_list.getView() is None
        assert def_list.getSi() is None
        assert def_list.getBreak() is None
        assert def_list.getKeepWithPrevious() is None
        assert def_list.getVariationPoint() is None

    def test_read_absent_def_list_returns_none(self):
        """No DEF-LIST child ⇒ the DocumentationBlock aggregate stays None (the optional-aggregate contract)."""
        parser = ARXMLParser()
        element = _block('<P><L-1 L="EN">text</L-1></P>')

        block = DocumentationBlock()
        parser.readDocumentationBlockContent(element, block)

        assert block.getDefList() is None

    def test_read_def_list_through_documentation_block(self):
        """The consumer path DocumentationBlock.defList populates the DEF-LIST through readDefList (Rule 0001.7)."""
        parser = ARXMLParser()
        element = ET.fromstring(
            '<WRAPPER xmlns="http://autosar.org/schema/r4.0">'
            "<DOCUMENTATION-BLOCK>"
            "<DEF-LIST><DEF-ITEM><SHORT-NAME>d1</SHORT-NAME>"
            '<DEF><P><L-1 L="EN">first</L-1></P></DEF></DEF-ITEM></DEF-LIST>'
            "</DOCUMENTATION-BLOCK>"
            "</WRAPPER>"
        )

        block = parser.getDocumentationBlock(element, "DOCUMENTATION-BLOCK")

        def_list = block.getDefList()
        assert isinstance(def_list, DefList)
        assert def_list.getDefItems()[0].getShortName() == "d1"
        assert def_list.getDefItems()[0].getDef().getPs()[0].getL1s()[0].getValue() == "first"
