"""Model tests for SwcToEcuMappingConstraintType (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.8, p.108; R23-11 XSD SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE, atp.Status="removed")."""

import typing
from inspect import cleandoc

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import SwcToEcuMappingConstraintType


class TestSwcToEcuMappingConstraintType:
    def test_docstring_is_spec_note_verbatim(self):
        assert cleandoc(SwcToEcuMappingConstraintType.__doc__) == "There are two different SwcToEcuMapping constraints: dedicated mapping and exclusive mapping."

    def test_literal_members_and_xsd_facet_values(self):
        assert SwcToEcuMappingConstraintType.ENUM_DEDICATED == "DEDICATED"
        assert SwcToEcuMappingConstraintType.ENUM_EXCLUSIVE == "EXCLUSIVE"

    def test_member_count_matches_spec(self):
        members = [name for name in dir(SwcToEcuMappingConstraintType) if name.startswith("ENUM_")]
        assert len(members) == 2

    def test_instantiable_and_value_round_trip(self):
        enum = SwcToEcuMappingConstraintType()
        assert enum.getValue() == ""
        enum.setValue(SwcToEcuMappingConstraintType.ENUM_EXCLUSIVE)
        assert enum.getValue() == SwcToEcuMappingConstraintType.ENUM_EXCLUSIVE

    def test_xsd_facet_order(self):
        enum = SwcToEcuMappingConstraintType()
        assert list(enum.getEnumValues()) == ["DEDICATED", "EXCLUSIVE"]
        assert typing.get_type_hints(SwcToEcuMappingConstraintType.__init__) is not None

    def test_removed_xsd_token_validates(self):
        assert SwcToEcuMappingConstraintType().validateEnumValue("DEDICATED")
        assert SwcToEcuMappingConstraintType().validateEnumValue("EXCLUSIVE")
