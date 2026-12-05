"""Tests for the version-specific writer override generator."""

import pytest

from scripts import generate_version_writer_overrides as generator


def _groups():
    return {release: generator.load_group_definitions(path) for release, path in generator.RELEASE_XSDS.items()}


def test_generated_sections_are_up_to_date():
    assert generator.main(["generate_version_writer_overrides.py", "--check"]) == 0


def test_generation_is_deterministic():
    assert generator.build_all() == generator.build_all()


def test_drop_lists_equal_the_xsd_difference():
    groups = _groups()
    overrides = generator.compute_overrides()
    assert overrides["R4.3.1"] or overrides["R23-11"]
    for release, entries in overrides.items():
        for class_name, group, method, drops in entries:
            function = generator._base_functions()[method]
            container, creation_statement = generator._class_element_source(function, group)
            emitted = generator._ast_tags(function, class_name, container, creation_statement)
            expected = sorted(emitted - set(groups[release][group]))
            assert drops == expected, (release, class_name, drops, expected)


@pytest.mark.parametrize("release", ["R4.3.1", "R23-11"])
def test_generated_overrides_do_not_use_shared_filtering(release):
    path = generator.VERSION_WRITERS[release]
    text = path.read_text()
    start = text.index("    " + generator.BEGIN_MARKER)
    end = text.index("    " + generator.END_MARKER)
    section = text[start:end]
    assert "super(" not in section
    assert "_write_dropping" not in section


@pytest.mark.parametrize("release", ["R4.3.1", "R23-11"])
def test_generated_methods_are_complete_and_ordered(release):
    overrides = generator.compute_overrides()[release]
    text = generator.VERSION_WRITERS[release].read_text()
    section = text[text.index("    " + generator.BEGIN_MARKER) :]
    class_names = [class_name for class_name, _group, _method, _drops in overrides if class_name not in generator.MANUAL_OVERRIDES[release]]
    assert class_names == sorted(class_names)
    positions = []
    for class_name, _group, method, _drops in overrides:
        if class_name in generator.MANUAL_OVERRIDES[release]:
            continue
        assert section.count("def %s(" % method) == 1
        positions.append(section.index("def %s(" % method))
    assert positions == sorted(positions)
