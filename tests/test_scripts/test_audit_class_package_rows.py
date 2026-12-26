"""Tests for the sync-audit spec `Package` row index (Rule 0007)."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_package_rows", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


@pytest.fixture(autouse=True)
def _private_cache(monkeypatch, tmp_path):
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / "audit_class_cache.json")
    MODULE.reset_caches()
    yield
    MODULE.reset_caches()


def test_package_row_after_image_attributes_to_nearest_caption(monkeypatch, tmp_path):
    markdown = (
        "| Enumeration   | Foo |\n"
        "|---------------|-----|\n"
        "\n"
        "![Image](image.png)\n"
        "\n"
        "| Package | M2::AUTOSARTemplates::ECUCParameterDefTemplate |\n"
        "|---------|-----------------------------------------------|\n"
        "| Note    | Test note.                                     |\n"
        "\n"
        "Table E.9: Foo\n"
    )
    corpus = "R9-9"
    docs = tmp_path / "autosar" / corpus / "markdown"
    docs.mkdir(parents=True)
    (docs / "AUTOSAR_TPS_TestTemplate.md").write_text(markdown, encoding="utf-8")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: (corpus,))

    rows = MODULE._spec_package_rows()

    assert rows[(corpus, "AUTOSAR_TPS_TestTemplate", "E.9")] == "M2::AUTOSARTemplates::ECUCParameterDefTemplate"


class _Collector:
    def __init__(self):
        self.info_lines = []
        self.fail_lines = []
        self.ok_lines = []

    def info(self, code, text):
        self.info_lines.append((code, text))

    def fail(self, code, text):
        self.fail_lines.append((code, text))

    def ok(self, code, text):
        self.ok_lines.append((code, text))


def test_citation_pdf_only_external_corpus_is_handoff_not_fail(monkeypatch, tmp_path):
    """A table absent from indexed corpora but present in an external PDF-only corpus is a 9b hand-off."""
    external = tmp_path / "autosar_standard"
    std = external / "Classic_Platform" / "Releases" / "R4.0.3" / "01_Standard"
    std.mkdir(parents=True)
    (std / "AUTOSAR_TPS_SystemTemplate.pdf").write_bytes(b"%PDF-1.4\n")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_external_pdf_roots", lambda: (external,))
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R23-11",))
    monkeypatch.setattr(MODULE, "_corpus_of", lambda *args: "R23-11")
    monkeypatch.setattr(MODULE, "_spec_tables", lambda: {"R23-11": {"AUTOSAR_TPS_SystemTemplate": {"5.1": ["Other"]}}})

    rep = _Collector()
    MODULE.check_citation(rep, "SoAdProtocolType", ["# Spec: AUTOSAR_TPS_SystemTemplate.pdf, Table 5.87, p.198"])

    assert rep.fail_lines == []
    assert any(code == "CITATION" and "by hand" in text for code, text in rep.info_lines)
