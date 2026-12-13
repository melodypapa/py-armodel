"""Model tests for DiagnosticExtract Dcm EnvironmentalCondition classes.

DiagnosticCompareTypeEnum (Table 4.40, p.83).
DiagnosticEnvDataCondition (Table 4.41, p.84).
"""

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import TextValueSpecification
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import DiagnosticCompareTypeEnum, DiagnosticEnvDataCondition
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvCompareCondition
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, RefType

COMPARE_TYPE_ENUM_NOTE = "Enumeration for the type of a comparison of values usually expressed by the following operators: ==, !=, <, <=, >, >="


class Test_DiagnosticCompareTypeEnum:
    """Test cases for DiagnosticCompareTypeEnum (Table 4.40, p.83)."""

    def test_instantiation_and_displayed_order(self):
        enum = DiagnosticCompareTypeEnum()
        assert enum.getEnumValues() == (
            DiagnosticCompareTypeEnum.IS_EQUAL,
            DiagnosticCompareTypeEnum.IS_GREATER_OR_EQUAL,
            DiagnosticCompareTypeEnum.IS_GREATER_THAN,
            DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL,
            DiagnosticCompareTypeEnum.IS_LESS_THAN,
            DiagnosticCompareTypeEnum.IS_NOT_EQUAL,
        )

    def test_literal_members(self):
        assert DiagnosticCompareTypeEnum.IS_EQUAL == "IS-EQUAL"
        assert DiagnosticCompareTypeEnum.IS_GREATER_OR_EQUAL == "IS-GREATER-OR-EQUAL"
        assert DiagnosticCompareTypeEnum.IS_GREATER_THAN == "IS-GREATER-THAN"
        assert DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL == "IS-LESS-OR-EQUAL"
        assert DiagnosticCompareTypeEnum.IS_LESS_THAN == "IS-LESS-THAN"
        assert DiagnosticCompareTypeEnum.IS_NOT_EQUAL == "IS-NOT-EQUAL"

    def test_validate_enum_value(self):
        enum = DiagnosticCompareTypeEnum()
        assert enum.validateEnumValue("IS-EQUAL") is True
        assert enum.validateEnumValue("invalid") is False

    def test_instantiable_and_value_round_trip(self):
        enum = DiagnosticCompareTypeEnum()
        enum.setValue(DiagnosticCompareTypeEnum.IS_GREATER_THAN)
        assert enum.getValue() == DiagnosticCompareTypeEnum.IS_GREATER_THAN

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DiagnosticCompareTypeEnum.__doc__ == COMPARE_TYPE_ENUM_NOTE


class TestDiagnosticEnvDataCondition:
    """Fresh spec-derived tests for DiagnosticEnvDataCondition (Table 4.41, p.84)."""

    @pytest.fixture(autouse=True)
    def parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        return document.createARPackage("AUTOSAR")

    def _condition(self, parent):
        condition = DiagnosticEnvDataCondition()
        condition.parent = parent
        return condition

    def test_initialization(self, parent):
        condition = self._condition(parent)
        assert condition.getCompareValue() is None
        assert condition.getDataElementRef() is None
        assert isinstance(condition, DiagnosticEnvCompareCondition)

    def test_get_set_compare_value(self, parent):
        condition = self._condition(parent)
        value_spec = TextValueSpecification()
        literal = ARLiteral()
        literal.setValue("42")
        value_spec.setValue(literal)
        assert condition.setCompareValue(value_spec) is condition
        assert condition.getCompareValue() is value_spec
        condition.setCompareValue(None)
        assert condition.getCompareValue() is value_spec

    def test_get_set_data_element_ref(self, parent):
        condition = self._condition(parent)
        ref = RefType()
        ref.setDest("DIAGNOSTIC-DATA-ELEMENT")
        ref.setValue("/AUTOSAR/DiagDataElements/Dde1")
        assert condition.setDataElementRef(ref) is condition
        assert condition.getDataElementRef() is ref
        condition.setDataElementRef(None)
        assert condition.getDataElementRef() is ref
