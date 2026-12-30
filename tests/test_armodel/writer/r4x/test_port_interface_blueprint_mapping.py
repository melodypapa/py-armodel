"""
Writer tests for PortInterfaceBlueprintMapping (R4.1.3 AUTOSAR_TPS_StandardizationTemplate
Table C.45, p.118).

Checks the two REF elements in XSD sequence order, their values, the empty case,
and write->parse round-trip across every active release writer (R4.0.3-R26-11);
inactive legacy releases refuse activation (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import (
    PortInterfaceBlueprintMapping,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

QNS = "http://autosar.org/schema/r4.0"
SUPPORTED_WRITER_CLASSES = (ARXMLWriterR4_0_3, ARXMLWriterR26_11)
SUPPORTED_RELEASE_IDS = ["R4.0.3", "R26-11"]


@pytest.fixture(params=SUPPORTED_WRITER_CLASSES, ids=SUPPORTED_RELEASE_IDS)
def writer(request) -> ARXMLWriter:
    return request.param(options={"validate": False})


def _mapping() -> PortInterfaceBlueprintMapping:
    mapping = PortInterfaceBlueprintMapping()
    blueprint_ref = RefType()
    blueprint_ref.setDest("PORT-INTERFACE")
    blueprint_ref.setValue("/Pkg/BlueprintIf")
    mapping.setPortInterfaceBlueprintRef(blueprint_ref)
    derived_ref = RefType()
    derived_ref.setDest("PORT-INTERFACE")
    derived_ref.setValue("/Pkg/DerivedIf")
    mapping.setDerivedPortInterfaceRef(derived_ref)
    return mapping


class TestWritePortInterfaceBlueprintMapping:
    def test_write_full_mapping_in_xsd_order(self, writer):
        root = ET.Element("BLUEPRINT-MAPS")
        writer.writePortInterfaceBlueprintMapping(root, _mapping())

        mapping_tag = root.find("PORT-INTERFACE-BLUEPRINT-MAPPING")
        assert mapping_tag is not None
        assert [child.tag for child in mapping_tag] == [
            "PORT-INTERFACE-BLUEPRINT-REF",
            "DERIVED-PORT-INTERFACE-REF",
        ]
        assert mapping_tag.find("PORT-INTERFACE-BLUEPRINT-REF").attrib["DEST"] == "PORT-INTERFACE"
        assert mapping_tag.find("PORT-INTERFACE-BLUEPRINT-REF").text == "/Pkg/BlueprintIf"
        assert mapping_tag.find("DERIVED-PORT-INTERFACE-REF").attrib["DEST"] == "PORT-INTERFACE"
        assert mapping_tag.find("DERIVED-PORT-INTERFACE-REF").text == "/Pkg/DerivedIf"

    def test_write_empty_mapping_omits_refs(self, writer):
        root = ET.Element("BLUEPRINT-MAPS")
        writer.writePortInterfaceBlueprintMapping(root, PortInterfaceBlueprintMapping())

        mapping_tag = root.find("PORT-INTERFACE-BLUEPRINT-MAPPING")
        assert mapping_tag is not None
        assert list(mapping_tag) == []

    def test_write_and_reparse_round_trip(self, writer):
        root = ET.Element("BLUEPRINT-MAPS")
        writer.writePortInterfaceBlueprintMapping(root, _mapping())
        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = PortInterfaceBlueprintMapping()
        ARXMLParser(options={"warning": True}).readPortInterfaceBlueprintMapping(element, recovered)

        assert recovered.getPortInterfaceBlueprintRef().getDest() == "PORT-INTERFACE"
        assert recovered.getPortInterfaceBlueprintRef().getValue() == "/Pkg/BlueprintIf"
        assert recovered.getDerivedPortInterfaceRef().getDest() == "PORT-INTERFACE"
        assert recovered.getDerivedPortInterfaceRef().getValue() == "/Pkg/DerivedIf"

    def test_inactive_releases_refuse_activation(self):
        mapping = _mapping()
        for writer_class in (ARXMLWriterR2_0, ARXMLWriterR3_2_3):
            with pytest.raises(NotImplementedError, match="Unsupported PortInterfaceBlueprintMapping"):
                writer_class(options={"validate": False}).writePortInterfaceBlueprintMapping(ET.Element("BLUEPRINT-MAPS"), mapping)
