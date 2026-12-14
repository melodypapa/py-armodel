"""Parser tests for ApplicationErrorMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.24, p.135; R23-11 XSD APPLICATION-ERROR-MAPPING, atp.Status="removed").

XSD group element: SYSTEM-SIGNAL-REF (minOccurs 0 in the XSD although the R4.1.3
table says multiplicity 1). ARObject base state (S/T) is read via readARObject.
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadApplicationErrorMapping:
    """Field-value tests for readApplicationErrorMapping."""

    def test_reads_all_field_values(self, parser):
        inner = '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/MySystem/MySystemSignal</SYSTEM-SIGNAL-REF>'
        element = _snip(inner, root_tag="APPLICATION-ERROR")
        mapping = parser.readApplicationErrorMapping(element)
        assert type(mapping).__name__ == "ApplicationErrorMapping"
        assert mapping.getSystemSignal() is not None
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/MySystem/MySystemSignal"

    def test_empty_element_leaves_field_unset(self, parser):
        element = _snip("", root_tag="APPLICATION-ERROR")
        mapping = parser.readApplicationErrorMapping(element)
        assert mapping.getSystemSignal() is None
