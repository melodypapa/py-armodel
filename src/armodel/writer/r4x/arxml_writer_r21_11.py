"""AUTOSAR R21-11 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import DiagnosticDataChangeTrigger, DiagnosticResponseOnEventTrigger
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.writer.r4x.arxml_writer_r20_11 import ARXMLWriterR20_11


class ARXMLWriterR21_11(ARXMLWriterR20_11):
    """Writer for AUTOSAR R21-11."""

    def writeDiagnosticResponseOnEventTrigger(self, element: ET.Element, trigger: DiagnosticResponseOnEventTrigger):
        """
        Writer for AUTOSAR versions:
          - R21-11 - R26-11
        """
        if trigger is not None:
            self.writeARObject(element, trigger)
            # DIAGNOSTIC-RESPONSE-ON-EVENT-TRIGGER is atp.Status="removed"; skip all members silently (Rule 0044).

    def writeDiagnosticDataChangeTrigger(self, element: ET.Element, trigger: DiagnosticDataChangeTrigger):
        """
        Writer for AUTOSAR versions:
          - R21-11 - R26-11
        """
        if trigger is not None:
            child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-CHANGE-TRIGGER")
            self.writeDiagnosticResponseOnEventTrigger(child_element, trigger)
            # DIAGNOSTIC-DATA-CHANGE-TRIGGER is atp.Status="removed"; skip all members silently (Rule 0044).

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R21-11
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
