"""Writer tests for SwDataDefProps across the legacy flat and R4x wrapper layouts (R26-11 Table 5.39)."""

import inspect
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.CommonStructure import NumericalValueSpecification
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    DisplayFormatString,
    Integer,
    Numerical,
    RefType,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.models.M2.MSR.Documentation.Annotation import Annotation
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r2_1_18 import ARXMLWriterR2_1_18
from armodel.writer.legacy.arxml_writer_r3_0_1 import ARXMLWriterR3_0_1
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _props():
    props = SwDataDefProps()
    props.setSwValueBlockSize(Numerical().setValue("16"))
    props.setBaseTypeRef(RefType().setValue("/BaseTypes/uint8").setDest("SW-BASE-TYPE"))
    props.setDisplayFormat(DisplayFormatString().setValue("%5.2f"))
    props.setImplementationDataTypeRef(RefType().setValue("/ImplementationDataTypes/idt").setDest("IMPLEMENTATION-DATA-TYPE"))
    props.setStepSize(Numerical().setValue("0.5"))
    props.addAnnotation(Annotation())
    props.setInvalidValue(NumericalValueSpecification().setValue(Integer().setValue(42)))
    return props


class TestSwDataDefPropsWriter:
    def test_r4_writes_variants_wrapper_and_conditional(self):
        root = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setSwDataDefProps(root, "SW-DATA-DEF-PROPS", _props())
        child = root.find("SW-DATA-DEF-PROPS")
        assert child is not None
        wrapper = child.find("SW-DATA-DEF-PROPS-VARIANTS")
        assert wrapper is not None
        conditional = wrapper.find("SW-DATA-DEF-PROPS-CONDITIONAL")
        assert conditional is not None
        assert conditional.find("SW-VALUE-BLOCK-SIZE").text == "16"
        assert conditional.find("BASE-TYPE-REF").text == "/BaseTypes/uint8"
        assert conditional.find("DISPLAY-FORMAT").text == "%5.2f"
        assert conditional.find("IMPLEMENTATION-DATA-TYPE-REF").text == "/ImplementationDataTypes/idt"
        assert conditional.find("STEP-SIZE").text == "0.5"
        assert conditional.find("ANNOTATIONS/ANNOTATION") is not None
        assert conditional.find("INVALID-VALUE/NUMERICAL-VALUE-SPECIFICATION/VALUE").text == "42"

    def test_r2_1_18_writes_flat_group_without_variants_or_later_members(self):
        root = ET.Element("PARENT")
        ARXMLWriterR2_1_18().setSwDataDefProps(root, "SW-DATA-DEF-PROPS", _props())
        child = root.find("SW-DATA-DEF-PROPS")
        assert child is not None
        assert child.find("SW-DATA-DEF-PROPS-VARIANTS") is None
        tags = [c.tag for c in child]
        assert "SW-VALUE-BLOCK-SIZE" in tags
        assert "BASE-TYPE-REF" in tags
        assert "DISPLAY-FORMAT" not in tags
        assert "ANNOTATIONS" not in tags
        assert "IMPLEMENTATION-DATA-TYPE-REF" not in tags
        assert "STEP-SIZE" not in tags
        order = [t for t in tags if t in ("BASE-TYPE-REF", "SW-VALUE-BLOCK-SIZE")]
        assert order == ["BASE-TYPE-REF", "SW-VALUE-BLOCK-SIZE"]

    def test_r3_0_1_writes_flat_group_with_annotations_and_display_format(self):
        root = ET.Element("PARENT")
        ARXMLWriterR3_0_1().setSwDataDefProps(root, "SW-DATA-DEF-PROPS", _props())
        child = root.find("SW-DATA-DEF-PROPS")
        assert child is not None
        assert child.find("SW-DATA-DEF-PROPS-VARIANTS") is None
        tags = [c.tag for c in child]
        assert tags[0] == "ANNOTATIONS"
        assert "DISPLAY-FORMAT" in tags
        assert "IMPLEMENTATION-DATA-TYPE-REF" not in tags
        assert tags.index("ANNOTATIONS") < tags.index("SW-VALUE-BLOCK-SIZE") < tags.index("DISPLAY-FORMAT")

    def test_legacy_r2_0_writer_raises_not_implemented(self):
        with pytest.raises(NotImplementedError):
            ARXMLWriterR2_0().setSwDataDefProps(ET.Element("PARENT"), "SW-DATA-DEF-PROPS", _props())

    def test_release_docstrings(self):
        assert inspect.cleandoc(ARXMLWriterR2_1_18.setSwDataDefProps.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R2.1.18, R2.1.20"
        assert inspect.cleandoc(ARXMLWriterR3_0_1.setSwDataDefProps.__doc__ or "") == (
            "Writer for AUTOSAR versions:\n" "  - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3"
        )
        assert inspect.cleandoc(ARXMLWriterR4_0_3.setSwDataDefProps.__doc__ or "") == (
            "Writer for AUTOSAR versions:\n" "  - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
        )
