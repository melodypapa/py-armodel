"""Tests for the sync-autosar-class audit KEYCOUNT check (Rule 0037)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_keycount", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report


def _rows(cls, index):
    report = Report()
    MODULE.check_keycount(report, cls, False, index)
    return [(level, code, msg) for level, code, msg in report.rows if code == "KEYCOUNT"]


class TestCheckKeycount:
    def test_single_literal_key_helper_fails(self):
        index = {"DoIpEntity": ['setDoIpEntity (virtual.py:1) uses the single literal key "DO-IP-ENTITY" — rename to writeDoIpEntity (Rule 0037)']}
        rows = _rows("DoIpEntity", index)
        assert rows and rows[0][0] == "FAIL"
        assert "single literal key" in rows[0][2]
        assert "writeDoIpEntity" in rows[0][2]

    def test_unrelated_class_is_ok(self):
        index = {"DoIpEntity": ['setDoIpEntity (virtual.py:1) uses the single literal key "DO-IP-ENTITY" — rename to writeDoIpEntity (Rule 0037)']}
        rows = _rows("Url", index)
        assert len(rows) == 1 and rows[0][0] == "ok"

    def test_enum_is_ok(self):
        report = Report()
        MODULE.check_keycount(report, "SomeEnum", True, {})
        assert any(level == "ok" for level, code, _ in report.rows if code == "KEYCOUNT")

    def test_multi_key_helper_is_exempt(self):
        assert "DocumentationBlock" not in MODULE._keycount_hits()

    def test_real_tree_is_clean(self):
        assert MODULE._keycount_hits() == {}
