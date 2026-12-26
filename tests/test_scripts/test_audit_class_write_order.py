"""Tests for the sync-autosar-class audit `check_write_order` check (Rule 0029)."""

import importlib.util
from pathlib import Path
from typing import Dict, List

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_write_order", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_write_order = MODULE.check_write_order


def _run(monkeypatch, cls: str, seq: List[str], bodies: Dict[str, List[str]], enum: bool = False):
    monkeypatch.setattr(MODULE, "_xsd_group_sequence", lambda _cls: seq)
    monkeypatch.setattr(MODULE, "_writer_method_body", lambda name: bodies.get(name, []))
    report = Report()
    check_write_order(report, cls, enum)
    return report


def _rows(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "WRITE-ORDER"]


class TestCheckWriteOrder:
    def test_passes_when_emission_matches_xsd_sequence(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        ET.SubElement(element, "ALPHA")',
                '        ET.SubElement(element, "BETA")',
                '        ET.SubElement(element, "GAMMA")',
            ]
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA", "GAMMA"], bodies)
        assert not report.failed
        assert any(lvl == "ok" and "XSD group order" in msg for lvl, msg in _rows(report))

    def test_fails_when_emission_is_out_of_xsd_order(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        ET.SubElement(element, "ALPHA")',
                '        ET.SubElement(element, "GAMMA")',
                '        ET.SubElement(element, "BETA")',
            ]
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA", "GAMMA"], bodies)
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "position 2" in message
        assert "got GAMMA" in message
        assert "expected BETA" in message

    def test_ignores_tags_not_declared_in_the_xsd_group(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        ET.SubElement(element, "ALPHA")',
                '        ET.SubElement(element, "NOT-IN-XSD")',
                '        ET.SubElement(element, "BETA")',
            ]
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], bodies)
        assert not report.failed

    def test_info_when_fewer_than_two_schema_elements_are_emitted(self, monkeypatch):
        bodies = {"writeFoo": ['        ET.SubElement(element, "ALPHA")']}
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], bodies)
        assert not report.failed
        assert any(lvl == "INFO" and "fewer than 2" in msg for lvl, msg in _rows(report))

    def test_info_when_no_xsd_group_sequence_exists(self, monkeypatch):
        report = _run(monkeypatch, "Foo", [], {"writeFoo": []})
        assert not report.failed
        assert any(lvl == "INFO" and "no XSD group sequence" in msg for lvl, msg in _rows(report))

    def test_info_when_no_writer_entry_point_exists(self, monkeypatch):
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], {})
        assert not report.failed
        assert any(lvl == "INFO" and "no writeFoo/setFoo entry point" in msg for lvl, msg in _rows(report))

    def test_enum_is_serialized_as_attribute_so_no_element_order(self, monkeypatch):
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], {}, enum=True)
        assert not report.failed
        assert any(lvl == "ok" and "enum" in msg for lvl, msg in _rows(report))

    def test_follows_same_class_helper_delegation(self, monkeypatch):
        bodies = {
            "writeFoo": [
                "        self.setFooBody(element, foo)",
            ],
            "setFooBody": [
                '        ET.SubElement(element, "ALPHA")',
                '        ET.SubElement(element, "BETA")',
            ],
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], bodies)
        assert not report.failed
        assert any(lvl == "ok" and "XSD group order" in msg for lvl, msg in _rows(report))

    def test_ignores_commented_out_emissions(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        child_element = ET.SubElement(element, "FOO")',
                '        # self.setChildElementOptionalLiteral(child_element, "BETA", value)',
                '        ET.SubElement(child_element, "ALPHA")',
                '        ET.SubElement(child_element, "BETA")',
            ]
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], bodies)
        assert not report.failed

    def test_ignores_tags_emitted_inside_nested_wrappers(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        child_element = ET.SubElement(element, "FOO")',
                '        ET.SubElement(child_element, "ALPHA")',
                '        wrapper = ET.SubElement(child_element, "BETA")',
                '        cond = ET.SubElement(wrapper, "COND")',
                '        self.setChildElementOptionalRefType(cond, "DELTA", value)',
                '        ET.SubElement(child_element, "EPSILON")',
            ]
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "DELTA", "BETA", "EPSILON"], bodies)
        assert not report.failed

    def test_ignores_nested_wrapper_tags_inside_helper(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        child_element = ET.SubElement(element, "FOO")',
                "        self.setFooBody(child_element, foo)",
            ],
            "setFooBody": [
                "    def setFooBody(self, element, foo):",
                '        ET.SubElement(element, "ALPHA")',
                '        wrapper = ET.SubElement(element, "BETA")',
                '        self.setChildElementOptionalRefType(wrapper, "DELTA", value)',
                '        ET.SubElement(element, "EPSILON")',
            ],
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "DELTA", "BETA", "EPSILON"], bodies)
        assert not report.failed

    def test_falls_back_to_alternate_entry_point(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        ET.SubElement(element, "WRAPPER")',
            ],
            "setFoo": [
                '        ET.SubElement(element, "ALPHA")',
                '        ET.SubElement(element, "BETA")',
            ],
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], bodies)
        assert not report.failed
        assert any(lvl == "ok" and "setFoo emits 2 schema elements" in msg for lvl, msg in _rows(report))

    def test_detects_out_of_order_through_helper_delegation(self, monkeypatch):
        bodies = {
            "writeFoo": [
                "        self.setFooBody(element, foo)",
            ],
            "setFooBody": [
                '        ET.SubElement(element, "BETA")',
                '        ET.SubElement(element, "ALPHA")',
            ],
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "BETA"], bodies)
        assert report.failed
        assert any(lvl == "FAIL" and "position 1" in msg for lvl, msg in _rows(report))

    def test_caller_created_element_with_nested_subelement_still_checks_order(self, monkeypatch):
        bodies = {
            "writeFoo": [
                '        ET.SubElement(element, "ALPHA")',
                '        child = ET.SubElement(element, "CHILD")',
                '        ET.SubElement(child, "CODE")',
                '        ET.SubElement(element, "BETA")',
            ]
        }
        report = _run(monkeypatch, "Foo", ["ALPHA", "CHILD", "BETA"], bodies)
        assert not report.failed
        assert any(lvl == "ok" and "XSD group order" in msg for lvl, msg in _rows(report))

    def test_ipv4_and_ipv6_xsd_group_names(self):
        assert MODULE._upper_group_name("Ipv4Rule") == "IPV-4-RULE"
        assert MODULE._upper_group_name("Ipv6Rule") == "IPV-6-RULE"
        assert MODULE._upper_group_name("IcmpRule") == "ICMP-RULE"
