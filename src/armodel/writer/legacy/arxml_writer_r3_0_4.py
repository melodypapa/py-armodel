"""AUTOSAR R3.0.4 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import PackageableElement
from armodel.writer.legacy.arxml_writer_r3_0_3 import ARXMLWriterR3_0_3


class ARXMLWriterR3_0_4(ARXMLWriterR3_0_3):
    """Writer for AUTOSAR R3.0.4."""

    def writePackageableElement(self, parent: ET.Element, packageable_element: PackageableElement):
        """
        Writer for AUTOSAR versions:
          - R3.0.4
        """
        self.writeIdentifiable(parent, packageable_element)
