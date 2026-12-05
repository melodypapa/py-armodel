"""Tests for the central AUTOSAR release mapping."""

import pytest

from armodel.release import RELEASE_XSD_MAPPINGS, release_from_schema_location, release_index


def test_r4_3_1_precedes_r23_11():
    assert release_index("4.3.1") < release_index("R23-11")


def test_unknown_release_raises():
    with pytest.raises(ValueError):
        release_index("R99-99")


def test_schema_location_maps_back_to_release():
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd") == "4.3.1"
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd") == "R23-11"


def test_unknown_or_missing_schema_location_returns_none():
    assert release_from_schema_location("http://autosar.org/schema/r4.0 UNKNOWN.xsd") is None
    assert release_from_schema_location(None) is None


def test_mapping_matches_known_xsd_names():
    assert RELEASE_XSD_MAPPINGS["4.3.1"] == "AUTOSAR_00044.xsd"
    assert RELEASE_XSD_MAPPINGS["R23-11"] == "AUTOSAR_00052.xsd"
