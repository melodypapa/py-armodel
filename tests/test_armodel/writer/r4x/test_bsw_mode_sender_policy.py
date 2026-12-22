"""Reader/writer round-trip tests for BswModeSenderPolicy (Table 5.39).

XSD complexType BSW-MODE-SENDER-POLICY (00052 L11151) includes the AR-OBJECT
group + attributeGroup, so the class legitimately carries the ARObject level (S/T).
The reader/writer must call readARObject/writeARObject on the instance or that
level is silently dropped (Rule 0025).
"""

import xml.etree.cElementTree as ET

import pytest

from armodel.models import AUTOSAR, Boolean, BswModeSenderPolicy, DateTime, PositiveInteger, RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"
TS = "2024-01-01T00:00:00Z"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    return ARXMLWriterR4_0_3()


@pytest.fixture
def parser():
    return ARXMLParser()


def _full():
    policy = BswModeSenderPolicy()
    policy.setEnhancedModeApi(Boolean().setValue(True))
    policy.setProvidedModeGroupRef(RefType().setValue("/Pkg/Mg").setDest("MODE-DECLARATION-GROUP-PROTOTYPE"))
    policy.setQueueLength(PositiveInteger().setValue(3))
    policy.setTimestamp(DateTime().setValue(TS))
    return policy


def _emit(writer, policy):
    parent = ET.Element("PARENT")
    writer.writeBswModeSenderPolicy(parent, policy)
    return parent.find("BSW-MODE-SENDER-POLICY")


def test_writer_emits_arobject_timestamp(writer):
    assert _emit(writer, _full()).get("T") == TS


def test_incoming_timestamp_is_read(parser):
    element = ET.fromstring(f'<BSW-MODE-SENDER-POLICY xmlns="{NS}" T="{TS}"><QUEUE-LENGTH>3</QUEUE-LENGTH></BSW-MODE-SENDER-POLICY>')
    bsw_mode_sender_policy_obj = BswModeSenderPolicy()
    parser.readBswModeSenderPolicy(element, bsw_mode_sender_policy_obj)
    policy = bsw_mode_sender_policy_obj
    assert policy.getTimestamp().getValue() == TS
    assert policy.getQueueLength().getValue() == 3


def test_writer_payload_in_xsd_order(writer):
    child = _emit(writer, _full())
    assert [c.tag for c in child] == ["ENHANCED-MODE-API", "PROVIDED-MODE-GROUP-REF", "QUEUE-LENGTH"]


def test_full_round_trip(writer, parser):
    raw = ET.tostring(_emit(writer, _full())).decode("utf-8")
    element = ET.fromstring(f"<AUTOSAR xmlns='{NS}'>{raw}</AUTOSAR>")[0]
    bsw_mode_sender_policy_obj_2 = BswModeSenderPolicy()
    parser.readBswModeSenderPolicy(element, bsw_mode_sender_policy_obj_2)
    policy = bsw_mode_sender_policy_obj_2
    assert policy.getEnhancedModeApi().getValue() is True
    assert policy.getProvidedModeGroupRef().getValue() == "/Pkg/Mg"
    assert policy.getProvidedModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"
    assert policy.getQueueLength().getValue() == 3
    assert policy.getTimestamp().getValue() == TS
