"""Reader tests for DiagnosticDataChangeTrigger (R4.3.1 Table 5.68, p.128)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import (
    DiagnosticDataChangeTrigger,
    DiagnosticInitialEventStatusEnum,
)
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


class TestDiagnosticDataChangeTriggerReader:
    def test_validation_is_on(self):
        assert ARXMLParser().options["validate"] is not False

    def test_read_data_identifier_ref_and_inherited_state(self):
        element = ET.fromstring(
            "<DIAGNOSTIC-DATA-CHANGE-TRIGGER xmlns='%s' S='12345' T='2026-12-28T12:00:00Z'>"
            "<INITIAL-EVENT-STATUS>RETURN-ON-EVENT-CLEARED</INITIAL-EVENT-STATUS>"
            "<DATA-IDENTIFIER-REF DEST='DIAGNOSTIC-DATA-IDENTIFIER'>DiagnosticDataIdentifiers/MyDid</DATA-IDENTIFIER-REF>"
            "</DIAGNOSTIC-DATA-CHANGE-TRIGGER>" % NS
        )

        obj = DiagnosticDataChangeTrigger()
        ARXMLParser().readDiagnosticDataChangeTrigger(element, obj)

        assert obj.getDataIdentifierRef().getValue() == "DiagnosticDataIdentifiers/MyDid"
        assert obj.getDataIdentifierRef().getDest() == "DIAGNOSTIC-DATA-IDENTIFIER"
        assert obj.getInitialEventStatus().getValue() == DiagnosticInitialEventStatusEnum.ENUM_RETURN_ON_EVENT_CLEARED
        assert obj.getChecksum().getValue() == "12345"
        assert obj.getTimestamp().getValue() == "2026-12-28T12:00:00Z"

    def test_read_empty_element(self):
        element = ET.fromstring("<DIAGNOSTIC-DATA-CHANGE-TRIGGER xmlns='%s'/>" % NS)

        obj = DiagnosticDataChangeTrigger()
        ARXMLParser().readDiagnosticDataChangeTrigger(element, obj)

        assert obj.getDataIdentifierRef() is None
        assert obj.getInitialEventStatus() is None
        assert obj.getChecksum() is None
