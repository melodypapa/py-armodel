"""Tests for the sync-autosar-class audit PAIRING check (Rule 0034)."""

import ast
import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_pairing", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_pairing = MODULE.check_pairing
MethodShape = MODULE._MethodShape


def _shapes(*sources):
    index = {}
    for source in sources:
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef):
                continue
            params = tuple(a.arg for a in node.args.args[1:])
            index.setdefault(node.name, []).append(MethodShape("virtual.py", node.lineno, params, (), ()))
    return index


def _report(cls, *sources):
    report = Report()
    check_pairing(report, cls, False, _shapes(*sources))
    return report


def _pairing(report):
    return [(level, msg) for level, code, msg in report.rows if code == "PAIRING"]


class TestCheckPairing:
    def test_read_paired_with_set_fails(self):
        report = _report("Std", "def readStd(self, element, std):\n    pass\n", "def setStd(self, element, key, std):\n    pass\n")
        assert report.failed
        assert any(level == "FAIL" and "rename setStd → writeStd" in msg for level, msg in _pairing(report))

    def test_get_paired_with_write_fails(self):
        report = _report("Sdg", "def getSdg(self, element):\n    pass\n", "def writeSdg(self, element, sdg):\n    pass\n")
        assert report.failed
        assert any(level == "FAIL" and "rename writeSdg → setSdg" in msg for level, msg in _pairing(report))

    def test_tag_dispatcher_is_outside_the_keyed_family(self):
        report = _report(
            "ValueSpecification",
            "def getValueSpecification(self, element, tag_name):\n    pass\n",
            "def readValueSpecification(self, element, value_spec):\n    pass\n",
            "def writeValueSpecification(self, element, value_spec):\n    pass\n",
        )
        assert not report.failed
        assert any(level == "ok" and "readValueSpecification ↔ writeValueSpecification" in msg for level, msg in _pairing(report))

    def test_read_write_pair_is_ok(self):
        report = _report("Std", "def readStd(self, element, std):\n    pass\n", "def writeStd(self, element, std):\n    pass\n")
        assert not report.failed
        assert any(level == "ok" and "readStd ↔ writeStd" in msg for level, msg in _pairing(report))

    def test_get_set_pair_is_ok(self):
        report = _report("Br", "def getBr(self, element, key):\n    pass\n", "def setBr(self, element, key, br):\n    pass\n")
        assert not report.failed
        assert any(level == "ok" and "getBr ↔ setBr" in msg for level, msg in _pairing(report))

    def test_stray_double_helper_fails(self):
        report = _report("Area", "def readArea(self, element, area):\n    pass\n", "def writeArea(self, element, area):\n    pass\n", "def setArea(self, element, area):\n    pass\n")
        assert report.failed
        assert any(level == "FAIL" and "delete or merge the stray" in msg for level, msg in _pairing(report))

    def test_one_sided_helper_is_legitimate(self):
        report = _report("Sd", "def readSds(self, element, sd):\n    pass\n")
        assert not report.failed
        assert any(level == "ok" and "no cross-family pair" in msg for level, msg in _pairing(report))

    def test_enum_has_no_reader_writer_helper(self):
        report = Report()
        check_pairing(report, "SomeEnum", True, {})
        assert not report.failed
        assert any(level == "ok" for level, _ in _pairing(report))

    def test_cluster_pairs_are_clean_in_the_real_tree(self):
        shapes = MODULE._method_shapes()
        for name in ("writeStd", "writeXdoc", "writeXfile", "writeXrefTarget", "writeEmphasisText", "writeIndexEntry", "writeTt"):
            assert name in shapes, name
        for name in ("setStd", "setXdoc", "setXfile", "setXrefTarget", "setEmphasisText", "setIndexEntry", "setTt"):
            assert name not in shapes, name
        for cls in ("Std", "Xdoc", "Xfile", "XrefTarget", "EmphasisText", "IndexEntry", "Tt"):
            report = Report()
            check_pairing(report, cls, False, shapes)
            assert not any(level == "WARN" for level, _ in _pairing(report)), cls

    def test_backlog_suffix_is_clean_in_the_real_tree(self):
        report = Report()
        check_pairing(report, "Sdg", False, MODULE._method_shapes())
        assert not report.failed
        assert any(level == "ok" and "readSdg ↔ writeSdg" in msg for level, msg in _pairing(report))
