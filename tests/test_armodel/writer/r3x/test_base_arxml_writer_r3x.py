"""Tests for the R3.x writer hierarchy."""

import ast
from pathlib import Path

import pytest

from armodel.writer.r3x.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.r3x.base_arxml_writer_r3x import BaseARXMLWriterR3x
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


def test_mro_order():
    names = [cls.__name__ for cls in ARXMLWriterR3_2_3.__mro__[:4]]
    assert names == ["ARXMLWriterR3_2_3", "BaseARXMLWriterR3x", "ARXMLWriter", "AbstractARXMLWriter"]


def test_r4x_base_is_a_sibling_not_a_child():
    assert BaseARXMLWriterR3x not in BaseARXMLWriterR4x.__mro__


def test_base_class_is_abstract():
    with pytest.raises(TypeError, match="BaseARXMLWriterR3x is an abstract class."):
        BaseARXMLWriterR3x()


def test_r3_2_3_writer_saves_a_small_document(tmp_path):
    from armodel.models import AUTOSAR

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    target = tmp_path / "small.arxml"
    ARXMLWriterR3_2_3(options={"validate": False}).save(str(target), document)
    assert target.exists()


def test_no_method_is_defined_in_both_writer_classes():
    repo_root = Path(__file__).resolve().parents[4]

    def method_names(path):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name in ("ARXMLWriter", "BaseARXMLWriterR3x"))
        return {n.name for n in cls.body if isinstance(n, ast.FunctionDef)} - {"__init__"}

    writer = repo_root / "src/armodel/writer/base/arxml_writer.py"
    base = repo_root / "src/armodel/writer/r3x/base_arxml_writer_r3x.py"
    assert not (method_names(writer) & method_names(base))
