"""
Tests for serialising DIAGNOSTIC-TROUBLE-CODE elements —
DiagnosticTroubleCode, Table 4.161 (p.176, R23-11).

DiagnosticTroubleCode is abstract and carries no Attribute rows — its XSD group
DIAGNOSTIC-TROUBLE-CODE (AUTOSAR_00052.xsd l.46194) is an empty sequence and the
schema declares no DIAGNOSTIC-TROUBLE-CODE element. A bare instance is therefore
not a packageable element and is rejected by the AR-PACKAGE writer; only concrete
subclasses (J-1939 here) are emitted.

Round-trip counterparts:
tests/test_armodel/parser/test_diagnostic_trouble_code.py
tests/test_armodel/writer/test_writer_diagnostic_trouble_code_j1939.py
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import DiagnosticTroubleCode, DiagnosticTroubleCodeJ1939
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset the AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestWriteDiagnosticTroubleCode:
    """Tests for the abstract DiagnosticTroubleCode base (Table 4.161)."""

    def test_abstract_base_is_not_packageable(self):
        """Test that a bare DiagnosticTroubleCode is rejected instead of emitting an invalid DIAGNOSTIC-TROUBLE-CODE element."""
        package = AUTOSAR.getInstance().createARPackage("DiagnosticTroubleCodes")
        trouble_code = DiagnosticTroubleCode(package, "TroubleCode1")
        package.addReferrableElement(trouble_code)

        parent = ET.Element("AR-PACKAGE")
        with pytest.raises(NotImplementedError):
            ARXMLWriterR4_0_3().writeARPackageElement(parent, trouble_code)
        assert parent.find("DIAGNOSTIC-TROUBLE-CODE") is None

    def test_j1939_dispatch_not_shadowed_by_base(self):
        """Test that a DiagnosticTroubleCodeJ1939 dispatches to its own DIAGNOSTIC-TROUBLE-CODE-J-1939 element."""
        package = AUTOSAR.getInstance().createARPackage("DiagnosticTroubleCodes")
        trouble_code = package.createDiagnosticTroubleCodeJ1939("Dtc1")
        fmi = PositiveInteger()
        fmi.setValue("13")
        trouble_code.setFmi(fmi)

        parent = ET.Element("AR-PACKAGE")
        ARXMLWriterR4_0_3().writeARPackageElement(parent, trouble_code)

        child = parent.find("DIAGNOSTIC-TROUBLE-CODE-J-1939")
        assert child is not None
        assert child.find("SHORT-NAME").text == "Dtc1"
        assert child.find("FMI").text == "13"

    def test_round_trip_preserves_short_name(self):
        """Test the full create → save → reload → assert cycle over an ARPackage with a concrete trouble code."""
        document = AUTOSAR.getInstance()
        package = document.createARPackage("DiagnosticTroubleCodes")
        trouble_code = package.createDiagnosticTroubleCodeJ1939("TroubleCode1")
        trouble_code.setCategory("TROUBLE_CODE")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            package_2 = document_2.getARPackages()[0]
            trouble_code_2 = package_2.getReferrableElement("TroubleCode1", DiagnosticTroubleCodeJ1939)
            assert trouble_code_2 is not None
            assert isinstance(trouble_code_2, DiagnosticTroubleCode)
            assert trouble_code_2.getShortName() == "TroubleCode1"
            assert trouble_code_2.getCategory() is not None
            assert trouble_code_2.getCategory().getValue() == "TROUBLE_CODE"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a concrete trouble code without optional children round-trips with category None."""
        document = AUTOSAR.getInstance()
        package = document.createARPackage("DiagnosticTroubleCodes")
        package.createDiagnosticTroubleCodeJ1939("TroubleCode1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            package_2 = document_2.getARPackages()[0]
            trouble_code_2 = package_2.getReferrableElement("TroubleCode1", DiagnosticTroubleCodeJ1939)
            assert trouble_code_2 is not None
            assert trouble_code_2.getShortName() == "TroubleCode1"
            assert trouble_code_2.getCategory() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
