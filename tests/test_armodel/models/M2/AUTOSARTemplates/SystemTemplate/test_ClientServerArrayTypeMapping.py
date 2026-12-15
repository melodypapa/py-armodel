"""Model tests for ClientServerArrayTypeMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.28, p.137; R23-11 XSD CLIENT-SERVER-ARRAY-TYPE-MAPPING, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerArrayElementMapping, ClientServerArrayTypeMapping


class TestClientServerArrayTypeMapping:
    def test_initialization(self):
        mapping = ClientServerArrayTypeMapping()
        assert mapping.getArrayElementMappings() == []
        assert mapping.getArgument() is None

    def test_add_get_array_element_mappings(self):
        mapping = ClientServerArrayTypeMapping()
        item = ClientServerArrayElementMapping()
        assert mapping.addArrayElementMapping(item) is mapping
        assert mapping.getArrayElementMappings() == [item]
        mapping.addArrayElementMapping(None)
        assert mapping.getArrayElementMappings() == [item]
