"""Tests for the version-specific writer override generator."""

import ast
from pathlib import Path

import pytest

from scripts import generate_version_writer_overrides as generator

REPO_ROOT = Path(__file__).resolve().parents[2]
R23_11_XSD = REPO_ROOT / "src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd"
R4_3_1_XSD = REPO_ROOT / "src/armodel/validation/schemas/R4.3.1/AUTOSAR_00044.xsd"


def _groups():
    return {release: generator.load_group_definitions(path) for release, path in generator.RELEASE_XSDS.items()}


def test_generated_sections_are_up_to_date():
    assert generator.main(["generate_version_writer_overrides.py", "--check"]) == 0


def test_base_functions_cover_the_r4x_base_file():
    import ast

    assert generator.BASE_WRITER_R4X == REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
    base = generator._base_functions()
    assert generator._BASE_FUNCTIONS is not None
    assert "save" in base
    r4x_path = REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
    tree = ast.parse(r4x_path.read_text(encoding="utf-8"))
    r4x_names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert all(name in base for name in r4x_names)


def test_writer_function_falls_back_to_the_release_leaf_real_body():
    base = generator._base_functions()
    assert generator._is_suppression_def(base["writeApplicationErrorMapping"])
    resolved = generator._writer_function("writeApplicationErrorMapping")
    assert resolved is not None and not generator._is_suppression_def(resolved)
    audit = generator._audit_module()
    tags = generator._class_emitted_tags("writeApplicationErrorMapping", "ApplicationErrorMapping", "APPLICATION-ERROR-MAPPING", audit)
    assert "APPLICATION-ERROR" in tags


def test_generation_is_deterministic():
    cached = generator.build_all()
    generator.build_all.cache_clear()
    assert cached == generator.build_all()


def test_inline_helper_evaluates_call_arguments_once():
    helper = ast.parse("def helper(self, parent, value):\n    if value is not None:\n        parent.append(value)\n").body[0]
    call = ast.parse("self.helper(parent, port.get_value())").body[0].value
    body = generator._inline_helper(call, helper)
    function = ast.FunctionDef(
        name="inlined",
        args=ast.arguments(posonlyargs=[], args=[ast.arg(arg="parent"), ast.arg(arg="port")], kwonlyargs=[], kw_defaults=[], defaults=[]),
        body=body,
        decorator_list=[],
    )
    module = ast.fix_missing_locations(ast.Module(body=[function], type_ignores=[]))
    namespace = {}
    exec(compile(module, "<inline-helper-test>", "exec"), namespace)

    class Port:
        def __init__(self):
            self.calls = 0

        def get_value(self):
            self.calls += 1
            return "value"

    port = Port()
    parent = []
    namespace["inlined"](parent, port)

    assert port.calls == 1
    assert parent == ["value"]


def test_drop_lists_equal_the_xsd_difference():
    definitions = {release: generator.load_class_definitions(path) for release, path in generator.RELEASE_XSDS.items()}
    overrides = generator.compute_overrides()
    assert overrides["R4.3.1"] or overrides["R23-11"]
    for release, entries in overrides.items():
        for class_name, group, method, drops in entries:
            function = generator._base_functions()[method]
            container, creation_statement = generator._class_element_source(function, group)
            emitted = generator._ast_tags(function, class_name, container, creation_statement)
            expected = sorted(emitted - set(definitions[release][group]))
            assert drops == expected, (release, class_name, drops, expected)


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
