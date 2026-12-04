"""Tests for the XSD group comparison utility."""

from pathlib import Path

from scripts.compare_xsd_groups import RELEASE_XSDS, group_sequence

REPO_ROOT = Path(__file__).parents[2]


def test_pilot_group_deviations():
    r431 = group_sequence(REPO_ROOT / RELEASE_XSDS["4.3.1"], "DIAGNOSTIC-EVENT-NEEDS")
    r2311 = group_sequence(REPO_ROOT / RELEASE_XSDS["R23-11"], "DIAGNOSTIC-EVENT-NEEDS")

    assert "CONSIDER-PTO-STATUS" in r431
    assert "CONSIDER-PTO-STATUS" not in r2311
    assert "DTC-KIND" in r431
    assert "DTC-KIND" not in r2311
    assert "PRESTORED-FREEZEFRAME-STORED-IN-NVM" in r2311
    assert "PRESTORED-FREEZEFRAME-STORED-IN-NVM" not in r431
    assert "USES-MONITOR-DATA" in r2311
    assert "USES-MONITOR-DATA" not in r431


def test_unknown_group_returns_empty_sequence():
    assert group_sequence(REPO_ROOT / RELEASE_XSDS["R23-11"], "NO-SUCH-GROUP") == []
