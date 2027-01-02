"""AUTOSAR R3.2.2 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import NvDataPortAnnotation
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import NvDataInterface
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

    def writeNvDataInterface(self, element: ET.Element, interface: NvDataInterface):
        """
        Writer for AUTOSAR versions:
          - R3.2.2, R3.2.3
        """
        self.logger.debug("Write NvDataInterface %s", interface.getShortName())
        child_element = ET.SubElement(element, "NV-DATA-INTERFACE")
        self.writeIdentifiable(child_element, interface)
        self.setChildElementOptionalBooleanValue(child_element, "IS-SERVICE", interface.getIsService())
        nv_datas = interface.getNvDatas()
        if len(nv_datas) > 0:
            nv_datas_tag = ET.SubElement(child_element, "NV-DATAS")
            for nv_data in nv_datas:
                data_tag = ET.SubElement(nv_datas_tag, "DATA-ELEMENT-PROTOTYPE")
                self.setShortName(data_tag, nv_data.getShortName())
