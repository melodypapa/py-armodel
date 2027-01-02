"""Reader/writer round-trip tests for AbstractImplementationDataTypeElement (R26-11 Table 5.16, p.273).

AbstractImplementationDataTypeElement has no own Attribute rows; its writer helper
writeAbstractImplementationDataTypeElement owns the inherited Identifiable/VARIATION-POINT
serialization shared by concrete subclasses such as ImplementationDataTypeElement.
Round-trip counterpart: tests/test_armodel/parser/test_implementation_data_type_element.py
"""

import inspect
import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger, String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def test_write_abstract_implementation_data_type_element_release_docstring():
    """Rule 0030.6: the writer helper lists every release whose XSD declares the class."""
    expected = "Writer for AUTOSAR versions:\n  - R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
    assert inspect.cleandoc(ARXMLWriterR4_0_3.writeAbstractImplementationDataTypeElement.__doc__ or "") == expected


def test_write_abstract_implementation_data_type_element_calls_base_helper_directly():
    """Rule 0025: the helper applies the base Identifiable helper to this instance."""
    src = inspect.getsource(ARXMLWriterR4_0_3.writeAbstractImplementationDataTypeElement)
    assert "self.writeIdentifiable(element, " in src


class TestAbstractImplementationDataTypeElementRoundTrip:
    def test_round_trip_inherited_identifiable_fields(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("AUTOSAR")
        data_type = pkg.createImplementationDataType("MyType")
        element = data_type.createImplementationDataTypeElement("Elem")
        element.setUuid(String().setValue("11111111-2222-3333-4444-555555555555"))
        element.setCategory("VALUE")
        element.setIsOptional(Boolean().setValue("true"))
        element.setArraySize(PositiveInteger().setValue("4"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            xml = open(file_path, encoding="utf-8").read()
            assert 'UUID="11111111-2222-3333-4444-555555555555"' in xml
            assert "<CATEGORY>VALUE</CATEGORY>" in xml

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            element_2 = document_2.getARPackages()[0].getImplementationDataTypes()[0].getSubElements()[0]
            assert element_2.getShortName() == "Elem"
            assert element_2.getUuid().getValue() == "11111111-2222-3333-4444-555555555555"
            assert element_2.getCategory().getValue() == "VALUE"
            assert element_2.getIsOptional().getValue() is True
            assert element_2.getArraySize().getValue() == 4
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_writer_helper_emits_identifiable_fields(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("AUTOSAR")
        element = ImplementationDataTypeElement(pkg, "Elem")
        element.setUuid(String().setValue("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"))
        element.setCategory("VALUE")

        parent = ET.Element("SUB-ELEMENTS")
        ARXMLWriterR4_0_3().writeAbstractImplementationDataTypeElement(parent, element)

        assert parent.attrib["UUID"] == "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"
        assert parent.find("CATEGORY").text == "VALUE"
