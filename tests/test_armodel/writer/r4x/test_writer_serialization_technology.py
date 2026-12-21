"""Writer round-trip tests for SerializationTechnology (legacy; R4.2.1
AUTOSAR_TPS_SystemTemplate.pdf Table 6.143, p.292; R23-11 XSD
SERIALIZATION-TECHNOLOGY, atp.Status="removed").

Serialized through writeSerializationTechnology; XSD group order (AUTOSAR_00052.xsd,
l.105010) is PROTOCOL → VERSION. writeSerializationTechnology must call
writeARElement exactly once for the ARElement level (S/T, UUID, SHORT-NAME).
The element is a package-level element (AR-PACKAGE choice, l.5441), so
writeARPackageElement must emit it.
"""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    DateTime,
    String,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import SerializationTechnology
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"

XSD_CHILD_ORDER = ["PROTOCOL", "VERSION"]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(ET.tostring(parent).decode("utf-8").replace("<SERIALIZATION-TECHNOLOGY>", "<SERIALIZATION-TECHNOLOGY xmlns='%s'>" % NS, 1))


def _string(value: str) -> String:
    s = String()
    s.setValue(value)
    return s


def _populate(tech: SerializationTechnology):
    tech.setProtocol(_string("SOMEIP"))
    tech.setVersion(_string("1.0"))


def _write(tech: SerializationTechnology) -> ET.Element:
    parent = ET.Element("AR-PACKAGE")
    ARXMLWriterR4_0_3().writeSerializationTechnology(parent, tech)
    return parent.find("SERIALIZATION-TECHNOLOGY")


class TestWriteSerializationTechnology:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_empty(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        node = _write(tech)
        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        _populate(tech)
        node = _write(tech)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER

    def test_write_full_field_values(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        _populate(tech)
        node = _write(tech)
        assert node.find("PROTOCOL").text == "SOMEIP"
        assert node.find("VERSION").text == "1.0"

    def test_round_trip_full(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        _populate(tech)
        node = _write(tech)
        reloaded = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        ARXMLParser().readSerializationTechnology(_with_ns(node), reloaded)
        assert reloaded.getShortName() == "Tech1"
        assert reloaded.getProtocol().getValue() == "SOMEIP"
        assert reloaded.getVersion().getValue() == "1.0"

    def test_round_trip_base_level_attributes(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        tech.setUuid(String().setValue(UUID_VALUE))
        tech.setChecksum(String().setValue("5"))
        tech.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))
        node = _write(tech)
        assert node.attrib["UUID"] == UUID_VALUE
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"
        reloaded = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        ARXMLParser().readSerializationTechnology(_with_ns(node), reloaded)
        assert reloaded.getUuid().getValue() == UUID_VALUE
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_round_trip_empty(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        node = _write(tech)
        reloaded = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        ARXMLParser().readSerializationTechnology(_with_ns(node), reloaded)
        assert reloaded.getProtocol() is None
        assert reloaded.getVersion() is None


class TestSerializationTechnologyDocumentRoundTrip:
    def test_round_trip_in_ar_package(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        document.schema_location = "http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd"
        pkg = document.createARPackage("TechPkg")
        tech = pkg.createSerializationTechnology("Tech1")
        _populate(tech)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            tech_2 = document_2.getARPackages()[0].getReferrableElement("Tech1", SerializationTechnology)
            assert isinstance(tech_2, SerializationTechnology)
            assert tech_2.getProtocol().getValue() == "SOMEIP"
            assert tech_2.getVersion().getValue() == "1.0"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
