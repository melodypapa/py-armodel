"""Tests for the sync-autosar-class audit ABS check (Rule 0041)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_abs", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report

STUB = "def writeSdgClass(self, element, sdg_class):\n" "    self.notImplemented('Unsupported SdgClass <' + sdg_class.getShortName() + '>')\n"
BARE = "def writeSdgClass(self, element):\n" "    pass\n"
REAL = "def writeSdgClass(self, element, sdg_class):\n" "    child = ET.SubElement(element, 'SDG-CLASS')\n"
DECORATED_STUB = "@abstractmethod\n" + STUB
DECORATED_BARE = "@abstractmethod\n" + BARE


def _defs(source, side="writer", rank=0):
    return MODULE._abs_defs_in(source, "virtual.py", side, rank, frozenset({"SdgClass"}))


def _index(*groups):
    out = {}
    for group in groups:
        for suffix, defs in group.items():
            out.setdefault(suffix, []).extend(defs)
    return out


def _rows(index):
    report = Report()
    MODULE.check_abs(report, "SdgClass", False, index)
    return [(level, msg) for level, code, msg in report.rows if code == "ABS" and level != "ok"]


class TestCheckAbs:
    def test_stub_without_decorator_overridden_below_warns(self):
        rows = _rows(_index(_defs(STUB, rank=0), _defs(REAL, rank=3)))
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "without @abstractmethod" in rows[0][1] and "Rule 0041" in rows[0][1]

    def test_stub_without_children_is_ok(self):
        assert _rows(_index(_defs(STUB))) == []

    def test_bare_body_without_children_is_ok(self):
        assert _rows(_index(_defs(BARE))) == []

    def test_bare_body_overridden_below_warns(self):
        rows = _rows(_index(_defs(BARE, rank=0), _defs(REAL, rank=3)))
        assert len(rows) == 1 and rows[0][0] == "WARN" and "bare body" in rows[0][1]

    def test_decorated_stub_with_satisfaction_is_ok(self):
        assert _rows(_index(_defs(DECORATED_STUB, rank=0), _defs(REAL, rank=3))) == []

    def test_decorated_stub_without_satisfaction_fails(self):
        rows = _rows(_index(_defs(DECORATED_STUB)))
        assert len(rows) == 1 and rows[0][0] == "FAIL" and "no satisfaction point" in rows[0][1]

    def test_decorated_bare_body_fails(self):
        rows = _rows(_index(_defs(DECORATED_BARE, rank=0), _defs(REAL, rank=3)))
        assert any(level == "FAIL" and "bare body" in msg for level, msg in rows)

    def test_real_parent_with_leaf_override_is_case_b(self):
        assert _rows(_index(_defs(REAL, rank=1), _defs(REAL, rank=3))) == []

    def test_parser_side_definitions_are_indexed_separately(self):
        reader_stub = _defs("def readSdgClass(self, element, sdg_class):\n" "    self.notImplemented('Unsupported SdgClass')\n", side="parser", rank=0)
        reader_real = _defs("def readSdgClass(self, element, sdg_class):\n" "    child = ET.SubElement(element, 'SDG-CLASS')\n", side="parser", rank=2)
        writer_real = _defs(REAL, rank=3)
        rows = _rows(_index(reader_stub, reader_real, writer_real))
        assert len(rows) == 1 and rows[0][0] == "WARN" and "readSdgClass" in rows[0][1]

    def test_enum_is_ok(self):
        report = Report()
        MODULE.check_abs(report, "SomeEnum", True, {})
        assert any(level == "ok" for level, code, _ in report.rows if code == "ABS")

    def test_non_class_accessor_is_out_of_scope(self):
        report = Report()
        MODULE.check_abs(report, "SdgClass", False, _index(_defs("def setChildElementOptionalLiteral(self, element, key, value):\n" "    pass\n")))
        assert any(level == "ok" and "no class accessor contract" in msg for level, code, msg in report.rows if code == "ABS")

    def test_real_module_configuration_stub_warns(self):
        report = Report()
        MODULE.check_abs(report, "ModuleConfiguration", False)
        rows = [(level, msg) for level, code, msg in report.rows if code == "ABS" and level != "ok"]
        assert len(rows) == 1 and rows[0][0] == "WARN" and "writeModuleConfiguration" in rows[0][1]

    def test_real_sw_record_layout_v_is_case_b(self):
        report = Report()
        MODULE.check_abs(report, "SwRecordLayoutV", False)
        assert [level for level, code, _ in report.rows if code == "ABS"] == ["ok", "ok"]
