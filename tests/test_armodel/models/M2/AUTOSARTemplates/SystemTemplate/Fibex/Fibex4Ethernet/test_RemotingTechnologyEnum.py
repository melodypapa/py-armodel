"""Model tests for RemotingTechnologyEnum (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf Table 6.154, p.296; R23-11 XSD REMOTING-TECHNOLOGY-ENUM, atp.Status="removed")."""

import inspect

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import RemotingTechnologyEnum

CLASS_NOTE = "Remoting technology identifier."
LITERALS = (
    ("AR_CLIENT_SERVER", "AR--CLIENT--SERVER", "AUTOSAR Client Server is used as remote technology."),
    ("SOMEIP", "SOMEIP", "SOME/IP is used as remote technology."),
)


class TestRemotingTechnologyEnum:
    def test_class_docstring_note(self):
        assert inspect.cleandoc(RemotingTechnologyEnum.__doc__) == CLASS_NOTE

    def test_literals_wire_tokens(self):
        assert RemotingTechnologyEnum.AR_CLIENT_SERVER == "AR--CLIENT--SERVER"
        assert RemotingTechnologyEnum.SOMEIP == "SOMEIP"

    def test_literal_comments_verbatim(self):
        src = inspect.getsource(RemotingTechnologyEnum)
        for _name, _token, desc in LITERALS:
            assert desc in src, desc

    def test_literal_order(self):
        literals = [n for n in vars(RemotingTechnologyEnum) if n in ("AR_CLIENT_SERVER", "SOMEIP")]
        assert literals == ["AR_CLIENT_SERVER", "SOMEIP"]

    def test_set_value_round_trip(self):
        for _name, token, _desc in LITERALS:
            enum = RemotingTechnologyEnum()
            enum.setValue(token)
            assert enum.getValue() == token
            assert RemotingTechnologyEnum().validateEnumValue(token) is True
