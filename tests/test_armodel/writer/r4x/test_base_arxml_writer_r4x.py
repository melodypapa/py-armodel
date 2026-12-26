"""Tests for the R4.x writer hierarchy before any methods are moved."""

import ast
import re
from pathlib import Path

import pytest

from armodel.writer.base.abstract_arxml_writer import AbstractARXMLWriter
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


def test_mro_order():
    from armodel.writer.r4x.arxml_writer_r4_1_0 import ARXMLWriterR4_1_0
    from armodel.writer.r4x.arxml_writer_r4_1_1 import ARXMLWriterR4_1_1
    from armodel.writer.r4x.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
    from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11

    assert ARXMLWriterR4_0_3.__mro__[:4] == (ARXMLWriterR4_0_3, BaseARXMLWriterR4x, ARXMLWriter, AbstractARXMLWriter)
    assert ARXMLWriterR4_1_0.__bases__ == (BaseARXMLWriterR4x,)
    assert ARXMLWriterR4_1_1.__bases__ == (ARXMLWriterR4_1_0,)
    assert ARXMLWriterR4_3_1.__bases__ == (ARXMLWriterR4_3_0,)
    assert ARXMLWriterR23_11.__bases__ == (ARXMLWriterR22_11,)
    for release_writer in (ARXMLWriterR4_3_1, ARXMLWriterR23_11):
        assert BaseARXMLWriterR4x in release_writer.__mro__
        mro_names = [cls.__name__ for cls in release_writer.__mro__]
        assert "ARXMLWriter" in mro_names
        assert "AbstractARXMLWriter" in mro_names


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
    tests_root = Path(__file__).resolve().parents[4] / "tests"
    for path in sorted(tests_root.rglob("*.py")):
        if path == Path(__file__):
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
        for node in ast.walk(tree):
            if not isinstance(node, ast.Name) or node.id != "ARXMLWriter":
                continue
            parent = parents.get(node)
            grandparent = parents.get(parent)
            allowed = (
                isinstance(parent, (ast.arg, ast.FunctionDef, ast.AsyncFunctionDef, ast.AnnAssign))
                or (isinstance(parent, ast.Subscript) and isinstance(parent.value, ast.Name) and parent.value.id == "Type")
                or (type(parent).__name__ == "Index" and isinstance(grandparent, ast.Subscript) and isinstance(grandparent.value, ast.Name) and grandparent.value.id == "Type")
            )
            assert allowed, "%s:%s still uses ARXMLWriter as a value" % (path, node.lineno)


def test_base_writer_is_abstract():
    with pytest.raises(TypeError, match="ARXMLWriter is an abstract class."):
        ARXMLWriter()


def test_no_method_is_defined_in_both_writer_classes():
    def method_names(path):
        tree = ast.parse(Path(path).read_text(encoding="utf-8"))
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name in ("ARXMLWriter", "BaseARXMLWriterR4x"))
        return {n.name for n in cls.body if isinstance(n, ast.FunctionDef)} - {"__init__"}

    writer = Path(__file__).resolve().parents[4] / "src/armodel/writer/base/arxml_writer.py"
    base = writer.parent.parent / "r4x" / "base_arxml_writer_r4x.py"
    assert not (method_names(writer) & method_names(base))


def test_every_base_writer_method_has_a_test_reference():
    repo_root = Path(__file__).resolve().parents[4]
    base = repo_root / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
    tree = ast.parse(base.read_text(encoding="utf-8"))
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "BaseARXMLWriterR4x")
    methods = {node.name for node in cls.body if isinstance(node, ast.FunctionDef) and node.name.startswith(("write", "set"))}
    tests = "\n".join(path.read_text(encoding="utf-8") for path in (repo_root / "tests").rglob("*.py"))
    missing = sorted(name for name in methods if name not in tests)
    assert not missing


def test_base_r4x_methods_match_xsd_span_rule():
    from armodel.release import AUTOSARRelease

    repo_root = Path(__file__).resolve().parents[4]
    table = (repo_root / "docs/plan/writer/version-writer-class-table.md").read_text(encoding="utf-8")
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
    base = repo_root / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
    tree = ast.parse(base.read_text(encoding="utf-8"))
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "BaseARXMLWriterR4x")
    methods = {node.name for node in cls.body if isinstance(node, ast.FunctionDef)} - {"__init__"}
    assert methods
    assert methods <= allowed
    r4_0_3 = ast.parse((repo_root / "src/armodel/writer/r4x/arxml_writer_r4_0_3.py").read_text(encoding="utf-8"))
    leaf = next(node for node in r4_0_3.body if isinstance(node, ast.ClassDef) and node.name == "ARXMLWriterR4_0_3")
    suppressed = {node.name for node in leaf.body if isinstance(node, ast.FunctionDef)}
    assert (methods & needs_suppression) <= suppressed
