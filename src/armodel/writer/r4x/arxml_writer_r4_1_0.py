"""AUTOSAR 4.1.0 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ReferenceBase
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_1_0(BaseARXMLWriterR4x):
    """Writer for AUTOSAR 4.1.0."""

    def writeReferenceBase(self, element: ET.Element, base: Optional[ReferenceBase]):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R21-11
        """
        if base is not None:
            child_element = ET.SubElement(element, "REFERENCE-BASE")
            self.writeARObject(child_element, base)
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", base.getShortLabel())
            self.setChildElementOptionalBooleanValue(child_element, "IS-DEFAULT", base.getIsDefault())
            self.setChildElementOptionalBooleanValue(child_element, "IS-GLOBAL", base.getIsGlobal())
            self.setChildElementOptionalBooleanValue(child_element, "BASE-IS-THIS-PACKAGE", base.getBaseIsThisPackage())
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
