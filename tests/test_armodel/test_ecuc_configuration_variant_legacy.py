import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucModuleDef
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"
LEGACY_VARIANTS = ["VARIANT-POST-BUILD-LOADABLE", "VARIANT-POST-BUILD-SELECTABLE"]


@pytest.fixture(autouse=True)
def reset_autosar():
    document = AUTOSAR.getInstance()
    if document is not None:
        document.clear()
    yield
    document = AUTOSAR.getInstance()
    if document is not None:
        document.clear()


def test_parser_writer_round_trip_preserves_legacy_supported_config_variants():
    document = AUTOSAR.getInstance()
    assert document is not None
    document.clear()
    document.setARRelease("R23-11")
    module_def = EcucModuleDef(document.createARPackage("Pkg"), "ModuleDef")
    source = ET.fromstring(
        f"<ECUC-MODULE-DEF xmlns='{NS}'>"
        "<SHORT-NAME>ModuleDef</SHORT-NAME>"
        "<SUPPORTED-CONFIG-VARIANTS>"
        "<SUPPORTED-CONFIG-VARIANT>VARIANT-POST-BUILD-LOADABLE</SUPPORTED-CONFIG-VARIANT>"
        "<SUPPORTED-CONFIG-VARIANT>VARIANT-POST-BUILD-SELECTABLE</SUPPORTED-CONFIG-VARIANT>"
        "</SUPPORTED-CONFIG-VARIANTS>"
        "</ECUC-MODULE-DEF>"
    )

    parser = ARXMLParser(options={"warning": False})
    parser.readEcucModuleDef(source, module_def)
    assert [variant.getValue() for variant in module_def.getSupportedConfigVariants()] == LEGACY_VARIANTS
    output = ET.Element("ELEMENTS")
    ARXMLWriterR4_0_3().writeEcucModuleDef(output, module_def)
    written_module = output.find("ECUC-MODULE-DEF")

    assert written_module is not None
    assert [element.text or "" for element in written_module.findall("SUPPORTED-CONFIG-VARIANTS/SUPPORTED-CONFIG-VARIANT")] == LEGACY_VARIANTS
