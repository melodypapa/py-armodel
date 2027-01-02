"""AUTOSAR 4.2.1 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprint, BlueprintPolicy
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.ResponseOnEvent import DiagnosticDataChangeTrigger, DiagnosticResponseOnEventTrigger
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq
from armodel.writer.r4x.arxml_writer_r4_1_3 import ARXMLWriterR4_1_3


class ARXMLWriterR4_2_1(ARXMLWriterR4_1_3):
    """Writer for AUTOSAR 4.2.1."""

    def writeBlueprintPolicy(self, element: ET.Element, policy: BlueprintPolicy):
        """
        Writer for AUTOSAR versions:
          - R4.2.1 - R26-11
        """
        self.writeARObject(element, policy)
        self.setChildElementOptionalString(element, "ATTRIBUTE-NAME", policy.getAttributeName())

    def writeAtpBlueprint(self, element: ET.Element, blueprint: AtpBlueprint):
        """
        Writer for AUTOSAR versions:
          - R4.2.1 - R26-11
        """
        self.writeIdentifiable(element, blueprint)
        policies = blueprint.getBlueprintPolicys()
        if len(policies) > 0:
            wrapper = ET.SubElement(element, "BLUEPRINT-POLICYS")
            for policy in policies:
                self.writeBlueprintPolicy(wrapper, policy)

    def writeStructuredReq(self, element: ET.Element, structured_req: Optional[StructuredReq]):
        """
        Writer for AUTOSAR versions:
          - R4.2.1 - R4.2.2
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
            self.setChildElementOptionalRefTypeList(child_element, "TESTED-ITEM-REF", structured_req.getTestedItemRefs())
            self.writeVariationPoint(child_element, structured_req.getVariationPoint())

    def writeDiagnosticResponseOnEventTrigger(self, element: ET.Element, trigger: DiagnosticResponseOnEventTrigger):
        """
        Writer for AUTOSAR versions:
          - R4.2.1 - R20-11
        """
        if trigger is not None:
            self.writeARObject(element, trigger)
            self.setChildElementOptionalEnumValue(element, "INITIAL-EVENT-STATUS", trigger.getInitialEventStatus())

    def writeDiagnosticDataChangeTrigger(self, element: ET.Element, trigger: DiagnosticDataChangeTrigger):
        """
        Writer for AUTOSAR versions:
          - R4.2.1 - R20-11
        """
        if trigger is not None:
            child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-CHANGE-TRIGGER")
            self.writeDiagnosticResponseOnEventTrigger(child_element, trigger)
            self.setChildElementOptionalRefType(child_element, "DATA-IDENTIFIER-REF", trigger.getDataIdentifierRef())
