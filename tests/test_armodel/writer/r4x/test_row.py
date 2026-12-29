import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import NameTokens, String
from armodel.models.M2.MSR.Documentation.BlockElements import Entry, Row
from armodel.models.M2.MSR.Documentation.BlockElements.OasisExchangeTable import TableSeparatorString, ValignEnum
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import ChapterEnumBreak
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestRow:
    def test_write_row(self):
        row = Row()
        row.setChecksum(String().setValue("checksum"))
        row.setTimestamp(String().setValue("timestamp"))
        row.setSi(NameTokens().setValue("row-view"))
        row.setBreak(ChapterEnumBreak().setValue(ChapterEnumBreak.BREAK))
        row.setRowsep(TableSeparatorString().setValue("1"))
        row.setValign(ValignEnum().setValue(ValignEnum.MIDDLE))
        row.addEntry(Entry()).addEntry(Entry())
        parent = ET.Element("PARENT")

        ARXMLWriterR4_0_3().writeRow(parent, row)
        element = parent.find("ROW")
        assert element is not None

        assert element.attrib["S"] == "checksum"
        assert element.attrib["T"] == "timestamp"
        assert element.attrib["SI"] == "row-view"
        assert element.attrib["BREAK"] == "BREAK"
        assert element.attrib["ROWSEP"] == "1"
        assert element.attrib["VALIGN"] == "MIDDLE"
        assert [child.tag for child in element] == ["ENTRY", "ENTRY"]

    def test_write_row_without_optional_content(self):
        parent_2 = ET.Element("PARENT")

        ARXMLWriterR4_0_3().writeRow(parent_2, Row())
        element = parent_2.find("ROW")
        assert element is not None

        assert element.attrib == {}
        assert list(element) == []
