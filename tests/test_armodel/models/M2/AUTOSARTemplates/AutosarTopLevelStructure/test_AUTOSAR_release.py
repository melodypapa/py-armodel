"""Tests for the document AUTOSAR release API."""

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.release import AUTOSARRelease

R4_3_1_DOC = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd">
  <AR-PACKAGES/>
</AUTOSAR>
"""


def test_setARRelease_stores_and_exposes_release():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.3.1")
    assert document.getARRelease() == "4.3.1"
    assert document.schema_location == "http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd"


def test_setSchemaLocation_derives_release():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setSchemaLocation("http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd")
    assert document.getARRelease() == "R23-11"


def test_setSchemaLocation_uses_shared_release_lookup():
    document = AUTOSAR.getInstance()
    document.clear()
    location = "http://autosar.org autosar.xsd"
    document.setSchemaLocation(location)
    assert document.getARRelease() == AUTOSARRelease.release_from_schema_location(location)
    assert document.getARRelease() == "3.2.3"


def test_clear_resets_release():
    document = AUTOSAR.getInstance()
    document.setARRelease("R23-11")
    document.clear()
    assert document.getARRelease() is None


def test_parser_records_release_from_document_schema_location(tmp_path):
    path = tmp_path / "r4_3_1.arxml"
    path.write_text(R4_3_1_DOC, encoding="utf-8")
    document = AUTOSAR.getInstance()
    document.clear()
    parser = ARXMLParser(options={"validate": False})
    parser.load(str(path), document)
    assert document.getARRelease() == "4.3.1"
