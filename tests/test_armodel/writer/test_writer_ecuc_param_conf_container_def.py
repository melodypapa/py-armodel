"""
Tests for writing ECUC-PARAM-CONF-CONTAINER-DEF content —
EcucParamConfContainerDef, Table 2.4 (p.39, R23-11).

XSD group ECUC-PARAM-CONF-CONTAINER-DEF (AUTOSAR_00052.xsd l.53080) element order
(after the inherited ECUC-CONTAINER-DEF group): MULTIPLE-CONFIGURATION-CONTAINER,
PARAMETERS, REFERENCES, SUB-CONTAINERS. MULTIPLE-CONFIGURATION-CONTAINER carries
atp.Status="removed" and is modeled as a Rule 0019 legacy member — the release
XSD still declares it.

Round-trip counterpart: tests/test_armodel/parser/test_ecuc_param_conf_container_def.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


NS = "http://autosar.org/schema/r4.0"


def _ns(element: ET.Element) -> ET.Element:
    return ET.fromstring("<AUTOSAR xmlns='%s'>%s</AUTOSAR>" % (NS, ET.tostring(element).decode("utf-8")))[0]


class TestWriteEcucParamConfContainerDef:
    """Tests for writeEcucParamConfContainerDef — own element field values (Table 2.4)."""

    def _make(self):
        return EcucParamConfContainerDef(AUTOSAR.getInstance().createARPackage("Pkg_W"), "Container")

    def _write(self, container) -> ET.Element:
        parent = ET.Element("ELEMENTS")
        ARXMLWriterR4_0_3().writeEcucParamConfContainerDef(parent, container)
        return parent.find("ECUC-PARAM-CONF-CONTAINER-DEF")

    def test_write_empty(self):
        """Test that an EcucParamConfContainerDef without aggregations emits only the inherited content."""
        child_element = self._write(self._make())

        assert child_element.find("SHORT-NAME").text == "Container"
        assert child_element.find("MULTIPLE-CONFIGURATION-CONTAINER") is None
        assert child_element.find("PARAMETERS") is None
        assert child_element.find("REFERENCES") is None
        assert child_element.find("SUB-CONTAINERS") is None

    def test_write_parameters_references_subcontainers_in_xsd_order(self):
        """Test that the three aggregations are emitted in XSD group order."""
        container = self._make()
        mcc = Boolean()
        mcc.setValue(True)
        container.setMultipleConfigurationContainer(mcc)
        container.createEcucIntegerParamDef("P1")
        container.createEcucReferenceDef("R1")
        container.createEcucParamConfContainerDef("S1")

        child_element = self._write(container)

        tags = [c.tag for c in child_element]
        assert tags == ["SHORT-NAME", "MULTIPLE-CONFIGURATION-CONTAINER", "PARAMETERS", "REFERENCES", "SUB-CONTAINERS"]
        assert child_element.find("MULTIPLE-CONFIGURATION-CONTAINER").text == "true"
        assert child_element.find("PARAMETERS/ECUC-INTEGER-PARAM-DEF/SHORT-NAME").text == "P1"
        assert child_element.find("REFERENCES/ECUC-REFERENCE-DEF/SHORT-NAME").text == "R1"
        assert child_element.find("SUB-CONTAINERS/ECUC-PARAM-CONF-CONTAINER-DEF/SHORT-NAME").text == "S1"

    def test_round_trip_multiple_configuration_container(self):
        """Test that the Rule 0019 legacy member survives write → parse → write unchanged."""
        container = self._make()
        mcc = Boolean()
        mcc.setValue(True)
        container.setMultipleConfigurationContainer(mcc)

        child_element = self._write(container)

        reloaded = EcucParamConfContainerDef(AUTOSAR.getInstance().createARPackage("Pkg_R"), "Container")
        ARXMLParser().readEcucParamConfContainerDef(_ns(child_element), reloaded)
        assert reloaded.getMultipleConfigurationContainer().getValue() is True

        parent = ET.Element("ELEMENTS")
        ARXMLWriterR4_0_3().writeEcucParamConfContainerDef(parent, reloaded)
        rewritten = parent.find("ECUC-PARAM-CONF-CONTAINER-DEF")
        assert [c.tag for c in rewritten] == [c.tag for c in child_element]
