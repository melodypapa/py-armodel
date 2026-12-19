"""Model tests for SoAdProtocolType (legacy enum; R4.0.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.87, p.198; R23-11 XSD SO-AD-PROTOCOL-TYPE, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetCommunication import SoAdProtocolType


class TestSoAdProtocolType:
    def test_members_are_xsd_wire_tokens(self):
        assert SoAdProtocolType.TCP == "TCP"
        assert SoAdProtocolType.UDP == "UDP"

    def test_literal_order(self):
        enum = SoAdProtocolType()
        assert enum.getEnumValues() == [
            SoAdProtocolType.TCP,
            SoAdProtocolType.UDP,
        ]

    def test_instantiation_and_set_value(self):
        enum = SoAdProtocolType()
        assert enum.setValue(SoAdProtocolType.TCP) is enum
        assert enum.getValue() == "TCP"
        enum.setValue(SoAdProtocolType.UDP)
        assert enum.getValue() == "UDP"

    def test_docstring_is_spec_note_verbatim(self):
        note = "Transport Protocols above IP ."
        assert SoAdProtocolType.__doc__.strip() == note
