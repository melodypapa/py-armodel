"""Tests for the sync-autosar-class audit `check_tref` check (Rule 0001.5)."""

import ast
import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_tref = MODULE.check_tref


def _report(source):
    report = Report()
    check_tref(report, ast.parse(source).body[0], source)
    return report


def _tref(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "TREF"]


class TestCheckTref:
    def test_fails_when_single_member_uses_ref_type(self):
        report = _report("class Foo:\n    def __init__(self):\n        self.targetTRef: Optional[RefType] = None\n")
        assert report.failed
        assert any(lvl == "FAIL" and "TRefType" in msg for lvl, msg in _tref(report))

    def test_fails_when_getter_uses_ref_type(self):
        report = _report("class Foo:\n    def getTargetTRef(self) -> Optional[RefType]:\n        return None\n")
        assert report.failed
        assert any(lvl == "FAIL" and "getTargetTRef" in msg for lvl, msg in _tref(report))

    def test_fails_when_setter_uses_ref_type(self):
        report = _report("class Foo:\n    def setTargetTRef(self, value: Optional[RefType]) -> None:\n        pass\n")
        assert report.failed
        assert any(lvl == "FAIL" and "setTargetTRef" in msg for lvl, msg in _tref(report))

    def test_fails_when_many_member_uses_ref_type(self):
        report = _report("class Foo:\n    def __init__(self):\n        self.targetTRefs: List[RefType] = []\n")
        assert report.failed
        assert any(lvl == "FAIL" and "targetTRefs" in msg for lvl, msg in _tref(report))

    def test_warns_when_single_member_is_bare_tref_type(self):
        report = _report("class Foo:\n    def __init__(self):\n        self.targetTRef: TRefType = None\n")
        assert not report.failed
        assert any(lvl == "WARN" and "Optional[TRefType]" in msg for lvl, msg in _tref(report))

    def test_silent_for_correct_shapes(self):
        report = _report("class Foo:\n" "    def __init__(self):\n" "        self.targetTRef: Optional[TRefType] = None\n" "        self.targetTRefs: List[TRefType] = []\n")
        assert _tref(report) == []

    def test_silent_for_non_tref_names(self):
        report = _report("class Foo:\n    def __init__(self):\n        self.targetRef: Optional[RefType] = None\n")
        assert _tref(report) == []

    def test_accepts_typing_qualified_annotation(self):
        report = _report("class Foo:\n    def __init__(self):\n        self.targetTRef: typing.Optional[TRefType] = None\n")
        assert _tref(report) == []

    def test_accepts_quoted_inner_type(self):
        report = _report("class Foo:\n    def __init__(self):\n        self.targetTRef: Optional['TRefType'] = None\n")
        assert _tref(report) == []
