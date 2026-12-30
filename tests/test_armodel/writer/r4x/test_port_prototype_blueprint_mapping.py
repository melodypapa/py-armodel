"""
Writer tests for PortPrototypeBlueprintMapping (R4.1.3 AUTOSAR_TPS_StandardizationTemplate
Table C.49, p.120).

Checks the two REF elements in XSD sequence order, their values, the empty case,
and write->parse round-trip across every active release writer (R4.0.3-R26-11);
inactive legacy releases refuse activation (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import (
    PortPrototypeBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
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


def _mapping() -> PortPrototypeBlueprintMapping:
    mapping = PortPrototypeBlueprintMapping()
    blueprint_ref = RefType()
    blueprint_ref.setDest("PORT-PROTOTYPE-BLUEPRINT")
    blueprint_ref.setValue("/Pkg/BlueprintPort")
    mapping.setPortPrototypeBlueprintRef(blueprint_ref)
    derived_ref = RefType()
    derived_ref.setDest("R-PORT-PROTOTYPE")
    derived_ref.setValue("/Pkg/DerivedPort")
    mapping.setDerivedPortPrototypeRef(derived_ref)
    return mapping


class TestWritePortPrototypeBlueprintMapping:
    def test_write_full_mapping_in_xsd_order(self, writer):
        root = ET.Element("BLUEPRINT-MAPS")
        writer.writePortPrototypeBlueprintMapping(root, _mapping())

        mapping_tag = root.find("PORT-PROTOTYPE-BLUEPRINT-MAPPING")
        assert mapping_tag is not None
        assert [child.tag for child in mapping_tag] == [
            "PORT-PROTOTYPE-BLUEPRINT-REF",
            "DERIVED-PORT-PROTOTYPE-REF",
        ]
        assert mapping_tag.find("PORT-PROTOTYPE-BLUEPRINT-REF").attrib["DEST"] == "PORT-PROTOTYPE-BLUEPRINT"
        assert mapping_tag.find("PORT-PROTOTYPE-BLUEPRINT-REF").text == "/Pkg/BlueprintPort"
        assert mapping_tag.find("DERIVED-PORT-PROTOTYPE-REF").attrib["DEST"] == "R-PORT-PROTOTYPE"
        assert mapping_tag.find("DERIVED-PORT-PROTOTYPE-REF").text == "/Pkg/DerivedPort"

    def test_write_empty_mapping_omits_refs(self, writer):
        root = ET.Element("BLUEPRINT-MAPS")
        writer.writePortPrototypeBlueprintMapping(root, PortPrototypeBlueprintMapping())

        mapping_tag = root.find("PORT-PROTOTYPE-BLUEPRINT-MAPPING")
        assert mapping_tag is not None
        assert list(mapping_tag) == []

    def test_write_and_reparse_round_trip(self, writer):
        root = ET.Element("BLUEPRINT-MAPS")
        writer.writePortPrototypeBlueprintMapping(root, _mapping())
        inner = ET.tostring(root).decode("utf-8")
        element = ET.fromstring(f"<AUTOSAR xmlns='{QNS}'>{inner}</AUTOSAR>")[0][0]

        recovered = PortPrototypeBlueprintMapping()
        ARXMLParser(options={"warning": True}).readPortPrototypeBlueprintMapping(element, recovered)

        assert recovered.getPortPrototypeBlueprintRef().getDest() == "PORT-PROTOTYPE-BLUEPRINT"
        assert recovered.getPortPrototypeBlueprintRef().getValue() == "/Pkg/BlueprintPort"
        assert recovered.getDerivedPortPrototypeRef().getDest() == "R-PORT-PROTOTYPE"
        assert recovered.getDerivedPortPrototypeRef().getValue() == "/Pkg/DerivedPort"

    def test_inactive_releases_refuse_activation(self):
        mapping = _mapping()
        for writer_class in (ARXMLWriterR2_0, ARXMLWriterR3_2_3):
            with pytest.raises(NotImplementedError, match="Unsupported PortPrototypeBlueprintMapping"):
                writer_class(options={"validate": False}).writePortPrototypeBlueprintMapping(ET.Element("BLUEPRINT-MAPS"), mapping)
