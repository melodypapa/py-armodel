"""AUTOSAR R25-11 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ReferenceBase
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11


class ARXMLWriterR25_11(ARXMLWriterR24_11):
    """Writer for AUTOSAR R25-11."""

    def writeReferenceBase(self, element: ET.Element, base: Optional[ReferenceBase]):
        """
        Writer for AUTOSAR versions:
          - R25-11 - R26-11
        """
        if base is not None:
            child_element = ET.SubElement(element, "REFERENCE-BASE")
            self.writeARObject(child_element, base)
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", base.getShortLabel())
            if base.getIsDefault() is not None:
                self._handle_removed_member("ReferenceBase", "IS-DEFAULT")
            if base.getIsGlobal() is not None:
                self._handle_removed_member("ReferenceBase", "IS-GLOBAL")
            if base.getBaseIsThisPackage() is not None:
                self._handle_removed_member("ReferenceBase", "BASE-IS-THIS-PACKAGE")
            global_in_package_refs = base.getGlobalInPackageRefs()
            if len(global_in_package_refs) > 0:
                refs_tag = ET.SubElement(child_element, "GLOBAL-IN-PACKAGE-REFS")
                for ref in global_in_package_refs:
                    self.setChildElementOptionalRefType(refs_tag, "GLOBAL-IN-PACKAGE-REF", ref)
            global_elements = base.getGlobalElements()
            if len(global_elements) > 0:
                elements_tag = ET.SubElement(child_element, "GLOBAL-ELEMENTS")
                for global_element in global_elements:
                    self.setChildElementOptionalLiteral(elements_tag, "GLOBAL-ELEMENT", global_element)
            self.setChildElementOptionalRefType(child_element, "PACKAGE-REF", base.getPackageRef())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R25-11
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
