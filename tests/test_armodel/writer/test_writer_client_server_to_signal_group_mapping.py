"""Writer round-trip tests for ClientServerToSignalGroupMapping (R4.1.3
Table 5.21, p.133; R23-11 XSD CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING).

9 elements emitted in XSD group order; validation ON for save/load.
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
from armodel.writer.arxml_writer import ARXMLWriter

NS = "http://autosar.org/schema/r4.0"
XSD_ORDER = [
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


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populate(mapping: ClientServerToSignalGroupMapping):
    app = ApplicationErrorMapping()
    app.setSystemSignal(_ref("SYSTEM-SIGNAL", "/A/Err"))
    mapping.setApplicationError(app)
    cid = ClientIdMapping()
    cid.setSystemSignal(_ref("SYSTEM-SIGNAL", "/A/Cid"))
    mapping.setClientID(cid)
    composite = ClientServerArrayTypeMapping()
    composite.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/A/arg"))
    mapping.addCompositeTypeMapping(composite)
    empty = EmptySignalMapping()
    empty.setSystemSignal(_ref("SYSTEM-SIGNAL", "/A/Empty"))
    mapping.setEmptySignal(empty)
    iref = OperationInSystemInstanceRef()
    iref.setBaseRef(_ref("OPERATION", "/A/Op"))
    mapping.setMappedOperationIRef(iref)
    primitive = ClientServerPrimitiveTypeMapping()
    primitive.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/A/arg2"))
    mapping.addPrimitiveTypeMapping(primitive)
    mapping.setRequestGroup(_ref("SYSTEM-SIGNAL-GROUP", "/A/Req"))
    mapping.setResponseGroup(_ref("SYSTEM-SIGNAL-GROUP", "/A/Resp"))
    seq = SequenceCounterMapping()
    seq.setSystemSignal(_ref("SYSTEM-SIGNAL", "/A/Seq"))
    mapping.setSequenceCounter(seq)


class TestWriteClientServerToSignalGroupMapping:
    def test_validation_is_on(self):
        assert ARXMLWriter().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_full_in_xsd_order(self):
        parent = ET.Element("PARENT")
        mapping = ClientServerToSignalGroupMapping()
        _populate(mapping)
        ARXMLWriter().writeClientServerToSignalGroupMapping(parent, mapping)
        element = parent.find("CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
        assert [child.tag for child in element] == XSD_ORDER

    def test_write_empty_omits_all_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriter().writeClientServerToSignalGroupMapping(parent, ClientServerToSignalGroupMapping())
        assert len(list(parent.find("CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING"))) == 0

    def test_round_trip_full(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        mapping = ClientServerToSignalGroupMapping()
        _populate(mapping)
        ARXMLWriter().writeClientServerToSignalGroupMapping(parent, mapping)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        result = ARXMLParser().readClientServerToSignalGroupMapping(reparsed.find("{%s}CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING" % NS))
        assert result.getApplicationError().getSystemSignal().getValue() == "/A/Err"
        assert result.getClientID().getSystemSignal().getValue() == "/A/Cid"
        assert result.getCompositeTypeMappings()[0].getArgument().getValue() == "/A/arg"
        assert result.getEmptySignal().getSystemSignal().getValue() == "/A/Empty"
        assert result.getMappedOperationIRef() is not None
        assert result.getPrimitiveTypeMappings()[0].getArgument().getValue() == "/A/arg2"
        assert result.getRequestGroup().getValue() == "/A/Req"
        assert result.getResponseGroup().getValue() == "/A/Resp"
        assert result.getSequenceCounter().getSystemSignal().getValue() == "/A/Seq"
