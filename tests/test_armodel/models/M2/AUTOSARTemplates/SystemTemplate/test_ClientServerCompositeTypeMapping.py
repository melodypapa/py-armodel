"""Model tests for ClientServerCompositeTypeMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 5.27, p.136; R23-11 XSD CLIENT-SERVER-COMPOSITE-TYPE-MAPPING, atp.Status="removed")."""

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerArrayTypeMapping, ClientServerCompositeTypeMapping


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestClientServerCompositeTypeMapping:
    def test_is_abstract(self):
        with pytest.raises(TypeError):
            ClientServerCompositeTypeMapping()

    def test_base_accessors_via_concrete_subclass(self):
        mapping = ClientServerArrayTypeMapping()
        assert mapping.getArgument() is None
        ref = _ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Alg/Args/x")
        assert mapping.setArgument(ref) is mapping
        assert mapping.getArgument() is ref
        mapping.setArgument(None)
        assert mapping.getArgument() is ref
