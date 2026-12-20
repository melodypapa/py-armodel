"""Writer/parser tests for ModeDeclaration (CP_TPS_BSWModuleDescriptionTemplate, Table 4.11)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeDeclaration, ModeDeclarationGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"
T = "2024-01-01T00:00:00+00:00"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _group() -> ModeDeclarationGroup:
    return ModeDeclarationGroup(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "grp")


def _build_full() -> ModeDeclaration:
    m = _group().createModeDeclaration("m1")
    m.setValue(PositiveInteger().setValue("7"))
    m.setUuid(String().setValue("u1"))
    m.setCategory("cat")
    m.setVariationPoint(VariationPoint())
    return m


class TestModeDeclarationWriter:
    def test_write_element_order(self):
        """XSD group MODE-DECLARATION sequences VALUE then VARIATION-POINT (offset 10000)."""
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeModeDeclaration(element, _build_full())

        assert [child.tag for child in element[0]] == ["SHORT-NAME", "CATEGORY", "VALUE", "VARIATION-POINT"]

    def test_write_identifiable_attributes(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeModeDeclaration(element, _build_full())

        written = element[0]
        assert written.attrib.get("UUID") == "u1"
        category = written.find("CATEGORY")
        assert category is not None and category.text == "cat"

    def test_incoming_identifiable_and_vp_are_read(self):
        wire = ET.fromstring(
            f'<ROOT xmlns="{NS}"><MODE-DECLARATIONS><MODE-DECLARATION UUID="u1">'
            f"<SHORT-NAME>m1</SHORT-NAME><CATEGORY>cat</CATEGORY><VALUE>7</VALUE><VARIATION-POINT/>"
            f"</MODE-DECLARATION></MODE-DECLARATIONS></ROOT>"
        )
        group = _group()

        ARXMLParser().readModeDeclarationGroupModeDeclaration(wire, group)

        m = group.getModeDeclarations()[0]
        assert m.getUuid().getValue() == "u1"
        assert m.getCategory().getValue() == "cat"
        assert m.getVariationPoint() is not None
        assert m.getValue().getValue() == 7

    def test_value_round_trip(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeModeDeclaration(element, _build_full())
        value = element[0].find("VALUE")
        assert value is not None and value.text == "7"
