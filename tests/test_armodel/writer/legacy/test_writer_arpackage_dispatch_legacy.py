"""Tests for the R3.x writer ARPackage dispatch of 3.x-only elements."""

import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    AUTOSAR.getInstance().new()
    return ARXMLWriterR3_2_3()


def test_module_configuration_dispatch_creates_correct_xml_tag(writer):
    package = AUTOSAR.getInstance().createARPackage("Pkg")
    element = package.createModuleConfiguration("Elem")
    parent = ET.Element("ELEMENTS")

    writer.writeARPackageElement(parent, element)

    assert len(parent) == 1
    assert parent[0].tag == "MODULE-CONFIGURATION"
    assert parent[0].find("SHORT-NAME").text == "Elem"
