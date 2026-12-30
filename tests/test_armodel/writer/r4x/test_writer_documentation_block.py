"""Reader/writer round-trip tests for DocumentationBlock child elements (Table 9.1)."""

import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import StandardNameEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Enumerations import XmlSpaceEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, Identifier, NameToken, NameTokens, RefType, String, ViewTokens
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import DefList, LabeledItem, LabeledList
from armodel.models.M2.MSR.Documentation.BlockElements.Note import Note, NoteTypeEnum
from armodel.models.M2.MSR.Documentation.BlockElements.OasisExchangeTable import FloatEnum, PgwideEnum
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import ChapterEnumBreak, KeepWithPreviousEnum
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryArg, MsrQueryP2, MsrQueryProps
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LLongName, LOverviewParagraph, LParagraph, LVerbatim
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageOverviewParagraph, MultiLanguageParagraph, MultiLanguageVerbatim
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11


class TestDocumentationBlockRoundTrip:
    def _build(self, document):
        pkg = document.createARPackage("AUTOSAR")
        swc = pkg.createApplicationSwComponentType("App")

        intro = DocumentationBlock()

        paragraph = MultiLanguageParagraph()
        l1 = LParagraph()
        l1.setL("EN")
        l1.setValue("paragraph text")
        paragraph.addL1(l1)
        intro.addP(paragraph)

        note_text = DocumentationBlock()
        note_paragraph = MultiLanguageParagraph()
        l1_note = LParagraph()
        l1_note.setL("EN")
        l1_note.setValue("note paragraph")
        note_paragraph.addL1(l1_note)
        note_text.addP(note_paragraph)
        note = Note()
        note.setNoteType(NoteTypeEnum().setValue(NoteTypeEnum.HINT))
        note.setNoteText(note_text)
        note_label = MultilanguageLongName()
        l4 = LLongName()
        l4.l = "EN"
        l4.value = "note label"
        note_label.addL4(l4)
        note.setLabel(note_label)
        note.setSi(NameTokens().setValue("SI1"))
        note.setView(ViewTokens().setValue("Default"))
        note.setBreak(ChapterEnumBreak().setValue(ChapterEnumBreak.NO_BREAK))
        note.setKeepWithPrevious(KeepWithPreviousEnum().setValue(KeepWithPreviousEnum.KEEP))
        note.setVariationPoint(VariationPoint())
        intro.setNote(note)

        trace_text = DocumentationBlock()
        trace_paragraph = MultiLanguageParagraph()
        l1_trace = LOverviewParagraph()
        l1_trace.setL("EN")
        l1_trace.setValue("trace paragraph")
        trace_paragraph.addL1(l1_trace)
        trace_text.addP(trace_paragraph)
        trace = intro.createTrace("TraceableText")
        trace.setText(trace_text)

        structured_req = intro.createStructuredReq("StructuredReq")
        structured_req.setDate(DateTime().setValue("2023-11-01"))
        structured_req.addAppliesTo(StandardNameEnum().setValue("AP"))
        structured_req.setImportance(String().setValue("HIGH"))
        structured_req.setIssuedBy(String().setValue("AUTOSAR"))
        structured_req.setType(String().setValue("enhancement"))
        structured_req.setConflicts(DocumentationBlock())
        structured_req.addTestedItemRef(RefType().setDest("TRACEABLE").setValue("/AUTOSAR/Requirement"))
        structured_req.setVariationPoint(VariationPoint())

        def_list = DefList()
        def_list.createDefItem("DefItem1")
        intro.setDefList(def_list)

        labeled_item = LabeledItem()
        item_label = MultiLanguageOverviewParagraph()
        l2 = LOverviewParagraph()
        l2.setL("EN")
        l2.setValue("label")
        item_label.addL2(l2)
        labeled_item.setItemLabel(item_label)
        labeled_list = LabeledList()
        labeled_list.addLabeledItem(labeled_item)
        intro.setLabeledList(labeled_list)

        verbatim = MultiLanguageVerbatim()
        l5 = LVerbatim()
        l5.setL("EN")
        l5.setValue("verbatim text")
        # xml:space is use="required" on L-VERBATIM (WHITESPACE-CONTROLLED group);
        # the writer emits only what the model holds, so the caller sets it.
        l5.setXmlSpace(XmlSpaceEnum().setValue(XmlSpaceEnum.PRESERVE))
        verbatim.addL5(l5)
        verbatim.setFloat(FloatEnum().setValue(FloatEnum.NO_FLOAT))
        verbatim.setPgwide(PgwideEnum().setValue(PgwideEnum.PGWIDE))
        intro.setVerbatim(verbatim)

        msr_query_arg = MsrQueryArg()
        msr_query_arg.setArg(String().setValue("value"))
        msr_query_arg.setSi(NameToken().setValue("ARG"))
        msr_query_props = MsrQueryProps()
        msr_query_props.setMsrQueryName(String().setValue("QUERY"))
        msr_query_props.addMsrQueryArg(msr_query_arg)
        msr_query_p2 = MsrQueryP2()
        msr_query_p2.setMsrQueryProps(msr_query_props)
        intro.setMsrQueryP2(msr_query_p2)

        intro.setFormula(MlFormula())

        swc.setIntroduction(intro)
        return swc

    def test_round_trip(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        self._build(document)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR23_11().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            swc_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0]
            intro = swc_2.getIntroduction()
            assert intro is not None
            assert len(intro.getPs()) == 1
            assert intro.getPs()[0].getL1s()[0].getValue() == "paragraph text"

            note = intro.getNote()
            assert note is not None
            assert note.getNoteType().getValue() == NoteTypeEnum.HINT
            assert note.getNoteText().getPs()[0].getL1s()[0].getValue() == "note paragraph"
            assert note.getLabel().getL4s()[0].getValue() == "note label"
            assert note.getSi().getValue() == "SI1"
            assert note.getView().getValue() == "Default"
            assert note.getBreak().getValue() == ChapterEnumBreak.NO_BREAK
            assert note.getKeepWithPrevious().getValue() == KeepWithPreviousEnum.KEEP
            assert note.getVariationPoint() is not None

            trace = intro.getTrace()
            assert trace is not None
            assert trace.getText().getPs()[0].getL1s()[0].getValue() == "trace paragraph"

            structured_req = intro.getStructuredReq()
            assert structured_req is not None
            assert structured_req.getImportance().getValue() == "HIGH"
            assert structured_req.getIssuedBy().getValue() == "AUTOSAR"
            assert structured_req.getDate().getValue() == "2023-11-01"
            assert structured_req.getAppliesTos()[0].getValue() == "AP"
            assert structured_req.getConflicts() is not None
            assert structured_req.getTestedItemRefs()[0].getValue() == "/AUTOSAR/Requirement"
            assert structured_req.getTestedItemRefs()[0].getDest() == "TRACEABLE"
            assert structured_req.getVariationPoint() is not None

            def_list = intro.getDefList()
            assert def_list is not None
            assert len(def_list.getDefItems()) == 1

            labeled_list = intro.getLabeledList()
            assert labeled_list is not None
            assert labeled_list.getLabeledItems()[0].getItemLabel().getL2s()[0].getValue() == "label"

            verbatim = intro.getVerbatim()
            assert verbatim is not None
            assert verbatim.getL5s()[0].getValue() == "verbatim text"
            assert verbatim.getFloat().getValue() == FloatEnum.NO_FLOAT
            assert verbatim.getPgwide().getValue() == PgwideEnum.PGWIDE

            msr_query_p2 = intro.getMsrQueryP2()
            assert msr_query_p2 is not None
            assert msr_query_p2.getMsrQueryProps().getMsrQueryName().getValue() == "QUERY"
            assert msr_query_p2.getMsrQueryProps().getMsrQueryArgs()[0].getArg().getValue() == "value"

            assert intro.getFormula() is not None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        swc = pkg.createApplicationSwComponentType("App")
        swc.setIntroduction(DocumentationBlock())

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            swc_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0]
            intro = swc_2.getIntroduction()
            assert intro.getPs() == []
            assert intro.getDefList() is None
            assert intro.getNote() is None
            assert intro.getTrace() is None
            assert intro.getStructuredReq() is None
            assert intro.getLabeledList() is None
            assert intro.getVerbatim() is None
            assert intro.getMsrQueryP2() is None
            assert intro.getFormula() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestDocumentationBlockArObjectState:
    def test_write_documentation_block_writes_s_and_t(self):
        """writeDocumentationBlock must call writeARObject so the inherited S/T state is emitted (Rule 0025)."""
        block = DocumentationBlock()
        block.setChecksum(String().setValue("cs-db"))
        block.setTimestamp(DateTime().setValue("2023-04-04T00:00:00Z"))

        element = ET.Element("ROOT")
        ARXMLWriterR4_0_3().setDocumentationBlock(element, "INTRODUCTION", block)

        written = element.find("INTRODUCTION")
        assert written is not None
        assert written.attrib["S"] == "cs-db"
        assert written.attrib["T"] == "2023-04-04T00:00:00Z"


class TestSetNote:
    def test_writes_full_note_in_xsd_order(self):
        """Table 9.27 + XSD group NOTE: NOTE-TYPE/SI/VIEW/BREAK/KEEP-WITH-PREVIOUS attributes, LABEL, inline DOCUMENTATION-BLOCK content (no NOTE-TEXT wrapper), VARIATION-POINT last (offset 10000)."""
        note = Note()
        note.setNoteType(NoteTypeEnum().setValue(NoteTypeEnum.HINT))
        note.setSi(NameTokens().setValue("SI1"))
        note.setView(ViewTokens().setValue("Default"))
        note.setBreak(ChapterEnumBreak().setValue(ChapterEnumBreak.NO_BREAK))
        note.setKeepWithPrevious(KeepWithPreviousEnum().setValue(KeepWithPreviousEnum.KEEP))

        label = MultilanguageLongName()
        l4 = LLongName()
        l4.l = "EN"
        l4.value = "the label"
        label.addL4(l4)
        note.setLabel(label)

        note_text = DocumentationBlock()
        paragraph = MultiLanguageParagraph()
        l1 = LParagraph()
        l1.setL("EN")
        l1.setValue("note paragraph")
        paragraph.addL1(l1)
        note_text.addP(paragraph)
        note.setNoteText(note_text)

        variation_point = VariationPoint()
        short_label = Identifier()
        short_label.setValue("VP1")
        variation_point.setShortLabel(short_label)
        note.setVariationPoint(variation_point)

        parent = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeNote(parent, note)

        written = parent[0]
        assert written.tag == "NOTE"
        assert written.attrib["NOTE-TYPE"] == NoteTypeEnum.HINT
        assert written.attrib["SI"] == "SI1"
        assert written.attrib["VIEW"] == "Default"
        assert written.attrib["BREAK"] == ChapterEnumBreak.NO_BREAK
        assert written.attrib["KEEP-WITH-PREVIOUS"] == KeepWithPreviousEnum.KEEP
        assert written.find("LABEL/L-4").text == "the label"
        assert written.find("NOTE-TEXT") is None
        assert written.find("P/L-1").text == "note paragraph"
        assert [child.tag for child in written] == ["LABEL", "P", "VARIATION-POINT"]

    def test_none_note_writes_nothing(self):
        parent = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeNote(parent, None)
        assert len(parent) == 0

    def test_structured_req_removed_standard_name_tokens_round_trip(self):
        """R24-11-R26-11 removed TA/TC XSD tokens parse and re-emit verbatim (Rule 0011 compatibility path)."""
        from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq
        from armodel.validation.validator import ARXMLValidator

        AUTOSAR.getInstance().new()
        pkg = AUTOSAR.getInstance().createARPackage("P")
        xml = (
            '<STRUCTURED-REQ xmlns="http://autosar.org/schema/r4.0">'
            "<SHORT-NAME>R</SHORT-NAME>"
            "<APPLIES-TO-DEPENDENCIES><APPLIES-TO>TA</APPLIES-TO><APPLIES-TO>TC</APPLIES-TO></APPLIES-TO-DEPENDENCIES>"
            "</STRUCTURED-REQ>"
        )
        req = StructuredReq(pkg, "R")
        ARXMLParser().readStructuredReq(ET.fromstring(xml), req)
        assert [v.getValue() for v in req.getAppliesTos()] == [StandardNameEnum.TA, StandardNameEnum.TC]
        assert req.getAppliesTos()[0].getEnumValues() == (StandardNameEnum.AP, StandardNameEnum.CP, StandardNameEnum.FO)

        parent = ET.Element("ROOT")
        ARXMLWriterR26_11().writeStructuredReq(parent, req)
        written = parent.find("STRUCTURED-REQ")
        assert [e.text for e in written.findall("APPLIES-TO-DEPENDENCIES/APPLIES-TO")] == ["TA", "TC"]

        # The XSD still declares TA/TC as enumeration facets (atp.Status=removed is only an appinfo tag),
        # so both R23-11 and R26-11 schema validation accept them while rejecting bogus tokens.
        # xsd-skip: template contains %s placeholders substituted with valid/removed tokens at runtime
        doc_template = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<AUTOSAR xmlns="http://autosar.org/schema/r4.0" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
            'xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00055.xsd">'
            "<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>P</SHORT-NAME><ELEMENTS>"
            "<APPLICATION-SW-COMPONENT-TYPE><SHORT-NAME>A</SHORT-NAME><INTRODUCTION>"
            "<STRUCTURED-REQ><SHORT-NAME>R</SHORT-NAME><APPLIES-TO-DEPENDENCIES><APPLIES-TO>%s</APPLIES-TO>"
            "</APPLIES-TO-DEPENDENCIES></STRUCTURED-REQ>"
            "</INTRODUCTION></APPLICATION-SW-COMPONENT-TYPE>"
            "</ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>"
        )
        for schema in ("R23-11/AUTOSAR_00052.xsd", "R26-11/AUTOSAR_00055.xsd"):
            validator = ARXMLValidator("src/armodel/validation/schemas/" + schema)
            for token in ("TA", "TC"):
                assert validator.validate_string(doc_template % token) == [], (schema, token)
            assert validator.validate_string(doc_template % "BOGUS") != [], schema
