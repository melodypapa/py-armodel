"""AUTOSAR R26-11 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import IcmpRule
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR26_11(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R26-11."""

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R26-11
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())

    def writeIcmpRule(self, element: ET.Element, rule: Optional[IcmpRule]):
        """
        Writer for AUTOSAR versions:
          - R26-11
        """
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalPositiveInteger(element, "CODE", rule.getCode())
            self.setChildElementOptionalPositiveInteger(element, "TYPE", rule.getType())
