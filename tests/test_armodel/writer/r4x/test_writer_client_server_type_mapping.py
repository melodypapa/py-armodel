"""Writer tests for the legacy ClientServer*TypeMapping family (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Tables 5.27-5.32; R23-11 XSD CLIENT-SERVER-*, atp.Status="removed").

Elements are emitted in XSD group order. Validation is ON for both save and load.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer, RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ClientServerArrayElementMapping,
    ClientServerArrayTypeMapping,
    ClientServerCompositeTypeMapping,
    ClientServerPrimitiveTypeMapping,
    ClientServerRecordElementMapping,
    ClientServerRecordTypeMapping,
    IndexedArrayElement,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated_array_element() -> ClientServerArrayElementMapping:
    nested = ClientServerArrayElementMapping()
    nested.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Nested"))
    array_type = ClientServerArrayTypeMapping()
    array_type.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
    array_type.addArrayElementMapping(nested)
    indexed = IndexedArrayElement()
    index = Integer()
    index.setValue("2")
    indexed.setIndex(index)
    mapping = ClientServerArrayElementMapping()
    mapping.setComplexTypeMapping(array_type)
    mapping.setIndexedArrayElement(indexed)
    mapping.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig"))
    return mapping


class TestWriteClientServerTypeMappings:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_argument_in_xsd_order(self):
        parent = ET.Element("PARENT")
        mapping = ClientServerArrayTypeMapping()
        mapping.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
        ARXMLWriterR4_0_3().writeClientServerArrayTypeMapping(parent, "CLIENT-SERVER-ARRAY-TYPE-MAPPING", mapping)
        element = parent.find("CLIENT-SERVER-ARRAY-TYPE-MAPPING")
        assert [child.tag for child in element] == ["ARGUMENT-REF"]
        assert element.find("ARGUMENT-REF").attrib["DEST"] == "ARGUMENT-DATA-PROTOTYPE"

    def test_write_array_element_mapping_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerArrayElementMapping(parent, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING", _populated_array_element())
        element = parent.find("CLIENT-SERVER-ARRAY-ELEMENT-MAPPING")
        assert [child.tag for child in element] == ["COMPLEX-TYPE-MAPPING", "INDEXED-ARRAY-ELEMENT", "SYSTEM-SIGNAL-REF"]
        wrapper = element.find("COMPLEX-TYPE-MAPPING")
        assert [child.tag for child in wrapper] == ["CLIENT-SERVER-ARRAY-TYPE-MAPPING"]

    def test_write_unset_fields_omit_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerArrayElementMapping(parent, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING", ClientServerArrayElementMapping())
        assert len(list(parent.find("CLIENT-SERVER-ARRAY-ELEMENT-MAPPING"))) == 0

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeClientServerArrayElementMapping(parent, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING", _populated_array_element())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        mapping = ARXMLParser().readClientServerArrayElementMapping(reparsed.find("{%s}CLIENT-SERVER-ARRAY-ELEMENT-MAPPING" % NS))
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"
        assert mapping.getIndexedArrayElement().getIndex().getValue() == 2
        assert type(mapping.getComplexTypeMapping()).__name__ == "ClientServerArrayTypeMapping"
        assert mapping.getComplexTypeMapping().getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert mapping.getComplexTypeMapping().getArrayElementMappings()[0].getSystemSignal().getValue() == "/AUTOSAR/System/S/Nested"

    def test_write_record_element_and_type_mappings_roundtrip(self):
        record = ClientServerRecordElementMapping()
        record.setApplicationRecordElement(_ref("APPLICATION-RECORD-ELEMENT", "/AUTOSAR/DT/Rec/r"))
        record.setImplementationRecordElement(_ref("IMPLEMENTATION-DATA-TYPE-ELEMENT", "/AUTOSAR/DT/Impl/e"))
        record.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig"))
        record_type = ClientServerRecordTypeMapping()
        record_type.addRecordElementMapping(record)
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeClientServerRecordTypeMapping(parent, "CLIENT-SERVER-RECORD-TYPE-MAPPING", record_type)
        element = parent.find("CLIENT-SERVER-RECORD-TYPE-MAPPING")
        assert [child.tag for child in element] == ["RECORD-ELEMENT-MAPPINGS"]
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        result = ClientServerRecordTypeMapping()
        ARXMLParser().readClientServerRecordTypeMapping(reparsed.find("{%s}CLIENT-SERVER-RECORD-TYPE-MAPPING" % NS), result)
        assert len(result.getRecordElementMappings()) == 1
        restored = result.getRecordElementMappings()[0]
        assert restored.getApplicationRecordElement().getValue() == "/AUTOSAR/DT/Rec/r"
        assert restored.getImplementationRecordElement().getValue() == "/AUTOSAR/DT/Impl/e"
        assert restored.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_r23_11_writer_omits_removed_complex_type_mapping(self):
        from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11

        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR23_11().writeClientServerArrayElementMapping(parent, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING", _populated_array_element())
        element = parent.find("CLIENT-SERVER-ARRAY-ELEMENT-MAPPING")
        assert [child.tag for child in element] == ["INDEXED-ARRAY-ELEMENT", "SYSTEM-SIGNAL-REF"]

    def test_write_primitive_type_mapping_in_xsd_order(self):
        parent = ET.Element("PARENT")
        mapping = ClientServerPrimitiveTypeMapping()
        mapping.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
        mapping.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig"))
        ARXMLWriterR4_0_3().writeClientServerPrimitiveTypeMapping(parent, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", mapping)
        element = parent.find("CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING")
        assert [child.tag for child in element] == ["ARGUMENT-REF", "SYSTEM-SIGNAL-REF"]
        assert element.find("ARGUMENT-REF").attrib["DEST"] == "ARGUMENT-DATA-PROTOTYPE"
        assert element.find("SYSTEM-SIGNAL-REF").attrib["DEST"] == "SYSTEM-SIGNAL"
        assert element.find("SYSTEM-SIGNAL-REF").text == "/AUTOSAR/System/S/Sig"

    def test_write_primitive_type_mapping_unset_fields_omit_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerPrimitiveTypeMapping(parent, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", ClientServerPrimitiveTypeMapping())
        assert len(list(parent.find("CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING"))) == 0

    def test_write_primitive_type_mapping_then_read_preserves_fields(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        mapping = ClientServerPrimitiveTypeMapping()
        mapping.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
        mapping.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig"))
        ARXMLWriterR4_0_3().writeClientServerPrimitiveTypeMapping(parent, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", mapping)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        result = ARXMLParser().readClientServerPrimitiveTypeMapping(reparsed.find("{%s}CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING" % NS))
        assert result.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert result.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_abstract_composite_helper_writes_argument(self):
        parent = ET.Element("PARENT")
        mapping = ClientServerArrayTypeMapping()
        mapping.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
        ARXMLWriterR4_0_3().writeClientServerCompositeTypeMapping(parent, mapping)
        assert parent.find("ARGUMENT-REF") is not None
        assert isinstance(mapping, ClientServerCompositeTypeMapping)
