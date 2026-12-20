"""Writer tests for DefList (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.15).

The writer entry point writeDefList must emit the DEF-ITEM list in the XSD DEF-LIST
sequence (sequenceOffset 20) with the inherited ARObject / DocumentViewSelectable /
Paginateable attributes on the DEF-LIST element, and the document-level round-trip must
preserve the concrete DefList type and every field value with XSD validation ON.
"""

import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, NameTokens, String, ViewTokens
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import DefList
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import ChapterEnumBreak, KeepWithPreviousEnum
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _parent():
    return ET.Element("DOCUMENTATION-BLOCK")


def _build_def_list():
    def_list = DefList()
    def_list.setView(ViewTokens().setValue("FIBEX"))
    def_list.setSi(NameTokens().setValue("SI1"))
    def_list.setBreak(ChapterEnumBreak().setValue(ChapterEnumBreak.NO_BREAK))
    def_list.setKeepWithPrevious(KeepWithPreviousEnum().setValue(KeepWithPreviousEnum.KEEP))

    first = def_list.createDefItem("d1")
    first.setHelpEntry(String().setValue("d1-help"))
    first.setDef(_make_block("first"))
    second = def_list.createDefItem("d2")
    second.setDef(_make_block("second"))
    return def_list


def _make_block(value):
    block = DocumentationBlock()
    paragraph = MultiLanguageParagraph()
    l1 = LParagraph()
    l1.setL("EN")
    l1.setValue(value)
    paragraph.addL1(l1)
    block.addP(paragraph)
    return block


class TestDefListWriter:
    def test_write_emits_children_in_xsd_order(self):
        """DEF-ITEM children emit in XSD order (sequenceOffset 20) and the inherited attributes land on DEF-LIST."""
        parent = _parent()
        ARXMLWriterR4_0_3().writeDefList(parent, _build_def_list())

        element = parent[0]
        assert element.tag == "DEF-LIST"
        assert element.attrib["VIEW"] == "FIBEX"
        assert element.attrib["SI"] == "SI1"
        assert element.attrib["BREAK"] == "NO-BREAK"
        assert element.attrib["KEEP-WITH-PREVIOUS"] == "KEEP"
        assert [child.tag for child in element] == ["DEF-ITEM", "DEF-ITEM"]
        assert [child.find("SHORT-NAME").text for child in element] == ["d1", "d2"]
        assert element[0].attrib["HELP-ENTRY"] == "d1-help"

    def test_write_emits_own_variation_point_after_the_def_items(self):
        """The XSD-declared VARIATION-POINT on the DEF-LIST element itself (mmt.qualifiedName="DefList.variationPoint") emits after the DEF-ITEMs (sequenceOffset 10000)."""
        def_list = _build_def_list()
        variation_point = VariationPoint()
        variation_point.setShortLabel(Identifier().setValue("LISTVP"))
        def_list.setVariationPoint(variation_point)

        parent = _parent()
        ARXMLWriterR4_0_3().writeDefList(parent, def_list)

        assert [child.tag for child in parent[0]] == ["DEF-ITEM", "DEF-ITEM", "VARIATION-POINT"]
        assert parent[0][2].find("SHORT-LABEL").text == "LISTVP"

    def test_write_empty_def_list_emits_bare_element(self):
        """An empty DefList emits a bare <DEF-LIST/> (the entry list is minOccurs=0 and the attributes are optional)."""
        parent = _parent()
        ARXMLWriterR4_0_3().writeDefList(parent, DefList())

        assert len(parent) == 1
        assert parent[0].tag == "DEF-LIST"
        assert len(parent[0]) == 0
        assert parent[0].attrib == {}

    def test_write_omits_wrapper_when_none(self):
        """writeDefList(element, None) emits nothing."""
        parent = _parent()
        ARXMLWriterR4_0_3().writeDefList(parent, None)

        assert len(parent) == 0

    def test_write_read_round_trip(self):
        """save → reload preserves the concrete DefList type and every field value (XSD validation ON)."""
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        swc = pkg.createApplicationSwComponentType("App")

        def_list = _build_def_list()
        variation_point = VariationPoint()
        variation_point.setShortLabel(Identifier().setValue("LISTVP"))
        def_list.setVariationPoint(variation_point)

        intro = DocumentationBlock()
        intro.setDefList(def_list)
        swc.setIntroduction(intro)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            swc_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0]
            reparsed = swc_2.getIntroduction().getDefList()

            assert isinstance(reparsed, DefList)
            assert reparsed.getView().getValue() == "FIBEX"
            assert reparsed.getSi().getValue() == "SI1"
            assert reparsed.getBreak().getValue() == "NO-BREAK"
            assert reparsed.getKeepWithPrevious().getValue() == "KEEP"
            assert [item.getShortName() for item in reparsed.getDefItems()] == ["d1", "d2"]
            assert reparsed.getDefItems()[0].getHelpEntry().getValue() == "d1-help"
            assert [item.getDef().getPs()[0].getL1s()[0].getValue() for item in reparsed.getDefItems()] == ["first", "second"]
            assert reparsed.getVariationPoint().getShortLabel().getValue() == "LISTVP"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
