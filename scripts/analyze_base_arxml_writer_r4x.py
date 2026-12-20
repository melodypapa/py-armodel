"""Read-only analysis of which ARXMLWriter methods belong to the R4.0.3 writer base."""

import argparse
import ast
import importlib.util
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
WRITER_PATH = REPO_ROOT / "src/armodel/writer/base/arxml_writer.py"
BASE_PATH = REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
XSD_PATH = REPO_ROOT / "src/armodel/validation/schemas/R4.0.3/AUTOSAR_4-0-3.xsd"
GENERATOR_PATH = REPO_ROOT / "scripts/generate_version_writer_overrides.py"
XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
ROOTS = ("save", "writeARPackageElement", "writeARPackageElementRest", "writeDiagnosticElement")
SPECIAL = ("__init__", "save", "_validateDocument")


def _generator():
    spec = importlib.util.spec_from_file_location("version_overrides", str(GENERATOR_PATH))
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load %s" % GENERATOR_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["version_overrides"] = module
    spec.loader.exec_module(module)
    return module


def _r4_tags() -> Tuple[Set[str], Set[str]]:
    root = ET.parse(str(XSD_PATH)).getroot()
    tags: Set[str] = set()
    groups: Set[str] = set()
    for node in root.iter():
        name = node.get("name")
        if not name:
            continue
        if node.tag == XSD_NS + "group":
            groups.add(name)
        if node.tag in (XSD_NS + "element", XSD_NS + "group"):
            tags.add(name)
    return tags, groups


def _methods(source: str, class_name: str = "ARXMLWriter") -> Dict[str, ast.FunctionDef]:
    tree = ast.parse(source)
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == class_name)
    return {node.name: node for node in cls.body if isinstance(node, ast.FunctionDef)}


def _own_tags(function: ast.FunctionDef, generator) -> Set[str]:
    params = [arg.arg for arg in function.args.args if arg.arg != "self"]
    if not params:
        return set()
    container = params[0]
    tags: Set[str] = set()
    for node in ast.walk(function):
        if not isinstance(node, ast.Call):
            continue
        target = generator._subelement_target(node)
        if target is not None and target[0] == container:
            tags.add(target[1])
    return tags


def _calls(function: ast.FunctionDef) -> Set[str]:
    return {
        node.func.attr for node in ast.walk(function) if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "self"
    }


def _class_of(name: str) -> Optional[str]:
    if name.startswith("write"):
        return name[len("write") :]
    if name.startswith("set"):
        return name[len("set") :]
    return None


def _is_class(name: str, normalized_groups: Set[str]) -> bool:
    class_name = _class_of(name)
    return class_name is not None and class_name.upper() in normalized_groups


def selection() -> Tuple[List[str], List[str]]:
    methods = _methods(WRITER_PATH.read_text(encoding="utf-8"))
    tags, groups = _r4_tags()
    normalized = {group.replace("-", "").upper() for group in groups}
    generator = _generator()

    def qualifies(name: str) -> bool:
        own = _own_tags(methods[name], generator)
        return bool(own & tags) or _is_class(name, normalized) or not own

    called: Set[str] = set()
    for function in methods.values():
        called |= _calls(function)

    reached: Set[str] = {name for name in ROOTS if name in methods}
    stack = list(reached)

    def walk() -> None:
        while stack:
            name = stack.pop()
            for callee in _calls(methods[name]):
                if callee in methods and callee not in reached:
                    reached.add(callee)
                    if qualifies(callee):
                        stack.append(callee)

    walk()
    for name in methods:
        if name not in called and _is_class(name, normalized) and name not in reached:
            reached.add(name)
            stack.append(name)
    walk()

    move = [name for name in methods if name in reached and name not in SPECIAL and (qualifies(name) or name in ROOTS)]
    stay = [name for name in methods if name not in move]
    return move, stay


def _reason(name: str, methods, tags, normalized, generator) -> str:
    if name in ROOTS:
        return "dispatcher"
    own = _own_tags(methods[name], generator)
    if own & tags:
        return "element"
    if _is_class(name, normalized):
        return "class"
    return "helper"


def _report(move: List[str], stay: List[str]) -> None:
    methods = _methods(WRITER_PATH.read_text(encoding="utf-8"))
    tags, groups = _r4_tags()
    normalized = {group.replace("-", "").upper() for group in groups}
    generator = _generator()
    reasons: Dict[str, int] = {}
    for name in move:
        reason = _reason(name, methods, tags, normalized, generator)
        reasons[reason] = reasons.get(reason, 0) + 1
    class_stay = [name for name in stay if _is_class(name, normalized)]
    mixed = [name for name in move if _own_tags(methods[name], generator) & tags and not _is_class(name, normalized)]
    print("methods: %d  move: %d  stay: %d (+3 special)" % (len(methods), len(move), len(stay)))
    print("move by reason: %s" % reasons)
    print("review A - class-qualified but staying (%d): %s" % (len(class_stay), ", ".join(class_stay)))
    print("review B - 4.0.3 element with no 4.0.3 class (%d): %s" % (len(mixed), ", ".join(mixed[:20])))


def _against(ref: str) -> int:
    source = subprocess.check_output(
        ["git", "show", "%s:src/armodel/writer/base/arxml_writer.py" % ref],
        cwd=str(REPO_ROOT),
        text=True,
    )
    tags, groups = _r4_tags()
    normalized = {group.replace("-", "").upper() for group in groups}
    generator = _generator()
    old_methods = _methods(source)
    called: Set[str] = set()
    for function in old_methods.values():
        called |= _calls(function)
    reached: Set[str] = {name for name in ROOTS if name in old_methods}
    stack = list(reached)

    def qualifies(name: str) -> bool:
        own = _own_tags(old_methods[name], generator)
        return bool(own & tags) or _is_class(name, normalized) or not own

    def walk() -> None:
        while stack:
            name = stack.pop()
            for callee in _calls(old_methods[name]):
                if callee in old_methods and callee not in reached:
                    reached.add(callee)
                    if qualifies(callee):
                        stack.append(callee)

    walk()
    for name in old_methods:
        if name not in called and _is_class(name, normalized) and name not in reached:
            reached.add(name)
            stack.append(name)
    walk()
    old_move = {name for name in old_methods if name in reached and name not in SPECIAL and (qualifies(name) or name in ROOTS)}

    current_writer = set(_methods(WRITER_PATH.read_text(encoding="utf-8")))
    current_base = set(_methods(BASE_PATH.read_text(encoding="utf-8"), "BaseARXMLWriterR4x")) if BASE_PATH.exists() else set()
    still_in_writer = sorted(old_move & current_writer)
    wrongly_in_base = sorted(current_base - old_move)
    print("ref %s selects %d methods" % (ref, len(old_move)))
    print("selected by ref but still in ARXMLWriter (%d): %s" % (len(still_in_writer), ", ".join(still_in_writer)))
    print("in BaseARXMLWriterR4x but not selected by ref (%d): %s" % (len(wrongly_in_base), ", ".join(wrongly_in_base)))
    return 0


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", choices=("move", "stay"))
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--against", metavar="GIT-REF")
    args = parser.parse_args(argv[1:])
    if args.against:
        return _against(args.against)
    move, stay = selection()
    if args.list == "move":
        print("\n".join(move))
    elif args.list == "stay":
        print("\n".join(stay))
    elif args.json:
        print(json.dumps({"move": move, "stay": stay}, indent=2))
    else:
        _report(move, stay)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
