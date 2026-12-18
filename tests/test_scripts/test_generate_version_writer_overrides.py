"""Tests for the version-specific writer override generator."""

from pathlib import Path

import pytest

from scripts import generate_version_writer_overrides as generator

REPO_ROOT = Path(__file__).resolve().parents[2]
R23_11_XSD = REPO_ROOT / "src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd"
R4_3_1_XSD = REPO_ROOT / "src/armodel/validation/schemas/R4.3.1/AUTOSAR_00044.xsd"


def _representatives():
    overrides = generator.compute_overrides()
    return sorted(set(generator._release_representatives(overrides).values()))


def _groups(release):
    return generator.load_group_definitions(generator.RELEASE_XSDS[release])


def test_generated_sections_are_up_to_date():
    assert generator.main(["generate_version_writer_overrides.py", "--check"]) == 0


def test_generation_is_deterministic():
    assert generator.build_all() == generator.build_all()


def test_all_registered_releases_have_a_writer_mapping():
    overrides = generator.compute_overrides()
    representatives = generator._release_representatives(overrides)
    assert set(representatives) == set(generator.RELEASES)


def test_drop_lists_equal_the_xsd_difference():
    overrides = generator.compute_overrides()
    for release, entries in overrides.items():
        groups = _groups(release)
        for class_name, group, method, drops in entries:
            if not group:
                continue  # class absent from this release: every tag is dropped
            function = generator._base_functions()[method]
            container, creation_statement = generator._class_element_source(function, group)
            emitted = generator._ast_tags(function, class_name, container, creation_statement)
            assert drops == sorted((emitted - set(groups[group])) - generator.NEVER_DROP_TAGS), (release, class_name, drops)


def test_group_definitions_follow_choice_and_group_references():
    r23_11 = generator.load_group_definitions(R23_11_XSD)
    r4_3_1 = generator.load_group_definitions(R4_3_1_XSD)
    assert "COMPU-CONST" in r23_11["COMPU-SCALE"]
    assert "COMPU-RATIONAL-COEFFS" in r23_11["COMPU-SCALE"]
    assert "COMPU-CONST" in r4_3_1["COMPU-SCALE"]
    assert "SDX-REF" in r23_11["SDG"]
    assert "SDXF" in r23_11["SDG"]


def test_group_definitions_drop_removed_members():
    r23_11 = generator.load_group_definitions(R23_11_XSD)
    r4_3_1 = generator.load_group_definitions(R4_3_1_XSD)
    assert "UDS-DTC-NUMBER" not in r23_11["DIAGNOSTIC-EVENT-NEEDS"]
    assert "UDS-DTC-NUMBER" in r4_3_1["DIAGNOSTIC-EVENT-NEEDS"]
    assert "TRACEABLE-TABLE" in r23_11["TOPIC-CONTENT"]
    assert "TRACEABLE-TABLE" not in r4_3_1["TOPIC-CONTENT"]


def test_group_definitions_follow_element_references(tmp_path):
    xsd = tmp_path / "mini.xsd"
    xsd.write_text(
        '<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">'
        '<xs:element name="GLOBAL-MEMBER" type="xs:string"/>'
        '<xs:group name="PARENT"><xs:sequence>'
        '<xs:element name="OWN-MEMBER" type="xs:string"/>'
        '<xs:element ref="GLOBAL-MEMBER"/>'
        "</xs:sequence></xs:group></xs:schema>",
        encoding="utf-8",
    )
    assert generator.load_group_definitions(xsd)["PARENT"] == ["OWN-MEMBER", "GLOBAL-MEMBER"]


@pytest.mark.parametrize("release", _representatives())
def test_generated_overrides_do_not_use_shared_filtering(release):
    path = generator.release_module_path(release)
    text = path.read_text()
    start = text.index("    " + generator.BEGIN_MARKER)
    end = text.index("    " + generator.END_MARKER)
    section = text[start:end]
    assert "super(" not in section
    assert "_write_dropping" not in section
    assert "@abstractmethod" not in section


@pytest.mark.parametrize("release", _representatives())
def test_generated_writers_are_concrete(release):
    import importlib

    module = importlib.import_module("armodel.writer." + generator.release_module_name(release))
    cls = getattr(module, generator.release_class_name(release))
    assert not getattr(cls, "__abstractmethods__", frozenset())
    assert cls(options={"validate": False}) is not None
