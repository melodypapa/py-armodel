"""Per-file caching of the ELEMENT-OWNER and DEP-STAMP indexes, and KEYCOUNT's file listing.

Both indexes used to re-read their whole source tree on every audit run (ELEMENT-OWNER parsed
every writer module, DEP-STAMP read every model module), and KEYCOUNT listed its files with a
repo-wide `rglob` that walked `.venv` and `.git` before filtering them out. Per-file partials
keyed by each file's stamp mean an unchanged tree re-derives nothing and an edit re-derives
only the edited file.
"""

import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_file_indexes", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

WRITER_A = """class WriterA:
    def writeFoo(self, element, foo):
        child_element = ET.SubElement(element, "FOO")
        self.writeFoo(ET.SubElement(child_element, "FOO"), foo)

    def writeBaz(self, element, baz):
        self.notImplemented("Unsupported Baz")
"""
WRITER_B = """class WriterB:
    def writeParent(self, element, parent):
        bar_tag = ET.SubElement(element, "BAR")
        self.writeBar(bar_tag, parent)

    def writeBar(self, element, bar):
        self.setChildElementOptionalLiteral(element, "X", bar)
"""
MODEL = """class Unstamped:
    # Unstamped method parity checklist:
    # Spec: Doc.pdf, Table 1.1, p.1
    # [ ] __init__
    pass

class Stamped:
    # Stamped method parity checklist:
    # Spec: Doc.pdf, Table 1.2, p.2
    # Spec verified: R26-11
    # [x] __init__
    pass
"""


@pytest.fixture()
def repo(tmp_path, monkeypatch):
    files = {
        "src/armodel/writer/base/a.py": WRITER_A,
        "src/armodel/writer/base/b.py": WRITER_B,
        "src/armodel/models/foo.py": MODEL,
        "src/armodel/models/bar.py": MODEL.replace("Unstamped", "Other").replace("Stamped", "Done"),
    }
    for rel, text in files.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / ".cache" / "audit_class_cache.json")
    monkeypatch.setattr(MODULE, "_CLASS_CHECKLIST_INDEX", None)
    MODULE.reset_caches()
    yield tmp_path
    MODULE.reset_caches()


def _counting(monkeypatch, name):
    calls = []
    real = getattr(MODULE, name)
    monkeypatch.setattr(MODULE, name, lambda path: (calls.append(Path(path).as_posix()), real(path))[1])
    return calls


def _edit(path):
    path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")


class TestElementOwnerFileIndex:
    def test_hits_are_unchanged(self, repo):
        hits = MODULE._element_owner_hits()
        assert sorted(hits) == ["Bar", "Foo"]
        assert "both caller and writeFoo create <FOO>" in hits["Foo"][0]
        assert hits["Bar"][0].startswith("src/armodel/writer/base/b.py:4 (writeParent) — caller creates <BAR> but writeBar does not")

    def test_unchanged_tree_rereads_nothing(self, repo, monkeypatch):
        first = MODULE._element_owner_hits()
        MODULE.reset_caches()
        calls = _counting(monkeypatch, "_element_owner_partial")
        assert MODULE._element_owner_hits() == first
        assert calls == []

    def test_an_edit_rereads_only_that_file(self, repo, monkeypatch):
        MODULE._element_owner_hits()
        _edit(repo / "src/armodel/writer/base/b.py")
        MODULE.reset_caches()
        calls = _counting(monkeypatch, "_element_owner_partial")
        MODULE._element_owner_hits()
        assert calls == ["src/armodel/writer/base/b.py"]


class TestChecklistFileIndex:
    def test_index_is_unchanged(self, repo):
        index = MODULE._class_checklist_index()
        assert index["Unstamped"] == ("src/armodel/models/foo.py", "")
        assert index["Stamped"] == ("src/armodel/models/foo.py", "# Spec verified: R26-11")
        assert index["Other"] == ("src/armodel/models/bar.py", "")

    def test_reset_caches_drops_the_in_process_index(self, repo):
        MODULE._class_checklist_index()
        MODULE.reset_caches()
        assert MODULE._CLASS_CHECKLIST_INDEX is None

    def test_unchanged_tree_rereads_nothing(self, repo, monkeypatch):
        first = MODULE._class_checklist_index()
        MODULE.reset_caches()
        calls = _counting(monkeypatch, "_class_checklist_partial")
        assert MODULE._class_checklist_index() == first
        assert calls == []

    def test_an_edit_rereads_only_that_file(self, repo, monkeypatch):
        MODULE._class_checklist_index()
        _edit(repo / "src/armodel/models/bar.py")
        MODULE.reset_caches()
        calls = _counting(monkeypatch, "_class_checklist_partial")
        MODULE._class_checklist_index()
        assert calls == ["src/armodel/models/bar.py"]


def test_project_python_files_skip_tool_and_vcs_directories(repo):
    for rel in (".venv/lib/x.py", ".git/hooks/y.py", "build/lib/z.py", "pkg/__pycache__/w.py", "node_modules/m/n.py", "scripts/tool.py"):
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")
    rels = [path.relative_to(repo).as_posix() for path in MODULE._project_python_files()]
    assert rels == sorted(rels)
    assert "scripts/tool.py" in rels and "src/armodel/writer/base/a.py" in rels
    assert not [rel for rel in rels if rel.split("/")[0] in (".venv", ".git", "build", "node_modules") or "__pycache__" in rel]
