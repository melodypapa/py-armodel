"""Model tests for ClientServerRecordTypeMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.30, p.138; R23-11 XSD CLIENT-SERVER-RECORD-TYPE-MAPPING, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerRecordElementMapping, ClientServerRecordTypeMapping


class TestClientServerRecordTypeMapping:
    def test_initialization(self):
        mapping = ClientServerRecordTypeMapping()
        assert mapping.getRecordElementMappings() == []
        assert mapping.getArgument() is None

    def test_add_get_record_element_mappings(self):
        mapping = ClientServerRecordTypeMapping()
        item = ClientServerRecordElementMapping()
        assert mapping.addRecordElementMapping(item) is mapping
        assert mapping.getRecordElementMappings() == [item]
        mapping.addRecordElementMapping(None)
        assert mapping.getRecordElementMappings() == [item]
