"""Parity and per-file caching tests for the shared AUTOSAR markdown index."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_markdown_index", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

DOC_A = """\
| Class | Foo |
|---|---|
| Base | ARObject , Identifiable |

![Page break](page.png)

| Package | M2::AUTOSARTemplates::FooPackage |
|---|---|
| Note | Wrapped package fragment. |

Table 1.1: Foo (abstract)

| Class | Bar |
|---|---|
| Package | M2::AUTOSARTemplates::BarPackage |
| Base | ARObject |

Table 1.2: <<atpMixedString>> Bar

| Class | Foo |
|---|---|
| Base | FooMixin , Identifiable |

Table 1.1: Foo (abstract)

| Class | EmptyBase |
|---|---|
| Base | - |

Table 1.3: EmptyBase
"""

DOC_B = """\
| Class | Other |
|---|---|
| Package | M2::AUTOSARTemplates::OtherPackage |
| Base | ARObject , Identifiable |

Table 1.1: Other
"""

OLD_DOC = """\
| Class | Foo |
|---|---|
| Package | M2::AUTOSARTemplates::OldFooPackage |
| Base | ARObject |

Table 2.1: Foo
"""


@pytest.fixture()
def markdown_repo(tmp_path, monkeypatch):
    corpus_files = {
        "R23-11/markdown/AUTOSAR_CP_TPS_FooTemplate.md": DOC_A,
        "R23-11/markdown/AUTOSAR_CP_TPS_OtherTemplate.md": DOC_B,
        "R4.3.1/markdown/AUTOSAR_TPS_FooTemplate.md": OLD_DOC,
    }
    for rel, text in corpus_files.items():
        path = tmp_path / "autosar" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / ".cache" / "audit_class_cache.json")
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R23-11", "R4.3.1"))
    MODULE.reset_caches()
    MODULE._corpus_fingerprint.cache_clear()
    MODULE._source_fingerprint.cache_clear()
    yield tmp_path
    MODULE.reset_caches()


@pytest.mark.usefixtures("markdown_repo")
def test_projections_preserve_captions_package_and_base_rows():
    tables = MODULE._spec_tables()
    packages = MODULE._spec_package_rows()
    bases = MODULE._spec_base_rows()

    assert tables == {
        "R23-11": {
            "AUTOSAR_CP_TPS_FooTemplate": {
                "1.1": ["Foo (abstract)", "Foo (abstract)"],
                "1.2": ["<<atpMixedString>> Bar"],
                "1.3": ["EmptyBase"],
            },
            "AUTOSAR_CP_TPS_OtherTemplate": {"1.1": ["Other"]},
        },
        "R4.3.1": {"AUTOSAR_TPS_FooTemplate": {"2.1": ["Foo"]}},
    }
    assert packages == {
        ("R23-11", "AUTOSAR_CP_TPS_FooTemplate", "1.1"): "M2::AUTOSARTemplates::FooPackage",
        ("R23-11", "AUTOSAR_CP_TPS_FooTemplate", "1.2"): "M2::AUTOSARTemplates::BarPackage",
        ("R23-11", "AUTOSAR_CP_TPS_OtherTemplate", "1.1"): "M2::AUTOSARTemplates::OtherPackage",
        ("R4.3.1", "AUTOSAR_TPS_FooTemplate", "2.1"): "M2::AUTOSARTemplates::OldFooPackage",
    }
    assert bases == {
        ("R23-11", "AUTOSAR_CP_TPS_FooTemplate", "1.1"): ("ARObject", "Identifiable", "FooMixin"),
        ("R23-11", "AUTOSAR_CP_TPS_FooTemplate", "1.2"): ("ARObject",),
        ("R23-11", "AUTOSAR_CP_TPS_OtherTemplate", "1.1"): ("ARObject", "Identifiable"),
        ("R4.3.1", "AUTOSAR_TPS_FooTemplate", "2.1"): ("ARObject",),
    }
    assert ("R23-11", "AUTOSAR_CP_TPS_FooTemplate", "1.3") not in bases


@pytest.mark.usefixtures("markdown_repo")
def test_three_projections_read_each_markdown_file_once(monkeypatch):
    reads = []
    real_read = Path.read_text

    def counted(path, *args, **kwargs):
        if "autosar" in path.parts and path.suffix == ".md":
            reads.append(path)
        return real_read(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", counted)
    MODULE._spec_tables()
    MODULE._spec_package_rows()
    MODULE._spec_base_rows()
    assert len(reads) == 3
    assert len(set(reads)) == 3


@pytest.mark.usefixtures("markdown_repo")
def test_shared_index_is_persisted_and_reused(monkeypatch):
    MODULE._spec_tables()
    saved = MODULE._files_section("corpus", "markdown_tables")
    assert len(saved) == 3
    MODULE.reset_caches()
    reads = []
    real_read = Path.read_text

    def counted(path, *args, **kwargs):
        if "autosar" in path.parts and path.suffix == ".md":
            reads.append(path)
        return real_read(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", counted)
    MODULE._spec_tables()
    MODULE._spec_package_rows()
    MODULE._spec_base_rows()
    assert reads == []


def test_editing_one_markdown_file_reindexes_only_that_file(markdown_repo, monkeypatch):
    MODULE._spec_tables()
    changed = markdown_repo / "autosar/R23-11/markdown/AUTOSAR_CP_TPS_OtherTemplate.md"
    changed.write_text(DOC_B + "\n<!-- changed -->\n", encoding="utf-8")
    MODULE.reset_caches()
    MODULE._corpus_fingerprint.cache_clear()
    reads = []
    real_read = Path.read_text

    def counted(path, *args, **kwargs):
        if "autosar" in path.parts and path.suffix == ".md":
            reads.append(path)
        return real_read(path, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", counted)
    MODULE._spec_tables()
    assert reads == [changed]


def test_adding_a_markdown_document_is_indexed(markdown_repo):
    MODULE._spec_tables()
    added = markdown_repo / "autosar/R23-11/markdown/AUTOSAR_CP_TPS_NewTemplate.md"
    added.write_text("# Table 8.8: NewClass\n", encoding="utf-8")
    MODULE.reset_caches()
    MODULE._corpus_fingerprint.cache_clear()
    assert MODULE._spec_tables()["R23-11"]["AUTOSAR_CP_TPS_NewTemplate"] == {"8.8": ["NewClass"]}


@pytest.mark.usefixtures("markdown_repo")
def test_markdown_paths_keep_corpus_release_order():
    paths = MODULE._markdown_files()
    assert [Path(path).parts[1] for path in paths] == ["R23-11", "R23-11", "R4.3.1"]


@pytest.mark.usefixtures("markdown_repo")
def test_old_cached_projection_entries_are_not_required():
    MODULE._spec_tables()
    files = MODULE._files_section("corpus", "markdown_tables")
    assert len(files) == 3
    assert all("spec_tables" not in partial[1] for partial in files.values())
