"""Model tests for SOMEIPTransformerSessionHandlingEnum (legacy; R22-11 AUTOSAR_TPS_SystemTemplate.pdf Table 7.14, p.633; R23-11 XSD SOMEIP-TRANSFORMER-SESSION-HANDLING-ENUM, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import SOMEIPTransformerSessionHandlingEnum


class TestSOMEIPTransformerSessionHandlingEnum:
    def test_members_are_xsd_wire_tokens(self):
        assert SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_ACTIVE == "SESSION-HANDLING-ACTIVE"
        assert SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_INACTIVE == "SESSION-HANDLING-INACTIVE"

    def test_literal_order(self):
        enum = SOMEIPTransformerSessionHandlingEnum()
        assert enum.getEnumValues() == [
            SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_ACTIVE,
            SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_INACTIVE,
        ]

    def test_instantiation_and_set_value(self):
        enum = SOMEIPTransformerSessionHandlingEnum()
        assert enum.setValue(SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_ACTIVE) is enum
        assert enum.getValue() == "SESSION-HANDLING-ACTIVE"
        enum.setValue(SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_INACTIVE)
        assert enum.getValue() == "SESSION-HANDLING-INACTIVE"

    def test_docstring_is_spec_note_verbatim(self):
        note = "Enables or disable session handling for SOME/IP transformer"
        assert SOMEIPTransformerSessionHandlingEnum.__doc__.strip() == note
