"""Tests for the generated ARXML writer model checklist."""

import ast
import re
from pathlib import Path

from scripts import generate_writer_checklist as generator

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_committed_checklist_matches_current_state():
    ok, message = generator.validate()
    assert ok, message


def test_build_rows_is_deterministic():
    cached = generator.build_rows()
    generator.build_rows.cache_clear()
    assert cached == generator.build_rows()


def test_every_writer_method_has_a_row():
    expected = set()
    for path, class_name in (
        (generator.BASE_PATH, "BaseARXMLWriterR4x"),
        (generator.LEGACY_PATH, "BaseARXMLWriterLegacy"),
        (generator.OLD_PATH, "ARXMLWriter"),
    ):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == class_name)
        expected |= {node.name for node in cls.body if isinstance(node, ast.FunctionDef) and node.name.startswith(("write", "set"))}
    actual = {row[1].strip("`()") for row in generator.build_rows()}
    assert actual == expected


def test_status_values_are_limited_and_correct():
    statuses = {row[5] for row in generator.build_rows()}
    assert statuses <= {"correct", "incorrect", "other"}
    counts = {status: sum(1 for row in generator.build_rows() if row[5] == status) for status in statuses}
    assert counts.get("incorrect", 0) == 0
    assert counts.get("other") == len(generator.REVIEWED)


def test_versions_come_from_model_checklists_and_can_list_several():
    rows = generator.build_rows()
    assert any("R4.3.1, R23-11" in row[3] for row in rows)
    assert any(row[3] == "—" for row in rows)


def test_minimum_xsd_release_is_independent_of_model_version():
    rows = generator.build_rows()
    xcp = next(row for row in rows if row[1] == "`writeXcpPdu()`")
    assert xcp[3] == "R4.1.3"
    assert xcp[4] == "4.0.3"


def test_model_class_uses_annotation_and_preserves_reference_types():
    rows = generator.build_rows()
    xcp = next(row for row in rows if row[1] == "`writeSystemSwClusterRefs()`")
    assert xcp[2] == "`System`"
    assert any(row[2] == "`RefType`" for row in rows)


def test_base_holds_only_4_0_3_to_latest_class_writers():
    from armodel.release import AUTOSARRelease

    base = generator._writer_methods(generator.BASE_PATH, "BaseARXMLWriterR4x")
    table = (REPO_ROOT / "docs/plan/writer/version-writer-class-table.md").read_text(encoding="utf-8")
    releases = AUTOSARRelease.RELEASES
    allowed = set()
    needs_suppression = set()
    for line in table.splitlines():
        if not line.startswith("| G"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) > 7 and cells[6] == "R26-11" and cells[5] in releases:
            names = set(re.findall(r"`(\w+)\(\)`", cells[7]))
            allowed.update(names)
            if releases.index(cells[5]) > releases.index("4.0.3"):
                needs_suppression.update(names)
    assert set(base) <= allowed
    r4_0_3 = generator._writer_methods(REPO_ROOT / "src/armodel/writer/r4x/arxml_writer_r4_0_3.py", "ARXMLWriterR4_0_3")
    assert (set(base) & needs_suppression) <= set(r4_0_3)


def test_validate_detects_a_stale_status(tmp_path):
    path = tmp_path / "checklist.md"
    path.write_text(generator.render_document(), encoding="utf-8")
    assert generator.validate(path)[0]
    text = path.read_text(encoding="utf-8").replace("| correct |", "| incorrect |", 1)
    path.write_text(text, encoding="utf-8")
    ok, message = generator.validate(path)
    assert not ok
    assert "incorrect" in message


def test_write_regenerates_the_document(tmp_path):
    path = tmp_path / "nested" / "checklist.md"
    assert generator.main(["generate_writer_checklist.py", "--write", "--path", str(path)]) == 0
    assert path.read_text(encoding="utf-8") == generator.render_document()
