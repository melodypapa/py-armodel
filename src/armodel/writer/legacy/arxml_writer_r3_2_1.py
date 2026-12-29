"""AUTOSAR R3.2.1 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.writer.legacy.arxml_writer_r3_1_5 import ARXMLWriterR3_1_5


class ARXMLWriterR3_2_1(ARXMLWriterR3_1_5):
    """Writer for AUTOSAR R3.2.1."""

    def writeIdentifiable(self, element: ET.Element, identifiable: Identifiable):
        """
        Writer for AUTOSAR versions:
          - R3.2.1, R3.2.2, R3.2.3
        """
        super().writeIdentifiable(element, identifiable)
        self.setDocumentationBlock(element, "INTRODUCTION", identifiable.getIntroduction())
