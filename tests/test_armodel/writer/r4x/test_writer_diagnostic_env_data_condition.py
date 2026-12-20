"""Fresh writer tests for DiagnosticEnvDataCondition, Table 4.41 (p.84, R23-11).

The writer reads the model via the getters and emits the inherited
COMPARE-TYPE followed by COMPARE-VALUE and DATA-ELEMENT-REF (XSD group order).
The round-trip test runs with XSD validation ON on both save and load.
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import TextValueSpecification
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import DiagnosticCompareTypeEnum, DiagnosticEnvDataCondition
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvConditionFormula
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, PositiveInteger, RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset the AUTOSAR singleton and pin R23-11 before each test."""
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


def _positive_integer(value: str) -> PositiveInteger:
    number = PositiveInteger()
    number.setValue(value)
    return number


class TestWriteDiagnosticEnvDataCondition:
    """Fresh spec-derived writer tests (Table 4.41)."""

    def test_write_field_values_in_xsd_order(self):
        """COMPARE-VALUE and DATA-ELEMENT-REF are emitted with values in XSD group order."""
        condition = DiagnosticEnvDataCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL))
        condition.setCompareValue(_text_value_specification("42"))
        condition.setDataElementRef(_ref("DIAGNOSTIC-DATA-ELEMENT", "/AUTOSAR/DiagDataElements/Dde1"))

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticEnvDataCondition(parent, condition)

        child = parent.find("DIAGNOSTIC-ENV-DATA-CONDITION")
        assert child is not None
        assert child.find("COMPARE-TYPE").text == "IS-LESS-OR-EQUAL"
        text_spec = child.find("COMPARE-VALUE/TEXT-VALUE-SPECIFICATION")
        assert text_spec is not None
        assert text_spec.find("VALUE").text == "42"
        data_element_ref = child.find("DATA-ELEMENT-REF")
        assert data_element_ref.attrib["DEST"] == "DIAGNOSTIC-DATA-ELEMENT"
        assert data_element_ref.text == "/AUTOSAR/DiagDataElements/Dde1"
        assert [c.tag for c in child] == ["COMPARE-TYPE", "COMPARE-VALUE", "DATA-ELEMENT-REF"]

    def test_unset_fields_emit_empty_element(self):
        """Unset own fields emit a DIAGNOSTIC-ENV-DATA-CONDITION with no children."""
        condition = DiagnosticEnvDataCondition()

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticEnvDataCondition(parent, condition)

        child = parent.find("DIAGNOSTIC-ENV-DATA-CONDITION")
        assert child is not None
        assert len(list(child)) == 0
        assert child.find("COMPARE-VALUE") is None
        assert child.find("DATA-ELEMENT-REF") is None

    def test_formula_parts_dispatch_writes_element(self):
        """The formula PARTS loop dispatches a DiagnosticEnvDataCondition part to its XSD element."""
        formula = DiagnosticEnvConditionFormula()
        condition = DiagnosticEnvDataCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_EQUAL))
        condition.setDataElementRef(_ref("DIAGNOSTIC-DATA-ELEMENT", "/AUTOSAR/DiagDataElements/Dde2"))
        formula.addPart(condition)

        parent = ET.Element("DIAGNOSTIC-ENV-CONDITION-FORMULA")
        ARXMLWriterR4_0_3().writeDiagnosticEnvConditionFormula(parent, formula)

        parts = parent.find("PARTS")
        assert parts is not None
        part = parts.find("DIAGNOSTIC-ENV-DATA-CONDITION")
        assert part is not None
        assert part.find("COMPARE-TYPE").text == "IS-EQUAL"
        assert part.find("DATA-ELEMENT-REF").text == "/AUTOSAR/DiagDataElements/Dde2"

    def test_round_trip_preserves_field_values_with_validation(self):
        """save -> reload preserves both field values with XSD validation ON."""
        document = AUTOSAR.getInstance()
        package = document.createARPackage("EnvConds")
        env_condition = package.createDiagnosticEnvironmentalCondition("Env1")
        formula = DiagnosticEnvConditionFormula()
        formula.setNrcValue(_positive_integer("49"))
        condition = DiagnosticEnvDataCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL))
        condition.setCompareValue(_text_value_specification("42"))
        condition.setDataElementRef(_ref("DIAGNOSTIC-DATA-ELEMENT", "/AUTOSAR/DiagDataElements/Dde1"))
        formula.addPart(condition)
        env_condition.setFormula(formula)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3(options={"validate": True}).save(file_path, document)
            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser(options={"validate": True}).load(file_path, document_2)

            package_2 = document_2.getARPackages()[0]
            env_condition_2 = package_2.getReferrableElement("Env1", type(env_condition))
            assert env_condition_2 is not None
            formula_2 = env_condition_2.getFormula()
            assert formula_2 is not None
            assert formula_2.getNrcValue().getValue() == 49
            parts = formula_2.getParts()
            assert len(parts) == 1
            part = parts[0]
            assert type(part).__name__ == "DiagnosticEnvDataCondition"
            assert part.getCompareType().getValue() == DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL
            assert part.getCompareValue() is not None
            assert part.getCompareValue().getValue().getValue() == "42"
            assert part.getDataElementRef() is not None
            assert part.getDataElementRef().getDest() == "DIAGNOSTIC-DATA-ELEMENT"
            assert part.getDataElementRef().getValue() == "/AUTOSAR/DiagDataElements/Dde1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
