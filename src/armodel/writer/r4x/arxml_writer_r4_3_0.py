"""AUTOSAR 4.3.0 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInSystemRef, DataPrototypeWithApplicationDataTypeInSystemRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef
from armodel.release import AUTOSARRelease
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2


class ARXMLWriterR4_3_0(ARXMLWriterR4_2_2):
    """Writer for AUTOSAR 4.3.0."""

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
            self.writeDataPrototypeInSystemRef(element, iref)
            data_prototype = iref.getDataPrototypeIRef()
            # DATA-PROTOTYPE-IREF is atp.Status="removed" from R19-11 onward; skip it silently (Rule 0044).
            if data_prototype is not None and AUTOSARRelease.release_index(self._release_label()) <= AUTOSARRelease.release_index("R19-03"):
                child_element = ET.SubElement(element, "DATA-PROTOTYPE-IREF")
                self.writeARObject(child_element, data_prototype)
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", data_prototype.getContextCompositionRef())
                for ref in data_prototype.getContextComponentRefs():
                    self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
                self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", data_prototype.getContextPortRef())
                self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", data_prototype.getRootDataPrototypeRef())
                for ref in data_prototype.getContextDataPrototypeRefs():
                    self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
                self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", data_prototype.getTargetDataPrototypeRef())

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
