import inspect

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import PulseTestEnum

CLASS_NOTE = "This element indicates to the connected Actuator Software component whether the data-element " "can be used to generate pulse test sequences using the IoHwAbstraction layer"


class TestPulseTestEnum:
    def test_heritage(self):
        assert issubclass(PulseTestEnum, AREnum)

    def test_members_and_values(self):
        assert PulseTestEnum.DISABLE == "DISABLE"
        assert PulseTestEnum.ENABLE == "ENABLE"

    def test_literal_set_is_exact(self):
        assert PulseTestEnum().getEnumValues() == ("DISABLE", "ENABLE")

    def test_instantiability(self):
        enum = PulseTestEnum()
        result = enum.setValue(PulseTestEnum.ENABLE)
        assert result is enum
        assert enum.getValue() == PulseTestEnum.ENABLE

    def test_class_docstring_verbatim(self):
        assert PulseTestEnum.__doc__.strip() == CLASS_NOTE

    def test_r26_11_provenance(self):
        """R26-11 Table 4.52 (p.162) is the newest carrying corpus."""
        source = inspect.getsource(PulseTestEnum)
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.52, p.162" in source
        assert "R26-11" in source.split("# Columns:")[1]
        enum = PulseTestEnum()
        for literal in (PulseTestEnum.DISABLE, PulseTestEnum.ENABLE):
            assert enum.setValue(literal) is enum
            assert enum.getValue() == literal
