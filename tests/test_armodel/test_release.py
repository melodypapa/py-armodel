"""Tests for the central AUTOSAR release mapping."""

import pytest

from armodel.release import AUTOSARRelease


def test_r4_3_1_precedes_r23_11():
    assert AUTOSARRelease.release_index("4.3.1") < AUTOSARRelease.release_index("R23-11")


def test_unknown_release_raises():
    with pytest.raises(ValueError):
        AUTOSARRelease.release_index("R99-99")


def test_schema_location_maps_back_to_release():
    assert AUTOSARRelease.release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd") == "4.3.1"
    assert AUTOSARRelease.release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd") == "R23-11"


def test_unknown_or_missing_schema_location_returns_none():
    assert AUTOSARRelease.release_from_schema_location("http://autosar.org/schema/r4.0 UNKNOWN.xsd") is None
    assert AUTOSARRelease.release_from_schema_location(None) is None


@pytest.mark.parametrize(
    "location",
    [
        "http://autosar.org/schema/r4.0 ./schemas/AUTOSAR_00052.xsd",
        "http://autosar.org/schema/r4.0 https://example.org/xsd/AUTOSAR_00052.xsd",
        "http://autosar.org/schema/r4.0 C:\\schemas\\AUTOSAR_00052.xsd",
    ],
)
def test_schema_location_with_path_prefix_maps_to_release(location):
    assert AUTOSARRelease.release_from_schema_location(location) == "R23-11"


def test_mapping_matches_known_xsd_names():
    assert AUTOSARRelease.RELEASE_XSD_MAPPINGS["4.3.1"] == "AUTOSAR_00044.xsd"
    assert AUTOSARRelease.RELEASE_XSD_MAPPINGS["R23-11"] == "AUTOSAR_00052.xsd"
