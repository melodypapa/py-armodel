"""AUTOSAR R3.2.2 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import NvDataPortAnnotation
from armodel.writer.legacy.arxml_writer_r3_2_1 import ARXMLWriterR3_2_1


class ARXMLWriterR3_2_2(ARXMLWriterR3_2_1):
    """Writer for AUTOSAR R3.2.2."""

    def writeNvDataPortAnnotation(self, element: ET.Element, annotation: NvDataPortAnnotation):
        """
        Writer for AUTOSAR versions:
          - R3.2.2, R3.2.3
        """
        child_element = ET.SubElement(element, "NV-DATA-PORT-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
