"""Model tests for ClientServerToSignalGroupMapping (legacy; R4.1.3
AUTOSAR_TPS_SystemTemplate.pdf Table 5.21, p.133; R23-11 XSD
CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING, atp.Status="removed").
"""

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

NOTE = (
    "This mapping is deprecated and will be removed in future. It is replaced by the ClientServerToSignalMapping. "
    "Old description: Mapping of client server operation arguments to signals of a signal group. "
    'Arguments with a primitive datatype will be mapped via the "ClientServerPrimitiveTypeMapping" element. '
    'Arguments with composite datatypes will be mapped via the "CompositeTypeMapping" element. '
    "Tags: atp.Status=obsolete"
)


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("SYSTEM-SIGNAL-GROUP")
    ref.setValue(value)
    return ref


class TestClientServerToSignalGroupMapping:
    def test_initialization(self):
        m = ClientServerToSignalGroupMapping()
        assert m.getApplicationError() is None
        assert m.getClientID() is None
        assert m.getCompositeTypeMappings() == []
        assert m.getEmptySignal() is None
        assert m.getMappedOperationIRef() is None
        assert m.getPrimitiveTypeMappings() == []
        assert m.getRequestGroup() is None
        assert m.getResponseGroup() is None
        assert m.getSequenceCounter() is None

    def test_verbatim_class_docstring(self):
        assert ClientServerToSignalGroupMapping.__doc__.strip() == NOTE

    def test_get_set_single_members(self):
        m = ClientServerToSignalGroupMapping()
        app = ApplicationErrorMapping()
        cid = ClientIdMapping()
        empty = EmptySignalMapping()
        seq = SequenceCounterMapping()
        iref = OperationInSystemInstanceRef()
        req = _ref("/AUTOSAR/System/S/ReqGroup")
        resp = _ref("/AUTOSAR/System/S/RespGroup")
        assert m.setApplicationError(app) is m
        assert m.setClientID(cid) is m
        assert m.setEmptySignal(empty) is m
        assert m.setMappedOperationIRef(iref) is m
        assert m.setRequestGroup(req) is m
        assert m.setResponseGroup(resp) is m
        assert m.setSequenceCounter(seq) is m
        assert m.getApplicationError() is app
        assert m.getClientID() is cid
        assert m.getEmptySignal() is empty
        assert m.getMappedOperationIRef() is iref
        assert m.getRequestGroup() is req
        assert m.getResponseGroup() is resp
        assert m.getSequenceCounter() is seq
        m.setApplicationError(None)
        m.setClientID(None)
        m.setEmptySignal(None)
        m.setMappedOperationIRef(None)
        m.setRequestGroup(None)
        m.setResponseGroup(None)
        m.setSequenceCounter(None)
        assert m.getApplicationError() is app
        assert m.getClientID() is cid
        assert m.getEmptySignal() is empty
        assert m.getMappedOperationIRef() is iref
        assert m.getRequestGroup() is req
        assert m.getResponseGroup() is resp
        assert m.getSequenceCounter() is seq

    def test_add_get_list_members(self):
        m = ClientServerToSignalGroupMapping()
        composite = ClientServerArrayTypeMapping()
        primitive = ClientServerPrimitiveTypeMapping()
        assert m.addCompositeTypeMapping(composite) is m
        assert m.addPrimitiveTypeMapping(primitive) is m
        assert m.getCompositeTypeMappings() == [composite]
        assert m.getPrimitiveTypeMappings() == [primitive]
        m.addCompositeTypeMapping(None)
        m.addPrimitiveTypeMapping(None)
        assert m.getCompositeTypeMappings() == [composite]
        assert m.getPrimitiveTypeMappings() == [primitive]
