"""Tests for the sync-autosar-class audit `check_xsd_members` check (Rule 0032)."""

import importlib.util
from pathlib import Path
from typing import Dict, List, Optional

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_xsd_members", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_xsd_members = MODULE.check_xsd_members


def _run(monkeypatch, seq: List[str], writer: Dict[str, List[str]], parser: Optional[Dict[str, List[str]]] = None, cls: str = "Foo", enum: bool = False):
    monkeypatch.setattr(MODULE, "_xsd_group_sequence", lambda _cls, include_removed=False: seq)
    monkeypatch.setattr(MODULE, "_writer_method_body", lambda name: writer.get(name, []))
    monkeypatch.setattr(MODULE, "_parser_method_body", lambda name: (parser or {}).get(name, []))
    report = Report()
    check_xsd_members(report, cls, enum)
    return report


def _rows(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "XSD-MEMBERS"]


class TestCheckXsdMembers:
    def test_passes_when_every_group_element_is_written_and_read(self, monkeypatch):
        writer = {
            "writeFoo": [
                '        ET.SubElement(child_element, "ALPHA")',
                '        self.setChildElementOptionalRefType(child_element, "BETA", foo.getBetaRef())',
            ]
        }
        parser = {
            "readFoo": [
                '        self.getChildElementOptionalRefType(element, "ALPHA")',
                '        foo.setBetaRef(self.getChildElementOptionalRefType(element, "BETA"))',
            ]
        }
        report = _run(monkeypatch, ["ALPHA", "BETA"], writer, parser)
        assert not report.failed
        assert any(lvl == "ok" and "all 2 XSD group element(s)" in msg for lvl, msg in _rows(report))

    def test_fails_when_the_writer_never_emits_an_element(self, monkeypatch):
        writer = {"writeFoo": ['        ET.SubElement(child_element, "ALPHA")']}
        parser = {"readFoo": ['        self.getChildElementOptionalRefType(element, "ALPHA")', '        self.getChildElementOptionalRefType(element, "BETA")']}
        report = _run(monkeypatch, ["ALPHA", "BETA"], writer, parser)
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "writer never emits BETA" in message
        assert "reader never looks up" not in message

    def test_fails_when_the_reader_never_looks_an_element_up(self, monkeypatch):
        writer = {"writeFoo": ['        ET.SubElement(child_element, "ALPHA")', '        ET.SubElement(child_element, "BETA")']}
        parser = {"readFoo": ['        self.getChildElementOptionalRefType(element, "ALPHA")']}
        report = _run(monkeypatch, ["ALPHA", "BETA"], writer, parser)
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "reader never looks up BETA" in message
        assert "writer never emits" not in message

    def test_reads_element_findall_paths_and_namespaced_prefixes(self, monkeypatch):
        writer = {"writeFoo": ['        ET.SubElement(child_element, "FIELDS")']}
        parser = {"readFoo": ['        for field_element in element.findall("./xmlns:FIELDS/*", self.nsmap):']}
        report = _run(monkeypatch, ["FIELDS"], writer, parser)
        assert not report.failed

    def test_reads_tag_literals_passed_to_get_child_value_specification(self, monkeypatch):
        writer = {"writeFoo": ['        self.setChildValueSpecification(child_element, "VALUE", foo.getValue())']}
        parser = {"readFoo": ['        foo.setValue(self.getChildValueSpecification(element, "VALUE"))']}
        report = _run(monkeypatch, ["VALUE"], writer, parser)
        assert not report.failed

    def test_follows_shared_identifiable_helpers_on_both_sides(self, monkeypatch):
        writer = {
            "writeFoo": [
                "        self.writeIdentifiable(child_element, foo)",
                '        ET.SubElement(child_element, "ALPHA")',
            ],
            "writeIdentifiable": [
                "        self.writeIdentifiableLevel(element, identifiable)",
            ],
            "writeIdentifiableLevel": [
                '        self.setChildElementOptionalRefType(element, "VARIATION-POINT-REF", value)',
            ],
        }
        parser = {
            "readFoo": [
                "        self.readIdentifiable(element, foo)",
                '        self.getChildElementOptionalRefType(element, "ALPHA")',
            ],
            "readIdentifiable": [
                "        self.readMultilanguageReferrable(element, foo)",
                "        self.readIdentifiableLevel(element, foo)",
            ],
            "readIdentifiableLevel": [
                '        variation_point_element = self.find(element, "VARIATION-POINT-REF")',
            ],
        }
        report = _run(monkeypatch, ["ALPHA", "VARIATION-POINT-REF"], writer, parser)
        assert not report.failed
        assert any(lvl == "ok" for lvl, _msg in _rows(report))

    def test_traces_plural_wrapper_built_from_a_literal_child_key(self, monkeypatch):
        writer = {"writeFoo": ['        self.setChildElementOptionalRefTypeList(child_element, "ELEMENT-REF", foo.getElementRefs())']}
        parser = {"readFoo": ['        self.getChildElementOptionalRefTypeList(element, "ELEMENT-REF")']}
        report = _run(monkeypatch, ["ELEMENT-REFS"], writer, parser)
        assert not report.failed
        assert any(lvl == "ok" and "all 1 XSD group element(s)" in msg for lvl, msg in _rows(report))

    def test_warns_when_a_dynamic_tag_variable_hides_the_literal(self, monkeypatch):
        writer = {
            "writeFoo": [
                '        for tag, getter in (("ALPHA", foo.getAlpha),):',
                "            self.setChildElementOptionalBooleanValue(child_element, tag, getter())",
            ]
        }
        parser = {"readFoo": ['        self.getChildElementOptionalRefType(element, "ALPHA")']}
        report = _run(monkeypatch, ["ALPHA"], writer, parser)
        assert not report.failed
        assert any(lvl == "WARN" and "verify by hand" in msg for lvl, msg in _rows(report))

    def test_warns_when_neither_side_traces_the_element(self, monkeypatch):
        writer = {"writeFoo": ['        ET.SubElement(child_element, "ALPHA")']}
        parser = {"readFoo": ['        self.getChildElementOptionalRefType(element, "ALPHA")']}
        report = _run(monkeypatch, ["ALPHA", "BETA"], writer, parser)
        assert not report.failed
        assert any(lvl == "WARN" and "no literal trace on either side" in msg for lvl, msg in _rows(report))

    def test_info_when_no_xsd_group_sequence_exists(self, monkeypatch):
        report = _run(monkeypatch, [], {}, {})
        assert not report.failed
        assert any(lvl == "INFO" and "no XSD group sequence" in msg for lvl, msg in _rows(report))

    def test_info_when_no_entry_point_on_either_side(self, monkeypatch):
        report = _run(monkeypatch, ["ALPHA"], {}, {})
        assert not report.failed
        assert any(lvl == "INFO" and "no reader/writer entry point" in msg for lvl, msg in _rows(report))

    def test_warns_when_reader_entry_point_missing_while_writer_exists(self, monkeypatch):
        writer = {"writeFoo": ['        ET.SubElement(child_element, "ALPHA")']}
        report = _run(monkeypatch, ["ALPHA"], writer, {})
        assert not report.failed
        rows = _rows(report)
        assert any(lvl == "WARN" and "no reader entry point" in msg and "extract a named readFoo" in msg for lvl, msg in rows)

    def test_warns_when_writer_entry_point_missing_while_reader_exists(self, monkeypatch):
        parser = {"readFoo": ['        self.getChildElementOptionalRefType(element, "ALPHA")']}
        report = _run(monkeypatch, ["ALPHA"], {}, parser)
        assert not report.failed
        rows = _rows(report)
        assert any(lvl == "WARN" and "no writer entry point" in msg and "extract a named writeFoo" in msg for lvl, msg in rows)

    def test_enum_is_serialized_as_attribute_so_no_group_members(self, monkeypatch):
        report = _run(monkeypatch, ["ALPHA"], {}, {}, enum=True)
        assert not report.failed
        assert any(lvl == "ok" and "enum" in msg for lvl, msg in _rows(report))


class TestCheckRefListHelper:
    def _run(self, monkeypatch, bodies, reader_body=None):
        monkeypatch.setattr(MODULE, "_writer_method_bodies", lambda name: tuple(tuple(b) for b in bodies))
        monkeypatch.setattr(MODULE, "_parser_method_body", lambda name: list(reader_body or []))
        report = Report()
        MODULE.check_ref_list_helper(report, "Foo", False)
        return [(lvl, msg) for lvl, _code, msg in report.rows if _code == "SET-LIST"]

    def test_passes_when_set_child_element_optional_ref_type_list_used(self, monkeypatch):
        rows = self._run(monkeypatch, [['        self.setChildElementOptionalRefTypeList(child_element, "ELEMENT-REF", foo.getElementRefs())']])
        assert all(lvl == "ok" for lvl, _ in rows)

    def test_fails_when_plural_wrapper_is_hand_rolled(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            [
                [
                    '        refs_tag = ET.SubElement(child_element, "ELEMENT-REFS")',
                    "        for element_ref in foo.getElementRefs():",
                    '            self.setChildElementOptionalRefType(refs_tag, "ELEMENT-REF", element_ref)',
                ]
            ],
        )
        assert any(lvl == "FAIL" and "ELEMENT-REFS" in msg for lvl, msg in rows)

    def test_fails_when_any_instance_ref_list_is_hand_rolled(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            [
                [
                    '        irefs_tag = ET.SubElement(child_element, "COLLECTED-INSTANCE-IREFS")',
                    "        for instance_ref in foo.getCollectedInstanceIRefs():",
                    '            self.setAnyInstanceRef(irefs_tag, "COLLECTED-INSTANCE-IREF", instance_ref)',
                ]
            ],
        )
        assert any(lvl == "FAIL" and "COLLECTED-INSTANCE-IREFS" in msg for lvl, msg in rows)

    def test_passes_when_any_instance_ref_list_helper_used(self, monkeypatch):
        rows = self._run(monkeypatch, [['        self.setAnyInstanceRefList(child_element, "COLLECTED-INSTANCE-IREF", foo.getCollectedInstanceIRefs())']])
        assert all(lvl == "ok" for lvl, _ in rows)

    def test_fails_when_any_instance_ref_list_reader_is_hand_rolled(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            [],
            [
                '        for child_element in self.findall(element, "COLLECTED-INSTANCE-IREFS/COLLECTED-INSTANCE-IREF"):',
                "            foo.addCollectedInstanceIRef(self.getAnyInstanceRefFromElement(child_element))",
            ],
        )
        assert any(lvl == "FAIL" and "COLLECTED-INSTANCE-IREFS" in msg for lvl, msg in rows)

    def test_passes_when_any_instance_ref_list_reader_helper_used(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            [],
            [
                '        for instance_ref in self.getAnyInstanceRefList(element, "COLLECTED-INSTANCE-IREF"):',
                "            foo.addCollectedInstanceIRef(instance_ref)",
            ],
        )
        assert all(lvl == "ok" for lvl, _ in rows)

    def test_fails_when_plural_wrapper_loop_uses_local_variable(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            [
                [
                    "        irefs = foo.getByPassPointIRefs()",
                    "        if len(irefs) > 0:",
                    '            irefs_element = ET.SubElement(child_element, "BY-PASS-POINT-IREFS")',
                    "            for iref in irefs:",
                    '                self.setAnyInstanceRef(irefs_element, "BY-PASS-POINT-IREF", iref)',
                ]
            ],
        )
        assert any(lvl == "FAIL" and "BY-PASS-POINT-IREFS" in msg for lvl, msg in rows)

    def test_fails_when_reader_uses_nested_find_loop(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            [],
            [
                '        bypass_irefs_element = self.find(element, "BY-PASS-POINT-IREFS")',
                "        if bypass_irefs_element is not None:",
                '            for child_element in self.findall(bypass_irefs_element, "BY-PASS-POINT-IREF"):',
                "                container.addByPassPointIRef(self.getAnyInstanceRefFromElement(child_element))",
            ],
        )
        assert any(lvl == "FAIL" and "BY-PASS-POINT-IREFS" in msg for lvl, msg in rows)
