"""Tests for the sync-autosar-class audit `check_ap_only` check (Rule 0015 AP-only carve-out)."""

import importlib.util
from pathlib import Path
from typing import Dict, List, Optional, Set

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_ap_only", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_ap_only = MODULE.check_ap_only

AP_CITATION = "# Spec: AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 4.7, p.164"
CP_CITATION = "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.1, p.88"


def _run(
    monkeypatch,
    restricted: Dict[str, str],
    seq: List[str],
    writer: Dict[str, List[str]],
    parser: Optional[Dict[str, List[str]]] = None,
    blk_lines: Optional[List[str]] = None,
    cls: str = "Foo",
    enum: bool = False,
):
    monkeypatch.setattr(MODULE, "_xsd_group_restricted", lambda _cls: {tag: {p.strip() for p in raw.split(",")} for tag, raw in restricted.items()})
    monkeypatch.setattr(MODULE, "_xsd_group_sequence", lambda _cls, include_removed=False: seq)
    monkeypatch.setattr(MODULE, "_writer_method_body", lambda name: writer.get(name, []))
    monkeypatch.setattr(MODULE, "_parser_method_body", lambda name: (parser or {}).get(name, []))
    report = Report()
    check_ap_only(report, cls, enum, blk_lines or [])
    return [(lvl, msg) for lvl, _code, msg in report.rows if _code == "AP-ONLY"]


def _both_sides(tag: str) -> tuple:
    writer = {
        "writeFoo": [
            '        self.setChildElementOptionalBooleanValue(child_element, "IS-SERVICE", foo.getIsService())',
            "        self.writeFooNamespaces(child_element, foo)",
        ],
        "writeFooNamespaces": [
            '        namespaces_tag = ET.SubElement(element, "%s")' % tag,
            "        self.writeSymbolProps(namespaces_tag, value)",
        ],
    }
    parser = {
        "readFoo": [
            '        self.getChildElementOptionalBooleanValue(element, "IS-SERVICE")',
            "        self.readFooNamespaces(element, foo)",
        ],
        "readFooNamespaces": [
            '        for namespaces_element in self.findall(element, "%s/*"):' % tag,
            "            self.readSymbolProps(namespaces_element, value)",
        ],
    }
    return writer, parser


class TestCheckApOnly:
    def test_enum_has_no_group_members(self, monkeypatch):
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["NAMESPACES"], {}, {}, enum=True)
        assert rows == [("ok", "enum — no group members")]

    def test_ok_when_the_group_carries_no_restrict_tags(self, monkeypatch):
        rows = _run(monkeypatch, {}, ["ALPHA"], {}, {})
        assert rows == [("ok", 'no mmt.RestrictToStandards="AP" group element(s)')]

    def test_ok_when_the_restricted_element_is_not_ap_only(self, monkeypatch):
        rows = _run(monkeypatch, {"NAMESPACES": "CP,AP"}, ["NAMESPACES"], {}, {})
        assert rows == [("ok", 'no mmt.RestrictToStandards="AP" group element(s)')]

    def test_ok_when_an_ap_only_element_is_absent_from_the_sequence(self, monkeypatch):
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["IS-SERVICE"], {}, {})
        assert rows == [("ok", 'no mmt.RestrictToStandards="AP" group element(s)')]

    def test_infos_when_an_ap_only_element_is_not_modeled(self, monkeypatch):
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["IS-SERVICE", "NAMESPACES"], {"writeFoo": ['        self.setChildElementOptionalBooleanValue(child_element, "IS-SERVICE", foo.getIsService())']}, {"readFoo": ['        self.getChildElementOptionalBooleanValue(element, "IS-SERVICE")']})
        assert len(rows) == 1 and rows[0][0] == "INFO"
        assert "NAMESPACES is not modeled" in rows[0][1]
        assert "Rule 0015" in rows[0][1] and "by hand at 9b" in rows[0][1]

    def test_ok_when_an_ap_only_element_is_modeled_with_an_ap_citation(self, monkeypatch):
        writer, parser = _both_sides("NAMESPACES")
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["IS-SERVICE", "NAMESPACES"], writer, parser, [CP_CITATION, AP_CITATION])
        assert rows == [("ok", "AP-only element(s) modeled under the Rule 0015 carve-out: NAMESPACES")]

    def test_hand_off_note_when_no_spec_line_cites_an_ap_document(self, monkeypatch):
        writer, parser = _both_sides("NAMESPACES")
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["IS-SERVICE", "NAMESPACES"], writer, parser, [CP_CITATION])
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "verify the AP table backing by hand" in rows[0][1]

    def test_info_when_no_entry_point_can_trace_the_ap_only_member(self, monkeypatch):
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["NAMESPACES"], {}, {}, [AP_CITATION])
        assert len(rows) == 1 and rows[0][0] == "INFO"
        assert "cannot be traced" in rows[0][1]

    def test_unrelated_citation_text_does_not_count_as_ap_backing(self, monkeypatch):
        writer, parser = _both_sides("NAMESPACES")
        rows = _run(monkeypatch, {"NAMESPACES": "AP"}, ["IS-SERVICE", "NAMESPACES"], writer, parser, [CP_CITATION, "# Spec: AUTOSAR_CP_TPS_ManifestDiag.pdf, Table 2.1, p.3"])
        assert len(rows) == 1 and "verify the AP table backing by hand" in rows[0][1]
