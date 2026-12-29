"""AUTOSAR R19-03 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign.ComGrant import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.writer.r4x.arxml_writer_r4_4_0 import ARXMLWriterR4_4_0


class ARXMLWriterR19_03(ARXMLWriterR4_4_0):
    """Writer for AUTOSAR R19-03."""

    def writeComFindServiceGrant(self, element: ET.Element, grant: ComFindServiceGrant):
        """
        Writer for AUTOSAR versions:
          - R19-03 - R22-11
        """
        if grant is not None:
            child_element = ET.SubElement(element, "COM-FIND-SERVICE-GRANT")
            self.writeIdentifiable(child_element, grant)
            self.setChildElementOptionalRefType(child_element, "DESIGN-REF", grant.getDesignRef())
            self.setChildElementOptionalRefType(child_element, "SERVICE-INSTANCE-REF", grant.getServiceInstanceRef())
            self.writeVariationPointCapable(child_element, grant)

    def writeComFindServiceGrantDesign(self, element: ET.Element, design: ComFindServiceGrantDesign):
        """
        Writer for AUTOSAR versions:
          - R19-03 - R22-11
        """
        if design is not None:
            child_element = ET.SubElement(element, "COM-FIND-SERVICE-GRANT-DESIGN")
            self.writeARElement(child_element, design)
            self.writeRPortPrototypeInExecutableInstanceRef(child_element, design.getRequiredServicePortIRef())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R19-03
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
