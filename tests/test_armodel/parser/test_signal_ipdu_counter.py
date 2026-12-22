"""Parser tests for SignalIPduCounter (legacy; R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.22, p.225; R23-11 XSD SIGNAL-I-PDU-COUNTER, atp.Status="removed").

The R23-11 XSD group (AUTOSAR_00052.xsd, l.106985) carries PDU-COUNTER-SIZE,
PDU-COUNTER-START-POSITION, PDU-COUNTER-THRESHOLD (all INTEGER) in that order.
readSignalIPduCounter must call readARObject exactly once for the ARObject level
(S/T). The element nests in I-SIGNAL-I-PDU/PDU-COUNTERS, so readISignalIPdu must
dispatch to it and populate the Rule 0019 legacy combine member ISignalIPdu.pduCounter.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    SignalIPduCounter,
)
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestReadSignalIPduCounter:
    def test_read_full(self):
        xml = f"""<SIGNAL-I-PDU-COUNTER xmlns='{NS}'>
            <PDU-COUNTER-SIZE>8</PDU-COUNTER-SIZE>
            <PDU-COUNTER-START-POSITION>16</PDU-COUNTER-START-POSITION>
            <PDU-COUNTER-THRESHOLD>3</PDU-COUNTER-THRESHOLD>
        </SIGNAL-I-PDU-COUNTER>"""
        counter = SignalIPduCounter()
        ARXMLParser().readSignalIPduCounter(ET.fromstring(xml), counter)

        assert counter.getPduCounterSize().getValue() == 8
        assert counter.getPduCounterStartPosition().getValue() == 16
        assert counter.getPduCounterThreshold().getValue() == 3

    def test_read_base_level_attributes(self):
        xml = f"""<SIGNAL-I-PDU-COUNTER xmlns='{NS}' S='5' T='2025-04-04T00:00:00Z'/>"""
        counter = SignalIPduCounter()
        ARXMLParser().readSignalIPduCounter(ET.fromstring(xml), counter)

        assert counter.getChecksum().getValue() == "5"
        assert counter.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_read_minimal(self):
        element = ET.fromstring(f"<SIGNAL-I-PDU-COUNTER xmlns='{NS}'/>")
        counter = SignalIPduCounter()
        ARXMLParser().readSignalIPduCounter(element, counter)

        assert counter.getPduCounterSize() is None
        assert counter.getPduCounterStartPosition() is None
        assert counter.getPduCounterThreshold() is None

    def test_read_from_isignal_ipdu_dispatch(self):
        xml = f"""<I-SIGNAL-I-PDU xmlns='{NS}'><SHORT-NAME>IPdu1</SHORT-NAME>
            <PDU-COUNTERS>
                <SIGNAL-I-PDU-COUNTER>
                    <PDU-COUNTER-SIZE>8</PDU-COUNTER-SIZE>
                    <PDU-COUNTER-THRESHOLD>2</PDU-COUNTER-THRESHOLD>
                </SIGNAL-I-PDU-COUNTER>
            </PDU-COUNTERS>
        </I-SIGNAL-I-PDU>"""
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "IPdu1")
        ARXMLParser().readISignalIPdu(ET.fromstring(xml), ipdu)

        counter = ipdu.getPduCounter()
        assert isinstance(counter, SignalIPduCounter)
        assert counter.getPduCounterSize().getValue() == 8
        assert counter.getPduCounterStartPosition() is None
        assert counter.getPduCounterThreshold().getValue() == 2
