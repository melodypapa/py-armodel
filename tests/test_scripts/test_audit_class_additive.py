"""Tests for Rule 0039.3 additive opt-in writer activation and its ABS exemption."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_additive", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

from armodel.release import AUTOSARRelease  # noqa: E402

Report = MODULE.Report
_AbsDef = MODULE._AbsDef

STUB = "def writeSdgOptIn(self, element, rule):\n    self.notImplemented('Unsupported SdgOptIn before R23-11')\n".splitlines()
REAL = "def writeSdgOptIn(self, element, rule):\n    child = ET.SubElement(element, 'SDG-OPT-IN')\n".splitlines()
BASE = "src/armodel/writer/base/arxml_writer.py"
LEAF_ACTIVE = "src/armodel/writer/r4x/arxml_writer_r23_11.py"
LEAF_INACTIVE = "src/armodel/writer/r4x/arxml_writer_r4_0_3.py"
RELEASES = ("R4.0.3", "R4.2.2", "R21-11", "R23-11", "R26-11")
RAW_BY_CANONICAL = {r if r.startswith("R") else "R" + r: r for r in AUTOSARRelease.RELEASE_XSD_MAPPINGS}
SPAN = {"SdgOptIn": {"R23-11", "R26-11"}, "FMFeatureModel": {"R23-11", "R26-11"}}


def _stub_defs(cls, monkeypatch, defs_by_release, spans=None):
    monkeypatch.setattr(MODULE, "_release_span_index", lambda: spans or SPAN)
    monkeypatch.setattr(MODULE, "_xsd_group_has_members", lambda group: True)
    monkeypatch.setattr(MODULE, "_span_canonical_releases", lambda: RELEASES)
    monkeypatch.setattr(MODULE, "_writer_mro_definitions", lambda release, method: defs_by_release.get(release, ()))
    report = Report()
    MODULE.check_additive(report, cls, False)
    return [(level, msg) for level, code, msg in report.rows if code == "ADDITIVE"]


def _by_raw(defs_by_canonical):
    return {RAW_BY_CANONICAL[r]: v for r, v in defs_by_canonical.items()}


def _additive_defs():
    defs = {r: ((BASE, tuple(STUB)),) for r in RELEASES}
    for r in ("R23-11", "R26-11"):
        defs[r] = ((LEAF_ACTIVE, tuple(REAL)), (BASE, tuple(STUB)))
    return defs


class TestCheckAdditive:
    def test_additive_opt_in_is_ok(self, monkeypatch):
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(_additive_defs()))
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "additive opt-in" in rows[0][1]

    def test_real_body_in_inherited_base_fails(self, monkeypatch):
        defs = {r: ((BASE, tuple(REAL)),) for r in RELEASES}
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "subtractive" in rows[0][1]

    def test_suppression_stub_in_inactive_leaf_fails(self, monkeypatch):
        defs = {r: ((BASE, tuple(STUB)),) for r in RELEASES}
        for r in ("R23-11", "R26-11"):
            defs[r] = ((LEAF_ACTIVE, tuple(REAL)), (BASE, tuple(STUB)))
        defs["R4.0.3"] = ((LEAF_INACTIVE, tuple(STUB)), (BASE, tuple(STUB)))
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "inactive release leaf" in rows[0][1]

    def test_grandfathered_subtractive_backlog_is_ok(self, monkeypatch):
        defs = {r: ((BASE, tuple(REAL)),) for r in RELEASES}
        rows = _stub_defs("FMFeatureModel", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "grandfathered" in rows[0][1]

    def test_real_icmp_rule_is_additive(self):
        report = Report()
        MODULE.check_additive(report, "IcmpRule", False)
        rows = [(level, msg) for level, code, msg in report.rows if code == "ADDITIVE"]
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "additive opt-in" in rows[0][1]


class TestAbsAdditiveExemption:
    def _run_abs(self, monkeypatch, subs):
        monkeypatch.setattr(MODULE, "_release_span_index", lambda: SPAN)
        monkeypatch.setattr(MODULE, "_span_checked_releases", lambda: tuple(MODULE._span_canonical_releases()))
        base = _AbsDef("writeSdgOptIn", "writer", 1, "arxml_writer.py", 10, False, "stub")
        report = Report()
        MODULE.check_abs(report, "SdgOptIn", False, {"SdgOptIn": [base] + subs})
        return [(level, msg) for level, code, msg in report.rows if code == "ABS"]

    def test_additive_contract_stub_is_ok_not_warn(self, monkeypatch):
        subs = [
            _AbsDef("writeSdgOptIn", "writer", 3, "arxml_writer_r23_11.py", 20, False, "real"),
            _AbsDef("writeSdgOptIn", "writer", 3, "arxml_writer_r26_11.py", 20, False, "real"),
        ]
        rows = self._run_abs(monkeypatch, subs)
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "additive opt-in contract stub" in rows[0][1]

    def test_non_leaf_override_still_warns(self, monkeypatch):
        subs = [_AbsDef("writeSdgOptIn", "writer", 2, "base_arxml_writer_r4x.py", 20, False, "real")]
        rows = self._run_abs(monkeypatch, subs)
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "without @abstractmethod" in rows[0][1]

    def test_real_icmp_rule_abs_is_additive_ok(self):
        report = Report()
        MODULE.check_abs(report, "IcmpRule", False)
        rows = [(level, msg) for level, code, msg in report.rows if code == "ABS"]
        assert all(level == "ok" for level, _ in rows)
        assert any("additive opt-in contract stub" in msg for _, msg in rows)
