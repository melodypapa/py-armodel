"""Tests for the generated AUTOSAR version support and writer class table."""

import re
from xml.etree import ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.release import AUTOSARRelease
from scripts import generate_version_writer_class_table as generator

XSD_NS = "http://www.w3.org/2001/XMLSchema"
CLASSIC_RELEASES = ["2.0", "2.1.18", "2.1.20"] + ["3.0.%d" % index for index in range(1, 8)] + ["3.1.%d" % index for index in range(1, 6)] + ["3.2.1", "3.2.2", "3.2.3"]
#: Folder -> release of the schema it holds, for every folder whose name differs from that release.
RENAMED = {"R2.1": "2.1.20", "R2.1.19": "2.1.18", "R3.0.0": "3.0.7", "R3.1": "3.1.5", "R3.2": "3.2.3", "R4.1": "4.1.3", "R4.2": "4.2.2", "R4.3": "4.3.0"}


@pytest.fixture(scope="module")
def schemas():
    return generator.xsd_releases()


@pytest.fixture(scope="module")
def releases(schemas):
    return [item.release for item in schemas]


@pytest.fixture(scope="module")
def rows():
    return generator.build_rows()


@pytest.fixture(scope="module")
def by_name(rows):
    return {row.class_name: row for row in rows}


@pytest.fixture(scope="module")
def document():
    return generator.render_document()


def _table(document, heading):
    """Header row and data rows of the markdown table under a heading, every cell stripped."""
    section = re.split(r"\n#{2,3} ", document.split("\n%s\n" % heading, 1)[1], 1)[0]
    lines = [line for line in section.splitlines() if line.startswith("|")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines[:1] + lines[2:]]


def _ticks(releases, **spans):
    """One tick per release; every keyword names a tick constant and the inclusive ``first:last`` ranges that carry it."""
    result = [""] * len(releases)
    for name, ranges in spans.items():
        for item in ranges:
            first, last = item.split(":")
            for index in range(releases.index(first), releases.index(last) + 1):
                result[index] = getattr(generator, name)
    return tuple(result)


def _cells(**spans):
    """One cell per writer column; every keyword names a cell value and the inclusive ``first:last`` ranges that carry it."""
    result = [generator.NONE] * len(generator.VERSION_WRITERS)
    writer_releases = [release for release, _leaf in generator.VERSION_WRITERS]
    for value, ranges in spans.items():
        for item in ranges:
            first, last = item.split(":")
            for index in range(writer_releases.index(first), writer_releases.index(last) + 1):
                result[index] = value
    return tuple(result)


def _declared(path):
    names = set()
    for node in ET.parse(str(path)).getroot():
        name = node.get("name")
        if name and node.tag.startswith(generator.XSD_NS) and node.tag[len(generator.XSD_NS) :] in generator.DECLARATION_TAGS:
            names.add(generator._normalize(name))
    return names


def test_committed_table_matches_current_state():
    ok, message = generator.validate()
    assert ok, message


def test_rows_cover_every_index_class_once_in_index_order(rows):
    expected = [row[1] for row in generator._index_rows()]
    assert [row.class_name for row in rows] == expected
    assert len(expected) == len(set(expected))
    assert len(expected) > 1000
    assert all(row.group for row in rows)


def test_render_is_deterministic():
    assert generator.render_document() == generator.render_document()


def test_columns_follow_the_writer_factory():
    releases = [release for release, _leaf in generator.VERSION_WRITERS]
    # 3.0.0 and 4.1.0 have factory writers but no bundled XSD of their own.
    assert set(ARXMLWriterFactory._WRITERS) - set(releases) == {"3.0.0", "4.1.0"}
    assert releases == sorted(releases, key=AUTOSARRelease.RELEASES.index)
    chains = generator.writer_chains()
    assert list(chains) == releases
    for release, chain in chains.items():
        mro = type(ARXMLWriterFactory.create(release)).__mro__
        assert [cls.__name__ for cls in mro[: len(chain)]] == chain


def test_cells_name_the_defining_writer_class_or_a_state(rows):
    chains = generator.writer_chains()
    for row in rows:
        assert len(row.cells) == len(generator.VERSION_WRITERS)
        for (release, _leaf), cell in zip(generator.VERSION_WRITERS, row.cells):
            if cell not in generator.SPECIAL_CELLS:
                names = cell.split(" / ")
                assert names == [name for name in chains[release] if name in names]
    cells = {cell for row in rows for cell in row.cells}
    assert cells > set(generator.SPECIAL_CELLS)
    owners = {name for cell in cells for name in cell.split(" / ")} - set(generator.SPECIAL_CELLS)
    assert owners <= {name for chain in chains.values() for name in chain}
    assert "BaseARXMLWriterLegacy" in owners
    assert "BaseARXMLWriterR4x" in owners


def test_every_release_folder_is_read_once_oldest_first(schemas, releases):
    folders = sorted(path.name for path in generator.SCHEMAS_ROOT.iterdir() if path.is_dir())
    assert sorted(folder for item in schemas for folder in item.folders) == folders
    assert releases == sorted(releases, key=generator._release_order)
    assert releases[: len(CLASSIC_RELEASES)] == CLASSIC_RELEASES
    assert [release for release in releases if release in AUTOSARRelease.RELEASES] == [release for release in AUTOSARRelease.RELEASES if release not in ("4.1.0", "3.0.0")]


def test_release_is_read_from_every_header_wording():
    legacy = "  <!--\nDocument Version: 3.3.0\nDocument Status: Final\nPart of Release: 3.0\nRevision: 0007\n-->\n"
    assert generator._schema_identity(legacy) == ("3.0.7", "3.0", "0007", ("Document Version: 3.3.0", "Part of Release: 3.0", "Revision: 0007"))
    dated = "    Part of Release:        4.0 (Thu Jan 19 00:00:00 CET 2012)\n    Revision: 3 \n"
    assert generator._schema_identity(dated)[:3] == ("4.0.3", "4.0", "3")
    assert generator._schema_identity("    Part of AUTOSAR Release:        4.3.0\n")[0] == "4.3.0"
    assert generator._schema_identity("    Part of AUTOSAR Release:        CP 4.4.0, AP 18-10\n")[0] == "4.4.0"
    assert generator._schema_identity("    Part of AUTOSAR Release:        19-03\n")[0] == "R19-03"
    assert generator._schema_identity("Part of AUTOSAR Release:        R23-11\n")[0] == "R23-11"
    assert generator._schema_identity("            Part of AUTOSAR Standard:       Foundation\n            Part of Standard Release:       R26-11\n")[0] == "R26-11"
    unnumbered = "  <!--\nAUTOSAR Schema Definition\nGenerated out of the AUTOSAR metamodel release 2.0.0 SP2 (build 38433)\n-->\n"
    assert generator._schema_identity(unnumbered) == ("", "", "", ())


def test_release_is_the_one_the_schema_header_states(schemas):
    for item in schemas:
        for folder in item.folders:
            path = generator._plain_schema(generator.SCHEMAS_ROOT / folder)
            identity = generator._schema_identity(generator._head(path))
            assert (identity[0] or generator._folder_release(path.parent)) == item.release
            assert identity[3] == item.header
        if item.revision:
            assert item.release == "%s.%d" % (item.part, int(item.revision))
    assert [item.release for item in schemas if not item.header] == ["2.0"]
    assert "Revision: 0007" in " ".join(next(item for item in schemas if item.release == "3.0.7").header)


def test_a_folder_named_after_another_release_does_not_make_a_release(schemas, releases, document):
    held = {folder: item.release for item in schemas for folder in item.folders}
    assert {folder: release for folder, release in held.items() if folder != generator._release_folder(release)} == RENAMED
    assert sorted(held) == sorted(path.name for path in generator.SCHEMAS_ROOT.iterdir() if path.is_dir())
    assert not {folder[1:] for folder in RENAMED} & set(releases)
    assert [item.header for item in schemas if item.release == "2.1.18"] == [("Document Version: 2.1.4", "Part of Release: 2.1", "Revision: 0018")]
    assert "`R2.1.19` holds the `2.1.18` schema" in document
    assert "`R3.0.0` holds the `3.0.7` schema" in document


def test_folders_of_one_release_hold_the_same_schema(schemas):
    for item in schemas:
        assert len({(generator.SCHEMAS_ROOT / folder / item.schema).read_bytes() for folder in item.folders}) == 1


def test_variants_declare_no_class_beyond_the_plain_schema():
    variants = [path for path in generator.SCHEMAS_ROOT.rglob("*.xsd") if path.stem.endswith(generator.VARIANT_SUFFIXES)]
    assert variants
    for path in variants:
        assert _declared(path) <= _declared(generator._plain_schema(path.parent))


def test_support_table_has_one_tick_column_per_release(document, releases, rows):
    header, *table = _table(document, "## Support by AUTOSAR version")
    assert header == ["Group", "Class"] + releases
    assert [line[:2] for line in table] == [[row.group, "`%s`" % row.class_name] for row in rows]
    assert [line[2:] for line in table] == [list(row.support) for row in rows]


def test_every_markdown_table_is_well_formed(document):
    """GFM recognises a table only when its delimiter row has as many cells as its header, trailing empty cells included."""
    lines = document.splitlines()
    tables = []
    index = 0
    while index < len(lines) - 1:
        delimiter = lines[index + 1].split("|")[1:-1]
        if lines[index].startswith("|") and lines[index].endswith("|") and all(re.fullmatch(r":?-+:?", cell.strip()) for cell in delimiter):
            body = []
            index += 2
            while index < len(lines) and lines[index].startswith("|"):
                body.append(lines[index])
                index += 1
            tables.append(lines[index - len(body) - 2 : index])
        else:
            index += 1
    assert len(tables) == sum(1 for line in lines if line.startswith("|---"))
    for table in tables:
        assert len(table) > 2, table[0]
        assert {line.count("|") for line in table} == {table[0].count("|")}, table[0]


def test_support_ticks_follow_the_xsd_state(releases, rows):
    for row in rows:
        assert len(row.support) == len(releases)
        ticks = [release for release, tick in zip(releases, row.support) if tick == generator.TICK]
        assert (row.first, row.last) == (ticks[0] if ticks else generator.NONE, ticks[-1] if ticks else generator.NONE)
        for index, (release, _leaf) in enumerate(generator.VERSION_WRITERS):
            tick = row.support[releases.index(release)]
            if tick == generator.CROSS:
                assert row.cells[index] == generator.REMOVED
            elif not tick:
                assert row.cells[index] == generator.NONE
            else:
                assert row.cells[index] not in (generator.REMOVED, generator.NONE)
    assert {tick for row in rows for tick in row.support} == {generator.TICK, generator.CROSS, ""}


def test_support_lifecycle_examples(by_name, releases):
    assert by_name["CanCluster"].support == _ticks(releases, TICK=["3.0.1:R26-11"])
    assert by_name["XcpPdu"].support == _ticks(releases, TICK=["4.0.3:4.1.3"], CROSS=["4.2.1:R26-11"])
    assert by_name["ARObject"].support == _ticks(releases, TICK=["3.0.4:3.0.4", "3.1.2:3.1.2", "4.0.3:R26-11"])
    assert by_name["LinSlaveConfig"].support == _ticks(releases, TICK=["3.2.2:3.2.3", "4.1.1:R26-11"])
    assert by_name["SwcSupportedFeature"].support == _ticks(releases, TICK=["4.3.0:R26-11"])
    assert by_name["HwPin"].support == _ticks(releases, TICK=["2.0:R26-11"])
    assert by_name["DateTime"].support == ("",) * len(releases)
    nm_cluster = by_name["NmCluster"]
    assert (nm_cluster.xsd_kind, nm_cluster.first, nm_cluster.cells) == (
        "abstract",
        "4.0.3",
        _cells(BaseARXMLWriterR4x=("4.0.3:4.3.0", "4.4.0:R26-11"), ARXMLWriterR4_3_1=("4.3.1:4.3.1",), ARXMLWriterR23_11=("R23-11:R23-11",)),
    )


def test_xsd_lifecycle_examples(by_name, releases):
    can_cluster = by_name["CanCluster"]
    assert (can_cluster.xsd_name, can_cluster.xsd_kind, can_cluster.model_kind, can_cluster.first, can_cluster.last) == ("`CAN-CLUSTER`", "class", "class", "3.0.1", "R26-11")
    xcp_pdu = by_name["XcpPdu"]
    assert (xcp_pdu.first, xcp_pdu.last, xcp_pdu.cells) == ("4.0.3", "4.1.3", _cells(ARXMLWriter=("4.0.3:4.1.3",), removed=("4.2.1:R26-11",)))
    ar_object = by_name["ARObject"]
    assert (ar_object.xsd_kind, ar_object.first, ar_object.cells) == (
        "abstract",
        "3.0.4",
        tuple("AbstractARXMLWriter" if ar_object.support[releases.index(release)] == generator.TICK else "—" for release, _leaf in generator.VERSION_WRITERS),
    )
    feature = by_name["SwcSupportedFeature"]
    assert (feature.first, feature.cells) == ("4.3.0", _cells(**{"no writer method": ("4.3.0:R26-11",)}))


def test_supported_classes_by_version_summarize_the_support_table(document, releases, rows):
    header, *table = _table(document, "### Supported classes by version")
    assert header == ["Release", "Supported", "Removed", "Not declared", "Newly supported", "No longer supported"]
    assert [line[0].strip("`") for line in table] == releases
    for index, line in enumerate(table):
        column = [row.support[index] for row in rows]
        before = [row.support[index - 1] for row in rows] if index else [""] * len(rows)
        supported = column.count(generator.TICK)
        removed = column.count(generator.CROSS)
        assert line[1:] == [
            str(supported),
            str(removed),
            str(len(rows) - supported - removed),
            str(sum(a == generator.TICK and b != generator.TICK for a, b in zip(column, before))),
            str(sum(b == generator.TICK and a != generator.TICK for a, b in zip(column, before))),
        ]
    assert "| Supported by every release read | %d |" % sum(all(tick == generator.TICK for tick in row.support) for row in rows) in document
    assert "| Supported by at least one bundled XSD | %d |" % sum(any(tick == generator.TICK for tick in row.support) for row in rows) in document


def test_schemas_read_table_shows_the_header_of_every_release(document, schemas):
    header, *table = _table(document, "### Schemas read")
    assert header == ["Release", "Folder", "Schema header", "Schema", "`complexType`", "`group`", "`simpleType`"]
    for line, item in zip(table, schemas):
        assert line[:4] == ["`%s`" % item.release, ", ".join("`%s`" % folder for folder in item.folders), ", ".join("`%s`" % text for text in item.header) or generator.NONE, "`%s`" % item.schema]
        assert line[4:] == [str(len(item.declarations[tag])) for tag in generator.DECLARATION_TAGS]
    assert len(table) == len(schemas)


def test_writeclass_cells_by_release_match_the_table(document, rows):
    header, *table = _table(document, "### WriteClass cells by release")
    assert header == ["Cell"] + [release for release, _leaf in generator.VERSION_WRITERS]
    totals = [0] * len(generator.VERSION_WRITERS)
    for cell, *counts in table:
        for index, count in enumerate(counts):
            assert int(count) == sum(1 for row in rows if row.cells[index] == cell.strip("`"))
            totals[index] += int(count)
    assert totals == [len(rows)] * len(generator.VERSION_WRITERS)


def test_writer_table_rows_have_one_cell_per_column(document, rows):
    table = [line for line in document.split("\n## Writer class by release\n", 1)[1].splitlines() if line.startswith("|") and not line.startswith(("| Group |", "|---"))]
    assert len(table) == len(rows)
    assert {line.count("|") for line in table} == {len(generator.VERSION_WRITERS) + 9}


def test_a_release_writer_without_methods_is_explained(document, rows):
    for index, (_release, leaf) in enumerate(generator.VERSION_WRITERS):
        sentence = "`%s` defines no writer method itself" % leaf
        assert (sentence in document) == (leaf not in {row.cells[index] for row in rows})


def test_a_class_is_removed_only_when_its_own_declaration_says_so(schemas, releases, by_name):
    namespace = 'xmlns:xsd="%s"' % XSD_NS
    member_removed = ET.fromstring(
        '<xsd:complexType %s name="A"><xsd:sequence><xsd:element name="B"><xsd:annotation>'
        '<xsd:appinfo>atp.Status="removed"</xsd:appinfo></xsd:annotation></xsd:element></xsd:sequence></xsd:complexType>' % namespace
    )
    assert not generator._is_removed(member_removed)
    declaration_removed = ET.fromstring('<xsd:group %s name="A"><xsd:annotation><xsd:appinfo>atpObject; atp.Status="removed"</xsd:appinfo></xsd:annotation><xsd:sequence/></xsd:group>' % namespace)
    assert generator._is_removed(declaration_removed)
    for item in schemas:
        for key, (_name, removed) in item.declarations["complexType"].items():
            if key in item.declarations["group"]:
                assert item.declarations["group"][key][1] == removed
    assert by_name["EcucCommonAttributes"].cells == _cells(BaseARXMLWriterR4x=("4.0.3:R26-11",))
    assert by_name["EcucCommonAttributes"].support == _ticks(releases, TICK=["4.0.3:R26-11"])


def test_classes_no_xsd_declares(by_name, releases):
    assert sorted(name for name, row in by_name.items() if row.xsd_kind == generator.NO_MATCH) == [
        "CseCodeType",
        "DateTime",
        "EcucDestinationUriDefRefType",
        "LimitValueVariationPoint",
        "NameTokens",
        "Superscript",
    ]
    for name in ("DateTime", "Superscript"):
        row = by_name[name]
        assert (row.xsd_name, row.xsd_kind, row.first, row.last, row.support, row.cells) == ("none", "none", "—", "—", ("",) * len(releases), ("—",) * len(generator.VERSION_WRITERS))


def test_non_contiguous_presence_is_listed(by_name, document):
    gaps = {name: (first, missing) for name, first, missing in generator.non_contiguous_rows()}
    assert gaps["LinSlaveConfig"] == ("3.2.2", "`4.0.3` (absent)")
    assert by_name["LinSlaveConfig"].cells == _cells(ARXMLWriter=("3.2.2:3.2.3", "4.1.1:4.3.0", "4.4.0:R26-11"), ARXMLWriterR4_3_1=("4.3.1:4.3.1",))
    assert gaps["ARObject"][0] == "3.0.4"
    assert "`3.0.5` (absent)" in gaps["ARObject"][1] and "`3.1.2` (absent)" not in gaps["ARObject"][1]
    assert len(_table(document, "### Non-contiguous XSD presence")) == len(gaps) + 1


def test_method_names_are_matched_like_the_xsd_names(by_name):
    assert by_name["NetworkEndpoint"].methods == "`writeNetworkEndPoint()`"
    assert by_name["ECUMapping"].methods == "`writeEcuMapping()`"
    any_instance_ref = by_name["AnyInstanceRef"]
    assert any_instance_ref.methods == "`setAnyInstanceRef()`"
    assert any_instance_ref.cells == _cells(BaseARXMLWriterR4x=("4.0.3:R26-11",))
    # The two classes exclusive to 3.x are written by the new sibling base.
    for name in ("ConfigReferenceValue", "ModuleConfiguration"):
        assert by_name[name].cells == _cells(BaseARXMLWriterLegacy=("2.0:3.2.3",))


def test_model_kind_comes_from_the_model_bases(by_name):
    assert {row.model_kind for row in by_name.values()} <= {"enum", "primitive", "class", "—"}
    assert by_name["ByteOrderEnum"].model_kind == "enum"
    assert by_name["DateTime"].model_kind == "primitive"
    assert by_name["CanCluster"].model_kind == "class"


def test_validate_detects_a_stale_cell(tmp_path):
    path = tmp_path / "table.md"
    path.write_text(generator.render_document(), encoding="utf-8")
    assert generator.validate(path)[0]
    live = "| AbstractARXMLWriter | — | — | — | — | AbstractARXMLWriter |"
    stale = "| ARXMLWriter | — | — | — | — | AbstractARXMLWriter |"
    assert path.read_text(encoding="utf-8").count(live) == 1
    path.write_text(path.read_text(encoding="utf-8").replace(live, stale, 1), encoding="utf-8")
    ok, message = generator.validate(path)
    assert not ok
    assert stale in message


def test_validate_detects_a_stale_tick(tmp_path, rows):
    path = tmp_path / "table.md"
    text = generator.render_document()
    hw_pin = next(row for row in rows if row.class_name == "HwPin")
    live = "| %s | `HwPin` | %s |" % (hw_pin.group, " | ".join(hw_pin.support))
    assert set(hw_pin.support) == {generator.TICK}
    assert text.count(live) == 1
    path.write_text(text.replace(live, live.replace("| ✓ |", "|  |", 1), 1), encoding="utf-8")
    ok, message = generator.validate(path)
    assert not ok
    assert "HwPin" in message


def test_write_regenerates_the_document(tmp_path):
    path = tmp_path / "nested" / "table.md"
    assert generator.main(["generate_version_writer_class_table.py", "--write", "--path", str(path)]) == 0
    assert path.read_text(encoding="utf-8") == generator.render_document()


def test_differing_schemas_of_one_release_are_refused(tmp_path, monkeypatch):
    header = "<!--\nPart of Release: 9.0\nRevision: 0001\n-->\n"
    for folder in ("R9.0.0", "R9.0.1"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "AUTOSAR.xsd").write_text('<xsd:schema xmlns:xsd="%s">%s<xsd:complexType name="A"/></xsd:schema>' % (XSD_NS, header), encoding="utf-8")
    monkeypatch.setattr(generator, "SCHEMAS_ROOT", tmp_path)
    generator.xsd_releases.cache_clear()
    try:
        item = generator.xsd_releases()[0]
        assert (item.release, item.folders, item.header) == ("9.0.1", ("R9.0.0", "R9.0.1"), ("Part of Release: 9.0", "Revision: 0001"))
        (tmp_path / "R9.0.1" / "AUTOSAR.xsd").write_text('<xsd:schema xmlns:xsd="%s">%s<xsd:complexType name="B"/></xsd:schema>' % (XSD_NS, header), encoding="utf-8")
        generator.xsd_releases.cache_clear()
        with pytest.raises(ValueError, match="9.0.1 is held in differing versions by R9.0.0, R9.0.1"):
            generator.xsd_releases()
    finally:
        generator.xsd_releases.cache_clear()
