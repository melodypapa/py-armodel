"""Parser tests for SerializationTechnology (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.143, p.292; R23-11 XSD SERIALIZATION-TECHNOLOGY, atp.Status="removed").

The R23-11 XSD group (AUTOSAR_00052.xsd, l.105010) carries PROTOCOL and VERSION
(both STRING) in that order. readSerializationTechnology must call readARElement
exactly once for the ARElement level (S/T, UUID, SHORT-NAME). The element is a
package-level element (AR-PACKAGE choice, l.5441), so readARPackageElements must
create it.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import SerializationTechnology
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestReadSerializationTechnology:
    def test_read_full(self):
        xml = f"""<SERIALIZATION-TECHNOLOGY xmlns='{NS}'>
            <SHORT-NAME>Tech1</SHORT-NAME>
            <PROTOCOL>SOMEIP</PROTOCOL>
            <VERSION>1.0</VERSION>
        </SERIALIZATION-TECHNOLOGY>"""
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        ARXMLParser().readSerializationTechnology(ET.fromstring(xml), tech)

        assert tech.getShortName() == "Tech1"
        assert tech.getProtocol().getValue() == "SOMEIP"
        assert tech.getVersion().getValue() == "1.0"

    def test_read_base_level_attributes(self):
        xml = f"""<SERIALIZATION-TECHNOLOGY xmlns='{NS}' UUID='{UUID_VALUE}' S='5' T='2025-04-04T00:00:00Z'>
            <SHORT-NAME>Tech1</SHORT-NAME>
        </SERIALIZATION-TECHNOLOGY>"""
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        ARXMLParser().readSerializationTechnology(ET.fromstring(xml), tech)

        assert tech.getUuid().getValue() == UUID_VALUE
        assert tech.getChecksum().getValue() == "5"
        assert tech.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_read_minimal(self):
        xml = f"""<SERIALIZATION-TECHNOLOGY xmlns='{NS}'><SHORT-NAME>Tech1</SHORT-NAME></SERIALIZATION-TECHNOLOGY>"""
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        ARXMLParser().readSerializationTechnology(ET.fromstring(xml), tech)

        assert tech.getProtocol() is None
        assert tech.getVersion() is None

    def test_read_ar_package_element_dispatch(self):
        xml = f"""<AR-PACKAGE xmlns='{NS}'><ELEMENTS>
            <SERIALIZATION-TECHNOLOGY><SHORT-NAME>Tech1</SHORT-NAME><PROTOCOL>SOMEIP</PROTOCOL></SERIALIZATION-TECHNOLOGY>
        </ELEMENTS></AR-PACKAGE>"""
        package = AUTOSAR.getInstance().createARPackage("Pkg")
        ARXMLParser().readARPackageElements(ET.fromstring(xml), package)

        tech = package.getReferrableElement("Tech1", SerializationTechnology)
        assert isinstance(tech, SerializationTechnology)
        assert tech.getProtocol().getValue() == "SOMEIP"
