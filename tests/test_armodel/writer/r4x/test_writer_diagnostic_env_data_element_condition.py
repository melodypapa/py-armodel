"""
Writer tests for DiagnosticEnvDataElementCondition, Table 4.42 (p.85, R23-11).

Own element: COMPARE-TYPE (inherited), COMPARE-VALUE (0..1 aggr),
DATA-PROTOTYPE-IREF (0..1 iref of DataPrototypeInSystemInstanceRef) and
SW-DATA-DEF-PROPS (0..1 aggr), emitted in XSD group order. Validation is ON for
both save and load.
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import TextValueSpecification
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import (
    DiagnosticCompareTypeEnum,
    DiagnosticEnvDataElementCondition,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvConditionFormula
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import DataPrototypeInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, PositiveInteger, RefType
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _text_value_specification(text: str) -> TextValueSpecification:
    value_spec = TextValueSpecification()
    literal = ARLiteral()
    literal.setValue(text)
    value_spec.setValue(literal)
    return value_spec


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _sw_data_def_props(base_type_path: str) -> SwDataDefProps:
    props = SwDataDefProps()
    props.setBaseTypeRef(_ref("SW-BASE-TYPE", base_type_path))
    return props


def _data_prototype_iref() -> DataPrototypeInSystemInstanceRef:
    iref = DataPrototypeInSystemInstanceRef()
    iref.setContextRootCompositionRef(_ref("ROOT-SW-COMPOSITION-PROTOTYPE", "/AUTOSAR/System/RootSwComposition"))
    iref.addContextComponentRef(_ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/System/Comp1"))
    iref.setContextPortRef(_ref("P-PORT-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/dataPort"))
    iref.addContextDataPrototypeRef(_ref("APPLICATION-ARRAY-ELEMENT", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1"))
    iref.setTargetDataPrototypeRef(_ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"))
    return iref


class TestWriteDiagnosticEnvDataElementCondition:
    """Field-value tests for writeDiagnosticEnvDataElementCondition (Table 4.42)."""

    def test_validation_is_on(self):
        """The round-trip relies on XSD validation being enabled by default."""
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        """COMPARE-TYPE, COMPARE-VALUE, DATA-PROTOTYPE-IREF and SW-DATA-DEF-PROPS are emitted in XSD order."""
        condition = DiagnosticEnvDataElementCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_EQUAL))
        condition.setCompareValue(_text_value_specification("42"))
        condition.setDataPrototypeIRef(_data_prototype_iref())
        condition.setSwDataDefProps(_sw_data_def_props("/DataTypes/BaseTypes/uint8"))

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticEnvDataElementCondition(parent, condition)

        child = parent.find("DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION")
        assert child is not None
        assert child.find("COMPARE-TYPE").text == "IS-EQUAL"
        text_spec = child.find("COMPARE-VALUE/TEXT-VALUE-SPECIFICATION")
        assert text_spec is not None
        assert text_spec.find("VALUE").text == "42"
        iref_element = child.find("DATA-PROTOTYPE-IREF")
        assert iref_element is not None
        assert iref_element.find("CONTEXT-ROOT-COMPOSITION-REF").text == "/AUTOSAR/System/RootSwComposition"
        assert [r.text for r in iref_element.findall("CONTEXT-COMPONENT-REF")] == ["/AUTOSAR/System/Comp1"]
        assert iref_element.find("TARGET-DATA-PROTOTYPE-REF").text == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"
        conditional = child.find("SW-DATA-DEF-PROPS/SW-DATA-DEF-PROPS-VARIANTS/SW-DATA-DEF-PROPS-CONDITIONAL")
        assert conditional is not None
        base_type_ref = conditional.find("BASE-TYPE-REF")
        assert base_type_ref.attrib["DEST"] == "SW-BASE-TYPE"
        assert base_type_ref.text == "/DataTypes/BaseTypes/uint8"
        assert [c.tag for c in child] == ["COMPARE-TYPE", "COMPARE-VALUE", "DATA-PROTOTYPE-IREF", "SW-DATA-DEF-PROPS"]

    def test_write_unset_fields_omits_tags(self):
        """Unset fields emit an empty DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION."""
        condition = DiagnosticEnvDataElementCondition()

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticEnvDataElementCondition(parent, condition)

        child = parent.find("DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION")
        assert child is not None
        assert len(list(child)) == 0

    def test_formula_parts_dispatch_writes_element(self):
        """The PARTS loop dispatches the concrete part to its own element."""
        formula = DiagnosticEnvConditionFormula()
        condition = DiagnosticEnvDataElementCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_NOT_EQUAL))
        condition.setSwDataDefProps(_sw_data_def_props("/DataTypes/BaseTypes/uint8"))
        formula.addPart(condition)

        parent = ET.Element("DIAGNOSTIC-ENV-CONDITION-FORMULA")
        ARXMLWriterR4_0_3().writeDiagnosticEnvConditionFormula(parent, formula)

        part = parent.find("PARTS/DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION")
        assert part is not None
        assert part.find("COMPARE-TYPE").text == "IS-NOT-EQUAL"
        conditional = part.find("SW-DATA-DEF-PROPS/SW-DATA-DEF-PROPS-VARIANTS/SW-DATA-DEF-PROPS-CONDITIONAL")
        assert conditional is not None
        assert conditional.find("BASE-TYPE-REF").text == "/DataTypes/BaseTypes/uint8"

    def test_round_trip_with_validation(self):
        """build -> save -> reload -> assert field values with XSD validation ON."""
        document = AUTOSAR.getInstance()
        package = document.createARPackage("EnvConds")
        env_condition = package.createDiagnosticEnvironmentalCondition("Env1")
        formula = DiagnosticEnvConditionFormula()
        nrc = PositiveInteger()
        nrc.setValue("49")
        formula.setNrcValue(nrc)
        condition = DiagnosticEnvDataElementCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_EQUAL))
        condition.setCompareValue(_text_value_specification("42"))
        condition.setDataPrototypeIRef(_data_prototype_iref())
        condition.setSwDataDefProps(_sw_data_def_props("/DataTypes/BaseTypes/uint8"))
        formula.addPart(condition)
        env_condition.setFormula(formula)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            package_2 = document_2.getARPackages()[0]
            env_condition_2 = package_2.getReferrableElement("Env1", type(env_condition))
            assert env_condition_2 is not None
            formula_2 = env_condition_2.getFormula()
            assert formula_2 is not None
            assert formula_2.getNrcValue().getValue() == 49
            parts = formula_2.getParts()
            assert len(parts) == 1
            part = parts[0]
            assert type(part).__name__ == "DiagnosticEnvDataElementCondition"
            assert part.getCompareType().getValue() == DiagnosticCompareTypeEnum.IS_EQUAL
            assert part.getCompareValue().getValue().getValue() == "42"
            assert part.getSwDataDefProps().getBaseTypeRef().getDest() == "SW-BASE-TYPE"
            assert part.getSwDataDefProps().getBaseTypeRef().getValue() == "/DataTypes/BaseTypes/uint8"
            iref = part.getDataPrototypeIRef()
            assert iref is not None
            assert type(iref).__name__ == "DataPrototypeInSystemInstanceRef"
            assert iref.getContextRootCompositionRef().getValue() == "/AUTOSAR/System/RootSwComposition"
            assert [r.getValue() for r in iref.getContextComponentRefs()] == ["/AUTOSAR/System/Comp1"]
            assert [r.getValue() for r in iref.getContextDataPrototypeRefs()] == ["/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1"]
            assert iref.getTargetDataPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
