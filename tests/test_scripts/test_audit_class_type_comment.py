"""Tests for the sync-autosar-class audit `check_type_comments` check (Rule 0003)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_type_comments = MODULE.check_type_comments


def _rows(source, start=0, end=None):
    lines = source.splitlines()
    report = Report()
    check_type_comments(report, lines, start, len(lines) if end is None else end)
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "TYPE-COMMENT"]


class TestCheckTypeComments:
    def test_fails_on_redundant_type_comment_beside_an_annotation(self):
        rows = _rows("class Foo:\n    def __init__(self):\n        self.name: Optional[str] = None  # type: Optional[str]\n")
        assert rows[0][0] == "FAIL"
        assert "line 3" in rows[0][1]
        assert "self.name" in rows[0][1]

    def test_fails_on_bare_assignment_with_a_type_comment(self):
        rows = _rows("class Foo:\n    def __init__(self):\n        self.name = None  # type: Optional[str]\n")
        assert rows[0][0] == "FAIL"

    def test_counts_every_hit(self):
        rows = _rows("class Foo:\n    def __init__(self):\n        self.name = None  # type: Optional[str]\n        self.items = []  # type: List[str]\n")
        assert rows[0][0] == "FAIL"
        assert "2 found" in rows[0][1]

    def test_clean_source_reports_ok(self):
        rows = _rows("class Foo:\n    def __init__(self):\n        self.name: Optional[str] = None\n        self.items: List[str] = []\n")
        assert rows and rows[0][0] == "ok"

    def test_type_ignore_directive_is_not_a_type_comment(self):
        rows = _rows("class Foo:\n    def __init__(self):\n        self.name: Optional[str] = None  # type: ignore[attr-defined]\n")
        assert rows[0][0] == "ok"

    def test_only_the_class_range_is_reported(self):
        source = "class Bar:\n    def __init__(self):\n        self.other = None  # type: Optional[str]\n\n\nclass Foo:\n    def __init__(self):\n        self.name: Optional[str] = None\n"
        start = next(index for index, line in enumerate(source.splitlines()) if line.startswith("class Foo"))
        rows = _rows(source, start, len(source.splitlines()))
        assert rows[0][0] == "ok"
