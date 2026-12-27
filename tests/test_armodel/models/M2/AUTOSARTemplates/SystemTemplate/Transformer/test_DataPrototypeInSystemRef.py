import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInSystemRef

CLASS_NOTE = "This meta-class provides the ability to reference a DataPrototype."


class ConcreteDataPrototypeInSystemRef(DataPrototypeInSystemRef):
    pass


class TestDataPrototypeInSystemRef:
    def test_abstract_class_cannot_be_instantiated(self):
        with pytest.raises(TypeError, match="abstract"):
            DataPrototypeInSystemRef()

    def test_concrete_subclass_defaults_and_base(self):
        obj = ConcreteDataPrototypeInSystemRef()
        assert isinstance(obj, ARObject)
        assert obj.getChecksum() is None
        assert obj.getTimestamp() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DataPrototypeInSystemRef.__doc__.strip() == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert DataPrototypeInSystemRef.__init__.__doc__ is None
