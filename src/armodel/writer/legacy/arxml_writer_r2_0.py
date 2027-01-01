"""AUTOSAR R2.0 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import IoHwAbstractionServerAnnotation
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import DataPrototype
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

    def writeDataPrototype(self, element: ET.Element, prototype: DataPrototype):
        """
        Writer for AUTOSAR versions:
          - R2.0
        """
        self.writeIdentifiable(element, prototype)

    def writeIoHwAbstractionServerAnnotation(self, element: ET.Element, annotation: IoHwAbstractionServerAnnotation):
        """
        Writer for AUTOSAR versions:
          - R2.0, R2.1.18, R2.1.20
        """
        child_element = ET.SubElement(element, "IO-HW-ABSTRACTION-SERVER-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
        self.setMultidimensionalTime(child_element, "AGE", annotation.getAge())
        self.setChildElementOptionalFloatValue(child_element, "BSW-RESOLUTION", annotation.getBswResolution())
        self.setChildElementOptionalLiteral(child_element, "FILTERING-DEBOUNCING", annotation.getFilteringDebouncing())
        self.setChildElementOptionalLiteral(child_element, "PULSE-TEST", annotation.getPulseTest())
