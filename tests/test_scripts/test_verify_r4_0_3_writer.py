"""Tests for the R4.0.3 writer verification script."""

import subprocess

import pytest

from scripts import verify_r4_0_3_writer as verifier


def test_r403_fixtures_are_found():
    fixtures = verifier.r403_fixtures()
    assert fixtures
    assert all(path.name.endswith(".arxml") for path in fixtures)


def test_verify_xsd_passes():
    ok, messages = verifier.verify_xsd(verifier.r403_fixtures())
    assert ok, "\n".join(messages)
    assert all("xsd_errors=0" in message for message in messages)


def test_main_without_parity(monkeypatch, capsys):
    assert verifier.main(["verify_r4_0_3_writer.py", "--no-parity"]) == 0
    assert "XSD validation OK" in capsys.readouterr().out


def test_main_parity_against_main(monkeypatch, capsys):
    if subprocess.run(["git", "rev-parse", "--verify", "origin/main"], capture_output=True).returncode:
        pytest.skip("origin/main ref is unavailable")
    assert verifier.main(["verify_r4_0_3_writer.py", "--against", "origin/main"]) == 0
    assert "byte parity OK against origin/main" in capsys.readouterr().out


def test_main_skips_parity_when_baseline_is_unavailable(monkeypatch, capsys):
    monkeypatch.setattr(verifier, "baseline_digests", lambda _: None)
    assert verifier.main(["verify_r4_0_3_writer.py", "--against", "missing-ref"]) == 0
    assert "byte parity SKIPPED" in capsys.readouterr().out


def test_main_reports_parity_mismatch(monkeypatch, capsys):
    monkeypatch.setattr(verifier, "current_digests", lambda _: {"a.arxml": "current"})
    monkeypatch.setattr(verifier, "baseline_digests", lambda _: {"a.arxml": "baseline"})
    assert verifier.main(["verify_r4_0_3_writer.py", "--against", "origin/main"]) == 1
    assert "byte parity FAILED" in capsys.readouterr().out
