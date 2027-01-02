"""Tests for the audit's single cache registry.

Every former `@lru_cache` site goes through `_cached` (global indexes, persisted
when they name a domain) or `_cached_arg` (argument-keyed, in-process). These
tests pin the tiers' contracts and the whole-file indexes that replaced the
per-call parsers.
"""

import ast
import importlib.util
import os
import re
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_registry", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

XSD_R23_11 = (
    '<xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema">\n'
    '<xsd:group name="AR-OBJECT"/>\n'
    '<xsd:complexType name="SW-RECORD-LAYOUT-V"><xsd:sequence>\n'
    '<xsd:group ref="AR:AR-OBJECT"/><xsd:group ref="AR:SW-RECORD-LAYOUT-V"/>\n'
    "</xsd:sequence></xsd:complexType>\n"
    '<xsd:group name="SW-RECORD-LAYOUT-V"><xsd:sequence>\n'
    '<xsd:element name="SHORT-LABEL" type="xsd:string"/>\n'
    '<xsd:element name="CATEGORY" type="xsd:string"><xsd:annotation>\n'  # line 8
    '<xsd:appinfo>atp.Status="removed"</xsd:appinfo>\n'
    '<xsd:appinfo>mmt.qualifiedName="SwRecordLayoutV.category"</xsd:appinfo>\n'
    "</xsd:annotation></xsd:element>\n"
    "</xsd:sequence></xsd:group>\n"
    '<xsd:element name="ECUC-CONTAINER-VALUE" type="xsd:string"/>\n'
    "</xsd:schema>\n"
)
XSD_R4_3_1 = XSD_R23_11.replace('<xsd:appinfo>atp.Status="removed"</xsd:appinfo>\n', "")
WRITER_SOURCE = (
    "class W:\n"
    "    def writeFoo(self, element, obj):\n"
    "        if obj:\n"
    "            self.setChild(element, 'A')\n"
    "\n"
    "    @abstractmethod\n"
    "    def writeBar(self, element, obj):\n"
    "        '''\n"
    "        Writer for AUTOSAR versions:\n"
    "          - R23-11\n"
    "        '''\n"
    "        pass\n"
    "\n"
    "    def writeFoo(self, element, obj):  # a later duplicate loses\n"
    "        pass\n"
    "\n"
    "    def nested(self, element):\n"
    "        def helper(inner):\n"
    "            return inner\n"
    "        return helper(element)\n"
)
ACTIVE_R23_11 = (
    "SHORT-LABEL",
    "DESC",
    "BASE-TYPE-REF",
    "SW-RECORD-LAYOUT-V-AXIS",
    "SW-RECORD-LAYOUT-V-PROP",
    "SW-RECORD-LAYOUT-V-INDEX",
    "SW-GENERIC-AXIS-PARAM-TYPE-REF",
    "SW-RECORD-LAYOUT-V-FIX-VALUE",
)
ACTIVE_R4_3_1 = (
    "SHORT-LABEL",
    "CATEGORY",
    "DESC",
    "BASE-TYPE-REF",
    "SW-RECORD-LAYOUT-V-AXIS",
    "SW-RECORD-LAYOUT-V-PROP",
    "SW-RECORD-LAYOUT-V-INDEX",
    "SW-GENERIC-AXIS-PARAM-TYPE-REF",
    "SW-RECORD-LAYOUT-V-FIX-VALUE",
)


@pytest.fixture()
def sandbox(tmp_path, monkeypatch):
    """An isolated repo root: no corpora, two bundled schemas, its own cache file."""
    for release, xsd in (("R23-11", XSD_R23_11), ("R4.3.1", XSD_R4_3_1)):
        path = tmp_path / "src/armodel/validation/schemas" / release / "AUTOSAR.xsd"
        path.parent.mkdir(parents=True)
        path.write_text(xsd, encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / ".cache/audit_class_cache.json")
    MODULE.reset_caches()
    yield tmp_path
    MODULE.reset_caches()


class TestCachedArg:
    def test_memoizes_by_arguments(self):
        calls = []

        @MODULE._cached_arg("probe_memoizes")
        def add(a, b=0):
            calls.append((a, b))
            return a + b

        assert add(1, 2) == 3
        assert add(1, 2) == 3
        assert add(2) == 2
        assert calls == [(1, 2), (2, 0)]

    def test_cache_clear_and_reset_drop_the_memo(self):
        @MODULE._cached_arg("probe_clear")
        def value():
            return object()

        first = value()
        assert value() is first
        value.cache_clear()
        second = value()
        assert second is not first and value() is second
        MODULE.reset_caches()
        assert value() is not second

    def test_an_exception_is_not_memoized(self):
        @MODULE._cached_arg("probe_raises")
        def boom():
            raise ValueError("boom")

        with pytest.raises(ValueError, match="boom"):
            boom()
        with pytest.raises(ValueError, match="boom"):
            boom()

    def test_the_fingerprints_are_argument_memos_not_indexes(self):
        MODULE.reset_caches()
        MODULE._corpus_fingerprint()
        MODULE._source_fingerprint()
        MODULE._schema_fingerprint()
        assert MODULE._INDEXES == {}
        assert set(MODULE._MEMOS) >= {"corpus_fingerprint", "source_fingerprint", "schema_fingerprint"}


class TestCacheFile:
    def test_the_cache_file_is_parsed_once_per_process(self, sandbox, monkeypatch):
        MODULE._cache_merge("schema", "xsd_index", {"schemas": {}, "releases": {}})
        MODULE.reset_caches()  # forget what this process wrote: the next read comes from disk
        loads = []
        real_loads = MODULE.json.loads
        monkeypatch.setattr(MODULE.json, "loads", lambda text: (loads.append(text), real_loads(text))[1])
        for _ in range(5):
            assert MODULE._cache_read("schema") == {"xsd_index": {"schemas": {}, "releases": {}}}
        assert len(loads) == 1

    def test_an_unknown_domain_is_a_loud_error(self, sandbox):
        with pytest.raises(KeyError):
            MODULE._cache_read("typo")
        with pytest.raises(KeyError):
            MODULE._cache_merge("typo", "kind", {})

    def test_the_schema_domain_tracks_the_xsds_alone(self, sandbox):
        schema_before = MODULE._schema_fingerprint()
        source_before = MODULE._source_fingerprint()
        (sandbox / "src/armodel/models").mkdir()
        (sandbox / "src/armodel/models/probe.py").write_text("x = 1\n", encoding="utf-8")
        MODULE.reset_caches()
        assert MODULE._schema_fingerprint() == schema_before  # a source edit leaves the schema domain valid
        assert MODULE._source_fingerprint() != source_before
        schema = sandbox / "src/armodel/validation/schemas/R23-11/AUTOSAR.xsd"
        stat = schema.stat()
        os.utime(schema, (stat.st_atime, stat.st_mtime + 10))
        source_after = MODULE._source_fingerprint()
        MODULE.reset_caches()
        assert MODULE._schema_fingerprint() != schema_before
        assert MODULE._source_fingerprint() == source_after  # and a schema edit leaves the source domain valid

    def test_a_changed_schema_invalidates_only_the_schema_section(self, sandbox):
        MODULE._cache_merge("schema", "xsd_index", {"releases": {}})
        MODULE._cache_merge("source", "call_graph", {})
        schema = sandbox / "src/armodel/validation/schemas/R23-11/AUTOSAR.xsd"
        stat = schema.stat()
        os.utime(schema, (stat.st_atime, stat.st_mtime + 10))
        MODULE.reset_caches()
        assert MODULE._cache_read("schema") is None
        assert MODULE._cache_read("source") == {"call_graph": {}}


class TestRefreshFlag:
    def test_refresh_deletes_the_cache_file(self, sandbox):
        MODULE.AUDIT_CACHE_FILE.parent.mkdir(parents=True)
        MODULE.AUDIT_CACHE_FILE.write_text("{}", encoding="utf-8")
        assert MODULE.main(["ClassThatDoesNotExistAnywhere", "--refresh"]) == 1
        assert not MODULE.AUDIT_CACHE_FILE.exists()


class TestNodeText:
    def test_matches_get_source_segment(self):
        source = "x = Foo(None,\n      cast(ARObject,\n           None),\n    short_name='')\n"
        lines = source.splitlines(keepends=True)
        segments = [MODULE._node_text(lines, node) for node in ast.walk(ast.parse(source)) if isinstance(node, (ast.expr, ast.stmt))]
        reference = [ast.get_source_segment(source, node) for node in ast.walk(ast.parse(source)) if isinstance(node, (ast.expr, ast.stmt))]
        assert segments == reference


class TestXsdIndexOnSyntheticSchemas:
    def test_one_pass_yields_groups_types_and_declared_names(self, sandbox):
        index = MODULE._xsd_index()
        assert set(index["releases"]) == {"R23-11", "R4.3.1"}
        entry = index["schemas"]["src/armodel/validation/schemas/R23-11/AUTOSAR.xsd"]
        assert entry["groups"] == {
            "AR-OBJECT": {"active": [], "removed": [], "obsolete": [], "order": [], "status": "", "has_element": False, "restrict": {}},
            "SW-RECORD-LAYOUT-V": {"active": ["SHORT-LABEL"], "removed": [["CATEGORY", "category", 8]], "obsolete": [], "order": ["SHORT-LABEL", "CATEGORY"], "status": "", "has_element": True, "restrict": {}},
        }
        assert entry["types"] == {"SW-RECORD-LAYOUT-V": {"refs": ["AR-OBJECT", "SW-RECORD-LAYOUT-V"]}}
        assert entry["declared"] == ["AR-OBJECT", "CATEGORY", "ECUC-CONTAINER-VALUE", "SHORT-LABEL", "SW-RECORD-LAYOUT-V"]

    def test_the_derived_helpers_read_the_index(self, sandbox):
        assert MODULE._version_groups("R23-11") == {"AR-OBJECT": (), "SW-RECORD-LAYOUT-V": ("SHORT-LABEL",)}
        assert MODULE._version_groups("R4.3.1")["SW-RECORD-LAYOUT-V"] == ("SHORT-LABEL", "CATEGORY")
        assert MODULE._version_groups("R19-11") == {}
        assert MODULE._all_release_group_members() == {}  # no release ships a writer module here
        assert MODULE._complexType_group_refs("R23-11", "SwRecordLayoutV") == ["AR-OBJECT", "SW-RECORD-LAYOUT-V"]
        assert MODULE._complexType_group_refs("R23-11", "Referrable") is None
        assert MODULE._removed_group_elements("R23-11", "SwRecordLayoutV") == (("CATEGORY", "category", 8),)
        assert MODULE._removed_group_elements("R4.3.1", "SwRecordLayoutV") == ()
        assert MODULE._group_declares("R23-11", "SwRecordLayoutV", "CATEGORY") == "declares"  # a removed member is still declared
        assert MODULE._group_declares("R23-11", "SwRecordLayoutV", "LONG-NAME") == "lacks"
        assert MODULE._group_declares("R23-11", "NoSuchClass", "CATEGORY") == "unmapped"

    def test_obsolete_and_removed_elements_are_split_from_active(self):
        text = (
            '<xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema">\n'
            '<xsd:group name="FOO"><xsd:sequence>\n'
            '<xsd:element name="ACTIVE" type="xsd:string"/>\n'
            '<xsd:element name="OLD" type="xsd:string"><xsd:annotation>\n'
            '<xsd:appinfo>atp.Status="obsolete"</xsd:appinfo>\n'
            '<xsd:appinfo>mmt.qualifiedName="Foo.old"</xsd:appinfo>\n'
            "</xsd:annotation></xsd:element>\n"
            '<xsd:element name="GONE" type="xsd:string"><xsd:annotation>\n'
            '<xsd:appinfo>atp.Status="removed"</xsd:appinfo>\n'
            '<xsd:appinfo>mmt.qualifiedName="Foo.gone"</xsd:appinfo>\n'
            "</xsd:annotation></xsd:element>\n"
            "</xsd:sequence></xsd:group>\n"
            "</xsd:schema>\n"
        )
        group = MODULE._xsd_index_in(text)["groups"]["FOO"]
        assert group["active"] == ["ACTIVE"]
        assert [(item[0], item[1]) for item in group["obsolete"]] == [("OLD", "old")]
        assert [(item[0], item[1]) for item in group["removed"]] == [("GONE", "gone")]

    def test_the_index_is_persisted_per_schema_file(self, sandbox):
        MODULE._xsd_index()
        assert MODULE._files_section("schema", "xsd_index")
        MODULE.reset_caches()
        assert MODULE._xsd_schema("R23-11")["groups"]["SW-RECORD-LAYOUT-V"]["active"] == ["SHORT-LABEL"]


class TestXsdHelpersFollowTheAuditedClass:
    """`_xsd_text()`, `_xsd_group_removed(cls)` and `_xsd_complex_type_group_refs(cls)` used to memoize without the release, so every class after the first in one process read the first class's schema."""

    @pytest.fixture(autouse=True)
    def restore_release(self):
        MODULE.reset_caches()
        yield
        MODULE._CURRENT_RELEASE = None
        MODULE.reset_caches()

    def test_xsd_text_follows_the_active_release(self):
        MODULE._CURRENT_RELEASE = "R4.3.1"
        first = MODULE._xsd_text()
        MODULE._CURRENT_RELEASE = "R23-11"
        second = MODULE._xsd_text()
        assert first is not second
        assert first == (MODULE._REPO_ROOT / MODULE._xsd_path("R4.3.1")).read_text(encoding="utf-8")
        assert second == (MODULE._REPO_ROOT / MODULE._xsd_path("R23-11")).read_text(encoding="utf-8")

    def test_removed_members_follow_the_active_release(self):
        MODULE._CURRENT_RELEASE = "R23-11"
        removed = MODULE._xsd_group_removed("SwRecordLayoutV")
        assert [(tag, member) for tag, member, _ in removed] == [("CATEGORY", "category")]
        text = MODULE._xsd_text()
        group = text.index('<xsd:group name="SW-RECORD-LAYOUT-V">')
        element_line = text.count("\n", 0, text.index('name="CATEGORY"', group)) + 1
        assert element_line <= removed[0][2] <= element_line + 5  # lxml reports the line the start tag closes on
        MODULE._CURRENT_RELEASE = "R4.3.1"
        assert MODULE._xsd_group_removed("SwRecordLayoutV") == ()


class TestXsdIndexOnTheRealSchemas:
    def test_sw_record_layout_v_across_two_releases(self):
        assert MODULE._version_groups("R23-11")["SW-RECORD-LAYOUT-V"] == ACTIVE_R23_11
        assert MODULE._version_groups("R4.3.1")["SW-RECORD-LAYOUT-V"] == ACTIVE_R4_3_1
        assert MODULE._all_release_group_members()["R23-11"]["SW-RECORD-LAYOUT-V"] == (ACTIVE_R23_11, ("CATEGORY",))
        assert MODULE._all_release_group_members()["R4.3.1"]["SW-RECORD-LAYOUT-V"] == (ACTIVE_R4_3_1, ())
        assert MODULE._complexType_group_refs("R23-11", "SwRecordLayoutV") == ["AR-OBJECT", "SW-RECORD-LAYOUT-V"]

    def test_the_span_index_reads_the_schema_index(self):
        spans = MODULE._release_span_index()
        assert "R26-11" in spans["SwRecordLayoutV"] and "R2.0" not in spans["SwRecordLayoutV"]
        assert max(spans["ModuleConfiguration"], key=MODULE._span_canonical_releases().index) == "R3.2.3"


class TestMethodSpans:
    def test_spans_match_the_linear_search(self):
        lines = WRITER_SOURCE.splitlines()
        spans = MODULE._method_spans_in(lines)
        assert spans["writeFoo"] == (1, 6)  # the first definition wins and runs to the next def's decorator
        assert spans["writeBar"] == (6, 13)
        assert spans["helper"] == (17, 20)  # a nested def gets its own window
        for name, (start, end) in spans.items():
            assert MODULE._method_body_in(lines, name) == lines[start:end]

    def test_a_name_without_a_definition_has_no_body(self):
        assert MODULE._file_method_body(Path("src/armodel/writer/base/arxml_writer.py"), "writeNoSuchMethodAnywhere") == []

    def test_real_writer_modules_agree_with_the_linear_search(self):
        spans = MODULE._method_spans()
        for rel in ("src/armodel/writer/base/arxml_writer.py", "src/armodel/writer/r4x/base_arxml_writer_r4x.py", "src/armodel/writer/r4x/arxml_writer_r23_11.py"):
            lines = MODULE._file_lines(Path(rel))
            names = sorted(spans[rel])
            for name in names[::37] + names[:5]:
                assert MODULE._file_method_body(Path(rel), name) == MODULE._method_body_in(lines, name)

    def test_release_method_body_takes_the_leaf_definition(self):
        assert not any('"CATEGORY"' in line for line in MODULE._release_method_body("R23-11", "writeSwRecordLayoutV"))
        assert any('"CATEGORY"' in line for line in MODULE._release_method_body("R4.3.1", "writeSwRecordLayoutV"))


class TestCallGraph:
    def test_the_index_matches_a_direct_parse(self):
        graph = MODULE._call_graph()
        assert set(graph) == {path.as_posix() for path in (MODULE.PARSER, MODULE.ABSTRACT_PARSER, MODULE.WRITER, MODULE.BASE_WRITER_R4X, MODULE.BASE_WRITER_LEGACY, MODULE.ABSTRACT_WRITER)}
        for rel, calls in graph.items():
            assert MODULE.collect_calls(Path(rel)) == MODULE._calls_in(MODULE.read(MODULE._REPO_ROOT / rel))
        assert MODULE.known_helper_names(MODULE.PARSER, MODULE.ABSTRACT_PARSER) == set(graph[MODULE.PARSER.as_posix()]) | set(graph[MODULE.ABSTRACT_PARSER.as_posix()])

    def test_another_path_is_parsed_on_the_fly(self, tmp_path):
        probe = tmp_path / "probe.py"
        probe.write_text("def readX(element):\n    self.getY(element)\n", encoding="utf-8")
        assert MODULE.collect_calls(probe) == {"readX": {"getY"}}
        assert MODULE.known_helper_names(probe) == {"readX"}
        assert MODULE.collect_calls(tmp_path / "missing.py") == {}


class TestKeyLiterals:
    def test_the_one_pass_index_equals_the_per_method_scan(self):
        source = (
            "def setCaption(self, element, key, value):\n"
            "    self.setChild(element, key, value)\n"
            "\n"
            'x = setCaption(parent, "FIGURE-CAPTION")\n'
            "y = self.setCaption(parent, key='TABLE-CAPTION', value=v)\n"  # single-quoted keys never counted
            'z = makeCaption("lower", "UP-PER")\n'
        )
        keys = MODULE._key_literals_in(source)
        assert keys == {"setCaption": {"FIGURE-CAPTION"}, "setChild": set(), "makeCaption": {"UP-PER"}}
        for method, wanted in keys.items():  # the scan `_key_literals_for` ran per method before
            reference = set()
            for line in source.splitlines():
                if re.search(r"\b%s\(" % re.escape(method), line) and ("def %s" % method) not in line:
                    reference.update(re.findall(r'"([A-Z][A-Z0-9-]*)"', line))
            assert wanted == reference

    def test_real_helpers(self):
        assert MODULE._key_literals_for("setCaption") == {"CAPTION", "TABLE-CAPTION", "FORMULA-CAPTION", "FIGURE-CAPTION"}
        assert MODULE._key_literals_for("writeNoSuchMethodAnywhere") == set()


def _reference_docstrings(text):
    """The per-method extraction `_writer_method_docstring` ran on main, for every function of a module in one parse."""
    out = {}
    for node in ast.walk(ast.parse(text)):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or node.name in out:
            continue
        stmt = node.body[0] if node.body else None
        if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str)):
            out[node.name] = ""
            continue
        lines = text.splitlines()[stmt.lineno - 1 : stmt.end_lineno]
        indent = stmt.col_offset
        first = lines[0].lstrip()
        quote = first[:3]
        if len(lines) == 1:
            out[node.name] = first[3:-3]
            continue
        body = [first[3:]]
        body += [line[indent:] if line.startswith(" " * indent) else line.lstrip() for line in lines[1:-1]]
        last = lines[-1].lstrip()
        body.append(last[:-3] if last.endswith(quote) else last)
        out[node.name] = "\n".join(body).rstrip()
    return out


class TestWriterDocstrings:
    def test_every_function_of_a_module_once(self, tmp_path):
        path = tmp_path / "writer.py"
        path.write_text(
            'class W:\n    def writeA(self, element, obj):\n        """\n        Writer for AUTOSAR versions:\n          - R23-11\n        """\n        pass\n\n    def writeB(self, element, obj):\n        pass\n\n    def writeC(self, element, obj):\n        return None\n',
            encoding="utf-8",
        )
        assert MODULE._docstrings_in(MODULE.read(path)) == {"writeA": "\nWriter for AUTOSAR versions:\n  - R23-11", "writeB": "", "writeC": ""}
        assert MODULE._writer_method_docstring(path, "writeA") == "\nWriter for AUTOSAR versions:\n  - R23-11"
        assert MODULE._writer_method_docstring(path, "writeB") == ""
        assert MODULE._writer_method_docstring(path, "writeMissing") is None
        assert MODULE._writer_method_docstring(tmp_path / "absent.py", "writeA") is None

    def test_the_real_index_matches_the_extraction_it_replaced(self):
        docstrings = MODULE._writer_docstrings()
        assert len(docstrings) == len(list((MODULE._REPO_ROOT / "src/armodel/writer").rglob("*.py")))
        assert MODULE._files_section("source", "writer_docstrings")
        for rel in ("src/armodel/writer/base/arxml_writer.py", "src/armodel/writer/r4x/arxml_writer_r23_11.py", "src/armodel/writer/legacy/base_arxml_writer_legacy.py"):
            assert docstrings[rel] == _reference_docstrings(MODULE.read(MODULE._REPO_ROOT / rel))


class TestSpecAttrRows:
    def test_a_document_is_parsed_on_first_cite_then_persisted(self, sandbox):
        doc = sandbox / "autosar/R23-11/markdown/AUTOSAR_TPS_Probe.md"
        doc.parent.mkdir(parents=True)
        doc.write_text("# Table 4.5: Caption\n\n| Class | Caption | Note |\n| text | String | 0..1 | attr |\n", encoding="utf-8")
        rows = MODULE._spec_attr_rows_for_doc("R23-11", "AUTOSAR_TPS_Probe")
        assert rows == {"4.5": [("text", "0..1", "attr")]}
        assert "spec_attr_rows" in MODULE._cache_read("corpus")
        MODULE.reset_caches()
        assert MODULE._spec_attr_rows_for_doc("R23-11", "AUTOSAR_TPS_Probe") == rows  # tuples, restored from disk
        assert MODULE._spec_attr_rows_for_doc("R23-11", "AUTOSAR_TPS_Missing") == {}


class TestModelTreeIndexesArePersisted:
    def test_the_model_tree_indexes_persist_per_file(self):
        MODULE._guarded_abstract_classes()
        MODULE._model_class_stored()
        MODULE._model_class_accessors()
        files = MODULE._cache_load().get("files", {}).get("source", {})
        assert {"guarded_abstract_classes", "model_class_stored", "model_class_accessors"} <= set(files)
        MODULE.reset_caches()
        assert isinstance(MODULE._guarded_abstract_classes(), frozenset)
        stored = MODULE._model_class_stored()
        assert stored and all(isinstance(pairs, tuple) and all(isinstance(pair, tuple) for pair in pairs) for pairs in stored.values())
        accessors = MODULE._model_class_accessors()
        assert accessors and all(isinstance(pairs, tuple) for pairs in accessors.values())


class TestPerFileIndexes:
    def test_an_edit_rederives_only_that_file(self, sandbox, monkeypatch):
        for name in ("Alpha", "Beta"):
            path = sandbox / "src/armodel/models" / ("%s.py" % name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("class %s(ARObject):\n    pass\n" % name, encoding="utf-8")
        MODULE._model_base_map()
        builds = []
        real = MODULE._model_base_map_partial

        def counting(path):
            builds.append(Path(path).as_posix())
            return real(path)

        monkeypatch.setattr(MODULE, "_model_base_map_partial", counting)
        MODULE._INDEXES.clear()
        alpha = sandbox / "src/armodel/models/Alpha.py"
        stat = alpha.stat()
        os.utime(alpha, (stat.st_atime, stat.st_mtime + 10))
        assert MODULE._model_base_map() == {"Alpha": ["ARObject"], "Beta": ["ARObject"]}
        assert [Path(p).name for p in builds] == ["Alpha.py"]

    def test_an_unchanged_tree_writes_nothing(self, sandbox, monkeypatch):
        MODULE._model_base_map()
        merges = []
        monkeypatch.setattr(MODULE, "_files_merge", lambda *args: merges.append(args))
        MODULE._INDEXES.clear()
        MODULE._model_base_map()
        assert merges == []

    def test_the_partial_survives_a_process_restart(self, sandbox):
        path = sandbox / "src/armodel/models/Alpha.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("class Alpha(ARObject):\n    pass\n", encoding="utf-8")
        MODULE._model_base_map()
        MODULE.reset_caches()
        assert MODULE._files_section("source", "model_base_map")


class TestOneCachingMechanism:
    def test_no_lru_cache_remains(self):
        tree = ast.parse(SCRIPT_PATH.read_text(encoding="utf-8"))
        imported = {alias.name for node in tree.body if isinstance(node, ast.ImportFrom) for alias in node.names}
        assert "lru_cache" not in imported
        assert not [node for node in ast.walk(tree) if isinstance(node, ast.Name) and node.id == "lru_cache"]
