"""AUTOSAR R3.0.1 writer."""

import xml.etree.ElementTree as ET
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    DelegatedPortAnnotation,
    IoHwAbstractionServerAnnotation,
    ReceiverAnnotation,
    SenderAnnotation,
    SenderReceiverAnnotation,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.writer.legacy.arxml_writer_r2_1_20 import ARXMLWriterR2_1_20


class ARXMLWriterR3_0_1(ARXMLWriterR2_1_20):
    """Writer for AUTOSAR R3.0.1."""

    def setSwDataDefProps(self, element: ET.Element, key: str, props: Optional[SwDataDefProps]):
        """
        Writer for AUTOSAR versions:
          - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            self.setAnnotations(child_element, "ANNOTATIONS", props.getAnnotations())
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
            self.setChildElementOptionalLiteral(child_element, "DISPLAY-FORMAT", props.getDisplayFormat())
            self.writeSwHostVariable(child_element, props.getSwHostVariable())
            self.setChildElementOptionalEnumValue(child_element, "SW-IMPL-POLICY", props.getSwImplPolicy())
            self.setChildElementOptionalRefType(child_element, "SW-RECORD-LAYOUT-REF", props.getSwRecordLayoutRef())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", props.getUnitRef())

    def writeDelegatedPortAnnotation(self, element: ET.Element, annotation: DelegatedPortAnnotation):
        """
        Writer for AUTOSAR versions:
          - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        child_element = ET.SubElement(element, "DELEGATED-PORT-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
        self.setChildElementOptionalLiteral(child_element, "SIGNAL-FAN", annotation.getSignalFan())

    def writeReceiverAnnotation(self, element: ET.Element, annotation: ReceiverAnnotation):
        """
        Writer for AUTOSAR versions:
          - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        child_element = ET.SubElement(element, "RECEIVER-ANNOTATION")
        self.writeSenderReceiverAnnotation(child_element, annotation)
        self.setMultidimensionalTime(child_element, "SIGNAL-AGE", annotation.getSignalAge())

    def writeSenderAnnotation(self, element: ET.Element, annotation: SenderAnnotation):
        """
        Writer for AUTOSAR versions:
          - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        child_element = ET.SubElement(element, "SENDER-ANNOTATION")
        self.writeSenderReceiverAnnotation(child_element, annotation)

    def writeSenderReceiverAnnotation(self, element: ET.Element, annotation: SenderReceiverAnnotation):
        """
        Writer for AUTOSAR versions:
          - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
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
          - R3.0.1, R3.0.2, R3.0.3, R3.0.4, R3.0.5, R3.0.6, R3.0.7, R3.1.1, R3.1.2, R3.1.3, R3.1.4, R3.1.5, R3.2.1, R3.2.2, R3.2.3
        """
        child_element = ET.SubElement(element, "IO-HW-ABSTRACTION-SERVER-ANNOTATION")
        self.writeARObject(child_element, annotation)
        self.writeGeneralAnnotation(child_element, annotation)
        self.setMultidimensionalTime(child_element, "AGE", annotation.getAge())
        self.setChildElementOptionalFloatValue(child_element, "BSW-RESOLUTION", annotation.getBswResolution())
        self.setChildElementOptionalRefType(child_element, "FAILURE-MONITORING-REF", annotation.getFailureMonitoringRef())
        self.setChildElementOptionalLiteral(child_element, "FILTERING-DEBOUNCING", annotation.getFilteringDebouncing())
        self.setChildElementOptionalLiteral(child_element, "PULSE-TEST", annotation.getPulseTest())
