"""AUTOSAR 4.4.0 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import ImplementationDataTypeElementInSystemRef
from armodel.release import AUTOSARRelease
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1


class ARXMLWriterR4_4_0(ARXMLWriterR4_3_1):
    """Writer for AUTOSAR 4.4.0."""

    def writeImplementationDataTypeElementInSystemRef(self, element: ET.Element, iref: ImplementationDataTypeElementInSystemRef):
        """
        Writer for AUTOSAR versions:
          - R4.4.0 - R22-11
        """
        if iref is not None:
            self.writeDataPrototypeInSystemRef(element, iref)
            # The class is atp.Status="removed" from R19-11 onward; skip all members silently (Rule 0044).
            if AUTOSARRelease.release_index(self._release_label()) <= AUTOSARRelease.release_index("R19-03"):
                self.setChildElementOptionalRefTypeList(element, "CONTEXT-SWC-PROTOTYPE-REF", iref.getContextSwcPrototypeRefs())
                self.setChildElementOptionalRefType(element, "CONTEXT-PORT-PROTOTYPE-REF", iref.getContextPortPrototypeRef())
                self.setChildElementOptionalRefType(element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
                self.setChildElementOptionalRefTypeList(element, "CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REF", iref.getContextImplementationDataElementRefs())
                self.setChildElementOptionalRefType(element, "TARGET-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF", iref.getTargetImplementationDataTypeElementRef())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R4.4.0
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            self.writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
