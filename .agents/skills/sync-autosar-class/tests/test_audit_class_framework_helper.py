"""Tests for the Rule 0002 framework helper checklist category and citation suffix fix."""

import ast
import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_framework_helper", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report


@pytest.fixture(autouse=True)
def _private_cache(monkeypatch, tmp_path):
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / "audit_class_cache.json")
    MODULE.reset_caches()
    yield
    MODULE.reset_caches()


class _Collector:
    def __init__(self):
        self.info_lines = []
        self.fail_lines = []
        self.ok_lines = []
        self.warn_lines = []

    def info(self, code, text):
        self.info_lines.append((code, text))

    def fail(self, code, text):
        self.fail_lines.append((code, text))

    def ok(self, code, text):
        self.ok_lines.append((code, text))

    def warn(self, code, text):
        self.warn_lines.append((code, text))


class _Node:
    def __init__(self, names):
        self.body = [ast.FunctionDef(name=n, args=ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]), body=[], decorator_list=[]) for n in names]


FRAMEWORK_BLOCK = [
    "# AbstractAUTOSAR method parity checklist:",
    "# Framework: no own spec table in any corpus and no XSD group; holds the four",
    "# attributes of AUTOSAR (cf. R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443",
    "# — not a defining table for this class).",
    "# Framework verified: no own spec table",
    "# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)",
    "# [x] __init__      [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework",
    "# [x] getAdminData  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11",
    "# [x] setAdminData  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11",
]


def test_framework_helper_block_passes_checks(monkeypatch):
    monkeypatch.setattr(MODULE, "_framework_only_eligible", lambda cls: True)
    monkeypatch.setattr(MODULE, "_framework_only_block", lambda lines: True)
    node = _Node(["__init__", "getAdminData", "setAdminData"])
    for check, args in (
        (MODULE.check_rows, (_Node(["__init__", "getAdminData", "setAdminData"]), FRAMEWORK_BLOCK)),
        (MODULE.check_specline, (FRAMEWORK_BLOCK,)),
        (MODULE.check_citation, (FRAMEWORK_BLOCK,)),
        (MODULE.check_stamp, (FRAMEWORK_BLOCK,)),
    ):
        rep = Report()
        if check is MODULE.check_rows:
            check(rep, "AbstractAUTOSAR", node, FRAMEWORK_BLOCK)
        elif check is MODULE.check_stamp:
            check(rep, FRAMEWORK_BLOCK)
        else:
            check(rep, "AbstractAUTOSAR", args[0])
        assert not rep.failed, (check.__name__, rep.rows)


def test_citation_suffix_cannot_borrow_another_modeled_class_table(monkeypatch, tmp_path):
    docs = tmp_path / "autosar" / "R26-11" / "markdown"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "AUTOSAR_FO_TPS_GenericStructureTemplate.md").write_text("Table E.1: AUTOSAR\n", encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R26-11",))
    monkeypatch.setattr(MODULE, "_release_order", lambda: ("R26-11",))
    monkeypatch.setattr(MODULE, "_model_base_map", lambda: {"AUTOSAR": "ARObject", "ARList": "ARObject"})
    monkeypatch.setattr(MODULE, "_class_table_corpora", lambda cls: [] if cls == "AbstractAUTOSAR" else [("R26-11", "AUTOSAR_FO_TPS_GenericStructureTemplate", "E.1")])

    rep = _Collector()
    MODULE.check_citation(
        rep,
        "AbstractAUTOSAR",
        ["# Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443", "# Spec verified: R26-11"],
    )
    assert rep.fail_lines
    assert "AUTOSAR" in rep.fail_lines[0][1] and "AbstractAUTOSAR" in rep.fail_lines[0][1]


def test_recorded_rename_suffix_citation_still_ok(monkeypatch, tmp_path):
    docs = tmp_path / "autosar" / "R26-11" / "markdown"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "AUTOSAR_FO_TPS_GenericStructureTemplate.md").write_text("Table 9.8: List\n", encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R26-11",))
    monkeypatch.setattr(MODULE, "_release_order", lambda: ("R26-11",))
    monkeypatch.setattr(MODULE, "_model_base_map", lambda: {"AUTOSAR": "ARObject", "ARList": "ARObject"})
    monkeypatch.setattr(MODULE, "_class_table_corpora", lambda cls: [("R26-11", "AUTOSAR_FO_TPS_GenericStructureTemplate", "9.8")])

    rep = _Collector()
    MODULE.check_citation(rep, "ARList", ["# Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.8, p.295"])
    assert not rep.fail_lines
    assert any(code == "CITATION" and "defines ARList" in text for code, text in rep.ok_lines)


def test_framework_token_on_spec_backed_row_fails_rows(monkeypatch):
    monkeypatch.setattr(MODULE, "_framework_only_block", lambda lines: True)
    bad = list(FRAMEWORK_BLOCK)
    bad[7] = "# [x] getAdminData  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  framework"
    rep = Report()
    MODULE.check_rows(rep, "AbstractAUTOSAR", _Node(["__init__", "getAdminData", "setAdminData"]), bad)
    assert any(lvl == "FAIL" and code == "ROWS" and "getAdminData" in msg for lvl, code, msg in rep.rows)


def test_framework_token_on_spec_table_class_fails_rows():
    block = [
        "# Foo method parity checklist:",
        "# Spec: Doc.pdf, Table 1.1, p.1",
        "# Spec verified: R26-11",
        "# [x] __init__  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework",
    ]
    rep = Report()
    MODULE.check_rows(rep, "Foo", _Node(["__init__"]), block)
    assert any(lvl == "FAIL" and code == "ROWS" and "framework" in msg for lvl, code, msg in rep.rows)


def test_framework_marker_cannot_carry_release_token():
    block = list(FRAMEWORK_BLOCK)
    block[4] = "# Framework verified: R26-11"
    rep = Report()
    MODULE.check_stamp(rep, block)
    assert any(lvl == "FAIL" and code == "STAMP" and "release token" in msg for lvl, code, msg in rep.rows)


def test_framework_provenance_rejected_on_class_with_own_table(monkeypatch):
    monkeypatch.setattr(MODULE, "_framework_only_eligible", lambda cls: False)
    rep = Report()
    MODULE.check_specline(rep, "Foo", FRAMEWORK_BLOCK)
    assert any(lvl == "FAIL" and code == "SPECLINE" and "use `# Spec:`" in msg for lvl, code, msg in rep.rows)


def test_framework_helper_with_borrowed_spec_line_fails_citation():
    block = [
        "# AbstractAUTOSAR method parity checklist:",
        "# Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443",
        "# Framework verified: no own spec table",
        "# [x] __init__  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework",
    ]
    rep = _Collector()
    MODULE.check_citation(rep, "AbstractAUTOSAR", block)
    assert rep.fail_lines and "must not cite `# Spec:`" in rep.fail_lines[0][1]
