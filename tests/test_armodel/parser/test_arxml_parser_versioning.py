"""Tests for version-specific reader subclasses."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11

R4_3_1_XML = """<DIAGNOSTIC-EVENT-NEEDS xmlns="http://autosar.org/schema/r4.0">
  <SHORT-NAME>Needs</SHORT-NAME>
  <CONSIDER-PTO-STATUS>true</CONSIDER-PTO-STATUS>
  <DTC-KIND>EMISSION-RELATED-DTC</DTC-KIND>
</DIAGNOSTIC-EVENT-NEEDS>"""

R23_11_XML = """<DIAGNOSTIC-EVENT-NEEDS xmlns="http://autosar.org/schema/r4.0">
  <SHORT-NAME>Needs</SHORT-NAME>
  <PRESTORED-FREEZEFRAME-STORED-IN-NVM>true</PRESTORED-FREEZEFRAME-STORED-IN-NVM>
  <USES-MONITOR-DATA>false</USES-MONITOR-DATA>
</DIAGNOSTIC-EVENT-NEEDS>"""


def _needs():
    document = AUTOSAR.getInstance()
    document.clear()
    return DiagnosticEventNeeds(document.createARPackage("Pkg"), "Needs")


def test_r4_3_1_parser_reads_r4_3_1_members():
    parser = ARXMLParserR4_3_1(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R4_3_1_XML), needs)
    assert needs.getConsiderPtoStatus().getValue() is True
    assert needs.getDtcKind().getValue() == DtcKindEnum.EMISSION_RELATED_DTC


def test_r23_11_parser_reads_r23_11_members():
    parser = ARXMLParserR23_11(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R23_11_XML), needs)
    assert needs.getPrestoredFreezeframeStoredInNvm().getValue() is True
    assert needs.getUsesMonitorData().getValue() is False


def test_base_parser_remains_r23_11():
    parser = ARXMLParser(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R23_11_XML), needs)
    assert needs.getUsesMonitorData().getValue() is False
