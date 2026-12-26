"""Tests for the audit_class persistent corpus-index cache (performance machinery).

The spec-table builders otherwise re-read every corpus markdown file per process;
the cache persists their indexes in `.audit_class_cache.json` keyed by a cheap
mtime+size fingerprint of the corpora.
"""

import importlib.util
import json
import os
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_cache", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

CORPUS_MD = {
    "R23-11/markdown/AUTOSAR_TPS_GenericStructureTemplate.md": "# Table 4.5: Referrable\n| Class | Referrable |\n| Package | GeneralTemplateClasses |\n",
    "R4.3.1/markdown/AUTOSAR_TPS_GenericStructureTemplate.md": "# Table 4.5: Referrable\n| Class | Referrable |\n| Package | GeneralTemplateClasses |\n",
}


@pytest.fixture()
def corpus_root(tmp_path, monkeypatch):
    for rel, text in CORPUS_MD.items():
        path = tmp_path / "autosar" / rel
        path.parent.mkdir(parents=True)
        path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / ".cache" / "audit_class_cache.json")
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R23-11", "R4.3.1"))
    MODULE._corpus_fingerprint.cache_clear()
    MODULE._source_fingerprint.cache_clear()
    MODULE._INDEXES.clear()
    yield tmp_path


def _touch(path):
    st = path.stat()
    os.utime(path, (st.st_atime + 10, st.st_mtime + 10))
    MODULE._corpus_fingerprint.cache_clear()


class TestCorpusFingerprint:
    def test_stable_for_unchanged_corpus(self, corpus_root):
        assert MODULE._corpus_fingerprint() == MODULE._corpus_fingerprint()

    def test_sensitive_to_mtime(self, corpus_root):
        first = MODULE._corpus_fingerprint()
        _touch(corpus_root / "autosar/R23-11/markdown/AUTOSAR_TPS_GenericStructureTemplate.md")
        assert MODULE._corpus_fingerprint() != first

    def test_sensitive_to_added_file(self, corpus_root):
        first = MODULE._corpus_fingerprint()
        (corpus_root / "autosar/R22-11/markdown/NEW.md").parent.mkdir(parents=True, exist_ok=True)
        (corpus_root / "autosar/R22-11/markdown/NEW.md").write_text("# Table 1.1: X\n", encoding="utf-8")
        MODULE._corpus_fingerprint.cache_clear()
        assert MODULE._corpus_fingerprint() != first


class TestCacheMechanics:
    def test_merge_and_read_roundtrip(self, corpus_root):
        MODULE._cache_merge("corpus", "spec_tables", {"R23-11": {}})
        MODULE._cache_merge("corpus", "spec_package_rows", [["R23-11", "doc", "4.5", "Pkg"]])
        data = MODULE._cache_read("corpus")
        assert data["spec_tables"] == {"R23-11": {}}
        assert data["spec_package_rows"] == [["R23-11", "doc", "4.5", "Pkg"]]

    def test_rejects_stale_fingerprint(self, corpus_root):
        MODULE._cache_merge("corpus", "spec_tables", {"R23-11": {}})
        _touch(corpus_root / "autosar/R23-11/markdown/AUTOSAR_TPS_GenericStructureTemplate.md")
        assert MODULE._cache_read("corpus") is None

    def test_rejects_wrong_version(self, corpus_root):
        MODULE.AUDIT_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        MODULE.AUDIT_CACHE_FILE.write_text(json.dumps({"version": 999, "fingerprints": {"corpus": MODULE._corpus_fingerprint()}, "data": {"corpus": {"x": 1}}}), encoding="utf-8")
        assert MODULE._cache_read("corpus") is None

    def test_survives_corrupt_file_and_heals(self, corpus_root):
        MODULE.AUDIT_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
        MODULE.AUDIT_CACHE_FILE.write_text("{not json", encoding="utf-8")
        assert MODULE._cache_read("corpus") is None
        MODULE._cache_merge("corpus", "spec_tables", {"R23-11": {}})
        assert MODULE._cache_read("corpus")["spec_tables"] == {"R23-11": {}}

    def test_write_is_atomic(self, corpus_root):
        MODULE._cache_merge("corpus", "spec_tables", {"R23-11": {}})
        assert MODULE._cache_read("corpus") is not None
        cache_dir = corpus_root / ".cache"
        leftovers = [p.name for p in cache_dir.iterdir() if p.name.endswith(".tmp")]
        assert leftovers == []

    def test_write_creates_missing_cache_dir(self, corpus_root):
        cache_dir = corpus_root / ".cache"
        assert not cache_dir.exists()
        MODULE._cache_merge("corpus", "spec_tables", {"R23-11": {}})
        assert (cache_dir / "audit_class_cache.json").is_file()

    def test_disabled_cache_reads_nothing(self, corpus_root, monkeypatch):
        MODULE._cache_merge("corpus", "spec_tables", {"R23-11": {}})
        monkeypatch.setattr(MODULE, "_cache_enabled", False)
        assert MODULE._cache_read("corpus") is None

    def test_rows_encode_is_json_safe(self):
        encoded = MODULE._cache_rows_encode({("R23-11", "doc", "4.5"): "Pkg"})
        assert encoded == [["R23-11", "doc", "4.5", "Pkg"]]
        assert json.loads(json.dumps(encoded)) == encoded

    def test_package_rows_decode_keeps_str(self):
        decoded = MODULE._cache_rows_decode([["R23-11", "doc", "4.5", "Pkg"]], tuple_values=False)
        assert decoded == {("R23-11", "doc", "4.5"): "Pkg"}

    def test_base_rows_decode_rebuilds_tuples_and_none(self):
        decoded = MODULE._cache_rows_decode([["R23-11", "doc", "4.5", ["Base1", "Base2"]], ["R4.3.1", "doc", "4.6", None]], tuple_values=True)
        assert decoded == {("R23-11", "doc", "4.5"): ("Base1", "Base2"), ("R4.3.1", "doc", "4.6"): None}


class TestBuilderIntegration:
    def test_spec_tables_builds_from_corpus(self, corpus_root):
        tables = MODULE._spec_tables()
        assert tables["R23-11"]["AUTOSAR_TPS_GenericStructureTemplate"]["4.5"] == ["Referrable"]
        assert tables["R4.3.1"]["AUTOSAR_TPS_GenericStructureTemplate"]["4.5"] == ["Referrable"]

    def test_spec_tables_result_is_cached(self, corpus_root):
        MODULE._spec_tables()
        data = MODULE._cache_read("corpus")
        assert data is not None and "spec_tables" in data

    def test_spec_package_rows_tuple_keys(self, corpus_root):
        rows = MODULE._spec_package_rows()
        assert rows[("R23-11", "AUTOSAR_TPS_GenericStructureTemplate", "4.5")] == "GeneralTemplateClasses"
        cached = MODULE._cache_read("corpus")
        assert ["R23-11", "AUTOSAR_TPS_GenericStructureTemplate", "4.5", "GeneralTemplateClasses"] in cached["spec_package_rows"]
        MODULE._INDEXES.clear()
        assert MODULE._spec_package_rows() == rows

    def test_registry_memoizes_within_process(self, corpus_root, monkeypatch):
        first = MODULE._spec_tables()
        assert MODULE._spec_tables() is first
        merges = []
        monkeypatch.setattr(MODULE, "_cache_merge", lambda *args: merges.append(args))
        MODULE._INDEXES.clear()
        assert MODULE._spec_tables() == first
        assert merges == []  # served from the cache file, not rebuilt
