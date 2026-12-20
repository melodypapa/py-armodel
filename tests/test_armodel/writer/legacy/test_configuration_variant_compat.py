"""ConfigurationVariant (R3.2.3) enum-validation compatibility gate.

Rule 0031: an enum literal IS its XML wire token; model-level validation lives in
``AREnum.value`` / ``setValue`` and reader rejection routes through ``notImplemented``.
This file pins both sides against the bundled R3.2.3 XSD simpleType.
"""

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import ModuleConfiguration
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import ConfigurationVariant
from armodel.parser.arxml_parser import ARXMLParser
from armodel.validation.validator import ARXMLValidator
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3

R3_XSD = Path(__file__).resolve().parents[4] / "src/armodel/validation/schemas/R3.2.3/AUTOSAR.xsd"
_XS = "{http://www.w3.org/2001/XMLSchema}"
LEGACY_NS = "http://autosar.org"
XSD_NS = "http://autosar.org/3.2.3"
R3_RELEASE = "3.2.3"

FACETS = (
    "VARIANT-LINK-TIME",
    "VARIANT-POST-BUILD",
    "VARIANT-POST-BUILD-LOADABLE",
    "VARIANT-POST-BUILD-SELECTABLE",
    "VARIANT-PRE-COMPILE",
)

INVALID_TOKENS = ("LINK", "VARIANT-LINKTIME", "", "variant-pre-compile")


@pytest.fixture(autouse=True)
def _fresh_document():
    AUTOSAR.getInstance().new()
    yield


def _xsd_facets():
    for simple_type in ET.parse(str(R3_XSD)).getroot().iter(_XS + "simpleType"):
        if simple_type.get("name") == "CONFIGURATION-VARIANT":
            return tuple(e.get("value") for e in simple_type.iter(_XS + "enumeration"))
    raise AssertionError("R3.2.3 XSD has no CONFIGURATION-VARIANT simpleType")


def _write_variant(path, token):
    document = AUTOSAR.getInstance()
    document.setARRelease(R3_RELEASE)
    package = document.createARPackage("CvPkg")
    module_configuration = package.createModuleConfiguration("Os")
    module_configuration.setImplementationConfigVariant(ConfigurationVariant().setValue(token))
    ARXMLWriterR3_2_3().save(str(path), document)
    return path.read_bytes()


def _validate_against_r3(data):
    aligned = data.replace(LEGACY_NS.encode(), XSD_NS.encode())
    return ARXMLValidator(str(R3_XSD)).validate_bytes(aligned)


def test_literals_match_r3_xsd_facets_both_directions():
    assert _xsd_facets() == FACETS
    assert tuple(ConfigurationVariant().getEnumValues()) == FACETS


def test_set_value_accepts_only_xsd_facets():
    variant = ConfigurationVariant()
    for token in FACETS:
        assert variant.setValue(token) is variant
        assert variant.getValue() == token
    for token in INVALID_TOKENS:
        with pytest.raises(ValueError):
            variant.setValue(token)
    variant.setValue("VARIANT-PRE-COMPILE")
    variant.setValue(None)
    assert variant.getValue() == "VARIANT-PRE-COMPILE"


def test_emitted_token_validates_against_r3_xsd(tmp_path):
    data = _write_variant(tmp_path / "valid.arxml", "VARIANT-POST-BUILD-LOADABLE")
    assert b"VARIANT-POST-BUILD-LOADABLE" in data
    assert _validate_against_r3(data) == []

    bogus = data.replace(b"VARIANT-POST-BUILD-LOADABLE", b"VARIANT-LINKTIME")
    errors = _validate_against_r3(bogus)
    assert errors and "enumeration" in errors[0].message


def test_parser_rejects_unknown_token_per_rule_0031(tmp_path):
    path = tmp_path / "unknown.arxml"
    _write_variant(path, "VARIANT-PRE-COMPILE")
    path.write_bytes(path.read_bytes().replace(b"VARIANT-PRE-COMPILE", b"VARIANT-LINKTIME"))

    with pytest.raises(NotImplementedError, match="VARIANT-LINKTIME"):
        ARXMLParser(options={"warning": False, "validate": False}).load(str(path), AUTOSAR.getInstance())

    AUTOSAR.getInstance().new()
    ARXMLParser(options={"warning": True, "validate": False}).load(str(path), AUTOSAR.getInstance())
    package = AUTOSAR.getInstance().getARPackages()[0]
    module_configuration = package.getReferrableElement("Os", ModuleConfiguration)
    assert module_configuration.getImplementationConfigVariant() is None
