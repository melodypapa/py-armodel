"""Parser tests for SwcServiceDependencyInCompositionInstanceRef (R4.2.1 AUTOSAR_TPS_DiagnosticExtractTemplate.pdf Table D.2, p.206; R23-11 XSD SWC-SERVICE-DEPENDENCY-IN-COMPOSITION-INSTANCE-REF, atp.Status="removed").

XSD group SWC-SERVICE-DEPENDENCY-IN-COMPOSITION-INSTANCE-REF (AUTOSAR_00052.xsd l.117624):
BASE-REF (seq 10), ROOT-CONTEXT-REF (seq 20), CONTEXT-SW-COMPONENT-PROTOTYPE-REF
(seq 30, 0..*), TARGET-SWC-SERVICE-DEPENDENCY-REF (seq 40).
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadSwcServiceDependencyInCompositionInstanceRef:
    """Field-value tests for readSwcServiceDependencyInCompositionInstanceRef."""

    def test_reads_all_field_values(self, parser):
        inner = (
            '<BASE-REF DEST="COMPOSITION-SW-COMPONENT-TYPE">/AUTOSAR/TopLevelComposition</BASE-REF>'
            '<ROOT-CONTEXT-REF DEST="ROOT-SW-COMPOSITION-PROTOTYPE">/AUTOSAR/System/RootSwComposition</ROOT-CONTEXT-REF>'
            '<CONTEXT-SW-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/TopLevelComposition/Comp1</CONTEXT-SW-COMPONENT-PROTOTYPE-REF>'
            '<CONTEXT-SW-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/AUTOSAR/TopLevelComposition/Comp2</CONTEXT-SW-COMPONENT-PROTOTYPE-REF>'
            '<TARGET-SWC-SERVICE-DEPENDENCY-REF DEST="SWC-SERVICE-DEPENDENCY">/AUTOSAR/TopLevelComposition/SwcServiceDependency</TARGET-SWC-SERVICE-DEPENDENCY-REF>'
        )
        element = _snip(inner, root_tag="SWC-SERVICE-DEPENDENCY-IREF")
        iref = parser.readSwcServiceDependencyInCompositionInstanceRef(element)
        assert type(iref).__name__ == "SwcServiceDependencyInCompositionInstanceRef"

        assert iref.getBaseRef().getDest() == "COMPOSITION-SW-COMPONENT-TYPE"
        assert iref.getBaseRef().getValue() == "/AUTOSAR/TopLevelComposition"
        assert iref.getRootContextRef().getDest() == "ROOT-SW-COMPOSITION-PROTOTYPE"
        assert iref.getRootContextRef().getValue() == "/AUTOSAR/System/RootSwComposition"
        assert [r.getValue() for r in iref.getContextSwComponentPrototypeRefs()] == [
            "/AUTOSAR/TopLevelComposition/Comp1",
            "/AUTOSAR/TopLevelComposition/Comp2",
        ]
        assert [r.getDest() for r in iref.getContextSwComponentPrototypeRefs()] == [
            "SW-COMPONENT-PROTOTYPE",
            "SW-COMPONENT-PROTOTYPE",
        ]
        assert iref.getTargetSwcServiceDependencyRef().getDest() == "SWC-SERVICE-DEPENDENCY"
        assert iref.getTargetSwcServiceDependencyRef().getValue() == "/AUTOSAR/TopLevelComposition/SwcServiceDependency"

    def test_empty_element_leaves_all_fields_unset(self, parser):
        element = _snip("", root_tag="SWC-SERVICE-DEPENDENCY-IREF")
        iref = parser.readSwcServiceDependencyInCompositionInstanceRef(element)
        assert iref.getBaseRef() is None
        assert iref.getContextSwComponentPrototypeRefs() == []
        assert iref.getRootContextRef() is None
        assert iref.getTargetSwcServiceDependencyRef() is None
