"""Tests for Rule 0039.3 additive opt-in writer activation and its ABS exemption."""

import importlib.util
from pathlib import Path
from typing import Dict, Sequence, Tuple

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_additive", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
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
CANON_BY_RAW = {v: k for k, v in RAW_BY_CANONICAL.items()}
SPAN = {"SdgOptIn": {"R23-11", "R26-11"}, "FMFeatureModel": {"R23-11", "R26-11"}}
WriterDefinition = Tuple[str, Tuple[str, ...]]
WriterDefinitions = Dict[str, Tuple[WriterDefinition, ...]]


def _base_defs(releases: Sequence[str], lines: Sequence[str]) -> WriterDefinitions:
    return {release: ((BASE, tuple(lines)),) for release in releases}


def _stub_defs(cls, monkeypatch, defs_by_release, spans=None, releases=None):
    releases = releases or RELEASES
    monkeypatch.setattr(MODULE, "_release_span_index", lambda: spans or SPAN)
    monkeypatch.setattr(MODULE, "_xsd_group_has_members", lambda group: True)
    monkeypatch.setattr(MODULE, "_span_canonical_releases", lambda: releases)
    monkeypatch.setattr(MODULE, "_release_order", lambda: releases)
    monkeypatch.setattr(MODULE, "_all_release_group_members", lambda: {r: {"SDG-OPT-IN": (("A",), ())} for r in RELEASES})
    monkeypatch.setattr(MODULE, "_all_release_obsolete_tags", lambda: {})
    monkeypatch.setattr(MODULE, "_xsd_path", lambda release: Path("x.xsd"))
    monkeypatch.setattr(MODULE, "_writer_mro_definitions", lambda release, method: defs_by_release.get(release, ()))
    report = Report()
    MODULE.check_additive(report, cls, False)
    return [(level, msg) for level, code, msg in report.rows if code == "ADDITIVE"]


def _by_raw(defs_by_canonical):
    return {RAW_BY_CANONICAL[r]: v for r, v in defs_by_canonical.items()}


def _additive_defs():
    defs = _base_defs(RELEASES, STUB)
    for r in ("R23-11", "R26-11"):
        defs[r] = ((LEAF_ACTIVE, tuple(REAL)), (BASE, tuple(STUB)))
    return defs


class TestCheckAdditive:
    def test_additive_opt_in_is_ok(self, monkeypatch):
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(_additive_defs()))
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "additive opt-in" in rows[0][1]

    def test_real_body_in_inherited_base_fails(self, monkeypatch):
        defs = _base_defs(RELEASES, REAL)
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "subtractive" in rows[0][1]

    def test_suppression_stub_in_inactive_leaf_fails(self, monkeypatch):
        defs = _base_defs(RELEASES, STUB)
        for r in ("R23-11", "R26-11"):
            defs[r] = ((LEAF_ACTIVE, tuple(REAL)), (BASE, tuple(STUB)))
        defs["R4.0.3"] = ((LEAF_INACTIVE, tuple(STUB)), (BASE, tuple(STUB)))
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "inactive release leaf" in rows[0][1]

    def test_grandfathered_subtractive_backlog_is_ok(self, monkeypatch):
        defs = _base_defs(RELEASES, REAL)
        rows = _stub_defs("FMFeatureModel", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "grandfathered" in rows[0][1]

    def test_real_icmp_rule_is_additive(self):
        report = Report()
        MODULE.check_additive(report, "IcmpRule", False)
        rows = [(level, msg) for level, code, msg in report.rows if code == "ADDITIVE"]
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "additive opt-in" in rows[0][1]
        assert "earliest active release leaf" in rows[0][1]

    def test_one_body_in_earliest_active_leaf_inherited_is_ok(self, monkeypatch):
        defs = _base_defs(RELEASES, STUB)
        for r in ("R23-11", "R24-11", "R25-11", "R26-11"):
            defs[r] = ((LEAF_ACTIVE, tuple(REAL)), (BASE, tuple(STUB)))
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "ok"

    def test_redundant_duplicate_body_in_later_active_leaf_fails(self, monkeypatch):
        defs = _base_defs(RELEASES, STUB)
        defs["R23-11"] = ((LEAF_ACTIVE, tuple(REAL)), (BASE, tuple(STUB)))
        defs["R26-11"] = (("src/armodel/writer/r4x/arxml_writer_r26_11.py", tuple(REAL)), (BASE, tuple(STUB)))
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs))
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "redundant duplicate" in rows[0][1]

    def test_keyed_set_writer_is_recognized(self, monkeypatch):
        releases = ("R2.1.18", "R4.0.3", "R26-11")
        spans = {"SdgOptIn": set(releases)}
        leaf_legacy = "src/armodel/writer/legacy/arxml_writer_r2_1_18.py"
        leaf_active = "src/armodel/writer/r4x/arxml_writer_r4_0_3.py"
        set_stub = tuple(line.replace("writeSdgOptIn", "setSdgOptIn") for line in STUB)
        set_real = tuple(line.replace("writeSdgOptIn", "setSdgOptIn") for line in REAL)
        defs = {}
        for r in releases:
            if r == "R2.1.18":
                defs[r] = ((leaf_legacy, set_real), (BASE, set_stub))
            else:
                defs[r] = ((leaf_active, set_real), (BASE, set_stub))

        def fake_mro(release, method):
            if not method.startswith("set"):
                return ()
            return defs[CANON_BY_RAW.get(release, release)]

        def fake_eff(release, method):
            if not method.startswith("set"):
                return None
            return defs[CANON_BY_RAW.get(release, release)][0]

        MODULE._MEMOS.clear()
        monkeypatch.setattr(MODULE, "_release_span_index", lambda: spans)
        monkeypatch.setattr(MODULE, "_xsd_group_has_members", lambda group: True)
        monkeypatch.setattr(MODULE, "_span_canonical_releases", lambda: releases)
        monkeypatch.setattr(MODULE, "_span_checked_releases", lambda: releases)
        monkeypatch.setattr(MODULE, "_release_order", lambda: releases)
        monkeypatch.setattr(MODULE, "_all_release_group_members", lambda: {r: {"SDG-OPT-IN": (("A",), ())} for r in releases})
        monkeypatch.setattr(MODULE, "_all_release_obsolete_tags", lambda: {})
        monkeypatch.setattr(MODULE, "_xsd_schema", lambda release: {"declared": {r: {"SDG-OPT-IN"} for r in releases}.get(release, set())})
        monkeypatch.setattr(MODULE, "_xsd_path", lambda release: Path("x.xsd"))
        monkeypatch.setattr(MODULE, "_writer_mro_definitions", fake_mro)
        monkeypatch.setattr(MODULE, "_effective_writer_definition", fake_eff)
        for check, code in ((MODULE.check_additive, "ADDITIVE"), (MODULE.check_xsd_activation, "ACTIVATION")):
            report = Report()
            check(report, "SdgOptIn", False)
            rows = [(level, msg) for level, c, msg in report.rows if c == code]
            assert len(rows) == 1 and rows[0][0] == "ok", rows

    def test_one_real_body_per_writer_family_is_ok(self, monkeypatch):
        legacy_releases = ("R2.1.18", "R3.2.3")
        releases = legacy_releases + RELEASES
        spans = {"SdgOptIn": set(releases)}
        leaf_legacy = "src/armodel/writer/legacy/arxml_writer_r2_1_18.py"
        defs = _base_defs(releases, STUB)
        for r in releases:
            leaf = leaf_legacy if r in legacy_releases else LEAF_ACTIVE
            defs[r] = ((leaf, tuple(REAL)), (BASE, tuple(STUB)))
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs), spans=spans, releases=releases)
        assert len(rows) == 1 and rows[0][0] == "ok"
        assert "additive opt-in" in rows[0][1]

    def test_redundant_duplicate_body_within_one_family_fails(self, monkeypatch):
        releases = ("R2.1.18", "R3.2.3")
        spans = {"SdgOptIn": set(releases)}
        leaf_legacy = "src/armodel/writer/legacy/arxml_writer_r2_1_18.py"
        leaf_dup = "src/armodel/writer/legacy/arxml_writer_r3_2_3.py"
        defs = _base_defs(releases, STUB)
        defs["R2.1.18"] = ((leaf_legacy, tuple(REAL)), (BASE, tuple(STUB)))
        defs["R3.2.3"] = ((leaf_dup, tuple(REAL)), (BASE, tuple(STUB)))
        rows = _stub_defs("SdgOptIn", monkeypatch, _by_raw(defs), spans=spans, releases=releases)
        assert len(rows) == 1 and rows[0][0] == "FAIL"
        assert "redundant duplicate" in rows[0][1]

    def test_gapped_span_gap_release_without_group_declaration(self, monkeypatch):
        """A gapped XSD span may place one real body in each active segment's
        earliest leaf, inheriting it across gap releases whose schema declares
        no group for the class (Rule 0039.3)."""
        releases = ("R3.0.4", "R3.0.5", "R3.1.2", "R4.0.3", "R23-11", "R26-11")
        active = set(releases) - {"R3.0.5"}
        declared = {r: {"SDG-OPT-IN"} for r in releases if r in active}
        groups = {r: {"SDG-OPT-IN": (("A",), ())} for r in releases if r in active}
        leaf304 = "src/armodel/writer/legacy/arxml_writer_r3_0_4.py"
        leaf312 = "src/armodel/writer/legacy/arxml_writer_r3_1_2.py"
        leaf403 = "src/armodel/writer/r4x/arxml_writer_r4_0_3.py"
        defs = _base_defs(releases, STUB)
        for r in ("R3.0.4", "R3.0.5"):
            defs[r] = ((leaf304, tuple(REAL)), (BASE, tuple(STUB)))
        for r in ("R3.1.2", "R4.0.3", "R23-11", "R26-11"):
            leaf = leaf312 if r == "R3.1.2" else leaf403
            defs[r] = ((leaf, tuple(REAL)), (BASE, tuple(STUB)))
        MODULE._MEMOS.clear()
        monkeypatch.setattr(MODULE, "_release_span_index", lambda: {"SdgOptIn": active})
        monkeypatch.setattr(MODULE, "_xsd_group_has_members", lambda group: True)
        monkeypatch.setattr(MODULE, "_span_canonical_releases", lambda: releases)
        monkeypatch.setattr(MODULE, "_span_checked_releases", lambda: releases)
        monkeypatch.setattr(MODULE, "_release_order", lambda: releases)
        monkeypatch.setattr(MODULE, "_all_release_group_members", lambda: groups)
        monkeypatch.setattr(MODULE, "_all_release_obsolete_tags", lambda: {})
        monkeypatch.setattr(MODULE, "_xsd_schema", lambda release: {"declared": declared.get(release, set())})
        monkeypatch.setattr(MODULE, "_xsd_path", lambda release: Path("x.xsd"))

        def _defs(release, method):
            return defs[CANON_BY_RAW.get(release, release)]

        monkeypatch.setattr(MODULE, "_writer_mro_definitions", _defs)
        monkeypatch.setattr(MODULE, "_effective_writer_definition", lambda release, method: defs[CANON_BY_RAW.get(release, release)][0])
        for check in (MODULE.check_additive, MODULE.check_xsd_activation):
            report = Report()
            check(report, "SdgOptIn", False)
            rows = [(level, msg) for level, code, msg in report.rows if code in ("ADDITIVE", "ACTIVATION")]
            assert len(rows) == 1 and rows[0][0] == "ok", rows

    def test_gapped_span_gap_release_declaring_group_still_fails(self, monkeypatch):
        """The exemption does not cover a gap release whose XSD declares the group."""
        releases = ("R3.0.4", "R3.0.5", "R4.0.3", "R23-11")
        active = set(releases) - {"R3.0.5"}
        declared = {r: {"SDG-OPT-IN"} for r in releases}
        groups = {r: {"SDG-OPT-IN": (("A",), ())} for r in releases}
        leaf304 = "src/armodel/writer/legacy/arxml_writer_r3_0_4.py"
        leaf403 = "src/armodel/writer/r4x/arxml_writer_r4_0_3.py"
        defs = _base_defs(releases, STUB)
        for r in ("R3.0.4", "R3.0.5"):
            defs[r] = ((leaf304, tuple(REAL)), (BASE, tuple(STUB)))
        for r in ("R4.0.3", "R23-11"):
            defs[r] = ((leaf403, tuple(REAL)), (BASE, tuple(STUB)))
        MODULE._MEMOS.clear()
        monkeypatch.setattr(MODULE, "_release_span_index", lambda: {"SdgOptIn": active})
        monkeypatch.setattr(MODULE, "_xsd_group_has_members", lambda group: True)
        monkeypatch.setattr(MODULE, "_span_canonical_releases", lambda: releases)
        monkeypatch.setattr(MODULE, "_span_checked_releases", lambda: releases)
        monkeypatch.setattr(MODULE, "_release_order", lambda: releases)
        monkeypatch.setattr(MODULE, "_all_release_group_members", lambda: groups)
        monkeypatch.setattr(MODULE, "_all_release_obsolete_tags", lambda: {})
        monkeypatch.setattr(MODULE, "_xsd_schema", lambda release: {"declared": declared.get(release, set())})
        monkeypatch.setattr(MODULE, "_xsd_path", lambda release: Path("x.xsd"))

        def _defs(release, method):
            return defs[CANON_BY_RAW.get(release, release)]

        monkeypatch.setattr(MODULE, "_writer_mro_definitions", _defs)
        monkeypatch.setattr(MODULE, "_effective_writer_definition", lambda release, method: defs[CANON_BY_RAW.get(release, release)][0])
        for check, code in ((MODULE.check_additive, "ADDITIVE"), (MODULE.check_xsd_activation, "ACTIVATION")):
            report = Report()
            check(report, "SdgOptIn", False)
            rows = [(level, msg) for level, c, msg in report.rows if c == code]
            assert len(rows) == 1 and rows[0][0] == "FAIL", rows


class TestLinearChainPaths:
    def test_release_writer_paths_follows_linear_chain(self):
        r22 = MODULE._release_writer_paths("R22-11")
        r26 = MODULE._release_writer_paths("R26-11")
        assert r22[-1].name == "arxml_writer_r22_11.py"
        assert r26[-1].name == "arxml_writer_r26_11.py"
        assert r22[0].name == "abstract_arxml_writer.py"
        assert any(p.name == "arxml_writer.py" for p in r22)
        assert all(a == b for a, b in zip(r22, r26))
        for name in ("arxml_writer_r23_11.py", "arxml_writer_r24_11.py", "arxml_writer_r25_11.py", "arxml_writer_r26_11.py"):
            assert any(p.name == name for p in r26)

    def test_release_method_body_resolves_inherited_body(self):
        body_r22 = MODULE._release_method_body("R22-11", "writeIpv6Rule")
        for release in ("R23-11", "R24-11", "R25-11", "R26-11"):
            assert MODULE._release_method_body(release, "writeIpv6Rule") == body_r22, release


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

    def test_keyed_set_helper_activation_method(self):
        assert MODULE._writer_activation_method("ApplicationCompositeElementInPortInterfaceInstanceRef") == "setApplicationCompositeElementInPortInterfaceInstanceRef"
        assert MODULE._writer_activation_method("IcmpRule") == "writeIcmpRule"

    def test_real_icmp_rule_abs_is_additive_ok(self):
        report = Report()
        MODULE.check_abs(report, "IcmpRule", False)
        rows = [(level, msg) for level, code, msg in report.rows if code == "ABS"]
        assert all(level == "ok" for level, _ in rows)
        assert any("additive opt-in contract stub" in msg for _, msg in rows)
