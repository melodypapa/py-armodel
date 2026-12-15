"""Parser tests for ClientServerToSignalGroupMapping (R4.1.3 Table 5.21, p.133;
R23-11 XSD CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING, atp.Status="removed").

All 9 XSD group elements read in sequence order; base DataMapping level via readDataMapping.
"""

from tests.test_armodel.parser._helpers import _snip

NS = "http://autosar.org/schema/r4.0"


class TestReadClientServerToSignalGroupMapping:
    def test_reads_all_field_values(self, parser):
        inner = (
            '<APPLICATION-ERROR><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/A/Err</SYSTEM-SIGNAL-REF></APPLICATION-ERROR>'
            '<CLIENT-ID><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/A/Cid</SYSTEM-SIGNAL-REF></CLIENT-ID>'
            "<COMPOSITE-TYPE-MAPPINGS><CLIENT-SERVER-ARRAY-TYPE-MAPPING>"
            '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/A/arg</ARGUMENT-REF>'
            "</CLIENT-SERVER-ARRAY-TYPE-MAPPING></COMPOSITE-TYPE-MAPPINGS>"
            '<EMPTY-SIGNAL><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/A/Empty</SYSTEM-SIGNAL-REF></EMPTY-SIGNAL>'
            '<MAPPED-OPERATION-IREF><BASE-REF DEST="OPERATION">/A/Op</BASE-REF></MAPPED-OPERATION-IREF>'
            "<PRIMITIVE-TYPE-MAPPINGS><CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING>"
            '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/A/arg2</ARGUMENT-REF>'
            "</CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING></PRIMITIVE-TYPE-MAPPINGS>"
            '<REQUEST-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/A/Req</REQUEST-GROUP-REF>'
            '<RESPONSE-GROUP-REF DEST="SYSTEM-SIGNAL-GROUP">/A/Resp</RESPONSE-GROUP-REF>'
            '<SEQUENCE-COUNTER><SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/A/Seq</SYSTEM-SIGNAL-REF></SEQUENCE-COUNTER>'
        )
        element = _snip(inner, root_tag="CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
        mapping = parser.readClientServerToSignalGroupMapping(element)
        assert type(mapping).__name__ == "ClientServerToSignalGroupMapping"
        assert mapping.getApplicationError().getSystemSignal().getValue() == "/A/Err"
        assert mapping.getClientID().getSystemSignal().getValue() == "/A/Cid"
        assert mapping.getCompositeTypeMappings()[0].getArgument().getValue() == "/A/arg"
        assert mapping.getEmptySignal().getSystemSignal().getValue() == "/A/Empty"
        assert mapping.getMappedOperationIRef() is not None
        assert mapping.getPrimitiveTypeMappings()[0].getArgument().getValue() == "/A/arg2"
        assert mapping.getRequestGroup().getValue() == "/A/Req"
        assert mapping.getResponseGroup().getValue() == "/A/Resp"
        assert mapping.getSequenceCounter().getSystemSignal().getValue() == "/A/Seq"

    def test_empty_element_leaves_all_unset(self, parser):
        element = _snip("", root_tag="CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
        mapping = parser.readClientServerToSignalGroupMapping(element)
        assert mapping.getApplicationError() is None
        assert mapping.getClientID() is None
        assert mapping.getCompositeTypeMappings() == []
        assert mapping.getEmptySignal() is None
        assert mapping.getMappedOperationIRef() is None
        assert mapping.getPrimitiveTypeMappings() == []
        assert mapping.getRequestGroup() is None
        assert mapping.getResponseGroup() is None
        assert mapping.getSequenceCounter() is None
