#!/usr/bin/env python3
"""Regenerate the legacy (atp.Status="removed") backlog of docs/plan/sync-todo.

Every group/complexType/simpleType that the R23-11 XSD still declares with
``atp.Status="removed"`` survives XSD validation, so an ARXML carrying it must parse and
round-trip: the class (or the member) has to be modeled even though the R23-11 markdown
corpus no longer carries its table (Rule 0015 / Rule 0019 legacy merge). Each legacy class
is also checked against every older corpus under ``autosar/<release>/markdown/`` (newest
first): when a release still documents its class table (R4.3.1 / R4.1.3), the row cites that
table and Step 1 reads it instead of falling back to the XSD text. This script inventories
what is still missing and writes the queue for it:

- ``Group37.md`` — one row per unmodeled legacy class, in the standard 9-step group format.
- ``legacy-removed-members.md`` — the member-level backlog: removed members of classes
  that are already modeled but do not declare the member yet.

Modeled detection parses ``src/armodel/models`` with :mod:`ast` (inherited fields are
followed through the base-name chain, all names compared case/hyphen-insensitively).
Stdlib only; run from anywhere inside the repo.
"""

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYNC = ROOT / "docs/plan/sync-todo"
XSD = ROOT / "src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd"
XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
REMOVED = 'atp.Status="removed"'

BASE_GROUPS = {
    "AR-OBJECT": "ARObject",
    "AR-AROBJECT": "ARObject",
    "REFERRABLE": "Referrable",
    "MULTILANGUAGE-REFERRABLE": "MultilanguageReferrable",
    "IDENTIFIABLE": "Identifiable",
    "PACKAGEABLE-ELEMENT": "PackageableElement",
    "AR-ELEMENT": "ARElement",
    "COLLECTABLE-ELEMENT": "CollectableElement",
    "REFERENCE-BASE": "ReferenceBase",
}

STEPS = (
    "Step 1 — Sync members & description from the last live release corpus (no R23-11/R4.3.1 table) + the R23-11 XSD documentation",
    "Step 2 — Write model class unit test (Red)",
    "Step 3 — Implement model class (Green)",
    "Step 4 — Sync docstrings (wipe + rewrite)",
    "Step 5 — Write reader/writer round-trip test (Red)",
    "Step 6 — Update parser & writer (Green)",
    "Step 7 — Update checklist comment",
    "Step 8 — Deviations (Rule 0019 legacy row: last live release + the release that dropped it)",
    "Step 9 — Verify (9a) + confirm (9b)",
)

TABLE_RE = re.compile(r"^#{0,3}\s*Table\s+([0-9A-Z]+\.[0-9]+):\s*([A-Za-z0-9_\-]+)\s*$", re.M)


def release_key(name):
    m = re.match(r"^R?(\d+)(?:-(\d{2})|\.(\d+)(?:\.(\d+))?)", name)
    if not m:
        return (0, 0, 0)
    major = int(m.group(1))
    if m.group(2):
        return (2000 + major, int(m.group(2)), 0)
    return (major, int(m.group(3)), int(m.group(4) or 0))


def documented_tables(class_names):
    """class name -> (release, doc stem, table id) for the newest corpus that carries its table.

    Older corpora under `autosar/<release>/markdown/` may still document a legacy class even
    though the R23-11 corpus dropped the table; Step 1 reads that table instead of guessing
    from the XSD. Newest corpus wins (release order from the directory names).
    """
    found = {}
    autosar = ROOT / "autosar"
    if not autosar.is_dir():
        return found
    for release in sorted((p.name for p in autosar.iterdir() if (p / "markdown").is_dir()), key=release_key, reverse=True):
        for doc in sorted((autosar / release / "markdown").glob("*.md")):
            text = doc.read_text(encoding="utf-8", errors="replace")
            for match in TABLE_RE.finditer(text):
                name = match.group(2)
                if name in class_names and name not in found:
                    found[name] = (release, doc.stem, match.group(1))
    return found


def pdf_page_from_cache(release, doc_stem, table_id):
    """1-based page of `Table <id>` in the release PDF, read from pdf_page.py's index cache."""
    import json

    pdf = ROOT / "autosar" / release / "pdf" / (doc_stem + ".pdf")
    cache_file = ROOT / ".pdf_table_cache.json"
    if not pdf.exists() or not cache_file.exists():
        return None
    try:
        cache = json.loads(cache_file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    for key, entry in cache.items():
        if key.rsplit("/", 1)[-1] != pdf.name:
            continue
        if abs(float(entry.get("mtime", 0)) - pdf.stat().st_mtime) > 1:
            continue
        table = (entry.get("tables") or {}).get(table_id)
        if table:
            return table[1]
    return None


def steps_for(entry):
    doc = entry.get("doc")
    if not doc:
        return list(STEPS)
    release, doc_stem, table_id = doc
    page = pdf_page_from_cache(release, doc_stem, table_id)
    cite = "%s %s.pdf Table %s%s" % (release, doc_stem, table_id, ", p.%d" % page if page else "")
    steps = list(STEPS)
    steps[0] = "Step 1 — Sync members & description from %s (no R23-11 table) + the R23-11 XSD documentation" % cite
    return steps


def norm(name):
    return name.lower().replace("-", "").replace("_", "")


def suggest_member(element):
    parts = [part for part in element.lower().split("-") if part]
    return parts[0] + "".join(part.title() for part in parts[1:])


def walk(node, ancestors):
    yield node, ancestors
    for child in node:
        yield from walk(child, ancestors + [node])


def tags_of(node):
    annotation = node.find(XSD_NS + "annotation")
    if annotation is None:
        return ""
    return "\n".join((info.text or "") for info in annotation.findall(XSD_NS + "appinfo"))


def modeled_classes():
    """Class name -> set of own + inherited attribute names."""
    import xml.etree.ElementTree as ET  # noqa: F401  (kept local so the import block stays stdlib-only)

    fields, bases = {}, {}
    for path in sorted((ROOT / "src/armodel/models").rglob("*.py")):
        if "__pycache__" in str(path):
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            bases[node.name] = [base.id for base in node.bases if isinstance(base, ast.Name)]
            own = set()
            for sub in ast.walk(node):
                targets = []
                if isinstance(sub, ast.AnnAssign):
                    targets = [sub.target]
                elif isinstance(sub, ast.Assign):
                    targets = sub.targets
                for target in targets:
                    if isinstance(target, ast.Name):
                        own.add(target.id)
                    elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "self":
                        own.add(target.attr)
            fields[node.name] = own

    resolved = {}

    def inherited(name, seen=()):
        if name in resolved:
            return resolved[name]
        if name not in fields or name in seen:
            return set()
        result = set(fields[name])
        for base in bases.get(name, []):
            result |= inherited(base, seen + (name,))
        resolved[name] = result
        return result

    return {name: inherited(name) for name in fields}


def spec_packages(text):
    packages = {}
    pattern = r"<!-- (?:element group|complex type) for class ([A-Za-z0-9_: ]+) -->\s*<xsd:(?:group|complexType)[^>]*name=\"([^\"]+)\""
    for match in re.finditer(pattern, text):
        packages.setdefault(match.group(2), match.group(1).strip())
    return packages


def module_hint(package):
    if not package or not package.startswith("AUTOSAR Templates::"):
        return "resolve at Step 3 (the XSD carries no spec-package comment for this declaration)"
    parts = package.split("::")[1:]
    directory = ROOT / "src/armodel/models/M2/AUTOSARTemplates" / parts[0]
    if len(parts) >= 2 and directory.is_dir():
        leaf = parts[1]
        candidate = directory / (leaf + ".py")
        suffix = "" if candidate.exists() else " (new file)"
        return "M2/AUTOSARTemplates/%s/%s.py%s" % (parts[0], leaf, suffix)
    if directory.is_dir():
        return "M2/AUTOSARTemplates/%s/__init__.py (leaf package)" % parts[0]
    return "M2/AUTOSARTemplates/%s/%s.py (new package)" % (parts[0], parts[1] if len(parts) > 1 else parts[0])


def queued_classes():
    queued = {}
    groups = sorted(SYNC.glob("Group*.md"), key=lambda path: int(re.search(r"Group(\d+)", path.stem).group(1)))
    for group in groups:
        if group.stem == "Group37":
            continue
        for line in group.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^\s*- \[[ x]\] `([A-Za-z_]\w*)`", line)
            if match:
                queued.setdefault(match.group(1), group.stem)
    return queued


def collect():
    import xml.etree.ElementTree as ET

    text = XSD.read_text(encoding="utf-8")
    root = ET.parse(str(XSD)).getroot()
    packages = spec_packages(text)

    declarations = {}
    for node, _ in walk(root, []):
        if node.tag not in (XSD_NS + "group", XSD_NS + "complexType", XSD_NS + "simpleType"):
            continue
        if REMOVED in tags_of(node):
            declarations.setdefault(node.get("name"), []).append(node)

    members = []
    for node, ancestors in walk(root, []):
        if node.tag != XSD_NS + "element" or REMOVED not in tags_of(node):
            continue
        qualified = re.search(r'mmt\.qualifiedName="([^"]+)"', tags_of(node))
        if qualified is None or "." not in qualified.group(1):
            continue
        enclosing = ""
        for ancestor in reversed(ancestors):
            if ancestor.tag in (XSD_NS + "group", XSD_NS + "complexType") and ancestor.get("name"):
                enclosing = ancestor.get("name")
                break
        members.append((qualified.group(1).split(".")[0], node.get("name"), enclosing))

    fields = modeled_classes()
    by_norm = {norm(name): name for name in fields}
    queued = queued_classes()

    classes = []
    for name in sorted(declarations):
        node = declarations[name][0]
        qualified = re.search(r'mmt\.qualifiedName="([^"]+)"', tags_of(node))
        class_name = qualified.group(1).split(".")[-1] if qualified else name
        if norm(class_name) in by_norm or queued.get(class_name):
            continue
        base = "ARObject"
        for candidate in declarations[name]:
            for ref in candidate.iter(XSD_NS + "group"):
                ref_name = (ref.get("ref") or "").split(":")[-1]
                if ref_name in BASE_GROUPS:
                    base = BASE_GROUPS[ref_name]
        classes.append({"name": class_name, "element": name, "package": packages.get(name, ""), "base": base})

    member_backlog = {}
    for parent, member, enclosing in members:
        class_name = by_norm.get(norm(parent))
        if class_name is None:
            continue
        guess = suggest_member(member)
        if guess.lower() in {field.lower() for field in fields[class_name]}:
            continue
        member_backlog.setdefault(class_name, set()).add((member, enclosing))

    return classes, {name: sorted(values) for name, values in sorted(member_backlog.items())}


def write_group37(classes):
    documented = [entry for entry in classes if entry.get("doc")]
    lines = [
        '# Sync todo: Group 37 — legacy `atp.Status="removed"` backlog (still declared by the release XSD)',
        "",
        "Every class / member that `src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd` still declares with",
        '`atp.Status="removed"` passes XSD validation, so an ARXML carrying it must parse and round-trip:',
        "the class has to be modeled even though the R23-11 markdown corpus no longer carries its table",
        "(Rule 0015, Rule 0019 legacy merge, Rule 0032 `XSD-REMOVED`). This queue is the class-level part of that",
        "backlog; the member-level part lives in `legacy-removed-members.md`. Regenerated by",
        "`scripts/gen_legacy_removed_backlog.py` — do not hand-edit the rows.",
        "",
        "Rows carry the XSD declaration instead of an R23-11 PDF table. **%d of %d classes are still documented in an" % (len(documented), len(classes)),
        "older corpus** under `autosar/<release>/markdown/` (R4.3.1 / R4.1.3): their row cites that table and Step 1",
        "reads it verbatim. The remaining classes take Step 1's text from the **last live release** (the XSD before the",
        '`atp.Status="removed"` marker appeared, verified by diffing the release XSDs) plus the R23-11 XSD',
        "`xsd:documentation`. The `Base` column is resolved from the XSD group references (deepest known `AR-*` group).",
        "",
        "## Queue (XSD declaration order, %d rows)" % len(classes),
        "",
    ]
    for entry in classes:
        doc = entry.get("doc")
        if doc:
            release, doc_stem, table_id = doc
            page = pdf_page_from_cache(release, doc_stem, table_id)
            tail = "; no R23-11 table, documented in %s `%s.pdf` (Table %s%s)" % (release, doc_stem, table_id, ", p.%d" % page if page else "")
        else:
            tail = " (no R23-11/R4.3.1 table)"
        lines.append('- [ ] `%s` — %s — legacy: R23-11 XSD `%s` declares it with `atp.Status="removed"`%s' % (entry["name"], entry["base"], entry["element"], tail))
        lines.append("  - module: %s" % module_hint(entry["package"]))
        if entry["package"]:
            lines.append("  - spec package: `%s`" % entry["package"])
        for step in steps_for(entry):
            lines.append("  - [ ] %s" % step)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def write_member_backlog(member_backlog):
    total = sum(len(v) for v in member_backlog.values())
    lines = [
        '# Legacy `atp.Status="removed"` members of modeled classes',
        "",
        "Member-level companion of `Group37.md`: each row is a member that the R23-11 XSD still declares on an",
        'already modeled class with `atp.Status="removed"`, but the model does not declare it yet. Because the',
        "element is still in the release XSD, an ARXML carrying it validates — the member must be merged with the",
        "Rule 0019 legacy pattern (optional field + getter + setter + reader + writer, tracker row",
        "`legacy (last live release, dropped in <release>)`). Regenerated by",
        "`scripts/gen_legacy_removed_backlog.py`; the name in the last column is the mechanical camelCase guess and",
        "must be re-verified against the last live release table at Step 1.",
        "",
        "## Queue (%d classes, %d members)" % (len(member_backlog), total),
        "",
        "| Class | XSD group | Element | Suggested member |",
        "| --- | --- | --- | --- |",
    ]
    for class_name, entries in member_backlog.items():
        for member, enclosing in entries:
            guess = suggest_member(member)
            lines.append("| `%s` | `%s` | `%s` | `%s` |" % (class_name, enclosing, member, guess))
    lines.append("")
    lines.append("## Tracker follow-up")
    lines.append("")
    lines.append("Every merged member needs its class section in `docs/examples/method_deviation_by_class.md` to carry the")
    lines.append("Rule 0019 row (`legacy (<release> Table N.M, p.PP); removed in <release>, kept because the R23-11 XSD still")
    lines.append("declares it`), otherwise the audit reports `XSD-REMOVED` FAIL / tracker WARN.")
    return "\n".join(lines) + "\n"


def main():
    classes, member_backlog = collect()
    docs = documented_tables({entry["name"] for entry in classes})
    for entry in classes:
        entry["doc"] = docs.get(entry["name"])
    (SYNC / "Group37.md").write_text(write_group37(classes), encoding="utf-8")
    (SYNC / "legacy-removed-members.md").write_text(write_member_backlog(member_backlog), encoding="utf-8")
    print("Group37.md: %d legacy classes" % len(classes))
    print("legacy-removed-members.md: %d classes, %d members" % (len(member_backlog), sum(len(v) for v in member_backlog.values())))


if __name__ == "__main__":
    main()
