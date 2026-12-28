import inspect
import typing
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInSystemRef, DataPrototypeWithApplicationDataTypeInSystemRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef

CLASS_NOTE = "This class represents a DataPrototype that is typed by an ApplicationDataType and may be aggregated within a composite application data type (record or array)."
MEMBER_NOTE = "This represents the referenced ApplicationCompositeDataPrototype."


class TestDataPrototypeWithApplicationDataTypeInSystemRef:
    def test_defaults_and_base(self):
        obj = DataPrototypeWithApplicationDataTypeInSystemRef()
        assert isinstance(obj, DataPrototypeInSystemRef)
        assert obj.getDataPrototypeIRef() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DataPrototypeWithApplicationDataTypeInSystemRef.__doc__.strip() == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert DataPrototypeWithApplicationDataTypeInSystemRef.__init__.__doc__ is None

    def test_docstrings_are_spec_note_verbatim(self):
        cls = DataPrototypeWithApplicationDataTypeInSystemRef
        assert inspect.cleandoc(cls.getDataPrototypeIRef.__doc__) == MEMBER_NOTE
        assert inspect.cleandoc(cls.setDataPrototypeIRef.__doc__) == MEMBER_NOTE + "\nA None value is a no-op and does not overwrite an existing dataPrototypeIRef."

    def test_get_set_round_trip_and_none_noop(self):
        obj = DataPrototypeWithApplicationDataTypeInSystemRef()
        iref = ApplicationDataPrototypeInSystemInstanceRef()
        assert obj.setDataPrototypeIRef(iref) is obj
        assert obj.getDataPrototypeIRef() is iref
        obj.setDataPrototypeIRef(None)
        assert obj.getDataPrototypeIRef() is iref

    def test_get_type_hints_pins(self):
        cls = DataPrototypeWithApplicationDataTypeInSystemRef
        assert typing.get_type_hints(cls.getDataPrototypeIRef).get("return") == Optional[ApplicationDataPrototypeInSystemInstanceRef]
        assert typing.get_type_hints(cls.setDataPrototypeIRef).get("return") is cls
