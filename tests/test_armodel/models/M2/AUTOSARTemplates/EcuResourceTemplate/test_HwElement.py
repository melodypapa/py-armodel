"""
Test cases for the HwElement module.
These tests ensure coverage for the HwElement class.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwDescriptionEntity, HwElement, HwElementConnector, HwPinGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement, PackageableElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import CollectableElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable


def test_initialization():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    assert hw_element.getHwElementConnections() == []
    assert hw_element.getHwPinGroups() == []
    assert hw_element.getNestedElementRefs() == []


def test_hw_element_heritage_diamond_matches_spec_base():
    """Table 2.4 Base is a diamond: HwDescriptionEntity (schema parent group) + ARElement."""
    assert HwElement.__bases__ == (HwDescriptionEntity, ARElement)
    mro = HwElement.__mro__
    assert mro[:6] == (HwElement, HwDescriptionEntity, ARElement, PackageableElement, CollectableElement, Identifiable)
    assert len(mro) == len(set(mro))

    element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    assert isinstance(element, HwDescriptionEntity)
    assert isinstance(element, ARElement)
    assert isinstance(element, Identifiable)
    assert isinstance(element, VariationPointCapable)
    element.addHwCategoryRef(RefType())
    assert len(element.getHwCategoryRefs()) == 1


def test_get_set_hw_element_connections():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    connector = HwElementConnector()
    assert hw_element.addHwElementConnection(connector) == hw_element
    assert hw_element.getHwElementConnections() == [connector]


def test_get_set_hw_element_connections_none_noop():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    hw_element.addHwElementConnection(None)
    assert hw_element.getHwElementConnections() == []


def test_create_hw_pin_group():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    pin_group = hw_element.createHwPinGroup("PG1")
    assert isinstance(pin_group, HwPinGroup)
    assert hw_element.getHwPinGroups() == [pin_group]


def test_create_hw_pin_group_duplicate_returns_existing():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    pin_group = hw_element.createHwPinGroup("PG1")
    same = hw_element.createHwPinGroup("PG1")
    assert same is pin_group
    assert len(hw_element.getHwPinGroups()) == 1


def test_get_set_nested_element_refs():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    ref = RefType()
    ref.setValue("/Elements/ElemA")
    assert hw_element.addNestedElementRef(ref) == hw_element
    assert hw_element.getNestedElementRefs() == [ref]


def test_get_set_nested_element_refs_none_noop():
    hw_element = HwElement(AUTOSAR.getInstance(), "TestHwElement")
    hw_element.addNestedElementRef(None)
    assert hw_element.getNestedElementRefs() == []


def test_hw_element_docstrings_verbatim_r26_11():
    """R26-11 Table 2.4 Notes + Tags/Stereotypes tails copied verbatim into class and accessor docstrings."""
    class_note = (
        "This represents the ability to describe Hardware Elements on an instance level. "
        "The particular types of hardware are distinguished by the category. "
        "This category determines the applicable attributes. "
        "The possible categories and attributes are defined in HwCategory. "
        "Tags: atp.recommendedPackage=HwElements"
    )
    assert HwElement.__doc__.strip() == class_note

    notes = [
        (
            HwElement.getHwElementConnections,
            HwElement.addHwElementConnection,
            "This represents one particular connection between two hardware elements. "
            "Stereotypes: atpVariation Tags: atp.Splitkey=hwElementConnection, "
            "hwElement Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=110",
        ),
        (
            HwElement.getHwPinGroups,
            HwElement.createHwPinGroup,
            "This aggregation is used to describe the connection facilities of a hardware element. "
            "Note that hardware element has no pins but only pingroups. "
            "Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroup, hwPinGroup.shortName, "
            "hw PinGroup.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=90",
        ),
        (
            HwElement.getNestedElementRefs,
            HwElement.addNestedElementRef,
            "This association is used to establish hierarchies of hw elements. "
            "Note that one particular HwElement can be target of this association only once. "
            "I.e. multiple instantiation of the same HwElement is not supported (at any hierarchy level). "
            "Stereotypes: atpVariation Tags: atp.Splitkey=nestedElement, nestedElement.hwElement, "
            "nestedElement.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=70",
        ),
    ]
    for getter, mutator, note in notes:
        assert getter.__doc__.strip().splitlines()[0] == note
        assert mutator.__doc__.strip().splitlines()[0] == note
