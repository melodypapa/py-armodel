"""AUTOSAR 4.1.1 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import FMFeatureModel, ReferenceBase
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.ViewMapSet import ViewMap
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import IoHwAbstractionServerAnnotation
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import PortInterfaceMapping
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import RptContainer, RptHook
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class ARXMLWriterR4_1_1(ARXMLWriterR4_0_3):
    """Writer for AUTOSAR 4.1.1."""

    def writePortInterfaceMapping(self, element: ET.Element, mapping: PortInterfaceMapping):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R26-11
        """
        self.writeIdentifiable(element, mapping)
        self.writeVariationPointCapable(element, mapping)

    def writeIoHwAbstractionServerAnnotation(self, element: ET.Element, annotation: IoHwAbstractionServerAnnotation):
        """
        Writer for AUTOSAR versions:
          - R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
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
        self.setChildElementOptionalRefType(child_element, "TRIGGER-REF", annotation.getTriggerRef())

    def writeCollection(self, element: ET.Element, collection: Collection):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R20-11
        """
        if collection is not None:
            child_element = ET.SubElement(element, "COLLECTION")
            self.writeIdentifiable(child_element, collection)
            auto_collect = collection.getAutoCollect()
            if auto_collect is not None:
                auto_collect_element = ET.SubElement(child_element, "AUTO-COLLECT")
                auto_collect_element.text = auto_collect.getValue()
            self.setChildElementOptionalIdentifier(child_element, "ELEMENT-ROLE", collection.getElementRole())
            self.setChildElementOptionalRefTypeList(child_element, "ELEMENT-REF", collection.getElementRefs())
            self.setChildElementOptionalRefTypeList(child_element, "SOURCE-ELEMENT-REF", collection.getSourceElementRefs())
            self.setAnyInstanceRefList(child_element, "COLLECTED-INSTANCE-IREF", collection.getCollectedInstanceIRefs())
            self.setAnyInstanceRefList(child_element, "SOURCE-INSTANCE-IREF", collection.getSourceInstanceIRefs())
            self.writeVariationPointCapable(child_element, collection)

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

    def writeViewMap(self, element: ET.Element, view_map: ViewMap):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R26-11
        """
        if view_map is not None:
            self.logger.debug("Write ViewMap <%s>", view_map.getShortName())
            child_element = ET.SubElement(element, "VIEW-MAP")
            self.writeIdentifiable(child_element, view_map)
            self.setChildElementOptionalIdentifier(child_element, "ROLE", view_map.getRole())
            self.setChildElementOptionalRefTypeList(child_element, "FIRST-ELEMENT-REF", view_map.getFirstElementRefs())
            self.setChildElementOptionalRefTypeList(child_element, "SECOND-ELEMENT-REF", view_map.getSecondElementRefs())
            self.setAnyInstanceRefList(child_element, "FIRST-ELEMENT-INSTANCE-IREF", view_map.getFirstElementInstanceIRefs())
            self.setAnyInstanceRefList(child_element, "SECOND-ELEMENT-INSTANCE-IREF", view_map.getSecondElementInstanceIRefs())

    def writeRptContainer(self, element: ET.Element, container: Optional[RptContainer]):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R4.2.2
        """
        if container is not None:
            child_element = ET.SubElement(element, "RPT-CONTAINER")
            self.writeIdentifiable(child_element, container)
            self.setAnyInstanceRefList(child_element, "BY-PASS-POINT-IREF", container.getByPassPointIRefs())
            sub_containers = container.getRptContainers()
            if len(sub_containers) > 0:
                containers_element = ET.SubElement(child_element, "RPT-CONTAINERS")
                for sub_container in sub_containers:
                    self.writeRptContainer(containers_element, sub_container)
            hook = container.getRptHook()
            if hook is not None:
                self.writeRptHook(ET.SubElement(child_element, "RPT-HOOKS"), hook)
            self.writeVariationPointCapable(child_element, container)

    def writeRptHook(self, element: ET.Element, hook: Optional[RptHook]):
        """
        Writer for AUTOSAR versions:
          - R4.1.1 - R26-11
        """
        if hook is not None:
            child_element = ET.SubElement(element, "RPT-HOOK")
            self.writeARObject(child_element, hook)
            self.setChildElementOptionalCIdentifier(child_element, "CODE-LABEL", hook.getCodeLabel())
            self.setChildElementOptionalNameToken(child_element, "MCD-IDENTIFIER", hook.getMcdIdentifier())
            self.setAnyInstanceRef(child_element, "RPT-AR-HOOK-IREF", hook.getRptArHookIRef())
            sdgs = hook.getSdgs()
            if len(sdgs) > 0:
                sdgs_element = ET.SubElement(child_element, "SDGS")
                for sdg in sdgs:
                    self.writeSdg(sdgs_element, sdg)
            self.writeVariationPointCapable(child_element, hook)
