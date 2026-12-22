"""Tests for the sync-autosar-class audit CREATE check (Rule 0001.6)."""

import ast
import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_create", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
_member_candidates = MODULE._member_candidates
_check_create_shape = MODULE._check_create_shape


def _create_warnings(source, class_name):
    tree = ast.parse(source)
    node = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == class_name)
    report = Report()
    _check_create_shape(report, _member_candidates(node, MODULE._model_base_map()), MODULE._model_base_map())
    return [(level, msg) for level, code, msg in report.rows if code == "CREATE"]


class TestCheckCreateShape:
    def test_untyped_setter_on_referrable_child_warns(self):
        """HEAD MlFigure had `setFigureCaption(self, value)` untyped — CREATE must not miss it."""
        source = (
            "class SyntheticFigure:\n"
            "    def __init__(self):\n"
            "        self.figureCaption: Optional[Caption] = None\n\n"
            "    def setFigureCaption(self, value):\n"
            "        if value is not None:\n"
            "            self.figureCaption = value\n"
            "        return self\n"
        )
        rows = _create_warnings(source, "SyntheticFigure")
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "Caption via setFigureCaption" in rows[0][1]

    def test_untyped_adder_on_referrable_child_warns(self):
        source = (
            "class SyntheticFigure2:\n"
            "    def __init__(self):\n"
            "        self.figureCaptions: List[Caption] = []\n\n"
            "    def addFigureCaptions(self, value):\n"
            "        self.figureCaptions.append(value)\n"
            "        return self\n"
        )
        rows = _create_warnings(source, "SyntheticFigure2")
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "Caption via addFigureCaptions" in rows[0][1]

    def test_create_factory_is_clean(self):
        source = (
            "class SyntheticFigure3:\n"
            "    def __init__(self):\n"
            "        self.figureCaption: Optional[Caption] = None\n\n"
            "    def createFigureCaption(self, short_name: str) -> Caption:\n"
            "        self.figureCaption = Caption(self, short_name)\n"
            "        return self.figureCaption\n"
        )
        assert _create_warnings(source, "SyntheticFigure3") == []

    def test_real_ml_figure_is_clean(self):
        node = MODULE.class_node(ast.parse(MODULE.read(MODULE.find_source_files(["MlFigure"], None, False)[0])), "MlFigure")
        assert node is not None
        report = Report()
        _check_create_shape(report, _member_candidates(node, MODULE._model_base_map()), MODULE._model_base_map())
        assert not any(code == "CREATE" for _, code, _ in report.rows)
