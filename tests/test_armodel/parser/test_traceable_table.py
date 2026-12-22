import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import TraceableTable
from armodel.parser.arxml_parser import ARXMLParser


class TestTraceableTable:
    def test_read_traceable_table(self):
        element = ET.fromstring(
            '<TRACEABLE-TABLE xmlns="http://autosar.org/schema/r4.0" S="checksum" T="2024-01-01" '
            'UUID="uuid-tt-1" SI="semantic" VIEW="view_a view_b" BREAK="BREAK" KEEP-WITH-PREVIOUS="KEEP">'
            "<SHORT-NAME>tt</SHORT-NAME>"
            '<TRACE-REFS><TRACE-REF DEST="TRACEABLE-TEXT">/pkg/req1</TRACE-REF></TRACE-REFS>'
            '<TABLE><TGROUP COLS="1"><TBODY><ROW /></TBODY></TGROUP></TABLE>'
            "</TRACEABLE-TABLE>"
        )
        traceable_table = TraceableTable(AUTOSAR.getInstance(), "tt")

        ARXMLParser().readTraceableTable(element, traceable_table)

        assert traceable_table.getChecksum().getValue() == "checksum"
        assert traceable_table.getTimestamp().getValue() == "2024-01-01"
        assert traceable_table.getUuid().getValue() == "uuid-tt-1"
        assert traceable_table.getShortName() == "tt"
        assert traceable_table.getSi().getValue() == "semantic"
        assert traceable_table.getView().getValue() == "view_a view_b"
        assert traceable_table.getBreak().getValue() == "BREAK"
        assert traceable_table.getKeepWithPrevious().getValue() == "KEEP"
        assert len(traceable_table.getTraceRefs()) == 1
        assert traceable_table.getTraceRefs()[0].getValue() == "/pkg/req1"
        assert traceable_table.getTraceRefs()[0].getDest() == "TRACEABLE-TEXT"
        assert traceable_table.getTable() is not None
        assert len(traceable_table.getTable().getTgroups()) == 1

    def test_read_traceable_table_without_optional_content(self):
        traceable_table = TraceableTable(AUTOSAR.getInstance(), "tt")

        ARXMLParser().readTraceableTable(
            ET.fromstring('<TRACEABLE-TABLE xmlns="http://autosar.org/schema/r4.0" />'),
            traceable_table,
        )

        assert traceable_table.getSi() is None
        assert traceable_table.getView() is None
        assert traceable_table.getBreak() is None
        assert traceable_table.getKeepWithPrevious() is None
        assert traceable_table.getTraceRefs() == []
        assert traceable_table.getTable() is None

    def test_get_traceable_table(self):
        element = ET.fromstring('<ROOT xmlns="http://autosar.org/schema/r4.0">' "<TRACEABLE-TABLE><SHORT-NAME>tt</SHORT-NAME></TRACEABLE-TABLE>" "</ROOT>")

        traceable_table = ARXMLParser().getTraceableTable(element, "TRACEABLE-TABLE")

        assert traceable_table is not None
        assert traceable_table.getShortName() == "tt"

    def test_get_traceable_table_missing_returns_none(self):
        element = ET.fromstring('<ROOT xmlns="http://autosar.org/schema/r4.0" />')

        assert ARXMLParser().getTraceableTable(element, "TRACEABLE-TABLE") is None


class TestTraceableTableUuidRegistration:
    def test_read_traceable_table_registers_uuid_once(self):
        """readTraceableTable must reach readIdentifiable exactly once (rules 0013.1/0025)."""
        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR

        AUTOSAR.getInstance().clear()
        element = ET.fromstring('<TRACEABLE-TABLE xmlns="http://autosar.org/schema/r4.0" S="checksum" T="2024-01-01" UUID="uuid-tt-dup">' "<SHORT-NAME>tt</SHORT-NAME></TRACEABLE-TABLE>")

        ARXMLParser().readTraceableTable(element, TraceableTable(AUTOSAR.getInstance(), "tt"))

        objects = AUTOSAR.getInstance().getARObjectByUUID("uuid-tt-dup")
        assert len(objects) == 1
        assert objects[0].getUuid().getValue() == "uuid-tt-dup"
