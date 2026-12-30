"""Release-writer activation tests for StructuredReq (R26-11 CP
DiagnosticExtractTemplate Table 4.156, p.172; XSD STRUCTURED-REQ group
R4.0.3 - R26-11).

TESTED-ITEM-REFS enters in R4.2.1 and APPLIES-TO-DEPENDENCIES in R4.3.0;
the writer is additive opt-in on R4.0.3 - R26-11 (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel import AUTOSAR
from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import StandardNameEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, RefType, String
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.legacy.base_arxml_writer_legacy import BaseARXMLWriterLegacy
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_1_3 import ARXMLWriterR4_1_3
from armodel.writer.r4x.arxml_writer_r4_2_1 import ARXMLWriterR4_2_1
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2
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

EARLY_WRITERS = (ARXMLWriterR4_0_3, ARXMLWriterR4_1_3)
MID_WRITERS = (ARXMLWriterR4_2_1, ARXMLWriterR4_2_2)
FULL_WRITERS = (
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


def _populated_req() -> StructuredReq:
    AUTOSAR.getInstance().new()
    pkg = AUTOSAR.getInstance().createARPackage("P")
    req = StructuredReq(pkg, "R")
    req.addAppliesTo(StandardNameEnum().setValue(StandardNameEnum.AP))
    req.addAppliesTo(StandardNameEnum().setValue(StandardNameEnum.CP))
    req.setConflicts(DocumentationBlock())
    req.setDate(DateTime().setValue("2026-12-30T00:00:00Z"))
    req.setDependencies(DocumentationBlock())
    req.setDescription(DocumentationBlock())
    req.setImportance(String().setValue("high"))
    req.setIssuedBy(String().setValue("AUTOSAR"))
    req.setRationale(DocumentationBlock())
    req.setRemark(DocumentationBlock())
    req.setSupportingMaterial(DocumentationBlock())
    ref = RefType().setValue("/P/T")
    ref.setDest("TRACEABLE")
    req.addTestedItemRef(ref)
    req.setType(String().setValue("requirement"))
    req.setUseCase(DocumentationBlock())
    return req


class TestStructuredReqWriterActivation:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", EARLY_WRITERS)
    def test_early_releases_omit_applies_to_and_tested_items(self, writer_cls):
        parent = ET.Element("ROOT")
        writer_cls().writeStructuredReq(parent, _populated_req())
        written = parent.find("STRUCTURED-REQ")
        assert written is not None
        assert written.find("APPLIES-TO-DEPENDENCIES") is None
        assert written.find("TESTED-ITEM-REFS") is None
        assert written.find("DATE").text == "2026-12-30T00:00:00Z"
        assert written.find("DESCRIPTION") is not None

    @pytest.mark.parametrize("writer_cls", MID_WRITERS)
    def test_r4_2_x_writes_tested_items_without_applies_to(self, writer_cls):
        parent = ET.Element("ROOT")
        writer_cls().writeStructuredReq(parent, _populated_req())
        written = parent.find("STRUCTURED-REQ")
        assert written.find("APPLIES-TO-DEPENDENCIES") is None
        ref = written.find("TESTED-ITEM-REFS/TESTED-ITEM-REF")
        assert ref.text == "/P/T"
        assert ref.attrib["DEST"] == "TRACEABLE"

    @pytest.mark.parametrize("writer_cls", FULL_WRITERS)
    def test_r4_3_0_onwards_writes_applies_to_and_tested_items(self, writer_cls):
        parent = ET.Element("ROOT")
        writer_cls().writeStructuredReq(parent, _populated_req())
        written = parent.find("STRUCTURED-REQ")
        assert [e.text for e in written.findall("APPLIES-TO-DEPENDENCIES/APPLIES-TO")] == ["AP", "CP"]
        assert written.find("TESTED-ITEM-REFS/TESTED-ITEM-REF").text == "/P/T"

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        with pytest.raises(NotImplementedError, match="Unsupported StructuredReq"):
            writer_cls().writeStructuredReq(ET.Element("PARENT"), _populated_req())

    def test_writer_bodies_and_docstrings_match_release_spans(self):
        assert ARXMLWriterFactory._WRITERS["2.0"].writeStructuredReq is ARXMLWriterFactory._WRITERS["3.2.3"].writeStructuredReq
        assert ARXMLWriterFactory._WRITERS["2.0"].__bases__[0] is BaseARXMLWriterLegacy
        assert ARXMLWriterFactory._WRITERS["4.0.3"].writeStructuredReq is ARXMLWriterR4_0_3.writeStructuredReq
        assert ARXMLWriterFactory._WRITERS["4.2.1"].writeStructuredReq is ARXMLWriterR4_2_1.writeStructuredReq
        assert ARXMLWriterFactory._WRITERS["4.3.0"].writeStructuredReq is ARXMLWriterR4_3_0.writeStructuredReq
        assert "R4.0.3 - R4.1.3" in ARXMLWriterR4_0_3.writeStructuredReq.__doc__
        assert "R4.2.1 - R4.2.2" in ARXMLWriterR4_2_1.writeStructuredReq.__doc__
        assert "R4.3.0 - R26-11" in ARXMLWriterR4_3_0.writeStructuredReq.__doc__

    def test_set_child_element_optional_ref_type_list(self):
        writer = ARXMLWriterR4_3_0()
        parent = ET.Element("ROOT")

        writer.setChildElementOptionalRefTypeList(parent, "TESTED-ITEM-REF", [])
        writer.setChildElementOptionalRefTypeList(parent, "TESTED-ITEM-REF", None)
        assert parent.find("TESTED-ITEM-REFS") is None

        ref = RefType().setValue("/P/T")
        ref.setDest("TRACEABLE")
        ref.setBase("AUTOSAR")
        writer.setChildElementOptionalRefTypeList(parent, "TESTED-ITEM-REF", [ref])
        children = parent.findall("TESTED-ITEM-REFS/TESTED-ITEM-REF")
        assert len(children) == 1
        assert children[0].text == "/P/T"
        assert children[0].attrib == {"BASE": "AUTOSAR", "DEST": "TRACEABLE"}
