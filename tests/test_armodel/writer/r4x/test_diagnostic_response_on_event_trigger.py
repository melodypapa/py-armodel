"""Writer activation tests for DiagnosticResponseOnEventTrigger (abstract legacy class;
R4.3.1 AUTOSAR_TPS_DiagnosticExtractTemplate.pdf Table 5.67, p.128; R23-11 XSD
DIAGNOSTIC-RESPONSE-ON-EVENT-TRIGGER, atp.Status="removed" since R21-11).

The group's only element, INITIAL-EVENT-STATUS, is active in R4.2.1 - R20-11 and
inherits atp.Status="removed" in R21-11 - R26-11, where it is skipped silently
(Rule 0044). Writer activation is additive opt-in on R4.2.1 - R26-11 (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import (
    DiagnosticInitialEventStatusEnum,
    DiagnosticResponseOnEventTrigger,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_1_3 import ARXMLWriterR4_1_3
from armodel.writer.r4x.arxml_writer_r4_2_1 import ARXMLWriterR4_2_1
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2
from armodel.writer.r4x.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r4_4_0 import ARXMLWriterR4_4_0
from armodel.writer.r4x.arxml_writer_r19_03 import ARXMLWriterR19_03
from armodel.writer.r4x.arxml_writer_r19_11 import ARXMLWriterR19_11
from armodel.writer.r4x.arxml_writer_r20_11 import ARXMLWriterR20_11
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

ACTIVE_WRITERS = (
    ARXMLWriterR4_2_1,
    ARXMLWriterR4_2_2,
    ARXMLWriterR4_3_0,
    ARXMLWriterR4_3_1,
    ARXMLWriterR4_4_0,
    ARXMLWriterR19_03,
    ARXMLWriterR19_11,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
ACTIVE_MEMBER_WRITERS = ACTIVE_WRITERS[:8]
INACTIVE_WRITERS = (ARXMLWriterR4_0_3, ARXMLWriterR4_1_3)


class ConcreteDiagnosticResponseOnEventTrigger(DiagnosticResponseOnEventTrigger):
    pass


def _populated_trigger() -> ConcreteDiagnosticResponseOnEventTrigger:
    obj = ConcreteDiagnosticResponseOnEventTrigger()
    obj.setChecksum(String().setValue("12345"))
    obj.setTimestamp(DateTime().setValue("2026-12-28T12:00:00Z"))
    obj.setInitialEventStatus(DiagnosticInitialEventStatusEnum().setValue(DiagnosticInitialEventStatusEnum.ENUM_RETURN_ON_EVENT_CLEARED))
    return obj


class TestDiagnosticResponseOnEventTriggerWriter:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_2_1().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_active_releases_write_initial_event_status(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeDiagnosticResponseOnEventTrigger(parent, _populated_trigger())

        assert parent.attrib["S"] == "12345"
        assert parent.attrib["T"] == "2026-12-28T12:00:00Z"
        assert parent.find("INITIAL-EVENT-STATUS").text == "RETURN-ON-EVENT-CLEARED"

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS[8:])
    def test_removed_releases_skip_initial_event_status_silently(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeDiagnosticResponseOnEventTrigger(parent, _populated_trigger())

        assert parent.attrib["S"] == "12345"
        assert parent.attrib["T"] == "2026-12-28T12:00:00Z"
        assert parent.find("INITIAL-EVENT-STATUS") is None

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS)
    def test_unset_initial_event_status_writes_no_element(self, writer_cls):
        parent = ET.Element("PARENT")
        obj = ConcreteDiagnosticResponseOnEventTrigger()
        writer_cls().writeDiagnosticResponseOnEventTrigger(parent, obj)

        assert parent.find("INITIAL-EVENT-STATUS") is None

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        with pytest.raises(NotImplementedError, match="Unsupported DiagnosticResponseOnEventTrigger"):
            writer_cls().writeDiagnosticResponseOnEventTrigger(ET.Element("PARENT"), _populated_trigger())

    def test_writer_docstrings_list_release_spans(self):
        assert "R4.2.1 - R20-11" in ARXMLWriterR4_2_1.writeDiagnosticResponseOnEventTrigger.__doc__
        assert "R21-11 - R26-11" in ARXMLWriterR21_11.writeDiagnosticResponseOnEventTrigger.__doc__
