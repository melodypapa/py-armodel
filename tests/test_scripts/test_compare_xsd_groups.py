"""Tests for the XSD group comparison utility."""

from pathlib import Path

from scripts.compare_xsd_groups import RELEASE_XSDS, group_sequence

REPO_ROOT = Path(__file__).parents[2]


def test_pilot_group_deviations():
    r4_3_1 = group_sequence(REPO_ROOT / RELEASE_XSDS["4.3.1"], "DIAGNOSTIC-EVENT-NEEDS")
    r23_11 = group_sequence(REPO_ROOT / RELEASE_XSDS["R23-11"], "DIAGNOSTIC-EVENT-NEEDS")

    assert "CONSIDER-PTO-STATUS" in r4_3_1
    assert "CONSIDER-PTO-STATUS" not in r23_11
    assert "DTC-KIND" in r4_3_1
    assert "DTC-KIND" not in r23_11
    assert "PRESTORED-FREEZEFRAME-STORED-IN-NVM" in r23_11
    assert "PRESTORED-FREEZEFRAME-STORED-IN-NVM" not in r4_3_1
    assert "USES-MONITOR-DATA" in r23_11
    assert "USES-MONITOR-DATA" not in r4_3_1


def test_unknown_group_returns_empty_sequence():
    assert group_sequence(REPO_ROOT / RELEASE_XSDS["R23-11"], "NO-SUCH-GROUP") == []
