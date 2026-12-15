"""Model tests for ClientIdMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.22, p.135; R23-11 XSD CLIENT-ID-MAPPING, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientIdMapping


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestClientIdMapping:
    def test_initialization(self):
        mapping = ClientIdMapping()
        assert mapping is not None
        assert mapping.getSystemSignal() is None

    def test_get_set_systemSignal(self):
        mapping = ClientIdMapping()
        ref = _ref("SYSTEM-SIGNAL", "/AUTOSAR/System/MySystem/MySystemSignal")
        assert mapping.setSystemSignal(ref) is mapping
        assert mapping.getSystemSignal() is ref
        mapping.setSystemSignal(None)
        assert mapping.getSystemSignal() is ref
