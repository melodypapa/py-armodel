"""Tests for version-specific reader subclasses."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r431 import ARXMLParserR431
from armodel.parser.arxml_parser_r2311 import ARXMLParserR2311

R431_XML = """<DIAGNOSTIC-EVENT-NEEDS xmlns="http://autosar.org/schema/r4.0">
  <SHORT-NAME>Needs</SHORT-NAME>
  <CONSIDER-PTO-STATUS>true</CONSIDER-PTO-STATUS>
  <DTC-KIND>EMISSION-RELATED-DTC</DTC-KIND>
</DIAGNOSTIC-EVENT-NEEDS>"""

R2311_XML = """<DIAGNOSTIC-EVENT-NEEDS xmlns="http://autosar.org/schema/r4.0">
  <SHORT-NAME>Needs</SHORT-NAME>
  <PRESTORED-FREEZEFRAME-STORED-IN-NVM>true</PRESTORED-FREEZEFRAME-STORED-IN-NVM>
  <USES-MONITOR-DATA>false</USES-MONITOR-DATA>
</DIAGNOSTIC-EVENT-NEEDS>"""


def _needs():
    document = AUTOSAR.getInstance()
    document.clear()
    return DiagnosticEventNeeds(document.createARPackage("Pkg"), "Needs")


def test_r431_parser_reads_r431_members():
    parser = ARXMLParserR431(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R431_XML), needs)
    assert needs.getConsiderPtoStatus().getValue() is True
    assert needs.getDtcKind().getValue() == DtcKindEnum.EMISSION_RELATED_DTC


def test_r2311_parser_reads_r2311_members():
    parser = ARXMLParserR2311(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R2311_XML), needs)
    assert needs.getPrestoredFreezeframeStoredInNvm().getValue() is True
    assert needs.getUsesMonitorData().getValue() is False


def test_base_parser_remains_r2311():
    parser = ARXMLParser(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R2311_XML), needs)
    assert needs.getUsesMonitorData().getValue() is False
