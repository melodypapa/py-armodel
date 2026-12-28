"""Tests for the sync-autosar-class audit `check_xsd_removed` check (Rule 0044)."""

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


def _run(monkeypatch, status_members: List[Tuple[str, str, str, int]], release: str = "R26-11", node: ast.ClassDef = None, enum: bool = False):
    monkeypatch.setattr(MODULE, "_xsd_group_status_members", lambda _cls: tuple(status_members))
    monkeypatch.setattr(MODULE, "_resolved_xsd_release", lambda _release=None: release)
    report = Report()
    check_xsd_removed(report, "Foo", node or _node(), enum)
    return report


def _rows(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "XSD-REMOVED"]


class TestCheckXsdRemoved:
    def test_ok_when_the_group_has_no_status_elements(self, monkeypatch):
        report = _run(monkeypatch, [])
        assert not report.failed
        assert any(lvl == "ok" and "no atp.Status" in msg for lvl, msg in _rows(report))

    def test_removed_member_is_listed_with_release_and_skip_policy(self, monkeypatch):
        report = _run(monkeypatch, [("removed", "OLD-THING", "oldThing", 42)])
        assert not report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert "R26-11" in message
        assert 'atp.Status="removed"' in message
        assert "OLD-THING" in message
        assert "skip" in message
        assert "never emit" in message
        assert "no raise" in message
        assert "warning=True" not in message
        assert "9b review" in message
        assert "Rule 0044" in message

    def test_obsolete_member_is_listed_with_release_and_warn_policy(self, monkeypatch):
        report = _run(monkeypatch, [("obsolete", "OLD-THING", "oldThing", 7)])
        assert not report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert "R26-11" in message
        assert 'atp.Status="obsolete"' in message
        assert "per (class, tag) per save" in message
        assert "9b review" in message

    def test_release_version_comes_from_the_target_release(self, monkeypatch):
        report = _run(monkeypatch, [("removed", "OLD-THING", "oldThing", 0)], release="4.3.1")
        assert not report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert message.startswith("4.3.1 removed member")
        assert "skip" in message

    def test_unmodeled_removed_member_does_not_fail(self, monkeypatch):
        report = _run(monkeypatch, [("removed", "OLD-THING", "oldThing", 42)], node=ast.parse("class Foo:\n    pass\n").body[0])
        assert not report.failed
        assert not any(lvl == "FAIL" for lvl, _ in _rows(report))

    def test_enum_is_serialized_as_attribute_so_no_group_members(self, monkeypatch):
        report = _run(monkeypatch, [("removed", "OLD-THING", "oldThing", 42)], enum=True)
        assert not report.failed
        assert any(lvl == "ok" and "enum" in msg for lvl, msg in _rows(report))
