"""Tests for the release-union audit script."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from scripts import audit_release_union as audit  # noqa: E402


def test_audit_release_reports_all_categories():
    models = {
        "ARPackage": {"members": frozenset({"shortName"}), "enum": False, "literals": frozenset(), "path": "models/ARPackage.py"}
    }
    result = audit.audit_release("R23-11", models)
    assert result["release"] == "R23-11"
    assert result["corpus"] == "corpus"
    assert result["xsd_groups"] > 0
    for key in ("missing_classes", "missing_members", "missing_enums"):
        assert isinstance(result[key], list)


def test_render_contains_release_and_source():
    result = {"release": "3.0.1", "corpus": "XSD-only", "xsd_groups": 10, "missing_classes": [], "missing_members": [], "missing_enums": []}
    text = audit.render([result])
    assert "| 3.0.1 | XSD-only | 10 | 0 | 0 | 0 |" in text
    assert "## 3.0.1 (XSD-only)" in text


def test_main_json(capsys):
    assert audit.main(["--release", "3.0.1", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert len(payload) == 1
    assert payload[0]["release"] == "3.0.1"
