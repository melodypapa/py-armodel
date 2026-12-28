"""AUTOSAR 4.2.1 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import DiagnosticResponseOnEventTrigger
from armodel.writer.r4x.arxml_writer_r4_1_3 import ARXMLWriterR4_1_3


class ARXMLWriterR4_2_1(ARXMLWriterR4_1_3):
    """Writer for AUTOSAR 4.2.1."""

    def writeDiagnosticResponseOnEventTrigger(self, element: ET.Element, trigger: DiagnosticResponseOnEventTrigger):
        """
        Writer for AUTOSAR versions:
          - R4.2.1 - R20-11
        """
        if trigger is not None:
            self.writeARObject(element, trigger)
            self.setChildElementOptionalStringValue(element, "INITIAL-EVENT-STATUS", trigger.getInitialEventStatus())
