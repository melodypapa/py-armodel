"""Tests for the sync-autosar-class audit PARENT check (Rule 0035)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_parent", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_parent = MODULE.check_parent
_child_constructions_in = MODULE._child_constructions_in


def _parent_rows(source):
    report = Report()
    check_parent(report, "Caption", False, _child_constructions_in(source, "virtual.py"))
    return [(level, msg) for level, code, msg in report.rows if code == "PARENT"]


class TestCheckParent:
    def test_root_parent_fails(self):
        rows = _parent_rows("x = Caption(AUTOSAR.getInstance(), 'cap')\n")
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "AUTOSAR.getInstance()" in rows[0][1] and "createCaption(short_name)" in rows[0][1]

    def test_none_parent_fails(self):
        rows = _parent_rows("x = Caption(None, 'cap')\n")
        assert len(rows) == 1 and rows[0][0] == "FAIL"

    def test_cast_none_parent_fails(self):
        rows = _parent_rows("x = Caption(cast(ARObject, None), 'cap')\n")
        assert len(rows) == 1 and rows[0][0] == "FAIL"

    def test_keyword_root_parent_fails(self):
        rows = _parent_rows("x = Caption(parent=AUTOSAR.getInstance(), short_name='cap')\n")
        assert len(rows) == 1 and rows[0][0] == "FAIL"

    def test_empty_short_name_fails(self):
        rows = _parent_rows('x = Caption(figure, "")\n')
        assert len(rows) == 1 and rows[0][0] == "FAIL"

    def test_enclosing_parent_passes(self):
        rows = _parent_rows("x = Caption(figure, self.getShortName(element))\n")
        assert len(rows) == 1 and rows[0][0] == "ok"

    def test_document_registry_calls_are_not_flagged(self):
        rows = _parent_rows("AUTOSAR.getInstance().addARObject(identifiable)\n")
        assert len(rows) == 1 and rows[0][0] == "ok"

    def test_non_referrable_class_is_ok(self):
        report = Report()
        check_parent(report, "ARObject", False, {})
        assert any(level == "ok" for level, code, _ in report.rows if code == "PARENT")

    def test_enum_is_ok(self):
        report = Report()
        check_parent(report, "FrameEnum", True, {})
        assert any(level == "ok" for level, code, _ in report.rows if code == "PARENT")

    def test_real_parser_tree_is_clean(self):
        assert MODULE._parser_child_constructions() == {}
