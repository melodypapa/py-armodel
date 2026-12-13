"""Parser tests for DataPrototypeInSystemInstanceRef (XSD-only; AUTOSAR_00052.xsd l.27809).

XSD group DATA-PROTOTYPE-IN-SYSTEM-INSTANCE-REF: CONTEXT-ROOT-COMPOSITION-REF
(seq 20), CONTEXT-COMPONENT-REF (seq 30, 0..*), CONTEXT-PORT-REF (seq 40),
ROOT-DATA-PROTOTYPE-REF (seq 45), CONTEXT-DATA-PROTOTYPE-REF (seq 50, 0..*),
TARGET-DATA-PROTOTYPE-REF (seq 60).
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadDataPrototypeInSystemInstanceRef:
    """Field-value tests for readDataPrototypeInSystemInstanceRef."""

    def test_reads_all_field_values(self, parser):
        inner = (
            '<CONTEXT-ROOT-COMPOSITION-REF DEST="ROOT-SW-COMPOSITION-PROTOTYPE">/AUTOSAR/System/RootSwComposition</CONTEXT-ROOT-COMPOSITION-REF>'
            '<CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/System/Comp1</CONTEXT-COMPONENT-REF>'
            '<CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/InnerComp</CONTEXT-COMPONENT-REF>'
            '<CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/dataPort</CONTEXT-PORT-REF>'
            '<ROOT-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/System/RootSwComposition/Comp1/RootVdp</ROOT-DATA-PROTOTYPE-REF>'
            '<CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-ARRAY-ELEMENT">/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1</CONTEXT-DATA-PROTOTYPE-REF>'
            '<CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-ARRAY-ELEMENT">/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2</CONTEXT-DATA-PROTOTYPE-REF>'
            '<TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1</TARGET-DATA-PROTOTYPE-REF>'
        )
        element = _snip(inner, root_tag="DATA-PROTOTYPE-IREF")
        iref = parser.readDataPrototypeInSystemInstanceRef(element)
        assert type(iref).__name__ == "DataPrototypeInSystemInstanceRef"
        assert iref.getContextRootCompositionRef().getDest() == "ROOT-SW-COMPOSITION-PROTOTYPE"
        assert iref.getContextRootCompositionRef().getValue() == "/AUTOSAR/System/RootSwComposition"
        assert [r.getValue() for r in iref.getContextComponentRefs()] == ["/AUTOSAR/System/Comp1", "/AUTOSAR/System/Comp1/Sw1/InnerComp"]
        assert [r.getDest() for r in iref.getContextComponentRefs()] == ["SW-COMPONENT-PROTOTYPE", "SW-COMPONENT-PROTOTYPE"]
        assert iref.getContextPortRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert iref.getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp"
        assert [r.getValue() for r in iref.getContextDataPrototypeRefs()] == ["/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2"]
        assert iref.getTargetDataPrototypeRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert iref.getTargetDataPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"

    def test_empty_element_leaves_all_fields_unset(self, parser):
        """An empty wrapper leaves every member at its default (None/empty list)."""
        element = _snip("", root_tag="DATA-PROTOTYPE-IREF")
        iref = parser.readDataPrototypeInSystemInstanceRef(element)
        assert iref.getContextRootCompositionRef() is None
        assert iref.getContextComponentRefs() == []
        assert iref.getContextPortRef() is None
        assert iref.getRootDataPrototypeRef() is None
        assert iref.getContextDataPrototypeRefs() == []
        assert iref.getTargetDataPrototypeRef() is None
