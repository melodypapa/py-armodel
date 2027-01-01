"""Abstract base for the AUTOSAR 2.x and 3.x (legacy-namespace) ARXML writers."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    BooleanValue,
    ConfigReferenceValue,
    Container,
    EnumerationValue,
    FloatValue,
    FunctionNameValue,
    InstanceReferenceValue,
    IntegerValue,
    LinkerSymbolValue,
    ModuleConfiguration,
    ParameterValue,
    ReferenceValue,
    StringValue,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARPackage
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ApplicationErrorMapping,
    ClientServerArrayTypeMapping,
    ClientServerRecordTypeMapping,
    ClientServerToSignalGroupMapping,
)
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg
from armodel.writer.base.arxml_writer import ARXMLWriter


class BaseARXMLWriterLegacy(ARXMLWriter):
    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterLegacy:
            raise TypeError("BaseARXMLWriterLegacy is an abstract class.")
        super().__init__(options)

    def writeIdentifiable(self, element: ET.Element, identifiable: Identifiable):
        """
        Writer for AUTOSAR versions:
          - R2.0, R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5
        """
        self.writeARObject(element, identifiable)
        self.setShortName(element, identifiable.getShortName())
        self.setShortNameFragments(element, "SHORT-NAME-FRAGMENTS", identifiable.getShortNameFragments())
        long_name_value = identifiable.getLongName()
        if long_name_value is not None:
            self.setMultilanguageLongName(element, "LONG-NAME", long_name_value)
        self.setElementOptionalStringAttrib(element, "UUID", identifiable.getUuid())
        self.setMultiLanguageOverviewParagraph(element, "DESC", identifiable.getDesc())
        self.setChildElementOptionalCategoryString(element, "CATEGORY", identifiable.getCategory())
        self.writeAdminData(element, identifiable.getAdminData())

    def writeSdgCaption(self, element: ET.Element, sdg: Sdg):
        """
        Writer for AUTOSAR versions:
          - R2.0, R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        caption = sdg.getSdgCaption()
        if caption is not None:
            child_element = ET.SubElement(element, "SDG-CAPTION")
            self.writeARObject(child_element, caption)
            self.setShortName(child_element, caption.getShortName())
            self.setShortNameFragments(child_element, "SHORT-NAME-FRAGMENTS", caption.getShortNameFragments())
            long_name_value = caption.getLongName()
            if long_name_value is not None:
                self.setMultilanguageLongName(child_element, "LONG-NAME", long_name_value)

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
            self.setChildElementOptionalEnumValue(child_element, "IMPLEMENTATION-CONFIG-VARIANT", module_configuration.getImplementationConfigVariant())
            self.setChildElementOptionalRefType(child_element, "MODULE-DESCRIPTION-REF", module_configuration.getModuleDescriptionRef())
            containers = module_configuration.getContainers()
            if len(containers) > 0:
                wrapper_element = ET.SubElement(child_element, "CONTAINERS")
                for container in containers:
                    self.writeContainer(wrapper_element, container)
            self.writeVariationPointCapable(child_element, module_configuration)

    def writeParameterValue(self, element: ET.Element, param_value: ParameterValue):
        """Write the R3.2.3 abstract ParameterValue members (DEFINITION-REF without a forced DEST attribute)."""
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", param_value.getDefinitionRef())

    def writeIntegerValue(self, element: ET.Element, integer_value: IntegerValue):
        """Write an R3.2.3 <INTEGER-VALUE> element (Table 3.34): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "INTEGER-VALUE")
        self.writeParameterValue(child_element, integer_value)
        self.setChildElementOptionalIntegerValue(child_element, "VALUE", integer_value.getValue())

    def writeBooleanValue(self, element: ET.Element, boolean_value: BooleanValue):
        """Write an R3.2.3 <BOOLEAN-VALUE> element (Table 3.33): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "BOOLEAN-VALUE")
        self.writeParameterValue(child_element, boolean_value)
        self.setChildElementOptionalBooleanValue(child_element, "VALUE", boolean_value.getValue())

    def writeFloatValue(self, element: ET.Element, float_value: FloatValue):
        """Write an R3.2.3 <FLOAT-VALUE> element (Table 3.35): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "FLOAT-VALUE")
        self.writeParameterValue(child_element, float_value)
        self.setChildElementOptionalFloatValue(child_element, "VALUE", float_value.getValue())

    def writeStringValue(self, element: ET.Element, string_value: StringValue):
        """Write an R3.2.3 <STRING-VALUE> element (Table 3.36): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "STRING-VALUE")
        self.writeParameterValue(child_element, string_value)
        self.setChildElementOptionalString(child_element, "VALUE", string_value.getValue())

    def writeLinkerSymbolValue(self, element: ET.Element, linker_symbol_value: LinkerSymbolValue):
        """Write an R3.2.3 <LINKER-SYMBOL-VALUE> element (Table 3.37): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "LINKER-SYMBOL-VALUE")
        self.writeParameterValue(child_element, linker_symbol_value)
        self.setChildElementOptionalString(child_element, "VALUE", linker_symbol_value.getValue())

    def writeFunctionNameValue(self, element: ET.Element, function_name_value: FunctionNameValue):
        """Write an R3.2.3 <FUNCTION-NAME-VALUE> element (Table 3.38): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "FUNCTION-NAME-VALUE")
        self.writeParameterValue(child_element, function_name_value)
        self.setChildElementOptionalString(child_element, "VALUE", function_name_value.getValue())

    def writeEnumerationValue(self, element: ET.Element, enumeration_value: EnumerationValue):
        """Write an R3.2.3 <ENUMERATION-VALUE> element (Table 3.39): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "ENUMERATION-VALUE")
        self.writeParameterValue(child_element, enumeration_value)
        self.setChildElementOptionalString(child_element, "VALUE", enumeration_value.getValue())

    def writeReferenceValue(self, element: ET.Element, reference_value: ReferenceValue):
        """Write an R3.2.3 <REFERENCE-VALUE> element (Table 3.41): DEFINITION-REF followed by VALUE-REF."""
        child_element = ET.SubElement(element, "REFERENCE-VALUE")
        self.writeConfigReferenceValue(child_element, reference_value)
        self.setChildElementOptionalRefType(child_element, "VALUE-REF", reference_value.getValueRef())

    def writeInstanceReferenceValue(self, element: ET.Element, instance_reference_value: InstanceReferenceValue):
        """Write an R3.2.3 <INSTANCE-REFERENCE-VALUE> element (Table 3.42): DEFINITION-REF followed by VALUE-IREF (CONTEXT-REF* then VALUE-REF)."""
        child_element = ET.SubElement(element, "INSTANCE-REFERENCE-VALUE")
        self.writeConfigReferenceValue(child_element, instance_reference_value)
        iref = instance_reference_value.getValueIRef()
        if iref is not None:
            value_iref_element = ET.SubElement(child_element, "VALUE-IREF")
            for ref in iref.getContextElementRefs():
                self.setChildElementOptionalRefType(value_iref_element, "CONTEXT-REF", ref)
            self.setChildElementOptionalRefType(value_iref_element, "VALUE-REF", iref.getTargetRef())

    def writeContainer(self, element: ET.Element, container: Container):
        """Write an R3.2.3 <CONTAINER> element (Table 3.31): SHORT-NAME, DEFINITION-REF, PARAMETER-VALUES, REFERENCE-VALUES, SUB-CONTAINERS."""
        if container is not None:
            child_element = ET.SubElement(element, "CONTAINER")
            self.writeIdentifiable(child_element, container)
            self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", container.getDefinitionRef())
            param_values = container.getParameterValues()
            if len(param_values) > 0:
                wrapper_element = ET.SubElement(child_element, "PARAMETER-VALUES")
                for param_value in param_values:
                    if isinstance(param_value, BooleanValue):
                        self.writeBooleanValue(wrapper_element, param_value)
                    elif isinstance(param_value, EnumerationValue):
                        self.writeEnumerationValue(wrapper_element, param_value)
                    elif isinstance(param_value, FloatValue):
                        self.writeFloatValue(wrapper_element, param_value)
                    elif isinstance(param_value, FunctionNameValue):
                        self.writeFunctionNameValue(wrapper_element, param_value)
                    elif isinstance(param_value, LinkerSymbolValue):
                        self.writeLinkerSymbolValue(wrapper_element, param_value)
                    elif isinstance(param_value, IntegerValue):
                        self.writeIntegerValue(wrapper_element, param_value)
                    elif isinstance(param_value, StringValue):
                        self.writeStringValue(wrapper_element, param_value)
                    else:
                        self.notImplemented("Unsupported Container parameter value <%s>" % type(param_value))
            reference_values = container.getReferenceValues()
            if len(reference_values) > 0:
                wrapper_element = ET.SubElement(child_element, "REFERENCE-VALUES")
                for reference_value in reference_values:
                    if isinstance(reference_value, ReferenceValue):
                        self.writeReferenceValue(wrapper_element, reference_value)
                    elif isinstance(reference_value, InstanceReferenceValue):
                        self.writeInstanceReferenceValue(wrapper_element, reference_value)
                    else:
                        self.notImplemented("Unsupported Container reference value <%s>" % type(reference_value))
            sub_containers = container.getSubContainers()
            if len(sub_containers) > 0:
                wrapper_element = ET.SubElement(child_element, "SUB-CONTAINERS")
                for sub_container in sub_containers:
                    self.writeContainer(wrapper_element, sub_container)

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            application_error = mapping.getApplicationError()
            if application_error is not None:
                self.writeApplicationErrorMapping(child_element, application_error)
            client_id = mapping.getClientID()
            if client_id is not None:
                self.writeClientIdMapping(child_element, client_id)
            composite_mappings = mapping.getCompositeTypeMappings()
            if len(composite_mappings) > 0:
                wrapper = ET.SubElement(child_element, "COMPOSITE-TYPE-MAPPINGS")
                for type_mapping in composite_mappings:
                    if isinstance(type_mapping, ClientServerArrayTypeMapping):
                        self.writeClientServerArrayTypeMapping(wrapper, type_mapping)
                    elif isinstance(type_mapping, ClientServerRecordTypeMapping):
                        self.writeClientServerRecordTypeMapping(wrapper, type_mapping)
                    else:
                        self.notImplemented("Unsupported CompositeTypeMapping %s" % type(type_mapping))
            empty_signal = mapping.getEmptySignal()
            if empty_signal is not None:
                self.writeEmptySignalMapping(child_element, empty_signal)
            mapped_operation = mapping.getMappedOperationIRef()
            if mapped_operation is not None:
                operation_element = ET.SubElement(child_element, "MAPPED-OPERATION-IREF")
                self.writeOperationInSystemInstanceRefContent(operation_element, mapped_operation)
            primitive_mappings = mapping.getPrimitiveTypeMappings()
            if len(primitive_mappings) > 0:
                wrapper = ET.SubElement(child_element, "PRIMITIVE-TYPE-MAPPINGS")
                for primitive_mapping in primitive_mappings:
                    self.writeClientServerPrimitiveTypeMapping(wrapper, primitive_mapping)
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
            sequence_counter = mapping.getSequenceCounter()
            if sequence_counter is not None:
                self.writeSequenceCounterMapping(child_element, sequence_counter)

    def writeFMFeatureModel(self, element, feature_model):
        message = "Unsupported FMFeatureModel in legacy releases"
        self.notImplemented(message)

    def writeApplicationErrorMapping(self, element: ET.Element, mapping: ApplicationErrorMapping):
        self.notImplemented("Unsupported ApplicationErrorMapping in release <%s>" % self._release_label())

    def writeHwElement(self, element: ET.Element, hw_element):
        """
        Writer for AUTOSAR versions:
          - R2.0, R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        if hw_element is not None:
            ET.SubElement(element, "HW-ELEMENT")

    def writeARPackages(self, element: ET.Element, pkgs):
        if len(pkgs) > 0:
            child_element = ET.SubElement(element, "SUB-PACKAGES")
            for pkg in pkgs:
                if isinstance(pkg, ARPackage):
                    self.writeARPackage(child_element, pkg)
                else:
                    self.notImplemented("Unsupported ARPackage <%s>" % type(pkg))

    def writeARPackage(self, element: ET.Element, pkg: ARPackage):
        """
        Writer for AUTOSAR versions:
          - R2.0 - R3.2.3
        """
        self.logger.debug("Write ARPackage %s", pkg.getFullName())
        child_element = ET.SubElement(element, "AR-PACKAGE")

        self.writeIdentifiable(child_element, pkg)
        self.writeARPackageElements(child_element, pkg)
        self.writeARPackages(child_element, pkg.getARPackages())
