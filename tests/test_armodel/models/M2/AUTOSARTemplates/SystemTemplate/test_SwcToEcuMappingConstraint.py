"""Model tests for SwcToEcuMappingConstraint (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf Table 5.8, p.126; R23-11 XSD SWC-TO-ECU-MAPPING-CONSTRAINT, atp.Status="removed")."""

import inspect
import typing

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import ComponentInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import MappingConstraint, SwcToEcuMappingConstraint, SwcToEcuMappingConstraintType
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("ECU-INSTANCE")
    ref.setValue(value)
    return ref


CLASS_NOTE = (
    "The System Constraint Description has to describe dedicated and exclusive mapping of SW-Cs to one or more ECUs. "
    "Dedicated mapping means that the SW-C can only be mapped to the ECUs it is dedicated to. "
    "Exclusive Mapping means that the SW-C cannot be mapped to the ECUs it is excluded from."
)
COMPONENT_NOTE = "Reference to SwComponentPrototypes for which the dedicated or exclusive mapping is defined."
ECU_INSTANCE_NOTE = (
    "If the dedicated mapping is described, the SwComponentPrototypes can only be mapped to these referenced ECUInstances. "
    "If the exclusive mapping is described, the SwComponentPrototypes cannot be mapped to these referenced ECUInstances."
)
CONSTRAINT_TYPE_NOTE = "This attribute determines if dedicated or exclusive mapping is used."


class TestSwcToEcuMappingConstraint:
    MEMBERS = ["componentIRef", "ecuInstanceRefs", "swcToEcuMappingConstraintType"]

    def _type(self, value: str = SwcToEcuMappingConstraintType.ENUM_DEDICATED) -> SwcToEcuMappingConstraintType:
        constraint_type = SwcToEcuMappingConstraintType()
        constraint_type.setValue(value)
        return constraint_type

    def test_class_docstring_note(self):
        assert inspect.cleandoc(SwcToEcuMappingConstraint.__doc__) == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert SwcToEcuMappingConstraint.__init__.__doc__ is None

    def test_member_docstrings_verbatim(self):
        for method_name, note in (
            ("getComponentIRef", COMPONENT_NOTE),
            ("setComponentIRef", COMPONENT_NOTE),
            ("addEcuInstanceRef", ECU_INSTANCE_NOTE),
            ("getEcuInstanceRefs", ECU_INSTANCE_NOTE),
            ("getSwcToEcuMappingConstraintType", CONSTRAINT_TYPE_NOTE),
            ("setSwcToEcuMappingConstraintType", CONSTRAINT_TYPE_NOTE),
        ):
            doc = inspect.cleandoc(getattr(SwcToEcuMappingConstraint, method_name).__doc__)
            assert doc.splitlines()[0] == note, method_name

    def test_inheritance(self):
        assert issubclass(SwcToEcuMappingConstraint, MappingConstraint)
        assert issubclass(SwcToEcuMappingConstraint, ARObject)
        assert issubclass(SwcToEcuMappingConstraint, VariationPointCapable)

    def test_concrete(self):
        constraint = SwcToEcuMappingConstraint()
        assert isinstance(constraint, MappingConstraint)

    def test_initialization_defaults(self):
        constraint = SwcToEcuMappingConstraint()
        assert constraint.getComponentIRef() is None
        assert constraint.getEcuInstanceRefs() == []
        assert constraint.getSwcToEcuMappingConstraintType() is None
        assert constraint.getIntroduction() is None

    def test_member_order(self):
        constraint = SwcToEcuMappingConstraint()
        members = [k for k in vars(constraint) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_component_i_ref(self):
        constraint = SwcToEcuMappingConstraint()
        iref = ComponentInSystemInstanceRef()
        assert constraint.setComponentIRef(iref) is constraint
        assert constraint.getComponentIRef() is iref
        constraint.setComponentIRef(None)
        assert constraint.getComponentIRef() is iref

    def test_add_get_ecu_instance_refs(self):
        constraint = SwcToEcuMappingConstraint()
        ref1 = _ref("/AUTOSAR/System/EcuInstances/Ecu1")
        ref2 = _ref("/AUTOSAR/System/EcuInstances/Ecu2")
        assert constraint.addEcuInstanceRef(ref1) is constraint
        assert constraint.getEcuInstanceRefs() == [ref1]
        constraint.addEcuInstanceRef(ref2)
        assert constraint.getEcuInstanceRefs() == [ref1, ref2]
        constraint.addEcuInstanceRef(None)
        assert constraint.getEcuInstanceRefs() == [ref1, ref2]

    def test_get_set_swc_to_ecu_mapping_constraint_type(self):
        constraint = SwcToEcuMappingConstraint()
        constraint_type = self._type(SwcToEcuMappingConstraintType.ENUM_EXCLUSIVE)
        assert constraint.setSwcToEcuMappingConstraintType(constraint_type) is constraint
        assert constraint.getSwcToEcuMappingConstraintType() is constraint_type
        assert constraint.getSwcToEcuMappingConstraintType().getValue() == "EXCLUSIVE"
        constraint.setSwcToEcuMappingConstraintType(None)
        assert constraint.getSwcToEcuMappingConstraintType() is constraint_type

    def test_base_accessors_via_concrete_subclass(self):
        constraint = SwcToEcuMappingConstraint()
        assert constraint.getIntroduction() is None
        assert constraint.getVariationPoint() is None
        block = DocumentationBlock()
        assert constraint.setIntroduction(block) is constraint
        assert constraint.getIntroduction() is block
        constraint.setIntroduction(None)
        assert constraint.getIntroduction() is block

    def test_type_hints(self):
        hints = typing.get_type_hints(SwcToEcuMappingConstraint.getComponentIRef)
        assert hints.get("return") == typing.Optional[ComponentInSystemInstanceRef]
        hints = typing.get_type_hints(SwcToEcuMappingConstraint.setComponentIRef)
        assert hints.get("value") == typing.Optional[ComponentInSystemInstanceRef]
        assert hints.get("return") is SwcToEcuMappingConstraint
        hints = typing.get_type_hints(SwcToEcuMappingConstraint.addEcuInstanceRef)
        assert hints.get("value") == typing.Optional[RefType]
        assert hints.get("return") is SwcToEcuMappingConstraint
        hints = typing.get_type_hints(SwcToEcuMappingConstraint.getEcuInstanceRefs)
        assert hints.get("return") == typing.List[RefType]
        hints = typing.get_type_hints(SwcToEcuMappingConstraint.getSwcToEcuMappingConstraintType)
        assert hints.get("return") == typing.Optional[SwcToEcuMappingConstraintType]
        hints = typing.get_type_hints(SwcToEcuMappingConstraint.setSwcToEcuMappingConstraintType)
        assert hints.get("value") == typing.Optional[SwcToEcuMappingConstraintType]
        assert hints.get("return") is SwcToEcuMappingConstraint
