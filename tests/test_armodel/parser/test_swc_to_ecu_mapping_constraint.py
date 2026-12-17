"""Reader tests for SwcToEcuMappingConstraint (legacy; R4.2.1 Table 5.8, p.126; R23-11 XSD SWC-TO-ECU-MAPPING-CONSTRAINT, atp.Status="removed").

XML group SWC-TO-ECU-MAPPING-CONSTRAINT (AUTOSAR_00052.xsd l.118014): COMPONENT-IREF,
ECU-INSTANCE-REFS (wrapper), SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE — read after the
abstract MAPPING-CONSTRAINT group (INTRODUCTION + VARIATION-POINT).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import SystemMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import SwcToEcuMappingConstraint
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _snip(inner: str) -> ET.Element:
    return ET.fromstring("<ROOT xmlns='%s'>%s</ROOT>" % (NS, inner))


def _constraint_xml(inner: str) -> str:
    return "<SYSTEM-MAPPING><SHORT-NAME>SystemMapping</SHORT-NAME><MAPPING-CONSTRAINTS><SWC-TO-ECU-MAPPING-CONSTRAINT>%s</SWC-TO-ECU-MAPPING-CONSTRAINT></MAPPING-CONSTRAINTS></SYSTEM-MAPPING>" % inner


class TestReadSwcToEcuMappingConstraint:
    def test_read_all_members_via_system_mapping(self):
        mapping = SystemMapping(AUTOSAR.getInstance(), "SystemMapping")
        root = _snip(
            _constraint_xml(
                "<INTRODUCTION><P><L-1>The constraint introduction.</L-1></P></INTRODUCTION>"
                "<COMPONENT-IREF>"
                "<CONTEXT-COMPOSITION-REF DEST='ROOT-SW-COMPOSITION-PROTOTYPE'>/CanSystem/TopLevelComposition</CONTEXT-COMPOSITION-REF>"
                "<TARGET-COMPONENT-REF DEST='SW-COMPONENT-PROTOTYPE'>/DemoApplication/SWC_ModifyEcho</TARGET-COMPONENT-REF>"
                "</COMPONENT-IREF>"
                "<ECU-INSTANCE-REFS>"
                "<ECU-INSTANCE-REF DEST='ECU-INSTANCE'>/CanSystem/EcuInstances/Ecu1</ECU-INSTANCE-REF>"
                "<ECU-INSTANCE-REF DEST='ECU-INSTANCE'>/CanSystem/EcuInstances/Ecu2</ECU-INSTANCE-REF>"
                "</ECU-INSTANCE-REFS>"
                "<SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE>DEDICATED</SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE>"
            )
        )
        ARXMLParser().readSystemMapping(root[0], mapping)

        constraints = mapping.getMappingConstraints()
        assert len(constraints) == 1
        constraint = constraints[0]
        assert isinstance(constraint, SwcToEcuMappingConstraint)

        assert constraint.getIntroduction().getPs()[0].getL1s()[0].getValue() == "The constraint introduction."

        iref = constraint.getComponentIRef()
        assert iref is not None
        assert iref.getContextCompositionRef().getValue() == "/CanSystem/TopLevelComposition"
        assert iref.getContextCompositionRef().getDest() == "ROOT-SW-COMPOSITION-PROTOTYPE"
        assert iref.getTargetComponentRef().getValue() == "/DemoApplication/SWC_ModifyEcho"
        assert iref.getTargetComponentRef().getDest() == "SW-COMPONENT-PROTOTYPE"

        ecu_refs = constraint.getEcuInstanceRefs()
        assert len(ecu_refs) == 2
        assert [ref.getValue() for ref in ecu_refs] == ["/CanSystem/EcuInstances/Ecu1", "/CanSystem/EcuInstances/Ecu2"]
        assert [ref.getDest() for ref in ecu_refs] == ["ECU-INSTANCE", "ECU-INSTANCE"]

        assert constraint.getSwcToEcuMappingConstraintType() is not None
        assert constraint.getSwcToEcuMappingConstraintType().getValue() == "DEDICATED"

    def test_read_variation_point_and_empty_wrappers(self):
        mapping = SystemMapping(AUTOSAR.getInstance(), "SystemMapping")
        root = _snip(_constraint_xml("<VARIATION-POINT/>" "<ECU-INSTANCE-REFS/>"))
        ARXMLParser().readSystemMapping(root[0], mapping)

        constraint = mapping.getMappingConstraints()[0]
        assert isinstance(constraint, SwcToEcuMappingConstraint)
        assert constraint.getVariationPoint() is not None
        assert constraint.getIntroduction() is None
        assert constraint.getComponentIRef() is None
        assert constraint.getEcuInstanceRefs() == []
        assert constraint.getSwcToEcuMappingConstraintType() is None
