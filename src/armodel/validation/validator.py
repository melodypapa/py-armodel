import io
import os
import threading
import xml.etree.ElementTree as ET
from typing import Dict, List, Optional, Tuple

from lxml import etree

from armodel.release import AUTOSARRelease

XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"

SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "schemas")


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
        "autosar.xsd": os.path.join(SCHEMA_DIR, "R3.2.3", "AUTOSAR.xsd"),
        "autosar_00043.xsd": os.path.join(SCHEMA_DIR, "R4.3.0", "AUTOSAR_4-3-0.xsd"),
        "autosar_00044.xsd": os.path.join(SCHEMA_DIR, "R4.3.1", "AUTOSAR_00044.xsd"),
        "autosar_00046.xsd": os.path.join(SCHEMA_DIR, "R4.4.0", "AUTOSAR_00046.xsd"),
        "autosar_00047.xsd": os.path.join(SCHEMA_DIR, "R19-03", "AUTOSAR_00047.xsd"),
        "autosar_00048.xsd": os.path.join(SCHEMA_DIR, "R19-11", "AUTOSAR_00048.xsd"),
        "autosar_00049.xsd": os.path.join(SCHEMA_DIR, "R20-11", "AUTOSAR_00049.xsd"),
        "autosar_00050.xsd": os.path.join(SCHEMA_DIR, "R21-11", "AUTOSAR_00050.xsd"),
        "autosar_00051.xsd": os.path.join(SCHEMA_DIR, "R22-11", "AUTOSAR_00051.xsd"),
        "autosar_00052.xsd": os.path.join(SCHEMA_DIR, "R23-11", "AUTOSAR_00052.xsd"),
        "autosar_00053.xsd": os.path.join(SCHEMA_DIR, "R24-11", "AUTOSAR_00053.xsd"),
        "autosar_00054.xsd": os.path.join(SCHEMA_DIR, "R25-11", "AUTOSAR_00054.xsd"),
        "autosar_00054_compact.xsd": os.path.join(SCHEMA_DIR, "R25-11", "AUTOSAR_00054_COMPACT.xsd"),
        "autosar_00054_primitive_test.xsd": os.path.join(SCHEMA_DIR, "R25-11", "AUTOSAR_00054_PRIMITIVE_TEST.xsd"),
        "autosar_00054_strict.xsd": os.path.join(SCHEMA_DIR, "R25-11", "AUTOSAR_00054_STRICT.xsd"),
        "autosar_00054_strict_compact.xsd": os.path.join(SCHEMA_DIR, "R25-11", "AUTOSAR_00054_STRICT_COMPACT.xsd"),
        "autosar_00055.xsd": os.path.join(SCHEMA_DIR, "R26-11", "AUTOSAR_00055.xsd"),
        "autosar_4-0-3.xsd": os.path.join(SCHEMA_DIR, "R4.0.3", "AUTOSAR_4-0-3.xsd"),
        "autosar_4-0-3_compact.xsd": os.path.join(SCHEMA_DIR, "R4.0.3", "AUTOSAR_4-0-3_COMPACT.xsd"),
        "autosar_4-0-3_strict.xsd": os.path.join(SCHEMA_DIR, "R4.0.3", "AUTOSAR_4-0-3_STRICT.xsd"),
        "autosar_4-0-3_strict_compact.xsd": os.path.join(SCHEMA_DIR, "R4.0.3", "AUTOSAR_4-0-3_STRICT_COMPACT.xsd"),
        "autosar_4-1-1.xsd": os.path.join(SCHEMA_DIR, "R4.1.1", "AUTOSAR_4-1-1.xsd"),
        "autosar_4-1-1_compact.xsd": os.path.join(SCHEMA_DIR, "R4.1.1", "AUTOSAR_4-1-1_COMPACT.xsd"),
        "autosar_4-1-1_strict.xsd": os.path.join(SCHEMA_DIR, "R4.1.1", "AUTOSAR_4-1-1_STRICT.xsd"),
        "autosar_4-1-1_strict_compact.xsd": os.path.join(SCHEMA_DIR, "R4.1.1", "AUTOSAR_4-1-1_STRICT_COMPACT.xsd"),
        "autosar_4-1-2.xsd": os.path.join(SCHEMA_DIR, "R4.1.2", "AUTOSAR_4-1-2.xsd"),
        "autosar_4-1-3.xsd": os.path.join(SCHEMA_DIR, "R4.1.3", "AUTOSAR_4-1-3.xsd"),
        "autosar_4-2-1.xsd": os.path.join(SCHEMA_DIR, "R4.2.1", "AUTOSAR_4-2-1.xsd"),
        "autosar_4-2-2.xsd": os.path.join(SCHEMA_DIR, "R4.2.2", "AUTOSAR_4-2-2.xsd"),
        "autosar_4-3-0.xsd": os.path.join(SCHEMA_DIR, "R4.3.0", "AUTOSAR_4-3-0.xsd"),
    }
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
        target_namespace = self.get_schema_target_namespace(self.xsd_path)
        if (
            isinstance(document.tag, str)
            and document.tag.startswith("{" + AUTOSARRelease.LEGACY_NAMESPACE + "}")
            and target_namespace
            and target_namespace.startswith(AUTOSARRelease.LEGACY_NAMESPACE + "/")
        ):
            prefix = "{" + AUTOSARRelease.LEGACY_NAMESPACE + "}"
            replacement = "{" + target_namespace + "}"
            for element in document.iter():
                if isinstance(element.tag, str) and element.tag.startswith(prefix):
                    element.tag = replacement + element.tag[len(prefix) :]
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
            # Only the root start tag carries xsi:schemaLocation and the namespace;
            # iterparse avoids building the whole element tree for large ARXML files.
            _, root = next(ET.iterparse(io.BytesIO(data), events=("start",)))
        except (ET.ParseError, StopIteration):
            return None, None
        schema_location = root.attrib.get(XSI_SCHEMA_LOCATION)
        if not schema_location:
            return None, None
        filename = AUTOSARRelease.schema_filename_from_location(schema_location)
        xsd_path = cls._SCHEMA_PATHS.get(filename or "")
        tag = root.tag
        namespace = tag[1 : tag.index("}")] if isinstance(tag, str) and tag.startswith("{") else None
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
        target_namespace = cls.get_schema_target_namespace(xsd_path)
        if namespace == AUTOSARRelease.LEGACY_NAMESPACE:
            return not (target_namespace or "").startswith(AUTOSARRelease.LEGACY_NAMESPACE + "/")
        return namespace != target_namespace

    @classmethod
    def for_document(cls, data: bytes) -> Optional["ARXMLValidator"]:
        """Return a validator for the document, or None when no bundled schema matches or the document namespace differs from the schema target namespace."""
        xsd_path, namespace = cls.detect_schema_info(data)
        if xsd_path is None:
            return None
        target_namespace = cls.get_schema_target_namespace(xsd_path)
        if namespace == AUTOSARRelease.LEGACY_NAMESPACE and (target_namespace or "").startswith(AUTOSARRelease.LEGACY_NAMESPACE + "/"):
            return cls(xsd_path)
        if namespace != target_namespace:
            return None
        return cls(xsd_path)
