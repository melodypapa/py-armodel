"""Writer round-trip tests for ConstantSpecificationMapping (R26-11 Table 5.119)."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import ConstantSpecificationMapping
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR

    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    return ARXMLWriterR4_0_3()


def _parent():
    return ET.Element("PARENT")


def test_write_constant_specification_mapping(writer):
    parent = _parent()
    mapping = ConstantSpecificationMapping()
    mapping.setApplConstantRef(RefType().setValue("/Appl/Const"))
    mapping.setImplConstantRef(RefType().setValue("/Impl/Const"))

    writer.writeConstantSpecificationMapping(parent, mapping)

    tag = parent.find("CONSTANT-SPECIFICATION-MAPPING")
    assert tag is not None
    appl = tag.find("APPL-CONSTANT-REF")
    assert appl is not None
    assert appl.text == "/Appl/Const"
    impl = tag.find("IMPL-CONSTANT-REF")
    assert impl is not None
    assert impl.text == "/Impl/Const"


def test_write_constant_specification_mapping_release_docstrings(writer):
    """R26-11 Rule 0030.6: every write<Cls> documents the full XSD-active release span."""
    from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x

    releases = "R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
    for name in ("writeConstantSpecificationMapping", "writeConstantSpecificationMappingSet"):
        doc = getattr(BaseARXMLWriterR4x, name).__doc__ or ""
        assert releases in doc, name


def test_write_constant_specification_mapping_empty(writer):
    parent = _parent()
    writer.writeConstantSpecificationMapping(parent, ConstantSpecificationMapping())

    tag = parent.find("CONSTANT-SPECIFICATION-MAPPING")
    assert tag is not None
    assert tag.find("APPL-CONSTANT-REF") is None
    assert tag.find("IMPL-CONSTANT-REF") is None


def test_constant_specification_mapping_round_trip(writer):
    mapping = ConstantSpecificationMapping()
    mapping.setApplConstantRef(RefType().setValue("/Appl/Const"))
    mapping.setImplConstantRef(RefType().setValue("/Impl/Const"))

    parent = _parent()
    writer.writeConstantSpecificationMapping(parent, mapping)

    xml_text = ET.tostring(parent, encoding="unicode")
    reparsed = ET.fromstring(xml_text.replace("PARENT", "PARENT xmlns='%s'" % NS, 1))

    parser = ARXMLParser()
    constant_specification_mapping_obj = ConstantSpecificationMapping()
    parser.readConstantSpecificationMapping(reparsed[0], constant_specification_mapping_obj)
    reloaded = constant_specification_mapping_obj
    assert reloaded is not None
    assert reloaded.getApplConstantRef().getValue() == "/Appl/Const"
    assert reloaded.getImplConstantRef().getValue() == "/Impl/Const"


class TestConstantSpecificationMappingDocumentRoundTrip:
    def test_round_trip_full_field_values(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        document.schema_location = "http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd"
        pkg = document.createARPackage("MappingSets")
        mapping_set = pkg.createConstantSpecificationMappingSet("MySet")

        mapping = ConstantSpecificationMapping()
        appl_ref = RefType()
        appl_ref.setDest("CONSTANT-SPECIFICATION")
        appl_ref.setValue("/Consts/ApplConst")
        mapping.setApplConstantRef(appl_ref)
        impl_ref = RefType()
        impl_ref.setDest("CONSTANT-SPECIFICATION")
        impl_ref.setValue("/Consts/ImplConst")
        mapping.setImplConstantRef(impl_ref)
        mapping_set.addMapping(mapping)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            mapping_set_2 = document_2.getARPackages()[0].getConstantSpecificationMappingSets()[0]
            mappings_2 = mapping_set_2.getMappings()
            assert len(mappings_2) == 1
            assert mappings_2[0].getApplConstantRef() is not None
            assert mappings_2[0].getApplConstantRef().getDest() == "CONSTANT-SPECIFICATION"
            assert mappings_2[0].getApplConstantRef().getValue() == "/Consts/ApplConst"
            assert mappings_2[0].getImplConstantRef() is not None
            assert mappings_2[0].getImplConstantRef().getDest() == "CONSTANT-SPECIFICATION"
            assert mappings_2[0].getImplConstantRef().getValue() == "/Consts/ImplConst"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty_mappings(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        document.schema_location = "http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd"
        pkg = document.createARPackage("MappingSets")
        pkg.createConstantSpecificationMappingSet("EmptySet")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            mapping_set_2 = document_2.getARPackages()[0].getConstantSpecificationMappingSets()[0]
            assert mapping_set_2.getMappings() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
