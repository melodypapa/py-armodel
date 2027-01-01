"""AUTOSAR R2.1.18 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import DataPrototype
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0


class ARXMLWriterR2_1_18(ARXMLWriterR2_0):
    """Writer for AUTOSAR R2.1.18."""

    def writeAUTOSAR(self, element: ET.Element, document: AUTOSAR):
        """
        Writer for AUTOSAR versions:
          - R2.1.18 - R3.2.3
        """
        self.writeARObject(element, document)
        self.writeAdminData(element, document.getAdminData())
        self.writeTopLevelARPackages(element, document.getARPackages())

    def writeDataPrototype(self, element: ET.Element, prototype: DataPrototype):
        """
        Writer for AUTOSAR versions:
          - R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        self.writeIdentifiable(element, prototype)
        self.setSwDataDefProps(element, "SW-DATA-DEF-PROPS", prototype.getSwDataDefProps())

    def writeApplicationErrorMapping(self, element: ET.Element, mapping: ApplicationErrorMapping):
        """
        Writer for AUTOSAR versions:
          - R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        if mapping is not None:
            wrapper = ET.SubElement(element, "APPLICATION-ERRORS")
            error_element = ET.SubElement(wrapper, "APPLICATION-ERROR-MAPPING")
            self.writeApplicationErrorMappingContent(error_element, mapping)
