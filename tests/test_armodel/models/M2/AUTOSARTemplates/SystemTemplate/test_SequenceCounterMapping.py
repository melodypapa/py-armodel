"""Model tests for SequenceCounterMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.23, p.135; R23-11 XSD SEQUENCE-COUNTER-MAPPING, atp.Status="removed").
"""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import SequenceCounterMapping


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("SYSTEM-SIGNAL")
    ref.setValue(value)
    return ref


class TestSequenceCounterMapping:
    def test_initialization(self):
        mapping = SequenceCounterMapping()
        assert mapping.getSystemSignal() is None

    def test_get_set_system_signal(self):
        mapping = SequenceCounterMapping()
        ref = _ref("/AUTOSAR/System/S/Sig")
        assert mapping.setSystemSignal(ref) is mapping
        assert mapping.getSystemSignal() is ref
        mapping.setSystemSignal(None)
        assert mapping.getSystemSignal() is ref
