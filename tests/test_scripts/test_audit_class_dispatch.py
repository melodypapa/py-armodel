"""Tests for the sync-autosar-class audit DISPATCH check (Rule 0036)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_dispatch", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report


def _rows(source):
    report = Report()
    MODULE.check_dispatch(report, "SdgClass", False, MODULE._dispatch_silent_skips_in(source, "virtual.py"))
    return [(level, msg) for level, code, msg in report.rows if code == "DISPATCH" and level != "ok"]


class TestCheckDispatch:
    def test_silent_tag_dispatch_warns(self):
        source = (
            "def readSdgClassAttributes(self, element, sdg_class):\n"
            "    for child in self.findall(element, 'ATTRIBUTES/*'):\n"
            "        tag = self.getTagName(child)\n"
            "        if tag == 'A':\n"
            "            pass\n"
            "        elif tag == 'B':\n"
            "            pass\n"
        )
        rows = _rows(source)
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "notImplemented" in rows[0][1] and "readSdgClassAttributes" in rows[0][1]

    def test_silent_type_dispatch_warns(self):
        source = (
            "def writeSdgClassAttributes(self, element, sdg_class):\n"
            "    for attribute in sdg_class.getAttributes():\n"
            "        if isinstance(attribute, A):\n"
            "            pass\n"
            "        elif isinstance(attribute, B):\n"
            "            pass\n"
        )
        rows = _rows(source)
        assert len(rows) == 1 and rows[0][0] == "WARN"

    def test_not_implemented_in_else_is_clean(self):
        source = (
            "def readSdgClassAttributes(self, element, sdg_class):\n"
            "    for child in self.findall(element, 'ATTRIBUTES/*'):\n"
            "        tag = self.getTagName(child)\n"
            "        if tag == 'A':\n"
            "            pass\n"
            "        else:\n"
            "            self.notImplemented('Unsupported <%%s>' %% tag)\n"
        )
        assert _rows(source) == []

    def test_not_implemented_after_chain_is_clean(self):
        source = (
            "def readSdgClassAttributes(self, element, sdg_class):\n"
            "    for child in self.findall(element, 'ATTRIBUTES/*'):\n"
            "        tag = self.getTagName(child)\n"
            "        target = None\n"
            "        if tag == 'A':\n"
            "            target = 1\n"
            "        elif tag == 'B':\n"
            "            target = 2\n"
            "        if target is None:\n"
            "            self.notImplemented('Unsupported <%%s>' %% tag)\n"
        )
        assert _rows(source) == []

    def test_explicit_else_fallback_is_clean(self):
        source = (
            "def writeSdgClassAttributes(self, element, sdg_class):\n"
            "    for attribute in sdg_class.getAttributes():\n"
            "        if isinstance(attribute, A):\n"
            "            pass\n"
            "        else:\n"
            "            self.writeFallback(attribute)\n"
        )
        assert _rows(source) == []

    def test_no_loop_is_not_a_dispatch(self):
        source = "def readSdgClassAttributes(self, element):\n" "    tag = self.getTagName(element)\n" "    if tag == 'A':\n" "        pass\n" "    elif tag == 'B':\n" "        pass\n"
        assert _rows(source) == []

    def test_enum_is_ok(self):
        report = Report()
        MODULE.check_dispatch(report, "SomeEnum", True, {})
        assert any(level == "ok" for level, code, _ in report.rows if code == "DISPATCH")

    def test_real_sdg_dispatch_is_clean(self):
        assert MODULE._parser_dispatch_silent_skips().get("readSdgClassAttributes", ()) == ()
