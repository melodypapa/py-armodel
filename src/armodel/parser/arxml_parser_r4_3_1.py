"""AUTOSAR R4.3.1 reader."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.parser.arxml_parser import DTC_KIND_XML_MAP, ARXMLParser


class ARXMLParserR4_3_1(ARXMLParser):
    """Reader for AUTOSAR R4.3.1."""

    def readDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        super().readDiagnosticEventNeeds(element, needs)
        needs.setConsiderPtoStatus(self.getChildElementOptionalBooleanValue(element, "CONSIDER-PTO-STATUS"))
        needs.setDtcKind(self._readEnumToken(element, "DTC-KIND", DtcKindEnum, DTC_KIND_XML_MAP))
