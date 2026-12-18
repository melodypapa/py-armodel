"""Parser tests for ClientServerToSignalGroupMapping and its legacy children (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Tables 5.21/5.23/5.25; R23-11 XSD, atp.Status="removed")."""

from tests.test_armodel.parser._helpers import _snip


class TestReadClientServerToSignalGroupChildren:
    def test_read_empty_signal_mapping(self, parser):
        element = _snip('<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Empty</SYSTEM-SIGNAL-REF>', root_tag="EMPTY-SIGNAL")
        mapping = parser.readEmptySignalMapping(element)
        assert type(mapping).__name__ == "EmptySignalMapping"
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Empty"

    def test_read_sequence_counter_mapping(self, parser):
        element = _snip('<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/SequenceCounter</SYSTEM-SIGNAL-REF>', root_tag="SEQUENCE-COUNTER")
        mapping = parser.readSequenceCounterMapping(element)
        assert type(mapping).__name__ == "SequenceCounterMapping"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/SequenceCounter"


class TestReadClientServerToSignalGroupMapping:
    def test_read_all_fields(self, parser):
        inner = (
            '<APPLICATION-ERROR><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/AppErr</SYSTEM-SIGNAL-REF></APPLICATION-ERROR>'
            '<CLIENT-ID><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/ClientId</SYSTEM-SIGNAL-REF></CLIENT-ID>'
            "<COMPOSITE-TYPE-MAPPINGS><CLIENT-SERVER-ARRAY-TYPE-MAPPING/></COMPOSITE-TYPE-MAPPINGS>"
            '<EMPTY-SIGNAL><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Empty</SYSTEM-SIGNAL-REF></EMPTY-SIGNAL>'
            '<MAPPED-OPERATION-IREF><BASE-REF DEST="CLIENT-SERVER-OPERATION">/AUTOSAR/PortInterfaces/I/Op</BASE-REF></MAPPED-OPERATION-IREF>'
            "<PRIMITIVE-TYPE-MAPPINGS><CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING>"
            '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/AUTOSAR/PortInterfaces/I/Op/arg</ARGUMENT-REF>'
            "</CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING></PRIMITIVE-TYPE-MAPPINGS>"
            '<REQUEST-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/AUTOSAR/System/S/RequestGroup</REQUEST-GROUP-REF>'
            '<RESPONSE-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/AUTOSAR/System/S/ResponseGroup</RESPONSE-GROUP-REF>'
            '<SEQUENCE-COUNTER><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/SequenceCounter</SYSTEM-SIGNAL-REF></SEQUENCE-COUNTER>'
        )
        mapping = parser.readClientServerToSignalGroupMapping(_snip(inner, root_tag="CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING"))
        assert type(mapping).__name__ == "ClientServerToSignalGroupMapping"
        assert mapping.getApplicationError().getSystemSignal().getValue() == "/AUTOSAR/System/S/AppErr"
        assert mapping.getClientID().getSystemSignal().getValue() == "/AUTOSAR/System/S/ClientId"
        assert [type(m).__name__ for m in mapping.getCompositeTypeMappings()] == ["ClientServerArrayTypeMapping"]
        assert mapping.getEmptySignal().getSystemSignal().getValue() == "/AUTOSAR/System/S/Empty"
        assert mapping.getMappedOperationIRef().getBaseRef().getValue() == "/AUTOSAR/PortInterfaces/I/Op"
        assert mapping.getPrimitiveTypeMappings()[0].getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert mapping.getRequestGroupRef().getValue() == "/AUTOSAR/System/S/RequestGroup"
        assert mapping.getResponseGroupRef().getValue() == "/AUTOSAR/System/S/ResponseGroup"
        assert mapping.getSequenceCounter().getSystemSignal().getValue() == "/AUTOSAR/System/S/SequenceCounter"

    def test_empty_element_leaves_fields_unset(self, parser):
        mapping = parser.readClientServerToSignalGroupMapping(_snip("", root_tag="CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING"))
        assert mapping.getApplicationError() is None
        assert mapping.getCompositeTypeMappings() == []
        assert mapping.getEmptySignal() is None
        assert mapping.getSequenceCounter() is None
