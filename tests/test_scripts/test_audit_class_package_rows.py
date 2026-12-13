"""Tests for the sync-audit spec `Package` row index (Rule 0007)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_package_rows", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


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
