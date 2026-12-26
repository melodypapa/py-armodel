"""Tests for the sync-autosar-class audit SPAN check (Rule 0042).

The `# Releases:` checklist line records the AUTOSAR releases whose schema
declares the class (group/complexType/element/simpleType); SPAN verifies the
line against the schema-derived span.
"""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_span", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

BLOCK = [
    "# Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.2, p.54",
    "# Spec verified: R23-11",
    "# Releases: R19-03 - LAST",
    "# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)",
]


def _rows(blk_lines, index):
    report = MODULE.Report()
    MODULE.check_span(report, "SwRecordLayoutV", False, blk_lines, index)
    return [(level, msg) for level, code, msg in report.rows if code == "SPAN" and level != "ok"]


class TestCheckSpan:
    def test_matching_span_is_ok(self):
        index = {"SwRecordLayoutV": {"R19-03", "R19-11", "R20-11", "R21-11", "R22-11", "R23-11", "R24-11", "R25-11", "R26-11"}}
        assert _rows(BLOCK, index) == []

    def test_missing_line_warns_backlog(self):
        index = {"SwRecordLayoutV": {"R19-03", "R23-11", "R26-11"}}
        blk = [line for line in BLOCK if not line.startswith("# Releases:")]
        rows = _rows(blk, index)
        assert len(rows) == 1 and rows[0][0] == "WARN"
        assert "Rule 0042" in rows[0][1]

    def test_wrong_span_fails(self):
        index = {"SwRecordLayoutV": {"R19-03", "R23-11", "R26-11"}}
        blk = [line.replace("R19-03 - LAST", "R4.0.3 - LAST") for line in BLOCK]
        rows = _rows(blk, index)
        assert len(rows) == 1 and rows[0][0] == "FAIL"

    def test_run_notation_expands_to_set(self):
        index = {"SwRecordLayoutV": {"R4.0.3", "R4.1.1", "R4.1.2"}}
        blk = ["# Releases: R4.0.3 - R4.1.2", "# Columns: impl / docstring / test / reader / writer / release"]
        rows = _rows(blk, index)
        assert rows == []

    def test_last_keyword_expands_to_newest(self):
        index = {"SwRecordLayoutV": {"R23-11", "R24-11", "R25-11", "R26-11"}}
        blk = ["# Releases: R23-11 - LAST", "# Columns: impl / docstring / test / reader / writer / release"]
        assert _rows(blk, index) == []

    def test_disjoint_runs_are_comma_separated(self):
        legacy = {"R2.0"}
        modern = {"R23-11", "R24-11", "R25-11", "R26-11"}
        index = {"SwRecordLayoutV": legacy | modern}
        blk = ["# Releases: R2.0, R23-11 - LAST", "# Columns: impl / docstring / test / reader / writer / release"]
        assert _rows(blk, index) == []

    def test_range_over_uncheckable_release_is_ok(self):
        # R4.1.0 has no bundled schema; a run claim across it must not warn
        order = MODULE._span_canonical_releases()
        index = {"SwRecordLayoutV": {r for r in order if order.index("R4.0.3") <= order.index(r) <= order.index("R26-11") and r != "R4.1.0"}}
        blk = ["# Releases: R4.0.3 - LAST", "# Columns: impl / docstring / test / reader / writer / release"]
        assert _rows(blk, index) == []

    def test_legacy_double_dot_range_still_parses(self):
        index = {"SwRecordLayoutV": {"R4.0.3", "R4.1.1", "R4.1.2"}}
        blk = ["# Releases: R4.0.3..R4.1.2", "# Columns: impl / docstring / test / reader / writer / release"]
        assert _rows(blk, index) == []

    def test_legacy_unspaced_hyphen_range_still_parses(self):
        index = {"SwRecordLayoutV": {"R4.0.3", "R4.1.1", "R4.1.2"}}
        blk = ["# Releases: R4.0.3-R4.1.2", "# Columns: impl / docstring / test / reader / writer / release"]
        assert _rows(blk, index) == []

    def test_single_release_span(self):
        index = {"SwRecordLayoutV": {"R23-11"}}
        blk = ["# Releases: R23-11", "# Columns: impl / docstring / test / reader / writer / release"]
        assert _rows(blk, index) == []

    def test_standalone_release_without_schema_warns(self, monkeypatch):
        order = list(MODULE._span_canonical_releases())
        monkeypatch.setattr(MODULE, "_span_canonical_releases", lambda: tuple(order[: order.index("R4.1.1")] + ["R4.1.0"] + order[order.index("R4.1.1") :]))
        index = {"SwRecordLayoutV": {"R23-11"}}
        blk = ["# Releases: R23-11, R4.1.0", "# Columns: impl / docstring / test / reader / writer / release"]
        rows = _rows(blk, index)
        assert any(level == "WARN" and "R4.1.0" in msg for level, msg in rows)

    def test_run_claiming_more_than_derived_fails(self):
        index = {"SwRecordLayoutV": {"R2.1.18", "R2.1.20", "R3.2.3", "R23-11", "R26-11"}}
        blk = ["# Releases: R2.1.18 - R3.2.3, R23-11 - LAST", "# Columns: impl / docstring / test / reader / writer / release"]
        rows = _rows(blk, index)
        assert len(rows) == 1 and rows[0][0] == "FAIL"

    def test_empty_derived_span_is_info_handoff(self):
        index = {"SwRecordLayoutV": set()}
        rows = _rows(BLOCK, index)
        assert any(level == "INFO" for level, _ in rows)

    def test_enum_is_ok(self):
        report = MODULE.Report()
        MODULE.check_span(report, "SomeEnum", True, BLOCK, {"SomeEnum": {"R23-11"}})
        assert any(level == "ok" for level, code, _ in report.rows if code == "SPAN")

    def test_real_sw_record_layout_v_missing_line_warns(self):
        index = MODULE._release_span_index()
        blk = [line for line in BLOCK if not line.startswith("# Releases:")]
        rows = _rows(blk, index)
        assert len(rows) == 1 and rows[0][0] == "WARN"

    def test_real_sw_record_layout_v_derived_span_is_plausible(self):
        index = MODULE._release_span_index()
        present = index["SwRecordLayoutV"]
        assert present and "R26-11" in present and "R2.0" not in present

    def test_real_module_configuration_is_legacy_only(self):
        index = MODULE._release_span_index()
        present = index["ModuleConfiguration"]
        order = MODULE._span_canonical_releases()
        assert present and max(present, key=order.index) == "R3.2.3" and "R23-11" not in present
