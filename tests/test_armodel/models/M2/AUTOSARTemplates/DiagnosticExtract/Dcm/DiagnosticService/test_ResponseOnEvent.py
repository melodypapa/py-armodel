"""Model tests for DiagnosticResponseOnEventTrigger (R4.3.1 Table 5.67, p.128)."""

import pytest

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import DiagnosticResponseOnEventTrigger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject

CLASS_NOTE = "This represents the ability to further specify the events that are associated with the execution of the diagnostic service."
MEMBER_NOTE = "This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger."


class ConcreteDiagnosticResponseOnEventTrigger(DiagnosticResponseOnEventTrigger):
    pass


class TestDiagnosticResponseOnEventTrigger:
    def test_abstract_class_cannot_be_instantiated(self):
        with pytest.raises(TypeError, match="abstract"):
            DiagnosticResponseOnEventTrigger()

    def test_concrete_subclass_defaults_and_base(self):
        obj = ConcreteDiagnosticResponseOnEventTrigger()
        assert isinstance(obj, ARObject)
        assert obj.getChecksum() is None
        assert obj.getTimestamp() is None
        assert obj.getInitialEventStatus() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DiagnosticResponseOnEventTrigger.__doc__.strip() == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert DiagnosticResponseOnEventTrigger.__init__.__doc__ is None

    def test_get_set_initial_event_status(self):
        obj = ConcreteDiagnosticResponseOnEventTrigger()
        assert obj.setInitialEventStatus("RETURN-ON-EVENT-CLEARED") is obj
        assert obj.getInitialEventStatus() == "RETURN-ON-EVENT-CLEARED"

    def test_set_initial_event_status_none_is_noop(self):
        obj = ConcreteDiagnosticResponseOnEventTrigger()
        obj.setInitialEventStatus("RETURN-ON-EVENT-STOPPED")
        assert obj.setInitialEventStatus(None) is obj
        assert obj.getInitialEventStatus() == "RETURN-ON-EVENT-STOPPED"

    def test_getter_docstring_is_spec_note_verbatim(self):
        assert DiagnosticResponseOnEventTrigger.getInitialEventStatus.__doc__.strip() == MEMBER_NOTE

    def test_setter_docstring_is_spec_note_plus_none_noop(self):
        doc = DiagnosticResponseOnEventTrigger.setInitialEventStatus.__doc__
        assert MEMBER_NOTE in doc
        assert "A None value is a no-op" in doc

    def test_member_default_is_none(self):
        obj = ConcreteDiagnosticResponseOnEventTrigger()
        assert obj.__dict__["initialEventStatus"] is None
