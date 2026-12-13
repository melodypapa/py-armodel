"""
Parser tests for DiagnosticEnvDataElementCondition, Table 4.42 (p.85, R23-11).

Own element: COMPARE-TYPE (inherited), COMPARE-VALUE (0..1 aggr),
DATA-PROTOTYPE-IREF (0..1 iref of DataPrototypeInSystemInstanceRef) and
SW-DATA-DEF-PROPS (0..1 aggr), read in XSD group order. The formula PARTS loop
dispatches DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION to readDiagnosticEnvDataElementCondition.
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadDiagnosticEnvDataElementCondition:
    """Field-value tests for readDiagnosticEnvDataElementCondition (Table 4.42)."""

    def _read(self, parser, inner):
        from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import DiagnosticEnvDataElementCondition

        condition = DiagnosticEnvDataElementCondition()
        element = _snip(inner, root_tag="DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION")
        parser.readDiagnosticEnvDataElementCondition(element, condition)
        return condition

    def test_reads_compare_value_and_sw_data_def_props(self, parser):
        """COMPARE-VALUE and SW-DATA-DEF-PROPS are read with their field values."""
        inner = (
            "<COMPARE-TYPE>IS-EQUAL</COMPARE-TYPE>"
            "<COMPARE-VALUE><TEXT-VALUE-SPECIFICATION><SHORT-LABEL>Limit</SHORT-LABEL><VALUE>42</VALUE></TEXT-VALUE-SPECIFICATION></COMPARE-VALUE>"
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>"
            '<BASE-TYPE-REF DEST="SW-BASE-TYPE">/DataTypes/BaseTypes/uint8</BASE-TYPE-REF>'
            '<DATA-CONSTR-REF DEST="DATA-CONSTR">/DataTypes/Constrs/DC1</DATA-CONSTR-REF>'
            "</SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>"
        )
        condition = self._read(parser, inner)
        assert condition.getCompareType().getValue() == "IS-EQUAL"
        compare_value = condition.getCompareValue()
        assert compare_value is not None
        assert compare_value.getValue().getValue() == "42"
        sw_data_def_props = condition.getSwDataDefProps()
        assert sw_data_def_props is not None
        assert sw_data_def_props.getBaseTypeRef().getDest() == "SW-BASE-TYPE"
        assert sw_data_def_props.getBaseTypeRef().getValue() == "/DataTypes/BaseTypes/uint8"
        assert sw_data_def_props.getDataConstrRef().getValue() == "/DataTypes/Constrs/DC1"
        assert condition.getDataPrototypeIRef() is None

    def test_reads_data_prototype_iref_field_values(self, parser):
        """DATA-PROTOTYPE-IREF is read into a typed DataPrototypeInSystemInstanceRef."""
        inner = (
            "<COMPARE-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>7</VALUE></NUMERICAL-VALUE-SPECIFICATION></COMPARE-VALUE>"
            "<DATA-PROTOTYPE-IREF>"
            '<CONTEXT-ROOT-COMPOSITION-REF DEST="ROOT-SW-COMPOSITION-PROTOTYPE">/AUTOSAR/System/RootSwComposition</CONTEXT-ROOT-COMPOSITION-REF>'
            '<CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/System/Comp1</CONTEXT-COMPONENT-REF>'
            '<CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/dataPort</CONTEXT-PORT-REF>'
            '<ROOT-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/System/RootSwComposition/Comp1/RootVdp</ROOT-DATA-PROTOTYPE-REF>'
            '<CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-ARRAY-ELEMENT">/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1</CONTEXT-DATA-PROTOTYPE-REF>'
            '<TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1</TARGET-DATA-PROTOTYPE-REF>'
            "</DATA-PROTOTYPE-IREF>"
        )
        condition = self._read(parser, inner)
        iref = condition.getDataPrototypeIRef()
        assert iref is not None
        assert type(iref).__name__ == "DataPrototypeInSystemInstanceRef"
        assert iref.getContextRootCompositionRef().getValue() == "/AUTOSAR/System/RootSwComposition"
        assert [r.getValue() for r in iref.getContextComponentRefs()] == ["/AUTOSAR/System/Comp1"]
        assert iref.getContextPortRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert iref.getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp"
        assert [r.getValue() for r in iref.getContextDataPrototypeRefs()] == ["/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1"]
        assert iref.getTargetDataPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"

    def test_absent_fields_leave_all_none(self, parser):
        """An empty element leaves every own attribute at None."""
        condition = self._read(parser, "")
        assert condition.getCompareType() is None
        assert condition.getCompareValue() is None
        assert condition.getSwDataDefProps() is None
        assert condition.getDataPrototypeIRef() is None

    def test_formula_parts_dispatch_reads_data_element_condition(self, parser):
        """The PARTS loop dispatches DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION to the concrete part."""
        from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvConditionFormula

        inner = (
            "<NRC-VALUE>49</NRC-VALUE>"
            "<OP>LOGICAL-OR</OP>"
            "<PARTS>"
            "<DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION>"
            "<COMPARE-TYPE>IS-NOT-EQUAL</COMPARE-TYPE>"
            "<COMPARE-VALUE><NUMERICAL-VALUE-SPECIFICATION><VALUE>7</VALUE></NUMERICAL-VALUE-SPECIFICATION></COMPARE-VALUE>"
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>"
            '<BASE-TYPE-REF DEST="SW-BASE-TYPE">/DataTypes/BaseTypes/uint8</BASE-TYPE-REF>'
            "</SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>"
            "</DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION>"
            "</PARTS>"
        )
        formula = DiagnosticEnvConditionFormula()
        element = _snip(inner, root_tag="DIAGNOSTIC-ENV-CONDITION-FORMULA")
        parser.readDiagnosticEnvConditionFormula(element, formula)
        parts = formula.getParts()
        assert len(parts) == 1
        part = parts[0]
        assert type(part).__name__ == "DiagnosticEnvDataElementCondition"
        assert part.getCompareType().getValue() == "IS-NOT-EQUAL"
        assert part.getCompareValue().getValue().getValue() == 7
        assert part.getSwDataDefProps().getBaseTypeRef().getValue() == "/DataTypes/BaseTypes/uint8"
