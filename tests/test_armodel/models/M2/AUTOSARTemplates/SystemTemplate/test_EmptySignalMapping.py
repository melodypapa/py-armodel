"""Model tests for EmptySignalMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.25, p.136; R23-11 XSD EMPTY-SIGNAL-MAPPING, atp.Status="removed").
"""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import EmptySignalMapping


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("SYSTEM-SIGNAL")
    ref.setValue(value)
    return ref


class TestEmptySignalMapping:
    def test_initialization(self):
        mapping = EmptySignalMapping()
        assert mapping.getSystemSignal() is None

    def test_get_set_system_signal(self):
        mapping = EmptySignalMapping()
        ref = _ref("/AUTOSAR/System/S/Sig")
        assert mapping.setSystemSignal(ref) is mapping
        assert mapping.getSystemSignal() is ref
        mapping.setSystemSignal(None)
        assert mapping.getSystemSignal() is ref
