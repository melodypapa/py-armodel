"""Tests for the sync-autosar-class audit ELEMENT-OWNER check (Rule 0046)."""

import ast
import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_element_owner", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report


def _parse(source):
    return ast.parse(source.strip()).body[0]


def _rows(cls, index, enum=False):
    report = Report()
    MODULE.check_element_owner(report, cls, enum, index)
    return [(level, code, msg) for level, code, msg in report.rows if code == "ELEMENT-OWNER"]


class TestCamelToXmlTag:
    def test_acronyms_and_digits(self):
        assert MODULE._camel_to_xml_tag("Foo") == "FOO"
        assert MODULE._camel_to_xml_tag("TDEventVfbReference") == "TD-EVENT-VFB-REFERENCE"
        assert MODULE._camel_to_xml_tag("Ipv4Rule") == "IPV-4-RULE"
        assert MODULE._camel_to_xml_tag("PortInterfaceBlueprintMapping") == "PORT-INTERFACE-BLUEPRINT-MAPPING"


class TestElementOwnerHelpers:
    def test_subelement_events_and_own_tags(self):
        fn = _parse(
            """
def writeFoo(self, element, foo):
    child_element = ET.SubElement(element, "FOO")
    self.writeARObject(child_element, foo)
    sub = ET.SubElement(child_element, "BAR")
"""
        )
        assert MODULE._element_owner_subelement_events(fn) == [(2, "child_element", "element", "FOO"), (4, "sub", "child_element", "BAR")]
        assert MODULE._element_owner_own_tags(fn) == {"FOO"}

    def test_arg0_creation_variable_and_inline(self):
        fn = _parse(
            """
def caller(self, element, foo):
    foo_tag = ET.SubElement(element, "FOO")
    self.writeFoo(foo_tag, foo)
    self.writeFoo(ET.SubElement(element, "FOO"), foo)
"""
        )
        calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "writeFoo"]
        assert MODULE._element_owner_arg0_creation(fn, calls[0].lineno, calls[0].args[0]) == ("element", "FOO")
        assert MODULE._element_owner_arg0_creation(fn, calls[1].lineno, calls[1].args[0]) == ("element", "FOO")
        assert MODULE._element_owner_arg0_creation(fn, 1, ast.Name(id="element")) is None


class TestCheckElementOwner:
    def test_hoisted_defect_fails(self):
        index = {"Foo": ["src/armodel/writer/base/arxml_writer.py:12 (caller) — caller creates <FOO> but writeFoo does not; writeFoo must own its class-named ET.SubElement (Rule 0046)"]}
        rows = _rows("Foo", index)
        assert rows and rows[0][0] == "FAIL"
        assert "ELEMENT-OWNER" == rows[0][1]
        assert "Rule 0046" in rows[0][2]

    def test_clean_class_is_ok(self):
        rows = _rows("Foo", {})
        assert len(rows) == 1 and rows[0][0] == "ok"

    def test_enum_is_ok(self):
        rows = _rows("SomeEnum", {}, enum=True)
        assert len(rows) == 1 and rows[0][0] == "ok"

    def test_self_recursive_double_creation_fails(self, monkeypatch, tmp_path):
        writer = tmp_path / "src/armodel/writer/base/fake.py"
        writer.parent.mkdir(parents=True)
        writer.write_text(
            """class FakeWriter:
    def writeFoo(self, element, foo):
        child_element = ET.SubElement(element, "FOO")
        self.writeFoo(ET.SubElement(child_element, "FOO"), foo)
"""
        )
        monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
        monkeypatch.setattr(MODULE, "_INDEXES", {})
        hits = MODULE._element_owner_hits()
        assert "Foo" in hits
        assert "both caller and writeFoo create <FOO>" in hits["Foo"][0]

    def test_real_tree_is_clean(self):
        assert MODULE._element_owner_hits() == {}
