"""AUTOSAR R4.0.3 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import (
    PortPrototypeBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwPin
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ReferenceBase
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import MultilanguageReferrable
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import (
    PortInterfaceBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_0_3(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R4.0.3."""

    def writeFMFeatureModel(self, element, feature_model):
        self.notImplemented("Unsupported FMFeatureModel in release <4.0.3>")

    def writeApplicationErrorMapping(self, element: ET.Element, mapping: ApplicationErrorMapping):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "APPLICATION-ERROR")
            self.writeApplicationErrorMappingContent(child_element, mapping)

    def writePortInterfaceBlueprintMapping(self, element: ET.Element, blueprint_map: PortInterfaceBlueprintMapping):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "PORT-INTERFACE-BLUEPRINT-MAPPING")
        self.writeAtpBlueprintMapping(child_element, blueprint_map)
        self.setChildElementOptionalRefType(child_element, "PORT-INTERFACE-BLUEPRINT-REF", blueprint_map.getPortInterfaceBlueprintRef())
        self.setChildElementOptionalRefType(child_element, "DERIVED-PORT-INTERFACE-REF", blueprint_map.getDerivedPortInterfaceRef())

    def writePortPrototypeBlueprintMapping(self, element: ET.Element, blueprint_map: PortPrototypeBlueprintMapping):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "PORT-PROTOTYPE-BLUEPRINT-MAPPING")
        self.writeAtpBlueprintMapping(child_element, blueprint_map)
        self.setChildElementOptionalRefType(child_element, "PORT-PROTOTYPE-BLUEPRINT-REF", blueprint_map.getPortPrototypeBlueprintRef())
        self.setChildElementOptionalRefType(child_element, "DERIVED-PORT-PROTOTYPE-REF", blueprint_map.getDerivedPortPrototypeRef())

    def writeHwPin(self, parent: ET.Element, hw_pin: HwPin):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0
        """
        if hw_pin is not None:
            child_element = ET.SubElement(parent, "HW-PIN")
            self.writeHwDescriptionEntity(child_element, hw_pin)
            self.setChildElementOptionalIntegerValue(child_element, "PIN-NUMBER", hw_pin.getPinNumber())
            self.writeVariationPoint(child_element, hw_pin.getVariationPoint())

    def writeMultilanguageReferrable(self, element: ET.Element, referrable: MultilanguageReferrable):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R26-11
        """
        self.writeReferrable(element, referrable)
        long_name_value = referrable.getLongName()
        if long_name_value is not None:
            self.setMultilanguageLongName(element, "LONG-NAME", long_name_value)

    def writeReferenceBase(self, element: ET.Element, base: Optional[ReferenceBase]):
        """
        Writer for AUTOSAR versions:
          - R4.0.3
        """
        if base is not None:
            child_element = ET.SubElement(element, "REFERENCE-BASE")
            self.writeARObject(child_element, base)
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", base.getShortLabel())
            self.setChildElementOptionalBooleanValue(child_element, "IS-DEFAULT", base.getIsDefault())
            self.setChildElementOptionalBooleanValue(child_element, "IS-GLOBAL", base.getIsGlobal())
            self.setChildElementOptionalBooleanValue(child_element, "BASE-IS-THIS-PACKAGE", base.getBaseIsThisPackage())
            global_elements = base.getGlobalElements()
            if len(global_elements) > 0:
                elements_tag = ET.SubElement(child_element, "GLOBAL-ELEMENTS")
                for global_element in global_elements:
                    self.setChildElementOptionalLiteral(elements_tag, "GLOBAL-ELEMENT", global_element)
            self.setChildElementOptionalRefType(child_element, "PACKAGE-REF", base.getPackageRef())
