"""Tests for the BaseARXMLWriterR4x mapping-document validator."""

import ast
from pathlib import Path

from scripts import validate_base_writer_mapping as validator

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_committed_mapping_matches_current_state():
    ok, message = validator.validate()
    assert ok, message


def test_build_rows_is_deterministic():
    assert validator.build_rows() == validator.build_rows()


def test_rows_cover_all_base_writer_methods():
    tree = ast.parse(validator.BASE_PATH.read_text(encoding="utf-8"))
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "BaseARXMLWriterR4x")
    expected = {node.name for node in cls.body if isinstance(node, ast.FunctionDef) and node.name.startswith(("write", "set"))}
    actual = {row[1].strip("`()") for row in validator.build_rows()}
    assert actual == expected


def test_validate_detects_a_changed_cell(tmp_path):
    path = tmp_path / "mapping.md"
    path.write_text(validator.render_document(), encoding="utf-8")
    ok, _message = validator.validate(path)
    assert ok

    text = path.read_text(encoding="utf-8").replace("| base |", "| stale |", 1)
    path.write_text(text, encoding="utf-8")
    ok, message = validator.validate(path)
    assert not ok
    assert "stale" in message


def test_write_regenerates_the_document(tmp_path):
    path = tmp_path / "mapping.md"
    assert validator.main(["validate_base_writer_mapping.py", "--write", "--path", str(path)]) == 0
    assert path.read_text(encoding="utf-8") == validator.render_document()
