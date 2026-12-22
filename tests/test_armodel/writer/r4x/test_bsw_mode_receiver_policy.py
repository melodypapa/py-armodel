"""Reader/writer round-trip tests for BswModeReceiverPolicy (Table 5.41).

XSD complexType BSW-MODE-RECEIVER-POLICY (00052 L11089) includes the AR-OBJECT
group + attributeGroup, so the class legitimately carries the ARObject level (S/T).
The reader/writer must call readARObject/writeARObject on the instance or that
level is silently dropped (Rule 0025).
"""

import xml.etree.cElementTree as ET

import pytest

from armodel.models import AUTOSAR, Boolean, BswModeReceiverPolicy, DateTime, RefType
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
    policy = BswModeReceiverPolicy()
    policy.setEnhancedModeApi(Boolean().setValue(True))
    policy.setRequiredModeGroupRef(RefType().setValue("/Pkg/Mg").setDest("MODE-DECLARATION-GROUP-PROTOTYPE"))
    policy.setSupportsAsynchronousModeSwitch(Boolean().setValue(False))
    policy.setTimestamp(DateTime().setValue(TS))
    return policy


def _emit(writer, policy):
    parent = ET.Element("PARENT")
    writer.writeBswModeReceiverPolicy(parent, policy)
    return parent.find("BSW-MODE-RECEIVER-POLICY")


def test_writer_emits_arobject_timestamp(writer):
    assert _emit(writer, _full()).get("T") == TS


def test_incoming_timestamp_is_read(parser):
    element = ET.fromstring(f'<BSW-MODE-RECEIVER-POLICY xmlns="{NS}" T="{TS}"><ENHANCED-MODE-API>true</ENHANCED-MODE-API></BSW-MODE-RECEIVER-POLICY>')
    bsw_mode_receiver_policy_obj = BswModeReceiverPolicy()
    parser.readBswModeReceiverPolicy(element, bsw_mode_receiver_policy_obj)
    policy = bsw_mode_receiver_policy_obj
    assert policy.getTimestamp().getValue() == TS
    assert policy.getEnhancedModeApi().getValue() is True


def test_writer_payload_in_xsd_order(writer):
    child = _emit(writer, _full())
    assert [c.tag for c in child] == ["ENHANCED-MODE-API", "REQUIRED-MODE-GROUP-REF", "SUPPORTS-ASYNCHRONOUS-MODE-SWITCH"]


def test_full_round_trip(writer, parser):
    raw = ET.tostring(_emit(writer, _full())).decode("utf-8")
    element = ET.fromstring(f"<AUTOSAR xmlns='{NS}'>{raw}</AUTOSAR>")[0]
    bsw_mode_receiver_policy_obj_2 = BswModeReceiverPolicy()
    parser.readBswModeReceiverPolicy(element, bsw_mode_receiver_policy_obj_2)
    policy = bsw_mode_receiver_policy_obj_2
    assert policy.getEnhancedModeApi().getValue() is True
    assert policy.getRequiredModeGroupRef().getValue() == "/Pkg/Mg"
    assert policy.getRequiredModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"
    assert policy.getSupportsAsynchronousModeSwitch().getValue() is False
    assert policy.getTimestamp().getValue() == TS
