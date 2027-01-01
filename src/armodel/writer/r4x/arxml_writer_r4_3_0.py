"""AUTOSAR 4.3.0 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import RptContainer
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInSystemRef, DataPrototypeWithApplicationDataTypeInSystemRef, ImplementationDataTypeElementInSystemRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq
from armodel.release import AUTOSARRelease
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2


class ARXMLWriterR4_3_0(ARXMLWriterR4_2_2):
    """Writer for AUTOSAR 4.3.0."""

    def writeStructuredReq(self, element: ET.Element, structured_req: Optional[StructuredReq]):
        """
        Writer for AUTOSAR versions:
          - R4.3.0 - R26-11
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
            applies_to = structured_req.getAppliesTos()
            if len(applies_to) > 0:
                applies_to_tag = ET.SubElement(child_element, "APPLIES-TO-DEPENDENCIES")
                for value in applies_to:
                    applies_to_element = ET.SubElement(applies_to_tag, "APPLIES-TO")
                    applies_to_element.text = value.getValue()
            self.setDocumentationBlock(child_element, "DEPENDENCIES", structured_req.getDependencies())
            self.setDocumentationBlock(child_element, "USE-CASE", structured_req.getUseCase())
            self.setDocumentationBlock(child_element, "CONFLICTS", structured_req.getConflicts())
            self.setDocumentationBlock(child_element, "SUPPORTING-MATERIAL", structured_req.getSupportingMaterial())
            self.setDocumentationBlock(child_element, "REMARK", structured_req.getRemark())
            self.setChildElementOptionalRefTypeList(child_element, "TESTED-ITEM-REF", structured_req.getTestedItemRefs())
            self.writeVariationPoint(child_element, structured_req.getVariationPoint())

    def writeDataPrototypeInSystemRef(self, element: ET.Element, iref: DataPrototypeInSystemRef):
        """
        Writer for AUTOSAR versions:
          - R4.3.0 - R26-11
        """
        if iref is not None:
            self.writeARObject(element, iref)
            # TAG-ID is atp.Status="removed" in every release declaring this group; skip it silently (Rule 0044).

    def writeDataPrototypeWithApplicationDataTypeInSystemRef(self, element: ET.Element, iref: DataPrototypeWithApplicationDataTypeInSystemRef):
        """
        Writer for AUTOSAR versions:
          - R4.3.0 - R26-11
        """
        if iref is not None:
            class_element = ET.SubElement(element, "DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF")
            self.writeDataPrototypeInSystemRef(class_element, iref)
            data_prototype = iref.getDataPrototypeIRef()
            # DATA-PROTOTYPE-IREF is atp.Status="removed" from R19-11 onward; skip it silently (Rule 0044).
            if data_prototype is not None and AUTOSARRelease.release_index(self._release_label()) <= AUTOSARRelease.release_index("R19-03"):
                child_element = ET.SubElement(class_element, "DATA-PROTOTYPE-IREF")
                self.writeARObject(child_element, data_prototype)
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", data_prototype.getContextCompositionRef())
                for ref in data_prototype.getContextComponentRefs():
                    self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
                self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", data_prototype.getContextPortRef())
                self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", data_prototype.getRootDataPrototypeRef())
                for ref in data_prototype.getContextDataPrototypeRefs():
                    self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
                self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", data_prototype.getTargetDataPrototypeRef())

    def writeImplementationDataTypeElementInSystemRef(self, element: ET.Element, iref: ImplementationDataTypeElementInSystemRef):
        """
        Writer for AUTOSAR versions:
          - R4.3.0
        """
        if iref is not None:
            self.writeDataPrototypeInSystemRef(element, iref)
            self.setChildElementOptionalRefType(element, "BASE-REF", iref.getBaseRef())
            self.setChildElementOptionalRefTypeList(element, "CONTEXT-SWC-PROTOTYPE-REF", iref.getContextSwcPrototypeRefs())
            self.setChildElementOptionalRefType(element, "CONTEXT-PORT-PROTOTYPE-REF", iref.getContextPortPrototypeRef())
            self.setChildElementOptionalRefType(element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
            self.setChildElementOptionalRefTypeList(element, "CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REF", iref.getContextImplementationDataElementRefs())
            self.setChildElementOptionalRefType(element, "TARGET-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF", iref.getTargetImplementationDataTypeElementRef())

    def writeApplicationDataPrototypeInSystemInstanceRef(self, element: ET.Element, iref: ApplicationDataPrototypeInSystemInstanceRef):
        """
        Writer for AUTOSAR versions:
          - R4.3.0 - R26-11
        """
        if iref is not None:
            child_element = ET.SubElement(element, "APPLICATION-DATA-PROTOTYPE-IREF")
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", iref.getContextCompositionRef())
            for ref in iref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", iref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
            for ref in iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - 4.3.0
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())

    def writeRptContainer(self, element: ET.Element, container: Optional[RptContainer]):
        """
        Writer for AUTOSAR versions:
          - R4.3.0 - R26-11
        """
        if container is not None:
            child_element = ET.SubElement(element, "RPT-CONTAINER")
            self.writeIdentifiable(child_element, container)
            self.setAnyInstanceRefList(child_element, "BY-PASS-POINT-IREF", container.getByPassPointIRefs())
            self.setChildElementOptionalRefTypeList(child_element, "EXPLICIT-RPT-PROFILE-SELECTION-REF", container.getExplicitRptProfileSelectionRefs())
            sub_containers = container.getRptContainers()
            if len(sub_containers) > 0:
                containers_element = ET.SubElement(child_element, "RPT-CONTAINERS")
                for sub_container in sub_containers:
                    self.writeRptContainer(containers_element, sub_container)
            properties = container.getRptExecutableEntityProperties()
            if properties is not None:
                self.writeRptExecutableEntityProperties(child_element, properties)
            hook = container.getRptHook()
            if hook is not None:
                self.writeRptHook(ET.SubElement(child_element, "RPT-HOOKS"), hook)
            policy = container.getRptImplPolicy()
            if policy is not None:
                self.writeRptImplPolicy(ET.SubElement(child_element, "RPT-IMPL-POLICY"), policy)
            access = container.getRptSwPrototypingAccess()
            if access is not None:
                self.writeRptSwPrototypingAccess(ET.SubElement(child_element, "RPT-SW-PROTOTYPING-ACCESS"), access)
            self.writeVariationPointCapable(child_element, container)
