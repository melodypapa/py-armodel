from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwDescriptionEntity, HwPinGroup, HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, MultilanguageReferrable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable


class TestHwPinGroup:
    def test_initialization(self):
        """Test HwPinGroup initialization"""
        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        assert group.getShortName() == "TestGroup"
        assert group.getHwPinGroupContent() is None

    def test_set_get_hw_pin_group_content(self):
        """Test setHwPinGroupContent / getHwPinGroupContent round-trip"""
        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        content = HwPinGroupContent()
        result = group.setHwPinGroupContent(content)
        assert result is group
        assert group.getHwPinGroupContent() is content

    def test_set_hw_pin_group_content_none_noop(self):
        """Test setHwPinGroupContent with None is a no-op"""
        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        content = HwPinGroupContent()
        group.setHwPinGroupContent(content)
        result = group.setHwPinGroupContent(None)
        assert result is group
        assert group.getHwPinGroupContent() is content

    def test_method_chaining(self):
        """Test method chaining for setHwPinGroupContent"""
        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        content = HwPinGroupContent()
        result = group.setHwPinGroupContent(content)
        assert result is group
        assert group.getHwPinGroupContent() is content

    def test_content_with_pin(self):
        """Test a HwPinGroupContent carrying a nested HwPin"""
        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        content = HwPinGroupContent()
        pin = content.createHwPin("P1")
        group.setHwPinGroupContent(content)
        assert group.getHwPinGroupContent().getHwPin() is pin
        assert pin.getShortName() == "P1"

    def test_inherited_hw_description_entity_methods(self):
        """Test inherited HwDescriptionEntity methods"""
        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        ref = RefType()
        result = group.addHwCategoryRef(ref)
        assert result is group
        assert group.getHwCategoryRefs() == [ref]

    def test_heritage_diamond_matches_spec_base(self):
        """Table 2.5 Base is a diamond: HwDescriptionEntity (schema parent group) + Identifiable."""
        assert HwPinGroup.__bases__ == (HwDescriptionEntity, Identifiable, VariationPointCapable)

    def test_docstrings_are_r26_11_spec_notes_verbatim(self):
        """R26-11 Table 2.5 Note + Tags tail copied verbatim to class and member accessors."""
        note = "This meta-class represents the ability to describe groups of pins which are used to connect hardware elements. This group acts as a bundle of pins. Thereby they allow to describe high level connections. Pin groups can even be nested."
        member_note = "This aggregation describes the contained pins/pin groups. Tags: atp.Splitkey=hwPinGroupContent"
        assert HwPinGroup.__doc__.strip() == note
        assert HwPinGroup.getHwPinGroupContent.__doc__.strip() == member_note
        assert HwPinGroup.setHwPinGroupContent.__doc__.strip().startswith(member_note + "\n")
        mro = HwPinGroup.__mro__
        assert mro[:6] == (HwPinGroup, HwDescriptionEntity, Identifiable, MultilanguageReferrable, Referrable, ARObject)
        assert len(mro) == len(set(mro))

        group = HwPinGroup(AUTOSAR.getInstance(), "TestGroup")
        assert isinstance(group, HwDescriptionEntity)
        assert isinstance(group, Identifiable)
        assert isinstance(group, VariationPointCapable)
        group.addHwCategoryRef(RefType())
        assert len(group.getHwCategoryRefs()) == 1
        assert group.getShortName() == "TestGroup"
