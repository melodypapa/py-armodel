"""Tests for release sniffing and the parser/writer factories."""

import logging

import pytest

from armodel.factory import ARXMLParserFactory, ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11
from armodel.release import AUTOSARRelease
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r2_1_18 import ARXMLWriterR2_1_18
from armodel.writer.legacy.arxml_writer_r2_1_20 import ARXMLWriterR2_1_20
from armodel.writer.legacy.arxml_writer_r3_0_1 import ARXMLWriterR3_0_1
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1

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
    assert ARXMLParserFactory.sniff_release(str(_write(tmp_path, "a.arxml", VALID_R4_3_1))) == "4.3.1"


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
    with caplog.at_level(logging.WARNING, logger="armodel.factory"):
        assert type(ARXMLParserFactory.create("4.2.2")) is ARXMLParser
        assert type(ARXMLWriterFactory.create("4.2.2")).__name__ == "ARXMLWriterR4_2_2"
    parser_warnings = [r for r in caplog.records if "parser" in r.message and "4.2.2" in r.message]
    writer_warnings = [r for r in caplog.records if "writer" in r.message and "4.2.2" in r.message]
    assert len(parser_warnings) == 1
    assert writer_warnings == []


def test_factory_is_silent_for_mapped_and_undeclared_releases(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.factory"):
        ARXMLParserFactory.create("4.3.1")
        ARXMLParserFactory.create(None)
        ARXMLWriterFactory.create("R23-11")
        ARXMLWriterFactory.create(None)
    assert caplog.records == []


def test_factory_has_a_dedicated_writer_for_every_release(caplog):
    assert set(ARXMLWriterFactory._WRITERS) == set(AUTOSARRelease.RELEASES)
    with caplog.at_level(logging.WARNING, logger="armodel.factory"):
        for release in AUTOSARRelease.RELEASES:
            writer = ARXMLWriterFactory.create(release)
            assert writer.release == release
            token = release.replace(".", "_").replace("-", "_")
            expected = "ARXMLWriter" + (token if release.startswith("R") else "R" + token)
            assert type(writer).__name__ == expected
    assert caplog.records == []


def test_factory_falls_back_for_an_unknown_release(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.factory"):
        assert type(ARXMLWriterFactory.create("R99-99")) is ARXMLWriterR4_0_3
    assert any("ARXMLWriterR4_0_3" in record.message for record in caplog.records)


def test_save_uses_writer_release_when_document_has_none(tmp_path):
    document = AUTOSAR.getInstance()
    document.clear()
    writer = ARXMLWriterFactory.create("4.3.1", options={"validate": False})
    target = tmp_path / "a.arxml"
    writer.save(str(target), document)
    assert "AUTOSAR_00044.xsd" in target.read_text(encoding="utf-8")


def test_save_warns_when_writer_and_document_releases_differ(tmp_path, caplog):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.3.1")
    writer = ARXMLWriterFactory.create("R23-11", options={"validate": False})
    target = tmp_path / "a.arxml"
    with caplog.at_level(logging.WARNING):
        writer.save(str(target), document)
    assert any("differs from document release" in record.message and "using the writer release" in record.message for record in caplog.records)
    assert "AUTOSAR_00052.xsd" in target.read_text(encoding="utf-8")


def test_factory_selects_the_r4_0_3_writer_without_warning(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.factory"):
        assert type(ARXMLWriterFactory.create("4.0.3")) is ARXMLWriterR4_0_3
    assert caplog.records == []


def test_factory_selects_legacy_writers_without_warning(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.factory"):
        assert type(ARXMLWriterFactory.create("2.0")) is ARXMLWriterR2_0
        assert type(ARXMLWriterFactory.create("2.1.18")) is ARXMLWriterR2_1_18
        assert type(ARXMLWriterFactory.create("2.1.20")) is ARXMLWriterR2_1_20
        assert type(ARXMLWriterFactory.create("3.0.1")) is ARXMLWriterR3_0_1
        assert type(ARXMLWriterFactory.create("3.2.3")) is ARXMLWriterR3_2_3
    assert caplog.records == []


def test_r3_schema_location_sniffs_as_3_2_3():
    # All 3.x releases share one schema filename, so sniffing resolves to the last of them.
    location = AUTOSARRelease.schema_location_for_release("3.0.1")
    assert AUTOSARRelease.release_from_schema_location(location) == "3.2.3"


def test_schema_location_for_release_round_trips_through_the_sniffer():
    for release in ("3.2.3", "4.3.1", "R19-03", "R23-11", "R26-11"):
        assert AUTOSARRelease.release_from_schema_location(AUTOSARRelease.schema_location_for_release(release)) == release


def test_factory_selects_from_the_file(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    assert isinstance(ARXMLParserFactory.create_from_file(path), ARXMLParserR4_3_1)


def test_load_records_release_and_writer_matches(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    ARXMLParserFactory.load(path, document)
    assert document.getARRelease() == "4.3.1"
    assert isinstance(ARXMLWriterFactory.create_for_document(document), ARXMLWriterR4_3_1)


def test_load_uses_the_singleton_when_document_is_omitted(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    assert ARXMLParserFactory.load(path) is document
    assert document.getARRelease() == "4.3.1"


def test_load_keeps_xsd_validation(tmp_path):
    path = str(_write(tmp_path, "bad.arxml", INVALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    with pytest.raises(ValueError, match="failed schema validation"):
        ARXMLParserFactory.load(path, document)


def test_save_picks_the_writer_from_the_document_release(tmp_path):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.3.1")
    target = tmp_path / "a.arxml"
    ARXMLWriterFactory.save(str(target), document)
    assert "AUTOSAR_00044.xsd" in target.read_text(encoding="utf-8")
