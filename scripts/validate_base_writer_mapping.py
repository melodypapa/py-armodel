"""Validate the BaseARXMLWriterR4x mapping document against the current code and XSDs."""

import argparse
import ast
import difflib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import analyze_base_arxml_writer_r4x as analyzer  # noqa: E402
from generate_version_writer_overrides import _subelement_target  # noqa: E402

from armodel.release import RELEASE_XSD_MAPPINGS, RELEASES  # noqa: E402

DOC_PATH = REPO_ROOT / "docs/plan/writer/base-arxml-writer-r4x-method-xsd-mapping.md"
BASE_PATH = REPO_ROOT / "src/armodel/writer/base_arxml_writer_r4x.py"
SCHEMAS_ROOT = REPO_ROOT / "src/armodel/validation/schemas"
XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
REVIEWED = {"writeCanNmEcu", "writeFlexrayNmEcu", "writeUdpNmEcu", "setCanControllerConfiguration"}
VERSION_WRITERS = (
    ("R4.3.1", REPO_ROOT / "src/armodel/writer/arxml_writer_r4_3_1.py"),
    ("R23-11", REPO_ROOT / "src/armodel/writer/arxml_writer_r23_11.py"),
)


def _xsd_version_maps() -> Tuple[Dict[str, List[str]], Dict[str, List[str]]]:
    group_versions: Dict[str, List[str]] = {}
    element_versions: Dict[str, List[str]] = {}
    for release in RELEASES:
        xsd = RELEASE_XSD_MAPPINGS[release]
        directory = SCHEMAS_ROOT / (release if release.startswith("R") else "R" + release)
        path = directory / xsd
        if not path.exists():
            # The 3.2.3 mapping spells `autosar.xsd` but the bundled file is
            # `AUTOSAR.xsd`; macOS hides the mismatch, Linux does not.
            matches = [candidate for candidate in directory.glob("*.xsd") if candidate.name.lower() == xsd.lower()]
            if not matches:
                continue
            path = matches[0]
        for node in ET.parse(str(path)).getroot().iter():
            name = node.get("name")
            if not name:
                continue
            if node.tag in (XSD_NS + "group", XSD_NS + "element"):
                element_versions.setdefault(name, []).append(release)
            if node.tag == XSD_NS + "group":
                group_versions.setdefault(name, []).append(release)
    return group_versions, element_versions


def _class_of(name: str, normalized: Dict[str, str]) -> str:
    candidate = analyzer._class_of(name)
    if candidate and candidate.replace("-", "").upper() in normalized:
        return normalized[candidate.replace("-", "").upper()]
    return ""


def _overrides() -> Dict[str, Set[str]]:
    result: Dict[str, Set[str]] = {}
    for release, path in VERSION_WRITERS:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        result[release] = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    return result


def build_rows() -> List[Tuple[str, str, str, str, str]]:
    group_versions, element_versions = _xsd_version_maps()
    normalized = {group.replace("-", "").upper(): group for group in group_versions}
    tree = ast.parse(BASE_PATH.read_text(encoding="utf-8"))
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "BaseARXMLWriterR4x")
    overrides = _overrides()

    rows: List[Tuple[str, str, str, str, str]] = []
    for node in cls.body:
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith(("write", "set")):
            continue
        params = [arg.arg for arg in node.args.args if arg.arg != "self"]
        container = params[0] if params else None
        tags: Set[str] = set()
        for sub in ast.walk(node):
            if isinstance(sub, ast.Call):
                target = _subelement_target(sub)
                if target is not None and target[0] == container:
                    tags.add(target[1])
        group = _class_of(node.name, normalized)
        xsd_element = ", ".join("`%s`" % tag for tag in sorted(tags)) if tags else ("`%s` (group)" % group if group else "—")
        versions: Set[str] = set(element_versions.get(group, []))
        for tag in tags:
            versions |= set(element_versions.get(tag, []))
        versions |= set(group_versions.get(group, []))
        status = "base" + (" (reviewed exception)" if node.name in REVIEWED else "")
        extra = [release for release, names in overrides.items() if node.name in names]
        if extra:
            status += "; override in " + ", ".join(extra)
        rows.append(
            (
                xsd_element,
                "`%s()`" % node.name,
                "`%s`" % (analyzer._class_of(node.name) or "—"),
                ", ".join(sorted(versions, key=RELEASES.index)) if versions else "—",
                status,
            )
        )
    return rows


def render_document() -> str:
    rows = build_rows()
    lines = [
        "# BaseARXMLWriterR4x method / XSD element / model class mapping",
        "",
        "Generated 2026-12-20 from the current writer files and all bundled AUTOSAR XSDs.",
        "Releases without a bundled XSD (4.1.0, 4.3.0) are omitted from the Versions column.",
        "R25-11 is a COMPACT schema with elements only, so it is matched by element name.",
        "",
        "Column meanings:",
        "",
        "- **XSD element** — literal tag(s) the method emits on its element parameter. When the",
        "  method writes through a `key` argument instead, the matching XSD group is shown with",
        "  `(group)`.",
        "- **Method** — `write*` / `set*` method currently defined in `BaseARXMLWriterR4x`.",
        "- **Model class** — class named by the method suffix (`writeX` / `setX` writes class `X`).",
        "- **Versions** — releases whose XSD declares the class group or the emitted element, in",
        "  release order. R25-11 is matched by element name because its bundled schema is COMPACT.",
        "- **Status** — current placement and any release-specific override.",
        "",
        "| XSD element | Method | Model class | Versions | Status |",
        "|---|---|---|---|---|",
    ]
    lines += ["| %s | %s | %s | %s | %s |" % row for row in rows]
    lines += ["", "Total: %d methods." % len(rows), ""]
    return "\n".join(lines)


def validate(path: Path = DOC_PATH) -> Tuple[bool, str]:
    expected = render_document()
    actual = path.read_text(encoding="utf-8")
    if actual == expected:
        return True, "%s matches the current writers and XSDs (%d methods)." % (path, len(build_rows()))
    diff = list(difflib.unified_diff(actual.splitlines(), expected.splitlines(), fromfile=str(path), tofile="generated", n=1))
    return False, "\n".join(diff[:40])


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the document")
    parser.add_argument("--path", type=Path, default=DOC_PATH, help="document to validate")
    args = parser.parse_args(argv[1:])
    if args.write:
        args.path.write_text(render_document(), encoding="utf-8")
        print("wrote", args.path)
        return 0
    ok, message = validate(args.path)
    print(message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
