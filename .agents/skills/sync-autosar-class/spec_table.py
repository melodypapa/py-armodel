#!/usr/bin/env python3
"""Print a class's AUTOSAR spec rows (Package, Base, Attribute | Type | Mult. | Kind).

Phase 0 builds the class closure from the input class's `Base` row and the Type column
of its `Attribute` rows (Rule 0016.1), and Step 1 syncs members from the same rows. The
corpus renders those tables as very wide, page-split markdown that is unreliable to grep,
so this helper reuses audit_class.py's table attribution and prints the rows per corpus,
newest release first (the order of `src/armodel/release.py`).

Usage:
    python spec_table.py <ClassName> [<ClassName> ...]
    python spec_table.py <ClassName> --json

Multi-word names wrapped by the PDF conversion (`Diagnostic EventNeeds`) are printed
joined. A class with no markdown table in any corpus exits 1 — search the PDFs next
(pdf_page.py, external roots via --root) before calling it missing (Rule 0016.3).
"""

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence


def _load_audit():
    path = Path(__file__).resolve().with_name("audit_class.py")
    spec = importlib.util.spec_from_file_location("audit_class_for_spec_table", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AUDIT = _load_audit()


def _join(text: str) -> str:
    return re.sub(r"\s+", "", text)


def spec_entries(name: str) -> List[Dict[str, Any]]:
    """One entry per (release, document, table) whose caption names the class, newest release first."""
    target = AUDIT._norm_caption(name)
    tables = AUDIT._spec_tables()
    packages = AUDIT._spec_package_rows()
    bases = AUDIT._spec_base_rows()
    entries: List[Dict[str, Any]] = []
    for corpus in AUDIT._corpora():
        for doc, by_id in sorted(tables.get(corpus, {}).items()):
            for table_id, captions in by_id.items():
                if not any(AUDIT._norm_caption(caption) == target for caption in captions):
                    continue
                rows = AUDIT._spec_attr_rows_in(corpus, doc, with_type=True).get(table_id, [])
                entries.append(
                    {
                        "release": corpus,
                        "document": doc,
                        "table": table_id,
                        "package": packages.get((corpus, doc, table_id)),
                        "base": [_join(n) for n in (bases.get((corpus, doc, table_id)) or ())],
                        "attributes": [{"name": r[0], "type": r[1], "mult": r[2], "kind": r[3]} for r in rows],
                    }
                )
    return entries


def render(name: str, entries: List[Dict[str, Any]], show_all: bool = False) -> str:
    shown = entries if show_all else [e for e in entries if e["release"] == entries[0]["release"]]
    out = [name]
    for e in shown:
        out.append("  %s  %s  Table %s" % (e["release"], e["document"], e["table"]))
        out.append("    Package: %s" % (e["package"] or "(no Package row found)"))
        out.append("    Base: %s" % (", ".join(e["base"]) or "(no Base row found)"))
        attributes = e["attributes"]
        if not attributes:
            out.append("    Attributes: none")
            continue
        out.append("    Attributes (name | type | mult | kind):")
        for a in attributes:
            out.append("      %s | %s | %s | %s" % (a["name"], a["type"], a["mult"], a["kind"]))
    older = []
    for e in entries[len(shown) :]:
        if e["release"] not in older:
            older.append(e["release"])
    if older:
        out.append("  also in: %s (--all to show)" % ", ".join(older))
    return "\n".join(out)


def configure_console() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(errors="replace")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("classes", nargs="+", help="class names to look up")
    parser.add_argument("--json", action="store_true", help="machine-readable output (every release)")
    parser.add_argument("--all", dest="show_all", action="store_true", help="show every release carrying the table, not only the newest")
    args = parser.parse_args(argv)
    found = {name: spec_entries(name) for name in args.classes}
    missing = [name for name, entries in found.items() if not entries]
    if args.json:
        print(json.dumps(found, indent=2))
    else:
        print("\n\n".join(render(name, entries, args.show_all) for name, entries in found.items() if entries))
    for name in missing:
        print("no spec table for %r in any markdown corpus (autosar/<release>/markdown) — search the PDFs next with pdf_page.py before calling it missing (Rule 0016.3)" % name, file=sys.stderr)
    return 1 if missing else 0


if __name__ == "__main__":
    configure_console()
    sys.exit(main())
