"""Tests for the sync-autosar-class audit SCOPE check (Rule 0045) and --strict."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_scope", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def _source(*classes):
    blocks = []
    for name in classes:
        blocks.append("class %s:\n" "    # %s method parity checklist:\n" "    # Spec: doc.pdf, Table 1, p.1 (R23-11)\n" "    def __init__(self):\n" "        pass\n" % (name, name))
    return "\n\n".join(blocks) + "\n"


def test_scope_violations_flags_other_class_added_line():
    old = _source("Alpha", "Beta")
    new = old.replace("# Spec: doc.pdf, Table 1, p.1 (R23-11)", "# Spec: doc.pdf, Table 1, p.1")
    diff = (
        "--- a/src/model.py\n+++ b/src/model.py\n"
        "@@ -3,1 +3,1 @@\n"
        "-    # Spec: doc.pdf, Table 1, p.1 (R23-11)\n"
        "+    # Spec: doc.pdf, Table 1, p.1\n"
        "@@ -9,1 +9,1 @@\n"
        "-    # Spec: doc.pdf, Table 1, p.1 (R23-11)\n"
        "+    # Spec: doc.pdf, Table 1, p.1\n"
    )
    offenders = MODULE._scope_violations("Alpha", diff, old, new)
    assert any("Beta" in item for item in offenders)
    assert not any("Alpha" in item for item in offenders)


def test_scope_violations_accepts_target_class_only_edit():
    old = _source("Alpha", "Beta")
    new = old.replace("class Alpha:\n", "class Alpha:\n    # note\n")
    diff = "--- a/src/model.py\n+++ b/src/model.py\n" "@@ -1,0 +2,1 @@\n" "+    # note\n"
    assert MODULE._scope_violations("Alpha", diff, old, new) == []


def _main(monkeypatch, tmp_path, *args):
    model = tmp_path / "src" / "armodel" / "models" / "sample.py"
    model.parent.mkdir(parents=True)
    model.write_text(_source("Alpha"))
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "resolve_targets", lambda classes, path, all_: [("Alpha", model)])
    monkeypatch.setattr(
        MODULE,
        "audit_one",
        lambda cls, path: _report_with_warnings(),
    )
    return MODULE.main(list(args))


def _report_with_warnings():
    rep = MODULE.Report()
    rep.warn("SPAN", "no `# Releases:` line")
    return rep


@pytest.mark.parametrize("strict, expected_rc", [(False, 0), (True, 1)])
def test_strict_turns_warnings_into_exit_1(monkeypatch, tmp_path, strict, expected_rc):
    args = ["Alpha"] + (["--strict"] if strict else [])
    rc = _main(monkeypatch, tmp_path, *args)
    assert rc == expected_rc


def test_help_documents_strict_and_scope():
    result = subprocess.run([sys.executable, str(SCRIPT_PATH), "--help"], cwd=str(Path(__file__).parents[2]), capture_output=True, text=True)
    assert result.returncode == 0
    assert "--strict" in result.stdout
    assert "SCOPE" in result.stdout
