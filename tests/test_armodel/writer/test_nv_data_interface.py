"""Reader/writer round-trip and release-activation tests for NvDataInterface (R26-11 Table 11.5, p.696)."""

import inspect
import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ServiceProviderEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import NvDataInterface
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.legacy.arxml_writer_r3_2_2 import ARXMLWriterR3_2_2
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

LEGACY_ACTIVE_RELEASES = ["3.2.2", "3.2.3"]
R4X_ACTIVE_RELEASES = ["4.0.3", "R23-11", "R26-11"]
INACTIVE_RELEASES = ["2.0", "2.1.18", "2.1.20", "3.0.1", "3.0.2", "3.0.3"]


def test_write_nv_data_interface_release_docstrings():
    """Rule 0030.6: each writer body lists the releases whose XSD declares the class."""
    assert inspect.cleandoc(ARXMLWriterR3_2_2.writeNvDataInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R3.2.2, R3.2.3"
    assert inspect.cleandoc(ARXMLWriterR4_0_3.writeNvDataInterface.__doc__ or "") == (
        "Writer for AUTOSAR versions:\n  - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
    )


@pytest.mark.parametrize("release", INACTIVE_RELEASES)
def test_nv_data_interface_writer_stub_in_inactive_releases(release):
    """Rule 0039.3: inactive releases inherit only the raising contract stub."""
    writer = ARXMLWriterFactory.create(release)
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    interface = document.createARPackage("AUTOSAR").createNvDataInterface("NvIf")
    with pytest.raises(NotImplementedError, match="Unsupported NvDataInterface"):
        writer.writeNvDataInterface(ET.Element("INTERFACES"), interface)


def test_arxml_writer_declares_only_contract_stub():
    src = inspect.getsource(ARXMLWriterFactory.create("2.0").writeNvDataInterface)
    assert "self.notImplemented(" in src
    assert "NV-DATA-INTERFACE" not in src


@pytest.mark.parametrize("release", LEGACY_ACTIVE_RELEASES + R4X_ACTIVE_RELEASES)
def test_nv_data_interface_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    interface = pkg.createNvDataInterface("MyNv")
    interface.setUuid(String().setValue("11111111-2222-3333-4444-555555555555"))
    interface.setIsService(Boolean().setValue("true"))
    interface.setServiceKind(ServiceProviderEnum().setValue(ServiceProviderEnum.ANY_STANDARDIZED))
    interface.createNvData("Nv1")

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        xml = open(file_path, encoding="utf-8").read()
        assert "<NV-DATA-INTERFACE" in xml
        assert 'UUID="11111111-2222-3333-4444-555555555555"' in xml
        assert "<IS-SERVICE>true</IS-SERVICE>" in xml
        assert "<NV-DATAS>" in xml
        if release in LEGACY_ACTIVE_RELEASES:
            assert "<DATA-ELEMENT-PROTOTYPE>" in xml
            assert "<SERVICE-KIND>" not in xml
        else:
            assert "<VARIABLE-DATA-PROTOTYPE>" in xml
            assert "<SERVICE-KIND>ANY-STANDARDIZED</SERVICE-KIND>" in xml

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)
        interface_2 = document_2.getARPackages()[0].getReferrableElement("MyNv", NvDataInterface)
        assert interface_2.getShortName() == "MyNv"
        assert interface_2.getUuid().getValue() == "11111111-2222-3333-4444-555555555555"
        assert interface_2.getIsService().getValue() is True
        if release not in LEGACY_ACTIVE_RELEASES:
            assert interface_2.getServiceKind().getValue() == ServiceProviderEnum.ANY_STANDARDIZED
        assert [nv.getShortName() for nv in interface_2.getNvDatas()] == ["Nv1"]
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


def test_empty_nv_datas_no_wrapper():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    document.createARPackage("AUTOSAR").createNvDataInterface("EmptyNv")

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        assert "<NV-DATAS>" not in open(file_path, encoding="utf-8").read()

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease("R26-11")
        ARXMLParser().load(file_path, document_2)
        assert document_2.getARPackages()[0].getReferrableElement("EmptyNv", NvDataInterface).getNvDatas() == []
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
