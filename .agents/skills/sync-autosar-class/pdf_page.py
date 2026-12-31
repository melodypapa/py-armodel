#!/usr/bin/env python3
"""Find the AUTOSAR spec table (markdown/PDF) page number for a model class.

The AUTOSAR markdown tables carry no page numbers; the PDF must be opened only to
read the `p.NN` page used in the `# Spec:` checklist line. This script locates the
spec table header (`Table N.M: ClassName`) in the PDF(s) and prints the page number.

Usage:
  python pdf_page.py <ClassName>                 # search every autosar/<release>/pdf/*.pdf, whatever release is on disk
  python pdf_page.py <ClassName> --pdf PATH      # search a single PDF
  python pdf_page.py <ClassName> --root DIR      # also search external PDF-only corpora (repeatable)
  python pdf_page.py --table 13.24 [--pdf PATH]  # search by table id instead
  python pdf_page.py <ClassName> --refresh       # ignore the cached index

Output (one line per match):
  <release>/<pdf filename> | Table <N.M>: <ClassName> | p.<page>

A per-PDF text index is cached in `.pdf_table_cache.json` at the repo root (shared by
every copy of this script), keyed by the PDF's mtime, so repeated lookups do not
re-scan the PDFs.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

_REPO_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
CACHE_FILE = os.path.join(_REPO_ROOT, ".cache", "pdf_table_cache.json")
AUTOSAR_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "autosar")

# pypdf extracts typographic ligatures from the PDFs (e.g. "ConﬁgurationVariant"
# with U+FB01 in R3.2.3/AUTOSAR_ECU_Configuration.pdf). Normalize them before the
# caption regex so a class name is not truncated to its prefix ("Con").
_LIGATURES = str.maketrans({"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st"})
_INDEX_VERSION = 2


def _pypdf_text(reader, page_index):
    page = reader.pages[page_index]
    return (page.extract_text() or "").translate(_LIGATURES)


def scan_pdf(pdf_path):
    """Return {table_id: (class_name, page_number, title_line)} for the PDF.

    Unreadable PDFs (external corpora can contain truncated files) are skipped.
    """
    import logging

    logging.getLogger("pypdf").setLevel(logging.ERROR)
    from pypdf import PdfReader

    try:
        reader = PdfReader(pdf_path)
        page_count = len(reader.pages)
    except Exception:
        return {}
    tables = {}
    for i in range(page_count):
        try:
            text = _pypdf_text(reader, i)
        except Exception:
            continue
        if "Table" not in text:
            continue
        for m in re.finditer(r"Table\s+([A-Z]?\d+\.\d+|[A-Z]\.\d+)\s*:\s*([A-Za-z0-9][A-Za-z0-9_\-]*)", text):
            tid, cls = m.group(1), m.group(2)
            if tid not in tables:
                tables[tid] = [cls, i + 1, "Table %s: %s" % (tid, cls)]
    return tables


def load_cached_index():
    if os.path.exists(CACHE_FILE):
        try:
            return json.load(open(CACHE_FILE, encoding="utf-8"))
        except (ValueError, OSError):
            return {}
    return {}


def save_cached_index(index):
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        json.dump(index, open(CACHE_FILE, "w", encoding="utf-8"), indent=1)
    except OSError:
        pass


def get_pdf_tables(pdf_path, refresh=False):
    index = load_cached_index()
    mtime = os.path.getmtime(pdf_path)
    entry = index.get(pdf_path)
    if not refresh and entry is not None and entry.get("mtime") == mtime and entry.get("version") == _INDEX_VERSION and "tables" in entry:
        return entry["tables"]
    tables = scan_pdf(pdf_path)
    index[pdf_path] = {"mtime": mtime, "version": _INDEX_VERSION, "tables": tables}
    save_cached_index(index)
    return tables


def _display_path(pdf_path):
    """Short path for messages: repo-relative when possible, absolute otherwise."""
    try:
        relative = os.path.relpath(pdf_path, AUTOSAR_DIR)
    except ValueError:
        return pdf_path
    return pdf_path if relative == os.pardir or relative.startswith(os.pardir + os.sep) else relative


def _release_label(pdf_path):
    """Release label for a PDF: repo grandparent, external ``Releases/<release>``, or 'external'."""
    parts = os.path.normpath(pdf_path).split(os.sep)
    for i, part in enumerate(parts):
        if part == "Releases" and i + 1 < len(parts):
            return parts[i + 1]
    try:
        return os.path.basename(os.path.dirname(os.path.dirname(pdf_path)))
    except (ValueError, OSError):
        return "external"


def collect_pdfs(explicit_pdf=None, roots=None):
    if explicit_pdf:
        if os.path.exists(explicit_pdf):
            return [explicit_pdf]
        sys.exit("error: PDF not found: %s" % explicit_pdf)
    # Repo corpora keep their (relative) paths so the shared cache keys stay stable.
    pdfs = []
    seen = set()
    if os.path.isdir(AUTOSAR_DIR):
        for release in sorted(os.listdir(AUTOSAR_DIR)):
            pdf_dir = os.path.join(AUTOSAR_DIR, release, "pdf")
            if not os.path.isdir(pdf_dir):
                continue
            for f in sorted(os.listdir(pdf_dir)):
                if f.endswith(".pdf"):
                    path = os.path.join(pdf_dir, f)
                    seen.add(os.path.abspath(path))
                    pdfs.append(path)
    # External PDF-only roots are scanned recursively for spec-template (*TPS*)
    # PDFs — where class tables live — and their paths are absolute. Pass a
    # specific .../01_Standard dir to narrow, or --pdf for a single file.
    for root in roots or []:
        if os.path.isdir(root):
            candidates = []
            for dirpath, _, filenames in os.walk(root):
                candidates.extend(os.path.join(dirpath, f) for f in filenames if f.endswith(".pdf") and "TPS" in f)
            for path in sorted(candidates):
                absolute = os.path.abspath(path)
                if absolute not in seen:
                    seen.add(absolute)
                    pdfs.append(absolute)
        elif os.path.isfile(root) and root.endswith(".pdf"):
            absolute = os.path.abspath(root)
            if absolute not in seen:
                seen.add(absolute)
                pdfs.append(absolute)
    if not pdfs:
        sys.exit("error: no autosar/R*/pdf directory found under %s" % AUTOSAR_DIR)
    return pdfs


def configure_console():
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(errors="replace")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", nargs="?", help="class name (or table id with --table)")
    parser.add_argument("--table", dest="by_table", action="store_true", help="treat NAME as a table id (e.g. 13.24)")
    parser.add_argument("--pdf", dest="pdf", default=None, help="path to a single PDF")
    parser.add_argument("--root", dest="roots", action="append", default=[], help="external PDF-only corpus root (repeatable)")
    parser.add_argument("--refresh", action="store_true", help="rescan PDFs, ignoring the cached index")
    args = parser.parse_args()

    if not args.name:
        parser.error("a class name (or --table with a table id) is required")

    pdfs = collect_pdfs(args.pdf, args.roots)
    matches = []
    for pdf in pdfs:
        tables = get_pdf_tables(pdf, refresh=args.refresh)
        for tid, (cls, page, title) in tables.items():
            if args.by_table:
                if tid == args.name:
                    matches.append((pdf, title, page))
            else:
                if cls == args.name:
                    matches.append((pdf, title, page))

    if not matches:
        sys.exit("no spec table found for %r in %s" % (args.name, ", ".join(_display_path(p) for p in pdfs)))

    for pdf_path, title, page in matches:
        print("%s/%s | %s | p.%d" % (_release_label(pdf_path), os.path.basename(pdf_path), title, page))


if __name__ == "__main__":
    configure_console()
    main()
