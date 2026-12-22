"""Writer tests for MsrQueryArg (AUTOSAR_FO_TPS_GenericStructureTemplate, Table 9.86)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, NameToken, String
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryArg
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

TIMESTAMP = "2024-01-01T00:00:00+00:00"


def _build_arg() -> MsrQueryArg:
    arg = MsrQueryArg().setArg(String().setValue("v1")).setSi(NameToken().setValue("a1"))
    arg.setTimestamp(DateTime().setValue(TIMESTAMP))
    return arg


def _parse(element: ET.Element) -> MsrQueryArg:
    written = element.find("MSR-QUERY-ARG")
    assert written is not None
    written.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
    parser = ARXMLParser()
    msr_query_arg = MsrQueryArg()
    parser.readMsrQueryArg(ET.fromstring(ET.tostring(written, encoding="unicode")), msr_query_arg)
    return msr_query_arg


class TestMsrQueryArgWriter:
    def test_write_msr_query_arg_emits_text_and_si_attribute(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().writeMsrQueryArg(element, _build_arg())

        written = element.find("MSR-QUERY-ARG")
        assert written is not None
        assert written.text == "v1"
        assert written.attrib["SI"] == "a1"
        assert list(written) == []

    def test_write_msr_query_arg_empty_omits_text_and_si(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().writeMsrQueryArg(element, MsrQueryArg())

        written = element.find("MSR-QUERY-ARG")
        assert written is not None
        assert written.text is None
        assert "SI" not in written.attrib
        assert list(written) == []

    def test_msr_query_arg_write_read_roundtrip(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeMsrQueryArg(element, _build_arg())

        result = _parse(element)

        assert result.getArg().getValue() == "v1"
        assert result.getSi().getValue() == "a1"
        assert result.getTimestamp().getValue() == TIMESTAMP

    def test_msr_query_arg_arobject_level_round_trips(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeMsrQueryArg(element, _build_arg())

        assert element.find("MSR-QUERY-ARG").attrib["T"] == TIMESTAMP

    def test_incoming_wire_is_read(self):
        element = ET.fromstring('<MSR-QUERY-ARG xmlns="http://autosar.org/schema/r4.0" T="2024-01-01T00:00:00+00:00" SI="a1">v1</MSR-QUERY-ARG>')

        msr_query_arg_obj = MsrQueryArg()
        ARXMLParser().readMsrQueryArg(element, msr_query_arg_obj)
        result = msr_query_arg_obj

        assert result.getArg().getValue() == "v1"
        assert result.getSi().getValue() == "a1"
        assert result.getTimestamp().getValue() == TIMESTAMP
