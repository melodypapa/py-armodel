"""Writer tests for the Std inline text element."""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String, UriString
from armodel.models.M2.MSR.Documentation.BlockElements import Url
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Std
from armodel.models.M2.MSR.Documentation.TextModel.SingleLanguageData import SingleLanguageLongName
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

STD_MEMBERS = ("SUBTITLE", "STATE", "DATE", "URL", "POSITION")
TIMESTAMP = "2024-01-01T00:00:00+00:00"


class TestStdWriter:
    def test_write_std_emits_all_child_elements_in_sequence_order(self):
        std = Std(AUTOSAR.getInstance(), "STD")
        std.setDate(DateTime().setValue("2026-09-12"))
        std.setPosition(String().setValue("section 1"))
        std.setState(String().setValue("final"))
        std.setSubtitle(String().setValue("standard"))
        std.setUrl(Url().setValue(UriString().setValue("https://example.com/std")))
        parent = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setStd(parent, "STD", std)

        written = parent.find("STD")
        assert written is not None
        assert written.attrib == {}
        assert [child.tag for child in written if child.tag in STD_MEMBERS] == ["SUBTITLE", "STATE", "DATE", "URL", "POSITION"]
        assert written.find("SUBTITLE").text == "standard"
        assert written.find("STATE").text == "final"
        assert written.find("DATE").text == "2026-09-12"
        assert written.find("URL").text == "https://example.com/std"
        assert written.find("POSITION").text == "section 1"

    def test_write_std_omits_absent_members(self):
        std = Std(AUTOSAR.getInstance(), "STD")
        std.setState(String().setValue("final"))
        parent = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setStd(parent, "STD", std)

        written = parent.find("STD")
        assert [child.tag for child in written if child.tag in STD_MEMBERS] == ["STATE"]

    def test_write_std_omits_none(self):
        parent = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setStd(parent, "STD", None)

        assert parent.find("STD") is None

    def test_write_read_r26_11_roundtrip_preserves_members_and_base(self):
        std = Std(AUTOSAR.getInstance(), "STD")
        std.setDate(DateTime().setValue("2026-09-12"))
        std.setPosition(String().setValue("section 1"))
        std.setState(String().setValue("final"))
        std.setSubtitle(String().setValue("standard"))
        std.setUrl(Url().setValue(UriString().setValue("https://example.com/std")))
        std.setLongName1(SingleLanguageLongName().setMixedString("Standard"))
        std.setTimestamp(DateTime().setValue(TIMESTAMP))
        parent = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setStd(parent, "STD", std)

        written = parent.find("STD")
        assert [child.tag for child in written if child.tag in STD_MEMBERS] == list(STD_MEMBERS)
        wrapped = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0">%s</PARENT>' % ET.tostring(written, encoding="unicode"))
        parser = ARXMLParser()
        std_element = parser.find(wrapped, "STD")
        reparsed = Std(AUTOSAR.getInstance(), parser.getShortName(std_element))
        parser.readStd(std_element, reparsed)

        assert reparsed.getShortName() == "STD"
        assert reparsed.getTimestamp().getValue() == TIMESTAMP
        assert reparsed.getLongName1().getMixedString() == "Standard"
        assert reparsed.getSubtitle().getValue() == "standard"
        assert reparsed.getState().getValue() == "final"
        assert reparsed.getDate().getValue() == "2026-09-12"
        assert reparsed.getUrl().getValue().getText() == "https://example.com/std"
        assert reparsed.getPosition().getValue() == "section 1"
