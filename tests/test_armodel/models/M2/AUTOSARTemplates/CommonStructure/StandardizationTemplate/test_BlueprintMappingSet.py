"""
This module contains tests for the BlueprintMappingSet class in the
AUTOSAR CommonStructure.StandardizationTemplate.BlueprintMapping module.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintMapping import (
    BlueprintMapping,
    BlueprintMappingSet,
)


class TestBlueprintMappingSet:
    """
    Test class for BlueprintMappingSet functionality.
    """

    def test_initialization(self):
        obj = BlueprintMappingSet(AUTOSAR.getInstance(), "BlueprintMappingSet")
        assert isinstance(obj, BlueprintMappingSet)
        assert obj.getBlueprintMaps() == []

    def test_add_and_get_blueprint_map(self):
        obj = BlueprintMappingSet(AUTOSAR.getInstance(), "BlueprintMappingSet")
        mapping = BlueprintMapping()
        obj.addBlueprintMap(mapping)
        assert obj.getBlueprintMaps() == [mapping]
        assert isinstance(obj.getBlueprintMaps()[0], AtpBlueprintMapping)

    def test_add_blueprint_map_none_is_noop(self):
        obj = BlueprintMappingSet(AUTOSAR.getInstance(), "BlueprintMappingSet")
        obj.addBlueprintMap(None)
        assert obj.getBlueprintMaps() == []

    def test_add_blueprint_map_chaining(self):
        obj = BlueprintMappingSet(AUTOSAR.getInstance(), "BlueprintMappingSet")
        returned = obj.addBlueprintMap(BlueprintMapping())
        assert returned is obj

    def test_blueprint_mapping_is_concrete(self):
        mapping = BlueprintMapping()
        assert isinstance(mapping, AtpBlueprintMapping)

    def test_docstrings_verbatim_from_r26_11_table_3_1(self):
        class_note = (
            'This represents a container of mappings between "actual" model elements and the ' '"blueprint" that has been taken for their creation. Tags: atp.recommendedPackage=BlueprintMappingSets'
        )
        member_note = (
            "This represents a particular blueprint map in the set. "
            "Tags: atp.Splitkey=blueprintMap, blueprintMap.blueprint, blueprintMap.derivedObject, "
            "blueprintMap.portInterfaceBlueprint, blueprintMap.portPrototypeBlueprint, "
            "blueprintMap.derivedPortInterface, blueprintMap.derivedPortPrototype"
        )
        assert BlueprintMappingSet.__doc__.strip() == class_note
        assert BlueprintMappingSet.__init__.__doc__ is None
        assert BlueprintMappingSet.getBlueprintMaps.__doc__.strip() == member_note
        assert BlueprintMappingSet.addBlueprintMap.__doc__.strip().startswith(member_note)
        assert "A None value is a no-op" in BlueprintMappingSet.addBlueprintMap.__doc__
