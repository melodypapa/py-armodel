"""AUTOSAR R4.0.3 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import (
    PortPrototypeBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwPin
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import PackageableElement, ReferenceBase
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import MultilanguageReferrable
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import (
    PortInterfaceBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    DelegatedPortAnnotation,
    IoHwAbstractionServerAnnotation,
    NvDataPortAnnotation,
    ReceiverAnnotation,
    SenderAnnotation,
    SenderReceiverAnnotation,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import InvalidationPolicy, NvDataInterface, PortInterface, PortInterfaceMapping, SenderReceiverInterface
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq, TraceableText
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_0_3(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R4.0.3."""

    def setSwDataDefProps(self, element: ET.Element, key: str, props: Optional[SwDataDefProps]):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            sw_data_def_props_variants_tag = ET.SubElement(child_element, "SW-DATA-DEF-PROPS-VARIANTS")
            conditional_tag = ET.SubElement(sw_data_def_props_variants_tag, "SW-DATA-DEF-PROPS-CONDITIONAL")
            self.setChildElementOptionalEnumValue(conditional_tag, "DISPLAY-PRESENTATION", props.getDisplayPresentation())
            self.setChildElementOptionalFloatValue(conditional_tag, "STEP-SIZE", props.getStepSize())
            self.setSwValueBlockSizeMults(conditional_tag, "SW-VALUE-BLOCK-SIZE-MULTS", props.getSwValueBlockSizeMults())
            self.setAnnotations(conditional_tag, "ANNOTATIONS", props.getAnnotations())
            self.setChildElementOptionalRefType(conditional_tag, "SW-ADDR-METHOD-REF", props.getSwAddrMethodRef())
            self.setChildElementOptionalLiteral(conditional_tag, "SW-ALIGNMENT", props.getSwAlignment())
            self.setChildElementOptionalRefType(conditional_tag, "BASE-TYPE-REF", props.getBaseTypeRef())
            self.writeSwBitRepresentation(conditional_tag, props.getSwBitRepresentation())
            self.setChildElementOptionalEnumValue(conditional_tag, "SW-CALIBRATION-ACCESS", props.getSwCalibrationAccess())
            self.setChildElementOptionalNumericalValue(conditional_tag, "SW-VALUE-BLOCK-SIZE", props.getSwValueBlockSize())
            self.writeSwCalprmAxisSet(conditional_tag, props.getSwCalprmAxisSet())
            self.writeSwTextProps(conditional_tag, props.getSwTextProps())
            self.writeSwComparisonVariables(conditional_tag, props.getSwComparisonVariables())
            self.setChildElementOptionalRefType(conditional_tag, "COMPU-METHOD-REF", props.getCompuMethodRef())
            self.setChildElementOptionalRefType(conditional_tag, "DATA-CONSTR-REF", props.getDataConstrRef())
            self.writeSwDataDependency(conditional_tag, props.getSwDataDependency())
            self.setChildElementOptionalLiteral(conditional_tag, "DISPLAY-FORMAT", props.getDisplayFormat())
            self.setChildElementOptionalRefType(conditional_tag, "IMPLEMENTATION-DATA-TYPE-REF", props.getImplementationDataTypeRef())
            self.writeSwHostVariable(conditional_tag, props.getSwHostVariable())
            self.setChildElementOptionalEnumValue(conditional_tag, "SW-IMPL-POLICY", props.getSwImplPolicy())
            self.setChildElementOptionalLiteral(conditional_tag, "ADDITIONAL-NATIVE-TYPE-QUALIFIER", props.getAdditionalNativeTypeQualifier())
            self.setChildElementOptionalNumericalValue(conditional_tag, "SW-INTENDED-RESOLUTION", props.getSwIntendedResolution())
            self.setChildElementOptionalLiteral(conditional_tag, "SW-INTERPOLATION-METHOD", props.getSwInterpolationMethod())
            self.setChildValueSpecification(conditional_tag, "INVALID-VALUE", props.getInvalidValue())
            self.setChildElementOptionalBooleanValue(conditional_tag, "SW-IS-VIRTUAL", props.getSwIsVirtual())
            self.writeSwPointerTargetProps(conditional_tag, props.getSwPointerTargetProps())
            self.setChildElementOptionalRefType(conditional_tag, "SW-RECORD-LAYOUT-REF", props.getSwRecordLayoutRef())
            self.setMultidimensionalTime(conditional_tag, "SW-REFRESH-TIMING", props.getSwRefreshTiming())
            self.setChildElementOptionalRefType(conditional_tag, "UNIT-REF", props.getUnitRef())
            self.setChildElementOptionalRefType(conditional_tag, "VALUE-AXIS-DATA-TYPE-REF", props.getValueAxisDataTypeRef())

    def writePortInterfaceMapping(self, element: ET.Element, mapping: PortInterfaceMapping):
        """
        Writer for AUTOSAR versions:
          - R4.0.3
        """
        self.writeIdentifiable(element, mapping)

    def writeAtpBlueprint(self, element: ET.Element, blueprint: AtpBlueprint):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R4.1.3
        """
        self.writeIdentifiable(element, blueprint)
        if blueprint.getShortNamePattern() is not None:
            self._warn_obsolete_member("AtpBlueprint", "SHORT-NAME-PATTERN")
            self.setChildElementOptionalString(element, "SHORT-NAME-PATTERN", blueprint.getShortNamePattern())

    def writeDelegatedPortAnnotation(self, element: ET.Element, annotation: DelegatedPortAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "DELEGATED-PORT-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
        self.setChildElementOptionalLiteral(child_element, "SIGNAL-FAN", annotation.getSignalFan())

    def writePortInterface(self, element: ET.Element, port_interface: PortInterface):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R4.3.0
        """
        self.writeIdentifiable(element, port_interface)
        self.setChildElementOptionalBooleanValue(element, "IS-SERVICE", port_interface.getIsService())
        self.setChildElementOptionalLiteral(element, "SERVICE-KIND", port_interface.getServiceKind())

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R19-03
        """
        self.logger.debug("writeSenderReceiverInterface %s", sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        self.writePortInterface(child_element, sr_interface)
        self.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        self.writeSenderReceiverInterfaceInvalidationPolicies(child_element, sr_interface)

    def writeInvalidationPolicy(self, element: ET.Element, policy: InvalidationPolicy):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "INVALIDATION-POLICY")
        self.writeARObject(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", policy.getDataElementRef())
        self.setChildElementOptionalLiteral(child_element, "HANDLE-INVALID", policy.getHandleInvalid())

    def writeNvDataInterface(self, element: ET.Element, interface: NvDataInterface):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        self.logger.debug("Write NvDataInterface %s", interface.getShortName())
        child_element = ET.SubElement(element, "NV-DATA-INTERFACE")
        self.writeDataInterface(child_element, interface)
        self.writeNvDataInterfaceNvDatas(child_element, interface)

    def writeNvDataPortAnnotation(self, element: ET.Element, annotation: NvDataPortAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "NV-DATA-PORT-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
        self.setChildElementOptionalRefType(child_element, "VARIABLE-REF", annotation.getVariableRef())

    def writeReceiverAnnotation(self, element: ET.Element, annotation: ReceiverAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "RECEIVER-ANNOTATION")
        self.writeSenderReceiverAnnotation(child_element, annotation)
        self.setMultidimensionalTime(child_element, "SIGNAL-AGE", annotation.getSignalAge())

    def writeSenderAnnotation(self, element: ET.Element, annotation: SenderAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(element, "SENDER-ANNOTATION")
        self.writeSenderReceiverAnnotation(child_element, annotation)

    def writeSenderReceiverAnnotation(self, element: ET.Element, annotation: SenderReceiverAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        self.writeARObject(element, annotation)
        self.writeGeneralAnnotation(element, annotation)
        self.setChildElementOptionalBooleanValue(element, "COMPUTED", annotation.getComputed())
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", annotation.getDataElementRef())
        self.setChildElementOptionalLiteral(element, "LIMIT-KIND", annotation.getLimitKind())
        self.setChildElementOptionalLiteral(element, "PROCESSING-KIND", annotation.getProcessingKind())

    def writeIoHwAbstractionServerAnnotation(self, element: ET.Element, annotation: IoHwAbstractionServerAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.0.3
        """
        child_element = ET.SubElement(element, "IO-HW-ABSTRACTION-SERVER-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
        self.setMultidimensionalTime(child_element, "AGE", annotation.getAge())
        self.setChildElementOptionalRefType(child_element, "ARGUMENT-REF", annotation.getArgumentRef())
        self.setChildElementOptionalFloatValue(child_element, "BSW-RESOLUTION", annotation.getBswResolution())
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", annotation.getDataElementRef())
        self.setChildElementOptionalRefType(child_element, "FAILURE-MONITORING-REF", annotation.getFailureMonitoringRef())
        self.setChildElementOptionalLiteral(child_element, "FILTERING-DEBOUNCING", annotation.getFilteringDebouncing())
        self.setChildElementOptionalLiteral(child_element, "PULSE-TEST", annotation.getPulseTest())

    def writeAUTOSAR(self, element: ET.Element, document: AUTOSAR):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R4.3.0
        """
        self.writeARObject(element, document)
        self.writeAdminData(element, document.getAdminData())
        self.setDocumentationBlock(element, "INTRODUCTION", document.getIntroduction())
        self.writeARPackages(element, document.getARPackages())

    def writePackageableElement(self, parent: ET.Element, packageable_element: PackageableElement):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R26-11
        """
        self.writeIdentifiable(parent, packageable_element)
        self.writeVariationPointCapable(parent, packageable_element)

    def writeCollection(self, element: ET.Element, collection: Collection):
        """
        Writer for AUTOSAR versions:
          - R4.0.3
        """
        if collection is not None:
            child_element = ET.SubElement(element, "COLLECTION")
            self.writeIdentifiable(child_element, collection)
            self.setChildElementOptionalRefTypeList(child_element, "ELEMENT-REF", collection.getElementRefs())
            self.writeVariationPointCapable(child_element, collection)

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

    def writeStructuredReq(self, element: ET.Element, structured_req: Optional[StructuredReq]):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R4.1.3
        """
        if structured_req is not None:
            child_element = ET.SubElement(element, "STRUCTURED-REQ")
            self.writeIdentifiable(child_element, structured_req)
            self.writeTraceableLevel(child_element, structured_req)
            self.setChildElementOptionalLiteral(child_element, "DATE", structured_req.getDate())
            self.setChildElementOptionalLiteral(child_element, "ISSUED-BY", structured_req.getIssuedBy())
            self.setChildElementOptionalLiteral(child_element, "TYPE", structured_req.getType())
            self.setChildElementOptionalLiteral(child_element, "IMPORTANCE", structured_req.getImportance())
            self.setDocumentationBlock(child_element, "DESCRIPTION", structured_req.getDescription())
            self.setDocumentationBlock(child_element, "RATIONALE", structured_req.getRationale())
            self.setDocumentationBlock(child_element, "DEPENDENCIES", structured_req.getDependencies())
            self.setDocumentationBlock(child_element, "USE-CASE", structured_req.getUseCase())
            self.setDocumentationBlock(child_element, "CONFLICTS", structured_req.getConflicts())
            self.setDocumentationBlock(child_element, "SUPPORTING-MATERIAL", structured_req.getSupportingMaterial())
            self.setDocumentationBlock(child_element, "REMARK", structured_req.getRemark())
            self.writeVariationPoint(child_element, structured_req.getVariationPoint())

    def writeTraceableText(self, element: ET.Element, traceable_text: Optional[TraceableText]):
        """
        Writer for AUTOSAR versions:
          - R4.0.3 - R26-11
        """
        if traceable_text is not None:
            child_element = ET.SubElement(element, "TRACE")
            self.writeIdentifiable(child_element, traceable_text)
            self.writeTraceableLevel(child_element, traceable_text)
            self.writeDocumentationBlockContent(child_element, traceable_text.getText(), write_ar_object=False)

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
