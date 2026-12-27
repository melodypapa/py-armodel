import inspect
import typing
from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInSystemRef, ImplementationDataTypeElementInSystemRef

CLASS_NOTE = "This class represents the ability to reference an ImplementationDataTypeElement in the context of a System."
BASE_NOTE = "System that defines the context in which the ImplementationDataTypeElement is defined. Tags: atp.Status=obsolete"
CONTEXT_IMPL_NOTE = "This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=40"
CONTEXT_PORT_NOTE = "This is the port providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=20"
CONTEXT_SWC_NOTE = "This is the Software Component Prototype providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=10"
ROOT_NOTE = (
    "This refers to the AutosarDataPrototype which is typed by the implementationDatatype that may be: "
    "• the target of the ImplementationCompositeDataTypeSubElementInSwcRef in case that no targetImplementationDataTypeElement is used. "
    "• the context of the ImplementationCompositeDataTypeSubElementInSwcRef in which the target can be found in case that the targetImplementationDataTypeElement is used."
)
TARGET_NOTE = (
    "Tags: xml.sequenceOffset=30 This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and "
    "the target of ImplementationCompositeDataTypeSubElementInSwcRef is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=50"
)


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setValue(value)
    return ref


class TestImplementationDataTypeElementInSystemRef:
    def test_defaults_and_base(self):
        obj = ImplementationDataTypeElementInSystemRef()
        assert isinstance(obj, DataPrototypeInSystemRef)
        assert obj.getBaseRef() is None
        assert obj.getContextImplementationDataElementRefs() == []
        assert obj.getContextPortPrototypeRef() is None
        assert obj.getContextSwcPrototypeRefs() == []
        assert obj.getRootDataPrototypeRef() is None
        assert obj.getTargetImplementationDataTypeElementRef() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert ImplementationDataTypeElementInSystemRef.__doc__.strip() == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert ImplementationDataTypeElementInSystemRef.__init__.__doc__ is None

    def test_docstrings_are_spec_note_verbatim(self):
        cls = ImplementationDataTypeElementInSystemRef
        assert inspect.cleandoc(cls.getBaseRef.__doc__) == BASE_NOTE
        assert inspect.cleandoc(cls.setBaseRef.__doc__) == BASE_NOTE + "\nA None value is a no-op and does not overwrite an existing baseRef."
        assert inspect.cleandoc(cls.getContextImplementationDataElementRefs.__doc__) == CONTEXT_IMPL_NOTE
        assert inspect.cleandoc(cls.addContextImplementationDataElementRef.__doc__) == CONTEXT_IMPL_NOTE + "\nA None value is a no-op and does not append anything."
        assert inspect.cleandoc(cls.getContextPortPrototypeRef.__doc__) == CONTEXT_PORT_NOTE
        assert inspect.cleandoc(cls.setContextPortPrototypeRef.__doc__) == CONTEXT_PORT_NOTE + "\nA None value is a no-op and does not overwrite an existing contextPortPrototypeRef."
        assert inspect.cleandoc(cls.getContextSwcPrototypeRefs.__doc__) == CONTEXT_SWC_NOTE
        assert inspect.cleandoc(cls.addContextSwcPrototypeRef.__doc__) == CONTEXT_SWC_NOTE + "\nA None value is a no-op and does not append anything."
        assert inspect.cleandoc(cls.getRootDataPrototypeRef.__doc__) == ROOT_NOTE
        assert inspect.cleandoc(cls.setRootDataPrototypeRef.__doc__) == ROOT_NOTE + "\nA None value is a no-op and does not overwrite an existing rootDataPrototypeRef."
        assert inspect.cleandoc(cls.getTargetImplementationDataTypeElementRef.__doc__) == TARGET_NOTE
        assert (
            inspect.cleandoc(cls.setTargetImplementationDataTypeElementRef.__doc__)
            == TARGET_NOTE + "\nA None value is a no-op and does not overwrite an existing targetImplementationDataTypeElementRef."
        )

    def test_get_set_round_trip_and_none_noop(self):
        obj = ImplementationDataTypeElementInSystemRef()
        base = _ref("/AUTOSAR/System")
        ctx_impl = [_ref("/AUTOSAR/DataTypes/Impl/Elem1"), _ref("/AUTOSAR/DataTypes/Impl/Elem1/Sub")]
        ctx_port = _ref("/AUTOSAR/System/Comp1/Sw1/dataPort")
        ctx_swc = [_ref("/AUTOSAR/System/Comp1/Sw1")]
        root = _ref("/AUTOSAR/System/RootVdp")
        target = _ref("/AUTOSAR/DataTypes/Impl/Elem1/Sub/Target")
        assert obj.setBaseRef(base) is obj
        assert obj.addContextImplementationDataElementRef(ctx_impl[0]) is obj
        assert obj.addContextImplementationDataElementRef(ctx_impl[1]) is obj
        assert obj.setContextPortPrototypeRef(ctx_port) is obj
        assert obj.addContextSwcPrototypeRef(ctx_swc[0]) is obj
        assert obj.setRootDataPrototypeRef(root) is obj
        assert obj.setTargetImplementationDataTypeElementRef(target) is obj
        assert obj.getBaseRef() is base
        assert obj.getContextImplementationDataElementRefs() == ctx_impl
        assert obj.getContextPortPrototypeRef() is ctx_port
        assert obj.getContextSwcPrototypeRefs() == ctx_swc
        assert obj.getRootDataPrototypeRef() is root
        assert obj.getTargetImplementationDataTypeElementRef() is target
        obj.setBaseRef(None)
        obj.addContextImplementationDataElementRef(None)
        obj.setContextPortPrototypeRef(None)
        obj.addContextSwcPrototypeRef(None)
        obj.setRootDataPrototypeRef(None)
        obj.setTargetImplementationDataTypeElementRef(None)
        assert obj.getBaseRef() is base
        assert obj.getContextImplementationDataElementRefs() == ctx_impl
        assert obj.getContextPortPrototypeRef() is ctx_port
        assert obj.getContextSwcPrototypeRefs() == ctx_swc
        assert obj.getRootDataPrototypeRef() is root
        assert obj.getTargetImplementationDataTypeElementRef() is target

    def test_get_type_hints_pins(self):
        cls = ImplementationDataTypeElementInSystemRef
        assert typing.get_type_hints(cls.getBaseRef).get("return") == Optional[RefType]
        assert typing.get_type_hints(cls.setBaseRef).get("return") is cls
        assert typing.get_type_hints(cls.getContextImplementationDataElementRefs).get("return") == List[RefType]
        assert typing.get_type_hints(cls.addContextImplementationDataElementRef).get("return") is cls
        assert typing.get_type_hints(cls.getContextPortPrototypeRef).get("return") == Optional[RefType]
        assert typing.get_type_hints(cls.setContextPortPrototypeRef).get("return") is cls
        assert typing.get_type_hints(cls.getContextSwcPrototypeRefs).get("return") == List[RefType]
        assert typing.get_type_hints(cls.addContextSwcPrototypeRef).get("return") is cls
        assert typing.get_type_hints(cls.getRootDataPrototypeRef).get("return") == Optional[RefType]
        assert typing.get_type_hints(cls.setRootDataPrototypeRef).get("return") is cls
        assert typing.get_type_hints(cls.getTargetImplementationDataTypeElementRef).get("return") == Optional[RefType]
        assert typing.get_type_hints(cls.setTargetImplementationDataTypeElementRef).get("return") is cls
