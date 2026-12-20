# BaseARXMLWriterR4x Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add an abstract `BaseARXMLWriterR4x` holding the ~1,021 methods R4.0.3 uses plus a concrete `ARXMLWriterR4_0_3`, re-parent the two existing 4.x release writers, make `ARXMLWriter` abstract, and register R4.0.3 in the factory — with byte-identical output from every writer.

**Architecture:** `AbstractARXMLWriter` → `ARXMLWriter` (abstract; keeps `save`, `_validateDocument`, `__init__` and the ~941 methods R4.0.3 does not use) → `BaseARXMLWriterR4x` (abstract; receives the 1,021 methods verbatim) → three concrete leaves (`ARXMLWriterR4_0_3`, `ARXMLWriterR4_3_1`, `ARXMLWriterR23_11`). Because each concrete writer still sees all 1,965 methods, moving a method changes no output; the only behavioral change is that `ARXMLWriter()` itself can no longer be instantiated. Work ships as two integrations: (1) add classes and rewrite tests/docs while `ARXMLWriter` is still concrete, (2) move the methods and make the base abstract.

**Tech Stack:** Python 3.8-compatible typing (`typing.Optional`, no `X | Y`), `ast`, `xml.etree.ElementTree`, pytest, ruff/black at 200 columns, `ty` 1.1.0, uv.

Source of truth: `docs/plan/base-arxml-writer-r4x-design.md` (approved 2026-12-19). Three corrections to it are applied here, each verified against the current tree:
- The design says "eight documentation snippets" (`design.md:34,196`). There are **27** real `ARXMLWriter(` code snippets in hand-written docs; Task 4 covers all 27.
- The design says `ty` reports `unresolved-attribute` (`design.md:143`). The pinned `ty` 1.1.0 canonical name is **`missing-attribute`** (`unresolved-attribute` is only an alias); Task 6 uses `missing-attribute`.
- The design's file-structure diagram (`design.md:43-47`) puts `BaseARXMLWriterR4x` below `ARXMLWriter`, not between `AbstractARXMLWriter` and it. `save` and `_validateDocument` therefore **stay** on `ARXMLWriter`. Task 6 preserves that.

---

## File Structure

New files:
- `src/armodel/writer/r4x/base_arxml_writer_r4x.py` — abstract 4.x base; initially an `__init__` guard only, then the 1,021 moved methods.
- `src/armodel/writer/r4x/arxml_writer_r4_0_3.py` — empty concrete R4.0.3 leaf.
- `scripts/analyze_base_arxml_writer_r4x.py` — read-only selector/report; no write mode.
- `tests/test_scripts/test_analyze_base_arxml_writer_r4x.py` — rule tests on synthetic and real sources.
- `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py` — hierarchy, guards, save smoke test, no-overlap guard, rewrite guard.
- `tests/integration_tests/test_r4_0_3_roundtrip.py` — added only if all five real 4.0.3 fixtures pass validation (Task 7 step 1).

Modified files (grouped by task):
- Task 2: `arxml_writer_r4_3_1.py`, `arxml_writer_r23_11.py`, `arxml_io.py`, `release.py`, `test_arxml_io.py`.
- Task 3: ~1,006 `.py` files under `tests/`.
- Task 4: `README.md`, `CLAUDE.md`, `docs/index.rst`, `docs/api/writer.rst`, `docs/api/cli.rst`, `docs/examples/*.rst`, `docs/user_guide/*.rst`, `docs/development/parser_writer_conventions.md`, `docs/changelog.rst`.
- Task 5: `scripts/generate_version_writer_overrides.py`, `.agents/skills/sync-autosar-class/audit_class.py`, `scripts/audit_legacy_checklists.py`, `scripts/rename_enum_values.py`.
- Task 6: `src/armodel/writer/base/arxml_writer.py`, `base_arxml_writer_r4x.py`, `pyproject.toml`.
- Task 7: integration tests.

---

## Task 1: Read-only selection analysis script and its tests

**Files:**
- Create: `scripts/analyze_base_arxml_writer_r4x.py`
- Test: `tests/test_scripts/test_analyze_base_arxml_writer_r4x.py`

- [ ] **Step 1: Write the failing test**

```python
"""Tests for the read-only R4.0.3 writer-base selector."""

import hashlib
from pathlib import Path

import pytest

from scripts import analyze_base_arxml_writer_r4x as analyzer

REPO_ROOT = Path(__file__).resolve().parents[2]

SOURCE = '''\
import xml.etree.cElementTree as ET


class ARXMLWriter(object):
    def __init__(self, options=None) -> None:
        pass

    def save(self):
        self.writeRoot(None, None)
        self.writeCanCluster(None, None)
        self.writeBuildActionManifest(None, None)
        self.writeNmConfigNmIfEcus(None, None)

    def writeRoot(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")
        self.helper(element, instance)

    def helper(self, element, instance):
        pass

    def writeAbstractCanCluster(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")

    def writeCanCluster(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")
        self.writeAbstractCanCluster(element, instance)

    def writeBuildActionManifest(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
        self.writeBuildActionEnvironment(element, instance)

    def writeBuildActionEnvironment(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")

    def writeNmConfigNmIfEcus(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
        self.writeBusDependentNmEcus(element, instance)

    def writeBusDependentNmEcus(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
        self.writeCanNmEcu(element, instance)

    def writeCanNmEcu(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")

    def _validateDocument(self, root, filename):
        pass

    def writeUncalledClass(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
'''

XSD = '''\
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="NEW-ELEMENT" type="xs:string"/>
  <xs:group name="ABSTRACT-CAN-CLUSTER"><xs:sequence/></xs:group>
  <xs:group name="UNCALLED-CLASS"><xs:sequence/></xs:group>
</xs:schema>
'''


@pytest.fixture
def synthetic(monkeypatch, tmp_path):
    writer = tmp_path / "arxml_writer.py"
    writer.write_text(SOURCE, encoding="utf-8")
    xsd = tmp_path / "mini.xsd"
    xsd.write_text(XSD, encoding="utf-8")
    monkeypatch.setattr(analyzer, "WRITER_PATH", writer)
    monkeypatch.setattr(analyzer, "XSD_PATH", xsd)
    return analyzer.selection()


def test_three_rule_cases(synthetic):
    move, stay = synthetic
    assert "writeRoot" in move              # element clause
    assert "writeAbstractCanCluster" in move  # class clause (reached via writeCanCluster)
    assert "helper" in move                 # helper clause
    assert "writeBuildActionEnvironment" in stay  # 4.0.3 element, later-only caller
    assert "writeCanNmEcu" in stay          # 4.0.3 element, later-only container
    assert "writeUncalledClass" in move     # uncalled, writes a 4.0.3 class


def test_special_methods_never_move(synthetic):
    move, _stay = synthetic
    for name in ("__init__", "save", "_validateDocument"):
        assert name not in move


def test_selection_is_deterministic(synthetic):
    assert analyzer.selection() == synthetic


def test_real_tree_has_disjoint_non_empty_lists():
    move, stay = analyzer.selection()
    assert len(move) > 900
    assert len(stay) > 900
    assert not (set(move) & set(stay))
    assert len(move) + len(stay) == 1965


def test_analysis_does_not_modify_the_writer_file():
    before = hashlib.sha256(analyzer.WRITER_PATH.read_bytes()).hexdigest()
    assert analyzer.main(["analyze_base_arxml_writer_r4x.py", "--json"]) == 0
    assert hashlib.sha256(analyzer.WRITER_PATH.read_bytes()).hexdigest() == before
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `uv run pytest tests/test_scripts/test_analyze_base_arxml_writer_r4x.py -v`
Expected: `FAILED` with `ModuleNotFoundError: No module named 'scripts.analyze_base_arxml_writer_r4x'`.

- [ ] **Step 3: Write the implementation**

```python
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


def _methods(source: str) -> Dict[str, ast.FunctionDef]:
    tree = ast.parse(source)
    cls = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "ARXMLWriter")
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
        node.func.attr
        for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "self"
    }


def _class_of(name: str) -> Optional[str]:
    if name.startswith("write"):
        return name[len("write"):]
    if name.startswith("set"):
        return name[len("set"):]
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
    while stack:
        name = stack.pop()
        for callee in _calls(methods[name]):
            if callee in methods and callee not in reached:
                reached.add(callee)
                if qualifies(callee):
                    stack.append(callee)

    for name in methods:
        if name not in called and _is_class(name, normalized):
            reached.add(name)

    move = [name for name in methods if name in reached and name not in SPECIAL and qualifies(name)]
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

    while stack:
        name = stack.pop()
        for callee in _calls(old_methods[name]):
            if callee in old_methods and callee not in reached:
                reached.add(callee)
                if qualifies(callee):
                    stack.append(callee)
    for name in old_methods:
        if name not in called and _is_class(name, normalized):
            reached.add(name)
    old_move = {name for name in old_methods if name in reached and name not in SPECIAL and qualifies(name)}

    current_writer = set(_methods(WRITER_PATH.read_text(encoding="utf-8")))
    current_base = set(_methods(BASE_PATH.read_text(encoding="utf-8"))) if BASE_PATH.exists() else set()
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
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/test_scripts/test_analyze_base_arxml_writer_r4x.py -v`
Expected: `6 passed`. Then run the report and record the output:

Run: `uv run python scripts/analyze_base_arxml_writer_r4x.py`
Expected: non-empty `move`/`stay` counts and the two review lists.

The real-tree counts must match the design table: `move 1,021`, `stay 941 (+3 special)`, with `move by reason` near `{element: 827, class: 143, helper: 48, dispatcher: 3}` and review list A of exactly four names (`writeCanNmEcu`, `writeFlexrayNmEcu`, `writeUdpNmEcu`, `setCanControllerConfiguration`). A reference implementation using the clauses above selects 1,019–1,027 methods; if the counts differ, adjust **only** the implementation of the three clauses (reuse `generator._subelement_target` for "creates an element"; keep dispatchers in `move` even when they emit only later elements; limit the uncalled-method exception to class-qualified methods) until the table is reproduced. Never change the design table to fit the script.

- [ ] **Step 5: Commit**

```bash
git add scripts/analyze_base_arxml_writer_r4x.py tests/test_scripts/test_analyze_base_arxml_writer_r4x.py
git commit -m "test: add read-only R4.0.3 writer-base selection analysis"
```

---

## Task 2: Empty new classes, re-parented release writers, factory, and unit tests

**Files:**
- Create: `src/armodel/writer/r4x/base_arxml_writer_r4x.py`, `src/armodel/writer/r4x/arxml_writer_r4_0_3.py`
- Modify: `src/armodel/writer/r4x/arxml_writer_r4_3_1.py`, `src/armodel/writer/r4x/arxml_writer_r23_11.py`, `src/armodel/arxml_io.py`, `src/armodel/release.py`, `tests/test_armodel/test_arxml_io.py`
- Test: `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`

- [ ] **Step 1: Write the failing test**

```python
"""Tests for the R4.x writer hierarchy before any methods are moved."""

import pytest

from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


def test_mro_order():
    assert ARXMLWriterR4_0_3.__mro__[:4] == (ARXMLWriterR4_0_3, BaseARXMLWriterR4x, ARXMLWriter, object)
    for release_writer in (ARXMLWriterR4_3_1, ARXMLWriterR23_11):
        assert release_writer.__mro__[:4] == (release_writer, BaseARXMLWriterR4x, ARXMLWriter, object)


def test_base_class_is_abstract():
    with pytest.raises(TypeError, match="BaseARXMLWriterR4x is an abstract class."):
        BaseARXMLWriterR4x()


def test_r4_0_3_writer_saves_a_small_document(tmp_path):
    from armodel.models import AUTOSAR

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.0.3")
    target = tmp_path / "small.arxml"
    ARXMLWriterR4_0_3(options={"validate": False}).save(str(target), document)
    assert target.exists()
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `uv run pytest tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py -v`
Expected: `FAILED` with `ModuleNotFoundError` for `arxml_writer_r4_0_3` / `base_arxml_writer_r4x`.

- [ ] **Step 3: Create the two classes**

`src/armodel/writer/r4x/base_arxml_writer_r4x.py`:

```python
"""Abstract base for the AUTOSAR 4.x ARXML writers."""

from armodel.writer.base.arxml_writer import ARXMLWriter


class BaseARXMLWriterR4x(ARXMLWriter):
    """Common base of the AUTOSAR 4.x writers."""

    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterR4x:
            raise TypeError("BaseARXMLWriterR4x is an abstract class.")
        super().__init__(options)
```

`src/armodel/writer/r4x/arxml_writer_r4_0_3.py`:

```python
"""AUTOSAR R4.0.3 writer."""

from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


class ARXMLWriterR4_0_3(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R4.0.3."""
```

Do not export either class from `src/armodel/writer/__init__.py` or `src/armodel/__init__.py`: the release writers are imported from their own modules today and these follow that pattern. `ARXMLWriter` stays exported from both.

- [ ] **Step 4: Re-parent the two release writers**

In `src/armodel/writer/r4x/arxml_writer_r4_3_1.py`:
- Replace line 175 `class ARXMLWriterR4_3_1(ARXMLWriter):` with `class ARXMLWriterR4_3_1(BaseARXMLWriterR4x):`.
- Replace the bare `    ARXMLWriter,` entry at line 19 inside `from armodel.writer.base.arxml_writer import (` with `    BaseARXMLWriterR4x,` and move that name out: delete the line from the block and add `from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x` immediately after the closing `)` at line 172. `ARXMLWriter` is used nowhere else in this file.

In `src/armodel/writer/r4x/arxml_writer_r23_11.py`:
- Replace line 34 `class ARXMLWriterR23_11(ARXMLWriter):` with `class ARXMLWriterR23_11(BaseARXMLWriterR4x):`.
- Replace `    ARXMLWriter,` at line 7 in the import block with nothing and add `from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x` after the closing `)` at line 31.

Leave every override, model-name import and generated block byte-identical.

- [ ] **Step 5: Update the factory and its two stale comments**

In `src/armodel/arxml_io.py`:
- Add after line 12: `from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3`.
- Change `_WRITERS` at lines 25–28 to:

```python
_WRITERS: Dict[str, Type[ARXMLWriter]] = {
    "4.0.3": ARXMLWriterR4_0_3,
    "4.3.1": ARXMLWriterR4_3_1,
    "R23-11": ARXMLWriterR23_11,
}
```

- Change `create` (lines 65–72) to:

```python
    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLWriter:
        writer_class = _WRITERS.get(release or "", ARXMLWriterR4_0_3)
        if release is not None and writer_class is ARXMLWriterR4_0_3:
            logger.warning("No dedicated ARXML writer for release <%s>; using ARXMLWriterR4_0_3" % release)
        writer = writer_class(options)
        writer.release = release
        return writer
```

  The new warning still contains lowercase `"writer"`, so `test_factory_warns_when_a_declared_release_has_no_dedicated_class` keeps its `len(writer_warnings) == 1`.
- Reword the `create` docstring at line 63: `"""Simple factory: document release -> writer class, R4.0.3 writer as fallback."""`

In `src/armodel/release.py` lines 8–9, reword to:
```python
#: R4.0.3 behaviour is the fallback for documents without an explicit release;
#: the base ARXMLWriter is abstract and is never used as a fallback.
```

- [ ] **Step 6: Update `test_arxml_io.py`**

Apply these exact edits to `tests/test_armodel/test_arxml_io.py`:
- Add `from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3` after line 13.
- Line 60: `assert type(ARXMLWriterFactory.create("4.2.2")) is ARXMLWriterR4_0_3`.
- Add a new test after `test_factory_is_silent_for_mapped_and_undeclared_releases`:

```python
def test_factory_selects_the_r4_0_3_writer_without_warning(caplog):
    with caplog.at_level(logging.WARNING, logger="armodel.arxml_io"):
        assert type(ARXMLWriterFactory.create("4.0.3")) is ARXMLWriterR4_0_3
    assert caplog.records == []
```

- The existing `from armodel.writer.base.arxml_writer import ARXMLWriter` import becomes unused after Task 3 rewrites the value uses at lines 40–43 and 60. Task 3's rewrite removes unused imports, so do not add another one here.

- [ ] **Step 7: Run the tests to verify they pass**

Run: `uv run pytest tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py tests/test_armodel/test_arxml_io.py -v`
Expected: all pass. `ARXMLWriter()` still succeeds at this point — that changes in Task 6.

- [ ] **Step 8: Commit**

```bash
git add src/armodel/writer/r4x/base_arxml_writer_r4x.py src/armodel/writer/r4x/arxml_writer_r4_0_3.py src/armodel/writer/r4x/arxml_writer_r4_3_1.py src/armodel/writer/r4x/arxml_writer_r23_11.py src/armodel/arxml_io.py src/armodel/release.py tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py tests/test_armodel/test_arxml_io.py
git commit -m "feat: add abstract R4.x writer base and R4.0.3 concrete writer"
```

---

## Task 3: Mechanical test rewrite and the remaining-reference guard

**Files:** Modify ~1,006 `.py` files under `tests/`; append to `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`.

- [ ] **Step 1: Write the failing guard**

Append to `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`:

```python
def test_other_tests_only_use_ARXMLWriter_for_types():
    import ast

    tests_root = Path(__file__).resolve().parents[3] / "tests"
    for path in sorted(tests_root.rglob("*.py")):
        if path == Path(__file__):
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
        for node in ast.walk(tree):
            if not isinstance(node, ast.Name) or node.id != "ARXMLWriter":
                continue
            parent = parents.get(node)
            allowed = isinstance(parent, (ast.arg, ast.FunctionDef, ast.AsyncFunctionDef, ast.AnnAssign)) or (
                isinstance(parent, ast.Subscript)
                and isinstance(parent.value, ast.Name)
                and parent.value.id == "Type"
            )
            assert allowed, "%s:%s still uses ARXMLWriter as a value" % (path, node.lineno)
```

Add `from pathlib import Path` at the top of the file.

- [ ] **Step 2: Run the guard to verify it fails**

Run: `uv run pytest tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py::test_other_tests_only_use_ARXMLWriter_for_types -q`
Expected: `FAILED`, pointing at a test file that constructs `ARXMLWriter`.

- [ ] **Step 3: Run the one-off mechanical rewrite**

Run from the repository root (this script is not committed):

```bash
.venv/bin/python - <<'PY'
import re
from pathlib import Path

TYPE_USE = re.compile(r"->\s*ARXMLWriter\b|Type\[ARXMLWriter\]")
TOKEN = re.compile(r"\bARXMLWriter\b")

changed = 0
for path in sorted(Path("tests").rglob("*.py")):
    text = path.read_text(encoding="utf-8")
    if "ARXMLWriter" not in text:
        continue
    keep_type = bool(TYPE_USE.search(text))
    text = text.replace("-> ARXMLWriter", "-> __TYPE_ARXMLWRITER__")
    text = text.replace("Type[ARXMLWriter]", "Type[__TYPE_ARXMLWRITER__]")
    text = TOKEN.sub("ARXMLWriterR4_0_3", text)
    text = text.replace(
        "from armodel.writer.base.arxml_writer import ARXMLWriterR4_0_3",
        "from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3",
    )
    text = text.replace(
        "from armodel import AUTOSAR, ARXMLParser, ARXMLWriterR4_0_3",
        "from armodel import AUTOSAR, ARXMLParser\nfrom armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3",
    )
    text = text.replace("__TYPE_ARXMLWRITER__", "ARXMLWriter")
    old_import = "from armodel.writer.base.arxml_writer import ARXMLWriter\n"
    if keep_type and old_import not in text:
        marker = "from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3"
        if marker in text:
            text = text.replace(marker, marker + "\n" + old_import, 1)
    elif not keep_type:
        text = text.replace("    " + old_import, "")
        text = text.replace(old_import, "")
    path.write_text(text, encoding="utf-8")
    changed += 1
print("rewrote", changed, "test files")
PY
```

Expected: `rewrote ~1030 test files`. The word-boundary regex deliberately leaves `AbstractARXMLWriter` and `ConcreteARXMLWriter` in `tests/test_armodel/writer/r4x/test_abstract_arxml_writer.py` untouched. The 32 `-> ARXMLWriter` return annotations and the single `Type[ARXMLWriter]` in `tests/integration_tests/test_versioned_writer_loss.py` are protected and keep their original import.

- [ ] **Step 4: Check the rewrite**

Run: `uv run pytest tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py::test_other_tests_only_use_ARXMLWriter_for_types -q`
Expected: `1 passed`.

Run: `npm run black-check`
Expected: no diff. If black reports formatting changes, run `npm run black` and re-run the guard.

- [ ] **Step 5: Run the full suite**

Run: `python scripts/run_tests.py --no-coverage`
Expected: all tests pass. Spot-check that `git diff --stat` shows ~1,000 test files changed and that `grep -rn '\bARXMLWriter(' tests --include='*.py'` returns only the comment at `tests/test_armodel/parser/test_implementation_data_type.py:137` if that line was intentionally left as a comment.

- [ ] **Step 6: Commit**

```bash
git add -A tests
git commit -m "test: construct R4.0.3 writer in tests, keep ARXMLWriter for annotations"
```

---

## Task 4: Documentation rewrite (all 27 snippets), conventions, changelog

**Files:** Modify the hand-written docs listed in the file-structure section.

- [ ] **Step 1: List every snippet before editing**

Run: `grep -rn 'ARXMLWriter(' README.md CLAUDE.md docs --include='*.md' --include='*.rst'`
Expected: 27 `writer = ARXMLWriter(...)` code snippets plus prose mentions in plan documents (leave prose in `docs/plan/` alone).

- [ ] **Step 2: Replace each snippet with the factory**

For every code snippet, change the import to `from armodel.arxml_io import ARXMLWriterFactory` (keep any other imports on the same line) and change the construction to:

```python
writer = ARXMLWriterFactory.create_for_document(document)
```

The one exception is `README.md:146`, which passes options; it becomes:

```python
writer = ARXMLWriterFactory.create_for_document(document, options={"validate": False})
```

Two blocks reference `document` without defining it in the same snippet (`docs/api/writer.rst:44-54`, `docs/api/cli.rst:160-182`); leave that as it was — this task changes only the writer construction and its import.

- [ ] **Step 3: Document the hierarchy**

Append to `docs/development/parser_writer_conventions.md` after the existing `Version-specific reader/writer classes` section:

```markdown
### Writer hierarchy and where a new method goes

`ARXMLWriter` is abstract and holds the methods shared by no single release,
including `save()` and `_validateDocument()`. `BaseARXMLWriterR4x` inherits it
and holds the methods used by AUTOSAR 4.0.3. The concrete writers
`ARXMLWriterR4_0_3`, `ARXMLWriterR4_3_1` and `ARXMLWriterR23_11` inherit that
base; the last two add only overrides that drop members removed by their XSD.

A new writer method for a class declared by the 4.0.3 XSD goes into
`src/armodel/writer/r4x/base_arxml_writer_r4x.py`. Every other new writer method
goes into `src/armodel/writer/base/arxml_writer.py`. Writer tests construct
`ARXMLWriterR4_0_3()`.
```

Also reword the existing statements at lines 193 and 212–219 that call `ARXMLWriter` the default/fallback implementation; the fallback is now `ARXMLWriterR4_0_3`.

- [ ] **Step 4: Add the changelog entry**

Insert under `Version 1.9.10 (Unreleased)` in `docs/changelog.rst`, before the first existing bullet:

```rst
* Added the abstract ``BaseARXMLWriterR4x`` and a concrete
  ``ARXMLWriterR4_0_3``; R4.0.3 documents now use a dedicated writer.
  ``ARXMLWriter`` is abstract: code that constructed it directly must use
  ``ARXMLWriterFactory.create_for_document(document)`` or a release-specific
  writer instead
```

- [ ] **Step 5: Verify and commit**

Run: `grep -rn 'ARXMLWriter(' README.md CLAUDE.md docs --include='*.md' --include='*.rst'`
Expected: no `writer = ARXMLWriter(` remains outside `docs/plan/`.

```bash
git add README.md CLAUDE.md docs
git commit -m "docs: use the writer factory and document the 4.x writer hierarchy"
```

---

## Task 5: Make the writer-file readers see both files

**Files:** Modify `scripts/generate_version_writer_overrides.py`, `.agents/skills/sync-autosar-class/audit_class.py`, `scripts/audit_legacy_checklists.py`, `scripts/rename_enum_values.py`.

Do this **before** the move: `base_arxml_writer_r4x.py` is still empty, so the generator's `--check` must remain green throughout.

- [ ] **Step 1: Write the failing test**

Append to `tests/test_scripts/test_generate_version_writer_overrides.py`:

```python
def test_base_functions_cover_the_r4x_base_file():
    import ast

    base = generator._base_functions()
    assert generator._BASE_FUNCTIONS is not None
    assert "save" in base  # from arxml_writer.py
    r4x_path = REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
    tree = ast.parse(r4x_path.read_text(encoding="utf-8"))
    r4x_names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert all(name in base for name in r4x_names)
```

`r4x_names` is empty today and non-empty after Task 6, so this test proves both that `_base_functions()` still reads the original writer and that it picks up the new file.

- [ ] **Step 2: Run the test to verify it fails**

Run: `uv run pytest tests/test_scripts/test_generate_version_writer_overrides.py::test_base_functions_cover_the_r4x_base_file -q`
Expected: `FAILED` (the generator does not know the new path).

- [ ] **Step 3: Update `_base_functions()`**

In `scripts/generate_version_writer_overrides.py`, add next to line 35:

```python
BASE_WRITER_R4X = REPO_ROOT / "src/armodel/writer/r4x/base_arxml_writer_r4x.py"
```

Replace lines 193–197 with:

```python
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
```

- [ ] **Step 4: Update the sync-skill audit tool**

In `.agents/skills/sync-autosar-class/audit_class.py`, add after line 194:

```python
BASE_WRITER_R4X = Path("src/armodel/writer/r4x/base_arxml_writer_r4x.py")
WRITER_FILES = (WRITER, BASE_WRITER_R4X)
```

Apply these exact substitutions:
- Line 1542: `collect_calls(WRITER)` → `collect_calls(WRITER) | collect_calls(BASE_WRITER_R4X)`
- Lines 1573, 2535, 2616: `collect_calls(WRITER)` → `collect_calls(WRITER) | collect_calls(BASE_WRITER_R4X)` (line 2616's expression becomes `... [hit_fn] | collect_calls(BASE_WRITER_R4X).get(hit_fn, set())`)
- Lines 1596, 2540: `known_helper_names(WRITER, ABSTRACT_WRITER)` → `known_helper_names(WRITER, BASE_WRITER_R4X, ABSTRACT_WRITER)`
- Line 1731: `_writer_lines()` returns `tuple(read(WRITER).splitlines()) + tuple(read(BASE_WRITER_R4X).splitlines())` (guard with `if BASE_WRITER_R4X.exists()`).

`read()` at line 349 is unchanged; it is the path-agnostic reader.

- [ ] **Step 5: Update the other two tools**

In `scripts/audit_legacy_checklists.py` replace line 33 with:

```python
WRITER_PATHS = (
    ROOT / "src" / "armodel" / "writer" / "arxml_writer.py",
    ROOT / "src" / "armodel" / "writer" / "base_arxml_writer_r4x.py",
)
```

Replace lines 349 and 416 with:

```python
    writer_text = "\n".join(path.read_text(encoding="utf-8", errors="replace") for path in WRITER_PATHS if path.exists())
```

In `scripts/rename_enum_values.py`, insert into `MAP_FILES` after line 16:

```python
    os.path.join("src", "armodel", "writer", "base_arxml_writer_r4x.py"),
```

- [ ] **Step 6: Verify and commit**

Run: `uv run pytest tests/test_scripts/test_generate_version_writer_overrides.py -q`
Expected: all pass, including `test_generated_sections_are_up_to_date` (`--check` returns 0 — the generated R4.3.1/R23-11 files are byte-identical).

Run: `uv run pytest tests/test_scripts/test_audit_class_write_order.py tests/test_scripts/test_audit_class_version_override.py tests/test_scripts/test_audit_class_xsd_members.py -q`
Expected: all pass.

```bash
git add scripts/generate_version_writer_overrides.py .agents/skills/sync-autosar-class/audit_class.py scripts/audit_legacy_checklists.py scripts/rename_enum_values.py tests/test_scripts/test_generate_version_writer_overrides.py
git commit -m "fix: writer-file tools read both the base and R4.x writer files"
```

---

## Task 6: Move the methods and make `ARXMLWriter` abstract

**Files:** Modify `src/armodel/writer/base/arxml_writer.py`, `src/armodel/writer/r4x/base_arxml_writer_r4x.py`, `pyproject.toml`, and append two tests to `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`.

- [ ] **Step 1: Confirm the ty override syntax against the pinned binary**

Run: `uv run ty --version`
Expected: `ty 1.1.0 (...)`. The file-scoped override is `[[tool.ty.overrides]]` with `include` plus `[tool.ty.overrides.rules]`; the rule is `missing-attribute` (the old `unresolved-attribute` name is an alias).

- [ ] **Step 2: Add the failing abstract-guard and no-overlap tests**

Append to `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`:

```python
def test_base_writer_is_abstract():
    with pytest.raises(TypeError, match="ARXMLWriter is an abstract class."):
        ARXMLWriter()


def test_no_method_is_defined_in_both_writer_classes():
    import ast

    def method_names(path):
        tree = ast.parse(Path(path).read_text(encoding="utf-8"))
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name in ("ARXMLWriter", "BaseARXMLWriterR4x"))
        return {n.name for n in cls.body if isinstance(n, ast.FunctionDef)} - {"__init__"}

    writer = Path(__file__).resolve().parents[4] / "src/armodel/writer/base/arxml_writer.py"
    base = writer.with_name("base_arxml_writer_r4x.py")
    assert not (method_names(writer) & method_names(base))
```

Note `parents[4]` is the repository root from `tests/test_armodel/writer/<file>.py`.

- [ ] **Step 3: Run the guard tests to verify they fail**

Run: `uv run pytest tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py -q`
Expected: `2 failed` — `ARXMLWriter()` is still concrete, and the base has no methods yet.

- [ ] **Step 4: Record the pre-move commit and baseline output hashes**

```bash
PRE=$(git rev-parse HEAD) && echo "$PRE" > /tmp/base_writer_pre_commit
git rev-parse HEAD:src/armodel/writer/base/arxml_writer.py
```

Save the current working-tree SHA-256 of `src/armodel/writer/base/arxml_writer.py` for the text-comparison check in Step 7. Also capture the baseline writer-output digests for Task 7:

```bash
.venv/bin/python - <<'PY' > /tmp/writer_output_sha_baseline.txt
import hashlib
from pathlib import Path
import xml.etree.ElementTree as ET

from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11

root = Path("tests/integration_tests/test_files")
files = sorted(path for path in root.glob("*.arxml") if ET.parse(str(path)).getroot().tag == "{http://autosar.org/schema/r4.0}AUTOSAR")
for writer in (ARXMLWriter, ARXMLWriterR4_3_1, ARXMLWriterR23_11):
    for path in files:
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        ARXMLParser().load(str(path), document)
        target = Path("/tmp/baseline-output.arxml")
        writer(options={"validate": False}).save(str(target), document)
        print(writer.__name__, path.name, hashlib.sha256(target.read_bytes()).hexdigest())
PY
```

Expected: a non-empty file with one line per (writer, fixture) pair.

- [ ] **Step 5: Move the methods with a deterministic, reviewed cut/paste**

Run from the repository root. The script removes whole method blocks by AST line numbers and pastes their exact text into the base file in original order; it never edits a method body:

```bash
.venv/bin/python - <<'PY'
import ast
import sys
from pathlib import Path

sys.path.insert(0, "scripts")
import analyze_base_arxml_writer_r4x as analyzer
from generate_version_writer_overrides import _base_bindings, _import_sort_key, _needed_names, _subelement_target  # noqa: F401

writer_path = Path("src/armodel/writer/base/arxml_writer.py")
base_path = Path("src/armodel/writer/r4x/base_arxml_writer_r4x.py")
text = writer_path.read_text(encoding="utf-8")
tree = ast.parse(text)
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "ARXMLWriter")
methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
move, _stay = analyzer.selection()
moved = [methods[name] for name in move]

lines = text.splitlines(keepends=True)
ranges = {(node.lineno - 1, node.end_lineno) for node in moved}
kept = [line for index, line in enumerate(lines) if not any(start <= index < end for start, end in ranges)]
new_writer = "".join(kept)
new_writer = new_writer.replace(
    "    def __init__(self, options=None) -> None:\n        super().__init__(options)\n",
    "    def __init__(self, options=None) -> None:\n"
    "        if type(self) is ARXMLWriter:\n"
    "            raise TypeError(\"ARXMLWriter is an abstract class.\")\n"
    "        super().__init__(options)\n",
    1,
)

needed = _needed_names(moved, _base_bindings(tree)) | {"ARXMLWriter"}
names = sorted(needed, key=_import_sort_key)
imports = "from armodel.writer.base.arxml_writer import (\n" + "".join("    %s,\n" % name for name in names) + ")\n"
bodies = "".join("".join(lines[node.lineno - 1 : node.end_lineno]) + "\n" for node in moved)
new_base = (
    '"""Abstract base for the AUTOSAR 4.x ARXML writers."""\n\n'
    + imports
    + "\n\nclass BaseARXMLWriterR4x(ARXMLWriter):\n"
    + '    """Common base of the AUTOSAR 4.x writers."""\n\n'
    + "    def __init__(self, options=None) -> None:\n"
    + "        if type(self) is BaseARXMLWriterR4x:\n"
    + '            raise TypeError("BaseARXMLWriterR4x is an abstract class.")\n'
    + "        super().__init__(options)\n\n"
    + bodies
)
writer_path.write_text(new_writer, encoding="utf-8")
base_path.write_text(new_base, encoding="utf-8")
print("moved", len(moved), "methods;", len(names), "imported names")
PY
```

Expected: `moved ~1021 methods; ~1084 imported names`. The `arxml_writer.py` import block is untouched — only whole method blocks and the three-line `__init__` guard were removed/changed. `arxml_writer.py` shrinks from 22,801 lines to about 12,200.

- [ ] **Step 6: Apply the ty and ruff configuration**

In `pyproject.toml`, change the per-file-ignore entry to:

```toml
"src/armodel/writer/base/arxml_writer.py" = ["I001", "E402", "F401"]
```

Append to the end of the file:

```toml
[[tool.ty.overrides]]
include = ["src/armodel/writer/base/arxml_writer.py"]

[tool.ty.overrides.rules]
missing-attribute = "ignore"
```

`F401` is needed because ~692 of the 1,583 imported names are now used only through re-export; `missing-attribute` is needed because staying methods now call methods defined on the subclass. No other file gets an override.

- [ ] **Step 7: Prove the move**

```bash
PRE=$(cat /tmp/base_writer_pre_commit)
uv run python scripts/analyze_base_arxml_writer_r4x.py --against "$PRE"
```

Expected: "selected by ref but still in ARXMLWriter" and "in BaseARXMLWriterR4x but not selected by ref" list only the exceptions reviewed from the report in Task 1 (normally empty, or just the four review-A methods if the hand review corrected them).

Verify method text is unchanged, using the pre-move commit as reference:

```bash
.venv/bin/python - <<'PY'
import ast
import subprocess
from pathlib import Path

pre = Path("/tmp/base_writer_pre_commit").read_text().strip()
old = subprocess.check_output(["git", "show", "%s:src/armodel/writer/base/arxml_writer.py" % pre], text=True)

def bodies(source):
    tree = ast.parse(source)
    return {
        n.name: ast.get_source_segment(source, n)
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name not in ("__init__", "save", "_validateDocument")
    }

old_bodies = bodies(old)
new_bodies = {}
for path in ("src/armodel/writer/base/arxml_writer.py", "src/armodel/writer/r4x/base_arxml_writer_r4x.py"):
    new_bodies.update(bodies(Path(path).read_text(encoding="utf-8")))
assert len(old_bodies) == len(new_bodies), (len(old_bodies), len(new_bodies))
assert all(old_bodies[name] == new_bodies[name] for name in old_bodies)
print("all", len(old_bodies), "method bodies are byte-identical")
PY
```

Expected: `all 1962 method bodies are byte-identical`.

Check the diff shape:

```bash
git diff -- src/armodel/writer/base/arxml_writer.py | grep -E '^\+' | grep -v '^+++' | grep -v 'abstract class'
```

Expected: no added lines other than the `__init__` guard.

- [ ] **Step 8: Run the full verification**

```bash
uv run pytest tests/ -q
npm run lint
npm run black-check
uv run python -c "import armodel; print(armodel.ARXMLWriter)"
.venv/bin/python scripts/generate_version_writer_overrides.py --check
```

Expected: suite green; lint green; black-check clean; import prints `<class 'armodel.writer.base.arxml_writer.ARXMLWriter'>`; override generator reports nothing stale.

- [ ] **Step 9: Commit**

```bash
git add src/armodel/writer/base/arxml_writer.py src/armodel/writer/r4x/base_arxml_writer_r4x.py pyproject.toml tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py
git commit -m "refactor: move R4.0.3 methods into BaseARXMLWriterR4x and make ARXMLWriter abstract"
```

---

## Task 7: SHA parity, R4.0.3 fixtures, final verification

**Files:** Add `tests/integration_tests/test_r4_0_3_roundtrip.py` only if the probe passes.

- [ ] **Step 1: Probe the five real 4.0.3 fixtures before adding a test**

Run this probe as a script first — do not add a failing test:

```bash
.venv/bin/python - <<'PY'
from pathlib import Path
from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

names = ["BswM_Bswmd.arxml", "SoftwareComponents.arxml", "BswMMode.arxml", "AUTOSAR_Datatypes.arxml", "CanSystem.arxml"]
root = Path("tests/integration_tests/test_files")
for name in names:
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.0.3")
    ARXMLParser().load(str(root / name), document)
    try:
        ARXMLWriterR4_0_3().save("/tmp/" + name, document)
        print(name, "OK")
    except Exception as exc:
        print(name, "FAIL", type(exc).__name__, str(exc)[:200])
PY
```

If all five print `OK`, create the integration test in Step 2. If any fail, do **not** create a failing test: append the failures to `docs/plan/sync-todo/` as the R4.0.3 trimming to-do and continue to Step 3.

- [ ] **Step 2: Add the integration test (conditional on Step 1)**

```python
"""Round-trip the real R4.0.3 fixtures through the dedicated writer."""

from pathlib import Path

import pytest

from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES = (
    "BswM_Bswmd.arxml",
    "SoftwareComponents.arxml",
    "BswMMode.arxml",
    "AUTOSAR_Datatypes.arxml",
    "CanSystem.arxml",
)


@pytest.mark.integration
@pytest.mark.parametrize("name", FIXTURES)
def test_r4_0_3_fixture_round_trips_with_validation(name, tmp_path):
    source = REPO_ROOT / "tests" / "integration_tests" / "test_files" / name
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.0.3")
    ARXMLParser().load(str(source), document)
    target = tmp_path / name
    ARXMLWriterR4_0_3().save(str(target), document)
    assert target.exists()
```

- [ ] **Step 3: Verify writer output is byte-identical after the move**

Compare SHA-256 digests against `/tmp/writer_output_sha_baseline.txt` (captured in Task 6 Step 4):

```bash
.venv/bin/python - <<'PY' > /tmp/writer_output_sha_after.txt
import hashlib
from pathlib import Path
import xml.etree.ElementTree as ET

from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11

root = Path("tests/integration_tests/test_files")
files = sorted(path for path in root.glob("*.arxml") if ET.parse(str(path)).getroot().tag == "{http://autosar.org/schema/r4.0}AUTOSAR")
for writer in (ARXMLWriterR4_0_3, ARXMLWriterR4_3_1, ARXMLWriterR23_11):
    for path in files:
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        ARXMLParser().load(str(path), document)
        target = Path("/tmp/baseline-output.arxml")
        writer(options={"validate": False}).save(str(target), document)
        print("ARXMLWriter" if writer is ARXMLWriterR4_0_3 else writer.__name__, path.name, hashlib.sha256(target.read_bytes()).hexdigest())
PY
diff /tmp/writer_output_sha_baseline.txt /tmp/writer_output_sha_after.txt
```

Expected: no differences. The baseline's `ARXMLWriter` label is mapped to the new `ARXMLWriterR4_0_3`; all other lines must match exactly. Then run:

```bash
uv run pytest tests/integration_tests/test_versioned_writer_loss.py tests/integration_tests/test_roundtrip.py -q
```

Expected: all pass; no output difference is accepted. Then:

```bash
python scripts/run_tests.py --no-coverage
npm run lint
npm run black-check
uv run python -c "from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3; from armodel import AUTOSAR; print(ARXMLWriterR4_0_3, AUTOSAR)"
```

- [ ] **Step 4: Commit (only if Step 2 created a test)**

```bash
git add tests/integration_tests/test_r4_0_3_roundtrip.py
git commit -m "test: round-trip the R4.0.3 fixtures through ARXMLWriterR4_0_3"
```

---

## Self-review checklist (run before handing off)

- [ ] **Spec coverage:** hierarchy (T2/T6), R4.x base content and verbatim move (T1/T6), `ARXMLWriter` abstract (T6), empty R4.0.3 leaf (T2), re-parenting (T2), dispatchers/mixed methods unchanged (T1), read-only analysis script and test (T1), hand-move proof via `--against` and text comparison (T6), byte-identical imports of `arxml_writer.py` (T6), abstract guards (T2/T6), factory and comments (T2), test rewrite and guard (T3), R4.0.3 round-trip (T7), docs (T4), four writer-file tools (T5), sync-skill follow-up documented in conventions (T4), out-of-scope items untouched (no trimming, no R4.3.1/R23-11 output change, no parser work).
- [ ] **Placeholder scan:** no `TBD`, `TODO`, "similar to Task N", or code-changing step without code. The one conditional (T7 Step 2) is a spec-mandated gate, not a placeholder: the probe command and exact test code are both given.
- [ ] **Type consistency:** `BaseARXMLWriterR4x`, `ARXMLWriterR4_0_3`, `ARXMLWriterFactory.create_for_document`, `analyzer.selection`, `generator._subelement_target`, `_needed_names`, `_import_sort_key`, and the exception messages match across all tasks.
