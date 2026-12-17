import os
import threading
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional, Tuple

from lxml import etree

from armodel.release import R4_NAMESPACE, RELEASE_SCHEMA_VARIANTS, RELEASE_XSD_MAPPINGS, releases_for_namespace

XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"

SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "schemas")


def _release_schema_path(release: str) -> str:
    if release == "4.3.0":
        return os.path.join(SCHEMA_DIR, "R4.3", "AUTOSAR_4-3-0.xsd")
    directory = release if release.startswith("R") else "R" + release
    return os.path.join(SCHEMA_DIR, directory, RELEASE_XSD_MAPPINGS[release])


#: Registered release -> bundled XSD path; the validator resolves a document
#: through this table when its namespace identifies the release uniquely.
_RELEASE_SCHEMA_PATHS: Dict[str, str] = {release: _release_schema_path(release) for release in RELEASE_XSD_MAPPINGS}


class _AUTOSARResolver(etree.Resolver):
    def __init__(self, schema_dir: str, fallback_dir: Optional[str] = None) -> None:
        self.schema_dir = schema_dir
        self.fallback_dir = fallback_dir

    def resolve(self, url, id, context):
        candidate = os.path.join(self.schema_dir, os.path.basename(url))
        if os.path.exists(candidate):
            return self.resolve_filename(candidate, context)
        if self.fallback_dir is not None:
            fallback_candidate = os.path.join(self.fallback_dir, os.path.basename(url))
            if os.path.exists(fallback_candidate):
                return self.resolve_filename(fallback_candidate, context)
        return None


class ValidationError(object):
    def __init__(self, line: Optional[int], column: Optional[int], message: str, domain: str) -> None:
        self.line = line
        self.column = column
        self.message = message
        self.domain = domain

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ValidationError):
            return NotImplemented
        return (self.line, self.column, self.message, self.domain) == (other.line, other.column, other.message, other.domain)

    def __hash__(self) -> int:
        return hash((self.line, self.column, self.message, self.domain))

    def __repr__(self) -> str:
        return "ValidationError(line=%s, column=%s, message=%r, domain=%r)" % (self.line, self.column, self.message, self.domain)


class ARXMLValidator(object):
    _SCHEMA_PATHS: Dict[str, str] = {
        "autosar.xsd": _RELEASE_SCHEMA_PATHS["3.2.3"],
        "autosar_00043.xsd": _RELEASE_SCHEMA_PATHS["4.3.0"],
        "autosar_00044.xsd": _RELEASE_SCHEMA_PATHS["4.3.1"],
        "autosar_00046.xsd": _RELEASE_SCHEMA_PATHS["4.4.0"],
        "autosar_00047.xsd": _RELEASE_SCHEMA_PATHS["R19-03"],
        "autosar_00048.xsd": _RELEASE_SCHEMA_PATHS["R19-11"],
        "autosar_00049.xsd": _RELEASE_SCHEMA_PATHS["R20-11"],
        "autosar_00050.xsd": _RELEASE_SCHEMA_PATHS["R21-11"],
        "autosar_00051.xsd": _RELEASE_SCHEMA_PATHS["R22-11"],
        "autosar_00052.xsd": _RELEASE_SCHEMA_PATHS["R23-11"],
        "autosar_00053.xsd": _RELEASE_SCHEMA_PATHS["R24-11"],
        "autosar_00054.xsd": _RELEASE_SCHEMA_PATHS["R25-11"],
        "autosar_00055.xsd": _RELEASE_SCHEMA_PATHS["R26-11"],
        "autosar_4-0-3.xsd": _RELEASE_SCHEMA_PATHS["4.0.3"],
        "autosar_4-1-1.xsd": _RELEASE_SCHEMA_PATHS["4.1.1"],
        "autosar_4-1-2.xsd": _RELEASE_SCHEMA_PATHS["4.1.2"],
        "autosar_4-1-3.xsd": _RELEASE_SCHEMA_PATHS["4.1.3"],
        "autosar_4-2-1.xsd": _RELEASE_SCHEMA_PATHS["4.2.1"],
        "autosar_4-2-2.xsd": _RELEASE_SCHEMA_PATHS["4.2.2"],
        "autosar_4-3-0.xsd": _RELEASE_SCHEMA_PATHS["4.3.0"],
    }
    _SCHEMA_PATHS.update({variant: _RELEASE_SCHEMA_PATHS[release] for variant, release in RELEASE_SCHEMA_VARIANTS.items()})
    _SCHEMA_CACHE: Dict[str, etree.XMLSchema] = {}
    _SCHEMA_NS_CACHE: Dict[str, Optional[str]] = {}
    _LOCK = threading.Lock()

    def __init__(self, xsd_path: str) -> None:
        self.xsd_path = xsd_path

    @staticmethod
    def _new_parser(xsd_path: str) -> etree.XMLParser:
        parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
        parser.resolvers.add(_AUTOSARResolver(os.path.dirname(os.path.realpath(xsd_path)), fallback_dir=SCHEMA_DIR))
        return parser

    def validate_bytes(self, data: bytes) -> List[ValidationError]:
        parser = self._new_parser(self.xsd_path)
        try:
            document = etree.fromstring(data, parser)
        except etree.XMLSyntaxError as e:
            return [ValidationError(line=e.lineno, column=e.offset, message="XML syntax error: %s" % e.msg, domain="syntax")]
        schema = self.get_schema(self.xsd_path)
        try:
            valid = schema.validate(document)
        except etree.XMLSchemaValidateError as e:
            return [ValidationError(line=None, column=None, message="XML schema validation failed: %s" % e, domain="schema")]
        if valid:
            return []
        return [ValidationError(line=error.line, column=error.column, message=error.message, domain="schema") for error in schema.error_log]

    def validate_string(self, xml: str) -> List[ValidationError]:
        return self.validate_bytes(xml.encode("utf-8"))

    @classmethod
    def register_schema_file(cls, xsd_filename: str, xsd_path: str) -> None:
        cls._SCHEMA_PATHS[xsd_filename.lower()] = xsd_path

    @classmethod
    def detect_schema_info(cls, data: bytes) -> Tuple[Optional[str], Optional[str]]:
        try:
            root = ET.fromstring(data)
        except ET.ParseError:
            return None, None
        tag = root.tag
        namespace = tag[1 : tag.index("}")] if isinstance(tag, str) and tag.startswith("{") else None
        schema_location = root.attrib.get(XSI_SCHEMA_LOCATION)
        tokens = schema_location.split() if schema_location else []
        xsd_path = None
        if namespace and namespace != R4_NAMESPACE:
            candidates = releases_for_namespace(namespace)
            if candidates:
                xsd_path = _RELEASE_SCHEMA_PATHS.get(candidates[-1])
        if xsd_path is None and tokens:
            basename = tokens[-1].replace("\\", "/").rsplit("/", 1)[-1].lower()
            xsd_path = cls._SCHEMA_PATHS.get(basename)
        return xsd_path, namespace

    @classmethod
    def detect_schema_path(cls, data: bytes) -> Optional[str]:
        return cls.detect_schema_info(data)[0]

    @classmethod
    def get_schema(cls, xsd_path: str) -> etree.XMLSchema:
        key = os.path.realpath(xsd_path)
        with cls._LOCK:
            if key not in cls._SCHEMA_CACHE:
                parser = cls._new_parser(key)
                cls._SCHEMA_CACHE[key] = etree.XMLSchema(etree.parse(key, parser))
            return cls._SCHEMA_CACHE[key]

    @classmethod
    def get_schema_target_namespace(cls, xsd_path: str) -> Optional[str]:
        key = os.path.realpath(xsd_path)
        with cls._LOCK:
            if key not in cls._SCHEMA_NS_CACHE:
                root = ET.parse(key).getroot()
                cls._SCHEMA_NS_CACHE[key] = root.attrib.get("targetNamespace")
            return cls._SCHEMA_NS_CACHE[key]

    @classmethod
    def schema_namespace_mismatch(cls, data: bytes) -> bool:
        """True when the document names a bundled schema but its root namespace differs from the schema target namespace.

        The pre-R4 legacy namespace ``http://autosar.org`` is exempt: the bundled R3.x schemas use
        versioned target namespaces, and legacy documents are deliberately validated by namespace
        skipping, not by a mismatching schema.
        """
        xsd_path, namespace = cls.detect_schema_info(data)
        if xsd_path is None:
            return False
        if namespace == "http://autosar.org":
            return False
        return namespace != cls.get_schema_target_namespace(xsd_path)

    @classmethod
    def for_document(cls, data: bytes) -> Optional["ARXMLValidator"]:
        """Return a validator for the document, or None when no bundled schema matches or the document namespace differs from the schema target namespace."""
        xsd_path, namespace = cls.detect_schema_info(data)
        if xsd_path is None:
            return None
        if namespace != cls.get_schema_target_namespace(xsd_path):
            return None
        return cls(xsd_path)
