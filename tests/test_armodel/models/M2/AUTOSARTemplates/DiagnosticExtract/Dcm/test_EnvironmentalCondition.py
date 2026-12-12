"""Model tests for DiagnosticExtract Dcm EnvironmentalCondition classes.

DiagnosticCompareTypeEnum (Table 4.40, p.83).
"""

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import DiagnosticCompareTypeEnum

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
