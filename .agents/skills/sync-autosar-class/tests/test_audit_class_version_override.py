"""Tests for the sync-autosar-class audit `check_version_override` check (Rule 0030)."""

import importlib.util
from pathlib import Path
from typing import Dict, List, Optional, Set

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_version_override", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_version_override = MODULE.check_version_override


def _run(
    monkeypatch,
    groups: Dict[str, List[str]],
    base_writer: List[str],
    base_reader: Set[str],
    writer_tags: Dict[str, Optional[List[str]]],
    parser_present: Dict[str, bool],
    enum: bool = False,
):
    monkeypatch.setattr(MODULE, "_version_group_sequence", lambda release, _cls: groups.get(release, []))
    monkeypatch.setattr(MODULE, "_base_writer_tags", lambda _cls: base_writer)
    monkeypatch.setattr(MODULE, "_base_reader_tags", lambda _cls: set(base_reader))
    monkeypatch.setattr(MODULE, "_version_writer_tags", lambda release, _cls: writer_tags.get(release))
    monkeypatch.setattr(MODULE, "_version_parser_present", lambda release, _cls: parser_present.get(release, False))
    report = Report()
    check_version_override(report, "Foo", enum)
    return report


def _rows(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "VERSION"]


class TestReaderTagExtraction:
    SOURCE = (
        "class Parser:\n"
        "    def getFoo(self, element):\n"
        '        self.setA(self.getChildElementOptionalRefType(element, "ALPHA"))\n'
        '        self.setB(self.getChildElementOptionalRefType(element, "GAMMA/*"))\n'
        "    def readBar(self, element, obj):\n"
        "        self.readBarChildren(element, obj)\n"
        "    def readBarChildren(self, element, obj):\n"
        '        for x in self.findall(element, "BETA/*"):\n'
        "            pass\n"
    )

    SOURCE_CONSTRUCTOR = (
        "class Parser:\n"
        "    def getBazList(self, element):\n"
        "        out = []\n"
        '        for child in self.findall(element, "BAZ-LIST/*"):\n'
        "            item = Baz()\n"
        '            self.setName(item, self.getChildElementOptionalLiteral(child, "NAME"))\n'
        "            out.append(item)\n"
        "        return out\n"
    )

    def test_get_entry_with_inline_tags(self, monkeypatch):
        monkeypatch.setattr(MODULE, "read", lambda _path: self.SOURCE)
        assert MODULE._base_reader_tags("Foo") == {"ALPHA", "GAMMA"}

    def test_helper_delegation_reads_nested_tags(self, monkeypatch):
        monkeypatch.setattr(MODULE, "read", lambda _path: self.SOURCE)
        assert MODULE._base_reader_tags("Bar") == {"BETA"}

    def test_constructor_site_is_a_reader_entry(self, monkeypatch):
        monkeypatch.setattr(MODULE, "read", lambda _path: self.SOURCE_CONSTRUCTOR)
        assert MODULE._reader_entry_names("Baz") == ["getBazList"]
        assert "NAME" in MODULE._base_reader_tags("Baz")

    def test_reader_entry_name_prefers_read_then_get(self, monkeypatch):
        monkeypatch.setattr(MODULE, "read", lambda _path: self.SOURCE)
        assert MODULE._reader_entry_name("Foo") == "getFoo"
        assert MODULE._reader_entry_name("Bar") == "readBar"


class TestCheckVersionOverride:
    def test_identical_groups_need_no_override(self, monkeypatch):
        report = _run(monkeypatch, {"R4.3.1": ["ALPHA"], "R23-11": ["ALPHA"]}, ["ALPHA"], {"ALPHA"}, {}, {})
        assert not report.failed
        assert any(lvl == "ok" and "identical" in msg for lvl, msg in _rows(report))

    def test_group_absent_from_one_release_is_out_of_scope(self, monkeypatch):
        report = _run(monkeypatch, {"R4.3.1": [], "R23-11": ["ALPHA"]}, ["ALPHA"], {"ALPHA"}, {}, {})
        assert not report.failed
        assert any(lvl == "INFO" and "absent from R4.3.1" in msg for lvl, msg in _rows(report))

    def test_missing_writer_override_fails(self, monkeypatch):
        report = _run(
            monkeypatch,
            {"R4.3.1": ["ALPHA"], "R23-11": ["ALPHA", "BETA"]},
            ["ALPHA", "BETA"],
            {"ALPHA", "BETA"},
            {},
            {},
        )
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "must override writeFoo in the R4.3.1 writer" in message
        assert "BETA" in message

    def test_valid_writer_override_passes(self, monkeypatch):
        report = _run(
            monkeypatch,
            {"R4.3.1": ["ALPHA"], "R23-11": ["ALPHA", "BETA"]},
            ["ALPHA", "BETA"],
            {"ALPHA", "BETA"},
            {"R4.3.1": ["ALPHA"]},
            {},
        )
        assert not report.failed

    def test_writer_override_emitting_invalid_tag_fails(self, monkeypatch):
        report = _run(
            monkeypatch,
            {"R4.3.1": ["ALPHA"], "R23-11": ["ALPHA", "BETA"]},
            ["ALPHA", "BETA"],
            {"ALPHA", "BETA"},
            {"R4.3.1": ["ALPHA", "BETA"]},
            {},
        )
        assert report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "FAIL")
        assert "R4.3.1 writer override emits tag(s) absent" in message
        assert "BETA" in message

    def test_reader_gap_requires_parser_override(self, monkeypatch):
        report = _run(
            monkeypatch,
            {"R4.3.1": ["ALPHA", "GAMMA"], "R23-11": ["ALPHA", "BETA"]},
            ["ALPHA", "GAMMA", "BETA"],
            {"ALPHA"},
            {"R4.3.1": ["ALPHA", "GAMMA"], "R23-11": ["ALPHA", "BETA"]},
            {},
        )
        assert report.failed
        messages = [msg for lvl, msg in _rows(report) if lvl == "FAIL"]
        assert any("must override readFoo in the R4.3.1 parser" in msg and "GAMMA" in msg for msg in messages)

    def test_reader_gap_with_parser_override_passes(self, monkeypatch):
        report = _run(
            monkeypatch,
            {"R4.3.1": ["ALPHA", "GAMMA"], "R23-11": ["ALPHA", "BETA"]},
            ["ALPHA", "GAMMA", "BETA"],
            {"ALPHA"},
            {"R4.3.1": ["ALPHA", "GAMMA"], "R23-11": ["ALPHA", "BETA"]},
            {"R4.3.1": True, "R23-11": True},
        )
        assert not report.failed

    def test_enum_needs_no_version_override(self, monkeypatch):
        report = _run(monkeypatch, {"R4.3.1": ["ALPHA"], "R23-11": ["BETA"]}, [], set(), {}, {}, enum=True)
        assert not report.failed
        assert any(lvl == "INFO" and "enum" in msg for lvl, msg in _rows(report))


class TestReleaseWriterGroups:
    def _run(self, monkeypatch, members, bodies, emitted_by_method, obsolete=None):
        monkeypatch.setattr(MODULE, "_all_release_group_members", lambda: members)
        monkeypatch.setattr(MODULE, "_all_release_obsolete_tags", lambda: obsolete or {})
        monkeypatch.setattr(MODULE, "_release_method_body", lambda release, method: bodies.get((release, method), ()))
        monkeypatch.setattr(MODULE, "_emitted_tags", lambda method, cls, **kwargs: emitted_by_method.get(method, []))
        report = Report()
        MODULE.check_release_writer_groups(report, "Foo", False)
        return [(lvl, code, msg) for lvl, code, msg in report.rows]

    def test_removed_member_emission_fails(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            {"R23-11": {"FOO": (("ALPHA",), ())}, "R26-11": {"FOO": (("ALPHA",), ("BETA",))}},
            {("R23-11", "writeFoo"): ("def writeFoo",), ("R26-11", "writeFoo"): ("def writeFoo",)},
            {"writeFoo": ["ALPHA", "BETA"]},
        )
        assert any(lvl == "FAIL" and "R26-11" in msg and "BETA" in msg and "Rule 0044" in msg for lvl, code, msg in rows if code == "VERSION-ALL")

    def test_obsolete_member_emission_is_not_flagged_as_absent(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            {"R26-11": {"FOO": (("ALPHA",), ())}},
            {("R26-11", "writeFoo"): ("def writeFoo",)},
            {"writeFoo": ["ALPHA", "BETA"]},
            obsolete={"R26-11": {"FOO": ("BETA",)}},
        )
        assert not any(lvl in ("FAIL", "WARN") for lvl, _, _ in rows)
        assert any(lvl == "ok" for lvl, _, _ in rows)

    def test_absent_member_emission_fails(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            {"R23-11": {"FOO": (("ALPHA", "BETA"), ())}, "R26-11": {"FOO": (("ALPHA",), ())}},
            {("R23-11", "writeFoo"): ("def writeFoo",), ("R26-11", "writeFoo"): ("def writeFoo",)},
            {"writeFoo": ["ALPHA", "BETA"]},
        )
        messages = [msg for lvl, code, msg in rows if code == "VERSION-ALL" and lvl == "FAIL"]
        assert any("R26-11" in msg and "BETA" in msg and "Rule 0030.5" in msg for msg in messages)

    def test_all_active_passes(self, monkeypatch):
        rows = self._run(
            monkeypatch,
            {"R23-11": {"FOO": (("ALPHA", "BETA"), ())}, "R26-11": {"FOO": (("ALPHA",), ("BETA",))}},
            {("R23-11", "writeFoo"): ("def writeFoo",), ("R26-11", "writeFoo"): ("def writeFoo",)},
            {"writeFoo": ["ALPHA"]},
        )
        assert any(lvl == "ok" for lvl, _, _ in rows)
        assert not any(lvl in ("FAIL", "WARN") for lvl, _, _ in rows)

    def test_child_object_tags_follows_whole_object_writer(self):
        body = ["    self.writeGeneralParameter(child_element, param)", "    self.writeIdentifiable(child_element, obj)"]
        helper = ["    def writeGeneralParameter(self, parent, param):", '        child = ET.SubElement(parent, "PRM")']
        assert MODULE._child_object_tags(body, "child_element", lambda _name: helper) == ["PRM"]

    def test_emitted_tags_single_direct_tag_skips_unscoped_retry(self, monkeypatch):
        body = [
            "    def setFoo(self, element, key, foo):",
            "        child_element = ET.SubElement(element, key)",
            "        self.writeARObject(child_element, foo)",
            '        wrapper = ET.SubElement(child_element, "WRAPPER")',
            '        conditional = ET.SubElement(wrapper, "CONDITIONAL")',
            '        self.setChildElementOptionalString(conditional, "INNER", foo.getX())',
        ]
        monkeypatch.setattr(MODULE, "_writer_method_body", lambda method: body)
        assert MODULE._emitted_tags("setFoo", "Foo") == ["WRAPPER"]

    def test_group_absent_in_release_is_skipped(self, monkeypatch):
        monkeypatch.setattr(MODULE, "_release_sort_key", lambda name: name)
        rows = self._run(
            monkeypatch,
            {"R2.0": {}, "R4.3.1": {"FOO": (("ALPHA",), ())}},
            {("R4.3.1", "writeFoo"): ("def writeFoo",)},
            {"writeFoo": ["ALPHA"]},
        )
        assert len(rows) == 1
        assert rows[0][0] == "ok"


class TestWriterReleaseDoc:
    def _run(self, monkeypatch, release_map, docs, enum=False):
        monkeypatch.setattr(MODULE, "_writer_method_release_map", lambda: release_map)
        monkeypatch.setattr(MODULE, "_writer_method_docstring", lambda path, method: docs.get((str(path), method)))
        report = Report()
        MODULE.check_writer_release_doc(report, "Foo", enum)
        return [(lvl, code, msg) for lvl, code, msg in report.rows]

    def test_release_docstring_format(self):
        assert MODULE._writer_release_docstring(["2.0", "2.1.18"]) == "\nWriter for AUTOSAR versions:\n  - 2.0, 2.1.18"
        assert MODULE._writer_release_docstring(["R23-11"]) == "\nWriter for AUTOSAR versions:\n  - R23-11"

    def test_matching_release_docstrings_pass(self, monkeypatch):
        release_map = {
            ("base.py", "writeFoo"): ("4.0.3", "4.1.1", "4.1.2", "4.1.3", "4.2.1"),
            ("r4_2_2.py", "writeFoo"): ("4.2.2",),
        }
        docs = {
            ("base.py", "writeFoo"): MODULE._writer_release_docstring(release_map[("base.py", "writeFoo")]),
            ("r4_2_2.py", "writeFoo"): MODULE._writer_release_docstring(release_map[("r4_2_2.py", "writeFoo")]),
        }
        rows = self._run(monkeypatch, release_map, docs)
        assert any(lvl == "ok" and "2" in msg for lvl, code, msg in rows if code == "VERSION-DOC")
        assert not any(lvl == "FAIL" for lvl, _, _ in rows)

    def test_missing_release_docstring_fails(self, monkeypatch):
        release_map = {("base.py", "writeFoo"): ("R23-11",), ("r4_2_2.py", "writeFoo"): ("4.2.2",)}
        docs = {("base.py", "writeFoo"): MODULE._writer_release_docstring(("R23-11",)), ("r4_2_2.py", "writeFoo"): ""}
        rows = self._run(monkeypatch, release_map, docs)
        assert any(lvl == "FAIL" and "r4_2_2.py" in msg for lvl, code, msg in rows if code == "VERSION-DOC")

    def test_wrong_release_docstring_fails(self, monkeypatch):
        release_map = {("r4_2_2.py", "writeFoo"): ("4.2.2",)}
        docs = {("r4_2_2.py", "writeFoo"): "Writer for AUTOSAR R23-11."}
        rows = self._run(monkeypatch, release_map, docs)
        assert any(lvl == "FAIL" and "4.2.2" in msg for lvl, code, msg in rows if code == "VERSION-DOC")

    def test_incomplete_release_list_fails(self, monkeypatch):
        release_map = {("base.py", "writeFoo"): ("2.1.20", "3.2.3")}
        docs = {("base.py", "writeFoo"): "\nWriter for AUTOSAR versions:\n  - 2.x/3.x"}
        rows = self._run(monkeypatch, release_map, docs)
        assert any(lvl == "FAIL" and "3.2.3" in msg for lvl, code, msg in rows if code == "VERSION-DOC")

    def test_range_release_docstring_passes(self, monkeypatch):
        releases = tuple(MODULE._span_checked_releases())
        release_map = {("base.py", "writeFoo"): releases}
        docs = {("base.py", "writeFoo"): "\nWriter for AUTOSAR versions:\n  - R2.0 - LAST"}
        rows = self._run(monkeypatch, release_map, docs)
        assert not any(lvl == "FAIL" for lvl, _, _ in rows)
        assert any(lvl == "ok" for lvl, code, _ in rows if code == "VERSION-DOC")

    def test_partial_range_release_docstring_fails(self, monkeypatch):
        releases = tuple(MODULE._span_checked_releases())
        release_map = {("base.py", "writeFoo"): releases}
        docs = {("base.py", "writeFoo"): "\nWriter for AUTOSAR versions:\n  - R23-11 - LAST"}
        rows = self._run(monkeypatch, release_map, docs)
        assert any(lvl == "FAIL" for lvl, code, _ in rows if code == "VERSION-DOC")

    def test_enum_is_info(self, monkeypatch):
        rows = self._run(monkeypatch, {}, {}, enum=True)
        assert any(lvl == "INFO" and "enum" in msg for lvl, code, msg in rows if code == "VERSION-DOC")

    def test_docstring_extraction_reads_first_statement(self, tmp_path):
        path = tmp_path / "writer.py"
        path.write_text(
            'class W:\n    def writeFoo(self, element, obj):\n        """\n        Writer for AUTOSAR versions:\n          - 4.0.3, 4.2.1\n        """\n        pass\n',
            encoding="utf-8",
        )
        assert MODULE._writer_method_docstring(path, "writeFoo") == "\nWriter for AUTOSAR versions:\n  - 4.0.3, 4.2.1"
        assert MODULE._writer_method_docstring(path, "writeBar") is None
        path.write_text("class W:\n    def writeFoo(self, element, obj):\n        pass\n", encoding="utf-8")
        assert MODULE._writer_method_docstring(path, "writeFoo") == ""

    def test_effective_release_map_is_xsd_gated(self):
        release_map = MODULE._writer_method_release_map()
        assert release_map[("src/armodel/writer/legacy/base_arxml_writer_legacy.py", "writeClientServerToSignalGroupMapping")] == tuple(
            "R2.1.18 R2.1.20 R3.0.1 R3.0.2 R3.0.3 R3.0.4 R3.0.5 R3.0.6 R3.0.7 R3.1.1 R3.1.2 R3.1.3 R3.1.4 R3.1.5 R3.2.1 R3.2.2 R3.2.3".split()
        )
        assert "R2.0" not in release_map[("src/armodel/writer/legacy/base_arxml_writer_legacy.py", "writeClientServerToSignalGroupMapping")]
        fm_releases = release_map[("src/armodel/writer/r4x/arxml_writer_r4_1_1.py", "writeFMFeatureModel")]
        assert "R4.0.3" not in fm_releases
        assert "R23-11" in fm_releases and "R26-11" in fm_releases
        assert release_map[("src/armodel/writer/base/arxml_writer.py", "writeClientServerToSignalGroupMapping")] == tuple("R4.0.3 R4.1.1 R4.1.2 R4.1.3 R4.2.1".split())
        assert release_map[("src/armodel/writer/r4x/arxml_writer_r23_11.py", "writeClientServerToSignalGroupMapping")] == ("R23-11",)


class TestXsdActivation:
    def test_activation_passes_on_xsd_aligned_writer(self):
        report = MODULE.Report()
        MODULE.check_xsd_activation(report, "FMFeatureModel", False)
        assert any(lvl == "ok" and code == "ACTIVATION" for lvl, code, _ in report.rows)
        assert not any(lvl == "FAIL" for lvl, _, _ in report.rows)

    def test_activation_fails_when_inactive_release_emits(self, monkeypatch):
        real = MODULE._effective_writer_definition
        monkeypatch.setattr(
            MODULE,
            "_effective_writer_definition",
            lambda release, method: ("src/armodel/writer/base/arxml_writer.py", ("    child = ET.SubElement(element, 'FM-FEATURE-MODEL')",)) if release in ("2.0", "4.0.3") else real(release, method),
        )
        report = MODULE.Report()
        MODULE.check_xsd_activation(report, "FMFeatureModel", False)
        assert any(lvl == "FAIL" and code == "ACTIVATION" and "2.0" in msg for lvl, code, msg in report.rows)
