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
BASE_WRITER = REPO_ROOT / "src/armodel/writer/arxml_writer.py"
ARXML_IO = REPO_ROOT / "src/armodel/arxml_io.py"
WRITER_DIR = REPO_ROOT / "src/armodel/writer"
sys.path.insert(0, str(REPO_ROOT / "src"))

from armodel.release import RELEASES  # noqa: E402
from armodel.validation.validator import _RELEASE_SCHEMA_PATHS  # noqa: E402

RELEASE_XSDS: Dict[str, Path] = {release: Path(path) for release, path in _RELEASE_SCHEMA_PATHS.items()}
VERSION_WRITERS: Dict[str, Path] = {}  # filled by release_class_name()/build_all() for generated releases
AUDIT_MODULE = REPO_ROOT / ".agents/skills/sync-autosar-class/audit_class.py"

BEGIN_MARKER = "# BEGIN GENERATED VERSION OVERRIDES"
END_MARKER = "# END GENERATED VERSION OVERRIDES"
FACTORY_BEGIN = "# BEGIN GENERATED RELEASE WRITERS"
FACTORY_END = "# END GENERATED RELEASE WRITERS"
IMPORT_BEGIN = "# BEGIN GENERATED WRITER IMPORTS"
IMPORT_END = "# END GENERATED WRITER IMPORTS"
BLACK_LINE_LENGTH = 200

#: Releases that carry hand-written (non-generated) overrides outside the
#: generated section. They are never aliased to another release.
MANUAL_RELEASES = frozenset({"4.3.1", "R23-11"})

#: Structural wrappers emitted through shared helpers with mutually exclusive
#: branches. Treating one branch's tag as a drop cascades into its siblings and
#: removes legal content (e.g. dropping SUB-PACKAGES also removed AR-PACKAGES).
NEVER_DROP_TAGS = frozenset({"AR-PACKAGES", "SUB-PACKAGES", "TOP-LEVEL-PACKAGES"})


def _release_suffix(release: str) -> str:
    return release[1:] if release.startswith("R") else release


def release_class_name(release: str) -> str:
    return "ARXMLWriterR" + _release_suffix(release).replace(".", "_").replace("-", "_")


def release_module_name(release: str) -> str:
    return "arxml_writer_r" + _release_suffix(release).lower().replace(".", "_").replace("-", "_")


def release_module_path(release: str) -> Path:
    return WRITER_DIR / (release_module_name(release) + ".py")


def _writer_template(release: str) -> str:
    """Module header for a generated release writer (no generated body yet)."""
    cls = release_class_name(release)
    return (
        '"""AUTOSAR %s writer."""\n\n'
        "from typing import Optional\n\n"
        "from armodel.writer.arxml_writer import ET, ARXMLWriter, cast\n\n\n"
        "class %s(ARXMLWriter):\n"
        '    """Writer for AUTOSAR %s.\n\n'
        "    Generated from the %s XSD by scripts/generate_version_writer_overrides.py.\n"
        '    """\n' % (release, cls, release, release)
    )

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
    "4.3.1": {"DiagnosticEventNeeds", "SignalServiceTranslationPropsSet"},
    "R23-11": {
        "EcucConfigurationClassAffection",
        "ClientServerArrayElementMapping",
        "ClientServerRecordElementMapping",
        "ClientServerToSignalGroupMapping",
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
                # Members nested inside an anonymous complexType are still legal
                # children of this element; collect them too.
                names.extend(collect(child, depth + 1, seen))
            elif child.tag == XSD_NS + "group" and child.get("ref"):
                reference = child.get("ref", "").split(":")[-1]
                if reference in groups and reference not in seen:
                    names.extend(collect(groups[reference], depth + 1, seen | {reference}))
            elif child.tag in (XSD_NS + "sequence", XSD_NS + "choice", XSD_NS + "all", XSD_NS + "complexType"):
                names.extend(collect(child, depth + 1, seen))
        return list(dict.fromkeys(names))

    return {name: collect(group, 0, {name}) for name, group in groups.items()}


def class_to_group_map(groups: Dict[str, Dict[str, List[str]]]) -> Dict[str, Dict[str, str]]:
    """Map class keys to {release: SCREAMING-KEBAB group} for groups in every release."""
    normalized: Dict[str, Dict[str, str]] = {}
    for release, release_groups in groups.items():
        for name in release_groups:
            normalized.setdefault(name.replace("-", ""), {})[release] = name
    return {key: by_release for key, by_release in normalized.items() if len(by_release) == len(groups)}


def group_for_release(class_name: str, release: str, group_map: Dict[str, Dict[str, str]], groups: Dict[str, Dict[str, List[str]]]) -> Optional[str]:
    override = CLASS_GROUP_OVERRIDES.get(class_name)
    if override is not None:
        return override if override in groups[release] else None
    by_release = group_map.get(class_name.upper())
    if not by_release:
        return None
    return by_release.get(release)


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


_BASE_FUNCTIONS: Optional[Dict[str, ast.FunctionDef]] = None


def _base_functions() -> Dict[str, ast.FunctionDef]:
    global _BASE_FUNCTIONS
    if _BASE_FUNCTIONS is None:
        _BASE_FUNCTIONS = {node.name: node for node in ast.walk(ast.parse(BASE_WRITER.read_text())) if isinstance(node, ast.FunctionDef)}
    return _BASE_FUNCTIONS


def _statement_call(statement: ast.stmt) -> Optional[ast.Call]:
    if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
        return statement.value
    if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Call):
        return statement.value
    return None


def _helper_call(call: ast.Call, class_name: str, container: Optional[str]) -> Optional[str]:
    func = call.func
    if not isinstance(func, ast.Attribute) or not isinstance(func.value, ast.Name) or func.value.id != "self":
        return None
    if not call.args or not isinstance(call.args[0], ast.Name) or call.args[0].id != container:
        return None
    if func.attr.startswith("write" + class_name) or func.attr.startswith("set" + class_name):
        return func.attr
    return None


def _ast_tags(function: ast.FunctionDef, class_name: str, container: Optional[str], creation_statement: Optional[ast.stmt], depth: int = 0, seen: Optional[Set[str]] = None) -> Set[str]:
    """Direct XML tags emitted on the class element, following same-class helper calls."""
    if seen is None:
        seen = set()
    if depth > 1 or function.name in seen:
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
                helper = _helper_call(call, class_name, container)
                if helper is not None:
                    helper_function = _base_functions().get(helper)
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
    function = _base_functions().get(method)
    if function is None:
        return set()
    container, creation_statement = _class_element_source(function, class_tag)
    return _ast_tags(function, class_name, container, creation_statement)


def _writer_method_names(tree: ast.AST) -> Set[str]:
    return {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}


@functools.lru_cache(maxsize=1)
def compute_overrides() -> Dict[str, List[Tuple[str, str, str, List[str]]]]:
    """Return release -> [(class, group|'', method, dropped tags)], sorted by class.

    A group of ``''`` means the class is absent from that release's XSD entirely;
    ``generate_method`` turns such an entry into an empty override so the whole
    class is suppressed.
    """
    groups = {release: load_group_definitions(path) for release, path in RELEASE_XSDS.items()}
    group_lookup = class_to_group_map(groups)
    audit = _audit_module()
    base_tree = ast.parse(BASE_WRITER.read_text())
    method_names = _writer_method_names(base_tree)
    classes: Set[str] = set()
    for name in method_names:
        for prefix in ("write", "set"):
            if name.startswith(prefix) and len(name) > len(prefix):
                classes.add(name[len(prefix) :])

    overrides: Dict[str, List[Tuple[str, str, str, List[str]]]] = {release: [] for release in RELEASES}
    for class_name in sorted(classes):
        by_release = group_lookup.get(class_name.upper())
        if not by_release and class_name not in CLASS_GROUP_OVERRIDES:
            continue
        method = "write" + class_name if "write" + class_name in method_names else ("set" + class_name if "set" + class_name in method_names else None)
        if method is None:
            continue
        emitted_by_group: Dict[str, Set[str]] = {}
        for release in RELEASES:
            group = group_for_release(class_name, release, group_lookup, groups)
            if group is None:
                continue
            if group not in emitted_by_group:
                emitted_by_group[group] = _class_emitted_tags(method, class_name, group, audit)
        if not emitted_by_group:
            continue
        union_emitted = set().union(*emitted_by_group.values())
        for release in RELEASES:
            group = group_for_release(class_name, release, group_lookup, groups)
            if group is None:
                overrides[release].append((class_name, "", method, sorted(union_emitted)))
                continue
            drops = sorted((emitted_by_group[group] - set(groups[release][group])) - NEVER_DROP_TAGS)
            if drops:
                overrides[release].append((class_name, group, method, drops))
    return overrides


def _override_signature(entries: List[Tuple[str, str, str, List[str]]], release: str) -> frozenset:
    """Hashable signature of a release's generated overrides (+ manual overrides)."""
    return frozenset((c, g, m, tuple(d)) for c, g, m, d in entries) | frozenset(("MANUAL", m) for m in MANUAL_OVERRIDES.get(release, ()))


@functools.lru_cache(maxsize=1)
def abstract_method_info() -> Dict[str, Tuple[str, str]]:
    """Map every abstract-set method to (class_name, reference_group)."""
    groups = {release: load_group_definitions(path) for release, path in RELEASE_XSDS.items()}
    group_lookup = class_to_group_map(groups)
    base_tree = ast.parse(BASE_WRITER.read_text())
    method_names = _writer_method_names(base_tree)
    info: Dict[str, Tuple[str, str]] = {}
    for name in sorted(method_names):
        for prefix in ("write", "set"):
            if name.startswith(prefix) and len(name) > len(prefix):
                class_name = name[len(prefix) :]
                by_release = group_lookup.get(class_name.upper())
                if not by_release:
                    continue
                info[name] = (class_name, by_release[RELEASES[0]])
                break
    return info


@functools.lru_cache(maxsize=1)
def package_element_class_tags() -> Dict[str, str]:
    """Map ARElement class names to the literal tag their writer method emits."""
    tree = ast.parse(BASE_WRITER.read_text())
    dispatch = None
    functions = {node.name: node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "writeARPackageElement":
            dispatch = node
            break
    if dispatch is None:
        return {}
    mapping: Dict[str, str] = {}
    for node in ast.walk(dispatch):
        if not isinstance(node, ast.If) or not isinstance(node.test, ast.Call):
            continue
        test = node.test
        if not isinstance(test.func, ast.Name) or test.func.id != "isinstance" or len(test.args) < 2:
            continue
        cls = test.args[1]
        if not isinstance(cls, ast.Name) or not node.body:
            continue
        call = node.body[0]
        if not isinstance(call, ast.Expr) or not isinstance(call.value, ast.Call):
            continue
        func = call.value.func
        if not isinstance(func, ast.Attribute) or not func.attr.startswith("write"):
            continue
        method = functions.get(func.attr)
        if method is None:
            continue
        for stmt in ast.walk(method):
            if not isinstance(stmt, ast.Assign) or len(stmt.targets) != 1:
                continue
            target = _subelement_target(stmt.value)
            if target is not None and re.match(r"^[A-Z][A-Z0-9-]*$", target[1]):
                mapping[cls.id] = target[1]
                break
    return mapping


def allowed_package_classes(release: str, groups: Dict[str, Dict[str, List[str]]]) -> frozenset:
    permitted = set(groups[release].get("AR-PACKAGE", ()))
    return frozenset(cls for cls, tag in package_element_class_tags().items() if tag in permitted)


def copy_base_method(method_name: str) -> str:
    """Emit the base method body verbatim (no delta for this release)."""
    function = copy.deepcopy(_base_functions()[method_name])
    function.decorator_list = []
    module = ast.Module(body=[function], type_ignores=[])
    ast.fix_missing_locations(module)
    return _unparse(module).rstrip() + "\n"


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
        if len(call.args) >= 2 and isinstance(call.args[0], ast.Name) and isinstance(call.args[1], ast.Constant) and isinstance(call.args[1].value, str):
            return call.args[0].id, call.args[1].value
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
    mapping: Dict[str, ast.expr] = {}
    for parameter, argument in zip(parameters, call.args):
        if isinstance(argument, (ast.Name, ast.Attribute, ast.Constant, ast.Call)):
            mapping[parameter] = argument
    body = [copy.deepcopy(statement) for statement in helper_function.body]
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
        body = body[1:]
    substituter = _NameSubstituter(mapping)
    return [substituter.visit(statement) for statement in body]


def _emission_value(call: ast.Call) -> Optional[ast.expr]:
    """Return the value argument of an emission call, if it has one."""
    if len(call.args) >= 3:
        return call.args[2]
    return None


def _constant(value) -> ast.Constant:
    """Build a Constant that Python 3.8's astunparse can serialise."""
    node = ast.Constant(value=value)
    node.kind = None
    return node


def _removed_warnings(tags: List[str], value: Optional[ast.expr], release: str) -> List[ast.stmt]:
    """Build logger warnings for members a release writer discards."""
    body: List[ast.stmt] = []
    for tag in sorted(set(tags)):
        body.append(
            ast.Expr(
                value=ast.Call(
                    func=ast.Attribute(
                        value=ast.Attribute(value=ast.Name(id="self", ctx=ast.Load()), attr="logger", ctx=ast.Load()),
                        attr="warning",
                        ctx=ast.Load(),
                    ),
                    args=[_constant("%s is marked removed in %s; not written"), _constant(tag), _constant(release)],
                    keywords=[],
                )
            )
        )
    if value is None:
        return body
    test = ast.Compare(left=copy.deepcopy(value), ops=[ast.IsNot()], comparators=[_constant(None)])
    return [ast.If(test=test, body=body, orelse=[])]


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
                result.extend(_removed_warnings([target[1]], None, release))
                continue
        call = _statement_call(statement)
        if call is not None:
            helper = _helper_call(call, class_name, container)
            if helper is not None:
                helper_function = _base_functions().get(helper)
                if helper_function is not None:
                    helper_parameters = [arg.arg for arg in helper_function.args.args if arg.arg != "self"]
                    helper_tags = _ast_tags(helper_function, class_name, helper_parameters[0], None)
                    if helper_tags & drops:
                        if not helper_tags <= drops:
                            if inline_depth >= 3:
                                raise RuntimeError("cannot drop %s from %s without splitting %s" % (sorted(helper_tags & drops), statement, helper))
                            inlined = _inline_helper(call, helper_function)
                            result.extend(_filter_statements(inlined, container, drops, removed, class_name, release, inline_depth + 1))
                            continue
                        result.extend(_removed_warnings(sorted(helper_tags & drops), None, release))
                        continue
            target = _subelement_target(call)
            if target is not None and target[1] in drops and target[0] == container:
                result.extend(_removed_warnings([target[1]], _emission_value(call), release))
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
    if not class_tag:
        # Class absent from this release: suppress the entire emission.
        stub = copy.deepcopy(function)
        stub.decorator_list = []
        stub.body = [ast.Pass()]
        module = ast.Module(body=[stub], type_ignores=[])
        ast.fix_missing_locations(module)
        return _unparse(module).rstrip() + "\n"
    function = copy.deepcopy(function)
    function.decorator_list = []
    container, _ = _class_element_source(function, class_tag)
    removed: Set[str] = set()
    function.body = _filter_statements(function.body, container, set(drops), removed, class_name, release)
    function.body = _drop_unused_assignments(function.body, container)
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


def _rewrite_file(path: Path, section: str, needed: Set[str], text: Optional[str] = None) -> str:
    if text is None:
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


def _merge_imports(text: str, needed: Set[str], path: Path) -> str:
    tree = ast.parse(text)
    bound = _module_bound_names(tree)
    extra = needed - bound
    referenced = _referenced_names(tree)
    lines = text.splitlines()
    merge_at = None
    for index, line in enumerate(lines):
        if line.startswith("from armodel.writer.arxml_writer import "):
            merge_at = index
            break
    if merge_at is None:
        if not extra:
            return text
        insertion = ["from armodel.writer.arxml_writer import ("] + ["    %s," % name for name in sorted(extra, key=_import_sort_key)] + [")"]
        last_import = 0
        for index, line in enumerate(lines):
            if line.startswith(("import ", "from ")):
                last_import = index + 1
        return "\n".join(lines[:last_import] + insertion + [""] + lines[last_import:]) + "\n"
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
    replacement = ["from armodel.writer.arxml_writer import ("] + ["    %s," % name for name in combined] + [")"]
    return "\n".join(lines[:merge_at] + replacement + lines[end + 1 :]) + "\n"


def _release_representatives(overrides: Dict[str, List[Tuple[str, str, str, List[str]]]]) -> Dict[str, str]:
    """Map every release to the representative release that owns its generated writer.

    Releases with identical override signatures (and no manual overrides) alias the
    first release in that equivalence class; no subclass file is emitted for them.
    """
    groups = {release: load_group_definitions(path) for release, path in RELEASE_XSDS.items()}
    by_signature: Dict[frozenset, str] = {}
    representatives: Dict[str, str] = {}
    for release in RELEASES:
        signature = _override_signature(overrides[release], release) | allowed_package_classes(release, groups)
        representative = by_signature.setdefault(signature, release)
        representatives[release] = representative
    return representatives


def _factory_sections(representatives: Dict[str, str]) -> Tuple[str, str]:
    distinct = sorted(set(representatives.values()), key=release_module_name)
    import_lines = [IMPORT_BEGIN]
    for release in distinct:
        import_lines.append("from armodel.writer.%s import %s" % (release_module_name(release), release_class_name(release)))
    import_lines.append(IMPORT_END)
    factory_lines = [FACTORY_BEGIN, "_WRITERS: Dict[str, Type[ARXMLWriter]] = {"]
    for release in RELEASES:
        factory_lines.append('    "%s": %s,' % (release, release_class_name(representatives[release])))
    factory_lines.append("}")
    factory_lines.append(FACTORY_END)
    return "\n".join(import_lines) + "\n", "\n".join(factory_lines) + "\n"


def _replace_io_section(text: str, begin: str, end: str, section: str) -> str:
    head, rest = text.split(begin, 1)
    _old, tail = rest.split(end, 1)
    return head + section + tail.lstrip("\n")


def build_all() -> Dict[Path, str]:
    overrides = compute_overrides()
    groups = {release: load_group_definitions(path) for release, path in RELEASE_XSDS.items()}
    representatives = _release_representatives(overrides)
    audit = _audit_module()
    base_tree = ast.parse(BASE_WRITER.read_text())
    base_bindings = _base_bindings(base_tree)
    outputs: Dict[Path, str] = {}

    abstract_info = abstract_method_info()
    for entries in overrides.values():
        for class_name, group, method, _drops in entries:
            abstract_info.setdefault(method, (class_name, group or abstract_info.get(method, (class_name, ""))[1]))
    for representative in sorted(set(representatives.values())):
        path = release_module_path(representative)
        entries_by_method = {}
        for class_name, group, method, drops in overrides[representative]:
            if class_name not in MANUAL_OVERRIDES.get(representative, ()):
                entries_by_method[method] = (class_name, group, drops)
        methods = []
        for method in sorted(abstract_info):
            class_name = abstract_info[method][0]
            if class_name in MANUAL_OVERRIDES.get(representative, ()):
                continue
            entry = entries_by_method.get(method)
            if entry is None:
                methods.append(copy_base_method(method))
            else:
                c, g, d = entry
                methods.append(generate_method(c, method, g, d, audit, representative))
        section = _render_methods(methods)
        allowed = sorted(allowed_package_classes(representative, groups))
        attribute = "    PACKAGE_ELEMENT_CLASSES = frozenset((\n" + "".join("        %r,\n" % cls for cls in allowed) + "    ))\n"
        section = section.replace("    " + BEGIN_MARKER + "\n", "    " + BEGIN_MARKER + "\n\n" + attribute, 1)
        names: Set[str] = set()
        for source in methods:
            names |= {child.id for child in ast.walk(ast.parse(source)) if isinstance(child, ast.Name)}
        needed = names & base_bindings
        if path.exists():
            text = path.read_text()
        else:
            text = _writer_template(representative)
        outputs[path] = _rewrite_file(path, section, needed, text=text)

    import_section, factory_section = _factory_sections(representatives)
    io_text = ARXML_IO.read_text()
    io_text = _replace_io_section(io_text, IMPORT_BEGIN, IMPORT_END, import_section)
    io_text = _replace_io_section(io_text, FACTORY_BEGIN, FACTORY_END, factory_section)
    outputs[ARXML_IO] = io_text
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
    for path, generated in outputs.items():
        current = path.read_text() if path.exists() else None
        stale = current != generated
        if stale and argv[1] == "--check" and current is not None and _semantically_equal(generated, current):
            stale = False
        if stale:
            changed = True
            if argv[1] == "--write":
                path.write_text(generated)
            else:
                print("%s is out of date" % path)
    if argv[1] == "--check" and changed:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
