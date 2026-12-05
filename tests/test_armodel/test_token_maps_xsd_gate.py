"""Gate: enum token maps must only carry tokens the release XSDs enumerate.

Every ``*_XML_MAP`` defined in the parser and writer modules maps model enum
values to XML tokens; a token missing from a release's XSD enumeration means
that map emits (or accepts) schema-illegal text for documents of that release.
"""

import importlib
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
RELEASE_XSDS = {
    "R4.3.1": REPO_ROOT / "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd",
    "R23-11": REPO_ROOT / "autosar/R23-11/xsd/AUTOSAR_00052.xsd",
}
MODULES = ("armodel.parser.arxml_parser", "armodel.writer.arxml_writer")
XS = "{http://www.w3.org/2001/XMLSchema}"

#: Maps whose tokens include values the model inherits from newer releases;
#: their tokens may be absent from the R4.3.1 XSD but nowhere else.
R23_11_ONLY_TOKEN_MAPS = frozenset(
    {
        "DDS_DESTINATION_ORDER_KIND_XML_MAP",
        "DDS_DURABILITY_KIND_XML_MAP",
        "DDS_DURABILITY_SERVICE_HISTORY_KIND_XML_MAP",
        "DDS_HISTORY_KIND_XML_MAP",
        "DDS_LIVENESS_KIND_XML_MAP",
        "DDS_OWNERSHIP_KIND_XML_MAP",
        "DDS_RELIABILITY_KIND_XML_MAP",
        "DIAGNOSTIC_CLEAR_DTC_NOTIFICATION_XML_MAP",
        "DIAGNOSTIC_EVENT_COMBINATION_BEHAVIOR_XML_MAP",
        "DIAGNOSTIC_EVENT_COMBINATION_REPORTING_BEHAVIOR_XML_MAP",
        "DIAGNOSTIC_EVENT_WINDOW_TIME_XML_MAP",
        "DIAGNOSTIC_IUMPR_KIND_XML_MAP",
        "DIAGNOSTIC_RECORD_TRIGGER_XML_MAP",
        "DIAGNOSTIC_RESPONSE_ON_EVENT_ACTION_XML_MAP",
        "DISPLAY_PRESENTATION_XML_MAP",
        "TRANSMISSION_MODE_DEFINITION_XML_MAP",
    }
)


def _release_enumerations():
    enumerations = {}
    for release, path in RELEASE_XSDS.items():
        root = ET.parse(str(path)).getroot()
        enumerations[release] = {element.get("value") for element in root.iter(XS + "enumeration") if element.get("value")}
    return enumerations


def _token_maps():
    maps = {}
    for module_name in MODULES:
        module = importlib.import_module(module_name)
        for name, value in vars(module).items():
            if name.endswith("_XML_MAP") and isinstance(value, dict):
                maps.setdefault(name, []).append({str(token) for token in value.values()})
    return maps


def test_token_maps_agree_between_parser_and_writer():
    for name, copies in sorted(_token_maps().items()):
        assert len(copies) == 2, (name, "map is not defined in both the parser and the writer")
        assert copies[0] == copies[1], name


def test_token_map_tokens_are_release_legal():
    enumerations = _release_enumerations()
    for name, copies in sorted(_token_maps().items()):
        for release in RELEASE_XSDS:
            missing = copies[0] - enumerations[release]
            if name in R23_11_ONLY_TOKEN_MAPS and release == "R4.3.1":
                continue
            assert not missing, (release, name, sorted(missing))


def test_r23_11_only_allowlist_stays_complete():
    enums = _release_enumerations()
    maps = _token_maps()
    for name in R23_11_ONLY_TOKEN_MAPS:
        assert name in maps, name
        assert maps[name][0] - enums["R23-11"] == set(), name
