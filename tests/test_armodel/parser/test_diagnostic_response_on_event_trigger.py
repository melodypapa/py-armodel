"""Reader tests for DiagnosticResponseOnEventTrigger (abstract legacy class;
R4.3.1 AUTOSAR_TPS_DiagnosticExtractTemplate.pdf Table 5.67, p.128)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import (
    DiagnosticInitialEventStatusEnum,
    DiagnosticResponseOnEventTrigger,
)
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


class ConcreteDiagnosticResponseOnEventTrigger(DiagnosticResponseOnEventTrigger):
    pass


class TestDiagnosticResponseOnEventTriggerReader:
    def test_validation_is_on(self):
        assert ARXMLParser().options["validate"] is not False

    def test_read_initial_event_status_and_ar_object_state(self):
        element = ET.fromstring(
            "<DIAGNOSTIC-DATA-CHANGE-TRIGGER xmlns='%s' S='12345' T='2026-12-28T12:00:00Z'>"
            "<INITIAL-EVENT-STATUS>RETURN-ON-EVENT-CLEARED</INITIAL-EVENT-STATUS>"
            "</DIAGNOSTIC-DATA-CHANGE-TRIGGER>" % NS
        )

        obj = ConcreteDiagnosticResponseOnEventTrigger()
        ARXMLParser().readDiagnosticResponseOnEventTrigger(element, obj)

        assert obj.getInitialEventStatus().getValue() == DiagnosticInitialEventStatusEnum.ENUM_RETURN_ON_EVENT_CLEARED
        assert obj.getChecksum().getValue() == "12345"
        assert obj.getTimestamp().getValue() == "2026-12-28T12:00:00Z"

    def test_read_empty_element_list(self):
        element = ET.fromstring("<DIAGNOSTIC-DTC-CHANGE-TRIGGER xmlns='%s'/>" % NS)

        obj = ConcreteDiagnosticResponseOnEventTrigger()
        ARXMLParser().readDiagnosticResponseOnEventTrigger(element, obj)

        assert obj.getInitialEventStatus() is None
        assert obj.getChecksum() is None
