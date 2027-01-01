"""Tests for spec_table.py — the Phase 0 helper that prints a class's spec rows.

Phase 0 needs each closure class's `Package`, `Base` and `Attribute` rows, and the member
types come from the Attribute rows' Type column. The corpus renders those tables as very
wide, page-split markdown, which an agent cannot reliably grep; evals showed agents giving
up on the closure. The helper reuses the audit's table attribution and prints the rows.
"""

import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "spec_table.py"
SPEC = importlib.util.spec_from_file_location("spec_table_under_test", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
AUDIT = MODULE.AUDIT

NEW_DOC = """\
| Class | BarNeeds |
|---|---|
| Package | M2::AUTOSARTemplates::CommonStructure::ServiceNeeds |
| Note | Decoy class in the same document. |
| Base | ARObject , ServiceNeeds |
| Attribute | Type | Mult. | Kind | Note |
| barValue | PositiveInteger | 0..1 | attr | Must not leak into FooNeeds. |

Table 13.47: BarNeeds

| Class | FooNeeds |
|---|---|
| Package | M2::AUTOSARTemplates::CommonStructure::ServiceNeeds |
| Note | Specifies the needs of foo. |
| Base | ARObject , Diagnostic CapabilityElement , Identifiable , Service Needs |
| Attribute | Type | Mult. | Kind | Note |
| eventNeeds | Diagnostic EventNeeds | 0..1 | ref | The event. |
| unitAndScalingId | PositiveInteger | 0..1 | attr | The unit. |
| dataElement | DiagnosticData Element | * | aggr | The data. |

Table 13.48: FooNeeds

| Class | FooFormula |
|---|---|
| Package | M2::AUTOSARTemplates::GenericStructure::VariantHandling |
| Base | ARObject |
| Attribute | Type | Mult. | Kind | Note |
| - | - | - | - | - |

Table 7.5: <<atpMixedString>> FooFormula
"""

OLD_DOC = """\
| Class | FooNeeds |
|---|---|
| Package | M2::AUTOSARTemplates::CommonStructure::ServiceNeeds |
| Base | ARObject , DiagnosticCapabilityElement |
| Attribute | Type | Mult. | Kind | Note |
| eventNeeds | DiagnosticEventNeeds | 0..1 | ref | The event. |

Table 7.91: FooNeeds
"""


@pytest.fixture()
def corpus(tmp_path, monkeypatch):
    for rel, text in (("R23-11/markdown/AUTOSAR_CP_TPS_SoftwareComponentTemplate.md", NEW_DOC), ("R4.3.1/markdown/AUTOSAR_TPS_SoftwareComponentTemplate.md", OLD_DOC)):
        path = tmp_path / "autosar" / rel
        path.parent.mkdir(parents=True)
        path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(AUDIT, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(AUDIT, "AUDIT_CACHE_FILE", tmp_path / ".cache" / "audit_class_cache.json")
    monkeypatch.setattr(AUDIT, "_corpora", lambda: ("R23-11", "R4.3.1"))
    AUDIT._corpus_fingerprint.cache_clear()
    AUDIT._source_fingerprint.cache_clear()
    AUDIT._INDEXES.clear()
    yield tmp_path
    AUDIT._INDEXES.clear()


def test_entries_are_listed_newest_corpus_first(corpus):
    entries = MODULE.spec_entries("FooNeeds")
    assert [(e["release"], e["document"], e["table"]) for e in entries] == [
        ("R23-11", "AUTOSAR_CP_TPS_SoftwareComponentTemplate", "13.48"),
        ("R4.3.1", "AUTOSAR_TPS_SoftwareComponentTemplate", "7.91"),
    ]


def test_entry_carries_package_base_and_typed_attributes(corpus):
    newest = MODULE.spec_entries("FooNeeds")[0]
    assert newest["package"] == "M2::AUTOSARTemplates::CommonStructure::ServiceNeeds"
    assert newest["base"] == ["ARObject", "DiagnosticCapabilityElement", "Identifiable", "ServiceNeeds"]
    assert newest["attributes"] == [
        {"name": "eventNeeds", "type": "DiagnosticEventNeeds", "mult": "0..1", "kind": "ref"},
        {"name": "unitAndScalingId", "type": "PositiveInteger", "mult": "0..1", "kind": "attr"},
        {"name": "dataElement", "type": "DiagnosticDataElement", "mult": "*", "kind": "aggr"},
    ]


def test_neighbouring_tables_do_not_leak(corpus):
    names = [a["name"] for e in MODULE.spec_entries("FooNeeds") for a in e["attributes"]]
    assert "barValue" not in names


def test_stereotype_prefixed_caption_matches(corpus):
    entries = MODULE.spec_entries("FooFormula")
    assert [(e["release"], e["table"]) for e in entries] == [("R23-11", "7.5")]
    assert entries[0]["attributes"] == []


def test_unknown_class_has_no_entries(corpus):
    assert MODULE.spec_entries("NoSuchClass") == []


def test_cli_text_output(corpus, capsys):
    assert MODULE.main(["FooNeeds"]) == 0
    out = capsys.readouterr().out
    assert "R23-11  AUTOSAR_CP_TPS_SoftwareComponentTemplate  Table 13.48" in out
    assert "Base: ARObject, DiagnosticCapabilityElement, Identifiable, ServiceNeeds" in out
    assert "eventNeeds | DiagnosticEventNeeds | 0..1 | ref" in out


def test_cli_shows_only_the_newest_release_by_default(corpus, capsys):
    assert MODULE.main(["FooNeeds"]) == 0
    out = capsys.readouterr().out
    assert "Table 7.91" not in out
    assert "also in: R4.3.1 (--all to show)" in out


def test_cli_all_shows_every_release(corpus, capsys):
    assert MODULE.main(["FooNeeds", "--all"]) == 0
    out = capsys.readouterr().out
    assert "Table 13.48" in out and "Table 7.91" in out
    assert "also in" not in out


def test_cli_json_output(corpus, capsys):
    assert MODULE.main(["FooNeeds", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["FooNeeds"][0]["table"] == "13.48"


def test_cli_missing_class_exits_nonzero(corpus, capsys):
    assert MODULE.main(["NoSuchClass"]) == 1
    assert "no spec table" in capsys.readouterr().err


def test_existing_attr_row_shape_is_unchanged(corpus):
    rows = AUDIT._spec_attr_rows_in("R23-11", "AUTOSAR_CP_TPS_SoftwareComponentTemplate")
    assert rows["13.48"][0] == ("eventNeeds", "0..1", "ref")
