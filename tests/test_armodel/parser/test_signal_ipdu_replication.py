"""Parser tests for SignalIPduReplication (legacy; R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.23, p.225; R23-11 XSD SIGNAL-I-PDU-REPLICATION, atp.Status="removed").

The R23-11 XSD group (AUTOSAR_00052.xsd, l.107035) carries PDU-REPLICATION-VOTING
(INTEGER) then REPLICA-PDUS-REFS (a wrapper of REPLICA-PDUS-REF). readSignalIPduReplication
must call readARObject exactly once for the ARObject level (S/T, UUID). The element is
nested in I-SIGNAL-I-PDU/PDU-REPLICATIONS, so readISignalIPdu must dispatch to it and
populate the Rule 0019 legacy combine member ISignalIPdu.pduReplication.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    SignalIPduReplication,
)
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestReadSignalIPduReplication:
    def test_read_full(self):
        xml = f"""<SIGNAL-I-PDU-REPLICATION xmlns='{NS}' UUID='{UUID_VALUE}'>
            <PDU-REPLICATION-VOTING>2</PDU-REPLICATION-VOTING>
            <REPLICA-PDUS-REFS>
                <REPLICA-PDUS-REF DEST='I-SIGNAL-I-PDU'>/Pdu1</REPLICA-PDUS-REF>
                <REPLICA-PDUS-REF DEST='I-SIGNAL-I-PDU'>/Pdu2</REPLICA-PDUS-REF>
            </REPLICA-PDUS-REFS>
        </SIGNAL-I-PDU-REPLICATION>"""
        replication = SignalIPduReplication()
        ARXMLParser().readSignalIPduReplication(ET.fromstring(xml), replication)

        assert replication.getPduReplicationVoting().getValue() == 2
        refs = replication.getReplicaPdusRefs()
        assert [ref.getValue() for ref in refs] == ["/Pdu1", "/Pdu2"]
        assert all(ref.getDest() == "I-SIGNAL-I-PDU" for ref in refs)

    def test_read_base_level_attributes(self):
        xml = f"""<SIGNAL-I-PDU-REPLICATION xmlns='{NS}' S='5' T='2025-04-04T00:00:00Z'/>"""
        replication = SignalIPduReplication()
        ARXMLParser().readSignalIPduReplication(ET.fromstring(xml), replication)

        assert replication.getChecksum().getValue() == "5"
        assert replication.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_read_minimal(self):
        element = ET.fromstring(f"<SIGNAL-I-PDU-REPLICATION xmlns='{NS}'/>")
        replication = SignalIPduReplication()
        ARXMLParser().readSignalIPduReplication(element, replication)

        assert replication.getPduReplicationVoting() is None
        assert replication.getReplicaPdusRefs() == []

    def test_read_from_isignal_ipdu_dispatch(self):
        xml = f"""<I-SIGNAL-I-PDU xmlns='{NS}'><SHORT-NAME>IPdu1</SHORT-NAME>
            <PDU-REPLICATIONS>
                <SIGNAL-I-PDU-REPLICATION>
                    <PDU-REPLICATION-VOTING>3</PDU-REPLICATION-VOTING>
                    <REPLICA-PDUS-REFS>
                        <REPLICA-PDUS-REF DEST='I-SIGNAL-I-PDU'>/Replica1</REPLICA-PDUS-REF>
                    </REPLICA-PDUS-REFS>
                </SIGNAL-I-PDU-REPLICATION>
            </PDU-REPLICATIONS>
        </I-SIGNAL-I-PDU>"""
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "IPdu1")
        ARXMLParser().readISignalIPdu(ET.fromstring(xml), ipdu)

        replication = ipdu.getPduReplication()
        assert isinstance(replication, SignalIPduReplication)
        assert replication.getPduReplicationVoting().getValue() == 3
        assert [ref.getValue() for ref in replication.getReplicaPdusRefs()] == ["/Replica1"]
