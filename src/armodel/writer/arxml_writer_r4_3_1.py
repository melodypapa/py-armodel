"""AUTOSAR R4.3.1 writer."""

import xml.etree.cElementTree as ET
from typing import cast

from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.parser.arxml_parser import DTC_KIND_XML_MAP
from armodel.writer.arxml_writer import ARXMLWriter


class ARXMLWriterR4_3_1(ARXMLWriter):
    """Writer for AUTOSAR R4.3.1."""

    def writeDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "CONSIDER-PTO-STATUS", needs.getConsiderPtoStatus())
        refs = needs.getDeferringFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "DEFERRING-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "DEFERRING-FID-REF", ref)
        self.writeDiagEventDebounceAlgorithm(child_element, needs)
        self._writeEnumToken(child_element, "DTC-KIND", needs.getDtcKind(), DTC_KIND_XML_MAP)
        self.setChildElementOptionalRefType(child_element, "INHIBITING-FID-REF", needs.getInhibitingFidRef())
        refs = needs.getInhibitingSecondaryFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "INHIBITING-SECONDARY-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "INHIBITING-SECONDARY-FID-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))

    def writeSignalServiceTranslationPropsSet(self, element: ET.Element, props_set: SignalServiceTranslationPropsSet):
        self.logger.warning("Skipping SignalServiceTranslationPropsSet <%s>: not defined in AUTOSAR R4.3.1" % props_set.getShortName())
