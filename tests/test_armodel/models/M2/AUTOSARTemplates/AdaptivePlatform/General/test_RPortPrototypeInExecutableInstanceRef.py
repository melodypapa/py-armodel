import inspect
import typing
from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

CLASS_NOTE = "This Class is only used by the AUTOSAR Adaptive Platform."
COMPONENT_NOTE = "Stereotypes: atpUriDef Tags: xml.sequenceOffset=20"
ROOT_NOTE = "Stereotypes: atpUriDef Tags: xml.sequenceOffset=10"
TARGET_NOTE = "Stereotypes: atpUriDef Tags: xml.sequenceOffset=30"


def _ref(value):
    ref = RefType()
    ref.setValue(value)
    return ref


class TestRPortPrototypeInExecutableInstanceRef:
    def test_defaults_and_base(self):
        ref = RPortPrototypeInExecutableInstanceRef()
        assert isinstance(ref, AtpInstanceRef)
        assert ref.getContextComponentPrototypeRefs() == []
        assert ref.getContextRootSwComponentPrototypeRef() is None
        assert ref.getTargetRPortPrototypeRef() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert RPortPrototypeInExecutableInstanceRef.__doc__.strip() == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert RPortPrototypeInExecutableInstanceRef.__init__.__doc__ is None

    def test_docstrings_are_spec_note_verbatim(self):
        cls = RPortPrototypeInExecutableInstanceRef
        assert inspect.cleandoc(cls.getContextComponentPrototypeRefs.__doc__) == COMPONENT_NOTE
        assert inspect.cleandoc(cls.addContextComponentPrototypeRef.__doc__) == COMPONENT_NOTE + "\nA None value is a no-op and does not append anything."
        assert inspect.cleandoc(cls.getContextRootSwComponentPrototypeRef.__doc__) == ROOT_NOTE
        assert inspect.cleandoc(cls.setContextRootSwComponentPrototypeRef.__doc__) == ROOT_NOTE + "\nA None value is a no-op and does not overwrite an existing contextRootSwComponentPrototypeRef."
        assert inspect.cleandoc(cls.getTargetRPortPrototypeRef.__doc__) == TARGET_NOTE
        assert inspect.cleandoc(cls.setTargetRPortPrototypeRef.__doc__) == TARGET_NOTE + "\nA None value is a no-op and does not overwrite an existing targetRPortPrototypeRef."

    def test_get_set_add_round_trip_and_none_noop(self):
        ref = RPortPrototypeInExecutableInstanceRef()
        root = _ref("/A/Root")
        comp = _ref("/A/Comp")
        target = _ref("/A/Port")

        assert ref.setContextRootSwComponentPrototypeRef(root) is ref
        assert ref.addContextComponentPrototypeRef(comp) is ref
        assert ref.setTargetRPortPrototypeRef(target) is ref
        assert ref.getContextRootSwComponentPrototypeRef() is root
        assert ref.getContextComponentPrototypeRefs() == [comp]
        assert ref.getTargetRPortPrototypeRef() is target

        ref.setContextRootSwComponentPrototypeRef(None)
        ref.addContextComponentPrototypeRef(None)
        ref.setTargetRPortPrototypeRef(None)
        assert ref.getContextRootSwComponentPrototypeRef() is root
        assert ref.getContextComponentPrototypeRefs() == [comp]
        assert ref.getTargetRPortPrototypeRef() is target

    def test_get_type_hints_pins(self):
        cls = RPortPrototypeInExecutableInstanceRef
        hints = typing.get_type_hints(cls.setContextRootSwComponentPrototypeRef)
        assert hints["return"] is cls
        assert hints["value"] == Optional[RefType]
        assert typing.get_type_hints(cls.getContextComponentPrototypeRefs)["return"] == List[RefType]
        assert typing.get_type_hints(cls.addContextComponentPrototypeRef)["return"] is cls
