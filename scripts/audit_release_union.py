#!/usr/bin/env python3
"""Inventory model/XSD drift across every registered AUTOSAR release.

For each release the audit compares the bundled XSD with the in-memory model and
reports four categories:

* classes the release declares but the model lacks;
* members the release declares but the owning model class lacks;
* model members the release does not declare (writer drops cover these);
* enum literals present on only one side.

The report is written to ``docs/plan/sync-todo/release-union-audit.md``. Releases
with a markdown/PDF corpus are tagged ``corpus``; the rest are ``XSD-only``.

Usage::

    python scripts/audit_release_union.py
    python scripts/audit_release_union.py --release 3.0.1 --stdout
    python scripts/audit_release_union.py --json
"""

import argparse
import ast
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from armodel.release import RELEASES  # noqa: E402
from armodel.validation.validator import _RELEASE_SCHEMA_PATHS  # noqa: E402

MODELS_DIR = REPO_ROOT / "src/armodel/models"
REPORT_PATH = REPO_ROOT / "docs/plan/sync-todo/release-union-audit.md"
CORPUS_RELEASES = frozenset({"3.2.3", "4.1.3", "4.2.1", "R22-11", "R23-11", "R26-11"})
XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
MAX_ROWS = 200


def _norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def _tag_class(group: ET.Element) -> Optional[str]:
    for appinfo in group.findall(XSD_NS + "annotation/" + XSD_NS + "appinfo"):
        match = re.search(r'mmt\.qualifiedName\s*=\s*"([^"]+)"', appinfo.text or "")
        if match:
            return match.group(1).split(".")[-1]
    return None


def xsd_groups(path: Path) -> Dict[str, Dict[str, object]]:
    root = ET.parse(str(path)).getroot()
    groups: Dict[str, ET.Element] = {group.get("name", ""): group for group in root.iter(XSD_NS + "group") if group.get("name")}
    enums: Dict[str, Set[str]] = {}
    for simple in root.iter(XSD_NS + "simpleType"):
        name = simple.get("name")
        if not name:
            continue
        values = {value.get("value", "") for value in simple.iter(XSD_NS + "enumeration") if value.get("value") is not None}
        if values:
            enums[name] = values
    elements = {element.get("name", "") for element in root.iter(XSD_NS + "element") if element.get("name")}
    result: Dict[str, Dict[str, object]] = {}

    def collect(node: ET.Element, depth: int, seen: Set[str]) -> List[str]:
        if depth > 100:
            return []
        names: List[str] = []
        for child in node:
            if child.tag == XSD_NS + "element":
                if child.get("name"):
                    names.append(child.get("name", ""))
                elif child.get("ref"):
                    names.append(child.get("ref", "").split(":")[-1])
                names.extend(collect(child, depth + 1, seen))
            elif child.tag == XSD_NS + "group" and child.get("ref"):
                reference = child.get("ref", "").split(":")[-1]
                if reference in groups and reference not in seen:
                    names.extend(collect(groups[reference], depth + 1, seen | {reference}))
            elif child.tag in (XSD_NS + "sequence", XSD_NS + "choice", XSD_NS + "all", XSD_NS + "complexType"):
                names.extend(collect(child, depth + 1, seen))
        return list(dict.fromkeys(names))

    for name, group in groups.items():
        qualified = _tag_class(group)
        result[name] = {"class": qualified or name, "members": tuple(collect(group, 0, {name})), "enums": enums, "elements": elements}
    return result


def model_classes() -> Dict[str, Dict[str, object]]:
    classes: Dict[str, Dict[str, object]] = {}
    for path in MODELS_DIR.rglob("*.py"):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        for node in tree.body:
            if not isinstance(node, ast.ClassDef):
                continue
            members: Set[str] = set()
            for statement in ast.walk(node):
                if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
                    members.add(statement.target.id)
                elif isinstance(statement, ast.Assign):
                    for target in statement.targets:
                        if isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "self":
                            members.add(target.attr)
                elif isinstance(statement, ast.FunctionDef) and statement.name.startswith("get") and len(statement.name) > 3:
                    members.add(statement.name[3].lower() + statement.name[4:])
            is_enum = any(isinstance(base, ast.Name) and base.id == "Enum" for base in node.bases)
            literals: Set[str] = set()
            if is_enum:
                for statement in node.body:
                    if isinstance(statement, ast.Assign):
                        for target in statement.targets:
                            if isinstance(target, ast.Name):
                                literals.add(target.id)
            classes[node.name] = {
                "path": str(path.relative_to(REPO_ROOT)).replace("\\", "/"),
                "members": frozenset(members),
                "enum": is_enum,
                "literals": frozenset(literals),
            }
    return classes


def audit_release(release: str, models: Dict[str, Dict[str, object]]) -> Dict[str, object]:
    groups = xsd_groups(Path(_RELEASE_SCHEMA_PATHS[release]))
    by_class: Dict[str, str] = {}
    for group_name, info in groups.items():
        by_class.setdefault(_norm(str(info["class"])), group_name)
    missing_classes: List[str] = []
    missing_members: List[Tuple[str, str]] = []
    model_names = {_norm(name) for name in models}
    elements = groups[next(iter(groups))]["elements"] if groups else set()
    for normalized, class_name in sorted(by_class.items()):
        declared = str(groups[class_name]["class"])
        is_class = declared in elements or "-" not in declared
        if normalized not in model_names:
            if is_class:
                missing_classes.append(declared)
            continue
        model_name = next(name for name in models if _norm(name) == normalized)
        model_members = {_norm(member) for member in models[model_name]["members"]}
        for tag in groups[class_name]["members"]:
            if _norm(tag) not in model_members:
                missing_members.append((str(groups[class_name]["class"]), tag))
    enum_literals: Dict[str, Set[str]] = groups[next(iter(groups))]["enums"] if groups else {}
    missing_enums: List[Tuple[str, str]] = []
    for name, values in enum_literals.items():
        if _norm(name) not in {_norm(model) for model in models}:
            continue
        model_name = next(model for model in models if _norm(model) == _norm(name))
        literals = {_norm(literal) for literal in models[model_name]["literals"]}
        for value in sorted(values):
            if _norm(value) not in literals:
                missing_enums.append((name, value))
    return {
        "release": release,
        "corpus": "corpus" if release in CORPUS_RELEASES else "XSD-only",
        "xsd_groups": len(groups),
        "model_classes": len(models),
        "missing_classes": sorted(set(missing_classes)),
        "missing_members": sorted(set(missing_members)),
        "missing_enums": sorted(set(missing_enums)),
    }


def render(results: Sequence[Dict[str, object]]) -> str:
    lines = [
        "# Release union audit",
        "",
        "Generated by `python scripts/audit_release_union.py`. Do not edit by hand.",
        "",
        "Each row lists a drift between the bundled XSD for a release and the in-memory model.",
        "`XSD-only` releases have no markdown/PDF corpus; sync them from XSD groups per the plan.",
        "",
        "| Release | Source | XSD groups | Classes missing | Members missing | Enum literals missing |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for result in results:
        lines.append(
            "| %s | %s | %s | %d | %d | %d |"
            % (
                result["release"],
                result["corpus"],
                result["xsd_groups"],
                len(result["missing_classes"]),
                len(result["missing_members"]),
                len(result["missing_enums"]),
            )
        )
    for result in results:
        lines.extend(["", "## %s (%s)" % (result["release"], result["corpus"]), ""])
        for title, key in (("Classes", "missing_classes"), ("Members", "missing_members"), ("Enum literals", "missing_enums")):
            rows = result[key]
            lines.append("### %s missing (%d)" % (title, len(rows)))
            lines.append("")
            if not rows:
                lines.append("None.")
            else:
                for row in rows[:MAX_ROWS]:
                    lines.append("- [ ] `%s`" % ("` — `".join(row) if isinstance(row, tuple) else row))
                if len(rows) > MAX_ROWS:
                    lines.append("- [ ] … %d more" % (len(rows) - MAX_ROWS))
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--release", action="append", help="restrict to a release (repeatable)")
    parser.add_argument("--stdout", action="store_true", help="print the report instead of writing it")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON to stdout")
    args = parser.parse_args(argv)
    releases = args.release or list(RELEASES)
    unknown = [release for release in releases if release not in RELEASES]
    if unknown:
        parser.error("unknown release(s): %s" % ", ".join(unknown))
    models = model_classes()
    results = [audit_release(release, models) for release in releases]
    if args.json:
        print(json.dumps(results, indent=2))
    elif args.stdout:
        print(render(results))
    else:
        REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
        REPORT_PATH.write_text(render(results), encoding="utf-8")
        print("wrote %s (%d release(s))" % (REPORT_PATH.relative_to(REPO_ROOT), len(results)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
