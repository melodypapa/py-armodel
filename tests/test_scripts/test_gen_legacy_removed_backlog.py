"""Tests for the legacy removed-backlog generator's cross-corpus table discovery."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / "scripts" / "gen_legacy_removed_backlog.py"
SPEC = importlib.util.spec_from_file_location("gen_legacy_removed_backlog", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_documented_tables_finds_adaptive_r22_11_table():
    """Newly added corpora (R22-11 adaptive) must override XSD-only backlog hints."""
    found = MODULE.documented_tables({"ComFindServiceGrant"})

    assert found["ComFindServiceGrant"] == ("R22-11", "AUTOSAR_TPS_ManifestSpecification", "10.80")
