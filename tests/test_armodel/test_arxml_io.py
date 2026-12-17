"""Tests for release sniffing, factories and the load/save facade."""

import logging

import pytest

from armodel.arxml_io import ARXMLParserFactory, ARXMLWriterFactory, load, sniff_release
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11
from armodel.release import RELEASES, release_from_schema_location, schema_location_for_release
from armodel.writer.arxml_writer import ARXMLWriter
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


def test_factory_records_the_release_on_the_instance():
    assert ARXMLParserFactory.create("4.3.1").release == "4.3.1"
    assert ARXMLParserFactory.create(None).release is None
    assert ARXMLWriterFactory.create("R23-11").release == "R23-11"
    assert ARXMLWriterFactory.create(None).release is None
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    assert ARXMLWriterFactory.create_for_document(document).release == "R23-11"


def test_factory_warns_when_a_declared_release_has_no_dedicated_class(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.arxml_io"):
        assert type(ARXMLParserFactory.create("4.2.2")) is ARXMLParser
        assert type(ARXMLWriterFactory.create("4.2.2")) is ARXMLWriter
    parser_warnings = [r for r in caplog.records if "parser" in r.message and "4.2.2" in r.message]
    writer_warnings = [r for r in caplog.records if "writer" in r.message and "4.2.2" in r.message]
    assert len(parser_warnings) == 1
    assert len(writer_warnings) == 1


def test_factory_is_silent_for_mapped_and_undeclared_releases(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.arxml_io"):
        ARXMLParserFactory.create("4.3.1")
        ARXMLParserFactory.create(None)
        ARXMLWriterFactory.create("R23-11")
        ARXMLWriterFactory.create(None)
    assert caplog.records == []


AMBIGUOUS_SCHEMA_LOCATIONS = ("3.0.1", "3.0.2")  # xsd-skip: both declare ns 3.0.0 + AUTOSAR.xsd; the emitted location cannot distinguish them


def test_schema_location_for_release_round_trips_through_the_sniffer():
    for release in RELEASES:
        if release in AMBIGUOUS_SCHEMA_LOCATIONS:
            continue
        assert release_from_schema_location(schema_location_for_release(release)) == release


R3_1_5_NO_LOCATION = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/3.1.5">
  <AR-PACKAGES/>
</AUTOSAR>
"""  # xsd-skip: sniffing fixture; the root namespace is what matters

AMBIGUOUS_R3_0_0 = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/3.0.0">
  <AR-PACKAGES/>
</AUTOSAR>
"""  # xsd-skip: sniffing fixture; the root namespace is what matters


def test_sniff_release_falls_back_to_the_root_namespace(tmp_path):
    assert sniff_release(str(_write(tmp_path, "r315.arxml", R3_1_5_NO_LOCATION))) == "3.1.5"


def test_sniff_release_assumes_the_latest_release_of_an_ambiguous_namespace(tmp_path, caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.arxml_io"):
        assert sniff_release(str(_write(tmp_path, "r300.arxml", AMBIGUOUS_R3_0_0))) == "3.0.2"
    assert any("3.0.2" in record.getMessage() for record in caplog.records)


def test_sniff_release_assumes_the_r4_lineage_default_without_a_warning(tmp_path, caplog):
    doc = VALID_R4_3_1.replace(' xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd"', "")
    with caplog.at_level(logging.WARNING, logger="armodel.arxml_io"):
        assert sniff_release(str(_write(tmp_path, "r4.arxml", doc))) == "R26-11"
    assert caplog.records == []


def test_factory_release_option_overrides_the_sniffer(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    assert ARXMLParserFactory.create_from_file(path, {"release": "4.2.2"}).release == "4.2.2"


def test_writer_factory_release_option_overrides_the_document():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    assert ARXMLWriterFactory.create_for_document(document, {"release": "4.3.1"}).release == "4.3.1"


def test_set_schema_location_derives_the_release_from_the_namespace():
    document = AUTOSAR.getInstance()
    document.clear()
    document.ar_release = None
    document.setSchemaLocation("http://autosar.org/3.1.5 AUTOSAR.xsd")
    assert document.getARRelease() == "3.1.5"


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
