"""Phase D: targeted tests for uncovered internal parser methods.

Each test directly invokes an internal method on ARXMLParser with a minimal
XML snippet, lifting coverage on specific handler bodies that the dispatch
tests in test_arxml_parser_dispatch.py only route around.

Focus areas (from coverage report on arxml_parser.py):
- SDG / Sd / SdgCaption / SdgSdxRefs parsing (lines 250-323)
- DocRevision / Modification parsing (lines 293-323)
- getVariableAccesses branching (lines 426-457)
"""

import logging
import xml.etree.ElementTree as ET

import pytest

from armodel.models import (
    AdminData,
    Annotation,
    BswModuleDescription,
    CompositeNetworkRepresentation,
    DocRevision,
    DocumentationBlock,
    Graphic,
    MlFigure,
    RunnableEntity,
    Sdg,
    SdgContents,
    SwAxisGrouped,
    SwAxisIndividual,
    SwCalprmAxis,
    SwCalprmAxisSet,
    SwDataDefProps,
    SwPointerTargetProps,
)
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import NameTokens
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import (
    J1939NodeName,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import (
    EndToEndTransformationDescription,
)
from armodel.models.M2.MSR.Documentation.BlockElements import Colspec
from armodel.models.M2.MSR.Documentation.BlockElements.Note import Note, NoteTypeEnum
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import ChapterEnumBreak, KeepWithPreviousEnum
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser()


def _snip(inner: str, root_tag: str = "ROOT", **attributes) -> ET.Element:
    attrs = " ".join(f'{key}="{value}"' for key, value in attributes.items())
    return ET.fromstring(f"<{root_tag} xmlns='{NS}' {attrs}>{inner}</{root_tag}>")


# ==================== SDG (Service Data Group) ====================


class TestSdgParsing:
    def test_getSdg_minimal(self, parser):
        element = _snip(
            "<SD GID='MyGroup'>value1</SD>",
            root_tag="SDG",
        )
        sdg_obj = Sdg()
        parser.readSdg(element, sdg_obj)
        sdg = sdg_obj
        assert isinstance(sdg, Sdg)

    def test_getSdg_with_caption(self, parser):
        element = _snip(
            "<SDG-CAPTION><SHORT-NAME>Caption1</SHORT-NAME></SDG-CAPTION>",
            root_tag="SDG",
        )
        sdg_obj_2 = Sdg()
        parser.readSdg(element, sdg_obj_2)
        sdg = sdg_obj_2
        assert sdg is not None

    def test_getSdg_with_nested_sdg(self, parser):
        element = _snip(
            "<SDG GID='Inner'><SD>x</SD></SDG>",
            root_tag="SDG",
        )
        sdg_obj_3 = Sdg()
        parser.readSdg(element, sdg_obj_3)
        sdg = sdg_obj_3
        assert sdg is not None

    def test_getSdg_with_sdx_refs(self, parser):
        element = _snip(
            "<SDX-REF DEST='SOMETHING'>/path/to/ref</SDX-REF>",
            root_tag="SDG",
        )
        sdg_obj_4 = Sdg()
        parser.readSdg(element, sdg_obj_4)
        sdg = sdg_obj_4
        assert sdg is not None

    def test_readAdminDataSdgs(self, parser):
        element = _snip("<SDGS>" "<SDG GID='A'><SD>x</SD></SDG>" "<SDG GID='B'><SD>y</SD></SDG>" "</SDGS>")
        admin = AdminData()
        parser.readAdminDataSdgs(element, admin)
        # Verify both SDGs added.
        assert len(admin.getSdgs()) == 2

    def test_readAdminDataSdgs_unsupported_tag_warns(self, caplog):
        import logging

        AUTOSAR.getInstance().new()
        p = ARXMLParser(options={"warning": True})
        element = _snip("<SDGS><UNKNOWN-SDG/></SDGS>")
        admin = AdminData()
        with caplog.at_level(logging.ERROR):
            p.readAdminDataSdgs(element, admin)
        assert any("Unsupported SDG" in r.getMessage() for r in caplog.records)


# ==================== Modification / DocRevision ====================


class TestRevisionParsing:
    def test_readDocRevision_minimal(self, parser):
        element = _snip(
            "<DATE>2024-01-01T00:00:00Z</DATE>" "<ISSUED-BY>alice</ISSUED-BY>" "<REVISION-LABEL>1.0.0</REVISION-LABEL>" "<STATE>released</STATE>",
            root_tag="DOC-REVISION",
        )
        revision = DocRevision()
        parser.readDocRevision(element, revision)
        assert revision.getIssuedBy().getValue() == "alice"
        assert revision.getState().getValue() == "released"

    def test_readDocRevision_with_modifications(self, parser):
        element = _snip(
            "<MODIFICATIONS>" "<MODIFICATION>" "<CHANGE><L-4>L-1</L-4></CHANGE>" "<REASON><L-4>R-1</L-4></REASON>" "</MODIFICATION>" "</MODIFICATIONS>",
            root_tag="DOC-REVISION",
        )
        revision = DocRevision()
        parser.readDocRevision(element, revision)
        # modification was added
        assert len(revision.getModifications()) == 1

    def test_readAdminDataDocRevisions(self, parser):
        element = _snip("<DOC-REVISIONS>" "<DOC-REVISION>" "<ISSUED-BY>bob</ISSUED-BY>" "<REVISION-LABEL>2.0.0</REVISION-LABEL>" "</DOC-REVISION>" "</DOC-REVISIONS>")
        admin = AdminData()
        parser.readAdminDataDocRevisions(element, admin)
        assert len(admin.getDocRevisions()) == 1

    def test_readAdminDataDocRevisions_unsupported_tag_warns(self, caplog):
        import logging

        AUTOSAR.getInstance().new()
        p = ARXMLParser(options={"warning": True})
        element = _snip("<DOC-REVISIONS><UNKNOWN/></DOC-REVISIONS>")
        admin = AdminData()
        with caplog.at_level(logging.ERROR):
            p.readAdminDataDocRevisions(element, admin)
        assert any("Unsupported DocRevision" in r.getMessage() for r in caplog.records)


# ==================== RxIdentifierRange ====================


class TestRxIdentifierRange:
    def test_getRxIdentifierRange(self, parser):
        # The method does find(element, "RX-IDENTIFIER-RANGE"), so element
        # must be the parent wrapper containing <RX-IDENTIFIER-RANGE>.
        element = _snip(
            "<RX-IDENTIFIER-RANGE>" "<LOWER-CAN-ID>0x100</LOWER-CAN-ID>" "<UPPER-CAN-ID>0x1FF</UPPER-CAN-ID>" "</RX-IDENTIFIER-RANGE>",
            root_tag="PARENT",
        )
        rng = parser.getRxIdentifierRange(element, "RX-IDENTIFIER-RANGE")
        assert rng is not None
        assert rng.getLowerCanId().getValue() == 256
        assert rng.getUpperCanId().getValue() == 511

    def test_getRxIdentifierRange_missing_returns_None(self, parser):
        element = _snip("<X/>")
        assert parser.getRxIdentifierRange(element, "ABSENT") is None


# ==================== J1939NodeName ====================


class TestJ1939NodeName:
    def test_getJ1939NodeName(self, parser):
        element = _snip(
            "<NODE-NAME>"
            "<ARBITRARY-ADDRESS-CAPABLE>true</ARBITRARY-ADDRESS-CAPABLE>"
            "<ECU-INSTANCE>1</ECU-INSTANCE>"
            "<FUNCTION>2</FUNCTION>"
            "<FUNCTION-INSTANCE>3</FUNCTION-INSTANCE>"
            "<IDENTITIY-NUMBER>4</IDENTITIY-NUMBER>"
            "<INDUSTRY-GROUP>5</INDUSTRY-GROUP>"
            "<MANUFACTURER-CODE>6</MANUFACTURER-CODE>"
            "<VEHICLE-SYSTEM>7</VEHICLE-SYSTEM>"
            "<VEHICLE-SYSTEM-INSTANCE>8</VEHICLE-SYSTEM-INSTANCE>"
            "</NODE-NAME>",
            root_tag="PARENT",
        )
        node_name = parser.readJ1939NodeName(element, J1939NodeName())
        assert isinstance(node_name, J1939NodeName)
        assert node_name.getArbitraryAddressCapable().getValue() is True
        assert node_name.getEcuInstance().getValue() == 1
        assert node_name.getFunction().getValue() == 2
        assert node_name.getFunctionInstance().getValue() == 3
        assert node_name.getIdentitiyNumber().getValue() == 4
        assert node_name.getIndustryGroup().getValue() == 5
        assert node_name.getManufacturerCode().getValue() == 6
        assert node_name.getVehicleSystem().getValue() == 7
        assert node_name.getVehicleSystemInstance().getValue() == 8

    def test_getJ1939NodeName_empty(self, parser):
        element = _snip("<NODE-NAME></NODE-NAME>", root_tag="PARENT")
        node_name = parser.readJ1939NodeName(element, J1939NodeName())
        assert isinstance(node_name, J1939NodeName)
        assert node_name.getArbitraryAddressCapable() is None
        assert node_name.getEcuInstance() is None

    def test_getJ1939NodeName_missing_returns_None(self, parser):
        element = _snip("<X/>")
        assert parser.readJ1939NodeName(element, J1939NodeName()) is None


# ==================== getVariableAccesses branching ====================


class TestReadVariableAccessesBranches:
    """Exercise each branch of getVariableAccesses (arxml_parser.py:426)."""

    @pytest.fixture
    def runnable(self):
        return RunnableEntity(parent=AUTOSAR.getInstance(), short_name="R1")

    @pytest.mark.parametrize(
        "key,creator_attr",
        [
            ("DATA-RECEIVE-POINT-BY-ARGUMENTS", "getDataReceivePointByArguments"),
            ("DATA-RECEIVE-POINT-BY-VALUES", "getDataReceivePointByValues"),
            ("DATA-READ-ACCESSS", "getDataReadAccesses"),
            ("DATA-WRITE-ACCESSS", "getDataWriteAccesses"),
            ("DATA-SEND-POINTS", "getDataSendPoints"),
            ("WRITTEN-LOCAL-VARIABLES", "getWrittenLocalVariables"),
            ("READ-LOCAL-VARIABLES", "getReadLocalVariables"),
        ],
    )
    def test_branch(self, parser, runnable, key, creator_attr):
        element = _snip(
            f"<{key}>" f"<VARIABLE-ACCESS>" f"<SHORT-NAME>va1</SHORT-NAME>" f"</VARIABLE-ACCESS>" f"</{key}>",
            root_tag=key,
        )
        parser.getVariableAccesses(element, runnable, key)
        # Each branch creates one variable access on the runnable.
        created = getattr(runnable, creator_attr)()
        assert len(created) == 1, f"{key} did not produce a variable access"

    def test_unsupported_key_warns(self, runnable, caplog):
        import logging

        AUTOSAR.getInstance().new()
        p = ARXMLParser(options={"warning": True})
        # Match the double-wrap pattern from test_branch: outer ROOT contains
        # the <BAD-KEY> parent which itself wraps the VARIABLE-ACCESS.
        element = _snip(
            "<BAD-KEY><VARIABLE-ACCESS><SHORT-NAME>va</SHORT-NAME></VARIABLE-ACCESS></BAD-KEY>",
            root_tag="ROOT",
        )
        with caplog.at_level(logging.ERROR):
            p.getVariableAccesses(element, runnable, "BAD-KEY")
        assert any("Unsupported Variable Access" in r.getMessage() for r in caplog.records)


# ==================== readBswModuleDescriptionImplementedEntryRefs ====================


class TestBswModuleDescriptionImplementedEntryRefs:
    def test_reads_implemented_entry_refs(self, parser):
        bmd = BswModuleDescription(parent=AUTOSAR.getInstance(), short_name="Bmd1")
        element = _snip(
            "<PROVIDED-ENTRYS>"
            "<BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "<BSW-MODULE-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/pkg/Entry1</BSW-MODULE-ENTRY-REF>"
            "</BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "<BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "<BSW-MODULE-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/pkg/Entry2</BSW-MODULE-ENTRY-REF>"
            "</BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "</PROVIDED-ENTRYS>",
            root_tag="ROOT",
        )
        parser.readBswModuleDescriptionImplementedEntryRefs(element, bmd)
        assert len(bmd.getImplementedEntryRefs()) == 2

    def test_skips_entries_without_ref(self, parser):
        bmd = BswModuleDescription(parent=AUTOSAR.getInstance(), short_name="Bmd1")
        element = _snip(
            "<PROVIDED-ENTRYS>"
            "<BSW-MODULE-ENTRY-REF-CONDITIONAL/>"
            "<BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "<BSW-MODULE-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/pkg/Entry</BSW-MODULE-ENTRY-REF>"
            "</BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "</PROVIDED-ENTRYS>",
            root_tag="ROOT",
        )
        parser.readBswModuleDescriptionImplementedEntryRefs(element, bmd)
        # Only one had a ref; the empty conditional should be skipped.
        assert len(bmd.getImplementedEntryRefs()) == 1


# ==================== Documentation Block Handlers ====================


class TestDocumentationBlockHandlers:
    def test_readDocumentationBlock_minimal(self, parser):
        element = _snip(
            "<P><L-1 L='en'>text</L-1></P>",
            root_tag="DOCUMENTATION-BLOCK",
        )
        block = DocumentationBlock()
        parser.readDocumentationBlockContent(element, block)
        assert len(block.getPs()) == 1

    def test_readDocumentationBlock_with_list(self, parser):
        element = _snip(
            "<LIST TYPE='NUMBER'>" "<ITEM><P><L-1 L='en'>item1</L-1></P></ITEM>" "</LIST>",
            root_tag="DOCUMENTATION-BLOCK",
        )
        block = DocumentationBlock()
        parser.readDocumentationBlockContent(element, block)
        assert len(block.getLists()) == 1

    def test_readDocumentationBlock_with_figure(self, parser):
        element = _snip(
            "<FIGURE>" "<L-GRAPHIC L='en'><GRAPHIC FILENAME='image.png'/></L-GRAPHIC>" "</FIGURE>",
            root_tag="DOCUMENTATION-BLOCK",
        )
        block = DocumentationBlock()
        parser.readDocumentationBlockContent(element, block)
        assert len(block.getFigures()) == 1

    def test_getDocumentationBlock_present(self, parser):
        element = _snip(
            "<MY-BLOCK><P><L-1 L='en'>text</L-1></P></MY-BLOCK>",
        )
        block = parser.getDocumentationBlock(element, "MY-BLOCK")
        assert block is not None
        assert isinstance(block, DocumentationBlock)

    def test_getDocumentationBlock_missing(self, parser):
        element = _snip("<X/>")
        block = parser.getDocumentationBlock(element, "MISSING")
        assert block is None

    def test_getDocumentationBlockList(self, parser):
        element = _snip(
            "<ITEM><P><L-1 L='en'>item1</L-1></P></ITEM>" "<ITEM><P><L-1 L='en'>item2</L-1></P></ITEM>",
        )
        blocks = parser.getDocumentationBlockList(element, "ITEM")
        assert len(blocks) == 2
        assert all(isinstance(b, DocumentationBlock) for b in blocks)

    def test_getLParagraphs(self, parser):
        element = _snip(
            "<L-1 L='en'>para1</L-1>" "<L-1 L='de'>para2</L-1>",
        )
        paragraph = MultiLanguageParagraph()
        parser.readLParagraphs(element, paragraph)
        assert len(paragraph.getL1s()) == 2

    def test_getMultiLanguageParagraphs(self, parser):
        element = _snip(
            "<P><L-1 L='en'>text1</L-1><L-1 L='de'>text2</L-1></P>",
        )
        paragraphs = parser.getMultiLanguageParagraphs(element, "P")
        assert len(paragraphs) == 1
        assert len(paragraphs[0].getL1s()) == 2

    def test_getLPlainTexts(self, parser):
        element = _snip(
            "<L-10 L='en'>plain1</L-10>" "<L-10 L='de'>plain2</L-10>",
        )
        texts = parser.getLPlainTexts(element, "L-10")
        assert len(texts) == 2

    def test_getMultiLanguagePlainText(self, parser):
        element = _snip(
            "<MY-TEXT>" "<L-10 L='en'>text1</L-10>" "<L-10 L='de'>text2</L-10>" "</MY-TEXT>",
        )
        text = parser.getMultiLanguagePlainText(element, "MY-TEXT")
        assert text is not None
        assert len(text.getL10s()) == 2
        assert [l10.value for l10 in text.getL10s()] == ["text1", "text2"]

    def test_getMultiLanguagePlainText_missing(self, parser):
        element = _snip("<X/>")
        text = parser.getMultiLanguagePlainText(element, "MISSING")
        assert text is None

    def test_getMlFormula(self, parser):
        element = _snip(
            "<FORMULA>"
            "<FORMULA-CAPTION><SHORT-NAME>cap</SHORT-NAME></FORMULA-CAPTION>"
            "<L-GRAPHIC><GRAPHIC FILENAME='g.png'/></L-GRAPHIC>"
            "<VERBATIM><L-5 L='en'>x*x</L-5></VERBATIM>"
            "<TEX-MATH><L-10 L='en'>x^2</L-10></TEX-MATH>"
            "<GENERIC-MATH><L-10 L='en'>generic</L-10></GENERIC-MATH>"
            "</FORMULA>",
        )
        formula = parser.getMlFormula(element, "FORMULA")
        assert formula is not None
        assert formula.getFormulaCaption() is not None
        assert formula.getFormulaCaption().getShortName() == "cap"
        assert len(formula.getLGraphics()) == 1
        assert formula.getLGraphics()[0].getGraphic().getFilename().getValue() == "g.png"
        assert formula.getVerbatim() is not None
        assert [l5.value for l5 in formula.getVerbatim().getL5s()] == ["x*x"]
        assert formula.getTexMath() is not None
        assert [l10.value for l10 in formula.getTexMath().getL10s()] == ["x^2"]
        assert formula.getGenericMath() is not None
        assert [l10.value for l10 in formula.getGenericMath().getL10s()] == ["generic"]

    def test_getMlFormula_missing(self, parser):
        element = _snip("<X/>")
        formula = parser.getMlFormula(element, "MISSING")
        assert formula is None

    def test_getMlFormula_variation_point(self, parser):
        """Rule 0020: the R23-11 XSD group ML-FORMULA (AUTOSAR_00052.xsd L81660) carries VARIATION-POINT with mmt.qualifiedName="MlFormula.variationPoint" / xml.sequenceOffset=10000, so getMlFormula must dispatch it onto the MlFormula."""
        element = _snip(
            "<FORMULA>"
            "<FORMULA-CAPTION><SHORT-NAME>cap</SHORT-NAME></FORMULA-CAPTION>"
            "<VERBATIM><L-5 L='en'>x*x</L-5></VERBATIM>"
            "<VARIATION-POINT><SHORT-LABEL>VP1</SHORT-LABEL></VARIATION-POINT>"
            "</FORMULA>",
        )
        formula = parser.getMlFormula(element, "FORMULA")
        assert formula is not None
        assert formula.getVariationPoint() is not None
        assert formula.getVariationPoint().getShortLabel().getValue() == "VP1"
        assert formula.getVerbatim() is not None

    def test_getMlFormula_without_variation_point(self, parser):
        """VARIATION-POINT is 0..1: a FORMULA without it reads with variationPoint None."""
        element = _snip("<FORMULA><VERBATIM><L-5 L='en'>x*x</L-5></VERBATIM></FORMULA>")
        formula = parser.getMlFormula(element, "FORMULA")
        assert formula is not None
        assert formula.getVariationPoint() is None

    def test_getNote(self, parser):
        """Table 9.27 + XSD group NOTE: LABEL, inline DOCUMENTATION-BLOCK content (no NOTE-TEXT wrapper), NOTE-TYPE attribute, PAGINATEABLE/DOCUMENT-VIEW-SELECTABLE attributes, VARIATION-POINT at offset 10000."""
        element = _snip(
            "<NOTE NOTE-TYPE='HINT' SI='SI1' VIEW='Default' BREAK='NO-BREAK' KEEP-WITH-PREVIOUS='KEEP'>"
            "<LABEL><L-4 L='EN'>the label</L-4></LABEL>"
            "<P><L-1 L='EN'>note paragraph</L-1></P>"
            "<VARIATION-POINT><SHORT-LABEL>VP1</SHORT-LABEL></VARIATION-POINT>"
            "</NOTE>",
        )
        note = Note()
        parser.readNote(parser.find(element, "NOTE"), note)
        assert isinstance(note, Note)
        assert note.getLabel() is not None
        assert note.getLabel().getL4s()[0].getValue() == "the label"
        assert note.getNoteText() is not None
        assert note.getNoteText().getPs()[0].getL1s()[0].getValue() == "note paragraph"
        assert note.getNoteType().getValue() == NoteTypeEnum.HINT
        assert note.getSi().getValue() == "SI1"
        assert note.getView().getValue() == "Default"
        assert note.getBreak().getValue() == ChapterEnumBreak.NO_BREAK
        assert note.getKeepWithPrevious().getValue() == KeepWithPreviousEnum.KEEP
        assert note.getVariationPoint() is not None
        assert note.getVariationPoint().getShortLabel().getValue() == "VP1"

    def test_getNote_missing(self, parser):
        element = _snip("<X/>")
        block = DocumentationBlock()
        parser.readDocumentationBlockContent(element, block)
        assert block.getNote() is None

    def test_getNote_without_optional_members(self, parser):
        """LABEL, NOTE-TYPE and VARIATION-POINT are 0..1: a NOTE with only inline text reads them as None."""
        element = _snip("<NOTE><P><L-1 L='EN'>body</L-1></P></NOTE>")
        note = Note()
        parser.readNote(parser.find(element, "NOTE"), note)
        assert note is not None
        assert note.getLabel() is None
        assert note.getNoteType() is None
        assert note.getVariationPoint() is None
        assert note.getSi() is None
        assert note.getView() is None
        assert note.getBreak() is None
        assert note.getKeepWithPrevious() is None
        assert note.getNoteText().getPs()[0].getL1s()[0].getValue() == "body"

    def test_readMlFigure_caption_parent_and_short_name(self, parser):
        element = _snip(
            "<FIGURE-CAPTION>" "<SHORT-NAME>cap</SHORT-NAME>" "<DESC><L-2 L='en'>desc</L-2></DESC>" "</FIGURE-CAPTION>",
            root_tag="FIGURE",
        )
        figure = MlFigure()
        parser.readMlFigure(element, figure)
        caption = figure.getFigureCaption()
        assert caption is not None
        assert caption.getParent() is figure
        assert caption.getShortName() == "cap"
        assert [l2.value for l2 in caption.getDesc().getL2s()] == ["desc"]

    def test_readMlFigure_without_caption(self, parser):
        element = _snip("<FIGURE/>")
        figure = MlFigure()
        parser.readMlFigure(element, figure)
        assert figure.getFigureCaption() is None

    def test_getListElements(self, parser):
        element = _snip(
            "<LIST TYPE='NUMBER'>" "<ITEM><P><L-1 L='en'>item</L-1></P></ITEM>" "</LIST>",
        )
        lists = parser.getListElements(element, "LIST")
        assert len(lists) == 1

    def test_getListElements_paginateable_attributes(self, parser):
        element = _snip(
            "<LIST TYPE='NUMBER' BREAK='BREAK' KEEP-WITH-PREVIOUS='KEEP'>" "<ITEM><P><L-1 L='en'>item</L-1></P></ITEM>" "</LIST>",
        )
        lists = parser.getListElements(element, "LIST")
        assert lists[0].getBreak().getValue() == "BREAK"
        assert lists[0].getKeepWithPrevious().getValue() == "KEEP"


# ==================== Graphic and Figure Handlers ====================


class TestGraphicAndFigureHandlers:
    def test_getGraphic_with_filename(self, parser):
        element = _snip(
            "<GRAPHIC FILENAME='test.png'/>",
        )
        graphic = parser.readGraphic(element, Graphic())
        assert graphic is not None
        assert graphic.getFilename().getValue() == "test.png"

    def test_getGraphic_all_attributes(self, parser):
        element = _snip(
            "<GRAPHIC EDITFIT='AS-IS' EDIT-HEIGHT='10' EDITSCALE='0.5' EDIT-WIDTH='20' FILENAME='f.png' FIT='FIT-TO-PAGE'"
            " GENERATOR='gen' HEIGHT='11' HTML-FIT='AS-IS' HTML-HEIGHT='12' HTML-SCALE='0.6' HTML-WIDTH='22'"
            " NOTATION='PNG' SCALE='0.7' WIDTH='21'/>",
        )
        graphic = parser.readGraphic(element, Graphic())
        assert graphic.getEditfit().getValue() == "AS-IS"
        assert graphic.getEditHeight().getValue() == "10"
        assert graphic.getEditscale().getValue() == "0.5"
        assert graphic.getEditWidth().getValue() == "20"
        assert graphic.getFilename().getValue() == "f.png"
        assert graphic.getFit().getValue() == "FIT-TO-PAGE"
        assert graphic.getGenerator().getValue() == "gen"
        assert graphic.getHeight().getValue() == "11"
        assert graphic.getHtmlFit().getValue() == "AS-IS"
        assert graphic.getHtmlHeight().getValue() == "12"
        assert graphic.getHtmlScale().getValue() == "0.6"
        assert graphic.getHtmlWidth().getValue() == "22"
        assert graphic.getNotation().getValue() == "PNG"
        assert graphic.getScale().getValue() == "0.7"
        assert graphic.getWidth().getValue() == "21"

    def test_getGraphic_missing(self, parser):
        element = _snip("<X/>")
        graphic = parser.readGraphic(element, Graphic())
        assert graphic is None

    def test_getGraphic_without_filename(self, parser):
        element = _snip("<GRAPHIC/>")
        graphic = parser.readGraphic(element, Graphic())
        assert graphic is not None
        assert graphic.getFilename() is None

    def test_readMlFigure_with_lgraphics(self, parser):
        element = _snip(
            "<L-GRAPHIC L='en'><GRAPHIC FILENAME='fig1.png'/></L-GRAPHIC>" "<L-GRAPHIC L='de'><GRAPHIC FILENAME='fig2.png'/></L-GRAPHIC>",
            root_tag="ML-FIGURE",
        )
        figure = MlFigure()
        parser.readMlFigure(element, figure)
        assert len(figure.getLGraphics()) == 2

    def test_readMlFigureLGraphics(self, parser):
        element = _snip(
            "<L-GRAPHIC L='en'><GRAPHIC FILENAME='img.png'/></L-GRAPHIC>" "<L-GRAPHIC L='de'><GRAPHIC FILENAME='img2.png'/></L-GRAPHIC>",
            root_tag="FIGURE",
        )
        figure = MlFigure()
        parser.readMlFigureLGraphics(element, figure)
        assert len(figure.getLGraphics()) == 2

    def test_readDocumentViewSelectable(self, parser):
        element = _snip("", root_tag="SELECTABLE", SI="INTERNAL", VIEW="DETAILED")
        selectable = MlFigure()
        parser.readDocumentViewSelectable(element, selectable)
        assert selectable.getSi().getValue() == "INTERNAL"
        assert selectable.getView().getValue() == "DETAILED"

    def test_readDocumentViewSelectable_without_optional_view(self, parser):
        element = _snip("", root_tag="SELECTABLE", SI="INTERNAL")
        selectable = MlFigure()
        parser.readDocumentViewSelectable(element, selectable)
        assert isinstance(selectable.getSi(), NameTokens)
        assert selectable.getSi().getValue() == "INTERNAL"
        assert selectable.getView() is None

    def test_readColspec(self, parser):
        element = _snip(
            "",
            root_tag="COLSPEC",
            ALIGN="CENTER",
            COLNAME="name",
            COLNUM="1",
            COLSEP="1",
            COLWIDTH="2*",
            ROWSEP="0",
        )
        colspec = Colspec()
        parser.readColspec(element, colspec)
        assert colspec.getAlign().getValue() == "CENTER"
        assert colspec.getColname().getValue() == "name"
        assert colspec.getColnum().getValue() == "1"
        assert colspec.getColsep().getValue() == "1"
        assert colspec.getColwidth().getValue() == "2*"
        assert colspec.getRowsep().getValue() == "0"

    def test_readPaginateable(self, parser):
        element = _snip("", root_tag="PAGINATE", BREAK="BREAK", **{"KEEP-WITH-PREVIOUS": "KEEP"})
        paginateable = MlFigure()
        parser.readPaginateable(element, paginateable)
        assert paginateable.getBreak().getValue() == "BREAK"
        assert paginateable.getKeepWithPrevious().getValue() == "KEEP"

    def test_getMlFigures(self, parser):
        element = _snip(
            "<FIGURE>" "<L-GRAPHIC L='en'><GRAPHIC FILENAME='f1.png'/></L-GRAPHIC>" "</FIGURE>" "<FIGURE>" "<L-GRAPHIC L='de'><GRAPHIC FILENAME='f2.png'/></L-GRAPHIC>" "</FIGURE>",
        )
        figures = parser.getMlFigures(element, "FIGURE")
        assert len(figures) == 2
        assert all(isinstance(f, MlFigure) for f in figures)


# ==================== Annotation Handlers ====================


class TestAnnotationHandlers:
    def test_readGeneralAnnotation_minimal(self, parser):
        element = _snip(
            "<ANNOTATION-ORIGIN>manual</ANNOTATION-ORIGIN>",
            root_tag="ANNOTATION",
        )
        annotation = Annotation()
        parser.readGeneralAnnotation(element, annotation)
        assert annotation.getAnnotationOrigin().getValue() == "manual"

    def test_readGeneralAnnotation_with_text(self, parser):
        element = _snip(
            "<ANNOTATION-TEXT>" "<P><L-1 L='en'>note</L-1></P>" "</ANNOTATION-TEXT>",
            root_tag="ANNOTATION",
        )
        annotation = Annotation()
        parser.readGeneralAnnotation(element, annotation)
        assert annotation.getAnnotationText() is not None

    def test_readGeneralAnnotation_with_label(self, parser):
        element = _snip(
            "<LABEL>" "<L-4 L='en'>LabelName</L-4>" "</LABEL>",
            root_tag="ANNOTATION",
        )
        annotation = Annotation()
        parser.readGeneralAnnotation(element, annotation)
        assert annotation.getLabel() is not None

    def test_getAnnotations_single(self, parser):
        element = _snip(
            "<ANNOTATIONS>" "<ANNOTATION><ANNOTATION-ORIGIN>tool</ANNOTATION-ORIGIN></ANNOTATION>" "</ANNOTATIONS>",
        )
        annotations = parser.getAnnotations(element, "ANNOTATIONS")
        assert len(annotations) == 1
        assert isinstance(annotations[0], Annotation)

    def test_getAnnotations_multiple(self, parser):
        element = _snip(
            "<ANNOTATIONS>" "<ANNOTATION><ANNOTATION-ORIGIN>tool1</ANNOTATION-ORIGIN></ANNOTATION>" "<ANNOTATION><ANNOTATION-ORIGIN>tool2</ANNOTATION-ORIGIN></ANNOTATION>" "</ANNOTATIONS>",
        )
        annotations = parser.getAnnotations(element, "ANNOTATIONS")
        assert len(annotations) == 2

    def test_getAnnotations_unsupported_tag_warns(self, caplog):
        import logging

        AUTOSAR.getInstance().new()
        p = ARXMLParser(options={"warning": True})
        element = _snip(
            "<ANNOTATIONS><UNKNOWN-ANNOTATION/></ANNOTATIONS>",
        )
        with caplog.at_level(logging.ERROR):
            annotations = p.getAnnotations(element, "ANNOTATIONS")
        assert len(annotations) == 0
        assert any("Unsupported Annotation" in r.getMessage() for r in caplog.records)


# ==================== SwDataDefProps Handlers ====================


class TestSwDataDefPropsHandlers:
    def test_getSwDataDefProps_minimal(self, parser):
        element = _snip(
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS>"
            "<SW-DATA-DEF-PROPS-CONDITIONAL>"
            "<BASE-TYPE-REF DEST='SW-BASE-TYPE'>/types/base</BASE-TYPE-REF>"
            "</SW-DATA-DEF-PROPS-CONDITIONAL>"
            "</SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>",
        )
        props = parser.getSwDataDefProps(element, "SW-DATA-DEF-PROPS")
        assert props is not None
        assert props.getBaseTypeRef() is not None

    def test_getSwDataDefProps_missing(self, parser):
        element = _snip("<X/>")
        props = parser.getSwDataDefProps(element, "MISSING")
        assert props is None

    def test_getSwDataDefProps_with_compu_method(self, parser):
        element = _snip(
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS>"
            "<SW-DATA-DEF-PROPS-CONDITIONAL>"
            "<COMPU-METHOD-REF DEST='COMPU-METHOD'>/methods/compu</COMPU-METHOD-REF>"
            "</SW-DATA-DEF-PROPS-CONDITIONAL>"
            "</SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>",
        )
        props = parser.getSwDataDefProps(element, "SW-DATA-DEF-PROPS")
        assert props.getCompuMethodRef() is not None

    def test_getSwDataDefProps_with_annotations(self, parser):
        element = _snip(
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS>"
            "<SW-DATA-DEF-PROPS-CONDITIONAL>"
            "<ANNOTATIONS>"
            "<ANNOTATION><ANNOTATION-ORIGIN>tool</ANNOTATION-ORIGIN></ANNOTATION>"
            "</ANNOTATIONS>"
            "</SW-DATA-DEF-PROPS-CONDITIONAL>"
            "</SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>",
        )
        props = parser.getSwDataDefProps(element, "SW-DATA-DEF-PROPS")
        assert len(props.getAnnotations()) == 1

    def test_getSwPointerTargetProps(self, parser):
        element = _snip(
            "<SW-POINTER-TARGET-PROPS>" "<TARGET-CATEGORY>variable</TARGET-CATEGORY>" "</SW-POINTER-TARGET-PROPS>",
        )
        props = parser.readSwPointerTargetProps(element, SwPointerTargetProps())
        assert props is not None
        assert props.getTargetCategory().getValue() == "variable"

    def test_getSwPointerTargetProps_missing(self, parser):
        element = _snip("<X/>")
        props = parser.readSwPointerTargetProps(element, SwPointerTargetProps())
        assert props is None

    def test_getSwAxisIndividual(self, parser):
        element = _snip(
            "<SW-MAX-AXIS-POINTS>100</SW-MAX-AXIS-POINTS>" "<SW-MIN-AXIS-POINTS>2</SW-MIN-AXIS-POINTS>",
            root_tag="SW-AXIS-INDIVIDUAL",
        )
        sw_axis_individual_obj = SwAxisIndividual()
        parser.readSwAxisIndividual(element, sw_axis_individual_obj)
        props = sw_axis_individual_obj
        assert props is not None
        assert props.getSwMaxAxisPoints() is not None
        assert props.getSwMinAxisPoints() is not None

    def test_getSwAxisGrouped(self, parser):
        element = _snip(
            "<SHARED-AXIS-TYPE-REF DEST='APPLICATION-PRIMITIVE-DATA-TYPE'>/axis/type</SHARED-AXIS-TYPE-REF>"
            "<SW-AXIS-INDEX>1</SW-AXIS-INDEX>"
            "<MC-DATA-INSTANCE-REF DEST='MC-DATA-INSTANCE'>/axis/calprm</MC-DATA-INSTANCE-REF>",
            root_tag="SW-AXIS-GROUPED",
        )
        sw_axis_grouped_obj = SwAxisGrouped()
        parser.readSwAxisGrouped(element, sw_axis_grouped_obj)
        props = sw_axis_grouped_obj
        assert props is not None
        assert props.getSharedAxisTypeRef() is not None
        assert props.getSwAxisIndex().getValue() == "1"
        assert props.getSwCalprmRef().getMcDataInstanceRef().getValue() == "/axis/calprm"

    def test_getSwAxisIndividual_with_generic_axis(self, parser):
        element = _snip(
            "<SW-AXIS-INDIVIDUAL>"
            "<SW-AXIS-GENERIC>"
            "<SW-AXIS-TYPE-REF DEST='SW-AXIS-TYPE'>/axis/types/fixed</SW-AXIS-TYPE-REF>"
            "<SW-GENERIC-AXIS-PARAMS>"
            "<SW-GENERIC-AXIS-PARAM>"
            "<SW-GENERIC-AXIS-PARAM-TYPE-REF DEST='SW-GENERIC-AXIS-PARAM-TYPE'>/axis/types/fixed/shift</SW-GENERIC-AXIS-PARAM-TYPE-REF>"
            "<VF>1.5</VF>"
            "<VF>2.5</VF>"
            "</SW-GENERIC-AXIS-PARAM>"
            "</SW-GENERIC-AXIS-PARAMS>"
            "</SW-AXIS-GENERIC>"
            "</SW-AXIS-INDIVIDUAL>",
            root_tag="SW-CALPRM-AXIS",
        )
        sw_calprm_axis_obj = SwCalprmAxis()
        parser.readSwCalprmAxis(element, sw_calprm_axis_obj)
        axis = sw_calprm_axis_obj
        props = axis.getSwCalprmAxisTypeProps()
        assert props is not None
        generic = props.getSwAxisGeneric()
        assert generic is not None
        assert generic.getSwAxisTypeRef() is not None
        assert generic.getSwAxisTypeRef().getValue() == "/axis/types/fixed"
        params = generic.getSwGenericAxisParams()
        assert len(params) == 1
        assert params[0].getSwGenericAxisParamTypeRef() is not None
        assert params[0].getSwGenericAxisParamTypeRef().getValue() == "/axis/types/fixed/shift"
        assert len(params[0].getVfs()) == 2
        assert params[0].getVfs()[0].getValue() == 1.5

    def test_getSwAxisIndividual_parses_variable_refs_and_unit(self, parser):
        element = _snip(
            "<SW-VARIABLE-REFS>"
            "<MC-DATA-INSTANCE-VAR-REF DEST='MC-DATA-INSTANCE'>/v1</MC-DATA-INSTANCE-VAR-REF>"
            "<MC-DATA-INSTANCE-VAR-REF DEST='MC-DATA-INSTANCE'>/v2</MC-DATA-INSTANCE-VAR-REF>"
            "</SW-VARIABLE-REFS>"
            "<UNIT-REF DEST='UNIT'>/units/u</UNIT-REF>",
            root_tag="SW-AXIS-INDIVIDUAL",
        )

        sw_axis_individual_obj_2 = SwAxisIndividual()
        parser.readSwAxisIndividual(element, sw_axis_individual_obj_2)
        props = sw_axis_individual_obj_2

        assert [proxy.getMcDataInstanceVarRef().getValue() for proxy in props.getSwVariableRefs()] == ["/v1", "/v2"]
        assert props.getUnitRef().getValue() == "/units/u"

    def test_getSwCalprmAxis_individual(self, parser):
        element = _snip(
            "<SW-AXIS-INDEX>0</SW-AXIS-INDEX>" "<CATEGORY>FIX_AXIS</CATEGORY>" "<SW-AXIS-INDIVIDUAL>" "<SW-MAX-AXIS-POINTS>10</SW-MAX-AXIS-POINTS>" "</SW-AXIS-INDIVIDUAL>",
            root_tag="SW-CALPRM-AXIS",
        )
        sw_calprm_axis_obj_2 = SwCalprmAxis()
        parser.readSwCalprmAxis(element, sw_calprm_axis_obj_2)
        axis = sw_calprm_axis_obj_2
        assert axis is not None
        assert axis.getSwCalprmAxisTypeProps() is not None

    def test_getSwCalprmAxis_grouped(self, parser):
        element = _snip(
            "<SW-AXIS-INDEX>1</SW-AXIS-INDEX>" "<CATEGORY>FIX_AXIS</CATEGORY>" "<SW-AXIS-GROUPED>" "<SHARED-AXIS-TYPE-REF DEST='SW-AXIS-TYPE'>/axis/shared</SHARED-AXIS-TYPE-REF>" "</SW-AXIS-GROUPED>",
            root_tag="SW-CALPRM-AXIS",
        )
        sw_calprm_axis_obj_3 = SwCalprmAxis()
        parser.readSwCalprmAxis(element, sw_calprm_axis_obj_3)
        axis = sw_calprm_axis_obj_3
        assert axis is not None
        assert axis.getSwCalprmAxisTypeProps() is not None

    def test_getSwCalprmAxis_individual_type_props(self, parser):
        element = _snip(
            "<SW-AXIS-INDEX>0</SW-AXIS-INDEX>"
            "<CATEGORY>FIX_AXIS</CATEGORY>"
            "<SW-AXIS-INDIVIDUAL>"
            "<MAX-GRADIENT>2.5</MAX-GRADIENT>"
            "<MONOTONY>STRICTLY-INCREASING</MONOTONY>"
            "<SW-MAX-AXIS-POINTS>10</SW-MAX-AXIS-POINTS>"
            "</SW-AXIS-INDIVIDUAL>",
            root_tag="SW-CALPRM-AXIS",
        )
        sw_calprm_axis_obj_4 = SwCalprmAxis()
        parser.readSwCalprmAxis(element, sw_calprm_axis_obj_4)
        axis = sw_calprm_axis_obj_4
        props = axis.getSwCalprmAxisTypeProps()
        assert props is not None
        assert props.getMaxGradient() is not None
        assert props.getMaxGradient().getValue() == 2.5
        assert props.getMonotony() is not None
        assert props.getMonotony().getValue() == "STRICTLY-INCREASING"

    def test_getSwCalprmAxis_access_and_display_format(self, parser):
        element = _snip(
            "<SW-AXIS-INDEX>1</SW-AXIS-INDEX>" "<CATEGORY>STD_AXIS</CATEGORY>" "<SW-CALIBRATION-ACCESS>READ-ONLY</SW-CALIBRATION-ACCESS>" "<DISPLAY-FORMAT>%.2f</DISPLAY-FORMAT>",
            root_tag="SW-CALPRM-AXIS",
        )
        sw_calprm_axis_obj_5 = SwCalprmAxis()
        parser.readSwCalprmAxis(element, sw_calprm_axis_obj_5)
        axis = sw_calprm_axis_obj_5
        assert axis.getSwCalibrationAccess() is not None
        assert axis.getSwCalibrationAccess().getValue() == "READ-ONLY"
        assert axis.getDisplayFormat() is not None
        assert axis.getDisplayFormat().getValue() == "%.2f"

    def test_getSwCalprmAxis_grouped_type_props(self, parser):
        element = _snip(
            "<SW-AXIS-INDEX>1</SW-AXIS-INDEX>"
            "<CATEGORY>STD_AXIS</CATEGORY>"
            "<SW-AXIS-GROUPED>"
            "<MAX-GRADIENT>0.75</MAX-GRADIENT>"
            "<MONOTONY>MONOTONOUS</MONOTONY>"
            "<SHARED-AXIS-TYPE-REF DEST='SW-AXIS-TYPE'>/axis/shared</SHARED-AXIS-TYPE-REF>"
            "</SW-AXIS-GROUPED>",
            root_tag="SW-CALPRM-AXIS",
        )
        sw_calprm_axis_obj_6 = SwCalprmAxis()
        parser.readSwCalprmAxis(element, sw_calprm_axis_obj_6)
        axis = sw_calprm_axis_obj_6
        props = axis.getSwCalprmAxisTypeProps()
        assert props is not None
        assert props.getMaxGradient().getValue() == 0.75
        assert props.getMonotony().getValue() == "MONOTONOUS"

    def test_getSwCalprmAxisSet(self, parser):
        element = _snip(
            "<SW-CALPRM-AXIS-SET>"
            "<SW-CALPRM-AXIS>"
            "<SW-AXIS-INDEX>0</SW-AXIS-INDEX>"
            "<CATEGORY>FIX_AXIS</CATEGORY>"
            "</SW-CALPRM-AXIS>"
            "<SW-CALPRM-AXIS>"
            "<SW-AXIS-INDEX>1</SW-AXIS-INDEX>"
            "<CATEGORY>FIX_AXIS</CATEGORY>"
            "</SW-CALPRM-AXIS>"
            "</SW-CALPRM-AXIS-SET>",
        )
        set_obj = parser.readSwCalprmAxisSet(element, SwCalprmAxisSet())
        assert set_obj is not None
        assert len(set_obj.getSwCalprmAxises()) == 2
        assert set_obj.getSwCalprmAxises()[0].getSwAxisIndex().getValue() == "0"
        assert set_obj.getSwCalprmAxises()[1].getCategory().getValue() == "FIX_AXIS"

    def test_getSwCalprmAxisSet_empty(self, parser):
        element = _snip("<SW-CALPRM-AXIS-SET/>")
        set_obj = parser.readSwCalprmAxisSet(element, SwCalprmAxisSet())
        assert set_obj is not None
        assert set_obj.getSwCalprmAxises() == []

    def test_getCompositeNetworkRepresentation(self, parser):
        element = _snip(
            "<LEAF-ELEMENT-IREF>"
            "<ROOT-DATA-PROTOTYPE-REF DEST='DATA-PROTOTYPE'>/root</ROOT-DATA-PROTOTYPE-REF>"
            "<TARGET-DATA-PROTOTYPE-REF DEST='DATA-PROTOTYPE'>/target</TARGET-DATA-PROTOTYPE-REF>"
            "</LEAF-ELEMENT-IREF>",
            root_tag="COMPOSITE-NETWORK-REPRESENTATION",
        )
        composite_network_representation_obj = CompositeNetworkRepresentation()
        parser.readCompositeNetworkRepresentation(element, composite_network_representation_obj)
        rep = composite_network_representation_obj
        assert rep is not None
        assert rep.getLeafElementIRef() is not None


# ==================== SDG Deep Handlers ====================


class TestSdgDeepHandlers:
    def test_readSd_single(self, parser):
        element = _snip(
            "<SD GID='key1'>value1</SD>",
            root_tag="SDG",
        )
        contents = SdgContents()
        parser.readSds(element, contents)
        assert len(contents.getSds()) == 1
        assert contents.getSds()[0].getGID().getValue() == "key1"
        assert contents.getSds()[0].getValue().getValue() == "value1"

    def test_readSd_multiple(self, parser):
        element = _snip(
            "<SD GID='key1'>value1</SD>" "<SD GID='key2'>value2</SD>",
            root_tag="SDG",
        )
        contents = SdgContents()
        parser.readSds(element, contents)
        assert len(contents.getSds()) == 2

    def test_readSdgCaption(self, parser):
        element = _snip(
            "<SDG-CAPTION><SHORT-NAME>CaptionName</SHORT-NAME></SDG-CAPTION>",
            root_tag="SDG",
        )
        sdg = Sdg()
        parser.readSdgCaption(element, sdg)
        assert sdg.getSdgCaption() is not None

    def test_readSdgSdxRefs(self, parser):
        element = _snip(
            "<SDX-REF DEST='ELEMENT'>/path/ref1</SDX-REF>" "<SDX-REF DEST='ELEMENT'>/path/ref2</SDX-REF>",
            root_tag="SDG",
        )
        contents = SdgContents()
        parser.readSdgSdxRefs(element, contents)
        assert len(contents.getSdxRefs()) == 2

    def test_getSdg_with_gid(self, parser):
        element = _snip(
            "<SD GID='data'>value</SD>",
            root_tag="SDG",
        )
        element.attrib["GID"] = "MyGroup"
        sdg_obj_5 = Sdg()
        parser.readSdg(element, sdg_obj_5)
        sdg = sdg_obj_5
        assert sdg.getGID().getValue() == "MyGroup"

    def test_readAdminDataSdgs_nested_sdg(self, parser):
        element = _snip(
            "<SDGS>" "<SDG GID='Parent'>" "<SDG GID='Child'><SD>childValue</SD></SDG>" "</SDG>" "</SDGS>",
        )
        admin = AdminData()
        parser.readAdminDataSdgs(element, admin)
        sdgs = admin.getSdgs()
        assert len(sdgs) == 1
        assert len(sdgs[0].getSdgContentsType().getSdgs()) == 1


# ==================== Describable Handlers ====================


class TestDescribableHandlers:
    def test_readDescribable(self, parser):
        element = _snip(
            "<DESC><L-2 L='en'>Desc</L-2></DESC>" "<CATEGORY>MyCategory</CATEGORY>" "<INTRODUCTION><P><L-1 L='en'>Intro</L-1></P></INTRODUCTION>" "<ADMIN-DATA><LANGUAGE>EN</LANGUAGE></ADMIN-DATA>",
            root_tag="DESC",
        )
        desc = EndToEndTransformationDescription()
        parser.readDescribable(element, desc)
        assert desc.getDesc() is not None
        assert desc.getDesc().getL2s()[0].getValue() == "Desc"
        assert desc.getCategory() is not None
        assert desc.getCategory().getValue() == "MyCategory"
        assert desc.getIntroduction() is not None
        assert desc.getIntroduction().getPs()[0].getL1s()[0].getValue() == "Intro"
        assert desc.getAdminData() is not None
        assert desc.getAdminData().getLanguage().getValue() == "EN"

    def test_readTransformationDescription(self, parser):
        element = _snip("", root_tag="TRANS-DESC")
        desc = EndToEndTransformationDescription()
        parser.readTransformationDescription(element, desc)

    def test_readEndToEndTransformationDescription(self, parser):
        element = _snip(
            "<DATA-ID-MODE>ALL-16-BIT</DATA-ID-MODE>" "<MAX-DELTA-COUNTER>15</MAX-DELTA-COUNTER>" "<MAX-ERROR-STATE-INIT>5</MAX-ERROR-STATE-INIT>" "<PROFILE-NAME>Profile1</PROFILE-NAME>",
            root_tag="E2E-DESC",
        )
        desc = EndToEndTransformationDescription()
        parser.readEndToEndTransformationDescription(element, desc)
        assert desc.getDataIdMode() is not None
        assert desc.getMaxDeltaCounter() is not None
        assert desc.getProfileName() is not None


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestDocRevisionModificationGap:
    def test_unsupported_modification_tag_warns(self, warning_parser, caplog):
        from armodel.models.M2.MSR.AsamHdo.AdminData import DocRevision

        revision = DocRevision()
        element = _snip("<MODIFICATIONS><UNKNOWN-MOD>" "<SHORT-NAME>m</SHORT-NAME>" "</UNKNOWN-MOD></MODIFICATIONS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readDocRevisionModifications(element, revision)
        assert any("Unsupported Modification" in r.getMessage() for r in caplog.records)


# ==================== RoleBasedDataTypeAssignment / ServiceDependency (L603-615) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestSwDataDefProsInvalidValue:
    def test_readInvalidValue_sets_value(self, parser):

        props = SwDataDefProps()
        element = _snip("<INVALID-VALUE>" "<NUMERICAL-VALUE-SPECIFICATION>" "<VALUE>42</VALUE>" "</NUMERICAL-VALUE-SPECIFICATION>" "</INVALID-VALUE>")
        parser.readSwDataDefPropsInvalidValue(element, props)
        assert props.getInvalidValue() is not None


# ==================== CompositeNetworkRepresentation (L1943, L2122) ====================
