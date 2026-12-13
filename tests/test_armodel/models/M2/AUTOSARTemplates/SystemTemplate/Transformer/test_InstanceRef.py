"""Model tests for ApplicationDataPrototypeInSystemInstanceRef (legacy; R4.3.1
AUTOSAR_TPS_SystemTemplate.pdf Table B.6, p.613; R23-11 XSD
APPLICATION-DATA-PROTOTYPE-IN-SYSTEM-INSTANCE-REF, atp.Status="removed").

Table B.6 members (displayed order): base (atpDerived), contextComponent (ordered),
contextComposition, contextDataPrototype (ordered), contextPort, rootDataPrototype,
targetDataPrototype.
"""

import typing

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef


def _ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestApplicationDataPrototypeInSystemInstanceRef:
    def test_initialization(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        assert iref is not None
        assert iref.getBaseRef() is None
        assert iref.getContextComponentRefs() == []
        assert iref.getContextCompositionRef() is None
        assert iref.getContextDataPrototypeRefs() == []
        assert iref.getContextPortRef() is None
        assert iref.getRootDataPrototypeRef() is None
        assert iref.getTargetDataPrototypeRef() is None

    def test_get_set_base_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref = _ref("SYSTEM", "/AUTOSAR/System/MySystem")
        assert iref.setBaseRef(ref) is iref
        assert iref.getBaseRef() is ref
        iref.setBaseRef(None)
        assert iref.getBaseRef() is ref

    def test_add_context_component_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref1 = _ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/System/Comp1")
        ref2 = _ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/InnerComp")
        assert iref.addContextComponentRef(ref1) is iref
        iref.addContextComponentRef(ref2)
        assert iref.getContextComponentRefs() == [ref1, ref2]
        iref.addContextComponentRef(None)
        assert iref.getContextComponentRefs() == [ref1, ref2]

    def test_get_set_context_composition_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref = _ref("ROOT-SW-COMPOSITION-PROTOTYPE", "/AUTOSAR/System/RootSwComposition")
        assert iref.setContextCompositionRef(ref) is iref
        assert iref.getContextCompositionRef() is ref
        iref.setContextCompositionRef(None)
        assert iref.getContextCompositionRef() is ref

    def test_add_context_data_prototype_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref1 = _ref("APPLICATION-ARRAY-ELEMENT", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1")
        ref2 = _ref("APPLICATION-ARRAY-ELEMENT", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2")
        assert iref.addContextDataPrototypeRef(ref1) is iref
        iref.addContextDataPrototypeRef(ref2)
        assert iref.getContextDataPrototypeRefs() == [ref1, ref2]
        iref.addContextDataPrototypeRef(None)
        assert iref.getContextDataPrototypeRefs() == [ref1, ref2]

    def test_get_set_context_port_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref = _ref("P-PORT-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/dataPort")
        assert iref.setContextPortRef(ref) is iref
        assert iref.getContextPortRef() is ref
        iref.setContextPortRef(None)
        assert iref.getContextPortRef() is ref

    def test_get_set_root_data_prototype_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref = _ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp")
        assert iref.setRootDataPrototypeRef(ref) is iref
        assert iref.getRootDataPrototypeRef() is ref
        iref.setRootDataPrototypeRef(None)
        assert iref.getRootDataPrototypeRef() is ref

    def test_get_set_target_data_prototype_ref(self):
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        ref = _ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1")
        assert iref.setTargetDataPrototypeRef(ref) is iref
        assert iref.getTargetDataPrototypeRef() is ref
        iref.setTargetDataPrototypeRef(None)
        assert iref.getTargetDataPrototypeRef() is ref

    def test_annotations(self):
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getBaseRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.setBaseRef).get("return") is ApplicationDataPrototypeInSystemInstanceRef
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getContextComponentRefs).get("return") == typing.List[RefType]
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getContextCompositionRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getContextDataPrototypeRefs).get("return") == typing.List[RefType]
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getContextPortRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getRootDataPrototypeRef).get("return") == typing.Optional[RefType]
        assert typing.get_type_hints(ApplicationDataPrototypeInSystemInstanceRef.getTargetDataPrototypeRef).get("return") == typing.Optional[RefType]
