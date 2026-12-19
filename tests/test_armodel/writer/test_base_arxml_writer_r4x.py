"""Tests for the R4.x writer hierarchy before any methods are moved."""

import ast
from pathlib import Path

import pytest

from armodel.writer.abstract_arxml_writer import AbstractARXMLWriter
from armodel.writer.arxml_writer import ARXMLWriter
from armodel.writer.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.base_arxml_writer_r4x import BaseARXMLWriterR4x


def test_mro_order():
    assert ARXMLWriterR4_0_3.__mro__[:4] == (ARXMLWriterR4_0_3, BaseARXMLWriterR4x, ARXMLWriter, AbstractARXMLWriter)
    for release_writer in (ARXMLWriterR4_3_1, ARXMLWriterR23_11):
        assert release_writer.__mro__[:4] == (release_writer, BaseARXMLWriterR4x, ARXMLWriter, AbstractARXMLWriter)


def test_base_class_is_abstract():
    with pytest.raises(TypeError, match="BaseARXMLWriterR4x is an abstract class."):
        BaseARXMLWriterR4x()


def test_r4_0_3_writer_saves_a_small_document(tmp_path):
    from armodel.models import AUTOSAR

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.0.3")
    target = tmp_path / "small.arxml"
    ARXMLWriterR4_0_3(options={"validate": False}).save(str(target), document)
    assert target.exists()


def test_other_tests_only_use_ARXMLWriter_for_types():
    tests_root = Path(__file__).resolve().parents[3] / "tests"
    for path in sorted(tests_root.rglob("*.py")):
        if path == Path(__file__):
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
        for node in ast.walk(tree):
            if not isinstance(node, ast.Name) or node.id != "ARXMLWriter":
                continue
            parent = parents.get(node)
            allowed = isinstance(parent, (ast.arg, ast.FunctionDef, ast.AsyncFunctionDef, ast.AnnAssign)) or (
                isinstance(parent, ast.Subscript) and isinstance(parent.value, ast.Name) and parent.value.id == "Type"
            )
            assert allowed, "%s:%s still uses ARXMLWriter as a value" % (path, node.lineno)
