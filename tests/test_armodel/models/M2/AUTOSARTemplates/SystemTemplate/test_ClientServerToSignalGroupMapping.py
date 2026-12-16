"""Model tests for ClientServerToSignalGroupMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.21, p.133; R23-11 XSD CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ApplicationErrorMapping,
    ClientIdMapping,
    ClientServerArrayTypeMapping,
    ClientServerPrimitiveTypeMapping,
    ClientServerToSignalGroupMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import OperationInSystemInstanceRef


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestClientServerToSignalGroupMapping:
    def test_initialization(self):
        mapping = ClientServerToSignalGroupMapping()
        assert mapping.getApplicationError() is None
        assert mapping.getClientID() is None
        assert mapping.getCompositeTypeMappings() == []
        assert mapping.getEmptySignal() is None
        assert mapping.getMappedOperationIRef() is None
        assert mapping.getPrimitiveTypeMappings() == []
        assert mapping.getRequestGroupRef() is None
        assert mapping.getResponseGroupRef() is None
        assert mapping.getSequenceCounter() is None

    def test_get_set_members(self):
        mapping = ClientServerToSignalGroupMapping()
        application_error = ApplicationErrorMapping()
        client_id = ClientIdMapping()
        operation_iref = OperationInSystemInstanceRef()
        request_group = _ref("SYSTEM-SIGNAL-GROUP", "/AUTOSAR/System/S/RequestGroup")
        response_group = _ref("SYSTEM-SIGNAL-GROUP", "/AUTOSAR/System/S/ResponseGroup")

        assert mapping.setApplicationError(application_error) is mapping
        assert mapping.getApplicationError() is application_error
        assert mapping.setClientID(client_id) is mapping
        assert mapping.getClientID() is client_id
        # Rule 0001.10 placeholders stay unpopulated until their own classes are synced.
        assert mapping.setEmptySignal(None) is mapping
        assert mapping.getEmptySignal() is None
        assert mapping.setMappedOperationIRef(operation_iref) is mapping
        assert mapping.getMappedOperationIRef() is operation_iref
        assert mapping.setRequestGroupRef(request_group) is mapping
        assert mapping.getRequestGroupRef() is request_group
        assert mapping.setResponseGroupRef(response_group) is mapping
        assert mapping.getResponseGroupRef() is response_group
        assert mapping.setSequenceCounter(None) is mapping
        assert mapping.getSequenceCounter() is None

        mapping.setApplicationError(None)
        mapping.setClientID(None)
        mapping.setEmptySignal(None)
        mapping.setMappedOperationIRef(None)
        mapping.setRequestGroupRef(None)
        mapping.setResponseGroupRef(None)
        mapping.setSequenceCounter(None)
        assert mapping.getApplicationError() is application_error
        assert mapping.getClientID() is client_id
        assert mapping.getEmptySignal() is None
        assert mapping.getMappedOperationIRef() is operation_iref
        assert mapping.getRequestGroupRef() is request_group
        assert mapping.getResponseGroupRef() is response_group
        assert mapping.getSequenceCounter() is None

    def test_list_members(self):
        mapping = ClientServerToSignalGroupMapping()
        composite = ClientServerArrayTypeMapping()
        primitive = ClientServerPrimitiveTypeMapping()
        assert mapping.addCompositeTypeMapping(composite) is mapping
        assert mapping.getCompositeTypeMappings() == [composite]
        assert mapping.addPrimitiveTypeMapping(primitive) is mapping
        assert mapping.getPrimitiveTypeMappings() == [primitive]
        mapping.addCompositeTypeMapping(None)
        mapping.addPrimitiveTypeMapping(None)
        assert mapping.getCompositeTypeMappings() == [composite]
        assert mapping.getPrimitiveTypeMappings() == [primitive]
