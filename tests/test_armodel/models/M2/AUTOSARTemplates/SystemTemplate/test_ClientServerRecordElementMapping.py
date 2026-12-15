"""Model tests for ClientServerRecordElementMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.32, p.139; R23-11 XSD CLIENT-SERVER-RECORD-ELEMENT-MAPPING, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerRecordElementMapping, ClientServerRecordTypeMapping


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestClientServerRecordElementMapping:
    def test_initialization(self):
        mapping = ClientServerRecordElementMapping()
        assert mapping.getApplicationRecordElement() is None
        assert mapping.getComplexTypeMapping() is None
        assert mapping.getImplementationRecordElement() is None
        assert mapping.getSystemSignal() is None

    def test_get_set_members(self):
        mapping = ClientServerRecordElementMapping()
        complex_mapping = ClientServerRecordTypeMapping()
        application_ref = _ref("APPLICATION-RECORD-ELEMENT", "/AUTOSAR/DT/Record/r")
        implementation_ref = _ref("IMPLEMENTATION-DATA-TYPE-ELEMENT", "/AUTOSAR/DT/Impl/e")
        signal_ref = _ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig")
        assert mapping.setApplicationRecordElement(application_ref) is mapping
        assert mapping.setComplexTypeMapping(complex_mapping) is mapping
        assert mapping.setImplementationRecordElement(implementation_ref) is mapping
        assert mapping.setSystemSignal(signal_ref) is mapping
        assert mapping.getApplicationRecordElement() is application_ref
        assert mapping.getComplexTypeMapping() is complex_mapping
        assert mapping.getImplementationRecordElement() is implementation_ref
        assert mapping.getSystemSignal() is signal_ref
        mapping.setApplicationRecordElement(None)
        mapping.setComplexTypeMapping(None)
        mapping.setImplementationRecordElement(None)
        mapping.setSystemSignal(None)
        assert mapping.getApplicationRecordElement() is application_ref
        assert mapping.getComplexTypeMapping() is complex_mapping
        assert mapping.getImplementationRecordElement() is implementation_ref
        assert mapping.getSystemSignal() is signal_ref
