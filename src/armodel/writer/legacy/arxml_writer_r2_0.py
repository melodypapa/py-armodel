"""AUTOSAR R2.0 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.writer.legacy.base_arxml_writer_legacy import BaseARXMLWriterLegacy


class ARXMLWriterR2_0(BaseARXMLWriterLegacy):
    """Writer for AUTOSAR R2.0."""

    def writeAUTOSAR(self, element: ET.Element, document: AUTOSAR):
        """
        Writer for AUTOSAR versions:
          - R2.0
        """
        self.writeARObject(element, document)
        self.writeTopLevelARPackages(element, document.getARPackages())
