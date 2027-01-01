"""Reader tests for StructuredReq ref-list helper (R26-11 CP DiagnosticExtractTemplate Table 4.156, p.172)."""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq
from armodel.parser.arxml_parser import ARXMLParser


class TestStructuredReqReader:
    def test_get_child_element_optional_ref_type_list_absent_wrapper(self):
        parser = ARXMLParser()
        assert parser.getChildElementOptionalRefTypeList(ET.fromstring("<ROOT/>"), "TESTED-ITEM-REF") == []
        assert parser.getChildElementOptionalRefTypeList(ET.fromstring("<ROOT><TESTED-ITEM-REFS/></ROOT>"), "TESTED-ITEM-REF") == []

    def test_get_child_element_optional_ref_type_list_uses_plural_wrapper(self):
        parser = ARXMLParser()
        xml = (
            '<ROOT xmlns="http://autosar.org/schema/r4.0"><TESTED-ITEM-REFS>'
            '<TESTED-ITEM-REF DEST="TRACEABLE" BASE="AUTOSAR">/P/T1</TESTED-ITEM-REF>'
            '<TESTED-ITEM-REF DEST="TRACEABLE">/P/T2</TESTED-ITEM-REF>'
            "</TESTED-ITEM-REFS></ROOT>"
        )
        refs = parser.getChildElementOptionalRefTypeList(ET.fromstring(xml), "TESTED-ITEM-REF")
        assert [(r.getValue(), r.getDest(), r.getBase()) for r in refs] == [("/P/T1", "TRACEABLE", "AUTOSAR"), ("/P/T2", "TRACEABLE", None)]

    def test_read_structured_req_tested_item_refs(self):
        AUTOSAR.getInstance().new()
        pkg = AUTOSAR.getInstance().createARPackage("P")
        req = StructuredReq(pkg, "R")
        xml = (
            '<STRUCTURED-REQ xmlns="http://autosar.org/schema/r4.0"><SHORT-NAME>R</SHORT-NAME>'
            '<TESTED-ITEM-REFS><TESTED-ITEM-REF DEST="TRACEABLE">/P/T</TESTED-ITEM-REF></TESTED-ITEM-REFS>'
            "</STRUCTURED-REQ>"
        )
        ARXMLParser().readStructuredReq(ET.fromstring(xml), req)
        assert [(r.getValue(), r.getDest()) for r in req.getTestedItemRefs()] == [("/P/T", "TRACEABLE")]
