"""AUTOSAR R3.0.1 writer."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    DelegatedPortAnnotation,
    IoHwAbstractionServerAnnotation,
    ReceiverAnnotation,
    SenderAnnotation,
    SenderReceiverAnnotation,
)
from armodel.writer.legacy.arxml_writer_r2_1_20 import ARXMLWriterR2_1_20


class ARXMLWriterR3_0_1(ARXMLWriterR2_1_20):
    """Writer for AUTOSAR R3.0.1."""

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
        signal_age = annotation.getSignalAge()
        if signal_age is not None:
            signal_age_element = ET.SubElement(child_element, "SIGNAL-AGE")
            self.writeMultidimensionalTimeContent(signal_age_element, signal_age)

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
        age = annotation.getAge()
        if age is not None:
            age_element = ET.SubElement(child_element, "AGE")
            self.writeMultidimensionalTimeContent(age_element, age)
        self.setChildElementOptionalFloatValue(child_element, "BSW-RESOLUTION", annotation.getBswResolution())
        self.setChildElementOptionalRefType(child_element, "FAILURE-MONITORING-REF", annotation.getFailureMonitoringRef())
        self.setChildElementOptionalLiteral(child_element, "FILTERING-DEBOUNCING", annotation.getFilteringDebouncing())
        self.setChildElementOptionalLiteral(child_element, "PULSE-TEST", annotation.getPulseTest())
