"""Writer tests for TDEventFrame (Table 3.34)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDEventFrame,
    TDEventFrameTypeEnum,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    RefType,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _build_event():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
    event = TDEventFrame(parent, "Frame1")
    event.setEcuInstanceRef(RefType().setValue("/AUTOSAR/Ecu1").setDest("ECU-INSTANCE"))
    event.setFrameRef(RefType().setValue("/AUTOSAR/Frame").setDest("FRAME"))
    event.setPhysicalChannelRef(RefType().setValue("/AUTOSAR/Channel").setDest("PHYSICAL-CHANNEL"))
    enum = TDEventFrameTypeEnum()
    enum.value = TDEventFrameTypeEnum.FRAME_QUEUED_FOR_TRANSMISSION
    event.setTdEventType(enum)
    return event


class TestWriteTDEventFrame:
    def test_write_full(self):
        event = _build_event()
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrame(parent, event)
        element = parent.find("TD-EVENT-FRAME")
        assert element is not None
        out = ET.tostring(element, encoding="unicode")
        assert "FRAME-REF" in out
        assert "PHYSICAL-CHANNEL-REF" in out
        assert "TD-EVENT-TYPE" in out
        assert "FRAME-QUEUED-FOR-TRANSMISSION" in out

    def test_round_trip(self):
        event = _build_event()
        parent_2 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrame(parent_2, event)
        element = parent_2.find("TD-EVENT-FRAME")
        assert element is not None
        element.set("xmlns", NS)
        reparsed = ET.fromstring(ET.tostring(element, encoding="unicode"))
        read_back = TDEventFrame(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "tmp")
        ARXMLParser().readTDEventFrame(reparsed, read_back)
        assert read_back.getFrameRef().getValue() == "/AUTOSAR/Frame"
        assert read_back.getPhysicalChannelRef().getValue() == "/AUTOSAR/Channel"
        assert read_back.getTdEventType().value == "FRAME-QUEUED-FOR-TRANSMISSION"
        assert read_back.getEcuInstanceRef().getValue() == "/AUTOSAR/Ecu1"

    def test_write_minimal(self):
        AUTOSAR.getInstance().new()
        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        event = TDEventFrame(parent, "Frame1")
        parent_3 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrame(parent_3, event)
        element = parent_3.find("TD-EVENT-FRAME")
        assert element is not None
        out = ET.tostring(element, encoding="unicode")
        assert "TD-EVENT-TYPE" not in out
        assert "FRAME-REF" not in out
