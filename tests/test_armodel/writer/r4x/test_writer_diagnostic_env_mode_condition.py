"""
Fresh writer tests for DiagnosticEnvModeCondition, Table 4.43 (p.89, R23-11).

The writer reads the model via the getters and emits the inherited
COMPARE-TYPE followed by MODE-ELEMENT-REF (XSD group order). The round-trip
test runs with XSD validation ON on both save and load.
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import DiagnosticCompareTypeEnum, DiagnosticEnvModeCondition
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvConditionFormula
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset the AUTOSAR singleton and pin R23-11 before each test."""
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _positive_integer(value: str) -> PositiveInteger:
    number = PositiveInteger()
    number.setValue(value)
    return number


class TestWriteDiagnosticEnvModeCondition:
    """Fresh spec-derived writer tests (Table 4.43) asserting field values."""

    def test_write_field_values_in_xsd_order(self):
        condition = DiagnosticEnvModeCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_EQUAL))
        condition.setModeElementRef(_ref("DIAGNOSTIC-ENV-BSW-MODE-ELEMENT", "/AUTOSAR/DiagEnvConditions/Env1/ModeElements/BswMode1"))

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticEnvModeCondition(parent, condition)

        child = parent.find("DIAGNOSTIC-ENV-MODE-CONDITION")
        assert child is not None
        assert child.find("COMPARE-TYPE").text == "IS-EQUAL"
        mode_element_ref = child.find("MODE-ELEMENT-REF")
        assert mode_element_ref.attrib["DEST"] == "DIAGNOSTIC-ENV-BSW-MODE-ELEMENT"
        assert mode_element_ref.text == "/AUTOSAR/DiagEnvConditions/Env1/ModeElements/BswMode1"
        assert [c.tag for c in child] == ["COMPARE-TYPE", "MODE-ELEMENT-REF"]

    def test_unset_fields_emit_empty_element(self):
        condition = DiagnosticEnvModeCondition()

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticEnvModeCondition(parent, condition)

        child = parent.find("DIAGNOSTIC-ENV-MODE-CONDITION")
        assert child is not None
        assert len(list(child)) == 0
        assert child.find("COMPARE-TYPE") is None
        assert child.find("MODE-ELEMENT-REF") is None

    def test_formula_parts_dispatch_writes_element(self):
        formula = DiagnosticEnvConditionFormula()
        condition = DiagnosticEnvModeCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_NOT_EQUAL))
        condition.setModeElementRef(_ref("DIAGNOSTIC-ENV-SWC-MODE-ELEMENT", "/AUTOSAR/DiagEnvConditions/Env1/ModeElements/SwcMode1"))
        formula.addPart(condition)

        parent = ET.Element("DIAGNOSTIC-ENV-CONDITION-FORMULA")
        ARXMLWriterR4_0_3().writeDiagnosticEnvConditionFormula(parent, formula)

        parts = parent.find("PARTS")
        assert parts is not None
        part = parts.find("DIAGNOSTIC-ENV-MODE-CONDITION")
        assert part is not None
        assert part.find("COMPARE-TYPE").text == "IS-NOT-EQUAL"
        assert part.find("MODE-ELEMENT-REF").text == "/AUTOSAR/DiagEnvConditions/Env1/ModeElements/SwcMode1"

    def test_round_trip_preserves_field_values_with_validation(self):
        document = AUTOSAR.getInstance()
        package = document.createARPackage("EnvConds")
        env_condition = package.createDiagnosticEnvironmentalCondition("Env1")
        formula = DiagnosticEnvConditionFormula()
        formula.setNrcValue(_positive_integer("49"))
        condition = DiagnosticEnvModeCondition()
        condition.setCompareType(DiagnosticCompareTypeEnum().setValue(DiagnosticCompareTypeEnum.IS_EQUAL))
        condition.setModeElementRef(_ref("DIAGNOSTIC-ENV-BSW-MODE-ELEMENT", "/AUTOSAR/DiagEnvConditions/Env1/ModeElements/BswMode1"))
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
            assert type(part).__name__ == "DiagnosticEnvModeCondition"
            assert part.getCompareType().getValue() == DiagnosticCompareTypeEnum.IS_EQUAL
            assert part.getModeElementRef() is not None
            assert part.getModeElementRef().getDest() == "DIAGNOSTIC-ENV-BSW-MODE-ELEMENT"
            assert part.getModeElementRef().getValue() == "/AUTOSAR/DiagEnvConditions/Env1/ModeElements/BswMode1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
