"""Model tests for SwcServiceDependencyInCompositionInstanceRef (R4.2.1 AUTOSAR_TPS_DiagnosticExtractTemplate.pdf Table D.2, p.206; R23-11 XSD SWC-SERVICE-DEPENDENCY-IN-COMPOSITION-INSTANCE-REF, atp.Status="removed")."""

import typing

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import SwcServiceDependencyInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestSwcServiceDependencyInCompositionInstanceRef:
    MEMBERS = ["baseRef", "contextSwComponentPrototypeRefs", "rootContextRef", "targetSwcServiceDependencyRef"]

    def test_inheritance(self):
        assert issubclass(SwcServiceDependencyInCompositionInstanceRef, AtpInstanceRef)

    def test_initialization(self):
        iref = SwcServiceDependencyInCompositionInstanceRef()
        assert iref.getBaseRef() is None
        assert iref.getContextSwComponentPrototypeRefs() == []
        assert iref.getRootContextRef() is None
        assert iref.getTargetSwcServiceDependencyRef() is None

    def test_member_order(self):
        iref = SwcServiceDependencyInCompositionInstanceRef()
        members = [k for k in vars(iref) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_base_ref(self):
        iref = SwcServiceDependencyInCompositionInstanceRef()
        ref = _ref("COMPOSITION-SW-COMPONENT-TYPE", "/AUTOSAR/TopLevelComposition")
        assert iref.setBaseRef(ref) is iref
        assert iref.getBaseRef() is ref
        iref.setBaseRef(None)
        assert iref.getBaseRef() is ref

    def test_add_get_context_sw_component_prototype_refs(self):
        iref = SwcServiceDependencyInCompositionInstanceRef()
        ref1 = _ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/TopLevelComposition/Comp1")
        ref2 = _ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/TopLevelComposition/Comp2")
        assert iref.addContextSwComponentPrototypeRef(ref1) is iref
        assert iref.getContextSwComponentPrototypeRefs() == [ref1]
        iref.addContextSwComponentPrototypeRef(ref2)
        assert iref.getContextSwComponentPrototypeRefs() == [ref1, ref2]
        iref.addContextSwComponentPrototypeRef(None)
        assert iref.getContextSwComponentPrototypeRefs() == [ref1, ref2]

    def test_get_set_root_context_ref(self):
        iref = SwcServiceDependencyInCompositionInstanceRef()
        ref = _ref("ROOT-SW-COMPOSITION-PROTOTYPE", "/AUTOSAR/System/RootSwComposition")
        assert iref.setRootContextRef(ref) is iref
        assert iref.getRootContextRef() is ref
        iref.setRootContextRef(None)
        assert iref.getRootContextRef() is ref

    def test_get_set_target_swc_service_dependency_ref(self):
        iref = SwcServiceDependencyInCompositionInstanceRef()
        ref = _ref("SWC-SERVICE-DEPENDENCY", "/AUTOSAR/Composition/SwcServiceDependency")
        assert iref.setTargetSwcServiceDependencyRef(ref) is iref
        assert iref.getTargetSwcServiceDependencyRef() is ref
        iref.setTargetSwcServiceDependencyRef(None)
        assert iref.getTargetSwcServiceDependencyRef() is ref

    def test_type_hints(self):
        cls = SwcServiceDependencyInCompositionInstanceRef
        assert typing.get_type_hints(cls.getBaseRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.setBaseRef).get("value") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.setBaseRef).get("return") is cls
        assert typing.get_type_hints(cls.addContextSwComponentPrototypeRef).get("value") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.addContextSwComponentPrototypeRef).get("return") is cls
        assert typing.get_type_hints(cls.getContextSwComponentPrototypeRefs).get("return") == typing.List[RefType]
        assert typing.get_type_hints(cls.getRootContextRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.setRootContextRef).get("value") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.setRootContextRef).get("return") is cls
        assert typing.get_type_hints(cls.getTargetSwcServiceDependencyRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.setTargetSwcServiceDependencyRef).get("value") == typing.Optional[RefType]
        assert typing.get_type_hints(cls.setTargetSwcServiceDependencyRef).get("return") is cls
