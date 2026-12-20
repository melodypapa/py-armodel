"""Reader/writer tests for ModeTransition (CP_TPS_BSWModuleDescriptionTemplate, Table 4.12)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeDeclarationGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _group() -> ModeDeclarationGroup:
    return ModeDeclarationGroup(AUTOSAR.getInstance().createARPackage("AUTOSAR"), "grp")


def _build_full() -> ModeDeclarationGroup:
    group = _group()
    transition = group.createModeTransition("t1")
    transition.setEnteredModeRef(RefType().setValue("/AUTOSAR/grp/m2"))
    transition.setExitedModeRef(RefType().setValue("/AUTOSAR/grp/m1"))
    transition.setUuid(String().setValue("u1"))
    transition.setCategory("cat")
    return group


class TestModeTransitionWriter:
    def test_write_element_order(self):
        """XSD MODE-TRANSITION group sequences the two refs after the Identifiable level."""
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeModeDeclarationGroupModeTransition(element, _build_full())

        assert [child.tag for child in element[0][0]] == ["SHORT-NAME", "CATEGORY", "ENTERED-MODE-REF", "EXITED-MODE-REF"]

    def test_incoming_identifiable_fields_are_read(self):
        """The reader must consume the whole Identifiable level, not only S/T."""
        wire = ET.fromstring(
            f'<ROOT xmlns="{NS}"><MODE-TRANSITIONS><MODE-TRANSITION UUID="u1">'
            f"<SHORT-NAME>t1</SHORT-NAME><CATEGORY>cat</CATEGORY>"
            f'<ENTERED-MODE-REF DEST="MODE-DECLARATION">/AUTOSAR/grp/m2</ENTERED-MODE-REF>'
            f'<EXITED-MODE-REF DEST="MODE-DECLARATION">/AUTOSAR/grp/m1</EXITED-MODE-REF>'
            f"</MODE-TRANSITION></MODE-TRANSITIONS></ROOT>"
        )
        group = _group()

        ARXMLParser().readModeDeclarationGroupModeTransition(wire, group)

        transition = group.getModeTransitions()[0]
        assert transition.getUuid().getValue() == "u1"
        assert transition.getCategory().getValue() == "cat"
        assert transition.getEnteredModeRef().getValue() == "/AUTOSAR/grp/m2"
        assert transition.getExitedModeRef().getValue() == "/AUTOSAR/grp/m1"

    def test_round_trip_preserves_identifiable_and_refs(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeModeDeclarationGroupModeTransition(element, _build_full())
        wire = ET.fromstring(ET.tostring(element, encoding="unicode").replace("<PARENT", '<PARENT xmlns="%s"' % NS, 1))

        reparsed = _group()
        ARXMLParser().readModeDeclarationGroupModeTransition(wire, reparsed)

        transition = reparsed.getModeTransitions()[0]
        assert transition.getUuid().getValue() == "u1"
        assert transition.getCategory().getValue() == "cat"
        assert transition.getEnteredModeRef().getValue() == "/AUTOSAR/grp/m2"
        assert transition.getExitedModeRef().getValue() == "/AUTOSAR/grp/m1"
