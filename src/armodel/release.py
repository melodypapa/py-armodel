"""AUTOSAR release ordering and release/XSD mapping."""

from typing import Dict, Optional, Tuple


class AUTOSARRelease:
    """Central AUTOSAR release table and xsi:schemaLocation helpers."""

    R4_NAMESPACE = "http://autosar.org/schema/r4.0"
    LEGACY_NAMESPACE = "http://autosar.org"

    #: Release whose behaviour the base ARXMLParser implements; the base
    #: ARXMLWriter is abstract and documents without a release fall back to
    #: ARXMLWriterR4_0_3 instead. The 2.x and 3.x releases share one schema
    #: filename, so schema-location sniffing resolves them to 3.2.3; use
    #: setARRelease() to select an earlier legacy writer explicitly.
    DEFAULT_RELEASE = "R23-11"

    RELEASE_XSD_MAPPINGS: Dict[str, str] = {
        "2.0": "autosar.xsd",
        "2.1.18": "autosar.xsd",
        "2.1.20": "autosar.xsd",
        "3.0.0": "AUTOSAR.xsd",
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
        "4.1.0": "AUTOSAR_4-1-0.xsd",
        "4.1.1": "AUTOSAR_4-1-1.xsd",
        "4.1.2": "AUTOSAR_4-1-2.xsd",
        "4.1.3": "AUTOSAR_4-1-3.xsd",
        "4.2.1": "AUTOSAR_4-2-1.xsd",
        "4.2.2": "AUTOSAR_4-2-2.xsd",
        "4.3.0": "AUTOSAR_4-3-0.xsd",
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

    LEGACY_XSD_ALIASES: Dict[str, str] = {
        "AUTOSAR_00043.xsd": "4.3.0",
    }

    RELEASES: Tuple[str, ...] = tuple(RELEASE_XSD_MAPPINGS.keys())
    _RELEASE_INDEX: Dict[str, int] = {release: index for index, release in enumerate(RELEASES)}
    _XSD_TO_RELEASE: Dict[str, str] = {xsd.lower(): release for release, xsd in RELEASE_XSD_MAPPINGS.items()}
    _XSD_TO_RELEASE.update({xsd.lower(): release for xsd, release in LEGACY_XSD_ALIASES.items()})

    @classmethod
    def release_index(cls, release: str) -> int:
        try:
            return cls._RELEASE_INDEX[release]
        except KeyError:
            raise ValueError("unknown AUTOSAR release <%s>" % release)

    @classmethod
    def schema_filename_from_location(cls, schema_location: Optional[str]) -> Optional[str]:
        if not schema_location:
            return None
        tokens = schema_location.split()
        if not tokens:
            return None
        return tokens[-1].replace("\\", "/").rsplit("/", 1)[-1].lower()

    @classmethod
    def release_from_schema_location(cls, schema_location: Optional[str]) -> Optional[str]:
        filename = cls.schema_filename_from_location(schema_location)
        if filename is None:
            return None
        return cls._XSD_TO_RELEASE.get(filename)

    @classmethod
    def schema_location_for_release(cls, release: str) -> str:
        namespace = cls.LEGACY_NAMESPACE if release.startswith(("2.", "3.")) else cls.R4_NAMESPACE
        return "%s %s" % (namespace, cls.RELEASE_XSD_MAPPINGS[release])
