"""Writer tests for TDHeaderIdRange (Table 3.38)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDHeaderIdRange,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Integer,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _build_range():
    rng = TDHeaderIdRange()
    rng.setMaxHeaderId(Integer().setValue("10"))
    rng.setMinHeaderId(Integer().setValue("5"))
    return rng


class TestWriteTDHeaderIdRange:
    def test_write_full(self):
        rng = _build_range()
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDHeaderIdRange(parent, rng)
        element = parent.find("TD-HEADER-ID-RANGE")
        assert element is not None
        out = ET.tostring(element, encoding="unicode")
        assert "MAX-HEADER-ID" in out
        assert "MIN-HEADER-ID" in out
        assert "10" in out
        assert "5" in out

    def test_round_trip(self):
        rng = _build_range()
        parent_2 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDHeaderIdRange(parent_2, rng)
        element = parent_2.find("TD-HEADER-ID-RANGE")
        assert element is not None
        element.set("xmlns", NS)
        reparsed = ET.fromstring(ET.tostring(element, encoding="unicode"))
        read_back = TDHeaderIdRange()
        ARXMLParser().readTDHeaderIdRange(reparsed, read_back)
        assert read_back.getMaxHeaderId().getValue() == 10
        assert read_back.getMinHeaderId().getValue() == 5

    def test_write_minimal(self):
        rng = TDHeaderIdRange()
        parent_3 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDHeaderIdRange(parent_3, rng)
        element = parent_3.find("TD-HEADER-ID-RANGE")
        assert element is not None
        out = ET.tostring(element, encoding="unicode")
        assert "MAX-HEADER-ID" not in out
        assert "MIN-HEADER-ID" not in out
