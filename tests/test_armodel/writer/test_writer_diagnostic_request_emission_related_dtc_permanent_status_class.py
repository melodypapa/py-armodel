"""
Tests for writing the DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS element —
DiagnosticRequestEmissionRelatedDTCPermanentStatusClass, Table 4.148 (p.162, R23-11).

DiagnosticRequestEmissionRelatedDTCPermanentStatusClass (Base most-derived
DiagnosticServiceClass) defines no own attributes; the writer emits the
IDENTIFIABLE wrapper only, and the dispatch entry is writeARPackageElementRest →
writeDiagnosticRequestEmissionRelatedDTCPermanentStatusClass.

Round-trip counterpart: tests/test_armodel/parser/test_diagnostic_request_emission_related_dtc_permanent_status_class.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonService import DiagnosticRequestEmissionRelatedDTCPermanentStatusClass
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestWriteDiagnosticRequestEmissionRelatedDTCPermanentStatusClass:
    """Tests for writeDiagnosticRequestEmissionRelatedDTCPermanentStatusClass — own element field values (Table 4.148)."""

    def test_write_emits_identifiable_wrapper(self):
        """Test that writing emits the DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS wrapper with the SHORT-NAME."""
        package = AUTOSAR.getInstance().createARPackage("OBDMode0AClasses")
        package.createDiagnosticRequestEmissionRelatedDTCPermanentStatusClass("Redps1")

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeDiagnosticRequestEmissionRelatedDTCPermanentStatusClass(parent, package.getReferrableElement("Redps1", DiagnosticRequestEmissionRelatedDTCPermanentStatusClass))

        child = parent.find("DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS")
        assert child is not None
        assert child.find("SHORT-NAME").text == "Redps1"
        assert [c.tag for c in child] == ["SHORT-NAME"]

    def test_round_trip_preserves_element(self):
        """Test the write → serialize → re-parse → read-back cycle preserving the element."""
        package = AUTOSAR.getInstance().createARPackage("OBDMode0AClasses")
        package.createDiagnosticRequestEmissionRelatedDTCPermanentStatusClass("Redps1")

        parent = ET.Element("PARENT", {"xmlns": "http://autosar.org/schema/r4.0"})
        ARXMLWriterR4_0_3().writeARPackageElementRest(parent, package.getReferrableElement("Redps1", DiagnosticRequestEmissionRelatedDTCPermanentStatusClass))
        xml_text = ET.tostring(parent, encoding="unicode")

        parser = ARXMLParser()
        reloaded_package = AUTOSAR.getInstance().createARPackage("Reloaded")
        element = ET.fromstring(xml_text)
        parser.readARPackageElementsRest(
            "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS",
            element.find("{http://autosar.org/schema/r4.0}DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS"),
            reloaded_package,
        )
        reloaded = reloaded_package.getReferrableElement("Redps1", DiagnosticRequestEmissionRelatedDTCPermanentStatusClass)
        assert reloaded is not None
        assert reloaded.getShortName() == "Redps1"
