"""Tests for release sniffing, factories and the load/save facade."""

import pytest

from armodel.arxml_io import ARXMLParserFactory, ARXMLWriterFactory, load, sniff_release
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1

VALID_R4_3_1 = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd">
  <AR-PACKAGES/>
</AUTOSAR>
"""

# xsd-skip: deliberately malformed to exercise XSD validation
INVALID_R4_3_1 = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd">
  <AR-PACKAGES><BOGUS/></AR-PACKAGES>
</AUTOSAR>
"""


def _write(tmp_path, name, content):
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")
    return path


def test_sniff_release_reads_the_schema_location(tmp_path):
    assert sniff_release(str(_write(tmp_path, "a.arxml", VALID_R4_3_1))) == "4.3.1"


def test_factory_selects_by_release_with_base_fallback():
    assert isinstance(ARXMLParserFactory.create("4.3.1"), ARXMLParserR4_3_1)
    assert isinstance(ARXMLParserFactory.create("R23-11"), ARXMLParserR23_11)
    assert type(ARXMLParserFactory.create(None)) is ARXMLParser


def test_factory_selects_from_the_file(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    assert isinstance(ARXMLParserFactory.create_from_file(path), ARXMLParserR4_3_1)


def test_facade_load_records_release_and_writer_matches(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    load(path, document)
    assert document.getARRelease() == "4.3.1"
    assert isinstance(ARXMLWriterFactory.create_for_document(document), ARXMLWriterR4_3_1)


def test_load_keeps_xsd_validation(tmp_path):
    path = str(_write(tmp_path, "bad.arxml", INVALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    with pytest.raises(ValueError, match="failed schema validation"):
        load(path, document)
