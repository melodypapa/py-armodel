"""Tests for the sync-autosar-class audit `check_xsd_removed` check (Rule 0032 step 6)."""

import ast
import importlib.util
import textwrap
from pathlib import Path
from typing import List, Tuple

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_xsd_removed", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_xsd_removed = MODULE.check_xsd_removed


def _node(source: str = "class Foo:\n    def __init__(self):\n        self.bar = None\n") -> ast.ClassDef:
    node = ast.parse(textwrap.dedent(source)).body[0]
    assert isinstance(node, ast.ClassDef)
    return node


def _run(monkeypatch, removed: List[Tuple[str, str, int]], section: str = "", node: ast.ClassDef = None, enum: bool = False):
    monkeypatch.setattr(MODULE, "_xsd_group_removed", lambda _cls: tuple(removed))
    monkeypatch.setattr(MODULE, "_deviation_section", lambda _cls: section)
    report = Report()
    check_xsd_removed(report, "Foo", node or _node(), enum)
    return report


def _rows(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "XSD-REMOVED"]


class TestCheckXsdRemoved:
    def test_ok_when_the_group_has_no_removed_elements(self, monkeypatch):
        report = _run(monkeypatch, [])
        assert not report.failed
        assert any(lvl == "ok" and "no atp.Status" in msg for lvl, msg in _rows(report))

    def test_fails_when_a_removed_element_is_modeled_as_a_field(self, monkeypatch):
        report = _run(monkeypatch, [("OLD-THING", "bar", 42)])
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "OLD-THING (xsd line 42)" in message
        assert "must not be modeled" in message

    def test_fails_when_a_removed_element_is_modeled_as_an_accessor(self, monkeypatch):
        node = _node("class Foo:\n    def getBar(self):\n        return None\n")
        report = _run(monkeypatch, [("OLD-THING", "getBar", 0)], node=node)
        assert report.failed
        assert "must not be modeled" in next(msg for lvl, msg in _rows(report) if lvl == "FAIL")

    def test_fails_when_a_removed_element_is_unmodeled_and_unrecorded(self, monkeypatch):
        report = _run(monkeypatch, [("OLD-THING", "oldThing", 42)], section="No modeled deviations")
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "not modeled but unrecorded" in message
        assert "removed upstream" in message

    def test_warns_when_a_removed_element_is_recorded_as_a_deviation(self, monkeypatch):
        section = "| — *(not modeled)* | `—` | `oldThing` | `Boolean` | attr | removed upstream: R4.2.1; not modeled |"
        report = _run(monkeypatch, [("OLD-THING", "oldThing", 42)], section=section)
        assert not report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert "not accepted" in message
        assert "9b" in message

    def test_enum_is_serialized_as_attribute_so_no_group_members(self, monkeypatch):
        report = _run(monkeypatch, [("OLD-THING", "oldThing", 42)], enum=True)
        assert not report.failed
        assert any(lvl == "ok" and "enum" in msg for lvl, msg in _rows(report))
