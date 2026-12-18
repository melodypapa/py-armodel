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

    def test_ok_when_a_removed_element_is_modeled_and_recorded_as_legacy(self, monkeypatch):
        section = "| `bar` | `Boolean` | `bar` | `Boolean` | attr | legacy (R4.1.3 Table 2.3, pp.36-37); removed in R23-11, kept because the R23-11 XSD still declares it |"
        report = _run(monkeypatch, [("OLD-THING", "bar", 42)], section=section)
        assert not report.failed
        assert any(lvl == "ok" and "legacy member" in msg for lvl, msg in _rows(report))

    def test_ok_when_removed_element_uses_plural_field_per_rule_0001_5(self, monkeypatch):
        node = _node("class Foo:\n    def __init__(self):\n        self.bars: list = []\n")
        section = "| `bars` | `List[Bar]` | `bar` | `Bar` | aggr | legacy (R4.1.3 Table 2.9, pp.47-48); removed in R23-11, kept because the R23-11 XSD still declares it |"
        report = _run(monkeypatch, [("BARS", "bar", 42)], section=section, node=node)
        assert not report.failed
        assert any(lvl == "ok" and "legacy member" in msg for lvl, msg in _rows(report))

    def test_ok_when_s_ending_member_uses_es_plural_field(self, monkeypatch):
        node = _node("class Foo:\n    def __init__(self):\n        self.implementationConfigClasses: list = []\n")
        section = "| `implementationConfigClasses` | `List[Bar]` | `implementationConfigClass` | `Bar` | aggr | legacy (R4.1.3 Table 2.9, pp.47-48); removed in R23-11, kept because the R23-11 XSD still declares it |"
        report = _run(monkeypatch, [("IMPLEMENTATION-CONFIG-CLASSES", "implementationConfigClass", 42)], section=section, node=node)
        assert not report.failed
        assert any(lvl == "ok" and "legacy member" in msg for lvl, msg in _rows(report))

    def test_warns_when_a_removed_element_is_modeled_without_provenance(self, monkeypatch):
        report = _run(monkeypatch, [("OLD-THING", "bar", 42)], section="No modeled deviations")
        assert not report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert "legacy" in message
        assert "still declares it" in message

    def test_ok_when_removed_ref_element_uses_ref_suffix_field_per_rule_0001_5(self, monkeypatch):
        node = _node("class Foo:\n    def __init__(self):\n        self.designRef: Optional[RefType] = None\n")
        section = "| `designRef` | `Optional[RefType]` | `design` | `X` | ref | legacy (R4.1.3 Table 2.3, pp.36-37); removed in R23-11, kept because the R23-11 XSD still declares it |"
        report = _run(monkeypatch, [("DESIGN-REF", "design", 42)], section=section, node=node)
        assert not report.failed
        assert any(lvl == "ok" and "legacy member" in msg for lvl, msg in _rows(report))

    def test_fails_when_a_removed_element_is_not_modeled(self, monkeypatch):
        report = _run(monkeypatch, [("OLD-THING", "oldThing", 42)])
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "extract the definition from the last release" in message
        assert "round-trip" in message

    def test_fails_for_a_removed_element_modeled_only_as_an_accessor_name_mismatch(self, monkeypatch):
        node = _node("class Foo:\n    def getBar(self):\n        return None\n")
        report = _run(monkeypatch, [("OLD-THING", "oldThing", 0)], node=node)
        assert report.failed

    def test_enum_is_serialized_as_attribute_so_no_group_members(self, monkeypatch):
        report = _run(monkeypatch, [("OLD-THING", "oldThing", 42)], enum=True)
        assert not report.failed
        assert any(lvl == "ok" and "enum" in msg for lvl, msg in _rows(report))
