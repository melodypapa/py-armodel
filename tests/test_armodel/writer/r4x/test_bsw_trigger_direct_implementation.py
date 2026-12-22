"""Reader/writer round-trip tests for BswTriggerDirectImplementation (Table 5.38).

XSD complexType BSW-TRIGGER-DIRECT-IMPLEMENTATION (00052 L12837) includes the
AR-OBJECT group + attributeGroup, so the class legitimately carries the ARObject
level (S/T). The reader/writer must call readARObject/writeARObject on the instance
or that level is silently dropped (Rule 0025).
"""

import xml.etree.cElementTree as ET

import pytest

from armodel.models import AUTOSAR, BswTriggerDirectImplementation, DateTime, Identifier, NameToken, RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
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
    impl = BswTriggerDirectImplementation()
    impl.setCat2Isr(Identifier().setValue("Isr2"))
    impl.setMasteredTriggerRef(RefType().setValue("/Pkg/Trig").setDest("TRIGGER"))
    impl.setTask(Identifier().setValue("TaskA"))
    impl.setTimestamp(DateTime().setValue(TS))
    vp = VariationPoint()
    vp.setShortLabel(NameToken().setValue("VP"))
    impl.setVariationPoint(vp)
    return impl


def _emit(writer, impl):
    parent = ET.Element("PARENT")
    writer.writeBswTriggerDirectImplementation(parent, impl)
    return parent.find("BSW-TRIGGER-DIRECT-IMPLEMENTATION")


def test_writer_emits_arobject_timestamp(writer):
    child = _emit(writer, _full())
    assert child.get("T") == TS


def test_writer_emits_payload_in_xsd_order(writer):
    child = _emit(writer, _full())
    assert [c.tag for c in child] == ["CAT-2-ISR", "MASTERED-TRIGGER-REF", "TASK", "VARIATION-POINT"]


def test_writer_empty_case(writer):
    child = _emit(writer, BswTriggerDirectImplementation())
    assert child.attrib == {}
    assert len(child) == 0


def test_incoming_timestamp_is_read(parser):
    element = ET.fromstring(f'<BSW-TRIGGER-DIRECT-IMPLEMENTATION xmlns="{NS}" T="{TS}"><TASK>TaskA</TASK></BSW-TRIGGER-DIRECT-IMPLEMENTATION>')
    bsw_trigger_direct_implementation_obj = BswTriggerDirectImplementation()
    parser.readBswTriggerDirectImplementation(element, bsw_trigger_direct_implementation_obj)
    impl = bsw_trigger_direct_implementation_obj
    assert impl.getTimestamp().getValue() == TS
    assert impl.getTask().getValue() == "TaskA"


def test_full_round_trip(writer, parser):
    raw = ET.tostring(_emit(writer, _full())).decode("utf-8")
    element = ET.fromstring(f"<AUTOSAR xmlns='{NS}'>{raw}</AUTOSAR>")[0]
    bsw_trigger_direct_implementation_obj_2 = BswTriggerDirectImplementation()
    parser.readBswTriggerDirectImplementation(element, bsw_trigger_direct_implementation_obj_2)
    impl = bsw_trigger_direct_implementation_obj_2
    assert impl.getCat2Isr().getValue() == "Isr2"
    assert impl.getMasteredTriggerRef().getValue() == "/Pkg/Trig"
    assert impl.getMasteredTriggerRef().getDest() == "TRIGGER"
    assert impl.getTask().getValue() == "TaskA"
    assert impl.getTimestamp().getValue() == TS
