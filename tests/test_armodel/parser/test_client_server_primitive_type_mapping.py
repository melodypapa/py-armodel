"""Parser tests for ClientServerPrimitiveTypeMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.26, p.136; R23-11 XSD CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING, atp.Status="removed").

ARObject base state (S/T) is read via readARObject.
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadClientServerPrimitiveTypeMapping:
    def test_read_all_fields(self, parser):
        element = _snip(
            '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/AUTOSAR/PortInterfaces/I/Op/arg</ARGUMENT-REF>' '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>',
            root_tag="CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING",
        )
        mapping = parser.readClientServerPrimitiveTypeMapping(element)
        assert type(mapping).__name__ == "ClientServerPrimitiveTypeMapping"
        assert mapping.getArgument().getDest() == "ARGUMENT-DATA-PROTOTYPE"
        assert mapping.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_empty_element_leaves_fields_unset(self, parser):
        mapping = parser.readClientServerPrimitiveTypeMapping(_snip("", root_tag="CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING"))
        assert mapping.getArgument() is None
        assert mapping.getSystemSignal() is None
