"""Reader tests for the XSD-only Url class."""

import xml.etree.ElementTree as ET

from armodel.models import Url
from armodel.parser.arxml_parser import ARXMLParser


class TestUrlParser:
    def test_get_url_reads_text_mime_type_and_ar_object_attributes(self):
        parser = ARXMLParser()
        element = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"><URL S="checksum" T="2024-01-01" MIME-TYPE="text/plain">https://example.com</URL></PARENT>')

        url = parser.readUrl(element, Url())

        assert url.getValue().getValue() == "https://example.com"
        assert url.getMimeType().getValue() == "text/plain"
        assert url.getChecksum().getValue() == "checksum"
        assert url.getTimestamp().getValue() == "2024-01-01"

    def test_get_url_returns_empty_object_when_optional_content_is_absent(self):
        url = ARXMLParser().readUrl(ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"/>'), Url())

        assert url is None

    def test_get_url_without_mime_type_or_text(self):
        element = ET.fromstring('<PARENT xmlns="http://autosar.org/schema/r4.0"><URL S="s" T="2024-01-01"/></PARENT>')

        url = ARXMLParser().readUrl(element, Url())

        assert url.getMimeType() is None
        assert url.getValue() is None
        assert url.getChecksum().getValue() == "s"
        assert url.getTimestamp().getValue() == "2024-01-01"
