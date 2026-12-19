"""Model tests for SoAdConnectorType (legacy enum; R4.0.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.88, p.199; R23-11 XSD SO-AD-CONNECTOR-TYPE, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetCommunication import SoAdConnectorType


class TestSoAdConnectorType:
    def test_members_are_xsd_wire_tokens(self):
        assert SoAdConnectorType.DO_IP == "DO-IP"
        assert SoAdConnectorType.PDU_R == "PDU-R"
        assert SoAdConnectorType.UDP_NM == "UDP-NM"
        assert SoAdConnectorType.XCP == "XCP"

    def test_literal_order(self):
        enum = SoAdConnectorType()
        assert enum.getEnumValues() == [
            SoAdConnectorType.DO_IP,
            SoAdConnectorType.PDU_R,
            SoAdConnectorType.UDP_NM,
            SoAdConnectorType.XCP,
        ]

    def test_instantiation_and_set_value(self):
        enum = SoAdConnectorType()
        assert enum.setValue(SoAdConnectorType.DO_IP) is enum
        assert enum.getValue() == "DO-IP"
        enum.setValue(SoAdConnectorType.XCP)
        assert enum.getValue() == "XCP"

    def test_docstring_is_spec_note_verbatim(self):
        note = "Availability of protocol plug-ins. Entries in the Socket and PDU Routing Tables."
        assert SoAdConnectorType.__doc__.strip() == note
