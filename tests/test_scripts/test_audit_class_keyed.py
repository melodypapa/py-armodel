"""Tests for the sync-autosar-class audit KEYED check (Rule 0037)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_keyed", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
_keyed_in = MODULE._keyed_in


def _rows(cls, *sources):
    report = Report()
    index = {}
    for source in sources:
        for name, places in _keyed_in(source, "virtual.py").items():
            index.setdefault(name, []).extend(places)
    MODULE.check_keyed(report, cls, False, index)
    return [(level, msg) for level, code, msg in report.rows if code == "KEYED" and level != "ok"]


class TestCheckKeyed:
    def test_keyed_set_on_short_name_class_warns(self):
        source = "def setCaption(self, element, key, caption):\n    pass\n"
        rows = _rows("Caption", source)
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "getCaption" in rows[0][1] or "setCaption" in rows[0][1]
        assert "no short name" in rows[0][1]

    def test_keyed_get_on_short_name_class_warns(self):
        source = "def getTraceableTable(self, element, key):\n    pass\n"
        rows = _rows("TraceableTable", source)
        assert len(rows) == 1 and rows[0][0] == "WARN"

    def test_keyed_helper_on_non_short_name_class_is_ok(self):
        source = "def setPrefix(self, element, key, prefix):\n    pass\n"
        assert _rows("Prefix", source) == []

    def test_whole_object_read_write_is_ok(self):
        source = "def readCaption(self, element, caption):\n    pass\n" "def writeCaption(self, element, caption):\n    pass\n"
        assert _rows("Caption", source) == []

    def test_enum_is_ok(self):
        report = Report()
        MODULE.check_keyed(report, "SomeEnum", True, {})
        assert any(level == "ok" for level, code, _ in report.rows if code == "KEYED")

    def test_multi_key_helper_is_exempt(self):
        """A helper emitted under different tags is a genuine keyed writer (Rule 0033)."""
        assert len(MODULE._key_literals_for("setCaption")) >= 2
        assert "Caption" not in MODULE._keyed_short_name_helpers()

    def test_real_tree_is_clean(self):
        assert MODULE._keyed_short_name_helpers() == {}
