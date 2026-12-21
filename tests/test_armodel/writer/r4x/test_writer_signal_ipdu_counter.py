"""Writer round-trip tests for SignalIPduCounter (legacy; R4.3.1
AUTOSAR_TPS_SystemTemplate.pdf Table 6.22, p.225; R23-11 XSD SIGNAL-I-PDU-COUNTER,
atp.Status="removed").

Serialized through writeSignalIPduCounter; XSD group order (AUTOSAR_00052.xsd,
l.106985) is PDU-COUNTER-SIZE → PDU-COUNTER-START-POSITION → PDU-COUNTER-THRESHOLD.
writeSignalIPduCounter must call writeARObject exactly once for the ARObject level
(S/T). The element nests in I-SIGNAL-I-PDU/PDU-COUNTERS; writeISignalIPdu must emit
that wrapper in XSD order (before PDU-REPLICATIONS).
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    DateTime,
    Integer,
    String,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    SignalIPduCounter,
    SignalIPduReplication,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"

XSD_CHILD_ORDER = [
    "PDU-COUNTER-SIZE",
    "PDU-COUNTER-START-POSITION",
    "PDU-COUNTER-THRESHOLD",
]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<SIGNAL-I-PDU-COUNTER>", "<SIGNAL-I-PDU-COUNTER xmlns='%s'>" % NS, 1))


def _populate(counter: SignalIPduCounter):
    counter.setPduCounterSize(Integer().setValue("8"))
    counter.setPduCounterStartPosition(Integer().setValue("16"))
    counter.setPduCounterThreshold(Integer().setValue("3"))


def _write(counter: SignalIPduCounter) -> ET.Element:
    parent = ET.Element("AR-PACKAGE")
    ARXMLWriterR4_0_3().writeSignalIPduCounter(parent, counter)
    return parent.find("SIGNAL-I-PDU-COUNTER")


class TestWriteSignalIPduCounter:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_empty(self):
        counter = SignalIPduCounter()
        node = _write(counter)

        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        counter = SignalIPduCounter()
        _populate(counter)

        node = _write(counter)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER

    def test_write_full_field_values(self):
        counter = SignalIPduCounter()
        _populate(counter)

        node = _write(counter)
        assert node.find("PDU-COUNTER-SIZE").text == "8"
        assert node.find("PDU-COUNTER-START-POSITION").text == "16"
        assert node.find("PDU-COUNTER-THRESHOLD").text == "3"

    def test_round_trip_full(self):
        counter = SignalIPduCounter()
        _populate(counter)

        node = _write(counter)
        reloaded = SignalIPduCounter()
        ARXMLParser().readSignalIPduCounter(_with_ns(node), reloaded)

        assert reloaded.getPduCounterSize().getValue() == 8
        assert reloaded.getPduCounterStartPosition().getValue() == 16
        assert reloaded.getPduCounterThreshold().getValue() == 3

    def test_round_trip_base_level_attributes(self):
        counter = SignalIPduCounter()
        counter.setChecksum(String().setValue("5"))
        counter.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))

        node = _write(counter)
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"

        reloaded = SignalIPduCounter()
        ARXMLParser().readSignalIPduCounter(_with_ns(node), reloaded)
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_round_trip_empty(self):
        counter = SignalIPduCounter()

        node = _write(counter)
        reloaded = SignalIPduCounter()
        ARXMLParser().readSignalIPduCounter(_with_ns(node), reloaded)

        assert reloaded.getPduCounterSize() is None
        assert reloaded.getPduCounterStartPosition() is None
        assert reloaded.getPduCounterThreshold() is None

    def test_write_isignal_ipdu_pdu_counters_wrapper(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "IPdu1")
        counter = SignalIPduCounter()
        _populate(counter)
        ipdu.setPduCounter(counter)
        replication = SignalIPduReplication()
        replication.setPduReplicationVoting(Integer().setValue("2"))
        ipdu.setPduReplication(replication)
        ipdu.setUnusedBitPattern(Integer().setValue("255"))

        parent = ET.Element("AR-PACKAGE")
        ARXMLWriterR4_0_3().writeISignalIPdu(parent, ipdu)

        node = parent.find("I-SIGNAL-I-PDU")
        wrapper = node.find("PDU-COUNTERS")
        assert wrapper is not None
        child = wrapper.find("SIGNAL-I-PDU-COUNTER")
        assert child is not None
        assert child.find("PDU-COUNTER-SIZE").text == "8"
        tags = [child.tag for child in node]
        assert tags.index("PDU-COUNTERS") < tags.index("PDU-REPLICATIONS") < tags.index("UNUSED-BIT-PATTERN")


class TestSignalIPduCounterDocumentRoundTrip:
    def test_round_trip_in_isignal_ipdu(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        document.schema_location = "http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd"
        pkg = document.createARPackage("Pdus")
        ipdu = pkg.createISignalIPdu("IPdu1")
        counter = SignalIPduCounter()
        _populate(counter)
        ipdu.setPduCounter(counter)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            ipdu_2 = document_2.getARPackages()[0].getReferrableElement("IPdu1", ISignalIPdu)
            assert isinstance(ipdu_2, ISignalIPdu)
            counter_2 = ipdu_2.getPduCounter()
            assert isinstance(counter_2, SignalIPduCounter)
            assert counter_2.getPduCounterSize().getValue() == 8
            assert counter_2.getPduCounterStartPosition().getValue() == 16
            assert counter_2.getPduCounterThreshold().getValue() == 3
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
