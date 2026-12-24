"""Generate and validate the AUTOSAR version support and writer class table for every sync-todo class.

The document answers, for each class of ``docs/plan/sync-todo/SyncTodoIndex.md``: which release whose
schema is bundled declares it, and which writer class defines its ``write<Name>`` / ``set<Name>``
methods for each release that has a writer class.
"""

import argparse
import ast
import difflib
import functools
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, NamedTuple, Sequence, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
DOC_PATH = REPO_ROOT / "docs/plan/writer/version-writer-class-table.md"
INDEX_PATH = REPO_ROOT / "docs/plan/sync-todo/SyncTodoIndex.md"
SCHEMAS_ROOT = REPO_ROOT / "src/armodel/validation/schemas"
WRITER_ROOT = REPO_ROOT / "src/armodel/writer"
MODELS_ROOT = REPO_ROOT / "src/armodel/models"
XSD_NS = "{http://www.w3.org/2001/XMLSchema}"
INDEX_SECTION = re.compile(r"^## (.+)$")
INDEX_ROW = re.compile(r"^\| `([^`]+)`\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|")
#: Release -> concrete writer class, the table ``ARXMLWriterFactory`` dispatches on.
VERSION_WRITERS: Tuple[Tuple[str, str], ...] = (
    ("2.0", "ARXMLWriterR2_0"),
    ("2.1.18", "ARXMLWriterR2_1_18"),
    ("2.1.20", "ARXMLWriterR2_1_20"),
    ("3.0.1", "ARXMLWriterR3_0_1"),
    ("3.0.2", "ARXMLWriterR3_0_2"),
    ("3.0.3", "ARXMLWriterR3_0_3"),
    ("3.0.4", "ARXMLWriterR3_0_4"),
    ("3.0.5", "ARXMLWriterR3_0_5"),
    ("3.0.6", "ARXMLWriterR3_0_6"),
    ("3.0.7", "ARXMLWriterR3_0_7"),
    ("3.1.1", "ARXMLWriterR3_1_1"),
    ("3.1.2", "ARXMLWriterR3_1_2"),
    ("3.1.3", "ARXMLWriterR3_1_3"),
    ("3.1.4", "ARXMLWriterR3_1_4"),
    ("3.1.5", "ARXMLWriterR3_1_5"),
    ("3.2.1", "ARXMLWriterR3_2_1"),
    ("3.2.2", "ARXMLWriterR3_2_2"),
    ("3.2.3", "ARXMLWriterR3_2_3"),
    ("4.0.3", "ARXMLWriterR4_0_3"),
    ("4.1.1", "ARXMLWriterR4_1_1"),
    ("4.1.2", "ARXMLWriterR4_1_2"),
    ("4.1.3", "ARXMLWriterR4_1_3"),
    ("4.2.1", "ARXMLWriterR4_2_1"),
    ("4.2.2", "ARXMLWriterR4_2_2"),
    ("4.3.0", "ARXMLWriterR4_3_0"),
    ("4.3.1", "ARXMLWriterR4_3_1"),
    ("4.4.0", "ARXMLWriterR4_4_0"),
    ("R19-03", "ARXMLWriterR19_03"),
    ("R19-11", "ARXMLWriterR19_11"),
    ("R20-11", "ARXMLWriterR20_11"),
    ("R21-11", "ARXMLWriterR21_11"),
    ("R22-11", "ARXMLWriterR22_11"),
    ("R23-11", "ARXMLWriterR23_11"),
    ("R24-11", "ARXMLWriterR24_11"),
    ("R25-11", "ARXMLWriterR25_11"),
    ("R26-11", "ARXMLWriterR26_11"),
)
DECLARATION_TAGS: Tuple[str, ...] = ("complexType", "group", "simpleType")
DECLARATION_KINDS: Tuple[Tuple[str, str], ...] = (
    ("complexType", "class"),
    ("group", "abstract"),
    ("simpleType", "simpleType"),
)
ENUM_BASE = "AREnum"
PRIMITIVE_BASES = frozenset(("ARType", "ARLiteral", "Numerical", "PositiveInteger"))
NONE = "—"
NO_MATCH = "none"
REMOVED = "removed"
NO_WRITER = "no writer method"
PRESENT = "present"
DROPPED = "removed"
MISSING = "absent"
TICK = "✓"
CROSS = "✗"
SPECIAL_CELLS: Tuple[str, ...] = (NO_WRITER, REMOVED, NONE)
VARIANT_SUFFIXES: Tuple[str, ...] = ("_COMPACT", "_STRICT", "_PRIMITIVE_TEST")
#: Header lines that state the release a schema belongs to.
RELEASE_LINE = re.compile(r"^\s*(Part of (?:AUTOSAR |Standard )?Release:\s*\S.*?)\s*$", re.MULTILINE)
REVISION_LINE = re.compile(r"^\s*(Revision:\s*\d+)\s*$", re.MULTILINE)
DOCUMENT_VERSION_LINE = re.compile(r"^\s*(Document Version:\s*\S+)\s*$", re.MULTILINE)
HEADER_BYTES = 65536

Declaration = Tuple[str, bool]
IndexRow = Tuple[str, str, str, str]
WriterClass = Tuple[List[str], Set[str]]


class Release(NamedTuple):
    release: str
    part: str
    revision: str
    header: Tuple[str, ...]
    folders: Tuple[str, ...]
    schema: str
    declarations: Dict[str, Dict[str, Declaration]]


class Row(NamedTuple):
    group: str
    class_name: str
    xsd_name: str
    xsd_kind: str
    model_kind: str
    first: str
    last: str
    support: Tuple[str, ...]
    methods: str
    cells: Tuple[str, ...]


def _normalize(name: str) -> str:
    return name.replace("-", "").replace("_", "").upper()


def _is_removed(node: ET.Element) -> bool:
    for appinfo in node.findall(XSD_NS + "annotation/" + XSD_NS + "appinfo"):
        if 'atp.Status="removed"' in (appinfo.text or ""):
            return True
    return False


def _declarations(path: Path, tag: str) -> Dict[str, Declaration]:
    """Top-level ``tag`` declarations of a schema by normalized name, with their removed marker."""
    result: Dict[str, Declaration] = {}
    for node in ET.parse(str(path)).getroot():
        name = node.get("name")
        if name and node.tag == XSD_NS + tag:
            result[_normalize(name)] = (name, _is_removed(node))
    return result


def _schema_identity(text: str) -> Tuple[str, str, str, Tuple[str, ...]]:
    """Release, release part, revision and header lines a schema header states; the release is empty when it states none."""
    release = RELEASE_LINE.search(text)
    if not release:
        return "", "", "", ()
    revision = REVISION_LINE.search(text)
    lines = tuple(" ".join(match.group(1).split()) for match in (DOCUMENT_VERSION_LINE.search(text), release, revision) if match)
    part = re.sub(r"^(?:CP|AP)\s+", "", release.group(1).split(":", 1)[1].split(",")[0].strip()).split()[0]
    revision_text = revision.group(1).split(":", 1)[1].strip() if revision else ""
    token = "%s.%d" % (part, int(revision_text)) if revision_text else part
    if "-" in token and not token.startswith("R"):
        token = "R" + token
    return token, part, revision_text, lines


def _head(path: Path) -> str:
    with path.open(encoding="utf-8", errors="replace") as handle:
        return handle.read(HEADER_BYTES)


def _release_order(release: str) -> Tuple[int, ...]:
    return tuple(int(part) for part in re.split(r"[.-]", release[1:] if release.startswith("R") else release))


def _folder_release(folder: Path) -> str:
    """Release a folder is named after, spelled like the header of a schema: `R26-11` keeps its `R`, `R2.0` does not."""
    return folder.name if "-" in folder.name else folder.name[1:]


def _release_folder(release: str) -> str:
    """Folder a release is named after: `R3.0.7`, `R19-03`."""
    return release if "-" in release else "R" + release


def _plain_schema(folder: Path) -> Path:
    """The schema of a release folder without a variant suffix; the variants declare no class beyond it."""
    plain = [path for path in sorted(folder.glob("*.xsd")) if not path.stem.endswith(VARIANT_SUFFIXES)]
    if len(plain) != 1:
        raise ValueError("%s holds %d schemas without a variant suffix" % (folder.name, len(plain)))
    return plain[0]


@functools.lru_cache(maxsize=None)
def xsd_releases() -> Tuple[Release, ...]:
    """Every release whose schema is bundled, oldest first, each named by the release its schema header states."""
    holders: Dict[str, List[Tuple[Path, Tuple[str, str, str, Tuple[str, ...]]]]] = {}
    for folder in sorted(path for path in SCHEMAS_ROOT.iterdir() if path.is_dir()):
        path = _plain_schema(folder)
        identity = _schema_identity(_head(path))
        holders.setdefault(identity[0] or _folder_release(folder), []).append((path, identity))
    result: List[Release] = []
    for release in sorted(holders, key=_release_order):
        entries = holders[release]
        if len({path.read_bytes() for path, _identity in entries}) != 1:
            raise ValueError("%s is held in differing versions by %s" % (release, ", ".join(path.parent.name for path, _identity in entries)))
        path, (_token, part, revision, header) = entries[0]
        result.append(Release(release, part, revision, header, tuple(path.parent.name for path, _identity in entries), path.name, {tag: _declarations(path, tag) for tag in DECLARATION_TAGS}))
    return tuple(result)


def _xsd_facts(key: str) -> Tuple[str, str, Dict[str, str], List[str]]:
    """XSD name, XSD kind, state per release and the releases declaring the class unremoved."""
    states: Dict[str, str] = {}
    declared: List[Tuple[str, Dict[str, Declaration]]] = []
    for item in xsd_releases():
        found = {tag: item.declarations[tag][key] for tag in DECLARATION_TAGS if key in item.declarations[tag]}
        if not found:
            states[item.release] = MISSING
            continue
        states[item.release] = DROPPED if all(removed for _name, removed in found.values()) else PRESENT
        declared.append((item.release, found))
    present = [release for release, _found in declared if states[release] == PRESENT]
    if not declared:
        return NO_MATCH, NO_MATCH, states, present
    found = next((_found for release, _found in reversed(declared) if states[release] == PRESENT), declared[-1][1])
    for tag, kind in DECLARATION_KINDS:
        if tag in found:
            return found[tag][0], kind, states, present
    return NO_MATCH, NO_MATCH, states, present


def _tick(state: str) -> str:
    return {PRESENT: TICK, DROPPED: CROSS}.get(state, "")


def _index_rows() -> List[IndexRow]:
    """(queue file title, class, standard, status) for every class row of the sync-todo index."""
    rows: List[IndexRow] = []
    section = ""
    for line in INDEX_PATH.read_text(encoding="utf-8").splitlines():
        header = INDEX_SECTION.match(line)
        if header:
            section = header.group(1)
            continue
        row = INDEX_ROW.match(line)
        if row and section:
            rows.append((section, row.group(1), row.group(2), row.group(3)))
    return rows


def writer_classes() -> Dict[str, WriterClass]:
    """Every class under the writer package: base-class names and the methods it defines."""
    result: Dict[str, WriterClass] = {}
    for path in sorted(WRITER_ROOT.rglob("*.py")):
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.ClassDef):
                bases = [base.id for base in node.bases if isinstance(base, ast.Name)]
                result[node.name] = (bases, {child.name for child in node.body if isinstance(child, ast.FunctionDef)})
    return result


def _chain(leaf: str, classes: Dict[str, WriterClass]) -> List[str]:
    chain: List[str] = []
    current = leaf
    while current in classes and current not in chain:
        chain.append(current)
        bases = classes[current][0]
        current = bases[0] if bases else ""
    return chain


def _class_methods(family: Sequence[str], classes: Dict[str, WriterClass]) -> Dict[str, Dict[str, List[str]]]:
    """Normalized class name -> ``write`` / ``set`` method -> writer classes defining it."""
    result: Dict[str, Dict[str, List[str]]] = {}
    for name in sorted(family):
        for method in sorted(classes[name][1]):
            for prefix in ("write", "set"):
                if method.startswith(prefix) and len(method) > len(prefix):
                    result.setdefault(_normalize(method[len(prefix) :]), {}).setdefault(method, []).append(name)
    return result


def _cell(state: str, writers: Dict[str, List[str]], chain: Sequence[str]) -> str:
    if state == MISSING:
        return NONE
    if state == DROPPED:
        return REMOVED
    resolved = {next(name for name in chain if name in definers) for definers in writers.values()}
    owners = [name for name in chain if name in resolved]
    return " / ".join(owners) if owners else NO_WRITER


def _format_methods(writers: Dict[str, List[str]]) -> str:
    ordered = sorted(writers, key=lambda method: (not method.startswith("write"), method))
    return ", ".join("`%s()`" % method for method in ordered) if ordered else NONE


@functools.lru_cache(maxsize=None)
def model_kinds() -> Dict[str, str]:
    """Model class -> ``enum``, ``primitive`` or ``class``, from the base classes declared in the models."""
    bases: Dict[str, Set[str]] = {}
    for path in sorted(MODELS_ROOT.rglob("*.py")):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                bases.setdefault(node.name, set()).update(base.id for base in node.bases if isinstance(base, ast.Name))
    kinds: Dict[str, str] = {}
    for name in bases:
        ancestors: Set[str] = set()
        stack = list(bases[name])
        while stack:
            base = stack.pop()
            if base not in ancestors:
                ancestors.add(base)
                stack.extend(bases.get(base, ()))
        if ENUM_BASE in ancestors:
            kinds[name] = "enum"
        elif ancestors & PRIMITIVE_BASES:
            kinds[name] = "primitive"
        else:
            kinds[name] = "class"
    return kinds


def build_rows() -> List[Row]:
    releases = xsd_releases()
    classes = writer_classes()
    chains = {release: _chain(leaf, classes) for release, leaf in VERSION_WRITERS}
    methods = _class_methods({name for chain in chains.values() for name in chain}, classes)
    kinds = model_kinds()
    rows: List[Row] = []
    for section, class_name, _standard, _status in _index_rows():
        xsd_name, xsd_kind, states, present = _xsd_facts(_normalize(class_name))
        writers = methods.get(_normalize(class_name), {})
        rows.append(
            Row(
                "G" + section[len("Group") :] if section.startswith("Group") else section,
                class_name,
                "`%s`" % xsd_name if xsd_name != NO_MATCH else xsd_name,
                xsd_kind,
                kinds.get(class_name, NONE),
                present[0] if present else NONE,
                present[-1] if present else NONE,
                tuple(_tick(states[item.release]) for item in releases),
                _format_methods(writers),
                tuple(_cell(states[release], writers, chains[release]) for release, _leaf in VERSION_WRITERS),
            )
        )
    return rows


def writer_chains() -> Dict[str, List[str]]:
    """Release -> method resolution order of its writer class, read from the writer sources."""
    classes = writer_classes()
    return {release: _chain(leaf, classes) for release, leaf in VERSION_WRITERS}


def non_contiguous_rows() -> List[Tuple[str, str, str]]:
    """(class, first release, releases inside the first..last range where the class is absent or removed)."""
    releases = [item.release for item in xsd_releases()]
    result: List[Tuple[str, str, str]] = []
    for _section, class_name, _standard, _status in _index_rows():
        _name, _kind, states, present = _xsd_facts(_normalize(class_name))
        if not present:
            continue
        inside = releases[releases.index(present[0]) + 1 : releases.index(present[-1])]
        missing = [(release, states[release]) for release in inside if states[release] != PRESENT]
        if missing:
            result.append((class_name, present[0], ", ".join("`%s` (%s)" % item for item in missing)))
    return result


def _counts(values: Sequence[str]) -> Dict[str, int]:
    result: Dict[str, int] = {}
    for value in values:
        result[value] = result.get(value, 0) + 1
    return result


def _release_label(release: str) -> str:
    return "`%s`" % release if release != NONE else "%s (declared by no XSD)" % NONE


def _cell_order(chains: Dict[str, List[str]], values: Set[str]) -> List[str]:
    """Release writers first, then their bases; cells naming several classes follow their first class."""
    owners: List[str] = []
    for leaf in [leaf for _release, leaf in VERSION_WRITERS] + [name for chain in chains.values() for name in chain]:
        if leaf not in owners:
            owners.append(leaf)
    return sorted(values, key=lambda value: (value in SPECIAL_CELLS, SPECIAL_CELLS.index(value) if value in SPECIAL_CELLS else owners.index(value.split(" / ")[0]), value))


def _supported_by_version(rows: Sequence[Row]) -> List[str]:
    lines = [
        "",
        "### Supported classes by version",
        "",
        "Counts over the support table; the last two columns compare a release with the release before it.",
        "",
        "| Release | Supported | Removed | Not declared | Newly supported | No longer supported |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    supported = [[tick == TICK for tick in row.support] for row in rows]
    for index, item in enumerate(xsd_releases()):
        now = [marks[index] for marks in supported]
        before = [marks[index - 1] for marks in supported] if index else [False] * len(rows)
        removed = sum(row.support[index] == CROSS for row in rows)
        lines.append(
            "| `%s` | %d | %d | %d | %d | %d |"
            % (item.release, sum(now), removed, len(rows) - sum(now) - removed, sum(a and not b for a, b in zip(now, before)), sum(b and not a for a, b in zip(now, before)))
        )
    return lines


def render_document() -> str:
    rows = build_rows()
    schemas = xsd_releases()
    releases = [item.release for item in schemas]
    unmatched = sorted(row.class_name for row in rows if row.xsd_kind == NO_MATCH)
    counts = [_counts(row.cells[index] for row in rows) for index in range(len(VERSION_WRITERS))]
    order = _cell_order(writer_chains(), set().union(*[count.keys() for count in counts]))
    stated = [item for item in schemas if item.revision]
    unnamed = [item.release for item in schemas if not item.header]
    renamed = ["`%s` holds the `%s` schema" % (folder, item.release) for item in schemas for folder in item.folders if folder != _release_folder(item.release)]
    identity = (
        "The release of a schema is the one its own header states: `Part of Release` together with `Revision` (`%s` and `%s` make `%s`), or"
        " the `Part of ... Release` line of the newer schemas (`CP 4.4.0, AP 18-10` is `4.4.0`, `19-03` is `R19-03`). A schema whose header"
        " states no release is named by its folder: %s. Folders whose name differs from the release of the schema they hold: %s."
        % (stated[-1].part, stated[-1].revision, stated[-1].release, ", ".join("`%s`" % release for release in unnamed) or "none", ", ".join(renamed) or "none")
    )
    lines = [
        "# AUTOSAR version support and writer class by model class",
        "",
        "Generated by `scripts/generate_version_writer_class_table.py` from `docs/plan/sync-todo/SyncTodoIndex.md`,",
        "the bundled XSDs and the writer sources. Do not edit by hand; run the script with `--write` instead.",
        "",
        "One row per class of the sync-todo index, in index order. A class is looked up in every bundled XSD by its",
        "name with hyphens and underscores removed and upper-cased (`CanCluster` matches `CAN-CLUSTER`).",
        "",
        "Releases read (%d): %s." % (len(releases), ", ".join("`%s`" % release for release in releases)),
        "",
        identity,
        "",
        "Every release folder of `src/armodel/validation/schemas` is read through its schema without a variant suffix; the",
        "`_COMPACT`, `_STRICT` and `_PRIMITIVE_TEST` variants declare no class beyond it. `xml.xsd` is the W3C schema of the XML namespace.",
        "",
        "Columns of the support table:",
        "",
        "- `Group` — the `Group*.md` queue file that holds the class.",
        "- One column per release, oldest first: `%s` — the XSD of the release declares the class; `%s` — it declares the class, but"
        ' every declaration of it is marked `atp.Status="removed"`; an empty cell — it does not declare the class.' % (TICK, CROSS),
        "",
        "Columns of the writer table:",
        "",
        "- `Group` — the `Group*.md` queue file that holds the class.",
        "- `XSD name` — the declaring `complexType`, element group or `simpleType`, read from the last XSD that declares the class",
        "  unremoved (from the last one that declares it at all, if none does).",
        "- `XSD kind` — `class` (a `complexType`, so the class has an element of its own), `abstract` (an element group",
        "  only), `simpleType`, or `none` when no bundled XSD declares the class.",
        "- `Model kind` — from the base classes of the model class in `src/armodel/models`: `enum` (derives from",
        "  `AREnum`), `primitive` (derives from `ARType`), `class`, or `—` when the model class does not exist.",
        "- `First XSD release`, `Last XSD release` — the first and the last bundled XSD that declare the class",
        '  without marking it `atp.Status="removed"`.',
        "- `Writer methods` — the `write<Name>` and `set<Name>` methods of the writer classes, matched like the XSD",
        "  name (`NetworkEndpoint` has `writeNetworkEndPoint`).",
        "- `WriteClass <release>` — one column per release that has a writer class in `ARXMLWriterFactory` and a bundled XSD:",
        "  - the class in that writer's method resolution order that defines the writer methods",
        "    (`ARXMLWriterR4_3_1` when the release writer overrides them, else `BaseARXMLWriterR4x` or `ARXMLWriter`);",
        "  - `no writer method` — the XSD declares the class, but no writer method exists. Expected for enums and",
        "    primitives, whose value the writer of the owning element writes; a class may likewise be written inline",
        "    by the writer of the element that owns it, so the cell does not mean the class is never written;",
        '  - `removed` — the XSD declares the class, and every declaration of it carries `atp.Status="removed"` on its own',
        "    annotation. A removed member inside the element group does not make the class removed;",
        "  - `—` — the XSD of that release does not declare the class.",
        "",
        "## Summary",
        "",
        "| Item | Count |",
        "|---|---:|",
        "| Classes in the sync-todo index | %d |" % len(rows),
        "| Supported by at least one bundled XSD | %d |" % sum(any(tick == TICK for tick in row.support) for row in rows),
        "| Declared by at least one bundled XSD | %d |" % (len(rows) - len(unmatched)),
        "| Declared by no bundled XSD | %d |" % len(unmatched),
        "| Supported by every release read | %d |" % sum(all(tick == TICK for tick in row.support) for row in rows),
        "",
        "Declared by no bundled XSD: %s." % (", ".join("`%s`" % name for name in unmatched) if unmatched else "none"),
    ]
    lines += _supported_by_version(rows)
    lines += [
        "",
        "### Schemas read",
        "",
        "| Release | Folder | Schema header | Schema | `complexType` | `group` | `simpleType` |",
        "|---|---|---|---|---:|---:|---:|",
    ]
    lines += [
        "| `%s` | %s | %s | `%s` | %d | %d | %d |"
        % (
            item.release,
            ", ".join("`%s`" % folder for folder in item.folders),
            ", ".join("`%s`" % line for line in item.header) or NONE,
            item.schema,
            len(item.declarations["complexType"]),
            len(item.declarations["group"]),
            len(item.declarations["simpleType"]),
        )
        for item in schemas
    ]
    lines += [
        "",
        "### WriteClass cells by release",
        "",
        "| Cell | %s |" % " | ".join(release for release, _leaf in VERSION_WRITERS),
        "|---|%s" % ("---:|" * len(VERSION_WRITERS)),
    ]
    lines += ["| `%s` | %s |" % (value, " | ".join(str(count.get(value, 0)) for count in counts)) for value in order]
    for index, (_release, leaf) in enumerate(VERSION_WRITERS):
        if not counts[index].get(leaf):
            lines += ["", "`%s` defines no writer method itself, so its column names the classes it inherits from." % leaf]
    for field in ("first", "last"):
        column = Row._fields.index(field)
        lines += ["", "### Classes by %s XSD release" % field, "", "| %s XSD release | Classes |" % field.capitalize(), "|---|---:|"]
        lines += [
            "| %s | %d |" % (_release_label(value), count)
            for value, count in sorted(_counts(row[column] for row in rows).items(), key=lambda item: (item[0] == NONE, releases.index(item[0]) if item[0] != NONE else 0))
        ]
    gaps = non_contiguous_rows()
    lines += [
        "",
        "### Non-contiguous XSD presence",
        "",
        "Classes that are absent or removed in a release between their first and last XSD release:",
        "",
        "| Class | First XSD release | Not present inside the range |",
        "|---|---|---|",
    ]
    lines += ["| `%s` | `%s` | %s |" % gap for gap in gaps]
    lines += [
        "",
        "## Support by AUTOSAR version",
        "",
        "| Group | Class | %s |" % " | ".join(release for release in releases),
        "|---|---|%s" % ("---|" * len(releases)),
    ]
    lines += ["| %s |" % " | ".join((row.group, "`%s`" % row.class_name) + row.support) for row in rows]
    lines += [
        "",
        "## Writer class by release",
        "",
        "| Group | Class | XSD name | XSD kind | Model kind | First XSD release | Last XSD release | Writer methods | %s |"
        % " | ".join("WriteClass %s" % release for release, _leaf in VERSION_WRITERS),
        "|---|---|---|---|---|---|---|---|%s" % ("---|" * len(VERSION_WRITERS)),
    ]
    lines += ["| %s |" % " | ".join((row.group, "`%s`" % row.class_name) + row[2:7] + (row.methods,) + row.cells) for row in rows]
    lines += ["", ""]
    return "\n".join(lines)


def validate(path: Path = DOC_PATH) -> Tuple[bool, str]:
    expected = render_document()
    actual = path.read_text(encoding="utf-8")
    if actual == expected:
        return True, "%s matches (%d classes)." % (path, len(build_rows()))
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
