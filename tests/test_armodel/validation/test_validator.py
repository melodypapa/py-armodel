import os

import pytest
from lxml import etree

from armodel.validation.validator import _RELEASE_SCHEMA_PATHS, ARXMLValidator, ValidationError

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
TINY_XSD = os.path.join(DATA_DIR, "tiny_autosar.xsd")

VALID_DOC = '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"' ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"' ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_TINY.xsd"/>'
INVALID_DOC = (  # xsd-skip: deliberately invalid fixture asserted to produce structured validation errors
    '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"'
    ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
    ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_TINY.xsd">'
    "<BOGUS/>"
    "</AUTOSAR>"
)


@pytest.fixture(autouse=True)
def _register_tiny_schema():
    ARXMLValidator.register_schema_file("AUTOSAR_TINY.xsd", TINY_XSD)
    yield


class TestDetectSchemaPath:
    def test_returns_tiny_xsd_for_registered_location(self):
        assert ARXMLValidator.detect_schema_path(VALID_DOC.encode("utf-8")) == TINY_XSD

    def test_detect_schema_info_returns_namespace(self):
        xsd_path, namespace = ARXMLValidator.detect_schema_info(VALID_DOC.encode("utf-8"))
        assert xsd_path == TINY_XSD
        assert namespace == "http://autosar.org/schema/r4.0"

    def test_returns_none_without_schema_location(self):
        assert ARXMLValidator.detect_schema_path(b'<AUTOSAR xmlns="http://autosar.org/schema/r4.0"/>') is None

    def test_returns_none_for_unbundled_schema(self):
        doc = '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"' ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"' ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_9-9-9.xsd"/>'
        assert ARXMLValidator.detect_schema_path(doc.encode("utf-8")) is None

    def test_returns_none_on_undetectable_release(self):
        assert ARXMLValidator.detect_schema_path(b"<NOT-XML/>") is None


class TestARXMLValidator:
    def test_valid_document_returns_no_errors(self):
        assert ARXMLValidator(TINY_XSD).validate_bytes(VALID_DOC.encode("utf-8")) == []

    def test_invalid_document_returns_structured_errors(self):
        errors = ARXMLValidator(TINY_XSD).validate_bytes(INVALID_DOC.encode("utf-8"))
        assert len(errors) >= 1
        assert all(isinstance(e, ValidationError) for e in errors)
        assert errors[0].line == 1
        assert "BOGUS" in errors[0].message

    def test_validate_string_accepts_str(self):
        assert ARXMLValidator(TINY_XSD).validate_string(VALID_DOC) == []

    def test_schema_compilation_is_cached(self):
        first = ARXMLValidator.get_schema(TINY_XSD)
        second = ARXMLValidator.get_schema(TINY_XSD)
        assert first is second

    def test_syntax_error_returns_domain_syntax(self):
        errors = ARXMLValidator(TINY_XSD).validate_bytes(b"<NOT-XML>")
        assert len(errors) == 1
        assert errors[0].domain == "syntax"

    def test_get_schema_target_namespace(self):
        assert ARXMLValidator.get_schema_target_namespace(TINY_XSD) == "http://autosar.org/schema/r4.0"

    def test_resolver_falls_back_to_shared_xml_xsd(self):
        importing_xsd = os.path.join(DATA_DIR, "importing_autosar.xsd")
        schema = ARXMLValidator.get_schema(importing_xsd)
        assert schema.validate(etree.fromstring(VALID_DOC.encode("utf-8")))

    def test_resolver_resolves_sibling_import(self):
        importing_xsd = os.path.join(DATA_DIR, "importing_local.xsd")
        schema = ARXMLValidator.get_schema(importing_xsd)
        assert schema is not None
        assert schema.validate(etree.fromstring('<HOST xmlns="http://example.org/host"/>'.encode("utf-8")))

    def test_external_entity_is_not_expanded(self, tmp_path):
        secret = tmp_path / "secret.txt"
        secret.write_text("SECRET-CONTENT", encoding="utf-8")
        payload = (
            '<!DOCTYPE AUTOSAR [<!ENTITY xxe SYSTEM "file://%s">]>'
            '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"'
            ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
            ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_TINY.xsd">&xxe;</AUTOSAR>'
        ) % secret

        errors = ARXMLValidator(TINY_XSD).validate_bytes(payload.encode("utf-8"))

        assert errors
        assert all("SECRET-CONTENT" not in error.message for error in errors)


class TestNamespaceMismatch:
    def test_known_schema_with_different_namespace_is_a_mismatch(self):
        document = (
            '<AUTOSAR xmlns="http://example.org/wrong"' ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"' ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_TINY.xsd"/>'
        )  # xsd-skip: wrong namespace deliberately mismatched

        assert ARXMLValidator.schema_namespace_mismatch(document.encode("utf-8")) is True
        assert ARXMLValidator.for_document(document.encode("utf-8")) is None

    def test_unknown_schema_is_not_a_namespace_mismatch(self):
        document = '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"' ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"' ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_9-9-9.xsd"/>'

        assert ARXMLValidator.schema_namespace_mismatch(document.encode("utf-8")) is False


class TestNamespaceFallbackDetection:
    def test_resolves_a_release_namespace_without_schema_location(self):
        document = b'<AUTOSAR xmlns="http://autosar.org/3.1.5"/>'

        assert ARXMLValidator.detect_schema_path(document) == _RELEASE_SCHEMA_PATHS["3.1.5"]
        assert ARXMLValidator.detect_schema_info(document)[1] == "http://autosar.org/3.1.5"

    def test_r4_namespace_without_schema_location_stays_undetected(self):
        assert ARXMLValidator.detect_schema_path(b'<AUTOSAR xmlns="http://autosar.org/schema/r4.0"/>') is None

    def test_ambiguous_r3_namespace_resolves_to_the_latest_release(self):
        document = b'<AUTOSAR xmlns="http://autosar.org/3.0.0"/>'

        assert ARXMLValidator.detect_schema_path(document) == _RELEASE_SCHEMA_PATHS["3.0.2"]

    def test_variant_basename_resolves_to_the_canonical_schema(self):
        document = (
            '<AUTOSAR xmlns="http://autosar.org/schema/r4.0"'
            ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
            ' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00054_COMPACT.xsd"/>'
        )

        assert ARXMLValidator.detect_schema_path(document.encode("utf-8")) == _RELEASE_SCHEMA_PATHS["R25-11"]

    def test_namespace_document_finds_a_validator(self):
        document = b'<AUTOSAR xmlns="http://autosar.org/3.1.5"/>'

        validator = ARXMLValidator.for_document(document)

        assert validator is not None
        assert ARXMLValidator.schema_namespace_mismatch(document) is False
