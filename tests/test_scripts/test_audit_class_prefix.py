"""Tests for the sync-autosar-class audit PREFIX check (Rule 0033)."""

import ast
import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_prefix", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_prefix = MODULE.check_prefix
MethodShape = MODULE._MethodShape


def _shapes(*sources):
    index = {}
    for source in sources:
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef):
                continue
            params = tuple(a.arg for a in node.args.args[1:])
            annotations = tuple(MODULE._annotation_text(a.annotation) for a in node.args.args[1:])
            tags = tuple(
                call.args[1].value
                for call in ast.walk(node)
                if isinstance(call, ast.Call)
                and isinstance(call.func, ast.Attribute)
                and call.func.attr == "SubElement"
                and len(call.args) >= 2
                and isinstance(call.args[1], ast.Constant)
                and isinstance(call.args[1].value, str)
            )
            index.setdefault(node.name, []).append(MethodShape("virtual.py", node.lineno, params, tags, annotations))
    return index


def _report(cls, *sources):
    report = Report()
    check_prefix(report, cls, False, _shapes(*sources))
    return report


def _prefix(report):
    return [(level, msg) for level, code, msg in report.rows if code == "PREFIX"]


class TestCheckPrefix:
    def test_set_class_writer_without_key_fails(self):
        report = _report("AdminData", 'def setAdminData(self, element, admin_data):\n    child = ET.SubElement(element, "ADMIN-DATA")\n')
        assert report.failed
        assert any(level == "FAIL" and "rename to writeAdminData" in msg for level, msg in _prefix(report))

    def test_renamed_class_writer_passes(self):
        report = _report("AdminData", 'def writeAdminData(self, element, admin_data):\n    child = ET.SubElement(element, "ADMIN-DATA")\n')
        assert not report.failed
        assert any(level == "ok" and "writeAdminData" in msg for level, msg in _prefix(report))

    def test_fixed_tag_setter_passes(self):
        report = _report("ApplicationArrayElement", 'def writeApplicationArrayElement(self, element, array_element):\n    child = ET.SubElement(element, "ELEMENT")\n')
        assert not report.failed
        assert any(level == "ok" for level, _ in _prefix(report))

    def test_keyed_writer_setter_passes(self):
        report = _report("DoIpEntity", "def setDoIpEntity(self, element, key, entity):\n    pass\n")
        assert not report.failed
        assert any(level == "ok" for level, _ in _prefix(report))

    def test_write_with_key_fails(self):
        report = _report("GenericTp", "def writeGenericTp(self, element, key, tp):\n    pass\n")
        assert report.failed
        assert any(level == "FAIL" and "rename to setGenericTp" in msg for level, msg in _prefix(report))

    def test_read_with_key_fails(self):
        report = _report("TcpTp", "def readTcpTp(self, element, key, tp):\n    pass\n")
        assert report.failed
        assert any(level == "FAIL" and "rename to getTcpTp" in msg for level, msg in _prefix(report))

    def test_get_filling_passed_instance_fails(self):
        report = _report("DoIpEntity", "def getDoIpEntity(self, element, entity):\n    pass\n")
        assert report.failed
        assert any(level == "FAIL" and "rename to readDoIpEntity" in msg for level, msg in _prefix(report))

    def test_self_contained_get_warns_instead_of_failing(self):
        report = _report("Sdg", "def getSdg(self, element):\n    pass\n")
        assert not report.failed
        assert any(level == "WARN" and "prefer readSdg" in msg for level, msg in _prefix(report))

    def test_model_object_key_is_not_a_tag_key(self):
        report = _report("CryptoServiceKey", "def readCryptoServiceKey(self, element, key: CryptoServiceKey):\n    pass\n")
        assert not report.failed
        assert not any(level == "FAIL" for level, _ in _prefix(report))

    def test_tag_name_dispatcher_is_not_a_violation(self):
        report = _report("ValueSpecification", "def getValueSpecification(self, element, tag_name: str):\n    pass\n")
        assert not report.failed
        assert not any(level == "FAIL" for level, _ in _prefix(report))

    def test_enum_has_no_reader_writer_helper(self):
        report = Report()
        check_prefix(report, "SomeEnum", True, {})
        assert not report.failed
        assert any(level == "ok" for level, _ in _prefix(report))

    def test_commit_renames_are_present_in_the_real_tree(self):
        shapes = MODULE._method_shapes()
        assert "writeAdminData" in shapes
        assert "writeStructuredReq" in shapes
        assert "setAdminData" not in shapes
        assert "setStructuredReq" not in shapes
