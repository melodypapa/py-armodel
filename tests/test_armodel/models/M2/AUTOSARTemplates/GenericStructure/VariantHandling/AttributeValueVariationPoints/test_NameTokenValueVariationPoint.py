"""Model tests for NameTokenValueVariationPoint (legacy; R19-11 AUTOSAR_TPS_GenericStructureTemplate.pdf Table 7.22, p.232 (external PDF-only corpus; removed in R23-11)).

The XSD complexType (AUTOSAR_00052.xsd, l.84049) is the atpMixedString family's
recursive choice ending at NAME-TOKEN-VALUE-VARIATION-POINT, so the most-derived
modeled base is AttributeValueVariationPoint. The class has no own members; it is
consumed by DiagnosticIumprGroup.groupIdentifier (XSD l.38735, atp.Status="removed").
"""

import inspect

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import DiagnosticIumprGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import AtpMixedString
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling.AttributeValueVariationPoints import AttributeValueVariationPoint, BooleanValueVariationPoint, NameTokenValueVariationPoint

CLASS_NOTE = "This class represents the ability to express a formula for a name token."
GROUP_IDENTIFIER_NOTE = "This attribute shall be taken to define an identifier for the IUMPR group."


class TestNameTokenValueVariationPoint:
    def test_inheritance(self):
        assert issubclass(NameTokenValueVariationPoint, AttributeValueVariationPoint)
        assert issubclass(NameTokenValueVariationPoint, ARObject)
        assert issubclass(NameTokenValueVariationPoint, AtpMixedString)

    def test_class_docstring_note(self):
        assert inspect.cleandoc(NameTokenValueVariationPoint.__doc__) == CLASS_NOTE

    def test_instantiable_and_inherited_members(self):
        obj = NameTokenValueVariationPoint()
        assert obj.getBindingTime() is None
        assert obj.getBlueprintValue() is None
        assert obj.getSd() is None
        assert obj.getShortLabel() is None
        assert obj.getMixedString() is None

    def test_no_own_members(self):
        obj = NameTokenValueVariationPoint()
        own = set(vars(obj)) - set(vars(BooleanValueVariationPoint()))
        assert own == set()


class TestDiagnosticIumprGroupCombineMember:
    def test_group_identifier_default_and_round_trip(self):
        group = DiagnosticIumprGroup(AUTOSAR.getInstance(), "IUM1")
        assert group.getGroupIdentifier() is None

        value = NameTokenValueVariationPoint()
        assert group.setGroupIdentifier(value) is group
        assert group.getGroupIdentifier() is value

        group.setGroupIdentifier(None)
        assert group.getGroupIdentifier() is value

    def test_group_identifier_docstring(self):
        assert inspect.cleandoc(DiagnosticIumprGroup.getGroupIdentifier.__doc__) == GROUP_IDENTIFIER_NOTE
        assert inspect.cleandoc(DiagnosticIumprGroup.setGroupIdentifier.__doc__).split("\n")[0] == GROUP_IDENTIFIER_NOTE
