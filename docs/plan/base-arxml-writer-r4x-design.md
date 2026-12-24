# BaseARXMLWriterR4x: abstract writer base for the AUTOSAR 4.x releases

Status: approved design, not yet implemented (2026-12-19).

## Why

`ARXMLWriter` (`src/armodel/writer/base/arxml_writer.py`) is the union of every release the package supports: 1,965 methods, of which `ARXMLWriterR4_3_1` and `ARXMLWriterR23_11` override 127 and 21 to drop elements their XSD marks as removed. The first 4.x release, R4.0.3, has no writer, and there is no class to hold what the 4.x writers share.

This design adds that class. `BaseARXMLWriterR4x` receives the methods R4.0.3 uses, `ARXMLWriterR4_0_3` is its concrete leaf, and the two existing release writers become its children. It is a move only: nothing is trimmed, and no output changes. The R4.3.1 and R23-11 overrides are untouched, and a method that also writes elements 4.0.3 does not define moves unchanged.

## Decisions

| # | Decision | Choice |
|---|---|---|
| 1 | Hierarchy | `ARXMLWriter` → `BaseARXMLWriterR4x` → `ARXMLWriterR4_0_3`, `ARXMLWriterR4_3_1`, `ARXMLWriterR23_11` |
| 2 | Content of the base | The methods R4.0.3 uses, moved out of `ARXMLWriter` (not copied) |
| 3 | `ARXMLWriter` afterwards | Abstract; keeps the other methods, untouched |
| 4 | `ARXMLWriterR4_0_3` | Empty concrete class |
| 5 | R4.3.1 and R23-11 | Re-parented only; overrides untouched |
| 6 | Methods that also write later-release elements | Moved unchanged; trimming is later work |
| 7 | Choosing the members | A read-only analysis script reports them; the move is done by hand |
| 8 | Tests | Follow their method: `ARXMLWriter()` becomes `ARXMLWriterR4_0_3()` |
| 9 | Imports of `arxml_writer.py` | Kept byte-identical (correction, see below) |

The name follows the existing convention (`ARXMLWriterR4_3_1`). It names the purpose, the common base of the 4.x writers; today its content is R4.0.3.

## Current state

Measured on `main` at `b7cc77687`.

- `ARXMLWriter` has 1,965 methods in 22,801 lines; 19,218 lines are method bodies.
- `ARXMLWriterFactory` maps only `4.3.1` and `R23-11`. A document with any other declared release gets `ARXMLWriter` plus a warning; a document with no release gets `ARXMLWriter` silently.
- 1,006 test files build the writer themselves: 3,012 `ARXMLWriter(...)` constructions and 33 `ARXMLWriter.__new__(ARXMLWriter)`, through 1,047 import lines. Tests import only the name `ARXMLWriter` from that module.
- Eight documentation snippets construct `ARXMLWriter(`: `README.md` (2), `docs/index.rst`, `CLAUDE.md`, `docs/api/writer.rst` (3), `docs/api/cli.rst`.
- The 4.0.3 XSD (`src/armodel/validation/schemas/R4.0.3/AUTOSAR_4-0-3.xsd`) declares 866 groups and has no `atp.Status="removed"` markers. Its root sequence is ADMIN-DATA, INTRODUCTION, AR-PACKAGES, so `save()` needs no change.

## Target hierarchy

```
AbstractARXMLWriter(ABC)
└─ ARXMLWriter                  abstract
│  │  keeps the 941 methods R4.0.3 does not use, plus __init__, save and _validateDocument
│  └─ BaseARXMLWriterR4x        abstract   (src/armodel/writer/r4x/base_arxml_writer_r4x.py)
│     │  the 1,021 methods R4.0.3 uses, moved verbatim
│     ├─ ARXMLWriterR4_0_3      concrete, empty   (src/armodel/writer/r4x/arxml_writer_r4_0_3.py)
│     ├─ ARXMLWriterR4_3_1      re-parented
│     └─ ARXMLWriterR23_11      re-parented
```

Every concrete writer still sees all 1,965 methods: the base inherits the 944 that stay. `src/armodel/writer/__init__.py` and `armodel/__init__.py` keep exporting `ARXMLWriter`, now the abstract class. The release writers are imported from their own modules today, and the two new classes follow that pattern.

## Which methods move

### The rule

A method of `ARXMLWriter` moves to `BaseARXMLWriterR4x` when both of these hold.

1. **It is reached.** It is called, directly or through other reached methods, from `save()` or from one of the three dispatchers `writeARPackageElement`, `writeARPackageElementRest` and `writeDiagnosticElement`. The dispatchers count as reached although they create only later-release elements themselves, because they dispatch to most writers. A method that no method calls is treated as reached when it writes a 4.0.3 class.
2. **It is R4.0.3 content.** One of:
   - *Element.* It creates, on its own element parameter, an element the 4.0.3 XSD declares: `ET.SubElement(<parameter>, "TAG")` or `self.<any>(<parameter>, "TAG", ...)`, with TAG an element name or a group name of the 4.0.3 XSD.
   - *Class.* The class it writes has a group of the same name in the 4.0.3 XSD (`writeX` and `setX` write `X`).
   - *Helper.* It creates no element on its own parameter.

`__init__`, `save` and `_validateDocument` never move.

The two conditions do different jobs. *Reached* keeps writers of later classes out of the base even when they write an element that 4.0.3 also has. *Class* lets in the parts of a 4.0.3 class that write only its later additions.

| Method | What it writes itself | Called by | Result |
|---|---|---|---|
| `writeBuildActionEnvironment` | `SDGS`, a 4.0.3 element | only `writeBuildActionManifest`, which writes a later class | stays |
| `writeAbstractCanCluster` | only CAN-FD and CAN-XL elements | `writeCanCluster`, which writes the 4.0.3 `CAN-CLUSTER` | moves |
| `writeCanNmEcu` | `CAN-NM-ECU`, a 4.0.3 element | only `writeBusDependentNmEcus`, whose element 4.0.3 does not have | stays, flagged for review |

"Creates an element" is detected by the same helper the override generator uses (`_subelement_target` in `scripts/generate_version_writer_overrides.py`), so the two tools cannot disagree about it.

The rule as first discussed moved every method that creates a 4.0.3 element plus the helpers they call, 1,064 methods. Checked against the call graph, 60 of those were writers that only later-release methods call, and 17 R4.0.3 methods were missing. The *reached* condition and the *Class* clause fix both; 1,004 methods are in both selections.

### What the rule selects

| Outcome | Methods | Why |
|---|---|---|
| Move | 1,021 | 827 create a 4.0.3 element, 143 qualify by their class alone, 48 are helpers, 3 are the dispatchers |
| Stay | 941 | 863 write only later-release elements, 74 are helpers only those call, 4 write a 4.0.3 class but are reached only through a later-release writer |
| Stay | 3 | `__init__`, `save`, `_validateDocument` |

The moved methods are 10,578 of the 19,218 method lines and need 1,084 module-level names.

707 of the moved methods write a class that has a group of the same name in 4.0.3. 542 of those write only elements of that group. The other 165 write 380 distinct elements that 4.0.3 does not define. Those 165 move unchanged; they are the later trimming work.

Moved methods call staying ones at 541 sites in 97 methods: the later-release children of those 165 and of the dispatchers. Staying methods call moved ones at 609 sites in 502 methods. Both directions resolve at run time because a concrete writer always has both classes behind it.

### Review before the move

The report is read by class family before anything is moved. Two lists get particular attention:

- The four methods that write a 4.0.3 class but stay, because the current writer reaches them only through a later-release container: `writeCanNmEcu`, `writeFlexrayNmEcu`, `writeUdpNmEcu` and `setCanControllerConfiguration`. The first three are decided together with `writeNmEcu` and `writeBusDependentNmEcus`.
- The 263 moved methods that create a 4.0.3 element but have no class of their own in 4.0.3, such as `setFrameMappings` and `setAnnotations`. A later-release writer that happens to write a common element such as `SDGS` or `CATEGORY` would be misplaced among them.

An exception is corrected by hand in the move and listed in the PR description.

## The analysis script

`scripts/analyze_base_arxml_writer_r4x.py` replaces nothing and writes nothing.

- Reads `src/armodel/writer/base/arxml_writer.py` and the hard-coded 4.0.3 XSD with `ast` and `xml.etree.ElementTree`; Python 3.8 compatible.
- Loads the generator by path, the way the generator loads `audit_class.py`, so it works when run as a script and when imported by a test.
- Default output: the counts above and the two review lists. `--list move` and `--list stay` print the method names. `--json` prints the same for a test.
- `--against <git-ref>` computes the selection on `arxml_writer.py` at that ref and compares it with where each method is defined now. It lists methods the ref selects that are still in `ARXMLWriter`, and methods in `BaseARXMLWriterR4x` the ref does not select. This is how the hand move is checked afterwards.
- No write mode, and no CI gate is built on it.

Its test, `tests/test_scripts/test_analyze_base_arxml_writer_r4x.py`, covers the rule on small synthetic sources and XSDs, including the three cases in the table above, that two runs give the same output, that the real tree gives non-empty lists with no method in both, and that a run leaves the writer file's hash unchanged.

## Moving the methods by hand

- The reviewed methods are cut out of `arxml_writer.py` and pasted into `base_arxml_writer_r4x.py` in their original order. Method text, including docstrings, is not edited.
- The base file is laid out as: module docstring, imports, the class with its `__init__` guard, then the methods. It is formatted by black at 200 chars and follows ruff's import sorting.
- Proof of the move, run after it: `analyze_base_arxml_writer_r4x.py --against <the commit before the move>` reports only the reviewed exceptions; every moved method's text equals its text at the previous commit; the diff of `arxml_writer.py` contains whole-method deletions, the abstract guard in `__init__`, and nothing else.
- `arxml_writer.py` shrinks from 22,801 lines to about 12,200.

## Imports: what stays as it is

**Correction to the approved design.** The design as discussed pruned from `arxml_writer.py` the imports that only moved methods use. Measurement rules that out: 83 of the 181 names the release writers import through `armodel.writer.base.arxml_writer` are among them, so pruning breaks `arxml_writer_r4_3_1.py` and `arxml_writer_r23_11.py`.

Therefore:

- The import block of `arxml_writer.py` stays byte-identical. The file keeps its ruff per-file ignores (`I001`, `E402`) and gains `F401`, because 692 of its 1,583 names are then used only through re-export.
- ~~The base imports the 1,084 names it needs the same way the release writers do: `from armodel.writer.base.arxml_writer import (...)`.~~
- ~~The release writers' imports do not change.~~

**Post-implementation correction (method placement).** A follow-up checklist cross-referenced every
writer method with the 4.0.3 XSD. The 280 `write*` and 33 `set*` methods that have no 4.0.3 class
group were returned to `arxml_writer.py`; they are container writers and helpers, not class
writers. The 310 methods whose minimum XSD release is 3.2.3 were also returned to
`arxml_writer.py`, so `BaseARXMLWriterR4x` holds only 4.0.3 XSD content: 405 writer methods,
plus the four reviewed exceptions moved by request. See
`docs/plan/writer/base-arxml-writer-r4x-model-checklist.md`, generated by
`scripts/generate_writer_checklist.py`.

**Post-implementation correction.** The re-export import chain was replaced with direct imports. `base_arxml_writer_r4x.py`, `arxml_writer_r4_3_1.py` and `arxml_writer_r23_11.py` now import model classes from their defining modules, in the order `arxml_writer.py` uses to avoid circular imports. With nothing re-exported, 696 unused imports were removed from `arxml_writer.py` and its `F401` ruff ignore was dropped. The override generator emits direct imports for newly needed names.

## ARXMLWriter becomes abstract

`ARXMLWriter.__init__` gets the guard the package already uses in `AbstractARXMLWriter`:

```python
if type(self) is ARXMLWriter:
    raise TypeError("ARXMLWriter is an abstract class.")
```

`BaseARXMLWriterR4x.__init__` has the same guard for its own name, then calls `super().__init__(options)`.

This is a breaking change for code outside the package that calls `ARXMLWriter()`; it is recorded in the changelog with the replacement.

Because staying methods now call methods defined in a subclass, `ty` reports `unresolved-attribute` for `arxml_writer.py`. A file-scoped override in `[tool.ty]` silences that rule for this one file; its exact syntax is confirmed against the pinned `ty` in the first task of the plan. No other file gets an override.

## ARXMLWriterR4_0_3

An empty concrete class in `src/armodel/writer/r4x/arxml_writer_r4_0_3.py`:

```python
class ARXMLWriterR4_0_3(BaseARXMLWriterR4x):
    """Writer for AUTOSAR R4.0.3."""
```

Its output is identical to what `ARXMLWriter` writes today for the same document.

## R4.3.1 and R23-11

Each release writer changes in two lines: the class line (`class ARXMLWriterR4_3_1(BaseARXMLWriterR4x)`) and the import of `BaseARXMLWriterR4x`. Overrides, imports of model names and generated blocks are untouched. Their output must stay byte-identical.

## Factory

`src/armodel/factory.py`:

```python
_WRITERS: Dict[str, Type[ARXMLWriter]] = {
    "4.0.3": ARXMLWriterR4_0_3,
    "4.3.1": ARXMLWriterR4_3_1,
    "R23-11": ARXMLWriterR23_11,
}
```

- `ARXMLWriterFactory.create` falls back to `ARXMLWriterR4_0_3` and warns only when the release is declared but not in the table: "No dedicated ARXML writer for release <4.2.2>; using ARXMLWriterR4_0_3". A document without a release stays silent.
- Return annotations stay `ARXMLWriter`. The parser side does not change.
- Two comments become untrue and are reworded: `release.py` line 8 (the base writer no longer implements the fallback) and the `create` docstring at `factory.py` line 63.

## Tests

Rewrite, mechanical, in step 1:

1. Every reference to `ARXMLWriter` in `tests/` that builds or inspects a writer becomes `ARXMLWriterR4_0_3`: the 3,012 constructions, the 33 `__new__` sites, the 8 `hasattr(ARXMLWriter, ...)` checks, and the `monkeypatch` and `inspect.getsource` sites. For a `hasattr` check this is also the stronger statement, because it covers the whole hierarchy.
2. `from armodel.writer.base.arxml_writer import ARXMLWriter` becomes `from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3` (1,047 lines, and the one test that imports the name from `armodel`).
3. A reference used as a type stays `ARXMLWriter`: the 32 `-> ARXMLWriter` return annotations and the one `Type[ARXMLWriter]`. Those files keep the old import next to the new one.
4. `test_arxml_io.py`: the fallback assertion at line 60 expects `ARXMLWriterR4_0_3`; a new assertion checks `create("4.0.3")` returns `ARXMLWriterR4_0_3` without a warning. The existing warning test keeps its count.

A test that subclasses `ARXMLWriter` would re-parent to `ARXMLWriterR4_0_3`; none exists today.

New tests:

- `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`: the MRO order; `ARXMLWriter()` and `BaseARXMLWriterR4x()` raise `TypeError`; `ARXMLWriterR4_0_3()` saves a small document; no method except `__init__` is defined in both `ARXMLWriter` and `BaseARXMLWriterR4x`.
- A guard in the same file: in every other file under `tests/`, the only uses of the name `ARXMLWriter` are imports and type annotations. The guard reads the parsed code, so comments and docstrings are not touched by the rewrite.
- The analysis script test described above.
- R4.0.3 round-trip: the five real 4.0.3 fixtures (`BswM_Bswmd.arxml`, `SoftwareComponents.arxml`, `BswMMode.arxml`, `AUTOSAR_Datatypes.arxml`, `CanSystem.arxml`) are saved through `ARXMLWriterR4_0_3` with schema validation on. It is added as an `integration`-marked test only if all five pass; otherwise the failures are reported and become part of the trimming to-do list, and no failing test is merged.

## Documentation

- The eight `ARXMLWriter(` snippets use the factory: `ARXMLWriterFactory.create_for_document(document)`, the call the round-trip suite already uses. This includes the snippet in `CLAUDE.md`.
- `docs/development/parser_writer_conventions.md` gets a short section on the writer hierarchy and where a new writer method goes.
- `docs/changelog.rst` records the new classes, the R4.0.3 writer and the breaking change to `ARXMLWriter()`.

## Tools that read the writer file

Four tools open `arxml_writer.py` by path and would otherwise see only half of the methods:

| Tool | Change |
|---|---|
| `scripts/generate_version_writer_overrides.py` | `_base_functions()` merges the methods of both files; the generated R4.3.1 and R23-11 files stay byte-identical, which the existing `--check` test proves |
| `.agents/skills/sync-autosar-class/audit_class.py` | The writer lookups (`collect_calls`, `known_helper_names`, `read`) cover both files |
| `scripts/audit_legacy_checklists.py` | `WRITER_PATH` reads both files |
| `scripts/rename_enum_values.py` | The base file is added to `MAP_FILES` |

`audit_class.py` belongs to the sync skill; its change is listed in the plan for approval before it is made.

## Sync skill follow-up

Not part of this work; proposed for the skill's own process:

- A new writer method for a class declared from 4.0.3 through the latest 4.x release (R26-11), absent from 2.x/3.x and not on a shared call path, goes into `base_arxml_writer_r4x.py`; 2.x/3.x-only methods go into `legacy/base_arxml_writer_legacy.py`, and everything else goes into `arxml_writer.py`.
- Writer tests construct `ARXMLWriterR4_0_3()`.

## Delivery

Two steps on one branch, each ending with the suite, `npm run lint` and `npm run black-check` green.

1. **Add the classes.** `base_arxml_writer_r4x.py` with the abstract guard and no methods, `arxml_writer_r4_0_3.py`, both release writers re-parented, the factory, the test rewrite, the documentation and the new guard tests. `ARXMLWriter` is still concrete and nothing has moved, so every rewritten test exercises exactly the code it did before.
2. **Move the methods.** Run the analysis script, review the report by family, move by hand, make `ARXMLWriter` abstract, update the four tools and the ruff and `ty` configuration, then verify.

## Verification

- `ARXMLWriter()` and `BaseARXMLWriterR4x()` raise `TypeError`; `ARXMLWriterR4_0_3()` works.
- The `--against` check and the text comparison show that exactly the reviewed methods moved.
- Before step 2 and after it, every fixture in `tests/integration_tests/test_files` is written by `ARXMLWriterR4_3_1`, `ARXMLWriterR23_11` and `ARXMLWriterR4_0_3`, and the SHA-256 of each result is compared. No difference is accepted.
- The five 4.0.3 fixtures validate against the 4.0.3 XSD when written by `ARXMLWriterR4_0_3`; the result is reported either way.
- `pytest tests/`, `npm run lint`, `npm run black-check`, and `import armodel` in a fresh interpreter.
- The override generator's `--check` test passes, which shows the R4.3.1 and R23-11 files did not change.

## Risks

- `main` changes daily. Both the test rewrite and the move are repeated after merging `main` in; the rewrite is mechanical, and the `--against` check tells whether a method added in between was filed correctly.
- The rule decides by element and class names. The review lists are where a wrong placement shows up; a wrong placement changes nothing in the output, because every concrete writer sees both classes.
- The move is a diff of about 10,500 lines. It is reviewable only through the checks above, not by reading.
- Tests of later-release features construct `ARXMLWriterR4_0_3`. This is accepted: they follow the method under test, and they are re-pointed when the per-version analysis places those methods.
- `ty` and ruff exceptions are file-scoped. A wider suppression would hide real errors in new code.

## Out of scope

- Trimming the 380 later-release elements from the 165 mixed methods.
- Analysing R4.3.1 or R23-11 membership, or moving any of the 941 methods that stay.
- Any change to what the R4.3.1 and R23-11 writers write.
- A parser counterpart for R4.0.3.
