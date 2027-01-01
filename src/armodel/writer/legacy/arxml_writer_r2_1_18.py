"""AUTOSAR R2.1.18 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import DataPrototype
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0


class ARXMLWriterR2_1_18(ARXMLWriterR2_0):
    """Writer for AUTOSAR R2.1.18."""

    def setSwDataDefProps(self, element: ET.Element, key: str, props: Optional[SwDataDefProps]):
        """
        Writer for AUTOSAR versions:
          - R2.1.18, R2.1.20
        """
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            self.setChildElementOptionalRefType(child_element, "SW-ADDR-METHOD-REF", props.getSwAddrMethodRef())
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", props.getBaseTypeRef())
            self.writeSwBitRepresentation(child_element, props.getSwBitRepresentation())
            self.setChildElementOptionalEnumValue(child_element, "SW-CALIBRATION-ACCESS", props.getSwCalibrationAccess())
            self.setChildElementOptionalNumericalValue(child_element, "SW-VALUE-BLOCK-SIZE", props.getSwValueBlockSize())
            self.writeSwCalprmAxisSet(child_element, props.getSwCalprmAxisSet())
            self.writeSwTextProps(child_element, props.getSwTextProps())
            self.setChildElementOptionalRefType(child_element, "COMPU-METHOD-REF", props.getCompuMethodRef())
            self.setChildElementOptionalRefType(child_element, "DATA-CONSTR-REF", props.getDataConstrRef())
            self.writeSwDataDependency(child_element, props.getSwDataDependency())
            self.writeSwHostVariable(child_element, props.getSwHostVariable())
            self.setChildElementOptionalEnumValue(child_element, "SW-IMPL-POLICY", props.getSwImplPolicy())
            self.setChildElementOptionalRefType(child_element, "SW-RECORD-LAYOUT-REF", props.getSwRecordLayoutRef())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", props.getUnitRef())

    def writeAUTOSAR(self, element: ET.Element, document: AUTOSAR):
        """
        Writer for AUTOSAR versions:
          - R2.1.18 - R3.2.3
        """
        self.writeARObject(element, document)
        self.writeAdminData(element, document.getAdminData())
        self.writeTopLevelARPackages(element, document.getARPackages())

    def writeDataPrototype(self, element: ET.Element, prototype: DataPrototype):
        """
        Writer for AUTOSAR versions:
          - R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        self.writeIdentifiable(element, prototype)
        self.setSwDataDefProps(element, "SW-DATA-DEF-PROPS", prototype.getSwDataDefProps())

    def writeApplicationErrorMapping(self, element: ET.Element, mapping: ApplicationErrorMapping):
        """
        Writer for AUTOSAR versions:
          - R2.1.18, R2.1.20, R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        if mapping is not None:
            wrapper = ET.SubElement(element, "APPLICATION-ERRORS")
            error_element = ET.SubElement(wrapper, "APPLICATION-ERROR-MAPPING")
            self.writeApplicationErrorMappingContent(error_element, mapping)
