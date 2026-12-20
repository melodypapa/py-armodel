"""Writer tests for ClientServerToSignalGroupMapping and its legacy children (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Tables 5.21/5.23/5.25; R23-11 XSD, atp.Status="removed").

Elements are emitted in XSD group order. Validation is ON for both save and load.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ApplicationErrorMapping,
    ClientIdMapping,
    ClientServerArrayTypeMapping,
    ClientServerPrimitiveTypeMapping,
    ClientServerToSignalGroupMapping,
    EmptySignalMapping,
    SequenceCounterMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import OperationInSystemInstanceRef
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated() -> ClientServerToSignalGroupMapping:
    mapping = ClientServerToSignalGroupMapping()
    mapping.setApplicationError(ApplicationErrorMapping().setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/AppErr")))
    mapping.setClientID(ClientIdMapping().setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/ClientId")))
    mapping.addCompositeTypeMapping(ClientServerArrayTypeMapping())
    mapping.setEmptySignal(EmptySignalMapping().setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Empty")))
    op = OperationInSystemInstanceRef()
    op.setBaseRef(_ref("CLIENT-SERVER-OPERATION", "/AUTOSAR/PortInterfaces/I/Op"))
    mapping.setMappedOperationIRef(op)
    primitive = ClientServerPrimitiveTypeMapping()
    primitive.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
    mapping.addPrimitiveTypeMapping(primitive)
    mapping.setRequestGroupRef(_ref("SYSTEM-SIGNAL-GROUP", "/AUTOSAR/System/S/RequestGroup"))
    mapping.setResponseGroupRef(_ref("SYSTEM-SIGNAL-GROUP", "/AUTOSAR/System/S/ResponseGroup"))
    mapping.setSequenceCounter(SequenceCounterMapping().setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/SequenceCounter")))
    return mapping


class TestWriteClientServerToSignalGroupMapping:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_children(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeEmptySignalMapping(parent, "EMPTY-SIGNAL", EmptySignalMapping().setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Empty")))
        ARXMLWriterR4_0_3().writeSequenceCounterMapping(parent, "SEQUENCE-COUNTER", SequenceCounterMapping().setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/SequenceCounter")))
        assert [child.tag for child in parent] == ["EMPTY-SIGNAL", "SEQUENCE-COUNTER"]
        assert parent.find("EMPTY-SIGNAL/SYSTEM-SIGNAL-REF").attrib["DEST"] == "SYSTEM-SIGNAL"

    def test_write_parent_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerToSignalGroupMapping(parent, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING", _populated())
        element = parent.find("CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
        assert [child.tag for child in element] == [
            "APPLICATION-ERROR",
            "CLIENT-ID",
            "COMPOSITE-TYPE-MAPPINGS",
            "EMPTY-SIGNAL",
            "MAPPED-OPERATION-IREF",
            "PRIMITIVE-TYPE-MAPPINGS",
            "REQUEST-GROUP-REF",
            "RESPONSE-GROUP-REF",
            "SEQUENCE-COUNTER",
        ]

    def test_write_unset_fields_omit_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerToSignalGroupMapping(parent, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING", ClientServerToSignalGroupMapping())
        assert len(list(parent.find("CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING"))) == 0

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeClientServerToSignalGroupMapping(parent, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING", _populated())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        mapping = ARXMLParser().readClientServerToSignalGroupMapping(reparsed.find("{%s}CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING" % NS))
        assert mapping.getApplicationError().getSystemSignal().getValue() == "/AUTOSAR/System/S/AppErr"
        assert type(mapping.getCompositeTypeMappings()[0]).__name__ == "ClientServerArrayTypeMapping"
        assert mapping.getEmptySignal().getSystemSignal().getValue() == "/AUTOSAR/System/S/Empty"
        assert mapping.getMappedOperationIRef().getBaseRef().getValue() == "/AUTOSAR/PortInterfaces/I/Op"
        assert mapping.getPrimitiveTypeMappings()[0].getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert mapping.getRequestGroupRef().getValue() == "/AUTOSAR/System/S/RequestGroup"
        assert mapping.getResponseGroupRef().getValue() == "/AUTOSAR/System/S/ResponseGroup"
        assert mapping.getSequenceCounter().getSystemSignal().getValue() == "/AUTOSAR/System/S/SequenceCounter"
