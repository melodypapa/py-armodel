"""Tests for the central AUTOSAR release mapping."""

import pytest

from armodel.release import (
    R4_NAMESPACE,
    RELEASE_NAMESPACES,
    RELEASE_SCHEMA_VARIANTS,
    RELEASE_XSD_MAPPINGS,
    release_from_schema_location,
    release_index,
    releases_for_namespace,
    schema_location_for_release,
)


def test_releases_are_in_chronological_order():
    assert release_index("3.0.1") < release_index("3.2.3") < release_index("4.3.1") < release_index("R23-11") < release_index("R26-11")


def test_unknown_release_raises():
    with pytest.raises(ValueError):
        release_index("R99-99")


def test_only_releases_with_a_bundled_xsd_are_registered():
    assert "4.1.0" not in RELEASE_XSD_MAPPINGS
    assert "3.1" not in RELEASE_XSD_MAPPINGS
    assert "2.1.20" not in RELEASE_XSD_MAPPINGS


def test_only_the_r3_lineage_declares_its_own_namespace():
    assert set(RELEASE_NAMESPACES) == {release for release in RELEASE_XSD_MAPPINGS if release.startswith("3")}


def test_schema_location_maps_back_to_release():
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd") == "4.3.1"
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd") == "R23-11"


def test_unknown_or_missing_schema_location_returns_none():
    assert release_from_schema_location("http://autosar.org/schema/r4.0 UNKNOWN.xsd") is None
    assert release_from_schema_location(None) is None


def test_mapping_matches_known_xsd_names():
    assert RELEASE_XSD_MAPPINGS["4.3.1"] == "AUTOSAR_00044.xsd"
    assert RELEASE_XSD_MAPPINGS["R23-11"] == "AUTOSAR_00052.xsd"
    assert RELEASE_XSD_MAPPINGS["R25-11"] == "AUTOSAR_00054.xsd"
    assert RELEASE_XSD_MAPPINGS["4.3.0"] == "AUTOSAR_00043.xsd"


def test_schema_location_uses_the_release_namespace():
    assert schema_location_for_release("3.2.3") == "http://autosar.org/3.2.3 AUTOSAR.xsd"
    assert schema_location_for_release("3.0.1") == "http://autosar.org/3.0.0 AUTOSAR.xsd"
    assert schema_location_for_release("3.1.1") == "http://autosar.org/3.1.0 autosar.xsd"
    assert schema_location_for_release("R23-11") == "%s AUTOSAR_00052.xsd" % R4_NAMESPACE


def test_unknown_release_schema_location_raises():
    with pytest.raises(ValueError):
        schema_location_for_release("4.1.0")


def test_shared_basename_resolves_through_the_namespace():
    assert release_from_schema_location("http://autosar.org/3.1.1 autosar.xsd") == "3.1.2"
    assert release_from_schema_location("http://autosar.org/3.2.3 AUTOSAR.xsd") == "3.2.3"


def test_ambiguous_basename_without_namespace_falls_back_to_the_latest_release():
    assert release_from_schema_location("AUTOSAR.xsd") == "3.2.3"
    assert release_from_schema_location("autosar.xsd") == "3.2.3"


def test_unknown_namespace_is_never_guessed_from_an_ambiguous_basename():
    assert release_from_schema_location("http://autosar.org autosar.xsd") is None
    assert release_from_schema_location("http://example.org/wrong AUTOSAR.xsd") is None
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR.xsd") == "3.2.3"


def test_variant_schema_names_and_paths_resolve_to_their_release():
    assert release_from_schema_location("%s AUTOSAR_00054_COMPACT.xsd" % R4_NAMESPACE) == "R25-11"
    assert release_from_schema_location("%s autosar_00043.xsd" % R4_NAMESPACE) == "4.3.0"
    assert release_from_schema_location("https://example.org/schemas/path/AUTOSAR_00052.xsd") == "R23-11"


def test_every_variant_names_a_registered_release():
    assert set(RELEASE_SCHEMA_VARIANTS.values()) <= set(RELEASE_XSD_MAPPINGS)


def test_releases_for_namespace():
    assert releases_for_namespace("http://autosar.org/3.0.0") == ("3.0.1", "3.0.2")
    assert releases_for_namespace("http://autosar.org/3.1.5") == ("3.1.5",)
    assert len(releases_for_namespace(R4_NAMESPACE)) > 1
    assert releases_for_namespace("http://autosar.org") == ()
    assert releases_for_namespace(None) == ()
