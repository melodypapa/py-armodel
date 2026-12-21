"""Reader tests for TraceableText."""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import TraceableText
from armodel.parser.arxml_parser import ARXMLParser


class TestTraceableTextReader:
    def test_read_traceable_text_populates_text_and_trace_refs(self):
        element = ET.fromstring(
            "<ROOT xmlns='http://autosar.org/schema/r4.0'>"
            "<TRACE>"
            "<SHORT-NAME>REQ-1</SHORT-NAME>"
            "<P><L-1 L='EN'>requirement text</L-1></P>"
            "<TRACE-REFS><TRACE-REF BASE='AUTOSAR' DEST='TRACEABLE-TEXT'>/REQ/BASE</TRACE-REF></TRACE-REFS>"
            "</TRACE>"
            "</ROOT>"
        )

        traceable_text = TraceableText(AUTOSAR.getInstance(), "REQ-1")
        parser = ARXMLParser()
        parser.readTraceableText(parser.find(element, "TRACE"), traceable_text)

        assert isinstance(traceable_text, TraceableText)
        assert traceable_text.getShortName() == "REQ-1"
        assert traceable_text.getText().getPs()[0].getL1s()[0].getValue() == "requirement text"
        assert traceable_text.getTraceRefs()[0].getValue() == "/REQ/BASE"
        assert traceable_text.getTraceRefs()[0].getBase() == "AUTOSAR"
        assert traceable_text.getTraceRefs()[0].getDest() == "TRACEABLE-TEXT"

    def test_read_traceable_text_reads_identifiable_state_once(self):
        """readTraceableText must reach readIdentifiable exactly once (rules 0013.1/0025)."""
        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR

        AUTOSAR.getInstance().clear()
        element = ET.fromstring(
            "<ROOT xmlns='http://autosar.org/schema/r4.0'>"
            "<TRACE S='checksum-tt' T='2024-01-01' UUID='uuid-tt-reg'>"
            "<SHORT-NAME>REQ-2</SHORT-NAME>"
            "<P><L-1 L='EN'>requirement text</L-1></P>"
            "</TRACE>"
            "</ROOT>"
        )

        traceable_text = TraceableText(AUTOSAR.getInstance(), "REQ-2")
        parser = ARXMLParser()
        parser.readTraceableText(parser.find(element, "TRACE"), traceable_text)

        assert traceable_text.getChecksum().getValue() == "checksum-tt"
        assert traceable_text.getTimestamp().getValue() == "2024-01-01"
        assert traceable_text.getUuid().getValue() == "uuid-tt-reg"
        assert len(AUTOSAR.getInstance().getARObjectByUUID("uuid-tt-reg")) == 1
