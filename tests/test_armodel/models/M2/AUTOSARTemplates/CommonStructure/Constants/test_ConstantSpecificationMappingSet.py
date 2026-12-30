"""
This module contains tests for the ConstantSpecificationMappingSet class in the
AUTOSAR CommonStructure.Constants module.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import (
    ConstantSpecificationMapping,
    ConstantSpecificationMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement


class TestConstantSpecificationMappingSet:
    """
    Test class for ConstantSpecificationMappingSet functionality.
    """

    def test_inheritance(self):
        obj = ConstantSpecificationMappingSet(AUTOSAR.getInstance(), "ConstantSpecificationMappingSet")
        assert isinstance(obj, ARElement)

    def test_initialization(self):
        obj = ConstantSpecificationMappingSet(AUTOSAR.getInstance(), "ConstantSpecificationMappingSet")
        assert isinstance(obj, ConstantSpecificationMappingSet)
        assert obj.getMappings() == []

    def test_add_and_get_mapping(self):
        obj = ConstantSpecificationMappingSet(AUTOSAR.getInstance(), "ConstantSpecificationMappingSet")
        mapping = ConstantSpecificationMapping()
        obj.addMapping(mapping)
        assert obj.getMappings() == [mapping]
        assert isinstance(obj.getMappings()[0], ConstantSpecificationMapping)

    def test_add_mapping_none_is_noop(self):
        obj = ConstantSpecificationMappingSet(AUTOSAR.getInstance(), "ConstantSpecificationMappingSet")
        obj.addMapping(None)
        assert obj.getMappings() == []

    def test_add_mapping_chaining(self):
        obj = ConstantSpecificationMappingSet(AUTOSAR.getInstance(), "ConstantSpecificationMappingSet")
        returned = obj.addMapping(ConstantSpecificationMapping())
        assert returned is obj

    def test_docstrings_verbatim_r26_11(self):
        """R26-11 Table 5.120 Notes + Tags tails copied verbatim into class and accessor docstrings."""
        class_note = (
            "This meta-class represents the ability to map two ConstantSpecifications to each others. "
            "One Constant Specification is supposed to be described in the application domain and the other "
            "should be described in the implementation domain. "
            "Tags: atp.recommendedPackage=ConstantSpecificationMappingSets"
        )
        assert ConstantSpecificationMappingSet.__doc__.strip() == class_note

        note = "ConstantSpecificationMappings owned by the Constant SpecificationMappingSet. Tags: atp.Splitkey=mapping"
        assert ConstantSpecificationMappingSet.getMappings.__doc__.strip().splitlines()[0] == note
        assert ConstantSpecificationMappingSet.addMapping.__doc__.strip().splitlines()[0] == note
