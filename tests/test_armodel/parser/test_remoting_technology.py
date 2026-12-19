"""Parser tests for RemotingTechnology (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf Table 6.153,
p.296; R23-11 XSD REMOTING-TECHNOLOGY, atp.Status="removed").

The R23-11 XSD group (AUTOSAR_00052.xsd, l.98270) carries NAME (REMOTING-TECHNOLOGY-ENUM)
then VERSION (STRING). readRemotingTechnology must call readARObject exactly once for the
ARObject level (S/T). The element is aggregated by ApplicationEndpoint.remotingTechnology
(XSD l.3450, atp.Status="removed") — the Rule 0019 combine member is exercised here.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import RemotingTechnology, RemotingTechnologyEnum
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import SocketAddress
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"
S_VALUE = "5"
T_VALUE = "2025-04-04T00:00:00Z"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class MockParent(ARObject):
    def __init__(self):
        super().__init__()


class TestReadRemotingTechnology:
    def test_read_full(self):
        xml = f"""<REMOTING-TECHNOLOGY xmlns='{NS}'>
            <NAME>AR--CLIENT--SERVER</NAME>
            <VERSION>1.0</VERSION>
        </REMOTING-TECHNOLOGY>"""
        obj = RemotingTechnology()
        ARXMLParser().readRemotingTechnology(ET.fromstring(xml), obj)

        assert isinstance(obj.getName(), RemotingTechnologyEnum)
        assert obj.getName().getValue() == "AR--CLIENT--SERVER"
        assert obj.getVersion().getValue() == "1.0"

    def test_read_base_attributes(self):
        xml = f"""<REMOTING-TECHNOLOGY xmlns='{NS}' S='{S_VALUE}' T='{T_VALUE}'/>"""
        obj = RemotingTechnology()
        ARXMLParser().readRemotingTechnology(ET.fromstring(xml), obj)

        assert obj.getChecksum().getValue() == S_VALUE
        assert obj.getTimestamp().getValue() == T_VALUE

    def test_read_minimal(self):
        xml = f"""<REMOTING-TECHNOLOGY xmlns='{NS}'/>"""
        obj = RemotingTechnology()
        ARXMLParser().readRemotingTechnology(ET.fromstring(xml), obj)

        assert obj.getName() is None
        assert obj.getVersion() is None

    def test_read_application_endpoint_dispatch(self):
        xml = f"""<SOCKET-ADDRESS xmlns='{NS}'><APPLICATION-ENDPOINT><SHORT-NAME>AEP1</SHORT-NAME>
            <REMOTING-TECHNOLOGY><NAME>SOMEIP</NAME><VERSION>3.0</VERSION></REMOTING-TECHNOLOGY>
        </APPLICATION-ENDPOINT></SOCKET-ADDRESS>"""
        address = SocketAddress(MockParent(), "SA1")
        ARXMLParser().readSocketAddressApplicationEndpoint(ET.fromstring(xml), address)

        endpoint = address.getApplicationEndpoint()
        assert endpoint is not None
        technology = endpoint.getRemotingTechnology()
        assert isinstance(technology, RemotingTechnology)
        assert technology.getName().getValue() == "SOMEIP"
        assert technology.getVersion().getValue() == "3.0"
