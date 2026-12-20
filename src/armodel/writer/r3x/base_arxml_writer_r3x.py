"""Abstract base for the AUTOSAR 3.x ARXML writers."""

import xml.etree.cElementTree as ET

from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import ConfigReferenceValue, ModuleConfiguration
from armodel.writer.base.arxml_writer import ARXMLWriter


class BaseARXMLWriterR3x(ARXMLWriter):
    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterR3x:
            raise TypeError("BaseARXMLWriterR3x is an abstract class.")
        super().__init__(options)

    def writeConfigReferenceValue(self, element: ET.Element, config_reference_value: ConfigReferenceValue):
        """Write the R3.2.3 abstract ConfigReferenceValue members (S/T, DEFINITION-REF without a forced DEST attribute)."""
        self.writeARObject(element, config_reference_value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", config_reference_value.getDefinitionRef())

    def writeModuleConfiguration(self, element: ET.Element, module_configuration: ModuleConfiguration):
        """Write an R3.2.3 <MODULE-CONFIGURATION> element (Table 3.30): DEFINITION-REF, IMPLEMENTATION-CONFIG-VARIANT, MODULE-DESCRIPTION-REF, CONTAINERS."""
        if module_configuration is not None:
            child_element = ET.SubElement(element, "MODULE-CONFIGURATION")
            self.writeIdentifiable(child_element, module_configuration)
            self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", module_configuration.getDefinitionRef())
            self.setChildElementOptionalLiteral(child_element, "IMPLEMENTATION-CONFIG-VARIANT", module_configuration.getImplementationConfigVariant())
            self.setChildElementOptionalRefType(child_element, "MODULE-DESCRIPTION-REF", module_configuration.getModuleDescriptionRef())
            containers = module_configuration.getContainers()
            if len(containers) > 0:
                wrapper_element = ET.SubElement(child_element, "CONTAINERS")
                for container in containers:
                    self.writeContainer(wrapper_element, container)
