"""Legacy 2.x/3.x writer shape for ClientServerToSignalGroupMapping.applicationError.

Legacy XSDs wrap the application error in ``APPLICATION-ERRORS`` /
``APPLICATION-ERROR-MAPPING``; R4.0.3+ emit ``APPLICATION-ERROR`` directly.
"""

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping, ClientServerToSignalGroupMapping
from armodel.parser.arxml_parser import ARXMLParser
from armodel.release import AUTOSARRelease

NS = "http://autosar.org/schema/r4.0"


def _xsd_path(release):
    directory = Path("src/armodel/validation/schemas") / ("R" + release if release[0].isdigit() else release)
    filename = AUTOSARRelease.RELEASE_XSD_MAPPINGS[release]
    path = directory / filename
    if path.exists():
        return path
    matches = [p for p in directory.glob("*.xsd") if p.name.lower() == filename.lower()] if directory.is_dir() else []
    return matches[0] if matches else None


def _legacy_releases():
    releases = []
    for release in AUTOSARRelease.RELEASES[: AUTOSARRelease.RELEASES.index("4.0.3")]:
        path = _xsd_path(release)
        if path is None:
            continue
        schema = path.read_text(encoding="utf-8", errors="replace")
        group = re.search(r'<xsd:group name="CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING">(.*?)</xsd:group>', schema, re.S)
        if group is not None and 'name="APPLICATION-ERRORS"' in group.group(1):
            releases.append(release)
    return releases


def _mapping():
    ref = RefType()
    ref.setDest("SYSTEM-SIGNAL")
    ref.setValue("/AUTOSAR/System/S/AppErr")
    mapping = ClientServerToSignalGroupMapping()
    mapping.setApplicationError(ApplicationErrorMapping().setSystemSignal(ref))
    return mapping


@pytest.mark.parametrize("release", _legacy_releases())
def test_legacy_writer_emits_application_errors_wrapper(release):
    parent = ET.Element("PARENT", {"xmlns": NS})
    ARXMLWriterFactory.create(release).writeClientServerToSignalGroupMapping(parent, _mapping())
    element = parent.find("CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
    assert element.find("APPLICATION-ERROR") is None
    wrapper = element.find("APPLICATION-ERRORS")
    assert wrapper is not None
    error = wrapper.find("APPLICATION-ERROR-MAPPING")
    assert error is not None
    ref = error.find("SYSTEM-SIGNAL-REF")
    assert ref.attrib["DEST"] == "SYSTEM-SIGNAL"
    assert ref.text == "/AUTOSAR/System/S/AppErr"
    reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
    round_tripped = ARXMLParser().readClientServerToSignalGroupMapping(reparsed.find("{%s}CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING" % NS))
    assert round_tripped.getApplicationError().getSystemSignal().getValue() == "/AUTOSAR/System/S/AppErr"


@pytest.mark.parametrize("release", _legacy_releases())
def test_legacy_write_application_error_mapping_override(release):
    parent = ET.Element("PARENT", {"xmlns": NS})
    ARXMLWriterFactory.create(release).writeApplicationErrorMapping(parent, _mapping().getApplicationError())
    assert parent.find("APPLICATION-ERRORS/APPLICATION-ERROR-MAPPING/SYSTEM-SIGNAL-REF") is not None
    assert parent.find("APPLICATION-ERROR") is None


def test_legacy_writer_reuses_application_error_mapping_helper():
    import ast

    base_path = Path("src/armodel/writer/legacy/base_arxml_writer_legacy.py")
    leaf_path = Path("src/armodel/writer/legacy/arxml_writer_r2_1_18.py")
    base = next(n for n in ast.parse(base_path.read_text(encoding="utf-8")).body if isinstance(n, ast.ClassDef) and n.name == "BaseARXMLWriterLegacy")
    leaf = next(n for n in ast.parse(leaf_path.read_text(encoding="utf-8")).body if isinstance(n, ast.ClassDef) and n.name == "ARXMLWriterR2_1_18")
    base_methods = {n.name: n for n in base.body if isinstance(n, ast.FunctionDef)}
    leaf_methods = {n.name: n for n in leaf.body if isinstance(n, ast.FunctionDef)}
    base_text = base_path.read_text(encoding="utf-8")
    leaf_text = leaf_path.read_text(encoding="utf-8")
    stub = ast.get_source_segment(base_text, base_methods["writeApplicationErrorMapping"])
    error_helper = ast.get_source_segment(leaf_text, leaf_methods["writeApplicationErrorMapping"])
    aggregator = ast.get_source_segment(base_text, base_methods["writeClientServerToSignalGroupMapping"])
    assert "notImplemented(" in stub
    assert "self.writeApplicationErrorMappingContent(" in error_helper
    assert "self.writeApplicationErrorMapping(" in aggregator
    assert "self.writeARObject(" not in error_helper
    assert "APPLICATION-ERROR-MAPPING" not in aggregator


def test_r4_0_3_writer_keeps_direct_application_error():
    parent = ET.Element("PARENT", {"xmlns": NS})
    ARXMLWriterFactory.create("4.0.3").writeClientServerToSignalGroupMapping(parent, _mapping())
    element = parent.find("CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
    assert element.find("APPLICATION-ERRORS") is None
    assert element.find("APPLICATION-ERROR/SYSTEM-SIGNAL-REF") is not None
