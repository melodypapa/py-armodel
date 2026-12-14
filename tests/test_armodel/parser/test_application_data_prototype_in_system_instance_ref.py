"""Parser tests for ApplicationDataPrototypeInSystemInstanceRef (legacy; R4.3.1
AUTOSAR_TPS_SystemTemplate.pdf Table B.6, p.613; R23-11 XSD
APPLICATION-DATA-PROTOTYPE-IN-SYSTEM-INSTANCE-REF, atp.Status="removed").

XSD group elements (sequenceOffset order): CONTEXT-COMPOSITION-REF (20),
CONTEXT-COMPONENT-REF (30, 0..*), CONTEXT-PORT-REF (40), ROOT-DATA-PROTOTYPE-REF
(50), CONTEXT-DATA-PROTOTYPE-REF (60, 0..*), TARGET-DATA-PROTOTYPE-REF (70).
BASE-REF is atpDerived ("Association <<atpDerived>>base skipped") and has no XML
element.
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadApplicationDataPrototypeInSystemInstanceRef:
    """Field-value tests for readApplicationDataPrototypeInSystemInstanceRef."""

    def test_reads_all_field_values(self, parser):
        inner = (
            '<CONTEXT-COMPOSITION-REF DEST="ROOT-SW-COMPOSITION-PROTOTYPE">/AUTOSAR/System/RootSwComposition</CONTEXT-COMPOSITION-REF>'
            '<CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/System/Comp1</CONTEXT-COMPONENT-REF>'
            '<CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/InnerComp</CONTEXT-COMPONENT-REF>'
            '<CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/dataPort</CONTEXT-PORT-REF>'
            '<ROOT-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/System/RootSwComposition/Comp1/RootVdp</ROOT-DATA-PROTOTYPE-REF>'
            '<CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-ARRAY-ELEMENT">/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1</CONTEXT-DATA-PROTOTYPE-REF>'
            '<CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-ARRAY-ELEMENT">/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2</CONTEXT-DATA-PROTOTYPE-REF>'
            '<TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1</TARGET-DATA-PROTOTYPE-REF>'
        )
        element = _snip(inner, root_tag="APPLICATION-DATA-PROTOTYPE-IREF")
        iref = parser.readApplicationDataPrototypeInSystemInstanceRef(element)
        assert type(iref).__name__ == "ApplicationDataPrototypeInSystemInstanceRef"
        assert iref.getContextCompositionRef().getDest() == "ROOT-SW-COMPOSITION-PROTOTYPE"
        assert iref.getContextCompositionRef().getValue() == "/AUTOSAR/System/RootSwComposition"
        assert [r.getValue() for r in iref.getContextComponentRefs()] == ["/AUTOSAR/System/Comp1", "/AUTOSAR/System/Comp1/Sw1/InnerComp"]
        assert [r.getDest() for r in iref.getContextComponentRefs()] == ["SW-COMPONENT-PROTOTYPE", "SW-COMPONENT-PROTOTYPE"]
        assert iref.getContextPortRef().getDest() == "P-PORT-PROTOTYPE"
        assert iref.getContextPortRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert iref.getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp"
        assert [r.getValue() for r in iref.getContextDataPrototypeRefs()] == ["/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2"]
        assert iref.getTargetDataPrototypeRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert iref.getTargetDataPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"
        assert iref.getBaseRef() is None

    def test_empty_element_leaves_all_fields_unset(self, parser):
        """An empty wrapper leaves every member at its default (None/empty list)."""
        element = _snip("", root_tag="APPLICATION-DATA-PROTOTYPE-IREF")
        iref = parser.readApplicationDataPrototypeInSystemInstanceRef(element)
        assert iref.getBaseRef() is None
        assert iref.getContextCompositionRef() is None
        assert iref.getContextComponentRefs() == []
        assert iref.getContextDataPrototypeRefs() == []
        assert iref.getContextPortRef() is None
        assert iref.getRootDataPrototypeRef() is None
        assert iref.getTargetDataPrototypeRef() is None
