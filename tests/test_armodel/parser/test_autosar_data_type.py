"""Reader/writer round-trip tests for AutosarDataType (R26-11 Table 5.1, p.233).

AutosarDataType is abstract, so its swDataDefProps aggregation is exercised through
the concrete subclass ApplicationPrimitiveDataType. readAutosarDataType (parser) and
writeAutosarDataType (writer) own the SW-DATA-DEF-PROPS serialization.
"""

import inspect
import os
import tempfile

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def test_write_autosar_data_type_release_docstring():
    """Rule 0030.2: the shared R4x writer carries the full R4.0.3 - R26-11 release list."""
    expected = "Writer for AUTOSAR versions:\n  - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
    assert inspect.cleandoc(ARXMLWriterR4_0_3.writeAutosarDataType.__doc__ or "") == expected


class TestAutosarDataTypeSwDataDefPropsRoundTrip:
    def test_round_trip_with_sw_data_def_props(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        data_type = pkg.createApplicationPrimitiveDataType("MyType")
        data_type.setSwDataDefProps(SwDataDefProps())

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            xml = open(file_path, encoding="utf-8").read()
            assert "SW-DATA-DEF-PROPS" in xml

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            data_type_2 = document_2.getARPackages()[0].getApplicationPrimitiveDataTypes()[0]
            assert data_type_2.getShortName() == "MyType"
            assert data_type_2.getSwDataDefProps() is not None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_without_sw_data_def_props(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        pkg.createApplicationPrimitiveDataType("MyType")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            xml = open(file_path, encoding="utf-8").read()
            assert "SW-DATA-DEF-PROPS" not in xml

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            data_type_2 = document_2.getARPackages()[0].getApplicationPrimitiveDataTypes()[0]
            assert data_type_2.getSwDataDefProps() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
