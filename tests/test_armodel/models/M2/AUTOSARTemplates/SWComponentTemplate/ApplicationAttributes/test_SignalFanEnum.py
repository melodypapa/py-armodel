import inspect

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import SignalFanEnum

CLASS_NOTE = "Signal Fan inside the Composition Component Type."


class TestSignalFanEnum:
    def test_heritage(self):
        assert issubclass(SignalFanEnum, AREnum)

    def test_members_and_values(self):
        assert SignalFanEnum.NFOLD == "NFOLD"
        assert SignalFanEnum.SINGLE == "SINGLE"

    def test_literal_set_is_exact(self):
        assert SignalFanEnum().getEnumValues() == ("NFOLD", "SINGLE")

    def test_instantiability(self):
        enum = SignalFanEnum()
        result = enum.setValue(SignalFanEnum.SINGLE)
        assert result is enum
        assert enum.getValue() == SignalFanEnum.SINGLE

    def test_class_docstring_verbatim(self):
        assert SignalFanEnum.__doc__.strip() == CLASS_NOTE

    def test_r26_11_provenance(self):
        """R26-11 Table 4.57 (p.166) is the newest carrying corpus."""
        source = inspect.getsource(SignalFanEnum)
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.57, p.166" in source
        assert "R26-11" in source.split("# Columns:")[1]
        enum = SignalFanEnum()
        for literal in (SignalFanEnum.NFOLD, SignalFanEnum.SINGLE):
            assert enum.setValue(literal) is enum
            assert enum.getValue() == literal
