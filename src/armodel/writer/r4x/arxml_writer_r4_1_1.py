"""AUTOSAR 4.1.1 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import FMFeatureModel, ReferenceBase
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class ARXMLWriterR4_1_1(ARXMLWriterR4_0_3):
    """Writer for AUTOSAR 4.1.1."""

    def writeFMFeatureModel(self, element: ET.Element, feature_model: Optional[FMFeatureModel]):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R26-11
        """
        if feature_model is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-MODEL")
            self.writeIdentifiable(child_element, feature_model)
            refs = feature_model.getFeatureRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "FEATURE-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "FEATURE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "ROOT-REF", feature_model.getRootRef())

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
