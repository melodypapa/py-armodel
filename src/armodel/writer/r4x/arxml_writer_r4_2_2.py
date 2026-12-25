"""AUTOSAR 4.2.2 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_2_2(BaseARXMLWriterR4x):
    """Writer for AUTOSAR 4.2.2."""

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R4.2.2
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
