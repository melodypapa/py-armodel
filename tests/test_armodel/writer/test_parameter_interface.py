"""Reader/writer round-trip tests for ParameterInterface (R26-11 Table 2.2, p.44)."""

import inspect
import os
import tempfile

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ServiceProviderEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def test_write_parameter_interface_release_docstring():
    """Rule 0030.6: the writer helper lists every release whose XSD declares the class."""
    expected = "Writer for AUTOSAR versions:\n  - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
    assert inspect.cleandoc(ARXMLWriterR4_0_3.writeParameterInterface.__doc__ or "") == expected


def test_write_parameter_interface_calls_base_helper_directly():
    """Rule 0025: the helper applies the base DataInterface helper to this instance."""
    src = inspect.getsource(ARXMLWriterR4_0_3.writeParameterInterface)
    assert "self.writeDataInterface(child_element, interface)" in src


class TestParameterInterfaceRoundTrip:
    def test_round_trip_parameters_and_inherited_fields(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("AUTOSAR")
        interface = pkg.createParameterInterface("MyParams")
        interface.setUuid(String().setValue("11111111-2222-3333-4444-555555555555"))
        interface.setIsService(Boolean().setValue("true"))
        interface.setServiceKind(ServiceProviderEnum().setValue(ServiceProviderEnum.ANY_STANDARDIZED))
        interface.createParameterDataPrototype("Param1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            xml = open(file_path, encoding="utf-8").read()
            assert "<PARAMETER-INTERFACE" in xml
            assert 'UUID="11111111-2222-3333-4444-555555555555"' in xml
            assert "<IS-SERVICE>true</IS-SERVICE>" in xml
            assert "<SERVICE-KIND>ANY-STANDARDIZED</SERVICE-KIND>" in xml
            assert "<PARAMETERS>" in xml
            assert "<PARAMETER-DATA-PROTOTYPE>" in xml

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            interface_2 = document_2.getARPackages()[0].getParameterInterfaces()[0]
            assert interface_2.getShortName() == "MyParams"
            assert interface_2.getUuid().getValue() == "11111111-2222-3333-4444-555555555555"
            assert interface_2.getIsService().getValue() is True
            assert interface_2.getServiceKind().getValue() == ServiceProviderEnum.ANY_STANDARDIZED
            assert [p.getShortName() for p in interface_2.getParameters()] == ["Param1"]
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_empty_parameters_no_wrapper(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("AUTOSAR")
        pkg.createParameterInterface("EmptyParams")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            assert "<PARAMETERS>" not in open(file_path, encoding="utf-8").read()

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            assert document_2.getARPackages()[0].getParameterInterfaces()[0].getParameters() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
