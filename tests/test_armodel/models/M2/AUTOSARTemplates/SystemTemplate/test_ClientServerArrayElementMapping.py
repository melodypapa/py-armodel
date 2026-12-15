"""Model tests for ClientServerArrayElementMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.29, p.137; R23-11 XSD CLIENT-SERVER-ARRAY-ELEMENT-MAPPING, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerArrayElementMapping, ClientServerArrayTypeMapping, IndexedArrayElement


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestClientServerArrayElementMapping:
    def test_initialization(self):
        mapping = ClientServerArrayElementMapping()
        assert mapping.getComplexTypeMapping() is None
        assert mapping.getIndexedArrayElement() is None
        assert mapping.getSystemSignal() is None

    def test_get_set_members(self):
        mapping = ClientServerArrayElementMapping()
        complex_mapping = ClientServerArrayTypeMapping()
        indexed = IndexedArrayElement()
        ref = _ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig")
        assert mapping.setComplexTypeMapping(complex_mapping) is mapping
        assert mapping.getComplexTypeMapping() is complex_mapping
        assert mapping.setIndexedArrayElement(indexed) is mapping
        assert mapping.getIndexedArrayElement() is indexed
        assert mapping.setSystemSignal(ref) is mapping
        assert mapping.getSystemSignal() is ref
        mapping.setComplexTypeMapping(None)
        mapping.setIndexedArrayElement(None)
        mapping.setSystemSignal(None)
        assert mapping.getComplexTypeMapping() is complex_mapping
        assert mapping.getIndexedArrayElement() is indexed
        assert mapping.getSystemSignal() is ref
