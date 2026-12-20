"""Writer/reader round-trip tests for RemotingTechnology (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.153, p.296; R23-11 XSD REMOTING-TECHNOLOGY, atp.Status="removed").

The R23-11 XSD group (AUTOSAR_00052.xsd, l.98270) orders NAME then VERSION; writeRemotingTechnology
must emit that order and call writeARObject once. The element is aggregated by
ApplicationEndpoint.remotingTechnology (XSD l.3450) — the dispatch is exercised here.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import RemotingTechnology, RemotingTechnologyEnum
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import SocketAddress
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    return ARXMLWriterR4_0_3()


@pytest.fixture
def parser():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    return ARXMLParser()


class MockParent(ARObject):
    def __init__(self):
        super().__init__()


def _technology(name_token, version):
    obj = RemotingTechnology()
    enum = RemotingTechnologyEnum()
    enum.setValue(name_token)
    obj.setName(enum)
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String

    value = String()
    value.setValue(version)
    obj.setVersion(value)
    return obj


def _with_ns(element):
    inner = ET.tostring(element).decode("utf-8")
    return ET.fromstring(f"<AUTOSAR xmlns='{NS}'>{inner}</AUTOSAR>")[0]


class TestWriteRemotingTechnology:
    def test_write_all_fields(self, writer):
        parent = ET.Element("APPLICATION-ENDPOINT")
        writer.writeRemotingTechnology(parent, _technology("AR--CLIENT--SERVER", "1.0"))

        el = parent.find("REMOTING-TECHNOLOGY")
        assert el is not None
        assert el.find("NAME").text == "AR--CLIENT--SERVER"
        assert el.find("VERSION").text == "1.0"

    def test_write_empty_omits_optional_tags(self, writer):
        parent = ET.Element("APPLICATION-ENDPOINT")
        writer.writeRemotingTechnology(parent, RemotingTechnology())

        el = parent.find("REMOTING-TECHNOLOGY")
        assert el is not None
        assert el.find("NAME") is None
        assert el.find("VERSION") is None

    def test_write_xsd_order(self, writer):
        parent = ET.Element("APPLICATION-ENDPOINT")
        writer.writeRemotingTechnology(parent, _technology("SOMEIP", "2.0"))

        el = parent.find("REMOTING-TECHNOLOGY")
        assert [child.tag for child in el] == ["NAME", "VERSION"]

    def test_write_base_attributes(self, writer):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String

        obj = RemotingTechnology()
        checksum = String()
        checksum.setValue("5")
        obj.setChecksum(checksum)
        timestamp = DateTime()
        timestamp.setValue("2025-04-04T00:00:00Z")
        obj.setTimestamp(timestamp)
        parent = ET.Element("APPLICATION-ENDPOINT")
        writer.writeRemotingTechnology(parent, obj)

        el = parent.find("REMOTING-TECHNOLOGY")
        assert el.attrib["S"] == "5"
        assert el.attrib["T"] == "2025-04-04T00:00:00Z"

    def test_write_application_endpoint_dispatch(self, writer):
        address = SocketAddress(MockParent(), "SA1")
        endpoint = address.createApplicationEndpoint("AEP1")
        endpoint.setRemotingTechnology(_technology("SOMEIP", "3.0"))
        parent = ET.Element("SOCKET-ADDRESS")
        writer.writeSocketAddressApplicationEndpoint(parent, address)

        el = parent.find("APPLICATION-ENDPOINT/REMOTING-TECHNOLOGY")
        assert el is not None
        assert el.find("NAME").text == "SOMEIP"
        assert el.find("VERSION").text == "3.0"


class TestRemotingTechnologyRoundTrip:
    def test_write_read_round_trip(self, writer, parser):
        parent = ET.Element("APPLICATION-ENDPOINT")
        writer.writeRemotingTechnology(parent, _technology("AR--CLIENT--SERVER", "4.0"))

        element = _with_ns(parent.find("REMOTING-TECHNOLOGY"))
        reloaded = RemotingTechnology()
        parser.readRemotingTechnology(element, reloaded)

        assert reloaded.getName().getValue() == "AR--CLIENT--SERVER"
        assert reloaded.getVersion().getValue() == "4.0"
