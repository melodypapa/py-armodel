"""Model tests for SignalBasedMethodToISignalTriggeringMapping (legacy; R22-11
AUTOSAR_TPS_ManifestSpecification.pdf Table 13.6, p.684; R23-11 XSD
SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING, atp.Status="removed")."""

import inspect
import typing

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import (
    SignalBasedMethodToISignalTriggeringMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

CLASS_NOTE = "This meta-class defines the mapping of a ServiceInterface method to a ISignalTriggering. Tags:atp.Status=candidate"
CALL_NOTE = "Reference to the ISignalTriggering that is used to transport the method call in a signal-based way over a " "communication channel. Tags:atp.Status=candidate"
METHOD_NOTE = "Reference to a method defined in the context of a ServiceInterface. Tags:atp.Status=candidate"
RETURN_NOTE = "Reference to the ISignalTriggering that is used to transport the method response in a signal-based way over a " "communication channel. Tags:atp.Status=candidate"


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setValue(value)
    return ref


class TestSignalBasedMethodToISignalTriggeringMapping:
    def test_class_docstring_note(self):
        assert inspect.cleandoc(SignalBasedMethodToISignalTriggeringMapping.__doc__) == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert SignalBasedMethodToISignalTriggeringMapping.__init__.__doc__ is None

    def test_member_docstrings_verbatim(self):
        for name, note in (
            ("getCallSignalTriggeringRef", CALL_NOTE),
            ("setCallSignalTriggeringRef", CALL_NOTE),
            ("getMethodRef", METHOD_NOTE),
            ("setMethodRef", METHOD_NOTE),
            ("getReturnSignalTriggeringRef", RETURN_NOTE),
            ("setReturnSignalTriggeringRef", RETURN_NOTE),
        ):
            doc = inspect.cleandoc(getattr(SignalBasedMethodToISignalTriggeringMapping, name).__doc__)
            assert doc.splitlines()[0] == note, name

    def test_inheritance(self):
        assert issubclass(SignalBasedMethodToISignalTriggeringMapping, Identifiable)

    def test_initialization(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        assert mapping.getShortName() == "Mapping1"
        assert mapping.getCallSignalTriggeringRef() is None
        assert mapping.getMethodRef() is None
        assert mapping.getReturnSignalTriggeringRef() is None

    def test_get_set_call_signal_triggering_ref(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        value = _ref("/Triggerings/Call")
        assert mapping.setCallSignalTriggeringRef(value) is mapping
        assert mapping.getCallSignalTriggeringRef() is value
        mapping.setCallSignalTriggeringRef(None)
        assert mapping.getCallSignalTriggeringRef() is value

    def test_get_set_method_ref(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        value = _ref("/Interfaces/Svc/Operations/op")
        assert mapping.setMethodRef(value) is mapping
        assert mapping.getMethodRef() is value
        mapping.setMethodRef(None)
        assert mapping.getMethodRef() is value

    def test_get_set_return_signal_triggering_ref(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        value = _ref("/Triggerings/Return")
        assert mapping.setReturnSignalTriggeringRef(value) is mapping
        assert mapping.getReturnSignalTriggeringRef() is value
        mapping.setReturnSignalTriggeringRef(None)
        assert mapping.getReturnSignalTriggeringRef() is value

    def test_annotations(self):
        cls = SignalBasedMethodToISignalTriggeringMapping
        for name in ("getCallSignalTriggeringRef", "getMethodRef", "getReturnSignalTriggeringRef"):
            assert typing.get_type_hints(getattr(cls, name)).get("return") == typing.Optional[RefType]
