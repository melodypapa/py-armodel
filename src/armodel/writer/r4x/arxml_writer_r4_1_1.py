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
            self.setChildElementOptionalRefTypeList(child_element, "FEATURE-REF", feature_model.getFeatureRefs())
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
            self.setChildElementOptionalRefTypeList(child_element, "GLOBAL-IN-PACKAGE-REF", base.getGlobalInPackageRefs())
            global_elements = base.getGlobalElements()
            if len(global_elements) > 0:
                elements_tag = ET.SubElement(child_element, "GLOBAL-ELEMENTS")
                for global_element in global_elements:
                    self.setChildElementOptionalLiteral(elements_tag, "GLOBAL-ELEMENT", global_element)
            self.setChildElementOptionalRefType(child_element, "PACKAGE-REF", base.getPackageRef())
