"""Generate and validate the combined ARXML writer model checklist."""

import argparse
import ast
import difflib
import functools
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import analyze_base_arxml_writer_r4x as analyzer  # noqa: E402
from generate_version_writer_overrides import _subelement_target  # noqa: E402

from armodel.release import AUTOSARRelease  # noqa: E402

DOC_PATH = REPO_ROOT / "docs/plan/writer/base-arxml-writer-r4x-model-checklist.md"
BASE_PATH = REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
LEGACY_PATH = REPO_ROOT / "src/armodel/writer/legacy/base_arxml_writer_legacy.py"
OLD_PATH = REPO_ROOT / "src/armodel/writer/base/arxml_writer.py"
SCHEMAS_ROOT = REPO_ROOT / "src/armodel/validation/schemas"
MODELS_ROOT = REPO_ROOT / "src/armodel/models"
XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
REVIEWED = {
    "writeCanNmEcu",
    "writeFlexrayNmEcu",
    "writeUdpNmEcu",
    "setCanControllerConfiguration",
    "writeClientServerToSignalGroupMapping",
    "writeApplicationErrorMapping",
    "writeIdentifiable",
    "writeSdgCaption",
    "writeHwElement",
    "writeARPackage",
    "writeARPackages",
}
NON_MODEL_TYPES = {"ET", "Element", "Optional", "List", "Dict", "Set", "Tuple", "Type", "Union", "Any", "Callable"}
REFERENCE_TYPES = {"Ref", "RefType", "TRefType"}
SPEC_VERIFIED = re.compile(r"#\s*Spec verified:\s*([A-Za-z0-9.\-]+)")
CHECKLIST_RELEASE = re.compile(r"\[[x —-]\]\s+writer\s+([A-Za-z0-9.\-]+)\s*$")


def _xsd_path(release: str) -> Optional[Path]:
    directory = SCHEMAS_ROOT / (release if release.startswith("R") else "R" + release)
    path = directory / AUTOSARRelease.RELEASE_XSD_MAPPINGS[release]
    if path.exists():
        return path
    matches = [candidate for candidate in directory.glob("*.xsd") if candidate.name.lower() == AUTOSARRelease.RELEASE_XSD_MAPPINGS[release].lower()]
    if matches:
        return matches[0]
    plain = [candidate for candidate in sorted(directory.glob("*.xsd")) if not candidate.stem.upper().endswith(("_COMPACT", "_STRICT", "_STRICT_COMPACT", "_PRIMITIVE_TEST"))]
    return plain[0] if len(plain) == 1 else None


@functools.lru_cache(maxsize=None)
def _xsd_maps() -> Tuple[Dict[str, List[str]], Dict[str, List[str]], Set[str]]:
    groups: Dict[str, List[str]] = {}
    elements: Dict[str, List[str]] = {}
    r403_groups: Set[str] = set()
    for release in AUTOSARRelease.RELEASES:
        path = _xsd_path(release)
        if path is None:
            continue
        for node in ET.parse(str(path)).getroot().iter():
            name = node.get("name")
            if not name:
                continue
            if node.tag in (XSD_NS + "group", XSD_NS + "element"):
                elements.setdefault(name, []).append(release)
            if node.tag == XSD_NS + "group":
                groups.setdefault(name, []).append(release)
                if release == "4.0.3":
                    r403_groups.add(name)
    return groups, elements, r403_groups


def _canonical_release(token: str) -> str:
    if token in AUTOSARRelease.RELEASES:
        return token
    if token.startswith("R") and token[1:] in AUTOSARRelease.RELEASES:
        return token[1:]
    if "R" + token in AUTOSARRelease.RELEASES:
        return "R" + token
    return token


def _release_sort_key(token: str) -> Tuple[int, str]:
    canonical = _canonical_release(token)
    return (AUTOSARRelease.RELEASES.index(canonical) if canonical in AUTOSARRelease.RELEASES else len(AUTOSARRelease.RELEASES), token)


@functools.lru_cache(maxsize=None)
def _model_versions() -> Dict[str, Set[str]]:
    """Collect release tokens from the model class parity checklists."""
    result: Dict[str, Set[str]] = {}
    for path in MODELS_ROOT.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        try:
            tree = ast.parse(text)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            versions: Set[str] = set()
            for line in lines[node.lineno - 1 : node.end_lineno or node.lineno]:
                match = SPEC_VERIFIED.search(line)
                if match:
                    versions.add(match.group(1))
                match = CHECKLIST_RELEASE.search(line)
                if match:
                    versions.add(match.group(1))
            if versions:
                result.setdefault(node.name, set()).update(versions)
    return result


def _model_class(node: ast.FunctionDef) -> str:
    """Prefer the instance parameter's annotation; keep Ref/RefType as reference types."""
    fallback = analyzer._class_of(node.name) or "—"
    for arg in reversed(node.args.args):
        if arg.annotation is None:
            continue
        names = [child.id for child in ast.walk(arg.annotation) if isinstance(child, ast.Name) and child.id[:1].isupper()]
        candidates = [name for name in names if name not in NON_MODEL_TYPES]
        if not candidates:
            continue
        references = [name for name in candidates if name in REFERENCE_TYPES]
        return (references or candidates)[0]
    return fallback


def _writer_methods(path: Path, class_name: str) -> Dict[str, ast.FunctionDef]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == class_name)
    return {node.name: node for node in cls.body if isinstance(node, ast.FunctionDef) and node.name.startswith(("write", "set"))}


def _leaf_writer_paths() -> List[Path]:
    paths: List[Path] = []
    for directory in ("legacy", "r4x"):
        paths += sorted((REPO_ROOT / "src/armodel/writer" / directory).glob("arxml_writer_*.py"))
    return paths


def _leaf_method_definitions(name: str) -> List[ast.FunctionDef]:
    """Real (non-suppression) definitions of `name` in release leaf writers."""
    found: List[ast.FunctionDef] = []
    for path in _leaf_writer_paths():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for cls in tree.body:
            if not isinstance(cls, ast.ClassDef):
                continue
            for node in cls.body:
                if isinstance(node, ast.FunctionDef) and node.name == name and not _is_suppression(node):
                    found.append(node)
    return found


def _is_suppression(node: ast.FunctionDef) -> bool:
    calls = [n for n in ast.walk(node) if isinstance(n, ast.Call)]
    if not any(isinstance(c.func, ast.Attribute) and c.func.attr == "notImplemented" for c in calls):
        return False
    return not any(isinstance(c.func, ast.Attribute) and (c.func.attr == "SubElement" or c.func.attr.startswith(("setChildElement", "write"))) for c in calls)


def _fixed_tag_keys(targets: Dict[str, int]) -> Dict[str, str]:
    """Recover tags for keyed helpers whose `key` is one literal at every call site."""
    literal: Dict[str, Set[str]] = {name: set() for name in targets}
    dynamic: Set[str] = set()
    for path in REPO_ROOT.rglob("*.py"):
        if any(part in (".venv", "build", ".git", "__pycache__") for part in path.parts):
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, SyntaxError):
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func = node.func
            called = func.attr if isinstance(func, ast.Attribute) else (func.id if isinstance(func, ast.Name) else None)
            if called not in targets:
                continue
            pos = targets[called]
            value = node.args[pos] if pos < len(node.args) else None
            if value is None:
                value = next((kw.value for kw in node.keywords if kw.arg == "key"), None)
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                literal[called].add(value.value)
            else:
                dynamic.add(called)
    return {name: next(iter(tags)) for name, tags in literal.items() if name not in dynamic and len(tags) == 1}


@functools.lru_cache(maxsize=1)
def build_rows() -> List[Tuple[str, str, str, str, str, str]]:
    groups, elements, r403_groups = _xsd_maps()
    normalized = {group.replace("-", "").upper(): group for group in r403_groups}
    model_versions = _model_versions()
    base_methods = _writer_methods(BASE_PATH, "BaseARXMLWriterR4x")
    r3_methods = _writer_methods(LEGACY_PATH, "BaseARXMLWriterLegacy")
    old_methods = _writer_methods(OLD_PATH, "ARXMLWriter")
    all_methods = {**old_methods, **r3_methods, **base_methods}
    keyed_targets = {
        name: [arg.arg for arg in node.args.args if arg.arg != "self"].index("key") for name, node in all_methods.items() if "key" in [arg.arg for arg in node.args.args if arg.arg != "self"]
    }
    fixed_tags = _fixed_tag_keys(keyed_targets)

    rows: List[Tuple[str, str, str, str, str, str]] = []
    for name in sorted(all_methods):
        base_node = all_methods[name]
        shared_real = [methods[name] for methods in (base_methods, r3_methods, old_methods) if name in methods and not _is_suppression(methods[name])]
        leaf_real = _leaf_method_definitions(name)
        node = shared_real[0] if shared_real else (leaf_real[0] if leaf_real else base_node)
        params = [arg.arg for arg in node.args.args if arg.arg != "self"]
        container = params[0] if params else None
        tags: Set[str] = {fixed_tags[name]} if name in fixed_tags else set()
        for sub in ast.walk(node):
            if isinstance(sub, ast.Call):
                target = _subelement_target(sub)
                if target is not None and target[0] == container:
                    tags.add(target[1])
        candidate = analyzer._class_of(name)
        group = normalized.get(candidate.replace("-", "").upper(), "") if candidate else ""
        xsd_element = ", ".join("`%s`" % tag for tag in sorted(tags)) if tags else ("`%s` (group)" % group if group else "—")

        versions: Set[str] = set(model_versions.get(candidate or "", set()))

        xsd_releases: Set[str] = set(groups.get(group, [])) | set(elements.get(group, []))
        for tag in tags:
            xsd_releases |= set(elements.get(tag, []))
        min_xsd = sorted(xsd_releases, key=_release_sort_key)[0] if xsd_releases else "—"

        locations = len(shared_real)
        additive_opt_in = locations == 0 and bool(leaf_real) and _is_suppression(base_node)
        if name in REVIEWED:
            status = "other"
        elif locations == 1 or additive_opt_in:
            status = "correct"
        else:
            status = "incorrect"

        rows.append(
            (
                xsd_element,
                "`%s()`" % name,
                "`%s`" % _model_class(node),
                ", ".join(sorted(versions, key=_release_sort_key)) if versions else "—",
                min_xsd,
                status,
            )
        )
    return rows


def render_document() -> str:
    rows = build_rows()
    counts: Dict[str, int] = {}
    for row in rows:
        counts[row[5]] = counts.get(row[5], 0) + 1
    lines = [
        "# ARXML writer model checklist (AUTOSAR 3.x / 4.0.3)",
        "",
        "Generated by `scripts/generate_writer_checklist.py` from the current writer files,",
        "the model class parity checklists and the bundled XSDs. Do not edit by hand; run the",
        "script with `--write` instead.",
        "",
        "Status values:",
        "",
        "- `correct` — the method is defined in exactly one writer file: shared, all-version and",
        "  later-4.x writers in `ARXMLWriter`, 2.x/3.x-only writers in `BaseARXMLWriterLegacy`, and",
        "  4.0.3→R26-11 writers in `BaseARXMLWriterR4x`; or it is additive opt-in, with a raising",
        "  contract stub in the unsupported base and real bodies only in XSD-active release leaves.",
        "- `incorrect` — the method is missing or defined in more than one writer file.",
        "- `other` — a reviewed exception moved to the base by request.",
        "",
        "Versions come from the model class parity checklists: the `# Spec verified:` stamp and",
        "the trailing release token on each method line. All releases found for a class are",
        "listed (for example `R4.3.1, R23-11`). A class with no checklist version shows `—`.",
        "",
        "Model class comes from the instance parameter's type annotation, falling back to the",
        "method-name suffix when no annotation names a class. `Ref` and `RefType` are kept as",
        "special reference types rather than being replaced by a guessed model class.",
        "",
        "`Minimum XSD release` is the earliest bundled XSD that declares the emitted element or",
        "the class group. It is independent of the model checklist version: `XcpPdu` is stamped",
        "`R4.1.3` in the model, but `XCP-PDU` is already in the 4.0.3 XSD.",
        "",
        "## Summary",
        "",
        "| Item | Count |",
        "|---|---:|",
        "| Writer methods checked | %d |" % len(rows),
    ]
    for status in ("correct", "incorrect", "other"):
        lines.append("| `%s` | %d |" % (status, counts.get(status, 0)))
    lines += [
        "",
        "## Model checklist",
        "",
        "| XSD element | Method | Model class | Versions | Minimum XSD release | Status |",
        "|---|---|---|---|---|---|",
    ]
    lines += ["| %s | %s | %s | %s | %s | %s |" % row for row in rows]
    lines += ["", ""]
    return "\n".join(lines)


def validate(path: Path = DOC_PATH) -> Tuple[bool, str]:
    expected = render_document()
    actual = path.read_text(encoding="utf-8")
    if actual == expected:
        return True, "%s matches (%d methods)." % (path, len(build_rows()))
    diff = list(difflib.unified_diff(actual.splitlines(), expected.splitlines(), fromfile=str(path), tofile="generated", n=1))
    return False, "\n".join(diff[:40])


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the document")
    parser.add_argument("--path", type=Path, default=DOC_PATH, help="document to validate")
    args = parser.parse_args(argv[1:])
    if args.write:
        args.path.parent.mkdir(parents=True, exist_ok=True)
        args.path.write_text(render_document(), encoding="utf-8")
        print("wrote", args.path)
        return 0
    ok, message = validate(args.path)
    print(message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
