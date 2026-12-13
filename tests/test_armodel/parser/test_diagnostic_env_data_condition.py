"""Fresh reader tests for DiagnosticEnvDataCondition, Table 4.41 (p.84, R23-11).

A minimal DIAGNOSTIC-ENV-DATA-CONDITION carries its own 0..1 COMPARE-VALUE
(ValueSpecification) and 0..1 DATA-ELEMENT-REF, plus the inherited COMPARE-TYPE
from DiagnosticEnvCompareCondition.  These tests assert field VALUES, not
element counts.
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadDiagnosticEnvDataCondition:
    """Fresh spec-derived reader tests (Table 4.41)."""

    def _read(self, parser, inner):
        from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import DiagnosticEnvDataCondition

        condition = DiagnosticEnvDataCondition()
        element = _snip(inner, root_tag="DIAGNOSTIC-ENV-DATA-CONDITION")
        parser.readDiagnosticEnvDataCondition(element, condition)
        return condition

    def test_reads_compare_value_and_data_element_ref(self, parser):
        """COMPARE-VALUE and DATA-ELEMENT-REF are read into typed fields with their values."""
        inner = (
            "<COMPARE-VALUE><TEXT-VALUE-SPECIFICATION>"
            "<SHORT-LABEL>Limit</SHORT-LABEL><VALUE>42</VALUE>"
            "</TEXT-VALUE-SPECIFICATION></COMPARE-VALUE>"
            '<DATA-ELEMENT-REF DEST="DIAGNOSTIC-DATA-ELEMENT">/AUTOSAR/DiagDataElements/Dde1</DATA-ELEMENT-REF>'
        )
        condition = self._read(parser, inner)

        compare_value = condition.getCompareValue()
        assert compare_value is not None
        assert compare_value.getValue().getValue() == "42"
        data_element_ref = condition.getDataElementRef()
        assert data_element_ref is not None
        assert data_element_ref.getDest() == "DIAGNOSTIC-DATA-ELEMENT"
        assert data_element_ref.getValue() == "/AUTOSAR/DiagDataElements/Dde1"

    def test_absent_children_leave_fields_none(self, parser):
        """An element with neither child leaves both own fields unset."""
        condition = self._read(parser, "")
        assert condition.getCompareValue() is None
        assert condition.getDataElementRef() is None

    def test_formula_parts_dispatch_reads_data_condition(self, parser):
        """The formula PARTS loop dispatches the data-condition tag to a DiagnosticEnvDataCondition part."""
        from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvConditionFormula

        inner = (
            "<NRC-VALUE>49</NRC-VALUE>"
            "<OP>LOGICAL-AND</OP>"
            "<PARTS>"
            "<DIAGNOSTIC-ENV-DATA-CONDITION>"
            "<COMPARE-TYPE>IS-EQUAL</COMPARE-TYPE>"
            '<DATA-ELEMENT-REF DEST="DIAGNOSTIC-DATA-ELEMENT">/AUTOSAR/DiagDataElements/Dde2</DATA-ELEMENT-REF>'
            "</DIAGNOSTIC-ENV-DATA-CONDITION>"
            "</PARTS>"
        )
        formula = DiagnosticEnvConditionFormula()
        element = _snip(inner, root_tag="DIAGNOSTIC-ENV-CONDITION-FORMULA")
        parser.readDiagnosticEnvConditionFormula(element, formula)

        parts = formula.getParts()
        assert len(parts) == 1
        part = parts[0]
        assert type(part).__name__ == "DiagnosticEnvDataCondition"
        assert part.getCompareType().getValue() == "IS-EQUAL"
        assert part.getDataElementRef().getValue() == "/AUTOSAR/DiagDataElements/Dde2"
