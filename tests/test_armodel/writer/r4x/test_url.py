"""Writer tests for the XSD-only Url class."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import MimeTypeString, UriString
from armodel.models.M2.MSR.Documentation.BlockElements import Url
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestUrlWriter:
    def test_set_url_writes_text_mime_type_and_ar_object_attributes(self):
        url = Url()
        url.setValue(UriString().setValue("https://example.com"))
        url.setMimeType(MimeTypeString().setValue("text/plain"))

        checksum = url.getChecksum()
        assert checksum is None

        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setUrl(element, "URL", url)

        written = element.find("URL")
        assert written is not None
        assert written.text == "https://example.com"
        assert written.attrib["MIME-TYPE"] == "text/plain"

    def test_set_url_omits_none(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setUrl(element, "URL", None)

        assert element.find("URL") is None

    def test_set_url_writes_ar_object_attributes(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String

        url = Url()
        url.setValue(UriString().setValue("urn:roundtrip"))
        url.setChecksum(String().setValue("abc123"))
        url.setTimestamp(String().setValue("2026-01-01"))

        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setUrl(element, "URL", url)

        written = element.find("URL")
        assert written.attrib["S"] == "abc123"
        assert written.attrib["T"] == "2026-01-01"
        assert written.text == "urn:roundtrip"

    def test_url_write_read_roundtrip(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String

        url = Url()
        url.setValue(UriString().setValue("urn:roundtrip"))
        url.setMimeType(MimeTypeString().setValue("application/json"))
        url.setChecksum(String().setValue("sum"))
        url.setTimestamp(String().setValue("2026-02-02"))

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setUrl(parent, "URL", url)
        wrapped = '<PARENT xmlns="http://autosar.org/schema/r4.0">' + ET.tostring(parent.find("URL"), encoding="unicode") + "</PARENT>"
        parsed = ARXMLParser().getUrl(ET.fromstring(wrapped), "URL")

        assert parsed.getValue().getValue() == "urn:roundtrip"
        assert parsed.getMimeType().getValue() == "application/json"
        assert parsed.getChecksum().getValue() == "sum"
        assert parsed.getTimestamp().getValue() == "2026-02-02"
