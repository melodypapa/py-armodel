"""AUTOSAR R3.1.2 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import PackageableElement
from armodel.writer.legacy.arxml_writer_r3_1_1 import ARXMLWriterR3_1_1


class ARXMLWriterR3_1_2(ARXMLWriterR3_1_1):
    """Writer for AUTOSAR R3.1.2."""

    def writePackageableElement(self, parent: ET.Element, packageable_element: PackageableElement):
        """
        Writer for AUTOSAR versions:
          - R3.1.2
        """
        self.writeIdentifiable(parent, packageable_element)
