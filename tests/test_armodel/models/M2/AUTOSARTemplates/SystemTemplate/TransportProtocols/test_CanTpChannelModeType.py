import typing
from inspect import cleandoc

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import CanTpChannelModeType


class TestCanTpChannelModeType:
    def test_docstring_is_spec_note_verbatim(self):
        # Table 6.200, p.389 — class Note verbatim from the markdown
        assert cleandoc(CanTpChannelModeType.__doc__) == "The CAN Transport Layer supports half and full duplex channel modes."

    def test_literal_members_and_xsd_facet_values(self):
        # Literal rows of Table 6.200; values = exact XSD enumeration facets (CAN-TP-CHANNEL-MODE-TYPE--SIMPLE)
        assert CanTpChannelModeType.ENUM_FULL_DUPLEX_MODE == "FULL-DUPLEX-MODE"
        assert CanTpChannelModeType.ENUM_HALF_DUPLEX_MODE == "HALF-DUPLEX-MODE"

    def test_member_count_matches_spec(self):
        # 2 Literal rows in Table 6.200
        members = [name for name in dir(CanTpChannelModeType) if name.startswith("ENUM_")]
        assert len(members) == 2

    def test_instantiable_and_value_round_trip(self):
        enum = CanTpChannelModeType()
        assert enum.getValue() == ""
        enum.setValue(CanTpChannelModeType.ENUM_HALF_DUPLEX_MODE)
        assert enum.getValue() == CanTpChannelModeType.ENUM_HALF_DUPLEX_MODE

    def test_xsd_facet_order(self):
        # __init__ passes the values in XSD facet order (restriction order of CAN-TP-CHANNEL-MODE-TYPE--SIMPLE)
        enum = CanTpChannelModeType()
        assert list(enum.getEnumValues()) == ["FULL-DUPLEX-MODE", "HALF-DUPLEX-MODE"]
        assert typing.get_type_hints(CanTpChannelModeType.__init__) is not None

    def test_removed_xsd_token_validates(self):
        # The release XSD is the validity authority: removed tokens in the schema must still validate (Rule 0011)
        assert CanTpChannelModeType().validateEnumValue("FULL-DUPLEX-MODE")
        assert CanTpChannelModeType().validateEnumValue("HALF-DUPLEX-MODE")
