"""Tests for multi-release (per-member provenance) checklists (Rule 0002)."""

import ast
import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_multi_release", SCRIPT_PATH)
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


def _node(names):
    return ast.Module(
        body=[
            ast.ClassDef(
                name="Foo",
                bases=[],
                keywords=[],
                decorator_list=[],
                body=[
                    ast.FunctionDef(
                        name=n,
                        args=ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]),
                        body=[],
                        decorator_list=[],
                    )
                    for n in names
                ],
            )
        ],
        type_ignores=[],
    )


THREE_RELEASE_BLOCK = [
    "# Foo method parity checklist:",
    "# Spec: R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.14, p.72 (R26-11)",
    "# Spec: R4.0.3/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.5, p.54 (R4.0.3)",
    "# Spec: R2.0.3/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.2, p.41 (R2.0.3 legacy combine member)",
    "# Spec verified: R26-11",
    "# Releases: R2.0 - R26-11",
    "# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)",
    "# [x] __init__       [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  R26-11",
    "# [x] getNewMember   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11",
    "# [x] setNewMember   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11",
    "# [x] getMiddle      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.0.3",
    "# [x] setMiddle      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.0.3",
    "# [x] getLegacy      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R2.0.3",
    "# [x] setLegacy      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R2.0.3",
]
METHODS = [
    "__init__",
    "getNewMember",
    "setNewMember",
    "getMiddle",
    "setMiddle",
    "getLegacy",
    "setLegacy",
]


def _synthetic_corpora(monkeypatch, second_caption="Foo"):
    """Three corpora each with one table captioned Foo (or a custom caption for the R4.0.3 line)."""
    spec_tables = {
        "R26-11": {"AUTOSAR_FO_TPS_GenericStructureTemplate": {"4.14": ["Foo"]}},
        "R4.0.3": {"AUTOSAR_TPS_GenericStructureTemplate": {"4.5": [second_caption]}},
        "R2.0.3": {"AUTOSAR_TPS_GenericStructureTemplate": {"4.2": ["Foo"]}},
    }
    monkeypatch.setattr(MODULE, "_spec_tables", lambda: spec_tables)
    monkeypatch.setattr(MODULE, "_corpora", lambda: tuple(spec_tables))
    monkeypatch.setattr(MODULE, "_release_order", lambda: ("R26-11", "R4.0.3", "R2.0.3"))
    monkeypatch.setattr(MODULE, "_class_table_corpora", lambda cls: [("R26-11", "AUTOSAR_FO_TPS_GenericStructureTemplate", "4.14")])
    monkeypatch.setattr(MODULE, "_model_base_map", lambda: {"Foo": "ARObject", "AUTOSAR": "ARObject"})
    monkeypatch.setattr(MODULE, "_corpus_of", lambda doc, blk, line: line.split("/")[0].removeprefix("# Spec: ").strip() if "/" in line else "R26-11")


def test_three_release_checklist_passes_all_checks(monkeypatch):
    _synthetic_corpora(monkeypatch)
    node = _node(METHODS).body[0]
    for check, args in (
        (MODULE.check_rows, (node, THREE_RELEASE_BLOCK)),
        (MODULE.check_specline, (THREE_RELEASE_BLOCK,)),
        (MODULE.check_citation, (THREE_RELEASE_BLOCK,)),
        (MODULE.check_stamp, (THREE_RELEASE_BLOCK,)),
    ):
        rep = Report()
        if check is MODULE.check_rows:
            check(rep, "Foo", args[0], args[1])
        elif check is MODULE.check_stamp:
            check(rep, args[0])
        else:
            check(rep, "Foo", args[0])
        assert not rep.failed, (check.__name__, rep.rows)


def test_missing_backing_citation_for_older_row_fails(monkeypatch):
    _synthetic_corpora(monkeypatch)
    block = [x for x in THREE_RELEASE_BLOCK if "R4.0.3/AUTOSAR" not in x]
    rep = Report()
    MODULE.check_citation(rep, "Foo", block)
    assert any(lvl == "FAIL" and code == "CITATION" and "R4.0.3" in msg and "no matching `# Spec:`" in msg for lvl, code, msg in rep.rows)


def test_every_spec_line_is_verified_not_only_the_first(monkeypatch):
    _synthetic_corpora(monkeypatch, second_caption="AUTOSAR")
    rep = Report()
    MODULE.check_citation(rep, "Foo", THREE_RELEASE_BLOCK)
    assert any(lvl == "FAIL" and code == "CITATION" and "AUTOSAR" in msg for lvl, code, msg in rep.rows)


@pytest.mark.parametrize("token", ["R26-11", "R4.0.3", "R2.0.3", "4.0.3", "2.0", "R3.2.3"])
def test_release_column_accepts_legacy_and_modern_tokens(token):
    assert MODULE._RELEASE_COLUMN_RE.match(token)


@pytest.mark.parametrize("token", ["framework", "R23", "unknown", "R2.0.3-legacy"])
def test_release_column_rejects_non_release_tokens(token):
    assert not MODULE._RELEASE_COLUMN_RE.match(token)
