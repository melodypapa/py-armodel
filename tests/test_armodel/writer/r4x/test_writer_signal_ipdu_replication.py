"""Writer round-trip tests for SignalIPduReplication (legacy; R4.3.1
AUTOSAR_TPS_SystemTemplate.pdf Table 6.23, p.225; R23-11 XSD SIGNAL-I-PDU-REPLICATION,
atp.Status="removed").

Serialized through writeSignalIPduReplication; XSD group order (AUTOSAR_00052.xsd,
l.107035) is PDU-REPLICATION-VOTING then REPLICA-PDUS-REFS (wrapper of
REPLICA-PDUS-REF). writeSignalIPduReplication must call writeARObject exactly once for
the ARObject level (S/T, UUID). The element nests in I-SIGNAL-I-PDU/PDU-REPLICATIONS;
writeISignalIPdu must emit that wrapper in XSD order (before UNUSED-BIT-PATTERN).
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    DateTime,
    Integer,
    RefType,
    String,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    SignalIPduReplication,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"

XSD_CHILD_ORDER = [
    "PDU-REPLICATION-VOTING",
    "REPLICA-PDUS-REFS",
]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<SIGNAL-I-PDU-REPLICATION>", "<SIGNAL-I-PDU-REPLICATION xmlns='%s'>" % NS, 1))


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("I-SIGNAL-I-PDU")
    ref.setValue(value)
    return ref


def _populate(replication: SignalIPduReplication):
    replication.setPduReplicationVoting(Integer().setValue("2"))
    replication.addReplicaPdusRef(_ref("/Pdu1"))
    replication.addReplicaPdusRef(_ref("/Pdu2"))


def _write(replication: SignalIPduReplication) -> ET.Element:
    parent = ET.Element("AR-PACKAGE")
    ARXMLWriterR4_0_3().writeSignalIPduReplication(parent, replication)
    return parent.find("SIGNAL-I-PDU-REPLICATION")


class TestWriteSignalIPduReplication:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_empty(self):
        replication = SignalIPduReplication()
        node = _write(replication)

        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        replication = SignalIPduReplication()
        _populate(replication)

        node = _write(replication)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER

    def test_write_full_field_values(self):
        replication = SignalIPduReplication()
        _populate(replication)

        node = _write(replication)
        assert node.find("PDU-REPLICATION-VOTING").text == "2"
        refs_node = node.find("REPLICA-PDUS-REFS")
        refs = refs_node.findall("REPLICA-PDUS-REF")
        assert [ref.text for ref in refs] == ["/Pdu1", "/Pdu2"]
        assert all(ref.attrib["DEST"] == "I-SIGNAL-I-PDU" for ref in refs)

    def test_round_trip_full(self):
        replication = SignalIPduReplication()
        _populate(replication)

        node = _write(replication)
        reloaded = SignalIPduReplication()
        ARXMLParser().readSignalIPduReplication(_with_ns(node), reloaded)

        assert reloaded.getPduReplicationVoting().getValue() == 2
        assert [ref.getValue() for ref in reloaded.getReplicaPdusRefs()] == ["/Pdu1", "/Pdu2"]

    def test_round_trip_base_level_attributes(self):
        replication = SignalIPduReplication()
        replication.setChecksum(String().setValue("5"))
        replication.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))

        node = _write(replication)
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"

        reloaded = SignalIPduReplication()
        ARXMLParser().readSignalIPduReplication(_with_ns(node), reloaded)
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_round_trip_empty(self):
        replication = SignalIPduReplication()

        node = _write(replication)
        reloaded = SignalIPduReplication()
        ARXMLParser().readSignalIPduReplication(_with_ns(node), reloaded)

        assert reloaded.getPduReplicationVoting() is None
        assert reloaded.getReplicaPdusRefs() == []

    def test_write_isignal_ipdu_pdu_replications_wrapper(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "IPdu1")
        replication = SignalIPduReplication()
        _populate(replication)
        ipdu.setPduReplication(replication)
        ipdu.setUnusedBitPattern(Integer().setValue("255"))

        parent = ET.Element("AR-PACKAGE")
        ARXMLWriterR4_0_3().writeISignalIPdu(parent, ipdu)

        node = parent.find("I-SIGNAL-I-PDU")
        wrapper = node.find("PDU-REPLICATIONS")
        assert wrapper is not None
        child = wrapper.find("SIGNAL-I-PDU-REPLICATION")
        assert child is not None
        assert child.find("PDU-REPLICATION-VOTING").text == "2"
        # XSD order: PDU-REPLICATIONS must precede UNUSED-BIT-PATTERN
        tags = [child.tag for child in node]
        assert tags.index("PDU-REPLICATIONS") < tags.index("UNUSED-BIT-PATTERN")


class TestSignalIPduReplicationDocumentRoundTrip:
    def test_round_trip_in_isignal_ipdu(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        document.schema_location = "http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd"
        pkg = document.createARPackage("Pdus")
        ipdu = pkg.createISignalIPdu("IPdu1")
        replication = SignalIPduReplication()
        _populate(replication)
        ipdu.setPduReplication(replication)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            ipdu_2 = document_2.getARPackages()[0].getReferrableElement("IPdu1", ISignalIPdu)
            assert isinstance(ipdu_2, ISignalIPdu)
            replication_2 = ipdu_2.getPduReplication()
            assert isinstance(replication_2, SignalIPduReplication)
            assert replication_2.getPduReplicationVoting().getValue() == 2
            assert [ref.getValue() for ref in replication_2.getReplicaPdusRefs()] == ["/Pdu1", "/Pdu2"]
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
