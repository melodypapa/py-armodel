"""Writer round-trip tests for SwcToEcuMappingConstraint (legacy; R4.2.1 Table 5.8, p.126; R23-11 XSD SWC-TO-ECU-MAPPING-CONSTRAINT, atp.Status="removed").

Serialized through the MAPPING-CONSTRAINTS wrapper of SystemMapping; own child
element order = XSD group SWC-TO-ECU-MAPPING-CONSTRAINT sequence
(AUTOSAR_00052.xsd l.118014): COMPONENT-IREF, ECU-INSTANCE-REFS,
SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE — emitted after the abstract
MAPPING-CONSTRAINT group (INTRODUCTION + VARIATION-POINT).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import SystemMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import ComponentInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import SwcToEcuMappingConstraint, SwcToEcuMappingConstraintType
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _introduction(text: str) -> DocumentationBlock:
    block = DocumentationBlock()
    paragraph = MultiLanguageParagraph()
    l1 = LParagraph()
    l1.setValue(text)
    paragraph.addL1(l1)
    block.addP(paragraph)
    return block


def _ref(value: str, dest: str) -> RefType:
    ref = RefType()
    ref.setValue(value)
    ref.setDest(dest)
    return ref


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<PARENT>", "<PARENT xmlns='%s'>" % NS, 1))


def _constraint_type(value: str) -> SwcToEcuMappingConstraintType:
    constraint_type = SwcToEcuMappingConstraintType()
    constraint_type.setValue(value)
    return constraint_type


class TestWriteSwcToEcuMappingConstraint:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_round_trip_via_system_mapping(self):
        mapping = SystemMapping(AUTOSAR.getInstance(), "SystemMapping")
        constraint = SwcToEcuMappingConstraint()
        constraint.setIntroduction(_introduction("The constraint introduction."))
        iref = ComponentInSystemInstanceRef()
        iref.setContextCompositionRef(_ref("/CanSystem/TopLevelComposition", "ROOT-SW-COMPOSITION-PROTOTYPE"))
        iref.setTargetComponentRef(_ref("/DemoApplication/SWC_ModifyEcho", "SW-COMPONENT-PROTOTYPE"))
        constraint.setComponentIRef(iref)
        constraint.addEcuInstanceRef(_ref("/CanSystem/EcuInstances/Ecu1", "ECU-INSTANCE"))
        constraint.addEcuInstanceRef(_ref("/CanSystem/EcuInstances/Ecu2", "ECU-INSTANCE"))
        constraint.setSwcToEcuMappingConstraintType(_constraint_type(SwcToEcuMappingConstraintType.ENUM_EXCLUSIVE))
        mapping.addMappingConstraint(constraint)

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeSystemMapping(parent, mapping)

        node = parent.find("SYSTEM-MAPPING/MAPPING-CONSTRAINTS/SWC-TO-ECU-MAPPING-CONSTRAINT")
        assert node is not None
        assert [child.tag for child in node] == [
            "INTRODUCTION",
            "COMPONENT-IREF",
            "ECU-INSTANCE-REFS",
            "SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE",
        ]
        assert node.find("COMPONENT-IREF/TARGET-COMPONENT-REF").text == "/DemoApplication/SWC_ModifyEcho"
        assert [child.text for child in node.findall("ECU-INSTANCE-REFS/ECU-INSTANCE-REF")] == [
            "/CanSystem/EcuInstances/Ecu1",
            "/CanSystem/EcuInstances/Ecu2",
        ]
        assert node.find("SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE").text == "EXCLUSIVE"

        reloaded = SystemMapping(AUTOSAR.getInstance(), "SystemMapping")
        ARXMLParser().readSystemMapping(_with_ns(parent)[0], reloaded)

        round_tripped = reloaded.getMappingConstraints()[0]
        assert isinstance(round_tripped, SwcToEcuMappingConstraint)
        assert round_tripped.getIntroduction().getPs()[0].getL1s()[0].getValue() == "The constraint introduction."
        assert round_tripped.getComponentIRef().getContextCompositionRef().getValue() == "/CanSystem/TopLevelComposition"
        assert round_tripped.getComponentIRef().getTargetComponentRef().getDest() == "SW-COMPONENT-PROTOTYPE"
        assert [ref.getValue() for ref in round_tripped.getEcuInstanceRefs()] == [
            "/CanSystem/EcuInstances/Ecu1",
            "/CanSystem/EcuInstances/Ecu2",
        ]
        assert [ref.getDest() for ref in round_tripped.getEcuInstanceRefs()] == ["ECU-INSTANCE", "ECU-INSTANCE"]
        assert round_tripped.getSwcToEcuMappingConstraintType().getValue() == "EXCLUSIVE"

    def test_empty_optional_members_emit_no_elements(self):
        mapping = SystemMapping(AUTOSAR.getInstance(), "SystemMapping")
        mapping.addMappingConstraint(SwcToEcuMappingConstraint())

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeSystemMapping(parent, mapping)

        node = parent.find("SYSTEM-MAPPING/MAPPING-CONSTRAINTS/SWC-TO-ECU-MAPPING-CONSTRAINT")
        assert node is not None
        assert list(node) == []

        reloaded = SystemMapping(AUTOSAR.getInstance(), "SystemMapping")
        ARXMLParser().readSystemMapping(_with_ns(parent)[0], reloaded)
        round_tripped = reloaded.getMappingConstraints()[0]
        assert isinstance(round_tripped, SwcToEcuMappingConstraint)
        assert round_tripped.getComponentIRef() is None
        assert round_tripped.getEcuInstanceRefs() == []
        assert round_tripped.getSwcToEcuMappingConstraintType() is None
