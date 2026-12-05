"""AUTOSAR release ordering and release/XSD mapping."""

from typing import Dict, Optional, Tuple

RELEASE_XSD_MAPPINGS: Dict[str, str] = {
    "3.2.3": "autosar.xsd",
    "4.0.3": "AUTOSAR_4-0-3.xsd",
    "4.1.0": "AUTOSAR_4-1-0.xsd",
    "4.1.1": "AUTOSAR_4-1-1.xsd",
    "4.1.2": "AUTOSAR_4-1-2.xsd",
    "4.1.3": "AUTOSAR_4-1-3.xsd",
    "4.2.1": "AUTOSAR_4-2-1.xsd",
    "4.2.2": "AUTOSAR_4-2-2.xsd",
    "4.3.0": "AUTOSAR_00043.xsd",
    "4.3.1": "AUTOSAR_00044.xsd",
    "4.4.0": "AUTOSAR_00046.xsd",
    "R19-11": "AUTOSAR_00048.xsd",
    "R20-11": "AUTOSAR_00049.xsd",
    "R21-11": "AUTOSAR_00050.xsd",
    "R22-11": "AUTOSAR_00051.xsd",
    "R23-11": "AUTOSAR_00052.xsd",
    "R24-11": "AUTOSAR_00053.xsd",
    "R25-11": "AUTOSAR_00054_COMPACT.xsd",
}

RELEASES: Tuple[str, ...] = tuple(RELEASE_XSD_MAPPINGS.keys())
_RELEASE_INDEX: Dict[str, int] = {release: index for index, release in enumerate(RELEASES)}
_XSD_TO_RELEASE: Dict[str, str] = {xsd.lower(): release for release, xsd in RELEASE_XSD_MAPPINGS.items()}


def release_index(release: str) -> int:
    try:
        return _RELEASE_INDEX[release]
    except KeyError:
        raise ValueError("unknown AUTOSAR release <%s>" % release)


def release_from_schema_location(schema_location: Optional[str]) -> Optional[str]:
    if not schema_location:
        return None
    tokens = schema_location.split()
    if not tokens:
        return None
    return _XSD_TO_RELEASE.get(tokens[-1].lower())
