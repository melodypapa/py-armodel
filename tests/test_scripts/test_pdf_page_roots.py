"""Tests for pdf_page.py external PDF-only corpus roots (Rule 0016.3 step 6)."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "pdf_page.py"
SPEC = importlib.util.spec_from_file_location("pdf_page_roots", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_collect_pdfs_root_recurses_filters_tps_and_dedups(monkeypatch, tmp_path):
    monkeypatch.setattr(MODULE, "AUTOSAR_DIR", str(tmp_path / "no-autosar"))
    nested = tmp_path / "external" / "Classic_Platform" / "Releases" / "R4.0.3" / "01_Standard"
    nested.mkdir(parents=True)
    (nested / "AUTOSAR_TPS_SystemTemplate.pdf").write_bytes(b"%PDF-1.4\n")
    (nested / "AUTOSAR_RS_BSWGeneral.pdf").write_bytes(b"%PDF-1.4\n")

    pdfs = MODULE.collect_pdfs(roots=[str(tmp_path / "external"), str(tmp_path / "external")])

    assert [Path(p).name for p in pdfs] == ["AUTOSAR_TPS_SystemTemplate.pdf"]


def test_collect_pdfs_explicit_pdf_wins(monkeypatch, tmp_path):
    monkeypatch.setattr(MODULE, "AUTOSAR_DIR", str(tmp_path / "no-autosar"))
    pdf = tmp_path / "one.pdf"
    pdf.write_bytes(b"%PDF-1.4\n")

    assert MODULE.collect_pdfs(explicit_pdf=str(pdf), roots=[str(tmp_path)]) == [str(pdf)]


def test_display_path_outside_repo_never_raises():
    outside = "/definitely/outside/the/repo/file.pdf"
    assert MODULE._display_path(outside) == outside


def test_release_label_prefers_external_releases_ancestor():
    path = "/x/autosar_standard/Classic_Platform/Releases/R4.0.3/01_Standard/AUTOSAR_TPS_SystemTemplate.pdf"
    assert MODULE._release_label(path) == "R4.0.3"
