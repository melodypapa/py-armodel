"""Parser tests for the legacy ClientServer*TypeMapping family (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Tables 5.27-5.32; R23-11 XSD CLIENT-SERVER-*, atp.Status="removed").

ARObject base state (S/T) is read via readARObject / the inherited composite helper.
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadClientServerTypeMappings:
    def test_read_composite_argument(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerArrayTypeMapping

        element = _snip('<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/AUTOSAR/PortInterfaces/I/Op/arg</ARGUMENT-REF>', root_tag="CLIENT-SERVER-ARRAY-TYPE-MAPPING")
        mapping = ClientServerArrayTypeMapping()
        parser.readClientServerCompositeTypeMapping(element, mapping)
        assert mapping.getArgument().getDest() == "ARGUMENT-DATA-PROTOTYPE"
        assert mapping.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"

    def test_read_array_element_mapping_all_fields(self, parser):
        inner = (
            "<COMPLEX-TYPE-MAPPING><CLIENT-SERVER-ARRAY-TYPE-MAPPING>"
            "<ARRAY-ELEMENT-MAPPINGS><CLIENT-SERVER-ARRAY-ELEMENT-MAPPING>"
            '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Nested</SYSTEM-SIGNAL-REF>'
            "</CLIENT-SERVER-ARRAY-ELEMENT-MAPPING></ARRAY-ELEMENT-MAPPINGS>"
            "</CLIENT-SERVER-ARRAY-TYPE-MAPPING></COMPLEX-TYPE-MAPPING>"
            "<INDEXED-ARRAY-ELEMENT><INDEX>2</INDEX></INDEXED-ARRAY-ELEMENT>"
            '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
        )
        mapping = parser.readClientServerArrayElementMapping(_snip(inner, root_tag="CLIENT-SERVER-ARRAY-ELEMENT-MAPPING"))
        assert type(mapping).__name__ == "ClientServerArrayElementMapping"
        assert type(mapping.getComplexTypeMapping()).__name__ == "ClientServerArrayTypeMapping"
        assert len(mapping.getComplexTypeMapping().getArrayElementMappings()) == 1
        assert mapping.getComplexTypeMapping().getArrayElementMappings()[0].getSystemSignal().getValue() == "/AUTOSAR/System/S/Nested"
        assert mapping.getIndexedArrayElement().getIndex().getValue() == 2
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_read_array_type_mapping_list(self, parser):
        inner = (
            '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/AUTOSAR/PortInterfaces/I/Op/arg</ARGUMENT-REF>'
            "<ARRAY-ELEMENT-MAPPINGS><CLIENT-SERVER-ARRAY-ELEMENT-MAPPING>"
            '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
            "</CLIENT-SERVER-ARRAY-ELEMENT-MAPPING></ARRAY-ELEMENT-MAPPINGS>"
        )
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerArrayTypeMapping

        mapping = ClientServerArrayTypeMapping()
        parser.readClientServerArrayTypeMapping(_snip(inner, root_tag="CLIENT-SERVER-ARRAY-TYPE-MAPPING"), mapping)
        assert mapping.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert len(mapping.getArrayElementMappings()) == 1
        assert mapping.getArrayElementMappings()[0].getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_read_record_element_mapping_all_fields(self, parser):
        inner = (
            '<APPLICATION-RECORD-ELEMENT-REF DEST="APPLICATION-RECORD-ELEMENT">/AUTOSAR/DT/Rec/r</APPLICATION-RECORD-ELEMENT-REF>'
            "<COMPLEX-TYPE-MAPPING><CLIENT-SERVER-RECORD-TYPE-MAPPING/></COMPLEX-TYPE-MAPPING>"
            '<IMPLEMENTATION-RECORD-ELEMENT-REF DEST="IMPLEMENTATION-DATA-TYPE-ELEMENT">/AUTOSAR/DT/Impl/e</IMPLEMENTATION-RECORD-ELEMENT-REF>'
            '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
        )
        mapping = parser.readClientServerRecordElementMapping(_snip(inner, root_tag="CLIENT-SERVER-RECORD-ELEMENT-MAPPING"))
        assert mapping.getApplicationRecordElement().getDest() == "APPLICATION-RECORD-ELEMENT"
        assert type(mapping.getComplexTypeMapping()).__name__ == "ClientServerRecordTypeMapping"
        assert mapping.getImplementationRecordElement().getDest() == "IMPLEMENTATION-DATA-TYPE-ELEMENT"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_read_record_type_mapping_list(self, parser):
        inner = (
            '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/AUTOSAR/PortInterfaces/I/Op/arg</ARGUMENT-REF>'
            "<RECORD-ELEMENT-MAPPINGS><CLIENT-SERVER-RECORD-ELEMENT-MAPPING>"
            '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
            "</CLIENT-SERVER-RECORD-ELEMENT-MAPPING></RECORD-ELEMENT-MAPPINGS>"
        )
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerRecordTypeMapping

        mapping = ClientServerRecordTypeMapping()
        parser.readClientServerRecordTypeMapping(_snip(inner, root_tag="CLIENT-SERVER-RECORD-TYPE-MAPPING"), mapping)
        assert mapping.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert len(mapping.getRecordElementMappings()) == 1
        assert mapping.getRecordElementMappings()[0].getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_read_primitive_type_mapping_all_fields(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerPrimitiveTypeMapping

        inner = '<ARGUMENT-REF DEST="ARGUMENT-DATA-PROTOTYPE">/AUTOSAR/PortInterfaces/I/Op/arg</ARGUMENT-REF>' '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
        mapping = parser.readClientServerPrimitiveTypeMapping(_snip(inner, root_tag="CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING"))
        assert isinstance(mapping, ClientServerPrimitiveTypeMapping)
        assert mapping.getArgument().getDest() == "ARGUMENT-DATA-PROTOTYPE"
        assert mapping.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_read_primitive_type_mapping_empty(self, parser):
        mapping = parser.readClientServerPrimitiveTypeMapping(_snip("", root_tag="CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING"))
        assert mapping.getArgument() is None
        assert mapping.getSystemSignal() is None

    def test_empty_element_leaves_fields_unset(self, parser):
        mapping = parser.readClientServerArrayElementMapping(_snip("", root_tag="CLIENT-SERVER-ARRAY-ELEMENT-MAPPING"))
        assert mapping.getComplexTypeMapping() is None
        assert mapping.getIndexedArrayElement() is None
        assert mapping.getSystemSignal() is None
