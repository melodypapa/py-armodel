"""Model tests for ClientServerPrimitiveTypeMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.26, p.136; R23-11 XSD CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING, atp.Status="removed").

Table 5.26 members (displayed order): argument, systemSignal — both ref, multiplicity 1
(modeled Optional per Rule 0001.4).
"""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerPrimitiveTypeMapping


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestClientServerPrimitiveTypeMapping:
    def test_initialization(self):
        mapping = ClientServerPrimitiveTypeMapping()
        assert mapping.getArgument() is None
        assert mapping.getSystemSignal() is None

    def test_get_set_members(self):
        mapping = ClientServerPrimitiveTypeMapping()
        argument = _ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg")
        system_signal = _ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig")
        assert mapping.setArgument(argument) is mapping
        assert mapping.getArgument() is argument
        assert mapping.setSystemSignal(system_signal) is mapping
        assert mapping.getSystemSignal() is system_signal
        mapping.setArgument(None)
        mapping.setSystemSignal(None)
        assert mapping.getArgument() is argument
        assert mapping.getSystemSignal() is system_signal
