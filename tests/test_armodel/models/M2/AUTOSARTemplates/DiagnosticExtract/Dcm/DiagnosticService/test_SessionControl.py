"""Model tests for DiagnosticSessionControl (Table 4.47, p.89→93)."""

import inspect

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonService import DiagnosticServiceInstance
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.SessionControl import DiagnosticSessionControl
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class TestDiagnosticSessionControl:
    """
    Test class for DiagnosticSessionControl functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.47, p.93
    """

    SESSION_CONTROL_NOTE = 'This represents an instance of the "Session Control" diagnostic service. Tags: atp.recommendedPackage=DiagnosticSessionControls'
    DIAGNOSTIC_SESSION_NOTE = "This represents the applicable DiagnosticSessions"
    SESSION_CONTROL_CLASS_NOTE = "This reference substantiates that abstract reference in the role serviceClass for this specific concrete class. Thereby, the reference represents the ability to access shared attributes among all DiagnosticSessionControl in the given context."

    def _create_session_control(self) -> DiagnosticSessionControl:
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        return DiagnosticSessionControl(ar_root, "TestSessionControl")

    def test_initialization(self):
        obj = self._create_session_control()

        assert obj.getShortName() == "TestSessionControl"
        assert isinstance(obj, DiagnosticServiceInstance)
        assert isinstance(obj, ARObject)
        assert obj.getDiagnosticSessionRef() is None
        assert obj.getSessionControlClassRef() is None
        assert obj.getAccessPermissionRef() is None
        assert obj.getServiceClassRef() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert inspect.cleandoc(DiagnosticSessionControl.__doc__) == self.SESSION_CONTROL_NOTE

    def test_init_has_no_docstring(self):
        assert DiagnosticSessionControl.__init__.__doc__ is None

    def test_get_set_diagnostic_session_ref(self):
        obj = self._create_session_control()

        ref = RefType()
        ref.setDest("DIAGNOSTIC-SESSION")
        ref.setValue("/AUTOSAR/DiagnosticSessions/DefaultSession")
        result = obj.setDiagnosticSessionRef(ref)
        assert result is obj
        assert obj.getDiagnosticSessionRef() is ref

        result = obj.setDiagnosticSessionRef(None)
        assert result is obj
        assert obj.getDiagnosticSessionRef() is ref

    def test_get_set_session_control_class_ref(self):
        obj = self._create_session_control()

        ref = RefType()
        ref.setDest("DIAGNOSTIC-SESSION-CONTROL-CLASS")
        ref.setValue("/AUTOSAR/DiagnosticSessionControls/SessionControlClass")
        result = obj.setSessionControlClassRef(ref)
        assert result is obj
        assert obj.getSessionControlClassRef() is ref

        result = obj.setSessionControlClassRef(None)
        assert result is obj
        assert obj.getSessionControlClassRef() is ref

    def test_accessor_docstrings_are_spec_notes_verbatim(self):
        assert inspect.cleandoc(DiagnosticSessionControl.getDiagnosticSessionRef.__doc__) == self.DIAGNOSTIC_SESSION_NOTE
        assert inspect.cleandoc(DiagnosticSessionControl.setDiagnosticSessionRef.__doc__) == (
            self.DIAGNOSTIC_SESSION_NOTE + "\n\nA None value is a no-op and does not overwrite an existing diagnosticSessionRef."
        )
        assert inspect.cleandoc(DiagnosticSessionControl.getSessionControlClassRef.__doc__) == self.SESSION_CONTROL_CLASS_NOTE
        assert inspect.cleandoc(DiagnosticSessionControl.setSessionControlClassRef.__doc__) == (
            self.SESSION_CONTROL_CLASS_NOTE + "\n\nA None value is a no-op and does not overwrite an existing sessionControlClassRef."
        )

    def test_create_diagnostic_session_control(self):
        package = AUTOSAR.getInstance().createARPackage("SessionControls")

        session_control = package.createDiagnosticSessionControl("SessionCtrl1")
        assert session_control is not None
        assert isinstance(session_control, DiagnosticSessionControl)
        assert session_control.getShortName() == "SessionCtrl1"
        assert session_control.getParent() is package
        assert package.getReferrableElement("SessionCtrl1", DiagnosticSessionControl) is session_control

        duplicate = package.createDiagnosticSessionControl("SessionCtrl1")
        assert duplicate is session_control
