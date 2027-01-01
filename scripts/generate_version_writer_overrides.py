#!/usr/bin/env python3
"""Generate release-specific ``write<ClassName>`` overrides for the version writers.

Each release shares one model and one base writer.  A member that the XSD group of
the class declares in one release but marks ``atp.Status="removed"`` in the other
must not be emitted by that release's writer.  This script analyses the XSD groups
and the base writer, then copies every affected base method into the version writer
subclass with the offending emission statements removed (and the class-element
creation line plus docstring preserved).  The generated overrides never call
``super()`` and never filter an already-written subtree.

Usage::

    python scripts/generate_version_writer_overrides.py --check
    python scripts/generate_version_writer_overrides.py --write
"""

import ast
import copy
import functools
import importlib.util
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

try:  # Python 3.9+
    from ast import unparse as _unparse
except ImportError:  # Python 3.8
    from astunparse import unparse as _unparse  # type: ignore[import-not-found]

REPO_ROOT = Path(__file__).resolve().parents[1]
BASE_WRITER = REPO_ROOT / "src/armodel/writer/base/arxml_writer.py"
BASE_WRITER_R4X = REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
LEAF_WRITER_GLOBS = (
    REPO_ROOT / "src/armodel/writer/r4x/arxml_writer_*.py",
    REPO_ROOT / "src/armodel/writer/legacy/arxml_writer_*.py",
)
VERSION_WRITERS: Dict[str, Path] = {
    "R4.3.1": REPO_ROOT / "src/armodel/writer/r4x/arxml_writer_r4_3_1.py",
    "R23-11": REPO_ROOT / "src/armodel/writer/r4x/arxml_writer_r23_11.py",
}
RELEASE_XSDS: Dict[str, Path] = {
    "R4.3.1": REPO_ROOT / "src/armodel/validation/schemas/R4.3.1/AUTOSAR_00044.xsd",
    "R23-11": REPO_ROOT / "src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd",
}
AUDIT_MODULE = REPO_ROOT / ".agents/skills/sync-autosar-class/audit_class.py"

BEGIN_MARKER = "# BEGIN GENERATED VERSION OVERRIDES"
END_MARKER = "# END GENERATED VERSION OVERRIDES"
BLACK_LINE_LENGTH = 200

XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
HEADER_CALLS = {
    "writeARObject",
    "writeIdentifiable",
    "writeARElement",
    "writeReferrable",
    "writeMultilanguageReferrable",
    "writeMultiLanguageReferrable",
    "writePackageableElement",
}
# The base writer already emits these members; the generated override must keep
# them (they are valid in R4.3.1).  The mapping records the release-only tags the
# R4.3.1 writer owns so the check below can flag a future base-writer regression.
R4_ONLY_MEMBERS: Dict[str, Tuple[str, ...]] = {
    "DataMapping": ("COMMUNICATION-DIRECTION", "EVENT-GROUP-REFS", "EVENT-HANDLER-REFS", "SERVICE-INSTANCE-REFS"),
    "UdpNmEcu": ("NM-SYNCHRONIZATION-POINT-ENABLED",),
    "SwcInternalBehavior": ("HANDLE-TERMINATION-AND-RESTART",),
    "DiagnosticRoutineNeeds": ("RID-NUMBER",),
    "DiagnosticValueNeeds": ("DID-NUMBER",),
    "DiagnosticEventInfoNeeds": ("DTC-KIND",),
}
# Methods already hand-written outside the generated section.  They implement the
# R4.3.1-only members that the base writer does not emit, so the generator must not
# duplicate them.
MANUAL_OVERRIDES: Dict[str, Set[str]] = {
    "R4.3.1": {
        "DataPrototypeWithApplicationDataTypeInSystemRef",
        "ImplementationDataTypeElementInSystemRef",
        "DiagnosticEventNeeds",
        "SignalServiceTranslationPropsSet",
        "TopicContent",
        "CouplingPort",
        "GlobalTimeGateway",
        "UserDefinedCommunicationController",
        "Collection",
    },
    "R23-11": {
        "DataPrototypeTransformationProps",
        "DataPrototypeWithApplicationDataTypeInSystemRef",
        "ImplementationDataTypeElementInSystemRef",
        "EcucConfigurationClassAffection",
        "ClientServerToSignalGroupMapping",
        "HwPin",
        "UserDefinedCommunicationController",
    },
}
# Class name -> XSD group holding the members emitted on the class element, for
# classes whose content group is NOT the group sharing the class name (e.g. the
# CommunicationController group is the VARIANTS wrapper while the members live in
# COMMUNICATION-CONTROLLER-CONTENT).  Mapping by name alone would drop legal tags.
CLASS_GROUP_OVERRIDES: Dict[str, str] = {
    "CommunicationController": "COMMUNICATION-CONTROLLER-CONTENT",
}


def _is_removed(element: ET.Element) -> bool:
    for appinfo in element.findall(XSD_NS + "annotation/" + XSD_NS + "appinfo"):
        if 'atp.Status="removed"' in (appinfo.text or ""):
            return True
    return False


@functools.lru_cache(maxsize=None)
def load_group_definitions(xsd_path: Path) -> Dict[str, List[str]]:
    """Map every XSD group name to the element names reachable through nested sequences, choices and group references, dropping removed members."""
    root = ET.parse(str(xsd_path)).getroot()
    groups: Dict[str, ET.Element] = {group.get("name", ""): group for group in root.iter(XSD_NS + "group") if group.get("name")}

    def collect(node: ET.Element, depth: int, seen: Set[str]) -> List[str]:
        names: List[str] = []
        if depth > 100:
            raise RuntimeError("XSD group nesting deeper than 100 levels")
        for child in node:
            if child.tag == XSD_NS + "element":
                if child.get("name"):
                    if not _is_removed(child):
                        names.append(child.get("name", ""))
                elif child.get("ref"):
                    names.append(child.get("ref", "").split(":")[-1])
            elif child.tag == XSD_NS + "group" and child.get("ref"):
                reference = child.get("ref", "").split(":")[-1]
                if reference in groups and reference not in seen:
                    names.extend(collect(groups[reference], depth + 1, seen | {reference}))
            elif child.tag in (XSD_NS + "sequence", XSD_NS + "choice", XSD_NS + "all"):
                names.extend(collect(child, depth + 1, seen))
        return list(dict.fromkeys(names))

    return {name: collect(group, 0, {name}) for name, group in groups.items()}


@functools.lru_cache(maxsize=None)
def load_class_definitions(xsd_path: Path) -> Dict[str, List[str]]:
    """Map every complexType (and fallback group) name to the element names emitted on the class element, including inherited group sequences."""
    groups = load_group_definitions(xsd_path)
    root = ET.parse(str(xsd_path)).getroot()
    definitions: Dict[str, List[str]] = dict(groups)

    def collect(node: ET.Element, seen: Set[str]) -> List[str]:
        names: List[str] = []
        for child in node:
            if child.tag == XSD_NS + "element":
                if child.get("name"):
                    if not _is_removed(child):
                        names.append(child.get("name", ""))
                elif child.get("ref"):
                    names.append(child.get("ref", "").split(":")[-1])
            elif child.tag == XSD_NS + "group" and child.get("ref"):
                reference = child.get("ref", "").split(":")[-1]
                if reference in groups and reference not in seen:
                    names.extend(groups[reference])
            elif child.tag in (XSD_NS + "sequence", XSD_NS + "choice", XSD_NS + "all", XSD_NS + "complexContent", XSD_NS + "extension"):
                names.extend(collect(child, seen))
        return names

    for complex_type in root.iter(XSD_NS + "complexType"):
        name = complex_type.get("name")
        if not name:
            continue
        members: List[str] = []
        for child in complex_type:
            if child.tag in (XSD_NS + "sequence", XSD_NS + "choice", XSD_NS + "all", XSD_NS + "complexContent"):
                members.extend(collect(child, set()))
        definitions[name] = list(dict.fromkeys(members))
    return definitions


def class_to_group_map(groups: Dict[str, Dict[str, List[str]]]) -> Dict[str, str]:
    """Map ``CamelCase`` class names to SCREAMING-KEBAB groups present in both releases."""
    normalized: Dict[str, Set[str]] = {}
    for release_groups in groups.values():
        for name in release_groups:
            normalized.setdefault(name.replace("-", ""), set()).add(name)
    amap: Dict[str, str] = {}
    for key, names in normalized.items():
        shared = [name for name in names if name in groups["R4.3.1"] and name in groups["R23-11"]]
        if len(shared) == 1:
            amap[key] = shared[0]
    return amap


def _audit_module():
    spec = importlib.util.spec_from_file_location("audit_class", str(AUDIT_MODULE))
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load %s" % AUDIT_MODULE)
    module = importlib.util.module_from_spec(spec)
    sys.modules["audit_class"] = module
    spec.loader.exec_module(module)
    return module


def _parameters(body: List[str]) -> List[str]:
    match = re.match(r"\s*def \w+\(\s*self\s*,\s*(.*?)\):", body[0])
    if not match:
        return ["element"]
    names: List[str] = []
    depth = 0
    current = ""
    for char in match.group(1):
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
        if char == "," and depth == 0:
            names.append(current.strip().split(":")[0].strip())
            current = ""
        else:
            current += char
    if current.strip():
        names.append(current.strip().split(":")[0].strip())
    return names


def _class_element(body: List[str], class_tag: str) -> Tuple[Optional[str], int]:
    """Variable holding the class element and the index of its creation statement."""
    parameters = _parameters(body)
    literal_assignments: List[Tuple[int, str, str]] = []
    for index, line in enumerate(body):
        match = re.search(r'(\w+)\s*=\s*ET\.SubElement\(\s*(\w+)\s*,\s*"([A-Z][A-Z0-9-]*)"', line)
        if match and match.group(2) in parameters:
            literal_assignments.append((index, match.group(1), match.group(3)))
    for index, variable, tag in literal_assignments:
        if tag == class_tag:
            return variable, index
    for line in body:
        match = re.search(r"self\.(\w+)\(\s*(\w+)\s*,", line)
        if match and match.group(1) in HEADER_CALLS:
            return match.group(2), -1
    for index, line in enumerate(body):
        match = re.search(r"(\w+)\s*=\s*ET\.SubElement\(\s*(\w+)\s*,\s*(\w+)\s*\)", line)
        if match and match.group(2) in parameters and match.group(3) in parameters:
            return match.group(1), index
    return (parameters[0] if parameters else None), -1


def _base_tree() -> ast.Module:
    source = "\n".join(path.read_text() for path in (BASE_WRITER, BASE_WRITER_R4X))
    return ast.parse(source)


_BASE_FUNCTIONS: Optional[Dict[str, ast.FunctionDef]] = None


def _base_functions() -> Dict[str, ast.FunctionDef]:
    global _BASE_FUNCTIONS
    if _BASE_FUNCTIONS is None:
        functions: Dict[str, ast.FunctionDef] = {}
        for path in (BASE_WRITER, BASE_WRITER_R4X):
            for node in ast.walk(ast.parse(path.read_text())):
                if isinstance(node, ast.FunctionDef):
                    functions[node.name] = node
        _BASE_FUNCTIONS = functions
    return _BASE_FUNCTIONS


_LEAF_FUNCTIONS: Optional[Dict[str, ast.FunctionDef]] = None


def _is_suppression_def(function: ast.FunctionDef) -> bool:
    """A raising contract stub (Rule 0039.3) — emits nothing and delegates no tags."""
    return (
        len(function.body) == 1
        and isinstance(function.body[0], ast.Expr)
        and isinstance(function.body[0].value, ast.Call)
        and isinstance(function.body[0].value.func, ast.Attribute)
        and function.body[0].value.func.attr == "notImplemented"
    )


def _leaf_functions() -> Dict[str, ast.FunctionDef]:
    global _LEAF_FUNCTIONS
    if _LEAF_FUNCTIONS is None:
        functions: Dict[str, ast.FunctionDef] = {}
        for pattern in LEAF_WRITER_GLOBS:
            for path in sorted(REPO_ROOT.glob(str(pattern.relative_to(REPO_ROOT)))):
                for node in ast.walk(ast.parse(path.read_text())):
                    if isinstance(node, ast.FunctionDef) and (node.name not in functions or _is_suppression_def(functions[node.name])):
                        functions[node.name] = node
        _LEAF_FUNCTIONS = functions
    return _LEAF_FUNCTIONS


def _writer_function(name: str) -> Optional[ast.FunctionDef]:
    """The method definition whose emission set represents the class: the base body when it
    is a real body, else the release leaves' real body (additive single-body placement)."""
    function = _base_functions().get(name)
    if function is not None and not _is_suppression_def(function):
        return function
    leaf = _leaf_functions().get(name)
    if leaf is not None and not _is_suppression_def(leaf):
        return leaf
    return function


def _statement_call(statement: ast.stmt) -> Optional[ast.Call]:
    if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
        return statement.value
    if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Call):
        return statement.value
    return None


def _writes_directly_on_container(function: ast.FunctionDef) -> bool:
    params = [arg.arg for arg in function.args.args if arg.arg != "self"]
    if not params:
        return False
    container = params[0]
    for node in ast.walk(function):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "self":
            if node.args and isinstance(node.args[0], ast.Name) and node.args[0].id == container:
                return True
    return False


def _writes_header(function: ast.FunctionDef, seen: Optional[Set[str]] = None) -> bool:
    if seen is None:
        seen = set()
    params = [arg.arg for arg in function.args.args if arg.arg != "self"]
    if not params:
        return False
    container = params[0]
    for node in ast.walk(function):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "self":
            if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id != container:
                continue
            attr = node.func.attr
            if attr in HEADER_CALLS or attr == "setShortName":
                return True
            helper = _writer_function(attr)
            if helper is not None and attr not in seen and _writes_header(helper, seen | {attr}):
                return True
    return False


def _helper_call(call: ast.Call, class_name: str, container: Optional[str], allow_content: bool = False) -> Optional[str]:
    func = call.func
    if not isinstance(func, ast.Attribute) or not isinstance(func.value, ast.Name) or func.value.id != "self":
        return None
    if not call.args or not isinstance(call.args[0], ast.Name) or call.args[0].id != container:
        return None
    if func.attr.startswith("write" + class_name) or func.attr.startswith("set" + class_name):
        return func.attr
    if allow_content:
        helper = _writer_function(func.attr)
        if helper is not None and _writes_directly_on_container(helper):
            return func.attr
    return None


_SHARED_WRITER_HELPERS = frozenset({"writeIdentifiable", "writeReferrable", "writeMultilanguageReferrable", "writeARElement", "writePaginateable", "writeVariationPointCapable"})


def _whole_object_writer_call(call: ast.Call, container: Optional[str]) -> Optional[str]:
    """Return the helper name of a `self.write<Name>(container, obj)` call wrapping a child element."""
    func = call.func
    if not isinstance(func, ast.Attribute) or not isinstance(func.value, ast.Name) or func.value.id != "self":
        return None
    if not func.attr.startswith("write") or func.attr in _SHARED_WRITER_HELPERS:
        return None
    if len(call.args) < 2 or not isinstance(call.args[0], ast.Name) or call.args[0].id != container:
        return None
    helper = _writer_function(func.attr)
    if helper is None:
        return None
    params = [arg.arg for arg in helper.args.args if arg.arg != "self"]
    if len(params) < 2:
        return None
    for sub in ast.walk(helper):
        if (
            isinstance(sub, ast.Call)
            and isinstance(sub.func, ast.Attribute)
            and len(sub.args) >= 2
            and isinstance(sub.args[0], ast.Name)
            and sub.args[0].id == params[0]
            and isinstance(sub.args[1], ast.Constant)
            and isinstance(sub.args[1].value, str)
            and (sub.func.attr == "SubElement" or sub.func.attr == "setChildElementOptionalRefTypeList")
        ):
            return func.attr
    return None


def _ast_tags(function: ast.FunctionDef, class_name: str, container: Optional[str], creation_statement: Optional[ast.stmt], depth: int = 0, seen: Optional[Set[str]] = None) -> Set[str]:
    """Direct XML tags emitted on the class element, following same-class helper calls."""
    if seen is None:
        seen = set()
    if depth > 2 or function.name in seen:
        return set()
    seen = seen | {function.name}
    tags: Set[str] = set()

    def visit(statements: List[ast.stmt]) -> None:
        nonlocal tags
        for statement in statements:
            if statement is creation_statement:
                continue
            call = _statement_call(statement)
            if call is not None:
                target = _subelement_target(call)
                if target is not None and target[0] == container:
                    tags.add(target[1])
                helper = _helper_call(call, class_name, container) or _whole_object_writer_call(call, container)
                if helper is not None:
                    helper_function = _writer_function(helper)
                    if helper_function is not None:
                        helper_parameters = [arg.arg for arg in helper_function.args.args if arg.arg != "self"]
                        tags |= _ast_tags(helper_function, class_name, helper_parameters[0], None, depth + 1, seen)
            if isinstance(statement, (ast.If, ast.For, ast.While, ast.With)):
                visit(statement.body)
                visit(statement.orelse)
            elif isinstance(statement, ast.Try):
                visit(statement.body)
                visit(statement.orelse)
                visit(statement.finalbody)
                for handler in statement.handlers:
                    visit(handler.body)

    visit(function.body)
    return tags


def _class_emitted_tags(method: str, class_name: str, class_tag: str, audit) -> Set[str]:
    function = _writer_function(method)
    if function is None:
        return set()
    container, creation_statement = _class_element_source(function, class_tag)
    return _ast_tags(function, class_name, container, creation_statement)


def _writer_method_names(tree: ast.AST) -> Set[str]:
    return {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


@functools.lru_cache(maxsize=1)
def compute_overrides() -> Dict[str, List[Tuple[str, str, str, List[str]]]]:
    """Return release -> [(class, group, method, dropped tags)] sorted by class."""
    groups = {release: load_group_definitions(path) for release, path in RELEASE_XSDS.items()}
    class_definitions = {release: load_class_definitions(path) for release, path in RELEASE_XSDS.items()}
    group_lookup = class_to_group_map(groups)
    audit = _audit_module()
    base_tree = _base_tree()
    method_names = _writer_method_names(base_tree)
    classes: Set[str] = set()
    for name in method_names:
        if name.startswith("write") and len(name) > len("write"):
            classes.add(name[len("write") :])
        if name.startswith("set") and len(name) > len("set"):
            classes.add(name[len("set") :])

    overrides: Dict[str, List[Tuple[str, str, str, List[str]]]] = {"R4.3.1": [], "R23-11": []}
    for class_name in sorted(classes):
        group = CLASS_GROUP_OVERRIDES.get(class_name, group_lookup.get(class_name.upper()))
        if group is None:
            continue
        if class_definitions["R4.3.1"][group] == class_definitions["R23-11"][group]:
            continue
        method = "write" + class_name if "write" + class_name in method_names else ("set" + class_name if "set" + class_name in method_names else None)
        if method is None:
            continue
        emitted = _class_emitted_tags(method, class_name, group, audit)
        drop_431 = sorted(emitted - set(class_definitions["R4.3.1"][group]))
        drop_2311 = sorted(emitted - set(class_definitions["R23-11"][group]))
        if drop_431:
            overrides["R4.3.1"].append((class_name, group, method, drop_431))
        if drop_2311:
            overrides["R23-11"].append((class_name, group, method, drop_2311))
    return overrides


def _subelement_target(call: ast.AST) -> Optional[Tuple[str, str]]:
    """Return (container variable, tag) for an ``ET.SubElement`` / emission call."""
    if not isinstance(call, ast.Call):
        return None
    func = call.func
    if isinstance(func, ast.Attribute) and func.attr == "SubElement":
        if len(call.args) >= 2 and isinstance(call.args[0], ast.Name) and isinstance(call.args[1], ast.Constant) and isinstance(call.args[1].value, str):
            return call.args[0].id, call.args[1].value
        return None
    if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name) and func.value.id == "self":
        if func.attr.startswith("setElementOptional") and func.attr.endswith("Attrib"):
            return None
        if len(call.args) >= 2 and isinstance(call.args[0], ast.Name) and isinstance(call.args[1], ast.Constant) and isinstance(call.args[1].value, str):
            tag = call.args[1].value
            if func.attr in ("setChildElementOptionalRefTypeList", "setAnyInstanceRefList"):
                tag += "S"
            return call.args[0].id, tag
    return None


def _node_names(node: ast.AST) -> Set[str]:
    return {child.id for child in ast.walk(node) if isinstance(child, ast.Name)}


class _NameSubstituter(ast.NodeTransformer):
    def __init__(self, mapping: Dict[str, ast.expr]) -> None:
        self.mapping = mapping

    def visit_Name(self, node: ast.Name) -> ast.expr:
        if node.id in self.mapping:
            return copy.deepcopy(self.mapping[node.id])
        return node


def _inline_helper(call: ast.Call, helper_function: ast.FunctionDef) -> List[ast.stmt]:
    parameters = [arg.arg for arg in helper_function.args.args if arg.arg != "self"]
    defaults = helper_function.args.defaults
    default_map = {parameter: default for parameter, default in zip(parameters[len(parameters) - len(defaults) :], defaults)}
    mapping: Dict[str, ast.expr] = {}
    prefix: List[ast.stmt] = []
    used_names = _node_names(call) | _node_names(helper_function)

    def bind(parameter: str, argument: ast.expr) -> None:
        if isinstance(argument, (ast.Name, ast.Attribute, ast.Constant)):
            mapping[parameter] = argument
        else:
            local_name = "_inline_%s" % parameter
            suffix = 1
            while local_name in used_names:
                local_name = "_inline_%s_%d" % (parameter, suffix)
                suffix += 1
            used_names.add(local_name)
            mapping[parameter] = ast.Name(id=local_name, ctx=ast.Load())
            prefix.append(ast.Assign(targets=[ast.Name(id=local_name, ctx=ast.Store())], value=copy.deepcopy(argument)))

    for parameter, argument in zip(parameters, call.args):
        bind(parameter, argument)
    for keyword in call.keywords:
        if keyword.arg is not None:
            bind(keyword.arg, keyword.value)
    for parameter in parameters:
        if parameter not in mapping and parameter in default_map:
            mapping[parameter] = copy.deepcopy(default_map[parameter])
    body = [copy.deepcopy(statement) for statement in helper_function.body]
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
        body = body[1:]
    call_names = _node_names(call)
    local_names = {node.id for node in ast.walk(helper_function) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)} - set(parameters)
    renames: Dict[str, str] = {}
    for name in sorted(local_names):
        if name not in call_names:
            continue
        new_name = "_inline_%s" % name
        suffix = 1
        while new_name in used_names:
            new_name = "_inline_%s_%d" % (name, suffix)
            suffix += 1
        used_names.add(new_name)
        renames[name] = new_name
    if renames:

        class _LocalRenamer(ast.NodeTransformer):
            def visit_Name(self, node: ast.Name) -> ast.expr:
                if node.id in renames:
                    node.id = renames[node.id]
                return node

        renamer = _LocalRenamer()
        body = [renamer.visit(statement) for statement in body]
    substituter = _NameSubstituter(mapping)
    return prefix + [substituter.visit(statement) for statement in body]


def _filter_statements(statements: List[ast.stmt], container: Optional[str], drops: Set[str], removed: Set[str], class_name: str, release: str, inline_depth: int = 0) -> List[ast.stmt]:
    result: List[ast.stmt] = []
    for statement in statements:
        if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant) and isinstance(statement.value.value, str) and not result:
            result.append(statement)
            continue
        if removed & _node_names(statement):
            for node in ast.walk(statement):
                if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                    removed.add(node.targets[0].id)
            continue
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1 and isinstance(statement.targets[0], ast.Name):
            target = _subelement_target(statement.value)
            if target is not None and target[1] in drops and target[0] == container:
                removed.add(statement.targets[0].id)
                continue
        call = _statement_call(statement)
        if call is not None:
            helper = _helper_call(call, class_name, container, allow_content=True)
            if helper is None:
                helper = _whole_object_writer_call(call, container)
            if helper is not None:
                helper_function = _writer_function(helper)
                if helper_function is not None:
                    helper_parameters = [arg.arg for arg in helper_function.args.args if arg.arg != "self"]
                    helper_tags = _ast_tags(helper_function, class_name, helper_parameters[0], None)
                    if helper_tags & drops:
                        if not helper_tags <= drops or _writes_header(helper_function):
                            if inline_depth >= 3:
                                raise RuntimeError("cannot drop %s from %s without splitting %s" % (sorted(helper_tags & drops), statement, helper))
                            inlined = _inline_helper(call, helper_function)
                            result.extend(_filter_statements(inlined, container, drops, removed, class_name, release, inline_depth + 1))
                            continue
                        continue
            target = _subelement_target(call)
            if target is not None and target[1] in drops and target[0] == container:
                continue
        if isinstance(statement, (ast.If, ast.For, ast.While, ast.With)):
            statement.body = _filter_statements(statement.body, container, drops, removed, class_name, release, inline_depth)
            statement.orelse = _filter_statements(statement.orelse, container, drops, removed, class_name, release, inline_depth)
            if not statement.body and not statement.orelse:
                continue
        elif isinstance(statement, ast.Try):
            statement.body = _filter_statements(statement.body, container, drops, removed, class_name, release, inline_depth)
            statement.orelse = _filter_statements(statement.orelse, container, drops, removed, class_name, release, inline_depth)
            statement.finalbody = _filter_statements(statement.finalbody, container, drops, removed, class_name, release, inline_depth)
            for handler in statement.handlers:
                handler.body = _filter_statements(handler.body, container, drops, removed, class_name, release, inline_depth)
            if not statement.body and not statement.orelse and not statement.finalbody:
                continue
        result.append(statement)
    return result


def _drop_unused_assignments(statements: List[ast.stmt], container: Optional[str]) -> List[ast.stmt]:
    for statement in statements:
        if isinstance(statement, (ast.If, ast.For, ast.While, ast.With)):
            statement.body = _drop_unused_assignments(statement.body, container)
            statement.orelse = _drop_unused_assignments(statement.orelse, container)
        elif isinstance(statement, ast.Try):
            statement.body = _drop_unused_assignments(statement.body, container)
            statement.orelse = _drop_unused_assignments(statement.orelse, container)
            statement.finalbody = _drop_unused_assignments(statement.finalbody, container)
            for handler in statement.handlers:
                handler.body = _drop_unused_assignments(handler.body, container)
    while True:
        loaded = {node.id for statement in statements for node in ast.walk(statement) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)}
        changed = False
        kept: List[ast.stmt] = []
        for statement in statements:
            if isinstance(statement, ast.Assign) and len(statement.targets) == 1 and isinstance(statement.targets[0], ast.Name):
                target = statement.targets[0].id
                if target not in loaded and isinstance(statement.value, (ast.Call, ast.Attribute, ast.Subscript)):
                    changed = True
                    if target == container and isinstance(statement.value, ast.Call):
                        kept.append(ast.Expr(value=statement.value))
                    continue
            kept.append(statement)
        statements = kept
        if not changed:
            return statements


def format_black(source: str) -> str:
    """Format generated source with Black at the indented repository line length."""
    line_length = BLACK_LINE_LENGTH - 4
    try:
        import black  # type: ignore[import-not-found]
    except ImportError:
        result = subprocess.run(["black", "--line-length", str(line_length), "-"], input=source, capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError("black failed: %s" % result.stderr)
        return result.stdout
    return black.format_str(source, mode=black.Mode(line_length=line_length))


def generate_method(class_name: str, method_name: str, class_tag: str, drops: List[str], audit, release: str) -> str:
    """Return the unindented replacement method source (Black runs on the whole section)."""
    function = _base_functions().get(method_name)
    if function is None:
        raise RuntimeError("base method %s not found" % method_name)
    function = copy.deepcopy(function)
    container, _ = _class_element_source(function, class_tag)
    removed: Set[str] = set()
    function.body = _filter_statements(function.body, container, set(drops), removed, class_name, release)
    function.body = _drop_unused_assignments(function.body, container)
    if function.body and isinstance(function.body[0], ast.Expr) and isinstance(function.body[0].value, ast.Constant) and isinstance(function.body[0].value.value, str):
        leaf = VERSION_WRITERS[release].relative_to(REPO_ROOT).as_posix()
        releases = audit._writer_method_release_map().get((leaf, method_name), (release,))
        function.body[0].value = ast.Constant(value=audit._writer_release_docstring(releases) + "\n")
    if not function.body:
        function.body = [ast.Pass()]
    module = ast.Module(body=[function], type_ignores=[])
    ast.fix_missing_locations(module)
    source = _unparse(module)
    remaining = _method_direct_tags(source, class_name, class_tag)
    leftovers = sorted(remaining & set(drops))
    if leftovers:
        raise RuntimeError("%s still emits dropped tags %s" % (method_name, leftovers))
    return source.rstrip() + "\n"


def _method_direct_tags(source: str, class_name: str, class_tag: str) -> Set[str]:
    tree = ast.parse(source)
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef))
    container, creation_statement = _class_element_source(function, class_tag)
    return _ast_tags(function, class_name, container, creation_statement)


def _class_element_source(function: ast.FunctionDef, class_tag: str) -> Tuple[Optional[str], Optional[ast.stmt]]:
    parameters = [arg.arg for arg in function.args.args if arg.arg != "self"]
    statements = [node for node in ast.walk(function) if isinstance(node, ast.stmt)]
    literal: List[Tuple[ast.stmt, str, str]] = []
    for statement in statements:
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1 and isinstance(statement.targets[0], ast.Name):
            target = _subelement_target(statement.value)
            if target is not None and target[0] in parameters:
                literal.append((statement, statement.targets[0].id, target[1]))
    for statement, variable, tag in literal:
        if tag == class_tag:
            return variable, statement
    for statement in statements:
        if isinstance(statement, ast.Expr):
            target = _subelement_target(statement.value)
            if target is not None and target[1] == class_tag and target[0] in parameters:
                return target[0], statement
    for statement in statements:
        call = _statement_call(statement)
        if call is not None and isinstance(call.func, ast.Attribute) and call.func.attr in HEADER_CALLS and call.args and isinstance(call.args[0], ast.Name):
            return call.args[0].id, None
    for statement in statements:
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1 and isinstance(statement.targets[0], ast.Name):
            value = statement.value
            if (
                isinstance(value, ast.Call)
                and isinstance(value.func, ast.Attribute)
                and value.func.attr == "SubElement"
                and len(value.args) >= 2
                and isinstance(value.args[0], ast.Name)
                and value.args[0].id in parameters
                and isinstance(value.args[1], ast.Name)
                and value.args[1].id in parameters
            ):
                return statement.targets[0].id, statement
    return (parameters[0] if parameters else None), None


def _tags_from_function(function: ast.FunctionDef, container: Optional[str], creation_index: int) -> Set[str]:
    tags: Set[str] = set()

    def visit(statements: List[ast.stmt], skip: int = -1) -> None:
        for index, statement in enumerate(statements):
            if index == skip:
                continue
            if isinstance(statement, ast.Expr):
                target = _subelement_target(statement.value)
                if target is not None and target[0] == container:
                    tags.add(target[1])
            elif isinstance(statement, (ast.If, ast.For, ast.While, ast.With)):
                visit(statement.body)
                visit(statement.orelse)
            elif isinstance(statement, ast.Try):
                visit(statement.body)
                visit(statement.orelse)
                visit(statement.finalbody)
                for handler in statement.handlers:
                    visit(handler.body)

    visit(function.body, creation_index)
    return tags


def _needed_names(nodes: List[ast.FunctionDef], base_bindings: Set[str]) -> Set[str]:
    names: Set[str] = set()
    for node in nodes:
        names |= {child.id for child in ast.walk(node) if isinstance(child, ast.Name)}
    return names & base_bindings


def _base_bindings(tree: ast.AST) -> Set[str]:
    names: Set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                names.add(alias.asname or alias.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target, ast.Name):
                    names.add(target.id)
        elif isinstance(node, (ast.ClassDef, ast.FunctionDef)):
            names.add(node.name)
    return names


def _module_bound_names(tree: ast.AST) -> Set[str]:
    return _base_bindings(tree)


def _render_methods(methods: List[str]) -> str:
    combined = format_black("\n".join(methods))
    lines: List[str] = []
    for line in combined.rstrip().splitlines():
        if not line.strip() and lines and not lines[-1].strip():
            continue
        lines.append(line)
    rendered = ["    " + line if line.strip() else "" for line in lines]
    return "    " + BEGIN_MARKER + "\n" + "\n".join(rendered) + "\n\n    " + END_MARKER + "\n"


def _rewrite_file(path: Path, section: str, needed: Set[str]) -> str:
    text = path.read_text()
    if BEGIN_MARKER in text and END_MARKER in text:
        head, rest = text.split("    " + BEGIN_MARKER, 1)
        _old, tail = rest.split("    " + END_MARKER, 1)
        new_text = head + section + tail.lstrip("\n")
    else:
        new_text = text.rstrip("\n") + "\n\n" + section
    return _merge_imports(new_text, needed, path)


def _import_sort_key(name: str) -> Tuple[int, str, str]:
    if name.isupper():
        group = 0
    elif name[:1].isupper():
        group = 1
    else:
        group = 2
    return group, name.lower(), name


def _referenced_names(tree: ast.AST) -> Set[str]:
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}


def _direct_import_lines(names: Set[str]) -> List[str]:
    """Render names as direct imports from the modules that define them."""
    tree = ast.parse(BASE_WRITER.read_text())
    sources: Dict[str, str] = {}
    order: List[str] = []
    defined: Set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            module = node.module or ""
            for alias in node.names:
                sources[alias.asname or alias.name] = module
            if module and module not in order:
                order.append(module)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                key = alias.asname or alias.name.split(".")[0]
                source = "import:" + alias.name
                sources[key] = source
                if source not in order:
                    order.append(source)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if isinstance(target, ast.Name):
                    defined.add(target.id)
        elif isinstance(node, (ast.ClassDef, ast.FunctionDef)):
            defined.add(node.name)
    order.append("armodel.writer.base.arxml_writer")
    rendered: List[str] = []
    for module in order:
        group = sorted(
            {name for name in names if sources.get(name, "armodel.writer.base.arxml_writer") == module},
            key=_import_sort_key,
        )
        if not group:
            continue
        if module.startswith("import:"):
            rendered.append("import %s as %s" % (module.split(":", 1)[1], group[0]))
        else:
            rendered.append("from %s import %s" % (module, ", ".join(group)))
    return rendered


def _merge_armodel_imports(lines: List[str], tree: ast.AST, extra: Set[str], referenced: Set[str]) -> List[str]:
    modules: Dict[str, Set[str]] = {}
    multiline: Set[str] = set()
    remove_lines: Set[int] = set()
    insert_at = len(lines)
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("armodel"):
            modules.setdefault(node.module, set()).update(alias.name for alias in node.names)
            insert_at = min(insert_at, node.lineno - 1)
            for index in range(node.lineno - 1, node.end_lineno or node.lineno):
                remove_lines.add(index)
                if "(" in lines[index]:
                    multiline.add(node.module)
    for line in _direct_import_lines(extra):
        if not line.startswith("from ") or " import " not in line:
            continue
        module, names = line.split(" import ", 1)
        module = module[len("from ") :]
        if not module.startswith("armodel"):
            continue
        modules.setdefault(module, set()).update(name.strip() for name in names.split(",") if name.strip())
    rendered: List[str] = []
    for module in sorted(modules, key=str.lower):
        names = sorted((name for name in modules[module] if name in referenced), key=_import_sort_key)
        if not names:
            continue
        single = "from %s import %s" % (module, ", ".join(names))
        if module in multiline or len(single) > 200:
            rendered.append("from %s import (" % module)
            rendered.extend("    %s," % name for name in names)
            rendered.append(")")
        else:
            rendered.append(single)
    kept = [line for index, line in enumerate(lines) if index not in remove_lines]
    kept[insert_at:insert_at] = rendered
    start = insert_at + len(rendered)
    end = start
    while end < len(kept) and not kept[end].strip():
        end += 1
    kept[start:end] = ["", ""]
    return kept


def _merge_imports(text: str, needed: Set[str], path: Path) -> str:
    tree = ast.parse(text)
    bound = _module_bound_names(tree)
    extra = needed - bound
    referenced = _referenced_names(tree)
    lines = text.splitlines()
    merge_at = None
    for index, line in enumerate(lines):
        if line.startswith("from armodel.writer.base.arxml_writer import "):
            merge_at = index
            break
    if merge_at is None:
        merged = _merge_armodel_imports(lines, tree, extra, referenced | extra)
        return "\n".join(merged) + "\n"
    existing: List[str] = []
    end = merge_at
    if lines[merge_at].rstrip().endswith("("):
        index = merge_at + 1
        while index < len(lines) and not lines[index].strip().startswith(")"):
            name = lines[index].strip().rstrip(",")
            if name:
                existing.append(name)
            index += 1
        end = index
    else:
        existing = [name.strip() for name in lines[merge_at].split("import", 1)[1].split(",") if name.strip()]
    combined = sorted({name for name in existing if name in referenced} | set(extra), key=_import_sort_key)
    replacement = ["from armodel.writer.base.arxml_writer import ("] + ["    %s," % name for name in combined] + [")"]
    return "\n".join(lines[:merge_at] + replacement + lines[end + 1 :]) + "\n"


@functools.lru_cache(maxsize=1)
def build_all() -> Dict[str, str]:
    overrides = compute_overrides()
    audit = _audit_module()
    base_tree = _base_tree()
    base_bindings = _base_bindings(base_tree)
    outputs: Dict[str, str] = {}
    for release, path in VERSION_WRITERS.items():
        entries = [entry for entry in overrides[release] if entry[0] not in MANUAL_OVERRIDES[release]]
        methods = [generate_method(class_name, method, group, drops, audit, release) for class_name, group, method, drops in entries]
        section = _render_methods(methods)
        names: Set[str] = set()
        for source in methods:
            names |= {child.id for child in ast.walk(ast.parse(source)) if isinstance(child, ast.Name)}
        needed = names & base_bindings
        outputs[release] = _rewrite_file(path, section, needed)
    return outputs


def _semantically_equal(generated: str, current: str) -> bool:
    """Python 3.8 only: ``astunparse`` adds redundant parentheses around some
    expressions (e.g. ``f(("x" % y))``), so compare the AST instead of the text.
    On 3.9+ ``ast.unparse`` is canonical and the comparison stays byte-exact."""
    if sys.version_info >= (3, 9):
        return False
    try:
        return ast.dump(ast.parse(generated)) == ast.dump(ast.parse(current))
    except SyntaxError:
        return False


def main(argv: List[str]) -> int:
    if len(argv) != 2 or argv[1] not in {"--check", "--write"}:
        print("usage: python scripts/generate_version_writer_overrides.py [--check|--write]")
        return 2
    outputs = build_all()
    changed = False
    for release, path in VERSION_WRITERS.items():
        current = path.read_text()
        stale = outputs[release] != current
        if stale and argv[1] == "--check" and _semantically_equal(outputs[release], current):
            stale = False
        if stale:
            changed = True
            if argv[1] == "--write":
                path.write_text(outputs[release])
            else:
                print("%s is out of date (%s)" % (path, release))
    if argv[1] == "--check" and changed:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
