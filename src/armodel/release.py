"""AUTOSAR release ordering and release/XSD mapping."""

from typing import Dict, Optional, Tuple

R4_NAMESPACE = "http://autosar.org/schema/r4.0"
LEGACY_NAMESPACE = "http://autosar.org"

#: Release whose behaviour the base ARXMLParser/ARXMLWriter implement; documents
#: without an explicit release fall back to it.
DEFAULT_RELEASE = "R23-11"

#: Release -> bundled XSD filename. Only releases whose XSD ships in
#: ``src/armodel/validation/schemas/<release>/`` are listed here; the dict order
#: is the chronological release order used by :func:`release_index`.
RELEASE_XSD_MAPPINGS: Dict[str, str] = {
    "3.0.1": "AUTOSAR.xsd",
    "3.0.2": "AUTOSAR.xsd",
    "3.0.3": "AUTOSAR.xsd",
    "3.0.4": "AUTOSAR.xsd",
    "3.0.5": "AUTOSAR.xsd",
    "3.0.6": "AUTOSAR.xsd",
    "3.0.7": "AUTOSAR.xsd",
    "3.1.1": "autosar.xsd",
    "3.1.2": "autosar.xsd",
    "3.1.3": "autosar.xsd",
    "3.1.4": "autosar.xsd",
    "3.1.5": "AUTOSAR.xsd",
    "3.2.1": "AUTOSAR.xsd",
    "3.2.2": "AUTOSAR.xsd",
    "3.2.3": "AUTOSAR.xsd",
    "4.0.3": "AUTOSAR_4-0-3.xsd",
    "4.1.1": "AUTOSAR_4-1-1.xsd",
    "4.1.2": "AUTOSAR_4-1-2.xsd",
    "4.1.3": "AUTOSAR_4-1-3.xsd",
    "4.2.1": "AUTOSAR_4-2-1.xsd",
    "4.2.2": "AUTOSAR_4-2-2.xsd",
    "4.3.0": "AUTOSAR_00043.xsd",
    "4.3.1": "AUTOSAR_00044.xsd",
    "4.4.0": "AUTOSAR_00046.xsd",
    "R19-03": "AUTOSAR_00047.xsd",
    "R19-11": "AUTOSAR_00048.xsd",
    "R20-11": "AUTOSAR_00049.xsd",
    "R21-11": "AUTOSAR_00050.xsd",
    "R22-11": "AUTOSAR_00051.xsd",
    "R23-11": "AUTOSAR_00052.xsd",
    "R24-11": "AUTOSAR_00053.xsd",
    "R25-11": "AUTOSAR_00054.xsd",
    "R26-11": "AUTOSAR_00055.xsd",
}

#: Release -> target namespace of its bundled XSD; releases absent from this
#: table (the whole R4+ lineage) share :data:`R4_NAMESPACE`.
RELEASE_NAMESPACES: Dict[str, str] = {
    "3.0.1": "http://autosar.org/3.0.0",
    "3.0.2": "http://autosar.org/3.0.0",
    "3.0.3": "http://autosar.org/3.0.2",
    "3.0.4": "http://autosar.org/3.0.3",
    "3.0.5": "http://autosar.org/3.0.4",
    "3.0.6": "http://autosar.org/3.0.6",
    "3.0.7": "http://autosar.org/3.0.7",
    "3.1.1": "http://autosar.org/3.1.0",
    "3.1.2": "http://autosar.org/3.1.1",
    "3.1.3": "http://autosar.org/3.1.2",
    "3.1.4": "http://autosar.org/3.1.4",
    "3.1.5": "http://autosar.org/3.1.5",
    "3.2.1": "http://autosar.org/3.2.1",
    "3.2.2": "http://autosar.org/3.2.2",
    "3.2.3": "http://autosar.org/3.2.3",
}

#: Schema filenames that identify a release although the file itself is not
#: bundled under that name (upstream variant schemas and the retired
#: AUTOSAR_4-3-0/4-3-1 naming); recognized by the sniffer, resolved to the
#: release's bundled schema by the validator.
RELEASE_SCHEMA_VARIANTS: Dict[str, str] = {
    "autosar_00043.xsd": "4.3.0",
    "autosar_4-0-3_compact.xsd": "4.0.3",
    "autosar_4-0-3_strict.xsd": "4.0.3",
    "autosar_4-0-3_strict_compact.xsd": "4.0.3",
    "autosar_4-1-1_compact.xsd": "4.1.1",
    "autosar_4-1-1_strict.xsd": "4.1.1",
    "autosar_4-1-1_strict_compact.xsd": "4.1.1",
    "autosar_00054_compact.xsd": "R25-11",
    "autosar_00054_strict.xsd": "R25-11",
    "autosar_00054_strict_compact.xsd": "R25-11",
    "autosar_00054_primitive_test.xsd": "R25-11",
}

RELEASES: Tuple[str, ...] = tuple(RELEASE_XSD_MAPPINGS.keys())
_RELEASE_INDEX: Dict[str, int] = {release: index for index, release in enumerate(RELEASES)}
_BASENAME_TO_RELEASES: Dict[str, Tuple[str, ...]] = {}
for _release, _xsd in RELEASE_XSD_MAPPINGS.items():
    _BASENAME_TO_RELEASES[_xsd.lower()] = _BASENAME_TO_RELEASES.get(_xsd.lower(), ()) + (_release,)
for _basename, _release in RELEASE_SCHEMA_VARIANTS.items():
    _BASENAME_TO_RELEASES[_basename] = _BASENAME_TO_RELEASES.get(_basename, ()) + (_release,)
_NAMESPACE_TO_RELEASES: Dict[str, Tuple[str, ...]] = {}
for _release, _namespace in RELEASE_NAMESPACES.items():
    _NAMESPACE_TO_RELEASES[_namespace] = _NAMESPACE_TO_RELEASES.get(_namespace, ()) + (_release,)
_NAMESPACE_TO_RELEASES[R4_NAMESPACE] = tuple(release for release in RELEASES if release not in RELEASE_NAMESPACES)


def release_index(release: str) -> int:
    try:
        return _RELEASE_INDEX[release]
    except KeyError:
        raise ValueError("unknown AUTOSAR release <%s>" % release)


def _schema_basename(token: str) -> str:
    return token.replace("\\", "/").rsplit("/", 1)[-1].lower()


def release_from_schema_location(schema_location: Optional[str]) -> Optional[str]:
    if not schema_location:
        return None
    tokens = schema_location.split()
    if not tokens:
        return None
    candidates = _BASENAME_TO_RELEASES.get(_schema_basename(tokens[-1]), ())
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]
    if len(tokens) >= 2:
        namespace = tokens[0]
        narrowed = tuple(release for release in candidates if RELEASE_NAMESPACES.get(release) == namespace)
        if narrowed:
            return narrowed[-1]
        if namespace == R4_NAMESPACE:
            return candidates[-1]
        return None
    return candidates[-1]


def releases_for_namespace(namespace: Optional[str]) -> Tuple[str, ...]:
    """Returns the registered releases whose bundled XSD declares this target namespace."""
    if not namespace:
        return ()
    return _NAMESPACE_TO_RELEASES.get(namespace, ())


def schema_location_for_release(release: str) -> str:
    if release not in RELEASE_XSD_MAPPINGS:
        raise ValueError("unknown AUTOSAR release <%s>" % release)
    namespace = RELEASE_NAMESPACES.get(release, R4_NAMESPACE)
    return "%s %s" % (namespace, RELEASE_XSD_MAPPINGS[release])
