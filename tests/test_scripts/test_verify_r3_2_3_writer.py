"""Tests for the R3.2.3 writer verification script."""

import subprocess

import pytest

from scripts import verify_r3_2_3_writer as verifier


def test_r323_fixtures_are_found():
    fixtures = verifier.r323_fixtures()
    assert [path.name for path in fixtures] == ["Os_ECUC.arxml"]


def test_verify_xsd_passes_with_expected_legacy_dest_errors():
    ok, messages = verifier.verify_xsd(verifier.r323_fixtures())
    assert ok, "\n".join(messages)
    assert all("xsd_errors=0" in message and "legacy_dest=" in message for message in messages)


def test_main_without_parity(capsys):
    assert verifier.main(["verify_r3_2_3_writer.py", "--no-parity"]) == 0
    assert "XSD validation OK" in capsys.readouterr().out


def test_main_parity_against_main(capsys):
    if subprocess.run(["git", "rev-parse", "--verify", "origin/main"], capture_output=True).returncode:
        pytest.skip("origin/main ref is unavailable")
    assert verifier.main(["verify_r3_2_3_writer.py", "--against", "origin/main"]) == 0
    assert "byte parity OK against origin/main" in capsys.readouterr().out


def test_main_skips_parity_when_baseline_is_unavailable(monkeypatch, capsys):
    monkeypatch.setattr(verifier, "baseline_digests", lambda _: None)
    assert verifier.main(["verify_r3_2_3_writer.py", "--against", "missing-ref"]) == 0
    assert "byte parity SKIPPED" in capsys.readouterr().out


def test_main_reports_parity_mismatch(monkeypatch, capsys):
    monkeypatch.setattr(verifier, "current_digests", lambda _: {"a.arxml": "current"})
    monkeypatch.setattr(verifier, "baseline_digests", lambda _: {"a.arxml": "baseline"})
    assert verifier.main(["verify_r3_2_3_writer.py", "--against", "origin/main"]) == 1
    assert "byte parity FAILED" in capsys.readouterr().out
