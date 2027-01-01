"""Release-writer activation tests for TraceableText (R26-11 FO
GenericStructureTemplate Table 9.30, p.334; XSD TRACEABLE-TEXT group
R4.0.3 - R26-11).

The writer is additive opt-in on R4.0.3 - R26-11 (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel import AUTOSAR
from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import TraceableText
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.legacy.base_arxml_writer_legacy import BaseARXMLWriterLegacy
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_1_3 import ARXMLWriterR4_1_3
from armodel.writer.r4x.arxml_writer_r4_2_1 import ARXMLWriterR4_2_1
from armodel.writer.r4x.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r4_4_0 import ARXMLWriterR4_4_0
from armodel.writer.r4x.arxml_writer_r19_03 import ARXMLWriterR19_03
from armodel.writer.r4x.arxml_writer_r20_11 import ARXMLWriterR20_11
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

ACTIVE_WRITERS = (
    ARXMLWriterR4_0_3,
    ARXMLWriterR4_1_3,
    ARXMLWriterR4_2_1,
    ARXMLWriterR4_3_0,
    ARXMLWriterR4_3_1,
    ARXMLWriterR4_4_0,
    ARXMLWriterR19_03,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
INACTIVE_WRITERS = (ARXMLWriterR2_0, ARXMLWriterR3_2_3)


def _populated_traceable_text() -> TraceableText:
    AUTOSAR.getInstance().new()
    pkg = AUTOSAR.getInstance().createARPackage("P")
    trace = TraceableText(pkg, "T")
    from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LOverviewParagraph
    from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph

    block = DocumentationBlock()
    paragraph = MultiLanguageParagraph()
    l1 = LOverviewParagraph()
    l1.setL("EN")
    l1.setValue("requirement text")
    paragraph.addL1(l1)
    block.addP(paragraph)
    trace.setText(block)
    ref = RefType().setValue("/P/BASE")
    ref.setBase("AUTOSAR")
    ref.setDest("TRACEABLE-TEXT")
    trace.addTraceRef(ref)
    return trace


class TestTraceableTextWriterActivation:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS)
    def test_active_releases_write_inline_text_and_trace_refs(self, writer_cls):
        parent = ET.Element("ROOT")
        writer_cls().writeTraceableText(parent, _populated_traceable_text())
        written = parent.find("TRACE")
        assert written is not None
        assert written.find("SHORT-NAME").text == "T"
        assert written.find("P/L-1").text == "requirement text"
        assert written.find("TEXT") is None
        ref = written.find("TRACE-REFS/TRACE-REF")
        assert ref.text == "/P/BASE"
        assert ref.attrib == {"BASE": "AUTOSAR", "DEST": "TRACEABLE-TEXT"}

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        with pytest.raises(NotImplementedError, match="Unsupported TraceableText"):
            writer_cls().writeTraceableText(ET.Element("PARENT"), _populated_traceable_text())

    def test_writer_bodies_and_docstrings_match_release_spans(self):
        assert ARXMLWriterFactory._WRITERS["2.0"].writeTraceableText is ARXMLWriterFactory._WRITERS["3.2.3"].writeTraceableText
        assert ARXMLWriterFactory._WRITERS["2.0"].__bases__[0] is BaseARXMLWriterLegacy
        assert ARXMLWriterFactory._WRITERS["2.0"].writeTraceableText.__qualname__ == "ARXMLWriter.writeTraceableText"
        assert ARXMLWriterR4_0_3.writeTraceableText.__qualname__ == "ARXMLWriterR4_0_3.writeTraceableText"
        assert ARXMLWriterFactory._WRITERS["4.0.3"].writeTraceableText is ARXMLWriterR4_0_3.writeTraceableText
        assert ARXMLWriterFactory._WRITERS["R26-11"].writeTraceableText is ARXMLWriterR4_0_3.writeTraceableText
        assert "R4.0.3 - R26-11" in ARXMLWriterR4_0_3.writeTraceableText.__doc__
