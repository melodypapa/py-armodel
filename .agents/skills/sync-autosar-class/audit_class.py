#!/usr/bin/env python3
"""Mechanical pre-stamp audit for one AUTOSAR model class.

Usage:
    python audit_class.py <ClassName> [<ClassName> ...]   # explicit classes
    python audit_class.py --file <path-to-src.py> [...]    # restrict the search
    python audit_class.py --all                           # every class in the tree
    python audit_class.py <ClassName> --json              # machine-readable

What it checks, and why each check is mechanical (a human should not have to
eyeball these). The rule behind each check and the workflow step a failure sends
you back to are in the Rule 0006.1 table in rules.md. An INFO/WARN line that says
"verify by hand" hands a decision to 9b — it is not a pass:

  BLOCK    the `# <Class> method parity checklist:` block is ONE contiguous run
           of comment lines that starts above `__init__` and ends before it, and
           every 6-column `[x] <method>` row in the class lives inside it.
           Catches accessor rows relocated into the `__init__` body — a shape a
           `[x]`-everything checklist renders indistinguishable from correct.

  ROWS     the block's rows equal the class's methods, in source order (AST, not
           text), and each row's release column is a real AUTOSAR release token
           or `framework` (only on a framework helper class's internal-member
           rows, where reader and writer are both `[—]`). Catches missing,
           extra and mis-tagged rows.

  BASE     the reader/writer pair for the class calls the reader/writer helper of
           one of its model bases, so inherited `AR:AR-OBJECT` / `AR:REFERRABLE` /
           `AR:IDENTIFIABLE` state (S/T, UUID, SHORT-NAME-FRAGMENTS) round-trips.
           Rule 0013.1 forbids calling it *twice*; this catches never calling it
           at all, which is the same silent data loss in the other direction.

  MEMBER   the reader/writer pair for the class reaches the reader/writer helper
           of every class it aggregates (`List[M]` / `Optional[M]` members in
           `__init__`/`clear`, `createXxx` results, and mixin class-level
           members such as `VariationPointCapable.variationPoint`). A shared
           helper's existence is not evidence an aggregator calls it (Rule
           0001.7): a member whose helper is unreachable from the entry point
           is silently dropped on round-trip. Members with no helper of their
           own (inline emission per Rule 0025) only warn.

  DEP-STAMP
           Rule 0016.8: every modeled member-type dependency of the class that
           carries a method parity checklist must itself carry a provenance
           marker (`# Spec verified:` / `# XSD verified:`). An existing but
           unstamped member class is a stub dependency — not a synced one — and
           blocks 9b until it is queued dependency-first and synced, or
           explicitly deferred by the user. Warns with the missing dependency
           class, its file, and the consuming accessor; primitives and
           checklist-less helper types are ignored.

  CREATE   an aggregated child class that carries a short name (`Referrable` in
           its model MRO, directly or through `Identifiable` /
           `MultilanguageReferrable` / `ARElement`) must be created through
           `createXxx(short_name)` + `getXxxs()`, never `addXxx(value)` /
           `setXxx(value)` (Rule 0001.6). Untyped legacy accessors are matched
           by name against the stored member caps too, so an unannotated
           `setXxx` cannot hide a missing factory. Warns: many older stamped
           classes still use the wrong shape, so this is a fix-this-class
           prompt, not a repo-wide gate.

  TREF     a Kind `tref` member is named `…TRef`/`…TRefs` and is typed
           `TRefType` (`Optional[TRefType]` single, `List[TRefType]` many), never
           `RefType` (Rule 0001.5). Fails on the wrong element type; warns when
           the container shape does not match the suffix.

  NAME     Rule 0001.5's other half: a member's base name must be verbatim from
           the cited spec table's `Attribute` column, with the Kind suffix
           appended (`ref`→Ref/Refs, `iref`→IRef/IRefs, `tref`→TRef/TRefs) and a
           plural list for `*`. Catches a correct suffix on a truncated base name
           (`firstElementIRefs` where the spec says `firstElementInstance`), which
           ROWS/TREF/member-annotation gates all accept because they compare the
           source against itself. FAILs only on a confident near-miss (a field
           with the right suffix but a different base); ambiguous extraction,
           `aggr`/`attr` members, and reproductions stay INFO/WARN.

  DOC      `__init__` carries no docstring (Rule 0012.2.4). A `Tags:`/`Stereotypes:`
           tail in a class / `__init__` member / accessor docstring is **expected**
           and reported as INFO — the spec `Note` is copied verbatim including the
           tail (Rule 0012.2.5.3), and ~1000 stamped sites do the same.

  DOCTAIL  a `Tags:`/`Stereotypes:` tail on an `__init__` member comment also
           reaches that member's accessor docstrings (Rule 0012.2.5.3) — a tail
           dropped from a getter is a truncated Note. Dropped `xml.*` plumbing
           tags only warn (cosmetic, not spec fidelity).

  SPACING  `__init__` attribute blocks are separated by a blank line (Rule 0008).
           Black and ruff cap only the *maximum* blank lines, so glued-together
           comment+assignment blocks pass every formatter. Only pairs of
           attribute blocks are compared: the blank line between
           `super().__init__()` and the first block stays a 9b item.

  TYPE-COMMENT
           no member assignment carries a trailing `# type:` comment (Rule
           0003) — a member is a PEP 526 annotated assignment under its spec
           `Note` comment. Catches the redundant `self.x: Optional[str] = None
           # type: Optional[str]` that the member-annotation gate accepts
           because the assignment is annotated. `# type: ignore` is not
           reported.

  SPECLINE every `# Spec:` line is in canonical Rule 0002 form for a single-corpus
           class, the older-corpus fallback form (Rule 0016.3), or one of several
           unified corpus lines backing a multi-release checklist (Rule 0002 /
           0019); a framework helper uses `# Framework:` instead.

  CITATION each `# Spec:` table id exists in its cited document and is captioned
           for this class (Rule 0002); a multi-release checklist backs every
           distinct row release with a `# Spec:` line (or marker release).
           A citation outside the `<pdf>, Table N.M` form, a document outside
           the corpus, or an XSD-only class stays INFO.

  SPEC-BASE the model class derives the most-derived base named by the spec
           table's Base row. An under-derived class (DefItem on ARObject where
           Table 9.16 ends in Referrable) silently drops the inherited
           SHORT-NAME from its XML while every checklist row reads [x].

  XSD-BASE the model class's direct base is the class the release schema's
           complexType names one group in — the schema-side cross-check of the
           Base row. An independent second opinion for the case SPEC-BASE cannot
           see: a citation that resolves to nothing (pre-split document name,
           unreadable Base row) degrades SPEC-BASE to INFO, while the class
           keeps a base the schema never names and hoists its members there.

  LOCATION the defining module matches the cited spec table's `Package` row
           (Rule 0007). A directory mismatch fails — the LifeCycleState
           pattern: a batch stub or a shared mega-module hosts the class in
           another package's module and every later step inherits the wrong
           home. Same-directory file-shape/tail naming differences warn
           (spec typo, recorded rename, `X.py` + `X/` shadowing) —
           adjudicate at 9b. No indexed Package row or a non-PDF citation
           stays INFO.

  STAMP    `# Spec verified:` / `# XSD verified:` / `# Framework verified:` is
           present iff every row is `[x]`. A marker over unfinished rows
           certifies work that was never done (Rule 0012.1); a finished
           checklist without a marker is the normal state of a class awaiting
           its 9b gate. The marker must also sit immediately after the (last)
           `# Spec:` (or `# Framework:`) provenance line — a displaced marker
           (after `# Columns:`, after the rows, or above the citation) is how
           independent stamping passes drift apart.
           `# Framework:` / `# Framework verified: no own spec table` plus
           `framework` in every row's release column is valid **only** for a
           pure framework helper class with no own spec table and no XSD group
           (Rule 0002); `# Spec:` may not borrow another class's table.

  VERSION  a class whose XSD group sequence differs between the release it was
           synced from (its marker) and the base release must have the matching
           release-specific parser/writer override (Rule 0030): the writer
           override must be present and emit only tags in that release's group;
           a release-only modeled member the base reader cannot read requires a
           parser override.

  VERSION-ALL
           Rule 0030.5 / 0044: resolves the effective ``write<Cls>``/``set<Cls>``
           for every supported release (following that release writer's MRO) and
           compares emitted tags with that release's XSD group. Emitting an
           ``atp.Status="removed"`` member is a FAIL (Rule 0044 requires raising
           on a non-empty value with the release in the message instead);
           ``atp.Status="obsolete"`` members are written with a warning; emitting
           a member absent from that release's group is a FAIL (Rule 0030.5:
           the release writer must not emit members its schema lacks).

  SCOPE    Rule 0045: the target class's uncommitted model-source diff touches
           only the target class block. Any changed or deleted line inside
           another class's block in the same file (a file-wide citation or
           checklist rewrite) FAILs: one class sync = one class block. If git
           diff is unavailable the scope stays a 9b eye check.

  VERSION-DOC
           Rule 0030.6: every ``write<Cls>``/``set<Cls>`` definition in a writer
           module must open with a multiline docstring listing, one bullet per
           line, every AUTOSAR release whose effective writer resolves to that
           definition and whose XSD declares the class.

  ACTIVATION
           Rule 0039.3: a release writer's effective ``write<Cls>`` must be
           active exactly on the releases whose XSD declares the class; an
           inactive release must have no definition or a static
           ``notImplemented`` suppression.

  ADDITIVE
           Rule 0039.3: writer activation is additive (opt-in) on the linear
           release chain — the unsupported base declares ``write<Cls>`` as a
           raising ``notImplemented`` contract stub (no ``@abstractmethod``),
           and one real body lives in the earliest XSD-active release leaf,
           inherited by later active leaves (a later leaf overrides only for a
           genuine XSD deviation). A real body in a base that inactive releases
           inherit and suppress (the subtractive shape), or a duplicate real
           body on an unchanged XSD group, is a FAIL; ``ABS`` does not warn on
           the opt-in stub.

  WRITE-ORDER
           the writer emits the class's schema elements in its XSD group's
           `xsd:sequence` order (Rule 0029), following same-class helper calls
           to depth 2. No XSD group sequence, no write entry point, or fewer
           than two emitted elements stays INFO — the order is then a 9b item.

  XSD-MEMBERS
           every element declared by the class's XSD group `xsd:sequence` is
           both emitted by the writer entry point and looked up by the reader
           entry point (Rule 0032), following same-side helper calls to depth 3
           (class helper → base helper → base base helper). Catches a schema element nobody reads (silently dropped on
           parse) or nobody writes (absent from every output) while
           WRITE-ORDER only compares the order of what is emitted. One side
           missing an element the other has is a FAIL (silent loss on
           round-trip); missing on both sides, no XSD group sequence, or a
           missing entry point warns/INFOs instead — a tag built from a
           variable (`for tag, … in (...)`) cannot be traced statically.
           Elements carrying `atp.Status="removed"` or `atp.Status="obsolete"`
           are part of the required set too and are additionally listed by
           XSD-REMOVED for the 9b status review (Rule 0044).

  AP-ONLY a group element whose tags appinfo restricts it to exactly one
           platform (`mmt.RestrictToStandards="AP"`) may be absent from the
           defining CP table while documented in that platform's template
           document. The check lists the modeling state of every such element
           (Rule 0015 AP-only carve-out): modeled → ok, with a hand-off note
           when no `# Spec:` line cites an AUTOSAR_AP_TPS_* document; not
           modeled → INFO hand-off for the 9b confirmation (an unmodeled
           AP-only element is not drift — backfilling is a separate ruling).

  PREFIX  the class's reader/writer entry points carry the prefix their shape
          requires: `write<Cls>(element, obj)` and `set<Cls>(element, key, value)`
          on the writer, `read<Cls>(element, obj)` and `get<Cls>(element, key)` on
          the parser (Rule 0033). A `set<Cls>` that writes a class-named child
          without a key — the 29 methods renamed by f8b188792 — fails, as do
          `write<Cls>`/`read<Cls>` carrying a key and `get<Cls>` filling a passed
          instance. Fixed-tag singular setters (`setShortName`, `setAnnotations`,
          `setApplicationArrayElement` writing `ELEMENT`) are legitimate and pass.
          A self-contained `get<Cls>(element)` reader warns rather than failing:
          renaming it changes construct-and-return into fill-a-passed-instance,
          so it is a 9b call.

  PAIRING the class's parser and writer helpers share a prefix family:
          `read<Cls>` pairs with `write<Cls>` and `get<Cls>` pairs with `set<Cls>`
          (Rule 0034). A cross pair or a stray double helper warns until the
          backlog sweep lands.

  PARENT  the parser never constructs a `Referrable`-derived class with
          `AUTOSAR.getInstance()`, `None`, or an empty short name as the
          parent/short-name arguments (Rule 0035). The document root is only
          the parent of top-level ARPackages; nested children must be built by
          the enclosing object's `createXxx(short_name)` factory so the
          containment link and the real SHORT-NAME round-trip.

  DISPATCH in-loop tag/type dispatch must reach `self.notImplemented(...)` for
          an unsupported tag or model type (Rule 0036). An `else: continue` or
          a missing else silently drops the element on parse/write; a
          `notImplemented` anywhere in the loop body counts. Warns while the
          backlog remains.

  SPAN    the `# Releases:` checklist line states the AUTOSAR releases whose
          schema declares the class (group/complexType/element/simpleType,
          Rule 0042). SPAN derives the span from the bundled/corpus schemas
          and compares: a missing line warns while the backlog remains, a
          line contradicting the derived span fails, a standalone release
          with no readable schema warns as unverifiable, and a class with no
          schema declaration at all is an INFO hand-off (verify by hand).
          Runs are FIRST-LAST over the release-table spellings.

  ABS     a class accessor (`write<Cls>`/`set<Cls>`, `read<Cls>`/`get<Cls>`)
          whose parent-ladder body is a whole-body `notImplemented` stub (or a
          bare `pass`) and that is overridden below is a declared contract:
          the parent must carry `@abstractmethod` **with** the raising body,
          and a non-abstract satisfaction point must exist below it — else
          leaves cannot instantiate (Rule 0041). `@abstractmethod` over a bare
          body, or with no satisfaction point, FAILs. A real union body with a
          release-leaf override is a refinement: the parent stays concrete
          (case B). Stub/bare-without-decorator warns while the
          `writeModuleConfiguration` backlog remains.

  KEYED    keyed `get<Cls>(element, key)` / `set<Cls>(element, key, value)`
          helpers in the parser/writer are only for classes with no SHORT-NAME
          whose XML tag varies across call sites (Rule 0037). A `Referrable`
          child is created by its aggregator's `createXxx(short_name)` and
          filled/emitted by `read<Cls>` / `write<Cls>`; a single fixed-tag
          no-SHORT-NAME class uses whole-object `read<Cls>` / `write<Cls>` with
          the tag hardcoded. Fixed-tag setters without a `key` are exempt.

  KEYCOUNT a keyed class-named `get<Cls>` / `set<Cls>` helper whose `key` is
           the same literal tag at every repo-wide call site is a fixed tag in
           disguise: drop `key`, hardcode the tag and use `read<Cls>` /
           `write<Cls>` (Rule 0037). Genuine multi-tag helpers, dispatchers,
           and generic `ChildElement*` leaf helpers stay silent. Fixed-tag
           helpers that intentionally keep `key` under the 3-arg
           `set<Name>(element, key, value)` convention are listed in
           `FIXED_TAG_KEYED_HELPERS` and exempt.

  XSD-REMOVED
           Rule 0044: lists every `atp.Status="removed"` and
           `atp.Status="obsolete"` element of the target release's XSD group for
           the 9b review, each with the AUTOSAR release version in the message.
           `removed` → skip on a non-empty value (never emitted, no raise, no
           warning); unset writes nothing. `obsolete` → write
           it and emit one warning per (class, tag) per save with the release in
           the message. Status is read from the XSD, never hand-coded.

  PATTERN  a constrained literal class (docstring `xml.xsd.pattern`) declares a
           `PATTERN` from the XSD facet (Rule 0028). Warns only: an inherited
           pattern satisfies the rule, so the warning asks for a hand check.

  ELEMENT-OWNER
           Rule 0046: a concrete `write<Cls>(element, obj)` whose callers create
           its canonical class-named `ET.SubElement(parent, "<TAG>")` must own
           that creation itself (callers pass the parent); neither a hoisted tag
           nor a double creation (caller and callee both emit `<TAG>`) is
           allowed. Helpers used with multiple tags or on already-created
           elements are content-level helpers (Rule 0038) and stay silent.

  SET-LIST
           Rule 0013.3: a `write<Cls>` emitting a `<KEY>S` wrapper of plain
           `<KEY>` ref or `AnyInstanceRef` children calls
           `setChildElementOptionalRefTypeList` / `setAnyInstanceRefList`
           directly instead of hand-rolling `ET.SubElement(parent, "<KEY>S")`
           plus a `for ...: setChildElementOptionalRefType(...)` /
           `setAnyInstanceRef(...)` loop, and the matching `read<Cls>` calls
           `getChildElementOptionalRefTypeList` / `getAnyInstanceRefList`
           instead of a hand-rolled `findall` + `for` loop.

Status codes (the audit could not run — not checks):

  PARSE    the source file does not parse.
  FIND     the class is not defined in the resolved file.

Exit code 0 when no FAIL, 1 otherwise. `--strict` also treats any WARN as a
failure (exit 1) and is required for batch/writer-resync commits; INFO never fails.
"""

from __future__ import annotations

import argparse
import ast
import contextlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Callable, Dict, FrozenSet, Iterator, List, NamedTuple, Optional, Sequence, Set, Tuple

_REPO_ROOT = Path(__file__).resolve().parents[3]
MODELS_DIR = Path("src/armodel/models")
PARSER = Path("src/armodel/parser/arxml_parser.py")
ABSTRACT_PARSER = Path("src/armodel/parser/abstract_arxml_parser.py")
WRITER = Path("src/armodel/writer/base/arxml_writer.py")
BASE_WRITER_R4X = Path("src/armodel/writer/r4x/base_arxml_writer_r4x.py")
BASE_WRITER_LEGACY = Path("src/armodel/writer/legacy/base_arxml_writer_legacy.py")
WRITER_FILES = (WRITER, BASE_WRITER_R4X)
# The shared base helpers (`readARObject` / `writeARObject` and friends) live on
# the abstract classes, so helper *existence* has to consider both modules —
# otherwise an `ARObject` subclass looks like it has no inherited level to call.
ABSTRACT_PARSER = Path("src/armodel/parser/abstract_arxml_parser.py")
ABSTRACT_WRITER = Path("src/armodel/writer/base/abstract_arxml_writer.py")
VERSION_WRITERS = {
    "R4.3.1": Path("src/armodel/writer/r4x/arxml_writer_r4_3_1.py"),
    "R23-11": Path("src/armodel/writer/r4x/arxml_writer_r23_11.py"),
}
VERSION_PARSERS = {
    "R4.3.1": Path("src/armodel/parser/arxml_parser_r4_3_1.py"),
    "R23-11": Path("src/armodel/parser/arxml_parser_r23_11.py"),
}

# --------------------------------------------------------------------------- #
# one registry, four tiers — every memo in the audit goes through it:
#
#   _INDEXES    kind -> payload        global indexes (`@_cached`); persisted
#                                      through the cache file when they name a domain
#   _MEMOS      kind -> {args: value}  argument-keyed helpers (`@_cached_arg`),
#                                      in-process only
#   files       per-file partials (`_file_index`): a domain index folded from one
#              partial per input file, each reused while its own mtime+size (and
#              the audit script's) are unchanged — an edit re-derives one file,
#              not the tree
#   _CACHE_DOC                          the parsed cache file, read once per process
#
# `.cache/audit_class_cache.json` (gitignored, beside the pdf_page.py index) is
# keyed by a cheap mtime+size fingerprint per input domain: `corpus` (the
# local-only markdown), `source` (the Python under src/armodel) and `schema`
# (every XSD the audit may read) — each plus the audit script's own stamp, so
# an extraction-logic change invalidates everything it feeds. A domain
# invalidates on its own, so a commit during sync work keeps the expensive
# corpus indexes and vice versa.
# --------------------------------------------------------------------------- #

AUDIT_CACHE_FILE = _REPO_ROOT / ".cache" / "audit_class_cache.json"
_CACHE_VERSION = 3
_cache_enabled = True
_INDEXES: Dict[str, object] = {}
_MEMOS: Dict[str, Dict[tuple, object]] = {}
_CACHE_DOC: Optional[Dict[str, object]] = None
_CACHE_DOC_STAMP: Optional[Tuple[str, int, int]] = None
_CACHE_DIRTY = False
_CACHE_DEFER_DEPTH = 0


def _cached_arg(kind: str):
    """Argument-keyed, in-process memo — the registry tier for helpers that take
    arguments (the former `@lru_cache(maxsize=None)` sites).

    Never persisted: every audited class brings new argument tuples, so a
    file-backed result cache would not hit, and what these helpers read
    (sources, schemas, markdown) is already on disk. The expensive ones answer
    from a persisted whole-file index instead (`_file_method_body`,
    `_xsd_schema`). `cache_clear()` keeps the lru_cache test seam working."""

    def wrap(fn):
        def loader(*args, **kwargs):
            memo = _MEMOS.setdefault(kind, {})
            key = (args, tuple(sorted(kwargs.items())))
            if key not in memo:
                memo[key] = fn(*args, **kwargs)
            return memo[key]

        loader.__name__ = fn.__name__
        loader.__doc__ = fn.__doc__
        loader.__wrapped__ = fn
        loader.cache_clear = lambda: _MEMOS.pop(kind, None)
        return loader

    return wrap


def _fingerprint_tree(base: Path, pattern: str) -> str:
    parts: List[str] = []
    if base.is_dir():
        for path in sorted(base.rglob(pattern)):
            st = path.stat()
            parts.append("%s:%d:%d" % (path.relative_to(_REPO_ROOT), st.st_mtime_ns, st.st_size))
    import hashlib

    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


@_cached_arg("script_stamp")
def _script_stamp() -> str:
    """The audit script's own mtime+size — folded into every fingerprint and
    per-file stamp, so changing the extraction logic invalidates what it feeds."""
    stat = Path(__file__).stat()
    return "%d:%d" % (stat.st_mtime_ns, stat.st_size)


@_cached_arg("corpus_fingerprint")
def _corpus_fingerprint() -> str:
    """mtime+size proxy for the local-only markdown corpora (102 files, ~1.4 GB)."""
    return _fingerprint_tree(_REPO_ROOT / "autosar", "*.md") + "|" + _script_stamp()


@_cached_arg("source_fingerprint")
def _source_fingerprint() -> str:
    """mtime+size proxy for the audit's Python inputs (model/parser/writer sources)."""
    return _fingerprint_tree(_REPO_ROOT / "src" / "armodel", "*.py") + "|" + _script_stamp()


@_cached_arg("schema_fingerprint")
def _schema_fingerprint() -> str:
    """mtime+size proxy for every XSD `_xsd_path` may read: the bundled validation copies, then any corpus `xsd/` directory."""
    parts = [_fingerprint_tree(_REPO_ROOT / "src" / "armodel" / "validation" / "schemas", "*.xsd")]
    autosar = _REPO_ROOT / "autosar"
    if autosar.is_dir():
        parts += ["%s:%s" % (xsd.parent.name, _fingerprint_tree(xsd, "*.xsd")) for xsd in sorted(autosar.glob("*/xsd")) if xsd.is_dir()]
    return "|".join(parts) + "|" + _script_stamp()


#: domain -> fingerprint of everything that domain's persisted indexes derive from
_DOMAINS = {"corpus": _corpus_fingerprint, "source": _source_fingerprint, "schema": _schema_fingerprint}


def _cache_load() -> Dict[str, object]:
    """The parsed cache file: stat'ed on every call, read and parsed once per
    process (each `_index` lookup used to re-parse the whole multi-MB file)."""
    global _CACHE_DOC, _CACHE_DOC_STAMP
    if not _cache_enabled:
        return {}
    if _CACHE_DIRTY and _CACHE_DOC is not None:
        return _CACHE_DOC  # unflushed merges are newer than the file
    try:
        stat = AUDIT_CACHE_FILE.stat()
        stamp = (str(AUDIT_CACHE_FILE), stat.st_mtime_ns, stat.st_size)
    except OSError:
        return {}
    if _CACHE_DOC is not None and _CACHE_DOC_STAMP == stamp:
        return _CACHE_DOC
    try:
        doc = json.loads(AUDIT_CACHE_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        doc = {}
    _CACHE_DOC = doc if isinstance(doc, dict) else {}
    _CACHE_DOC_STAMP = stamp
    return _CACHE_DOC


def _cache_read(domain: str) -> Optional[Dict[str, object]]:
    if not _cache_enabled:
        return None
    fingerprint = _DOMAINS[domain]()
    raw = _cache_load()
    if raw.get("version") != _CACHE_VERSION:
        return None
    fingerprints = raw.get("fingerprints")
    if not isinstance(fingerprints, dict) or fingerprints.get(domain) != fingerprint:
        return None
    data = raw.get("data")
    section = data.get(domain) if isinstance(data, dict) else None
    return section if isinstance(section, dict) else None


def _cache_merge(domain: str, kind: str, payload: object) -> None:
    if not _cache_enabled:
        return
    fingerprint = _DOMAINS[domain]()
    raw = _cache_load()
    if raw.get("version") != _CACHE_VERSION:
        raw = {"version": _CACHE_VERSION, "fingerprints": {}, "data": {}, "files": {}}
    fingerprints = dict(raw["fingerprints"]) if isinstance(raw.get("fingerprints"), dict) else {}
    data = dict(raw["data"]) if isinstance(raw.get("data"), dict) else {}
    section = dict(data.get(domain)) if isinstance(data.get(domain), dict) else {}
    if fingerprints.get(domain) not in (None, fingerprint):
        section = {}  # the domain's inputs changed; its stored indexes are stale
    fingerprints[domain] = fingerprint
    section[kind] = payload
    data[domain] = section
    fresh = dict(raw)
    fresh["fingerprints"] = fingerprints
    fresh["data"] = data
    _cache_store(fresh)


def _cache_store(doc: Dict[str, object]) -> None:
    """Adopt `doc` as the cache document: write it now, or — inside
    `deferred_cache_writes()` — keep it in memory for the block's single flush."""
    global _CACHE_DOC, _CACHE_DOC_STAMP, _CACHE_DIRTY
    _CACHE_DOC, _CACHE_DOC_STAMP = doc, None
    if _CACHE_DEFER_DEPTH:
        _CACHE_DIRTY = True
        return
    _cache_write(doc)


def _cache_write(doc: Dict[str, object]) -> None:
    global _CACHE_DOC_STAMP
    tmp = AUDIT_CACHE_FILE.with_name(AUDIT_CACHE_FILE.name + ".tmp")
    try:
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
        os.replace(tmp, AUDIT_CACHE_FILE)
        stat = AUDIT_CACHE_FILE.stat()
        _CACHE_DOC_STAMP = (str(AUDIT_CACHE_FILE), stat.st_mtime_ns, stat.st_size)
    except OSError:
        pass  # a read-only or vanished cache location must never fail the audit


@contextlib.contextmanager
def deferred_cache_writes() -> Iterator[None]:
    """Hold cache merges in memory and write the file once when the outermost block
    ends — one audit run used to rewrite the multi-MB file once per rebuilt index."""
    global _CACHE_DEFER_DEPTH, _CACHE_DIRTY
    _CACHE_DEFER_DEPTH += 1
    try:
        yield
    finally:
        _CACHE_DEFER_DEPTH -= 1
        if not _CACHE_DEFER_DEPTH and _CACHE_DIRTY and _CACHE_DOC is not None:
            _CACHE_DIRTY = False
            _cache_write(_CACHE_DOC)


def _files_section(domain: str, kind: str) -> Dict[str, list]:
    """Stored per-file partials of one index: {relpath: [stamp, partial]}.

    Per-file indexes bypass the domain fingerprints — each partial carries its
    own file's stamp, so an edit re-derives that file alone."""
    raw = _cache_load()
    if raw.get("version") != _CACHE_VERSION:
        return {}
    files = raw.get("files")
    stored = files.get(domain, {}).get(kind) if isinstance(files, dict) else None
    return stored if isinstance(stored, dict) else {}


def _files_merge(domain: str, kind: str, partials: Dict[str, list]) -> None:
    if not _cache_enabled:
        return
    raw = _cache_load()
    if raw.get("version") != _CACHE_VERSION:
        raw = {"version": _CACHE_VERSION, "fingerprints": {}, "data": {}, "files": {}}
    files = dict(raw.get("files")) if isinstance(raw.get("files"), dict) else {}
    stored = dict(files.get(domain)) if isinstance(files.get(domain), dict) else {}
    stored[kind] = partials
    files[domain] = stored
    fresh = dict(raw)
    fresh["files"] = files
    _cache_store(fresh)


def _file_stamp(path: Path) -> str:
    """A file's mtime+size plus the audit script's own stamp."""
    stat = (_REPO_ROOT / path).stat()
    return "%d:%d|%s" % (stat.st_mtime_ns, stat.st_size, _script_stamp())


def _file_index(domain: str, kind: str, paths: Sequence[Path], build_partial, flatten):
    """Fold per-file partials into one index, reusing the stored partial of every
    unchanged file (checked against its own stamp) — an edit re-derives one file,
    not the tree. `build_partial(path)` returns a JSON-native payload;
    `flatten([(relpath, payload), ...])` builds the index in the given path
    order, matching the whole-tree folds this replaces. Nothing is written when
    every partial was reused."""
    stored = _files_section(domain, kind)
    partials: Dict[str, list] = {}
    ordered: List[Tuple[str, object]] = []
    changed = False
    for path in paths:
        rel = Path(path).as_posix()
        stamp = _file_stamp(path)
        old = stored.get(rel)
        if isinstance(old, list) and len(old) == 2 and old[0] == stamp:
            payload = old[1]
        else:
            payload = build_partial(path)
            changed = True
        partials[rel] = [stamp, payload]
        ordered.append((rel, payload))
    if changed:
        _files_merge(domain, kind, partials)
    return flatten(ordered)


def _relative_rglob(base: Path, pattern: str = "*.py") -> List[Path]:
    """`base.rglob(pattern)` as repo-relative paths — absolute when the tree sits
    outside the repo (synthetic test trees), independent of the cwd."""
    root = _REPO_ROOT / base
    if not root.is_dir():
        return []
    try:
        root.relative_to(_REPO_ROOT)
    except ValueError:
        return sorted(root.rglob(pattern))
    return sorted(path.relative_to(_REPO_ROOT) for path in root.rglob(pattern))


@_cached_arg("ast_tree")
def _ast_tree(path: Path, stamp: str) -> Optional[ast.AST]:
    """The parsed module at an absolute path, shared by every index builder that
    walks it — each used to parse the same file itself. The `_file_stamp` keys
    the memo, so an edit re-parses even mid-process. None when it does not parse."""
    try:
        return ast.parse(read(path))
    except SyntaxError:
        return None


def _first_map(parts: Sequence[Tuple[str, dict]]) -> dict:
    """Merge per-file dicts; the first definition of a name wins (path order)."""
    out: dict = {}
    for _, payload in parts:
        for key, value in payload.items():
            out.setdefault(key, value)
    return out


def _extend_map(parts: Sequence[Tuple[str, dict]]) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for _, payload in parts:
        for key, places in payload.items():
            out.setdefault(key, []).extend(places)
    return out


def _index(kind: str, builder, domain: Optional[str] = None, encode=None, decode=None):
    """The registry gateway for the audit's global indexes.

    First call per process: try the persistent cache (domain-fingerprint-checked,
    decode), else run the builder and store it back (encode). Later calls return
    the memoized object. Callers must treat the result as read-only.
    """
    if kind in _INDEXES:
        return _INDEXES[kind]
    payload = None
    if domain is not None and decode is not None:
        cached = _cache_read(domain)
        raw = cached.get(kind) if isinstance(cached, dict) else None
        if raw is not None:
            payload = decode(raw)
    if payload is None:
        payload = builder()
        if domain is not None and encode is not None:
            _cache_merge(domain, kind, encode(payload))
    _INDEXES[kind] = payload
    return payload


def _cached(kind: str, *, domain: Optional[str] = None, encode=None, decode=None):
    """Global no-argument index builders: memoizes in-process and, when a
    fingerprint `domain` is given, persists through the cache file. JSON-native
    payloads need no codecs. Helpers that take arguments use `_cached_arg`."""

    def wrap(fn):
        if domain is None:
            loader = lambda: _index(kind, fn)  # noqa: E731
        else:
            enc = encode if encode is not None else (lambda v: v)
            dec = decode if decode is not None else (lambda v: v)
            loader = lambda: _index(kind, fn, domain=domain, encode=enc, decode=dec)  # noqa: E731
        loader.__name__ = fn.__name__
        loader.__doc__ = fn.__doc__
        loader.__wrapped__ = fn
        loader.cache_clear = lambda: _INDEXES.pop(kind, None)
        return loader

    return wrap


def reset_caches() -> None:
    """Drop every in-process index, argument memo and the loaded cache document.
    The single reset seam for tests and `--refresh`."""
    global _CACHE_DOC, _CACHE_DOC_STAMP, _CACHE_DIRTY, _CLASS_CHECKLIST_INDEX
    _INDEXES.clear()
    for memo in _MEMOS.values():
        memo.clear()
    _CACHE_DOC = _CACHE_DOC_STAMP = None
    _CACHE_DIRTY = False
    _CLASS_CHECKLIST_INDEX = None


def _cache_rows_encode(rows: Dict[Tuple[str, str, str], object]) -> List:
    return [[k[0], k[1], k[2], v] for k, v in sorted(rows.items())]


def _cache_rows_decode(pairs: List, tuple_values: bool) -> Dict[Tuple[str, str, str], object]:
    out: Dict[Tuple[str, str, str], object] = {}
    for p in pairs:
        v = p[3]
        out[(p[0], p[1], p[2])] = tuple(v) if tuple_values and v is not None else v
    return out


#: Release whose behaviour the base parser/writer implement (``DEFAULT_RELEASE`` in
#: ``src/armodel/release.py``). It is the *fallback* corpus, not the only one: every
#: ``autosar/<release>/`` directory that carries a markdown/PDF/XSD corpus is searched.
BASE_RELEASE = "R23-11"

#: Release of the class currently under audit — set by ``audit_one`` so the XSD-based
#: checks read the same schema the class was synced from (defaults to BASE_RELEASE).
_CURRENT_RELEASE: Optional[str] = None


def _active_release() -> str:
    return _CURRENT_RELEASE or BASE_RELEASE


@_cached("release_order")
def _release_order() -> Tuple[str, ...]:
    """All known AUTOSAR releases, newest first.

    The set is the union of ``src/armodel/release.py``, the release directories under
    ``autosar/`` and the bundled ``src/armodel/validation/schemas/`` — all normalized to
    the ``R<major>.<minor>.<patch>`` / ``R<yy>-<mm>`` directory spelling — so a corpus
    or schema dropped into the repo is picked up automatically.
    """
    names: List[str] = []
    release_py = _REPO_ROOT / "src" / "armodel" / "release.py"
    if release_py.exists():
        names += [name if name.startswith("R") else "R" + name for name in re.findall(r'"(\d+\.\d+(?:\.\d+)?|R\d{2}-\d{2})":\s*"AUTOSAR', read(release_py))]
    for base in (_REPO_ROOT / "autosar", _REPO_ROOT / "src" / "armodel" / "validation" / "schemas"):
        if base.is_dir():
            names += [p.name for p in base.iterdir() if p.is_dir() and re.match(r"^R?\d+(-\d{2}|(\.\d+)+)$", p.name)]
    names = [name if name.startswith("R") else "R" + name for name in names]
    return tuple(sorted(set(names), key=_release_sort_key, reverse=True))


def _release_sort_key(name: str) -> Tuple[int, int, int]:
    """Order release names numerically: R26-11 > R23-11 > R4.3.1 > R3.2.3."""
    m = re.match(r"^R?(\d+)(?:-(\d{2})|\.(\d+)(?:\.(\d+))?)", name)
    if not m:
        return (0, 0, 0)
    major = int(m.group(1))
    if m.group(2):
        return (2000 + major, int(m.group(2)), 0)
    return (major, int(m.group(3)), int(m.group(4) or 0))


@_cached("corpora")
def _corpora() -> Tuple[str, ...]:
    """Releases that ship a spec markdown corpus under ``autosar/<release>/markdown``."""
    corpora = []
    for release in _release_order():
        corpus = _REPO_ROOT / "autosar" / release / "markdown"
        if corpus.is_dir() and any(corpus.glob("*.md")):
            corpora.append(release)
    return tuple(corpora)


@_cached("external_pdf_roots")
def _external_pdf_roots() -> Tuple[Path, ...]:
    """External PDF-only spec corpora on disk (no markdown index). CI-safe: no-op if absent."""
    roots = []
    for candidate in (_REPO_ROOT.parent / "autosar_standard",):
        if candidate.is_dir():
            roots.append(candidate)
    return tuple(roots)


def _external_doc_exists(doc: str) -> bool:
    """True when an external PDF-only corpus ships ``<doc>.pdf`` (Rule 0016.3 step 6)."""
    for root in _external_pdf_roots():
        if any(root.rglob(doc + ".pdf")):
            return True
    return False


def _xsd_path(release: str) -> Optional[Path]:
    """The release XSD, from the repo corpus first, then the bundled validation copy."""
    for rel in (Path("autosar") / release / "xsd", Path("src/armodel/validation/schemas") / release):
        candidates = sorted((_REPO_ROOT / rel).glob("*.xsd")) if (_REPO_ROOT / rel).is_dir() else []
        candidates = [p for p in candidates if p.name != "xml.xsd"]
        if candidates:
            return candidates[0].relative_to(_REPO_ROOT)
    return None


def _marker_release(blk_lines: Sequence[str]) -> Optional[str]:
    """Release recorded by the class's ``# Spec verified:`` / ``# XSD verified:`` marker."""
    for line in blk_lines:
        m = re.match(r"# Spec verified:\s*(\S+)", line)
        if m:
            return m.group(1)
        m = re.match(r"# XSD verified:\s*(\S+)", line)
        if m:
            xsd = m.group(1)
            for release in _release_order():
                path = _xsd_path(release)
                if path is not None and path.name.lower() == xsd.lower():
                    return release
    return None


def _corpus_of(doc: str, blk_lines: Sequence[str], line: str) -> str:
    """Corpus a citation belongs to: explicit ``<release>/`` prefix, then the marker,
    then the newest corpus that carries the document."""
    m = re.match(r"^# Spec:\s*(R?\d[\d.\-]*)/", line)
    if m:
        return m.group(1)
    m = re.search(r"\(([A-Z]?\d[\d.\-]*)\)", line)
    if m:
        return m.group(1)
    release = _marker_release(blk_lines)
    if release:
        return release
    for corpus in _corpora():
        if doc in (_spec_tables().get(corpus) or {}):
            return corpus
    return BASE_RELEASE


ROW_RE = re.compile(r"^#\s*\[([ x—])\]\s+(\S+)\s+\[([ x—])\]\s*impl\s+\[([ x—])\]\s*docstring\s+\[([ x—])\]\s*test\s+\[([ x—])\]\s*reader\s+\[([ x—])\]\s*writer\s+(\S+)\s*$")
ANY_ROW_RE = re.compile(r"^#\s*\[[ x—]\]\s+(\S+)\s+\[([ x—])\]\s*impl\s+\[([ x—])\]\s*docstring\s+\[([ x—])\]\s*test\b")
HEADER_RE_TMPL = r"^\s*#\s+{}\s+method parity checklist:\s*$"

RELEASE_TOKEN = r"\((?:R\d{2}-\d{2}|\d+\.\d+\.\d+)\)"
FRAMEWORK_LINE = "# Framework:"
FRAMEWORK_MARKER = "# Framework verified:"
_RELEASE_COLUMN_RE = re.compile(r"^(?:R\d{2}-\d{2}|R?\d+\.\d+(?:\.\d+)?)$")


class Report:
    def __init__(self) -> None:
        self.rows: List[Tuple[str, str, str]] = []  # (level, code, message)

    def fail(self, code: str, msg: str) -> None:
        self.rows.append(("FAIL", code, msg))

    def warn(self, code: str, msg: str) -> None:
        self.rows.append(("WARN", code, msg))

    def info(self, code: str, msg: str) -> None:
        self.rows.append(("INFO", code, msg))

    def ok(self, code: str, msg: str) -> None:
        self.rows.append(("ok", code, msg))

    @property
    def failed(self) -> bool:
        return any(lvl == "FAIL" for lvl, _, _ in self.rows)

    def as_dict(self) -> Dict[str, object]:
        return {
            "failures": [m for lvl, _, m in self.rows if lvl == "FAIL"],
            "warnings": [m for lvl, _, m in self.rows if lvl == "WARN"],
            "info": [m for lvl, _, m in self.rows if lvl == "INFO"],
        }


# --------------------------------------------------------------------------- #
# source loading
# --------------------------------------------------------------------------- #


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def find_source_files(classes: Sequence[str], explicit: Optional[Path], as_all: bool) -> List[Path]:
    if explicit is not None:
        return [explicit]
    if as_all:
        return sorted(MODELS_DIR.rglob("*.py"))
    out: List[Path] = []
    for cls in classes:
        for path in sorted(MODELS_DIR.rglob("*.py")):
            if re.search(r"^\s*class\s+" + re.escape(cls) + r"\b", read(path), re.M):
                out.append(path)
                break
    return out


def resolve_targets(classes: Sequence[str], explicit: Optional[Path], as_all: bool) -> List[Tuple[str, Path]]:
    """Pair every class with the file that actually defines it, one target each."""
    out: List[Tuple[str, Path]] = []
    if as_all:
        for p in sorted(MODELS_DIR.rglob("*.py")):
            for c in iter_classes(p):
                out.append((c, p))
        return out
    paths = [explicit] if explicit is not None else find_source_files(classes, None, False)
    seen: Set[Tuple[str, str]] = set()
    for cls in classes:
        for p in paths:
            if p is None:
                continue
            if re.search(r"^\s*class\s+" + re.escape(cls) + r"\b", read(p), re.M):
                if (cls, str(p)) not in seen:
                    seen.add((cls, str(p)))
                    out.append((cls, p))
                break
    return out


def parse_module(path: Path) -> Tuple[str, List[str], ast.Module]:
    text = read(path)
    return text, text.splitlines(), ast.parse(text)


def class_node(tree: ast.Module, name: str) -> Optional[ast.ClassDef]:
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == name:
            return node
    return None


def base_names(node: ast.ClassDef) -> List[str]:
    out: List[str] = []
    for b in node.bases:
        if isinstance(b, ast.Name):
            out.append(b.id)
        elif isinstance(b, ast.Attribute):
            out.append(b.attr)
        elif isinstance(b, ast.Call):  # e.g. VariationPointCapable mixin call
            if isinstance(b.func, ast.Name):
                out.append(b.func.id)
    return out


def is_enum(node: ast.ClassDef) -> bool:
    return "AREnum" in base_names(node)


# --------------------------------------------------------------------------- #
# checklist block extraction
# --------------------------------------------------------------------------- #


def class_start(lines: Sequence[str], cls: str) -> int:
    pat = re.compile(r"^\s*class\s+" + re.escape(cls) + r"\b")
    for i, line in enumerate(lines):
        if pat.match(line):
            return i
    return -1


def class_end(lines: Sequence[str], start: int) -> int:
    """End of the class body.

    The class's own methods are indented *deeper* than the `class` line, so the
    end is the next line at the class's own indent (or shallower) that starts a
    new definition. Stopping at the first `def` would truncate the body before
    `__init__` and silently disable the BLOCK check.
    """
    cls_indent = len(lines[start]) - len(lines[start].lstrip())
    pat = re.compile(r"\s*(?:class\s|def\s|@|async\s+def\s)")
    for i in range(start + 1, len(lines)):
        line = lines[i]
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if indent <= cls_indent and pat.match(line):
            return i
    return len(lines)


def init_line(lines: Sequence[str], start: int, end: int) -> int:
    for i in range(start, end):
        if re.match(r"^\s*def\s+__init__\s*\(", lines[i]):
            return i
    return -1


def collect_block(lines: Sequence[str], cls: str) -> Optional[Tuple[int, int, List[str]]]:
    """Return (start, end_exclusive, stripped_lines) of the checklist block."""
    hdr = re.compile(HEADER_RE_TMPL.format(re.escape(cls)))
    hits = [i for i, line in enumerate(lines) if hdr.match(line)]
    if not hits:
        return None
    if len(hits) > 1:
        # caller reports the duplicate
        return (hits[0], hits[0], [])
    i = hits[0]
    j = i
    out: List[str] = []
    while j < len(lines):
        line = lines[j]
        if line.strip() == "":
            k = j + 1
            while k < len(lines) and lines[k].strip() == "":
                k += 1
            if k < len(lines) and lines[k].lstrip().startswith("#"):
                j = k
                continue
            break
        if line.lstrip().startswith("#"):
            out.append(line.strip())
            j += 1
            continue
        break
    return (i, j, out)


# --------------------------------------------------------------------------- #
# checks
# --------------------------------------------------------------------------- #


def check_block(rep: Report, cls: str, lines: Sequence[str], start: int, end: int) -> None:
    hdr = re.compile(HEADER_RE_TMPL.format(re.escape(cls)))
    hdrs = [i for i in range(start, end) if hdr.match(lines[i])]
    if not hdrs:
        rep.fail("BLOCK", "no `# %s method parity checklist:` header in the class body" % cls)
        return
    if len(hdrs) > 1:
        rep.fail("BLOCK", "%d checklist headers in the class body (lines %s) — exactly one is allowed" % (len(hdrs), ", ".join(str(h + 1) for h in hdrs)))
    blk = collect_block(lines, cls)
    assert blk is not None
    b_start, b_end, blk_lines = blk
    init = init_line(lines, start, end)
    if init == -1:
        rep.warn("BLOCK", "no `__init__` found; cannot prove the block sits above it")
    else:
        if b_start > init:
            rep.fail("BLOCK", "checklist block starts at line %d, AFTER `__init__` (line %d) — the block belongs above the constructor" % (b_start + 1, init + 1))
        elif b_end > init:
            rep.fail("BLOCK", "checklist block runs to line %d, past `__init__` (line %d) — the block must be one contiguous run above the constructor" % (b_end, init + 1))
        else:
            rep.ok("BLOCK", "checklist block is one contiguous run (lines %d-%d) above `__init__` (line %d)" % (b_start + 1, b_end, init + 1))

    in_block = set(range(b_start, b_end))
    strays: List[Tuple[int, str]] = []
    for i in range(start, end):
        if i in in_block:
            continue
        m = ANY_ROW_RE.match(lines[i].strip())
        if m:
            strays.append((i + 1, m.group(1)))
    if strays:
        rep.fail(
            "BLOCK",
            "checklist row(s) outside the block: %s — accessor rows must live in the checklist block, not scattered through the class body"
            % ", ".join("line %d (`%s`)" % (ln, nm) for ln, nm in strays),
        )
    else:
        rep.ok("BLOCK", "no checklist rows scattered outside the block")


def check_rows(rep: Report, cls: str, node: ast.ClassDef, blk_lines: Sequence[str]) -> None:
    methods = [n.name for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    rows: List[str] = []
    unparsed: List[str] = []
    bad_tokens: List[str] = []
    framework_block = _framework_only_block(blk_lines)
    for line in blk_lines:
        m = ANY_ROW_RE.match(line)
        if not m:
            continue
        rm = ROW_RE.match(line)
        if rm:
            rows.append(rm.group(2))
            name, reader, writer, release = rm.group(2), rm.group(6), rm.group(7), rm.group(8)
            if release == "framework":
                if not framework_block or reader != "—" or writer != "—":
                    bad_tokens.append("%s (`framework` is only valid on internal-member rows of a framework helper class: `[—] reader [—] writer`)" % name)
            elif not _RELEASE_COLUMN_RE.match(release):
                bad_tokens.append("%s (`%s` is not a valid AUTOSAR release token)" % (name, release))
        else:
            unparsed.append(m.group(1))
    if unparsed:
        rep.fail("ROWS", "row(s) not in the 6-column format (impl/docstring/test/reader/writer/release): %s" % ", ".join(unparsed))
    if bad_tokens:
        rep.fail("ROWS", "invalid release column token(s): %s" % "; ".join(bad_tokens))
    if rows != methods:
        missing = [m for m in methods if m not in rows]
        extra = [r for r in rows if r not in methods]
        detail = []
        if missing:
            detail.append("missing from checklist: %s" % ", ".join(missing))
        if extra:
            detail.append("not a method: %s" % ", ".join(extra))
        if not detail and rows:
            detail.append("checklist order %s != source order %s" % (rows, methods))
        if detail:
            rep.fail("ROWS", "%d method(s) vs %d checklist row(s) — %s" % (len(methods), len(rows), "; ".join(detail)))
    else:
        rep.ok("ROWS", "checklist == methods, %d rows in source order" % len(rows))


_DECLARED_NAME_RE = re.compile(r"<(?:[a-z0-9_]+:)?(?:group|complexType|element|simpleType|attributeGroup)\b[^>]*\bname=\"([^\"]+)\"")
_REMOVED_MARK = 'atp.Status="removed"'
_OBSOLETE_MARK = 'atp.Status="obsolete"'
_QUALIFIED_NAME_RE = re.compile(r'mmt\.qualifiedName="[^"]*\.([A-Za-z0-9_]+)"')
_RESTRICT_TO_STANDARDS_RE = re.compile(r'mmt\.RestrictToStandards="([^"]*)"')


def _xsd_index_in(text: str) -> Dict[str, object]:
    """One schema in a single pass: `{groups, types, declared}`.

    `groups[GROUP] = {"active": [tag, ...], "removed": [[tag, member, line], ...],
    "obsolete": [[tag, member, line], ...], "order": [tag, ...], "status": str,
    "has_element": bool}` for the group's direct sequence elements (the first
    declaration of a name wins, as in the parsers this replaces); `types[TYPE]`
    is `{"base": B}` for a complexContent/extension, `{"refs": [...]}` for the
    direct `x:group` refs of the type's sequence, or
    None when the type has neither; `declared` lists every name a
    group/complexType/element/simpleType/attributeGroup declares. Elements are walked with
    `//*` — `.iter()` also yields comment nodes, whose tag is not a string. An
    unparseable schema keeps only the regex-readable declared names.
    """
    try:
        from lxml import etree

        root = etree.fromstring(text.encode("utf-8"))
    except Exception:
        return {"groups": {}, "types": {}, "declared": sorted(set(_DECLARED_NAME_RE.findall(text)))}
    ns = {"x": "http://www.w3.org/2001/XMLSchema"}
    declared = {el.get("name") for el in root.xpath("//*") if etree.QName(el).localname in ("group", "complexType", "element", "simpleType", "attributeGroup") and el.get("name")}
    groups: Dict[str, object] = {}
    for group in root.xpath("//x:group[@name]", namespaces=ns):
        name = str(group.get("name"))
        if name in groups:
            continue
        active: List[str] = []
        removed: List[List[object]] = []
        obsolete: List[List[object]] = []
        restrict: Dict[str, str] = {}
        order: List[str] = []
        seq = group.find("x:sequence", ns)
        if seq is not None:
            for element in seq.findall("x:element", ns):
                tag = element.get("name")
                if not tag:
                    continue
                order.append(tag)
                infos = [appinfo.text or "" for appinfo in element.findall("x:annotation/x:appinfo", ns)]
                for info in infos:
                    match = _RESTRICT_TO_STANDARDS_RE.search(info)
                    if match:
                        restrict[tag] = match.group(1)
                        break
                status = "removed" if any(_REMOVED_MARK in info for info in infos) else "obsolete" if any(_OBSOLETE_MARK in info for info in infos) else None
                if status:
                    member = ""
                    for info in infos:
                        match = _QUALIFIED_NAME_RE.search(info)
                        if match:
                            member = match.group(1)
                            break
                    (removed if status == "removed" else obsolete).append([tag, member, element.sourceline or 0])
                else:
                    active.append(tag)
        group_infos = [appinfo.text or "" for appinfo in group.findall("x:annotation/x:appinfo", ns)]
        group_status = "removed" if any(_REMOVED_MARK in info for info in group_infos) else "obsolete" if any(_OBSOLETE_MARK in info for info in group_infos) else ""
        has_element = bool(order) or bool(group.findall(".//x:element", ns))
        groups[name] = {"active": active, "removed": removed, "obsolete": obsolete, "order": order, "status": group_status, "has_element": has_element, "restrict": restrict}
    types: Dict[str, object] = {}
    for ctype in root.xpath("//x:complexType[@name]", namespaces=ns):
        name = str(ctype.get("name"))
        if name in types:
            continue
        ext = ctype.find("x:complexContent/x:extension", ns)
        if ext is not None and ext.get("base"):
            types[name] = {"base": str(ext.get("base")).split(":")[-1]}
            continue
        seq = ctype.find("x:sequence", ns)
        types[name] = {"refs": [str(g.get("ref")).split(":")[-1] for g in seq.findall("x:group", ns) if g.get("ref")]} if seq is not None else None
    return {"groups": groups, "types": types, "declared": sorted(declared)}


def _xsd_index_partial(path: Path) -> Dict[str, object]:
    return _xsd_index_in(read(_REPO_ROOT / path))


def _xsd_index_flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, object]:
    releases: Dict[str, str] = {}
    for release in _release_order():
        path = _xsd_path(release)
        if path is not None:
            releases[release] = path.as_posix()
    return {"schemas": dict(parts), "releases": releases}


@_cached("xsd_index")
def _xsd_index() -> Dict[str, object]:
    """Every release schema, indexed once per file:
    `{"schemas": {repo-relative path: _xsd_index_in(...)}, "releases": {release: path}}`.

    Four helpers used to parse a whole schema per call — per class for two of
    them. Alias directories share a schema file, so each file is parsed once."""
    paths: List[Path] = []
    for release in _release_order():
        path = _xsd_path(release)
        if path is not None and path not in paths:
            paths.append(path)
    return _file_index("schema", "xsd_index", paths, _xsd_index_partial, _xsd_index_flatten)


def _xsd_schema(release: Optional[str]) -> Dict[str, object]:
    """The index entry of a release's schema — an empty entry when the release ships none."""
    index = _xsd_index()
    key = index["releases"].get(release or "")
    entry = index["schemas"].get(key) if key else None
    return entry if isinstance(entry, dict) else {"groups": {}, "types": {}, "declared": []}


@_cached("span_canonical_releases")
def _span_canonical_releases() -> Tuple[str, ...]:
    """The release.py `RELEASE_XSD_MAPPINGS` spellings, oldest first — the
    canonical names a `# Releases:` line is written in (alias directories such
    as `R4.3` or `R3.1` are normalized away)."""
    release_py = _REPO_ROOT / "src" / "armodel" / "release.py"
    names = re.findall(r'"(\d+\.\d+(?:\.\d+)?|R\d{2}-\d{2})":', read(release_py)) if release_py.exists() else []
    return tuple(name if name.startswith("R") else "R" + name for name in names)


@_cached("span_checked_releases")
def _span_checked_releases() -> Tuple[str, ...]:
    """Canonical releases whose schema could actually be read — the span is
    only asserted over these."""
    return tuple(rel for rel in _span_canonical_releases() if _xsd_path(rel) is not None)


@_cached_arg("xsd_group_has_members")
def _xsd_group_has_members(group: str) -> bool:
    """Does the class's UPPER-SNAKE XSD group declare any child element?"""
    for rel in _span_checked_releases():
        entry = (_xsd_schema(rel)["groups"] or {}).get(group)
        if isinstance(entry, dict) and entry.get("has_element"):
            return True
    return False


@_cached("release_span_index")
def _release_span_index() -> Dict[str, Set[str]]:
    """{model class: set of releases whose schema declares the class's
    UPPER-SNAKE name as a group, complexType, element, simpleType or attributeGroup}.

    Legacy schemas declare classes as `<xsd:element>` rather than groups, and
    attribute-only classes such as ARObject live in an `<xsd:attributeGroup>`,
    so all five declaration kinds count (Rule 0042). Read from the persisted
    schema index, so the regex scan of every bundled schema runs once."""
    upper = {_upper_group_name(cls): cls for cls in _model_base_map()}
    declared: Dict[str, Set[str]] = {}
    for rel in _span_checked_releases():
        for name in _xsd_schema(rel)["declared"]:
            if name in upper:
                declared.setdefault(name, set()).add(rel)
    return {cls: declared.get(upper_name, set()) for upper_name, cls in upper.items()}


@_cached_arg("active_span_segments")
def _active_span_segments(cls: str) -> List[List[str]]:
    """Contiguous runs of XSD-active releases for `cls` in canonical order."""
    active = _release_span_index().get(cls, set())
    segments: List[List[str]] = []
    run: List[str] = []
    for rel in _span_canonical_releases():
        if rel in active:
            run.append(rel)
        elif run:
            segments.append(run)
            run = []
    if run:
        segments.append(run)
    return segments


@_cached_arg("gapped_xsd_span")
def _gapped_xsd_span(cls: str) -> bool:
    """True when inactive gap releases separate the class's active XSD segments
    (e.g. R3.0.4/R3.1.2 empty groups plus the R4.0.3+ group)."""
    return len(_active_span_segments(cls)) > 1


@_cached_arg("release_declares_upper_group")
def _release_declares_upper_group(release: str, cls: str) -> bool:
    """Does `release`'s XSD declare the class's UPPER-SNAKE group at all?"""
    return _upper_group_name(cls) in (_xsd_schema(release)["declared"] or set())


_SPAN_LINE_RE = re.compile(r"^# Releases:\s*(.+)$")


def _parse_release_runs(value: str, checked: Optional[Set[str]] = None) -> Tuple[Set[str], Set[str]]:
    """`R2.1.18 - R3.2.3, R23-11 - LAST` -> (release names, unverifiable claims).

    ` - ` (spaced hyphen) is the range separator because release names
    themselves contain unspaced hyphens (`R19-03`); legacy `-` and `..` ranges
    are still accepted for existing checklists. A resolved run is a range claim:
    names the schemas cannot check are excluded from the result but not
    flagged; a STANDALONE release outside `checked` is reported as
    unverifiable, and a token that resolves to nothing stays in the result for
    the check to report."""
    order = _span_canonical_releases()
    index = {name: i for i, name in enumerate(order)}
    newest = len(order) - 1
    out: Set[str] = set()
    unverifiable: Set[str] = set()
    for run in value.split(","):
        run = run.strip()
        if not run:
            continue
        if run in index or run in ("FIRST", "LAST"):
            names = {order[0]} if run == "FIRST" else {order[newest]} if run == "LAST" else {run}
            out.update(names)
            if checked is not None:
                unverifiable.update(names - checked)
            continue
        bounds = None
        if " - " in run:
            bounds = run.split(" - ", 1)
        elif ".." in run:
            bounds = run.split("..", 1)
        else:
            for i, ch in enumerate(run):
                if ch == "-":
                    lo, hi = run[:i], run[i + 1 :]
                    if lo in index or lo == "FIRST" or hi in index or hi == "LAST":
                        bounds = (lo, hi)
                        break
        resolved = None
        if bounds is not None:
            lo, hi = bounds
            lo_i = index.get(lo, 0 if lo == "FIRST" else None)
            hi_i = index.get(hi, newest if hi == "LAST" else None)
            if lo_i is not None and hi_i is not None:
                resolved = order[min(lo_i, hi_i) : max(lo_i, hi_i) + 1]
        if resolved is None:
            out.add(run)
        else:
            out.update(resolved)
    return out, unverifiable


def _format_release_runs(present: Set[str]) -> str:
    order = _span_canonical_releases()
    positions = {name: i for i, name in enumerate(order)}
    chain = sorted((positions[name], name) for name in present if name in positions)
    runs: List[str] = []
    start = prev = None
    for _, name in chain:
        if prev is not None and positions[name] == positions[prev] + 1:
            prev = name
            continue
        if start is not None:
            runs.append(start if start == prev else "%s - %s" % (start, prev))
        start = prev = name
    if start is not None:
        runs.append(start if start == prev else "%s - %s" % (start, prev))
    return ", ".join(runs)


def check_span(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = (), index: Optional[Dict[str, Set[str]]] = None) -> None:
    """Rule 0042: the `# Releases:` checklist line states the AUTOSAR releases
    whose schema declares the class; SPAN verifies it against the derived span."""
    if enum:
        rep.ok("SPAN", "release span verified like any class")
        return
    spans = index if index is not None else _release_span_index()
    derived = spans.get(cls, set())
    line = next((line for line in blk_lines if _SPAN_LINE_RE.match(line)), None)
    if line is None:
        if not derived:
            rep.info("SPAN", "no schema declaration found for %s and no `# Releases:` line — hand-verify the span at 9b" % cls)
        else:
            rep.warn("SPAN", "no `# Releases:` line; derived span is `%s` — add it at the next sync (Rule 0042)" % _format_release_runs(derived))
        return
    checked = set(_span_checked_releases())
    written, unverifiable = _parse_release_runs(_SPAN_LINE_RE.match(line).group(1), checked)
    if not derived:
        rep.info("SPAN", "no schema declaration found for %s — the written span cannot be verified, hand-check it at 9b" % cls)
        return
    if unverifiable:
        rep.warn("SPAN", "%s asserts release(s) with no readable schema: %s — not verifiable (Rule 0042)" % (cls, ", ".join(sorted(unverifiable))))
    expected = derived & checked
    got = written & checked
    if got != expected:
        rep.fail("SPAN", "%s declares `# Releases: %s` but the schemas derive `%s` (Rule 0042)" % (cls, _format_release_runs(got) or "—", _format_release_runs(expected) or "—"))
    else:
        rep.ok("SPAN", "release span %s matches the schemas" % _format_release_runs(expected))


def check_spacing(rep: Report, lines: Sequence[str], start: int, end: int) -> None:
    """Rule 0008: every `__init__` attribute block must be separated by a blank line.

    Black and ruff cap the *maximum* blank lines, never a *minimum*, so glued-together
    fields pass every other check in this file. That is why this reads the raw text:
    the AST cannot see blank lines at all.
    """
    init = init_line(lines, start, end)
    if init == -1:
        return
    stop = init + 1
    while stop < end and not re.match(r"^\s{4}def\s", lines[stop]):
        stop += 1
    attr = re.compile(r"^\s+self\.\w+\s*[:=]")
    offenders: List[str] = []
    prev: Optional[int] = None
    for i in range(init + 1, stop):
        if not attr.match(lines[i]):
            continue
        if prev is not None and not any(not lines[j].strip() for j in range(prev + 1, i)):
            offenders.append(lines[prev].strip())
        prev = i
    if offenders:
        rep.fail("SPACING", "Rule 0008: `__init__` attribute blocks must be separated by a blank line; %d glued pair(s), first: %s" % (len(offenders), offenders[0]))
    else:
        rep.ok("SPACING", "`__init__` attribute blocks are blank-line separated")


_TYPE_COMMENT_RE = re.compile(r"^\s*self\.[A-Za-z_]\w*\s*(?::\s*[^=#]+)?=\s*[^#]*#\s*type\s*:(?!\s*ignore\b)")


def check_type_comments(rep: Report, lines: Sequence[str], start: int, end: int) -> None:
    """Rule 0003: a member is a PEP 526 annotated assignment, never a trailing `# type:` comment."""
    hits = ["line %d: %s" % (start + offset + 1, line.strip()) for offset, line in enumerate(lines[start:end]) if _TYPE_COMMENT_RE.search(line)]
    if hits:
        rep.fail("TYPE-COMMENT", "Rule 0003: trailing `# type:` comment on a member assignment — annotate the assignment instead; %d found, first: %s" % (len(hits), hits[0]))
    else:
        rep.ok("TYPE-COMMENT", "no trailing `# type:` comment on a member assignment")


def _docstring_of(node: ast.ClassDef, name: str) -> Optional[str]:
    for fn in node.body:
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)) and fn.name == name:
            return ast.get_docstring(fn)
    return None


def check_doc_tail(rep: Report, node: ast.ClassDef, lines: Sequence[str], start: int, end: int) -> None:
    """Rule 0012.2.5.3: a `Tags:`/`Stereotypes:` tail belongs at *every* level.

    The spec `Note` is copied verbatim, tail included, onto the `__init__` comment, the
    getter and the setter. A tail that reaches the comment but not the accessors is
    still a verbatim-fidelity defect, and one no existing check can see.
    """
    # Two patterns on purpose. A docstring's tail sits on an inner line, so the
    # presence test must not be `$`-anchored (that was a real false-positive bug:
    # it failed every accessor whose tail was followed by a Returns: block).
    # The content pattern is only ever applied to a single comment line.
    tail_line = re.compile(r"\b(?:Tags|Stereotypes):(.*)$")
    tail_any = re.compile(r"\b(?:Tags|Stereotypes):")
    init = init_line(lines, start, end)
    if init == -1:
        return
    stop = init + 1
    while stop < end and not re.match(r"^\s{4}def\s", lines[stop]):
        stop += 1
    semantic: List[str] = []
    schema: List[str] = []
    for i in range(init + 1, stop):
        m = re.match(r"^\s+self\.(\w+)\s*[:=]", lines[i])
        if not m:
            continue
        comment = ""
        j = i - 1
        while j > init and lines[j].strip().startswith("#"):
            comment = lines[j].strip() + " " + comment
            j -= 1
        tm = tail_line.search(comment)
        if not tm:
            continue
        member = m.group(1)
        acc = member[0].upper() + member[1:]
        names = [n for n in ("get" + acc, "set" + acc, "add" + acc) if any(isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)) and f.name == n for f in node.body)]
        for n in names:
            doc = _docstring_of(node, n) or ""
            if tail_any.search(doc):
                continue
            # atp.* / Stereotypes: carry meaning (enum indexes, stereotypes, split
            # keys) and are part of the verbatim Note, so dropping them is a real
            # fidelity defect. xml.* is schema plumbing — the accessor's job is the
            # value, not the sequence offset — so that one only warns.
            bucket = semantic if ("atp." in tm.group(1) or "Stereotypes" in comment) else schema
            bucket.append("%s.%s" % (node.name, n))
    if semantic:
        rep.fail(
            "DOCTAIL",
            "Rule 0012.2.5.3: the `atp.`/`Stereotypes:` tail is part of the verbatim Note and is kept on the `__init__` comment but missing from %d accessor docstring(s): %s"
            % (len(semantic), ", ".join(semantic[:4])),
        )
    if schema:
        rep.warn("DOCTAIL", "%d accessor docstring(s) omit the `xml.*` schema tags carried by their `__init__` comment (cosmetic, not spec fidelity): %s" % (len(schema), ", ".join(schema[:4])))
    if not semantic and not schema:
        rep.ok("DOCTAIL", "`Tags:`/`Stereotypes:` tails reach every accessor docstring")


@_cached("spec_tables")
def _spec_tables() -> Dict[str, Dict[str, List[str]]]:
    """`{corpus: {document: {table id: [captions]}}}` from the shared markdown index.

    Table IDs are unique only within a document; retain release and document identity
    in the outer mapping used by citation checks.
    """
    return {corpus: {doc: payload["tables"] for doc, payload in docs.items()} for corpus, docs in _markdown_corpus_index().items()}


_CAPTION_TAG_RE = re.compile(r"<<[^>]*>>")
_CAPTION_ABSTRACT_RE = re.compile(r"\(abstract\)", re.I)
_CAPTION_SPACE_RE = re.compile(r"\s+")


@_cached_arg("norm_caption")
def _norm_caption(name: str) -> str:
    name = _CAPTION_TAG_RE.sub("", name)
    name = _CAPTION_ABSTRACT_RE.sub("", name)
    return _CAPTION_SPACE_RE.sub("", name).strip().lower()


_MARKDOWN_CAPTION_RE = re.compile(r"^#{0,3}\s*Table\s+([0-9A-Z]+\.[0-9]+):\s*(.+)$")
_MARKDOWN_DECL_RE = re.compile(r"^\s*\|\s*(?:Class|Enumeration|Primitive)\s*\|\s*([A-Za-z0-9_]+)")
_MARKDOWN_PACKAGE_RE = re.compile(r"^\s*\|\s*Package\s*\|\s*([^|]+)")


def _markdown_files() -> List[Path]:
    """Markdown paths in `_corpora()` release order, then filename order."""
    out: List[Path] = []
    for corpus in _corpora():
        base = _REPO_ROOT / "autosar" / corpus / "markdown"
        if base.is_dir():
            out.extend(path.relative_to(_REPO_ROOT) for path in sorted(base.glob("*.md")))
    return out


def _markdown_file_partial(path: Path) -> Dict[str, object]:
    """One read of a corpus markdown document extracts captions, Package and Base rows.

    Attribution deliberately mirrors the former independent builders; the returned
    payload is JSON-native for `_file_index` persistence.
    """
    lines = read(_REPO_ROOT / path).splitlines()
    captions: List[Tuple[int, str, str]] = []
    tables: Dict[str, List[str]] = {}
    for line_num, line in enumerate(lines):
        match = _MARKDOWN_CAPTION_RE.match(line)
        if match:
            table_id, title = match.group(1), match.group(2).strip()
            captions.append((line_num, table_id, title))
            tables.setdefault(table_id, []).append(title)
    normalized_captions = [(line, table_id, title, _norm_caption(title)) for line, table_id, title in captions]

    blocks: List[Tuple[int, int, str, Optional[str], Optional[str]]] = []
    i = 0
    while i < len(lines):
        if not lines[i].lstrip().startswith("|"):
            i += 1
            continue
        j = i
        class_name: Optional[str] = None
        base_declared: Optional[str] = None
        package: Optional[str] = None
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            class_match = _MARKDOWN_DECL_RE.match(lines[j])
            if class_name is None and class_match:
                class_name = class_match.group(1)
            cells = [cell.strip() for cell in lines[j].strip().strip("|").split("|")]
            if base_declared is None and len(cells) > 1 and cells[0].lower() in ("class", "enumeration", "primitive"):
                base_declared = cells[1]
            package_match = _MARKDOWN_PACKAGE_RE.match(lines[j])
            if package is None and package_match:
                package = package_match.group(1).strip()
            j += 1
        blocks.append((i, j, class_name or "", package, base_declared))
        i = j

    package_rows: Dict[str, str] = {}
    for block_index, (start, end, class_name, package, _base_declared) in enumerate(blocks):
        if package is None:
            continue
        declared = class_name
        if not declared:
            for previous_start, previous_end, previous_class, _previous_package, _previous_base in reversed(blocks[:block_index]):
                if previous_class and start - previous_end <= 5:
                    declared = previous_class
                    break
        if not declared:
            continue
        target = _norm_caption(declared)
        best: Optional[Tuple[int, str, str]] = None
        for caption_line, table_id, title, normalized in normalized_captions:
            if normalized == target:
                distance = abs(caption_line - start)
                if best is None or distance < best[0]:
                    best = (distance, table_id, title)
        if best is not None:
            package_rows.setdefault(best[1], package)

    base_rows: Dict[str, List[str]] = {}
    by_title: Dict[str, List[Tuple[int, str, str]]] = {}
    for line_num, table_id, title in captions:
        by_title.setdefault(_norm_caption(title), []).append((line_num, table_id, title))
    for start, end, _class_name, _package, declared in blocks:
        if not captions:
            break
        middle = (start + end - 1) / 2
        candidates = by_title.get(_norm_caption(declared)) if declared else None
        caption_line, table_id, _title = min(candidates or captions, key=lambda cap: abs(cap[0] - middle))
        if candidates and abs(caption_line - start) > 250:
            continue
        for line in lines[start:end]:
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if not cells or cells[0].lower() != "base":
                continue
            for cell in cells[1:]:
                for name in cell.split(","):
                    name = name.strip()
                    if name and name != "-":
                        names = base_rows.setdefault(table_id, [])
                        if name not in names:
                            names.append(name)
    return {"tables": tables, "packages": package_rows, "bases": base_rows}


def _markdown_index_fold(parts: Sequence[Tuple[str, dict]]) -> Dict[str, Dict[str, Dict[str, object]]]:
    out: Dict[str, Dict[str, Dict[str, object]]] = {}
    for rel, payload in parts:
        path = Path(rel)
        release = path.parts[1]
        out.setdefault(release, {})[path.stem] = payload
    return out


@_cached("markdown_corpus_index")
def _markdown_corpus_index() -> Dict[str, Dict[str, Dict[str, object]]]:
    """Per-document captions, Package and Base indexes from one markdown read."""
    return _file_index("corpus", "markdown_tables", _markdown_files(), _markdown_file_partial, _markdown_index_fold)


@_cached("spec_package_rows")
def _spec_package_rows() -> Dict[Tuple[str, str, str], str]:
    """`{(corpus, document, table ID): Package row}` projected from the shared file index."""
    out: Dict[Tuple[str, str, str], str] = {}
    for corpus, documents in _markdown_corpus_index().items():
        for document, payload in documents.items():
            for table_id, package in payload["packages"].items():
                out.setdefault((corpus, document, table_id), package)
    return out


_CITATION_RE = re.compile(r"AUTOSAR_(?:(CP|FO|AP)_TPS_|TPS_)?(\w+)\.pdf.*?Table\s+([0-9A-Z]+\.[0-9]+)")


@_cached("caption_index", domain="corpus")
def _caption_index() -> Dict[str, List[Tuple[str, str, str]]]:
    """Normalized caption -> [(corpus, document, table id)] over the whole corpus."""
    out: Dict[str, List[Tuple[str, str, str]]] = {}
    for corpus, docs in _spec_tables().items():
        for doc, tables in docs.items():
            for tid, captions in tables.items():
                key = (corpus, doc, tid)
                for norm in {_norm_caption(caption) for caption in captions}:
                    out.setdefault(norm, []).append(key)
    return out


def _class_table_corpora(cls: str) -> List[Tuple[str, str, str]]:
    """(corpus, document, table id) for every corpus whose spec tables caption `cls`."""
    return list(_caption_index().get(_norm_caption(cls), ()))


def _has_any_xsd_group_or_type(cls: str) -> bool:
    """True when any bundled release schema declares an UPPER-SNAKE group or complexType for `cls`."""
    upper = _upper_group_name(cls)
    for release in _release_order():
        schema = _xsd_schema(release)
        if upper in schema["groups"] or upper in schema["types"]:
            return True
    return False


def _framework_only_block(blk_lines: Sequence[str]) -> bool:
    """True when the checklist declares framework-only provenance (Rule 0002)."""
    return any(x.startswith((FRAMEWORK_LINE, FRAMEWORK_MARKER)) for x in blk_lines)


def _framework_only_eligible(cls: str) -> bool:
    """A pure code-side framework helper: no own spec table in any corpus and no XSD group/type."""
    return not _class_table_corpora(cls) and not _has_any_xsd_group_or_type(cls)


def check_citation(rep: Report, cls: str, blk_lines: Sequence[str]) -> None:
    """Rule 0002: the `# Spec:` citation must name a table that really defines this class.

    A citation is the only pointer from code back to the spec, so a dangling one makes
    the whole class unverifiable. Aliases and cross-document reproductions are reported
    as warnings rather than failures — they are legitimate, just not the defining table.
    """
    specs = [x for x in blk_lines if x.startswith("# Spec:")]
    if _framework_only_block(blk_lines):
        if specs:
            rep.fail(
                "CITATION",
                "framework-only helper class must not cite `# Spec:` (borrowing another class's table is a false citation; Rule 0002)",
            )
            return
        rep.ok("CITATION", "framework-only helper — no own spec table or XSD group; provenance is the internal framework API")
        return
    if not specs:
        return
    line = specs[0]
    discovered = _class_table_corpora(cls)
    order = _release_order()
    if "xsd" in line:  # XSD-only class: no PDF table by definition
        if discovered:
            corpus, doc, tid = min(discovered, key=lambda item: order.index(item[0]) if item[0] in order else len(order))
            rep.fail(
                "CITATION",
                "`# Spec:` claims XSD-only provenance, but %s/%s Table %s defines %s — re-sync from that corpus table and replace the `# XSD verified:` marker with `# Spec verified: %s` (Rule 0016.3)"
                % (corpus, doc, tid, cls, corpus),
            )
            return
        rep.ok("CITATION", "XSD-only class — provenance is the schema, not a PDF table")
        return
    stamp = next((x for x in blk_lines if x.startswith("# Spec verified:")), "")
    stamped_release = stamp.split(":", 1)[1].strip() if stamp else ""
    if stamped_release and discovered and stamped_release in order:
        newest = min((item for item in discovered if item[0] in order), key=lambda item: order.index(item[0]), default=None)
        if newest and order.index(newest[0]) < order.index(stamped_release):
            rep.fail(
                "CITATION",
                "`%s` is stamped `%s`, but the newer %s corpus (%s Table %s) defines %s — re-sync from the newest corpus carrying the table (Rule 0016.3)"
                % (cls, stamped_release, newest[0], newest[1], newest[2], cls),
            )
            return
    modeled_captions = {_norm_caption(n) for n in _model_base_map()}
    for line in specs:
        _check_citation_line(rep, cls, line, blk_lines, discovered, modeled_captions)
    _check_row_release_backing(rep, blk_lines)


def _check_citation_line(rep: Report, cls: str, line: str, blk_lines: Sequence[str], discovered: List[Tuple[str, str, str]], modeled_captions: Set[str]) -> None:
    """Verify one `# Spec:` citation line (Rule 0002). Multiple lines back a multi-release checklist."""
    m = _CITATION_RE.search(line)
    if not m:
        rep.info("CITATION", "`# Spec:` line not in the `<pdf>, Table N.M` form — confirm the citation by hand")
        return
    platform, template, table_id = m.group(1), m.group(2), m.group(3)
    doc = f"AUTOSAR_{platform}_TPS_{template}" if platform else f"AUTOSAR_TPS_{template}"
    corpus = _corpus_of(doc, blk_lines, line)
    docs = _spec_tables().get(corpus) or {}
    if doc not in docs:
        # The marker may name the synced release while the cited table lives in an
        # older corpus (Rule 0019 combine) — search the other corpora before giving up.
        for other in _corpora():
            if doc in (_spec_tables().get(other) or {}):
                corpus, docs = other, _spec_tables()[other]
                break
    if doc not in docs:
        if _external_doc_exists(doc):
            rep.info(
                "CITATION",
                "cited document %s is not in the indexed corpora, but its PDF exists in an external PDF-only corpus — verify the citation by hand (Rule 0016.3 step 6; pdf_page.py --root)" % doc,
            )
        else:
            rep.info("CITATION", "cited document %s is not in the %s corpus — verify the citation by hand" % (doc, corpus))
        return
    if table_id not in docs[doc]:
        # The same document is re-numbered across releases (Table 2.10 is the
        # implementation class in R4.1.3 and the abstract one in R4.2.1) — a cited
        # table missing from the resolved corpus may exist in another one.
        for other in _corpora():
            if table_id in ((_spec_tables().get(other) or {}).get(doc) or {}):
                corpus, docs = other, _spec_tables()[other]
                break
    if table_id not in docs[doc]:
        if _external_doc_exists(doc):
            rep.info(
                "CITATION",
                "Table %s of %s is not in the indexed corpora, but %s.pdf exists in an external PDF-only corpus — verify the citation by hand (Rule 0016.3 step 6; pdf_page.py --root)"
                % (table_id, doc, doc),
            )
            return
        rep.fail("CITATION", "`# Spec:` cites %s, Table %s, but that document has no such table — the citation cannot be verified" % (doc, table_id))
        return
    captions = docs[doc][table_id]
    # A src name that is the spec caption plus a disambiguating prefix is a recorded
    # rename (ARList for `List`), not a mis-citation — but only when the caption is
    # NOT itself a distinct modeled spec class's own table. Otherwise a prefix like
    # `Abstract` in `AbstractAUTOSAR` would falsely claim `AUTOSAR`'s Table E.1.
    modeled_captions = {_norm_caption(n) for n in _model_base_map()}
    if any(cls.lower() in c.lower() or (cls.lower().endswith(c.lower()) and _norm_caption(c) not in modeled_captions) for c in captions):
        rep.ok("CITATION", "Table %s of %s defines %s" % (table_id, doc, cls))
        return
    # The caption is a different class. Either this class is documented elsewhere (a
    # reproduction or a recorded rename) or the citation is simply wrong.
    for other, tables in docs.items():
        for tid, caps in tables.items():
            if any(cls.lower() == c.lower() for c in caps):
                rep.warn(
                    "CITATION",
                    "Table %s of %s is captioned %s, not %s — %s is defined in %s Table %s (recorded rename or cross-document reproduction; prefer the defining table)"
                    % (table_id, doc, "/".join(captions), cls, cls, other, tid),
                )
                return
    if not discovered and any(_norm_caption(c) in modeled_captions for c in captions):
        rep.fail(
            "CITATION",
            "`# Spec:` cites %s, Table %s, captioned %s — that is %s's own defining table, not %s's; a framework helper with no own spec table must use `# Framework:` (Rule 0002)"
            % (doc, table_id, "/".join(captions), "/".join(captions), cls),
        )
        return
    rep.fail("CITATION", "`# Spec:` cites %s, Table %s, captioned %s — that table does not define %s and no other table in the corpus does either" % (doc, table_id, "/".join(captions), cls))


def _check_row_release_backing(rep: Report, blk_lines: Sequence[str]) -> None:
    """Rule 0002: a multi-release checklist must cite a corpus for every distinct row release."""
    row_releases = {ROW_RE.match(x).group(8) for x in blk_lines if ROW_RE.match(x)}
    real = {r for r in row_releases if r != "framework"}
    if len(real) < 2:
        return  # single-release blocks may omit the explicit corpus prefix on `# Spec:`
    cited: Set[str] = set()
    for line in blk_lines:
        if not line.startswith("# Spec:"):
            continue
        m = re.match(r"^# Spec:\s*(R?\d[\d.\-]*)/", line)
        if m:
            prefix = m.group(1)
            cited.add(prefix if prefix.startswith("R") else "R" + prefix)
        cited.update(re.findall(r"\((R\d{2}-\d{2}|\d+\.\d+\.\d+)\)", line))
    marker = _marker_release(blk_lines)
    if marker:
        cited.add(marker)
    # A canonical first `# Spec:` line without an explicit release prefix names the
    # class's primary corpus implicitly (older combine blocks written before the
    # unified format); its dominant row release is that line's backing release.
    specs = [x for x in blk_lines if x.startswith("# Spec:")]
    if specs and not (re.match(r"^# Spec:\s*(R?\d[\d.\-]*)/", specs[0]) or re.search(r"\((R\d{2}-\d{2}|\d+\.\d+\.\d+)\)", specs[0])):
        counts = Counter(ROW_RE.match(x).group(8) for x in blk_lines if ROW_RE.match(x))
        dominant = max((r for r in real), key=lambda r: counts[r], default=None)
        if dominant:
            cited.add(dominant)
    missing = sorted(real - cited)
    if missing:
        rep.fail(
            "CITATION",
            "multi-release checklist row(s) carry release(s) %s with no matching `# Spec:` line (or marker release) — add one `# Spec:` line per distinct row release, newest first (Rule 0002)"
            % ", ".join(missing),
        )
    else:
        rep.ok("CITATION", "every per-row release is backed by a `# Spec:` citation or marker release (%s)" % ", ".join(sorted(real)))


def check_location(rep: Report, cls: str, blk_lines: Sequence[str], path: Path) -> None:
    """Rule 0007: the defining module must match the cited table's spec `Package` row.

    A directory mismatch fails (the LifeCycleState pattern: a batch stub or a
    mega-module hosting the class in another package's module). Same-directory
    differences in file shape or tail naming warn (spec typo, recorded rename,
    `X.py` + `X/` shadowing) — they are adjudicated at 9b. No indexed Package row
    or a non-PDF citation stays INFO: the check stays silent rather than guess.
    """
    specs = [x for x in blk_lines if x.startswith("# Spec:")]
    if not specs:
        return
    line = specs[0]
    if "xsd" in line:  # XSD-only class: no PDF table, hence no Package row
        rep.info("LOCATION", "XSD-only class — no PDF Package row; confirm the module by hand (Rule 0007)")
        return
    m = _CITATION_RE.search(line)
    if not m:
        rep.info("LOCATION", "`# Spec:` line not in the `<pdf>, Table N.M` form — confirm the location by hand")
        return
    platform, template, table_id = m.group(1), m.group(2), m.group(3)
    doc = "AUTOSAR_%s_TPS_%s" % (platform, template) if platform else "AUTOSAR_TPS_%s" % template
    corpus = _corpus_of(doc, blk_lines, line)
    pkg = _spec_package_rows().get((corpus, doc, table_id))
    if pkg is None and not corpus:
        # Only an unknown corpus may be resolved by cross-corpus fallback. A
        # known corpus with no Package row stays INFO (Rule 0007): a table id
        # in a different release can name a different class after renumbering
        # (e.g. R26-11 Table 9.38 Url vs R23-11 Table 9.38 Tt).
        for other in _corpora():
            pkg = _spec_package_rows().get((other, doc, table_id))
            if pkg is not None:
                break
    if pkg is None:
        rep.info("LOCATION", "no Package row indexed for %s Table %s in corpus %s — confirm the module by hand (Rule 0007)" % (doc, table_id, corpus or "unknown"))
        return
    try:
        actual = path.resolve().relative_to(MODELS_DIR.resolve())
    except ValueError:
        rep.info("LOCATION", "defining file %s is outside %s — confirm the location by hand" % (path, MODELS_DIR))
        return
    segs = tuple(s.replace(" ", "") for s in pkg.split("::") if s.strip())
    if segs and segs[0] == "M2":
        segs = ("M2",) + segs[1:]
    if not segs:
        rep.info("LOCATION", "unmappable Package row `%s` — confirm the module by hand" % pkg)
        return
    tail_dir = MODELS_DIR.joinpath(*segs[:-1], segs[-1])
    if (tail_dir / "__init__.py").is_file():
        expected = segs[:-1] + (segs[-1], "__init__.py")
    else:
        expected = segs[:-1] + (segs[-1] + ".py",)
    if actual.parts == expected:
        rep.ok("LOCATION", "module %s matches spec Package %s" % (path, pkg))
        return
    if actual.parts[:-1] == expected[:-1]:
        rep.warn(
            "LOCATION",
            "%s sits in the spec Package %s directory but the module is named %s (spec implies %s) — spec typo, recorded rename, or Rule 0007 shadowing; confirm at 9b"
            % (cls, pkg, actual.parts[-1], "/".join(expected)),
        )
        return
    rep.fail(
        "LOCATION",
        "spec Package %s implies %s, but the class is defined in %s — Rule 0007 misplacement; move the class, its mirrored test, and every import site as part of this sync"
        % (pkg, "/".join(expected), "/".join(actual.parts)),
    )


@_cached("spec_base_rows")
def _spec_base_rows() -> Dict[Tuple[str, str, str], Optional[Tuple[str, ...]]]:
    """`{(corpus, document, table ID): Base row}` projected from the shared markdown index."""
    out: Dict[Tuple[str, str, str], Optional[Tuple[str, ...]]] = {}
    for corpus, documents in _markdown_corpus_index().items():
        for document, payload in documents.items():
            for table_id, names in payload["bases"].items():
                out[(corpus, document, table_id)] = tuple(names) if names else None
    return out


def _norm_spec_attr(name: str) -> str:
    """Spec `Attribute` names are PDF conversions: `firstElement Instance` is one
    identifier wrapped across a line, and `(ordered)` is a qualifier rather than
    part of the name. Strip both without changing case."""
    name = re.sub(r"\([^)]*\)", "", name)
    name = re.sub(r"\s+", "", name)
    return name.strip().strip("|").strip()


def _spec_rows_encode(rows: Dict[str, Dict[str, List[Tuple[str, str, str]]]]) -> Dict[str, Dict[str, List[List[str]]]]:
    return {doc: {table_id: [list(row) for row in table_rows] for table_id, table_rows in tables.items()} for doc, tables in rows.items()}


def _spec_rows_decode(raw: Dict[str, Dict[str, List[List[str]]]]) -> Dict[str, Dict[str, List[Tuple[str, str, str]]]]:
    return {doc: {table_id: [tuple(row) for row in table_rows] for table_id, table_rows in tables.items()} for doc, tables in raw.items()}


@_cached("spec_attr_rows", domain="corpus", encode=_spec_rows_encode, decode=_spec_rows_decode)
def _spec_attr_rows() -> Dict[str, Dict[str, List[Tuple[str, str, str]]]]:
    """Attribute rows parsed so far, per cited document (`corpus/doc`)."""
    return {}


def _spec_attr_rows_for_doc(corpus: str, doc: str) -> Dict[str, List[Tuple[str, str, str]]]:
    """{table id: [(name, mult, kind), ...]} for one spec document.

    A document is parsed on its first cite and then persisted, so a
    single-class audit pays for the one markdown file it cites once — not for
    the whole corpus, and not again on the next run."""
    rows = _spec_attr_rows()
    key = corpus + "/" + doc
    if key not in rows:
        rows[key] = _spec_attr_rows_in(corpus, doc)
        _cache_merge("corpus", "spec_attr_rows", _spec_rows_encode(rows))
    return rows[key]


def _spec_attr_rows_in(corpus: str, doc: str, with_type: bool = False) -> Dict[str, List[Tuple[str, ...]]]:
    """Mirrors `_spec_base_rows`' page-split attribution: a `|` block is tied to
    the caption naming the class it declares (captions may trail the body, page
    breaks repeat headers and captions). Attribute rows are recognised by their
    Mult/Kind columns in every fragment, since the `Attribute` header is often
    printed only in the first one.

    Rows are `(name, mult, kind)`; `with_type=True` returns `(name, type, mult, kind)`
    with the Type cell's PDF line-wrap spaces removed (spec_table.py, Phase 0)."""
    out: Dict[str, List[Tuple[str, ...]]] = {}
    path = _REPO_ROOT / "autosar" / corpus / "markdown" / (doc + ".md")
    if not path.is_file():
        return out
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    caption_re = re.compile(r"^#{0,3}\s*Table\s+([0-9A-Z]+\.[0-9]+):\s*(.+)$")
    decl_re = re.compile(r"^\s*\|\s*(?:Class|Enumeration|Primitive)\s*\|\s*([^|]+)")
    mult_re = re.compile(r"^(?:\*|0\.\.1|0\.\.\*|1\.\.\*|\d+)$")
    kinds = {"ref", "iref", "tref", "aggr", "attr", ""}
    header_cells = {"class", "package", "note", "base", "attribute", "aggregated by", "type", "mult.", "mult", "kind", "-"}
    blocks: List[Tuple[int, int, str]] = []
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            j = i
            cls_name = ""
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                if not cls_name:
                    m = decl_re.match(lines[j])
                    if m:
                        cls_name = m.group(1)
                j += 1
            blocks.append((i, j, cls_name))
            i = j
        else:
            i += 1
    caps: List[Tuple[int, str, str, str]] = []
    for k, line in enumerate(lines):
        m = caption_re.match(line)
        if m:
            caps.append((k, m.group(1), m.group(2), _norm_caption(m.group(2))))
    for b_start, b_end, cls_name in blocks:
        if not cls_name or not caps:
            continue
        candidates = [c for c in caps if c[3] == _norm_caption(cls_name)]
        pos, table_id = min(candidates or caps, key=lambda c: abs(c[0] - b_start))[:2]
        if candidates and abs(pos - b_start) > 250:
            continue  # page-split fragment too far from a same-name caption
        attrs: List[Tuple[str, ...]] = []
        # Collect attribute rows from EVERY fragment of a page-split table: the
        # `Attribute` header is often printed only in the first block while the
        # rest repeat just the `Class` row. A row is an attribute row when its
        # Mult column is a multiplicity and its Kind column is a known Kind —
        # that skips header/Note/Base rows without needing the header in-block.
        for line in lines[b_start:b_end]:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4:
                continue
            name = _norm_spec_attr(cells[0])
            mult, kind = cells[2].strip(), cells[3].strip().lower()
            if not name or name.startswith("-") or name.lower() in header_cells:
                continue
            if not mult_re.match(mult) or kind not in kinds:
                continue
            attrs.append((name, re.sub(r"\s+", "", cells[1]), mult, kind) if with_type else (name, mult, kind))
        if attrs:
            merged = out.setdefault(table_id, [])
            for a in attrs:
                if a not in merged:
                    merged.append(a)
    return out


_KIND_SUFFIX = {"ref": ("Ref", "Refs"), "iref": ("IRef", "IRefs"), "tref": ("TRef", "TRefs")}


def _expected_spec_member(spec_name: str, mult: str, kind: str) -> Optional[str]:
    """Expected Python field name for a spec Attribute row, per Rule 0001.5."""
    base = spec_name[:1].lower() + spec_name[1:]
    if not base:
        return None
    multi = "*" in mult
    suffixes = _KIND_SUFFIX.get(kind.lower())
    if suffixes is not None:
        return base + (suffixes[1] if multi else suffixes[0])
    if kind.lower() in ("aggr", "attr", ""):
        if multi and not base.endswith("s"):
            if base.endswith("y") and len(base) > 1 and base[-2] not in "aeiou":
                base = base[:-1] + "ies"  # Entry -> Entries, Dependency -> Dependencies
            else:
                base += "s"
        return base
    return None  # unknown Kind — not mechanically judgeable


def _late_binds_partial(path: Path) -> Dict[str, List[str]]:
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return {}
    out: Dict[str, List[str]] = {}
    for n in ast.walk(tree):
        if not isinstance(n, ast.Assign) or len(n.targets) != 1:
            continue
        target = n.targets[0]
        if not (isinstance(target, ast.Attribute) and target.attr == "__bases__" and isinstance(target.value, ast.Name)):
            continue
        value = n.value
        names = []
        if isinstance(value, ast.Tuple):
            names = [e.id for e in value.elts if isinstance(e, ast.Name)]
        elif isinstance(value, ast.Name):
            names = [value.id]
        if names:
            out.setdefault(target.value.id, names)
    return out


@_cached("late_binds")
def _late_binds() -> Dict[str, List[str]]:
    """Classes rebased at import time via `ClassName.__bases__ = (...)`.

    The ARElement late-bind (ARPackage.py) gives classes like AclPermission their
    real base only at runtime — invisible to a pure AST base walk, which makes an
    under-derived verdict a false positive for every late-bound class."""
    return _file_index("source", "late_binds", _relative_rglob(MODELS_DIR), _late_binds_partial, _first_map)


def _ancestor_closure(cls: str, base_map: Dict[str, List[str]]) -> Set[str]:
    seen: Set[str] = set()
    frontier = list(base_map.get(cls, []))
    while frontier:
        b = frontier.pop(0)
        if b in seen:
            continue
        seen.add(b)
        frontier.extend(base_map.get(b, []))
    return seen


def _most_derived(candidates: Set[str], base_map: Dict[str, List[str]]) -> Optional[str]:
    """The candidate that has all the others as ancestors, or None when ambiguous.

    Iterating in sorted order keeps the tie-break deterministic — candidates is
    a set, and set order varies with the per-process hash seed."""
    best: Optional[str] = None
    for c in sorted(candidates):
        others = candidates - {c}
        if others <= _ancestor_closure(c, base_map):
            return c
        if best is None or len(_ancestor_closure(c, base_map) & candidates) > len(_ancestor_closure(best, base_map) & candidates):
            best = c
    return best


def _spec_base_row_any_corpus(doc: str, table_id: str) -> Optional[Tuple[str, ...]]:
    """The Base row for `doc`/`table_id` in whichever corpus carries it.

    An older-corpus class cites a pre-split document (`AUTOSAR_TPS_…`), whose
    table often exists in no other release and whose marker is not written yet at
    Step 7 — resolving by the newest corpus that merely carries the document
    would miss the table and downgrade every base check to INFO."""
    rows = _spec_base_rows()
    for corpus in _corpora():
        row = rows.get((corpus, doc, table_id))
        if row:
            return row
    return None


def check_spec_base(rep: Report, cls: str, blk_lines: Sequence[str], enum: bool) -> None:
    """Rule 0001.2, mechanical: the model class must derive the most-derived base
    the spec table's Base row names.

    The round-trip tests and the field↔spec cross-check are blind to a wrong base:
    an under-derived class (DefItem modeled on plain ARObject where Table 9.16's
    Base row ends in Referrable) silently drops the inherited SHORT-NAME from its
    XML — and its checklist can still read all-[x]. The Base row lists the whole
    inheritance chain flattened; the most-derived name in it that is modeled in
    the repo is what the class must actually inherit from. The row may flatten a
    multi-inheritance chain the linear repo model cannot express exactly — the
    most-derived pick is then best-effort, and the FAIL is the prompt to decide
    the layout, not a mechanical verdict. Page-split attribution of the row is
    heuristic too; triage belongs in the audit baseline, not in silent skips."""
    if enum:
        return
    specs = [x for x in blk_lines if x.startswith("# Spec:")]
    if not specs:
        return
    if "xsd" in specs[0]:
        rep.info("SPEC-BASE", "no PDF table to read a Base row from — the release schema's XSD-BASE line and the 9b eye check cover the hierarchy")
        return
    m = _CITATION_RE.search(specs[0])
    if not m:
        return
    platform, template, table_id = m.group(1), m.group(2), m.group(3)
    doc = f"AUTOSAR_{platform}_TPS_{template}" if platform else f"AUTOSAR_TPS_{template}"
    row = _spec_base_rows().get((_corpus_of(doc, blk_lines, specs[0]), doc, table_id))
    if row is None:
        row = _spec_base_row_any_corpus(doc, table_id)
    if row is None:
        rep.info("SPEC-BASE", "Table %s of %s carries no readable Base row — base verified by 9b eye check" % (table_id, doc))
        return
    base_map = _model_base_map()
    if _is_value_carried(cls, base_map):
        return
    modeled = {n for n in row if n in base_map}
    if not modeled:
        rep.info("SPEC-BASE", "Base row %s names no modeled class — base verified by 9b eye check" % ", ".join(row))
        return
    spec_top = _most_derived(modeled, base_map)
    if spec_top is None:
        rep.warn("SPEC-BASE", "Base row %s has no unambiguous most-derived modeled class — verify by hand" % ", ".join(sorted(modeled)))
        return
    # Late-bound classes get their real base only at import time; judge them by
    # the effective chain, not the AST declaration.
    late = _late_binds().get(cls)
    effective_map = dict(base_map)
    if late:
        effective_map[cls] = late
    chain = {cls} | _ancestor_closure(cls, effective_map)
    reachable = chain & modeled
    if not reachable:
        rep.fail("SPEC-BASE", "%s derives none of the spec Base row's modeled classes %s — the inheritance chain (e.g. Referrable's SHORT-NAME) is silently absent" % (cls, ", ".join(sorted(modeled))))
        return
    model_top = _most_derived(reachable, effective_map)
    if model_top == spec_top:
        rep.ok("SPEC-BASE", "derives %s — the most-derived modeled class of the Base row" % model_top)
    elif model_top in _ancestor_closure(spec_top, base_map) | {spec_top}:
        rep.fail(
            "SPEC-BASE",
            "%s derives %s but the Base row's most-derived modeled class is %s — under-derived; %s's inherited members (SHORT-NAME, UUID, …) never serialize" % (cls, model_top, spec_top, spec_top),
        )
    else:
        rep.warn("SPEC-BASE", "%s derives %s, outside the Base row's modeled set %s — over-derivation or recorded deviation; verify by hand" % (cls, model_top, ", ".join(sorted(modeled))))


def _xsd_complex_type_group_refs(cls: str) -> Optional[List[str]]:
    """The ancestor-group chain the release schema's complexType declares for `cls`.

    AUTOSAR schemas spell the whole inheritance chain out in the type's
    `xsd:sequence` — `AR:AR-OBJECT`, then each ancestor group, closing with the
    class's own group. A `complexContent/xsd:extension` form is normalised to
    `[base, own]`. None when the type is absent or shaped otherwise (value-carried
    primitives use simpleContent) — the caller then hands the hierarchy to 9b.
    """
    return _complexType_group_refs(_resolved_xsd_release(), cls)


@_cached_arg("complexType_group_refs")
def _complexType_group_refs(release: Optional[str], cls: str) -> Optional[List[str]]:
    upper = _upper_group_name(cls)
    entry = _xsd_schema(release)["types"].get(upper)
    if entry is None:
        return None
    if "base" in entry:
        return [entry["base"], upper]
    return entry["refs"] or None


@_cached("tag_class_map")
def _tag_class_map() -> Dict[str, str]:
    """UPPER-SNAKE XSD group name → modeled class name."""
    return {_upper_group_name(name): name for name in _model_base_map()}


def check_xsd_base(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0001.2, schema side: the direct Python base is the class the release
    schema's complexType places one group in.

    SPEC-BASE reads the Base row from the cited markdown, so a citation that
    resolves to nothing (pre-split document name, unreadable Base row) silently
    downgrades it to INFO. BASE only asks the entry points to call *some* ancestor
    helper, and the model's own MRO always supplies one — a class that derives a
    base the schema never names therefore passes both, plus every round-trip,
    while its members sit one level away from where the schema puts them. The
    complexType is release-local and machine-readable, so it is the independent
    second opinion: compare the direct base with the group that precedes the
    class's own group in the type's sequence.
    """
    if enum:
        return
    refs = _xsd_complex_type_group_refs(cls)
    upper = _upper_group_name(cls)
    if not refs:
        rep.info("XSD-BASE", "no complexType sequence for %s in the release schema — hierarchy verified by 9b eye check" % upper)
        return
    if refs[-1] != upper:
        rep.info("XSD-BASE", "complexType %s does not close with its own group (%s) — hierarchy verified by 9b eye check" % (upper, refs[-1]))
        return
    if len(refs) < 2:
        rep.info("XSD-BASE", "complexType %s names no parent group — hierarchy verified by 9b eye check" % upper)
        return
    parent_tag = refs[-2]
    parent = _tag_class_map().get(parent_tag)
    base_map = _model_base_map()
    bases = _late_binds().get(cls) or base_map.get(cls) or []
    if not bases:
        return
    model_base = bases[0]
    if parent is None:
        rep.info("XSD-BASE", "parent group %s maps to no modeled class — hierarchy verified by 9b eye check" % parent_tag)
        return
    if model_base == parent:
        rep.ok("XSD-BASE", "derives %s — the parent group the complexType sequences before the class's own" % parent)
        return
    # Framework-layer bases: an intervening non-spec helper class that itself
    # derives the spec Base and holds the class's spec attributes keeps the
    # schema's parent group intact in the MRO (the R23-11 AUTOSAR sync's
    # confirmed AbstractAUTOSAR(ARObject) layout).
    if _model_base_map().get(model_base) == [parent]:
        rep.ok("XSD-BASE", "derives framework base %s → %s (→ %s) — the spec Base and its group are inherited intact" % (model_base, parent, parent_tag))
        return
    msg = "%s derives %s but the release schema sequences %s (→ %s) as the parent group — the model hierarchy contradicts the schema, so members sit one level away from where the class owns them" % (
        cls,
        model_base,
        parent_tag,
        parent,
    )
    if model_base not in base_map:
        rep.warn("XSD-BASE", msg + "; the modeled base is not a repo class — verify by hand")
    elif any(x.startswith(("# Spec verified:", "# XSD verified:")) for x in blk_lines):
        rep.fail("XSD-BASE", msg)
    else:
        rep.warn("XSD-BASE", msg + "; unmarked class, settle it at 9b before stamping")


def check_stamp(rep: Report, blk_lines: Sequence[str]) -> None:
    spec_ver = [x for x in blk_lines if x.startswith("# Spec verified:")]
    xsd_ver = [x for x in blk_lines if x.startswith("# XSD verified:")]
    fw_ver = [x for x in blk_lines if x.startswith(FRAMEWORK_MARKER)]
    markers = spec_ver + xsd_ver + fw_ver
    if len(markers) > 1:
        rep.fail("STAMP", "%d provenance markers in one block (%s) — exactly one is allowed" % (len(markers), "; ".join(markers)))
        # Stop here: with two markers the block's provenance is ambiguous, so it is
        # meaningless to go on and report the first one as a clean certification.
        return
    if fw_ver and not _framework_only_block(blk_lines):
        rep.fail("STAMP", "`%s` requires a `# Framework:` provenance line (Rule 0002)" % FRAMEWORK_MARKER)
        return
    if fw_ver:
        value = fw_ver[0][len(FRAMEWORK_MARKER) :].strip()
        if _RELEASE_COLUMN_RE.match(value):
            rep.fail("STAMP", "`%s` must not carry a release token (`%s`) — it certifies framework completeness, not spec provenance" % (FRAMEWORK_MARKER, value))
            return
    # Rule 0012.1 adjacency: the marker sits immediately after the (last) `# Spec:`
    # (or `# Framework:`) provenance line, before `# Columns:` and the rows. A wrapped
    # citation (`# Spec:` followed by a non-`key:` comment line) counts as part of the
    # citation, so the scan skips continuation lines — a continuation is anything that
    # is neither a `# Something:` key line nor a checklist row. Dual-corpus classes
    # (Rule 0019) list all their `# Spec:` lines first, so keying on the LAST one is correct.
    prov_idx = [i for i, x in enumerate(blk_lines) if x.startswith("# Spec:") or x.startswith(FRAMEWORK_LINE)]
    if markers and prov_idx:
        key_like = re.compile(r"^#\s*[A-Za-z][A-Za-z0-9 .\-]*:\s")  # `# Columns:`, the marker itself, ...
        row_like = re.compile(r"^#\s*\[[ x—]\]")
        j = prov_idx[-1] + 1
        while j < len(blk_lines) and not key_like.match(blk_lines[j]) and not row_like.match(blk_lines[j]):
            j += 1  # wrapped continuation of the citation itself
        if j >= len(blk_lines) or not (blk_lines[j].startswith("# Spec verified:") or blk_lines[j].startswith("# XSD verified:") or blk_lines[j].startswith(FRAMEWORK_MARKER)):
            rep.fail(
                "STAMP",
                "Rule 0012.1: the marker must sit immediately after the (last) `# Spec:`/`# Framework:` line — this marker is displaced (expected at block line %d, found at %d); move it up so the provenance reads Provenance → marker → Columns → rows"
                % (j + 1 if j < len(blk_lines) else len(blk_lines) + 1, blk_lines.index(markers[0]) + 1),
            )
            return
    ticks = [ROW_RE.match(x).group(1) for x in blk_lines if ROW_RE.match(x)]
    all_x = bool(ticks) and all(t == "x" for t in ticks)
    any_open = any(t != "x" for t in ticks)
    if markers and any_open:
        rep.fail("STAMP", "provenance marker present while %d checklist row(s) are not `[x]` — a marker certifies finished work" % sum(1 for t in ticks if t != "x"))
    elif markers and not all_x:
        rep.warn("STAMP", "marker present but the checklist has no `[x]` rows to certify")
    elif not markers and all_x:
        rep.info("STAMP", "checklist fully `[x]` with no marker — normal state before the 9b gate; stamp only after explicit user confirmation")
    elif not markers:
        rep.info("STAMP", "no marker, checklist incomplete — correct for an unsynced class")
    else:
        rep.ok("STAMP", "marker `%s` with all %d rows `[x]`" % (markers[0].lstrip("# ").strip(), len(ticks)))


def check_specline(rep: Report, cls: str, blk_lines: Sequence[str]) -> None:
    specs = [x for x in blk_lines if x.startswith("# Spec:")]
    if _framework_only_block(blk_lines):
        fw_lines = [x for x in blk_lines if x.startswith(FRAMEWORK_LINE)]
        if specs:
            rep.fail("SPECLINE", "framework helper class must have no `# Spec:` citation line (Rule 0002)")
        if len(fw_lines) != 1:
            rep.fail("SPECLINE", "framework helper class needs exactly one `# Framework:` provenance line (found %d)" % len(fw_lines))
            return
        if not _framework_only_eligible(cls):
            rep.fail("SPECLINE", "`%s` has its own spec table or XSD group — use `# Spec:` + `# Spec verified:` / `# XSD verified:`, not `# Framework:` (Rule 0002)" % cls)
            return
        rep.ok("SPECLINE", "framework helper — `# Framework:` provenance line with no own spec table or XSD group")
        return
    if any(x.startswith(FRAMEWORK_LINE) for x in blk_lines):
        rep.fail("SPECLINE", "`# Framework:` is only valid on a framework helper class with no own spec table or XSD group (Rule 0002)")
        return
    if not specs:
        rep.fail("SPECLINE", "no `# Spec:` citation line in the block")
        return
    if len(specs) > 1:
        rep.ok("SPECLINE", "multi-corpus `# Spec:` lines (%d citations) — one per distinct per-row release, newest first (Rule 0002 / 0019)" % len(specs))
        return
    line = specs[0]
    if re.search(r"^(R\d{2}-\d{2}|\d+\.\d+\.\d+)/", line):
        rep.warn(
            "SPECLINE",
            "`# Spec:` uses the Rule-0019 corpus prefix `%s` — only a combine-case class carries that; a single-corpus class cites the PDF name directly" % line[len("# Spec: ") :].split("/")[0],
        )
    if re.search(r"\s" + RELEASE_TOKEN + r"\s*$", line):
        rep.warn(
            "SPECLINE", "`# Spec:` ends with a bare `%s` suffix — a single-corpus class takes the release from the marker, not the citation" % re.search(r"(" + RELEASE_TOKEN + r")\s*$", line).group(1)
        )
    if re.search(r"\.pdf\s+" + RELEASE_TOKEN + r",", line):
        rep.ok("SPECLINE", "`# Spec:` uses the older-corpus fallback form (release after the PDF name)")
    elif not re.search(r"^(R\d|R4)", line.split(",")[-1].strip()):
        rep.ok("SPECLINE", "`# Spec:` is in canonical single-corpus form")
    else:
        rep.info("SPECLINE", "`# Spec:` takes an unusual form — confirm the citation by hand against Rule 0002 for this class")


def check_docs(rep: Report, node: ast.ClassDef, blk_lines: Sequence[str], enum: bool) -> None:
    """`__init__` must have no docstring (Rule 0012.2.4) — that is the only failure
    here.

    A `Tags:` / `Stereotypes:` tail is **expected**: the spec `Note` is copied
    verbatim including the tail, at every level (Rule 0012.2.5.3). It is reported
    as `INFO` so a reviewer can see it, never as something to strip.
    """
    tail = re.compile(r"\b(?:Tags|Stereotypes):")
    where: List[str] = []
    cls_doc = ast.get_docstring(node) or ""
    if tail.search(cls_doc):
        where.append("class")
    has_init_doc = False
    for fn in [n for n in node.body if isinstance(n, ast.FunctionDef)]:
        if fn.name == "__init__":
            if ast.get_docstring(fn) is not None:
                has_init_doc = True
            continue
        d = ast.get_docstring(fn) or ""
        if tail.search(d):
            where.append("`%s`" % fn.name)
    if has_init_doc:
        rep.fail("DOC", "`__init__` has a docstring — the class Note belongs in the class docstring only (Rule 0012.2.4)")
    if where:
        rep.info(
            "DOC", "`Tags:`/`Stereotypes:` tail kept verbatim in %d place(s) (%s) — expected per Rule 0012.2.5.3, nothing to fix" % (len(where), ", ".join(where[:4]) + ("…" if len(where) > 4 else ""))
        )
    else:
        rep.ok("DOC", "no `Tags:`/`Stereotypes:` tail present (fine — the tail is kept when the spec Note has one)")
    if not has_init_doc:
        rep.ok("DOC", "`__init__` has no docstring")


def _calls_in(source: str) -> Dict[str, Set[str]]:
    """Map function name -> set of attribute/method names it calls."""
    out: Dict[str, Set[str]] = {}
    tree = ast.parse(source)
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            calls: Set[str] = set()
            for c in ast.walk(n):
                if isinstance(c, ast.Call):
                    f = c.func
                    if isinstance(f, ast.Attribute):
                        calls.add(f.attr)
                    elif isinstance(f, ast.Name):
                        calls.add(f.id)
            out[n.name] = calls
    return out


def _call_graph_partial(path: Path) -> Optional[Dict[str, List[str]]]:
    try:
        calls = _calls_in(read(_REPO_ROOT / path))
    except (OSError, SyntaxError):
        return None
    return {name: sorted(called) for name, called in calls.items()}


@_cached("call_graph")
def _call_graph() -> Dict[str, Dict[str, List[str]]]:
    """`_calls_in` of every reader/writer module, keyed by repo-relative posix path.

    `collect_calls` and `known_helper_names` each AST-parsed the 20k-line
    parser and writer per process. A module that does not parse is left out, so
    a lookup on it still parses on the fly and raises exactly as before."""
    paths = [path for path in (PARSER, ABSTRACT_PARSER, WRITER, BASE_WRITER_R4X, BASE_WRITER_LEGACY, ABSTRACT_WRITER) if (_REPO_ROOT / path).is_file()]
    return _file_index("source", "call_graph", paths, _call_graph_partial, lambda parts: {rel: payload for rel, payload in parts if payload})


def collect_calls(path: Path) -> Dict[str, Set[str]]:
    """Map function name -> set of attribute/method names it calls.

    Served from the persisted call graph for the reader/writer modules; any
    other path is parsed on the fly.
    """
    indexed = _call_graph().get(Path(path).as_posix())
    if indexed is not None:
        return {name: set(called) for name, called in indexed.items()}
    if not path.exists():
        return {}
    return _calls_in(read(path))


def _model_base_map_partial(path: Path) -> Dict[str, List[str]]:
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return {}
    out: Dict[str, List[str]] = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.ClassDef):
            out.setdefault(n.name, base_names(n))
    return out


@_cached("model_base_map")
def _model_base_map() -> Dict[str, List[str]]:
    """Class -> direct base names, folded per file (first definition wins)."""
    return _file_index("source", "model_base_map", _relative_rglob(MODELS_DIR), _model_base_map_partial, _first_map)


def known_helper_names(*paths: Path) -> Set[str]:
    """Every reader/writer helper name reachable from these modules, including
    the ones inherited from the abstract base classes."""
    names: Set[str] = set()
    for p in paths:
        indexed = _call_graph().get(Path(p).as_posix())
        if indexed is not None:
            names.update(indexed)
            continue
        if not p.exists():
            continue
        try:
            tree = ast.parse(read(p))
        except SyntaxError:
            continue
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                names.add(n.name)
    return names


def _state_bases(cls: str, base_map: Dict[str, List[str]], known: Set[str]) -> List[str]:
    """Ancestors of `cls` that own a `read<Name>` helper — i.e. the levels that
    carry inherited state (S/T, UUID, SHORT-NAME-FRAGMENTS). Mixins and abstract
    placeholders (`ABC`, `VariationPointCapable`, `PackageableElement`, …) have
    no such helper and are correctly ignored."""
    out: List[str] = []
    seen: Set[str] = {cls}
    frontier = list(base_map.get(cls, []))
    while frontier:
        b = frontier.pop(0)
        if b in seen:
            continue
        seen.add(b)
        if ("read" + b) in known:
            out.append(b)
        frontier.extend(base_map.get(b, []))
    return out


def _camel_segments(name: str) -> List[str]:
    return [p for p in re.findall(r"[A-Z][a-z0-9]*|[a-z0-9]+", name) if len(p) > 2]


def _entry_points(mc: Dict[str, Set[str]], primaries: Sequence[str], hooks: Sequence[str], cls: str) -> List[str]:
    """The function that owns reading/writing this class.

    A class is reached either through a dedicated helper or inline from its
    aggregator, and the repo's naming is not uniform: the writer helper may be
    `writeXxx` *or* `setXxx` (`setDoIpEntity`), the reader helper `readXxx` *or*
    `getXxx` (`getTpPort`). A dedicated helper is preferred; otherwise fall back
    to functions that construct/reach the class, then to aggregator functions
    whose name mentions it (`writeEthernetPhysicalChannelVlan` for `VlanConfig`,
    emitted through the parent's `getVlan`).
    """
    for prim in primaries:
        if prim in mc:
            return [prim]
    hits = {fn for fn, calls in mc.items() if any(h in calls for h in hooks)}
    if hits:
        return sorted(hits)
    segments = _camel_segments(cls)
    # the leading token is the class's distinguishing name ("Vlan" in
    # VlanConfig); later tokens like "Config" are too generic to match on
    lead = segments[0] if segments else cls
    named = sorted(fn for fn in mc if fn not in primaries and lead in fn)
    return named


# How far a reader/writer may delegate before we stop crediting it with the
# inherited level. Measured against the tree: reachability saturates at 3 hops —
# depth 5 and unbounded find nothing extra — so a deeper walk would only make the
# check more permissive without surfacing another real gap.
_REACH_DEPTH = 3
# Member dispatch nests deeper than base-helper delegation ("Dispatch nests — a
# subtype that itself aggregates is its own dispatcher", Rule 0001.7): the System
# chapter path alone is 4 hops (readSystem → readSystemDocumentations →
# readSystemDocumentation → readSwComponentDocumentationElement → createChapter).
# Member targets are member-name-specific (unlike the generic readARObject), so a
# deeper walk stays safe here.
_MEMBER_REACH_DEPTH = 6


@_cached_arg("reaches")
def _reaches(side: str, fn: str, targets: frozenset, depth: int = _REACH_DEPTH) -> bool:
    """Does `fn` call one of `targets`, directly or via <= `depth` helpers?

    Delegation is normal in this codebase (a reader for a concrete class often
    calls a helper for a base class, which is what calls readIdentifiable), so a
    purely single-hop check reports inherited state as dropped when it is in fact
    preserved — the false positive that made 93 classes look defective.
    """
    if fn in targets:
        return True
    graph = collect_calls(PARSER) if side == "parser" else _writer_calls()
    seen = {fn}
    frontier = [(fn, 0)]
    while frontier:
        cur, d = frontier.pop()
        if d >= depth:
            continue
        for nxt in graph.get(cur, ()):
            if nxt in targets:
                return True
            if nxt not in seen:
                seen.add(nxt)
                frontier.append((nxt, d + 1))
    return False


def _reaches_any(side: str, entry_points: Sequence[str], targets: Set[str], depth: int = _REACH_DEPTH) -> Optional[str]:
    """The first entry point that reaches one of `targets`, directly or transitively."""
    frozen = frozenset(targets)
    for fn in entry_points:
        if _reaches(side, fn, frozen, depth):
            return fn
    return None


def check_base(rep: Report, cls: str, node: ast.ClassDef, enum: bool) -> None:
    if enum:
        rep.ok("BASE", "enum — serialized as an attribute value, no reader/writer pair of its own")
        return
    base_map = _model_base_map()
    pcalls = collect_calls(PARSER)
    wcalls = _writer_calls()
    if not pcalls or not wcalls:
        rep.warn("BASE", "parser/writer source not found — skipped")
        return
    known = known_helper_names(PARSER, ABSTRACT_PARSER)
    bases = _state_bases(cls, base_map, known)
    if not bases:
        rep.info("BASE", "no ancestor owns a `read<Name>` helper — no inherited level to call")
        return
    want_r = {"read" + b for b in bases}
    want_w = {"write" + b for b in bases}
    content_r = "read" + cls + "Content"
    content_w = "write" + cls + "Content"
    direct_r = want_r | ({content_r} if want_r & pcalls.get(content_r, set()) else set())
    direct_w = want_w | ({content_w} if want_w & wcalls.get(content_w, set()) else set())
    if "ARType" in bases:
        # ARLiteral-family primitives carry no XML element of their own; their
        # value (and the T timestamp) is read/written through the typed leaf
        # helper getChildElementOptional<Cls> / setChildElementOptional<Cls>,
        # which calls readARType / writeARType on the instance itself. Such a
        # class has no read<Cls> / write<Cls> entry point of its own, and its
        # leading class-name token is generic (e.g. "Category" in
        # "CategoryString"), so the entry-point trace below matches unrelated
        # functions and reports a false failure (NameToken, Integer, Boolean,
        # Float, RefType all fail the same way). Mirror the AREnum exemption:
        # pass when the typed leaf pair exists, warn (never fail) otherwise so
        # an attribute/text-carried primitive is not blocked — Rule 0013.2.
        known_w = known_helper_names(WRITER, BASE_WRITER_R4X, ABSTRACT_WRITER)
        r_name = "getChildElementOptional" + cls
        w_name = "setChildElementOptional" + cls
        if r_name in known or w_name in known_w:
            rep.ok("BASE", "ARLiteral leaf pair %s/%s present — value serialized via the typed leaf helper (T preserved by readARType/writeARType)" % (r_name, w_name))
        else:
            rep.warn("BASE", "ARLiteral %s has no dedicated %s/%s leaf pair — verify it is attribute/text-carried or add the pair (Rule 0013.2)" % (cls, r_name, w_name))
        return

    # Entry-point confidence matters as much as reachability. A helper literally
    # named read<Cls>/write<Cls>/get<Cls>/set<Cls> is this class's own reader, so a
    # miss there is a real defect. Anything found by matching the class-name token
    # is a guess — the token is generic ("Access" in "AccessCount" matches
    # readAccessCountSets, a different class), so a miss proves nothing and must
    # not block. Guessed-but-unconfirmed is reported as a warning instead.
    confirmed_r = [f for f in ("read" + cls, "get" + cls) if f in pcalls]
    confirmed_w = [f for f in ("write" + cls, "set" + cls) if f in wcalls]
    r_pts = _entry_points(pcalls, ("read" + cls, "get" + cls), (cls, "create" + cls, "get" + cls), cls)
    w_pts = _entry_points(wcalls, ("write" + cls, "set" + cls), ("get" + cls, "set" + cls, "create" + cls), cls)

    hit = _reaches_any("parser", confirmed_r or r_pts, want_r)
    if hit:
        if direct_r & pcalls[hit]:
            rep.ok("BASE", "reader entry point %s directly calls %s" % (hit, ", ".join(sorted(want_r))))
        else:
            # Say what was actually verified. This walk proves the call exists in the
            # subtree; it does NOT prove the call receives *this* instance, so a base
            # helper applied to some other object would also satisfy it. `TimeSynchronization`
            # is the known case: the tree reaches readARObject, yet S/T do not survive the
            # round-trip. Treat an indirect pass as a prompt to hand-verify, not a proof.
            rep.warn(
                "BASE",
                "reader entry point %s reaches %s within %d calls, but indirectly — confirm the base helper is applied to THIS instance (an indirect hit can target another object, which silently drops S/T)"
                % (hit, "/".join(sorted(want_r)), _REACH_DEPTH),
            )
    elif confirmed_r:
        rep.fail(
            "BASE",
            "no reader entry point calls a base reader helper (expected one of {%s}; entry points tried: %s) — inherited `S`/`T`, UUID and SHORT-NAME-FRAGMENTS are silently dropped on round-trip"
            % (", ".join(sorted(want_r)), ", ".join(confirmed_r[:4])),
        )
    elif r_pts:
        rep.warn(
            "BASE",
            "%s has no reader of its own; the name-matched candidate(s) %s do not reach {%s} — confirm by hand that the aggregator reading it calls a base helper (Rule 0025)"
            % (cls, ", ".join(r_pts[:3]), "/".join(sorted(want_r))),
        )
    else:
        rep.warn("BASE", "no reader entry point found for %s — verify the aggregator that builds it calls %s" % (cls, "/".join(sorted(want_r))))

    hit = _reaches_any("writer", confirmed_w or w_pts, want_w)
    if hit:
        if direct_w & wcalls[hit]:
            rep.ok("BASE", "writer entry point %s directly calls %s" % (hit, ", ".join(sorted(want_w))))
        else:
            rep.warn("BASE", "writer entry point %s reaches %s within %d calls, but indirectly — confirm the base helper is applied to THIS instance" % (hit, "/".join(sorted(want_w)), _REACH_DEPTH))
    elif confirmed_w:
        rep.fail(
            "BASE",
            "no writer entry point calls a base writer helper (expected one of {%s}; entry points tried: %s) — reader/writer asymmetry drops inherited state on round-trip"
            % (", ".join(sorted(want_w)), ", ".join(confirmed_w[:4])),
        )
    elif w_pts:
        rep.warn(
            "BASE",
            "%s has no writer of its own; the name-matched candidate(s) %s do not reach {%s} — confirm by hand that the aggregator emitting it calls a base helper (Rule 0025)"
            % (cls, ", ".join(w_pts[:3]), "/".join(sorted(want_w))),
        )
    else:
        rep.warn("BASE", "no writer entry point found for %s — verify the aggregator that emits it calls %s" % (cls, "/".join(sorted(want_w))))


# --------------------------------------------------------------------------- #
# MEMBER — Rule 0001.7: the aggregator must dispatch to every member class
# --------------------------------------------------------------------------- #

_TYPING_CONTAINERS = {"Optional", "List", "Dict", "Set", "Tuple", "Union", "Callable", "Type", "Sequence", "Iterable", "Final", "ClassVar"}
# Value-carried roots: a class whose base chain reaches one of these is serialized
# as element text or an attribute value (Rule 0013.2) and has no member helper to
# dispatch to — refs (`RefType`), enums, literals, primitives. `RefType` breaks the
# chain rule (it derives from `ARObject`, not the literal family) but is carried as
# an element's text + DEST attribute via getChildElementOptionalRefType; TRefType/
# IRefType inherit from it and are covered transitively.
_VALUE_CARRIED_ROOTS = {"ARLiteral", "AREnum", "ARType", "RefType"}

# Capability aliases: a mixin-sourced member may be dispatched through the
# capability helper instead of the member's own — `readVariationPointCapable`
# reads the VARIATION-POINT element and calls setVariationPoint internally, so
# reaching it is as good as reaching readVariationPoint (Rule 0025 naming).
_MEMBER_ALIASES = {("parser", "VariationPoint"): ("readVariationPointCapable",), ("writer", "VariationPoint"): ("writeVariationPointCapable",)}


def _resolved_xsd_release(release: Optional[str] = None) -> Optional[str]:
    """The release whose schema the XSD checks read: the class's synced release,
    else the base release, else the newest release that ships a schema.

    The XSD helpers memoize on this value. Keying them on the class name alone
    (or on `_xsd_text()`'s `None` default) made every class after the first in
    one process read the first class's schema."""
    for candidate in [release or _active_release(), BASE_RELEASE] + list(_release_order()):
        if _xsd_path(candidate) is not None:
            return candidate
    return None


def _xsd_text(release: Optional[str] = None) -> str:
    """The release XSD used for the mechanical checks — the class's synced release,
    falling back to the base release (and to the newest XSD that exists)."""
    return _xsd_text_for(_resolved_xsd_release(release))


@_cached_arg("xsd_text")
def _xsd_text_for(release: Optional[str]) -> str:
    if release is None:
        return ""
    path = _xsd_path(release)
    return read(_REPO_ROOT / path) if path is not None and (_REPO_ROOT / path).exists() else ""


_XSD_GROUP_OVERRIDES = {"Ipv4Rule": "IPV-4-RULE", "Ipv6Rule": "IPV-6-RULE"}


@_cached_arg("upper_group_name")
def _upper_group_name(cls: str) -> str:
    """UPPER-SNAKE XSD group name for a class name (`DiagnosticJ1939Spn` → `DIAGNOSTIC-J-1939-SPN`)."""
    if cls in _XSD_GROUP_OVERRIDES:
        return _XSD_GROUP_OVERRIDES[cls]
    name = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "-", cls)
    name = re.sub(r"(?<=[A-Z])(?=[0-9])", "-", name)
    return name.upper()


def _xsd_group_declares(cls: str, element: str) -> str:
    """Does the class's UPPER_SNAKE element group in the release XSD declare `element`?

    Returns "declares" | "lacks" | "unmapped". The mixin capability is applied
    repo-wide in the model, but the XSD decides per class whether it is active
    (Rule 0015: the schema is the serialization source of truth) — so a missing
    dispatch only fails when the schema actually allows the element.
    """
    return _group_declares(_resolved_xsd_release(), cls, element)


@_cached_arg("group_declares")
def _group_declares(release: Optional[str], cls: str, element: str) -> str:
    text = _xsd_text_for(release)
    if not text:
        return "unmapped"
    upper = _upper_group_name(cls)
    m = re.search(r'<xsd:group name="%s">' % re.escape(upper), text)
    if not m:
        return "unmapped"
    end = text.find("</xsd:group>", m.end())
    return "declares" if element in text[m.end() : end] else "lacks"


def _writer_leaf_release_key(path: Path) -> Tuple[int, int, int]:
    match = re.match(r"arxml_writer_r(\d+(?:_\d+)*)", path.stem)
    return _release_sort_key(match.group(1).replace("_", ".")) if match else (0, 0, 0)


@_cached_arg("writer_source_paths")
def _writer_source_paths() -> Tuple[Path, ...]:
    """Writer files across the whole ladder, shared bases plus every release leaf."""
    paths = [WRITER, BASE_WRITER_R4X, BASE_WRITER_LEGACY]
    paths += sorted(Path("src/armodel/writer/legacy").glob("arxml_writer_*.py"), key=_writer_leaf_release_key)
    paths += sorted(Path("src/armodel/writer/r4x").glob("arxml_writer_*.py"), key=_writer_leaf_release_key)
    return tuple(p for p in paths if p.is_file())


@_cached_arg("writer_calls")
def _writer_calls() -> Dict[str, Set[str]]:
    """Union of function-call graphs across the writer ladder (release leaves included)."""
    out: Dict[str, Set[str]] = {}
    for path in _writer_source_paths():
        for name, calls in collect_calls(path).items():
            out.setdefault(name, set()).update(calls)
    return out


@_cached_arg("writer_method_bodies")
def _writer_method_bodies(name: str) -> Tuple[Tuple[str, ...], ...]:
    """All definitions of `name` along the writer ladder, shared bases first."""
    out: List[Tuple[str, ...]] = []
    for path in _writer_source_paths():
        body = _file_method_body(path, name)
        if body:
            out.append(tuple(body))
    return tuple(out)


_ANY_DEF_RE = re.compile(r"\s*def ")
_NAMED_DEF_RE = re.compile(r"\s*def (\w+)\(")


@_cached_arg("def_pattern")
def _def_pattern(name: str) -> "re.Pattern":
    return re.compile(r"\s*def %s\(" % re.escape(name))


def _method_body_in(lines: Sequence[str], name: str) -> List[str]:
    pattern = _def_pattern(name)
    for i, line in enumerate(lines):
        if pattern.match(line):
            indent = len(line) - len(line.lstrip())
            j = i + 1
            while j < len(lines):
                nxt = lines[j]
                if nxt.strip() and _ANY_DEF_RE.match(nxt) and len(nxt) - len(nxt.lstrip()) <= indent:
                    break
                j += 1
            return list(lines[i:j])
    return []


def _method_spans_in(lines: Sequence[str]) -> Dict[str, Tuple[int, int]]:
    """`def` name -> the (start, end) line window `_method_body_in` returns for it.

    The first definition of a name wins and nested defs get their own window,
    exactly as a linear search finds them."""
    spans: Dict[str, Tuple[int, int]] = {}
    for i, line in enumerate(lines):
        match = _NAMED_DEF_RE.match(line)
        if not match:
            continue
        indent = len(line) - len(line.lstrip())
        j = i + 1
        while j < len(lines):
            nxt = lines[j]
            if nxt.strip() and _ANY_DEF_RE.match(nxt) and len(nxt) - len(nxt.lstrip()) <= indent:
                break
            j += 1
        spans.setdefault(match.group(1), (i, j))
    return spans


def _method_spans_partial(path: Path) -> Dict[str, List[int]]:
    return {name: [start, end] for name, (start, end) in _method_spans_in(read(_REPO_ROOT / path).splitlines()).items()}


@_cached("method_spans")
def _method_spans() -> Dict[str, Dict[str, List[int]]]:
    """`def` line spans of every reader/writer module, keyed by repo-relative posix path.

    `_release_method_body` used to scan the module lines for every (release,
    method) pair — the regex re-escaped per line — the largest single cost of
    an audit."""
    return _file_index("source", "method_spans", _relative_rglob(Path("src/armodel/writer")) + _relative_rglob(Path("src/armodel/parser")), _method_spans_partial, dict)


@_cached_arg("file_lines")
def _file_lines(path: Path) -> Tuple[str, ...]:
    return tuple(read(_REPO_ROOT / path).splitlines())


def _file_method_body(path: Path, name: str) -> List[str]:
    """`_method_body_in` for a module on disk, answered from the persisted span index."""
    span = _method_spans().get(Path(path).as_posix(), {}).get(name)
    return list(_file_lines(path)[span[0] : span[1]]) if span else []


def _writer_method_body(name: str) -> List[str]:
    bodies = _writer_method_bodies(name)
    for body in bodies:
        if not _is_writer_suppression(body):
            return list(body)
    return list(bodies[0]) if bodies else []


def _xsd_group_sequence(cls: str, include_removed: bool = False) -> List[str]:
    groups = _xsd_schema(_resolved_xsd_release()).get("groups") or {}
    entry = groups.get(_upper_group_name(cls))
    if not isinstance(entry, dict):
        return []
    order = entry.get("order")
    if order is None:
        order = list(entry.get("active") or []) + [item[0] for item in (entry.get("removed") or [])] + [item[0] for item in (entry.get("obsolete") or [])]
    if include_removed:
        return list(order)
    skip = {item[0] for item in (entry.get("removed") or [])} | {item[0] for item in (entry.get("obsolete") or [])}
    return [tag for tag in order if tag not in skip]


def _parser_method_body(name: str) -> List[str]:
    return _file_method_body(PARSER, name) or _file_method_body(ABSTRACT_PARSER, name)


_READ_CALL_RE = re.compile(r"self\.(\w+)\(([^()]*)\)")
_ELEMENT_FIND_RE = re.compile(r'\.(?:findall|find)\(\s*"([^"]+)"')
_TAG_NAME_RE = re.compile(r"^[A-Z][A-Z0-9-]*$")
_SIDE_PREFIXES = {"parser": ("read", "get"), "writer": ("write", "set")}
_WRITER_TAG_RE = re.compile(r'(?:ET\.SubElement\(\s*\w+\s*,\s*|self\.\w+\(\s*\w+\s*,\s*)"([A-Z][A-Z0-9-]*)"')
_DYNAMIC_WRITE_TAG_RE = re.compile(r"ET\.SubElement\(\s*\w+\s*,\s*[a-z_]\w*\s*[,)]|self\.\w+\(\s*\w+\s*,\s*[a-z_]\w*\s*,")
_DYNAMIC_READ_TAG_RE = re.compile(r"self\.(?:getChild\w*|find\w*)\(\s*[^,()]+,\s*[a-z_]\w*\s*\)")
_PLURAL_WRITER_CALL_RE = re.compile(r'self\.(?:setChildElementOptionalRefTypeList|setAnyInstanceRefList)\([^,]+,\s*"([A-Z][A-Z0-9-]*)"')
_PLURAL_READER_CALL_RE = re.compile(r'self\.(?:getChildElementOptionalRefTypeList|getAnyInstanceRefList)\([^,]+,\s*"([A-Z][A-Z0-9-]*)"')


def _first_tag_segment(literal: str) -> Optional[str]:
    """Top-level XML element name of a reader path (`./xmlns:SPN-REFS/SPN-REF` → `SPN-REFS`)."""
    for raw in literal.split("/"):
        segment = raw.strip()
        if not segment or segment == ".":
            continue
        if segment.startswith("xmlns:"):
            segment = segment[len("xmlns:") :]
        return segment if _TAG_NAME_RE.match(segment) else None
    return None


def _side_body(side: str, name: str) -> List[str]:
    return _parser_method_body(name) if side == "parser" else _writer_method_body(name)


def _walk_side(
    side: str,
    method: str,
    depth: int = 0,
    seen: Optional[Set[str]] = None,
    body_override: Optional[List[str]] = None,
) -> List[List[str]]:
    """Bodies of `method` plus every same-side helper it calls, to depth 3."""
    if seen is None:
        seen = set()
    if method in seen or depth > 3:
        return []
    seen.add(method)
    body = body_override if body_override is not None else _side_body(side, method)
    if not body:
        return []
    out = [body]
    prefixes = _SIDE_PREFIXES[side]
    helpers = {name for line in body if not line.lstrip().startswith("#") for name in re.findall(r"self\.(\w+)\(", line) if name.startswith(prefixes)}
    for helper in sorted(helpers):
        if helper != method:
            out.extend(_walk_side(side, helper, depth + 1, seen))
    return out


def _xsd_member_trace(side: str, entry: str) -> Tuple[Set[str], bool]:
    """(schema tag names reached from `entry`, a dynamic tag construction was seen).

    Wider than `_emitted_tags`: shared helpers (`writeIdentifiable`,
    `readIdentifiable`, capability helpers) are followed too, and writer tags are
    collected regardless of the parent element — this answers "does the element
    exist anywhere in the pair", not "is it ordered correctly" (that is
    WRITE-ORDER).
    """
    tags: Set[str] = set()
    dynamic = False
    if side == "writer":
        real_bodies = [list(b) for b in _writer_method_bodies(entry) if not _is_writer_suppression(b)]
        starts = real_bodies or [_writer_method_body(entry)]
        bodies: List[List[str]] = []
        for start in starts:
            bodies.extend(_walk_side("writer", entry, body_override=start))
    else:
        bodies = _walk_side(side, entry)
    for body in bodies:
        text = "\n".join(line for line in body if not line.lstrip().startswith("#"))
        if side == "writer":
            tags.update(_WRITER_TAG_RE.findall(text))
            tags.update(key + "S" for key in _PLURAL_WRITER_CALL_RE.findall(text))
            dynamic = dynamic or bool(_DYNAMIC_WRITE_TAG_RE.search(text))
            continue
        tags.update(key + "S" for key in _PLURAL_READER_CALL_RE.findall(text))
        for call in _READ_CALL_RE.finditer(text):
            for literal in re.findall(r'"([^"]*)"', call.group(2)):
                segment = _first_tag_segment(literal)
                if segment:
                    tags.add(segment)
        for literal in _ELEMENT_FIND_RE.findall(text):
            segment = _first_tag_segment(literal)
            if segment:
                tags.add(segment)
        dynamic = dynamic or bool(_DYNAMIC_READ_TAG_RE.search(text))
    return tags, dynamic


def _class_element_var(body: List[str]) -> Optional[str]:
    """Variable holding the class element created by the writer entry method."""
    for line in body:
        if line.lstrip().startswith("#") or "ET.SubElement(" not in line:
            continue
        m = re.search(r"(\w+)\s*=\s*ET\.SubElement\(", line)
        return m.group(1) if m else None
    return None


_SHARED_WRITER_HELPERS = frozenset(
    {"writeARObject", "writeIdentifiable", "writeReferrable", "writeMultilanguageReferrable", "writeMultiLanguageReferrable", "writeARElement", "writeVariationPointCapable", "writePaginateable"}
)


def _child_object_tags(body: Sequence[str], container: Optional[str], lookup: Callable[[str], List[str]]) -> List[str]:
    """Literal class tags emitted by whole-object ``self.write<Other>(container, obj)`` calls."""
    out: List[str] = []
    for line in body:
        m = re.search(r"self\.(\w+)\(\s*(\w+)\s*,", line)
        if not m or m.group(1) in _SHARED_WRITER_HELPERS or (container is not None and m.group(2) != container):
            continue
        helper = lookup(m.group(1))
        if not helper:
            continue
        sig = re.match(r"\s*def \w+\(\s*self\s*,\s*(\w+)", helper[0])
        if sig is None:
            continue
        tag = re.search(r'ET\.SubElement\(\s*%s\s*,\s*"([A-Z][A-Z0-9-]*)"' % re.escape(sig.group(1)), "\n".join(helper))
        if tag:
            out.append(tag.group(1))
    return out


def _emitted_tags(
    method: str,
    cls: str,
    depth: int = 0,
    seen: Optional[Set[str]] = None,
    container: Optional[str] = None,
    lookup: Optional[Callable[[str], List[str]]] = None,
    include_children: bool = False,
    force_unscoped: bool = False,
) -> List[str]:
    """Literal XML tag names emitted directly on the class element, in source order.

    Tags emitted inside nested wrappers (a parent variable other than the class
    element), commented-out calls, and the class-element creation line itself are
    not part of the group sequence and are skipped.
    """
    if seen is None:
        seen = set()
    if method in seen or depth > 2:
        return []
    seen.add(method)
    body = (lookup or _writer_method_body)(method)
    if not body:
        return []
    if container is None and not force_unscoped:
        if depth == 0:
            container = _class_element_var(body)
        else:
            m = re.match(r"\s*def \w+\(\s*self\s*,\s*(\w+)", body[0])
            container = m.group(1) if m else None
    out: List[str] = []
    creation_index = -1
    direct_hit = False
    if depth == 0:
        creation_index = next(
            (i for i, line in enumerate(body) if (m := re.match(r"\s*(\w+)\s*=\s*ET\.SubElement\(", line)) and (container is None or m.group(1) == container)),
            -1,
        )
    for i, line in enumerate(body):
        if i == creation_index or line.lstrip().startswith("#"):
            continue
        m = re.search(r'ET\.SubElement\(\s*(\w+)\s*,\s*"([A-Z][A-Z0-9-]*)"', line)
        if m:
            if container is None or m.group(1) == container:
                out.append(m.group(2))
                if container is not None:
                    direct_hit = True
            continue
        m = re.search(r'self\.(\w+)\(\s*(\w+)\s*,\s*"([A-Z][A-Z0-9-]*)"', line)
        if m:
            if container is None or m.group(2) == container:
                out.append(m.group(3))
                if container is not None:
                    direct_hit = True
            continue
        m = re.search(r"self\.(\w+)\(\s*(\w+)", line)
        if m and (m.group(1).startswith("write" + cls) or m.group(1).startswith("set" + cls)):
            if container is None or m.group(2) == container:
                out.extend(_emitted_tags(m.group(1), cls, depth + 1, seen, container, lookup, include_children))
    if include_children:
        out.extend(_child_object_tags(body, container, lookup or _writer_method_body))
    if depth == 0 and len(out) < 2 and container is not None and not direct_hit:
        # A caller-created class element with a nested ET.SubElement assignment
        # can make _class_element_var pick the child's variable; retry unscoped.
        return _emitted_tags(method, cls, depth, set(), None, lookup, include_children, force_unscoped=True)
    return out


class _MethodShape(NamedTuple):
    path: str
    line: int
    params: Tuple[str, ...]
    tags: Tuple[str, ...]
    annotations: Tuple[str, ...] = ()


def _annotation_text(node: Optional[ast.AST]) -> str:
    if node is None:
        return ""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


def _is_tag_key(param: str, annotation: str) -> bool:
    """A `key` is the XML tag argument only when it is not a model instance."""
    return param == "key" and annotation in ("", "str", "Optional[str]")


def _tag_to_class(tag: str) -> str:
    """`ADMIN-DATA` -> `AdminData`, for the class-named-child test of Rule 0033."""
    return "".join(part.capitalize() for part in tag.split("-"))


def _method_shapes_partial(path: Path) -> Dict[str, List[list]]:
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return {}
    out: Dict[str, List[list]] = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef):
            continue
        params = tuple(a.arg for a in node.args.args[1:])
        annotations = tuple(_annotation_text(a.annotation) for a in node.args.args[1:])
        tags: List[str] = []
        for sub in ast.walk(node):
            if (
                isinstance(sub, ast.Call)
                and isinstance(sub.func, ast.Attribute)
                and sub.func.attr == "SubElement"
                and len(sub.args) >= 2
                and isinstance(sub.args[1], ast.Constant)
                and isinstance(sub.args[1].value, str)
            ):
                tags.append(sub.args[1].value)
        out.setdefault(node.name, []).append([str(path), node.lineno, list(params), tags, list(annotations)])
    return out


def _method_shapes_flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, Tuple[_MethodShape, ...]]:
    index: Dict[str, List[list]] = {}
    for _, payload in parts:
        for name, shapes in payload.items():
            index.setdefault(name, []).extend(shapes)
    return {name: tuple(_MethodShape(str(s[0]), int(s[1]), tuple(s[2]), tuple(s[3]), tuple(s[4])) for s in shapes) for name, shapes in index.items()}


@_cached("method_shapes")
def _method_shapes() -> Dict[str, Tuple[_MethodShape, ...]]:
    """Prefix/parameter-shape index of every parser and writer method, by name."""
    paths: List[Path] = [PARSER, ABSTRACT_PARSER, WRITER, BASE_WRITER_R4X, ABSTRACT_WRITER]
    paths += list(VERSION_PARSERS.values()) + list(VERSION_WRITERS.values())
    legacy = Path("src/armodel/writer/legacy")
    paths.append(legacy / "base_arxml_writer_legacy.py")
    paths += sorted(p for p in legacy.glob("arxml_writer_r*.py") if p.is_file())
    paths = [path for path in paths if (_REPO_ROOT / path).is_file()]
    return _file_index("source", "method_shapes", paths, _method_shapes_partial, _method_shapes_flatten)


def check_prefix(rep: Report, cls: str, enum: bool, shapes: Optional[Dict[str, Tuple[_MethodShape, ...]]] = None) -> None:
    """Rule 0033: a reader/writer entry point's prefix must match its shape.

    `set<Cls>` is a keyed child helper, so a `set<Cls>` with no `key` that writes
    a class-named child is a class writer and must be `write<Cls>` — the error
    the 29 renames in f8b188792 fixed. The three mirror cases are checked too.
    """
    if enum:
        rep.ok("PREFIX", "enum — serialized as an attribute value, no reader/writer helper")
        return
    index = _method_shapes() if shapes is None else shapes
    before = len(rep.rows)
    for side, prefixes in (("writer", ("set", "write")), ("parser", ("get", "read"))):
        for prefix in prefixes:
            name = prefix + cls
            for shape in index.get(name, ()):
                where = "%s:%d" % (shape.path, shape.line)
                annotations = list(shape.annotations) + [""] * (len(shape.params) - len(shape.annotations))
                has_key = any(_is_tag_key(param, ann) for param, ann in zip(shape.params, annotations))
                if side == "writer" and prefix == "set" and not has_key and shape.tags and _tag_to_class(shape.tags[0]) == cls:
                    rep.fail("PREFIX", "%s (%s) writes a class-named child without a key — rename to write%s (Rule 0033; f8b188792)" % (name, where, cls))
                elif side == "writer" and prefix == "write" and has_key:
                    rep.fail("PREFIX", "%s (%s) takes a key — rename to set%s (Rule 0033)" % (name, where, cls))
                elif side == "parser" and prefix == "read" and has_key:
                    rep.fail("PREFIX", "%s (%s) takes a key — rename to get%s (Rule 0033)" % (name, where, cls))
                elif side == "parser" and prefix == "get" and not has_key:
                    second = shape.params[1] if len(shape.params) > 1 else ""
                    second_ann = annotations[1] if len(annotations) > 1 else ""
                    tag_dispatch = second in ("key", "tag", "tag_name") or second_ann == "str"
                    if len(shape.params) == 2 and not tag_dispatch:
                        rep.fail("PREFIX", "%s (%s) fills a passed instance without a key — rename to read%s (Rule 0033)" % (name, where, cls))
                    elif not tag_dispatch:
                        rep.fail(
                            "PREFIX",
                            "%s (%s) is a self-contained reader without a key — rename to read%s(element, obj) and construct the instance in the caller (Rule 0033)" % (name, where, cls),
                        )
    if len(rep.rows) == before:
        present = [prefix + cls for prefix in ("write", "set", "read", "get") if prefix + cls in index]
        rep.ok("PREFIX", "reader/writer entry points match their prefix/shape: %s" % (", ".join(present) if present else "no named entry point — class is emitted/read inline by its aggregator"))


def _shape_where(shapes: Sequence[_MethodShape]) -> str:
    return ", ".join("%s:%d" % (shape.path, shape.line) for shape in shapes)


def _is_tag_dispatcher(shape: _MethodShape) -> bool:
    """A tag dispatcher (`get<Cls>(element, tag_name)`) selects a concrete subclass by XML tag, not by child key."""
    if len(shape.params) < 2:
        return False
    second = shape.params[1]
    second_ann = shape.annotations[1] if len(shape.annotations) > 1 else ""
    return second in ("tag", "tag_name") or (second_ann == "str" and second != "key")


def check_pairing(rep: Report, cls: str, enum: bool, shapes: Optional[Dict[str, Tuple[_MethodShape, ...]]] = None) -> None:
    """Rule 0034: the two sides of a helper pair must share the prefix family.

    parser `read<Cls>` pairs with writer `write<Cls>`; parser `get<Cls>` pairs with
    writer `set<Cls>` — Rule 0013.2 pairs 1:1 by suffix, Rule 0033 fixes the shape,
    this rule fixes the family. Tag dispatchers (`get<Cls>(element, tag_name)`) are
    self-contained legacy dispatch helpers outside the keyed `get`/`set` family.
    """
    if enum:
        rep.ok("PAIRING", "enum — serialized as an attribute value, no reader/writer helper")
        return
    index = _method_shapes() if shapes is None else shapes
    reads = index.get("read" + cls, ())
    gets = tuple(shape for shape in index.get("get" + cls, ()) if not _is_tag_dispatcher(shape))
    writes = index.get("write" + cls, ())
    sets = index.get("set" + cls, ())
    if reads and sets and not writes:
        rep.fail(
            "PAIRING",
            "read%s (%s) pairs with write%s, not set%s (%s) — rename set%s → write%s (Rule 0034)" % (cls, _shape_where(reads), cls, cls, _shape_where(sets), cls, cls),
        )
        return
    if gets and writes and not sets:
        rep.fail(
            "PAIRING",
            "get%s (%s) pairs with set%s, not write%s (%s) — rename write%s → set%s (Rule 0034)" % (cls, _shape_where(gets), cls, cls, _shape_where(writes), cls, cls),
        )
        return
    if sets and writes:
        rep.fail(
            "PAIRING",
            "both set%s (%s) and write%s (%s) exist — delete or merge the stray helper (Rule 0034)" % (cls, _shape_where(sets), cls, _shape_where(writes)),
        )
        return
    if reads and writes:
        rep.ok("PAIRING", "read%s ↔ write%s" % (cls, cls))
        return
    if gets and sets:
        rep.ok("PAIRING", "get%s ↔ set%s" % (cls, cls))
        return
    rep.ok("PAIRING", "no cross-family pair — one-sided or inline helpers are legitimate (Rule 0025)")


_BAD_PARENT_TEXTS = frozenset({"None", "cast(ARObject, None)"})
_ROOT_PARENT_RE = re.compile(r"\bAUTOSAR\.getInstance\(\)")


def _child_constructions_in(source: str, filename: str) -> Dict[str, List[str]]:
    """Index constructions of Referrable children with a fabricated parent or short name.

    Rule 0035: `AUTOSAR.getInstance()` is only the parent of top-level ARPackages;
    nested Referrable children must be created by the enclosing object's
    `createXxx(short_name)` factory so both the parent and the real SHORT-NAME
    round-trip. `None` parents and empty short names are the same defect.
    """
    hits: Dict[str, List[str]] = {}
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return hits
    lines = source.splitlines(keepends=True)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
            continue
        kw = {k.arg: k.value for k in node.keywords}
        parent = node.args[0] if node.args else kw.get("parent")
        short = node.args[1] if len(node.args) > 1 else kw.get("short_name")
        if parent is None or short is None:
            continue
        p_text = _node_text(lines, parent).strip()
        s_text = _node_text(lines, short).strip()
        bad_parent = p_text in _BAD_PARENT_TEXTS or bool(_ROOT_PARENT_RE.search(p_text))
        bad_short = s_text in ("''", '""')
        if bad_parent or bad_short:
            hits.setdefault(node.func.id, []).append("%s:%d (parent=%s, short_name=%s)" % (filename, node.lineno, p_text, s_text))
    return hits


def _parser_child_constructions_partial(path: Path) -> Dict[str, List[str]]:
    return _child_constructions_in(read(_REPO_ROOT / path), path.name)


@_cached("parser_child_constructions")
def _parser_child_constructions() -> Dict[str, List[str]]:
    paths = [path for path in (PARSER, ABSTRACT_PARSER) if (_REPO_ROOT / path).is_file()]
    return _file_index("source", "parser_child_constructions", paths, _parser_child_constructions_partial, _extend_map)


def check_parent(rep: Report, cls: str, enum: bool, hits_index: Optional[Dict[str, List[str]]] = None) -> None:
    """Rule 0035: a Referrable child's parser parent is the enclosing object, never the document root."""
    if enum or not _has_short_name(cls, _model_base_map()):
        rep.ok("PARENT", "enum or non-Referrable — no parent/short-name construction in the parser")
        return
    hits = (hits_index if hits_index is not None else _parser_child_constructions()).get(cls, [])
    if hits:
        rep.fail(
            "PARENT",
            "parser constructs %s with a document-root/None parent or empty short name at %s; use create%s(short_name) + read%s with the enclosing object (Rule 0035)"
            % (cls, ", ".join(hits), cls, cls),
        )
    else:
        rep.ok("PARENT", "no document-root/None parent on %s construction in the parser" % cls)


def _segment(lines: List[str], node) -> str:
    """Source text of an AST node from a pre-split line list.

    `ast.get_source_segment` re-splits the whole source on every call, which
    made the dispatch scan dominate the audit (88% of a profiled run); slicing
    a once-split list is equivalent for these statement/expression nodes.
    """
    return "".join(lines[node.lineno - 1 : getattr(node, "end_lineno", node.lineno)])


def _node_text(lines: List[str], node) -> str:
    """Exact source text of an AST node, from a pre-split line list.

    What `ast.get_source_segment` returns, without its per-call re-split of the
    whole source. `lines` must come from `splitlines(keepends=True)`. `_segment`
    is NOT a substitute: it returns whole lines, which silently unmakes a
    `p_text in ("None", ...)` test."""
    start = node.lineno - 1
    end = getattr(node, "end_lineno", None) or node.lineno
    col_end = getattr(node, "end_col_offset", None) or len(lines[end - 1])
    if start == end - 1:
        return lines[start][node.col_offset : col_end]
    return "".join([lines[start][node.col_offset :]] + lines[start + 1 : end - 1] + [lines[end - 1][:col_end]])


def _dispatch_silent_skips_in(source: str, filename: str) -> Dict[str, List[str]]:
    """Index in-loop dispatch chains that silently skip an unsupported tag/type.

    Rule 0036: a `for` loop dispatching on tag (`tag_name == "..."`) or type
    (`isinstance(...)`) must reach `notImplemented` for the unsupported case —
    an `else: continue` or a missing else drops the element without any signal.
    A `notImplemented` anywhere in the loop body counts (it can follow the
    chain as `if target is None: self.notImplemented(...)`).
    """
    hits: Dict[str, List[str]] = {}
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return hits
    lines = source.splitlines(keepends=True)
    for fn in ast.walk(tree):
        if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for loop in ast.walk(fn):
            if not isinstance(loop, (ast.For, ast.AsyncFor)):
                continue
            loop_source = _segment(lines, loop)
            if "notImplemented" in loop_source:
                continue
            for node in loop.body:
                if not isinstance(node, ast.If):
                    continue
                chain = [node]
                cur = node
                while len(cur.orelse) == 1 and isinstance(cur.orelse[0], ast.If):
                    cur = cur.orelse[0]
                    chain.append(cur)
                if len(chain) < 2:
                    continue
                tail = cur.orelse
                if tail and not (len(tail) == 1 and isinstance(tail[0], (ast.Continue, ast.Pass, ast.Return))):
                    continue  # explicit else handles the unsupported case
                tests = [_segment(lines, c.test) for c in chain]
                tag_dispatch = any("==" in t and ('"' in t or "'" in t) for t in tests)
                type_dispatch = any("isinstance(" in t for t in tests)
                if not (tag_dispatch or type_dispatch):
                    continue
                line = _segment(lines, node).splitlines()[0]
                hits.setdefault(fn.name, []).append("%s:%d (%s dispatch, no notImplemented) %s" % (filename, node.lineno, "tag" if tag_dispatch else "type", line.strip()[:60]))
    return hits


def _parser_dispatch_partial(path: Path) -> Dict[str, List[str]]:
    return _dispatch_silent_skips_in(read(_REPO_ROOT / path), path.name)


@_cached("parser_dispatch_silent_skips")
def _parser_dispatch_silent_skips() -> Dict[str, List[str]]:
    paths = [path for path in (PARSER, WRITER, BASE_WRITER_R4X, ABSTRACT_PARSER) if (_REPO_ROOT / path).is_file()]
    return _file_index("source", "parser_dispatch_silent_skips", paths, _parser_dispatch_partial, _extend_map)


def check_dispatch(rep: Report, cls: str, enum: bool, index: Optional[Dict[str, List[str]]] = None) -> None:
    """Rule 0036: in-loop tag/type dispatch must report unsupported cases."""
    if enum:
        rep.ok("DISPATCH", "enum — no reader/writer dispatch")
        return
    idx = index if index is not None else _parser_dispatch_silent_skips()
    hits: List[str] = []
    names: List[str] = []
    for name, places in idx.items():
        if any(name.startswith(prefix + cls) for prefix in ("read", "write", "get", "set")):
            names.append(name)
            hits.extend(places)
    if hits:
        rep.warn("DISPATCH", "%s silently skip unsupported tags/types at %s; call self.notImplemented(...) (Rule 0036)" % (", ".join(names), ", ".join(hits)))
    else:
        rep.ok("DISPATCH", "no silent-skip dispatch helper for %s" % cls)


class _AbsDef(NamedTuple):
    """One class-level accessor definition in the parser/writer ladder (Rule 0041)."""

    name: str
    side: str  # "writer" | "parser"
    rank: int  # ladder depth: 0 = abstract base, 1 = shared base, 2 = era base / release leaf, 3 = release leaf
    file: str
    lineno: int
    decorated: bool
    body: str  # "stub" (whole-body notImplemented) | "bare" (pass/docstring only) | "real"


def _abs_body_kind(fn) -> str:
    body = list(fn.body)
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
        body = body[1:]  # strip the docstring
    if not body or (len(body) == 1 and isinstance(body[0], ast.Pass)):
        return "bare"
    if len(body) == 1 and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Call):
        func = body[0].value.func
        if isinstance(func, ast.Attribute) and func.attr == "notImplemented":
            return "stub"
    return "real"


def _abs_is_decorated(fn) -> bool:
    for dec in fn.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == "abstractmethod":
            return True
        if isinstance(dec, ast.Attribute) and dec.attr == "abstractmethod":
            return True
    return False


def _abs_defs_in(source: str, filename: str, side: str, rank: int, model_classes: Optional[FrozenSet[str]] = None) -> Dict[str, List[_AbsDef]]:
    """Index class-level accessors per Rule 0041: the accessor prefix must be
    followed by an uppercase suffix naming a model class (`setChildElementOptional*`
    primitives and non-class helpers are out of scope). `model_classes=None`
    skips that filter — the per-file partial stores unfiltered defs."""
    out: Dict[str, List[_AbsDef]] = {}
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return out
    for fn in ast.walk(tree):
        if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        suffix = None
        for prefix in ("read", "write", "get", "set"):
            if fn.name.startswith(prefix):
                tail = fn.name[len(prefix) :]
                if tail[:1].isupper() and (model_classes is None or tail in model_classes):
                    suffix = tail
                    break
        if suffix is None:
            continue
        out.setdefault(suffix, []).append(_AbsDef(fn.name, side, rank, filename, fn.lineno, _abs_is_decorated(fn), _abs_body_kind(fn)))
    return out


def _abs_index_flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, List[_AbsDef]]:
    model_classes = frozenset(_model_base_map())
    out: Dict[str, List[_AbsDef]] = {}
    for _, payload in parts:
        for suffix, defs in payload.items():
            if suffix in model_classes:
                out.setdefault(suffix, []).extend(_AbsDef(*d) for d in defs)
    return out


@_cached("abs_index")
def _abs_index() -> Dict[str, List[_AbsDef]]:
    """Accessor definitions across the whole parser/writer ladder (Rule 0041)."""
    files: List[Tuple[Path, int, str]] = [
        (ABSTRACT_WRITER, 0, "writer"),
        (WRITER, 1, "writer"),
        (BASE_WRITER_LEGACY, 2, "writer"),
        (BASE_WRITER_R4X, 2, "writer"),
        (ABSTRACT_PARSER, 0, "parser"),
        (PARSER, 1, "parser"),
    ]
    files += [(p, 3, "writer") for p in sorted(Path("src/armodel/writer/legacy").glob("arxml_writer_*.py"))]
    files += [(p, 3, "writer") for p in sorted(Path("src/armodel/writer/r4x").glob("arxml_writer_*.py"))]
    files += [(p, 2, "parser") for p in sorted(Path("src/armodel/parser").glob("arxml_parser_r*.py"))]
    roles = {path.as_posix(): (side, rank) for path, rank, side in files if (_REPO_ROOT / path).is_file()}

    def build_partial(path: Path) -> Dict[str, List[list]]:
        side, rank = roles[path.as_posix()]
        return {suffix: [list(d) for d in defs] for suffix, defs in _abs_defs_in(read(_REPO_ROOT / path), path.name, side, rank).items()}

    return _file_index("source", "abs_index", [Path(rel) for rel in roles], build_partial, _abs_index_flatten)


def _is_additive_opt_in_contract(cls: str, name: str, base: _AbsDef, subs: Sequence[_AbsDef]) -> bool:
    """Rule 0039.3 / 0041: a raising stub in a shared base with real bodies only
    in XSD-active release leaves is an opt-in contract, intentionally undecorated
    (so inactive leaves stay instantiable)."""
    if name not in ("write" + cls, "set" + cls) or base.decorated or base.body != "stub" or base.rank > 2 or not subs:
        return False
    if any(d.body != "real" or d.rank != 3 or not re.match(r"arxml_writer_r[^/]+\.py$", d.file) for d in subs):
        return False
    spans = _release_span_index()
    if cls not in spans:
        return False
    checked = set(_span_checked_releases())
    active = spans[cls] & checked
    return bool(active) and len(active) < len(checked)


def check_abs(rep: Report, cls: str, enum: bool, index: Optional[Dict[str, List[_AbsDef]]] = None) -> None:
    """Rule 0041: a stub/bare parent accessor overridden below must be an
    @abstractmethod WITH the raising body, satisfied below; a union-body parent
    with a release override is a refinement and stays concrete."""
    if enum:
        rep.ok("ABS", "enum — no reader/writer accessor contract")
        return
    defs = (index if index is not None else _abs_index()).get(cls, [])
    if not defs:
        rep.ok("ABS", "no class accessor contract for %s" % cls)
        return
    by_method: Dict[str, List[_AbsDef]] = {}
    for d in defs:
        by_method.setdefault(d.name, []).append(d)
    soft: List[str] = []
    hard: List[str] = []
    for name in sorted(by_method):
        ds = sorted(by_method[name], key=lambda d: d.rank)
        base, subs = ds[0], ds[1:]
        where = "%s:%d" % (base.file, base.lineno)
        if base.decorated:
            if base.body != "stub":
                hard.append("@abstractmethod on %s carries a %s body at %s; keep only the raising notImplemented body (Rule 0041)" % (name, base.body, where))
            if not any(not d.decorated for d in subs):
                hard.append("@abstractmethod on %s at %s has no satisfaction point below — leaves cannot instantiate (Rule 0041)" % (name, where))
        elif base.body == "stub":
            if subs and not _is_additive_opt_in_contract(cls, name, base, subs):
                soft.append("%s is a whole-body notImplemented stub without @abstractmethod at %s; decorate it and keep the raising body, with a satisfaction point below (Rule 0041)" % (name, where))
        elif base.body == "bare":
            if subs:
                soft.append("%s has a bare body at %s but is overridden below; declare @abstractmethod with the raising notImplemented body (Rule 0041)" % (name, where))
    if soft or hard:
        for msg in soft:
            rep.warn("ABS", msg)
        for msg in hard:
            rep.fail("ABS", msg)
        return
    for name in sorted(by_method):
        ds = sorted(by_method[name], key=lambda d: d.rank)
        base, subs = ds[0], ds[1:]
        where = "%s:%d" % (base.file, base.lineno)
        if base.decorated:
            sat = min((d for d in subs if not d.decorated), key=lambda d: d.rank)
            rep.ok("ABS", "contract accessor %s: @abstractmethod + raising body at %s, satisfied at %s:%d" % (name, where, sat.file, sat.lineno))
        elif base.body == "stub":
            if subs and _is_additive_opt_in_contract(cls, name, base, subs):
                rep.ok("ABS", "%s additive opt-in contract stub at %s — raising base, real bodies only in active release leaves (Rule 0039.3 / 0041)" % (name, where))
            else:
                rep.ok("ABS", "%s stub without children — runtime marker only (Rule 0041)" % name)
        elif base.body == "bare":
            rep.ok("ABS", "%s bare body, no overriding children — shared helper (Rule 0041)" % name)
        else:
            rep.ok("ABS", "refinement accessor %s at %s — parent keeps the union body (Rule 0041 case B)" % (name, where))


def _keyed_in(source: str, filename: str) -> Dict[str, List[str]]:
    """Index keyed get/set helpers whose class has a SHORT-NAME in this source."""
    hits: Dict[str, List[str]] = {}
    bm = _model_base_map()
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return hits
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef):
            continue
        for prefix in ("get", "set"):
            if not node.name.startswith(prefix):
                continue
            cls_name = node.name[len(prefix) :]
            if not cls_name or cls_name not in bm or not _has_short_name(cls_name, bm):
                continue
            if any(a.arg == "key" for a in node.args.args[1:]):
                hits.setdefault(cls_name, []).append("%s:%d (%s)" % (filename, node.lineno, node.name))
    return hits


_CALL_NAME_RE = re.compile(r"\b([A-Za-z_]\w*)\(")
_UPPER_LITERAL_RE = re.compile(r'"([A-Z][A-Z0-9-]*)"')


def _key_literals_in(source: str) -> Dict[str, Set[str]]:
    r"""Helper name -> the distinct uppercase literals on its call lines.

    A line belongs to every helper it calls (a `name(` token) unless it is that
    helper's own `def` — the per-method scan this replaces, run once for all
    names."""
    keys: Dict[str, Set[str]] = {}
    for line in source.splitlines():
        called = _CALL_NAME_RE.findall(line)
        if not called:
            continue
        literals = _UPPER_LITERAL_RE.findall(line)
        for name in called:
            if ("def %s" % name) not in line:
                keys.setdefault(name, set()).update(literals)
    return keys


def _key_literals_partial(path: Path) -> Dict[str, List[str]]:
    return {name: sorted(literals) for name, literals in _key_literals_in(read(_REPO_ROOT / path)).items()}


def _key_literals_flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, List[str]]:
    keys: Dict[str, Set[str]] = {}
    for _, payload in parts:
        for name, literals in payload.items():
            keys.setdefault(name, set()).update(literals)
    return {name: sorted(literals) for name, literals in keys.items()}


@_cached("key_literals")
def _key_literal_index() -> Dict[str, List[str]]:
    """`_key_literals_in` of the four modules keyed helpers are called from."""
    paths = [path for path in (PARSER, WRITER, BASE_WRITER_R4X, ABSTRACT_PARSER) if (_REPO_ROOT / path).is_file()]
    return _file_index("source", "key_literals", paths, _key_literals_partial, _key_literals_flatten)


def _key_literals_for(method: str) -> Set[str]:
    """Distinct literal keys used at this helper's call sites (Rule 0033)."""
    return set(_key_literal_index().get(method, ()))


def _keyed_partial(path: Path) -> Dict[str, List[str]]:
    return _keyed_in(read(_REPO_ROOT / path), path.name)


@_cached("keyed_short_name_helpers")
def _keyed_short_name_helpers() -> Dict[str, List[str]]:
    """Rule 0037: keyed get<Cls>/set<Cls> helpers are only for classes without a SHORT-NAME.

    A `Referrable` child is created by its aggregator's `createXxx(short_name)`
    and filled/emitted by `read<Cls>` / `write<Cls>` (Rule 0001.6 / 0033).
    Fixed-tag setters (`setShortName`, `setApplicationArrayElement`) have no
    `key` parameter and are not keyed children. A helper whose `key` varies
    across call sites is a genuine multi-tag writer/reader (Rule 0033) and is
    exempt — e.g. `setCaption` emits FIGURE-/TABLE-/FORMULA-CAPTION. The
    multi-key exemption needs the call-site literals of all four modules, so it
    is applied at flatten time, not per file."""

    def flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, List[str]]:
        hits: Dict[str, List[str]] = {}
        for _, payload in parts:
            for cls_name, places in payload.items():
                for place in places:
                    method = re.search(r"\((\w+)\)$", place)
                    if method and len(_key_literals_for(method.group(1))) >= 2:
                        continue
                    hits.setdefault(cls_name, []).append(place)
        return hits

    paths = [path for path in (PARSER, WRITER, BASE_WRITER_R4X, ABSTRACT_PARSER) if (_REPO_ROOT / path).is_file()]
    return _file_index("source", "keyed_short_name_helpers", paths, _keyed_partial, flatten)


def check_keyed(rep: Report, cls: str, enum: bool, index: Optional[Dict[str, List[str]]] = None) -> None:
    """Rule 0037: keyed get/set helpers are only for classes without a short name."""
    if enum or not _has_short_name(cls, _model_base_map()):
        rep.ok("KEYED", "enum or class without SHORT-NAME — keyed get/set is allowed (required only when the tag varies)")
        return
    hits = (index if index is not None else _keyed_short_name_helpers()).get(cls, [])
    if hits:
        rep.warn(
            "KEYED",
            "%s has a SHORT-NAME but uses keyed get/set helper(s) at %s; keyed get/set is only for classes with no short name — use create%s(short_name) + read%s/write%s (Rule 0037)"
            % (cls, ", ".join(hits), cls, cls, cls),
        )
    else:
        rep.ok("KEYED", "no keyed get/set helper on short-name class %s" % cls)


POLYMORPHIC_TAG_DISPATCHERS = frozenset({"TransportProtocolConfiguration"})
FIXED_TAG_KEYED_HELPERS = frozenset({"setLPlainText", "setLVerbatim"})


def _literal_key(node: Optional[ast.expr]) -> Optional[str]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


_KEYCOUNT_CALL_RE = re.compile(r"^(get|set)[A-Z]")
_KEYCOUNT_ANY_CALL_RE = re.compile(r"\b[gs]et[A-Z]\w*\(")


def _keycount_partial(path: Path) -> Dict[str, List[list]]:
    """Call sites of get/set-prefixed helpers, per file: name -> [n_args,
    [index, literal] pairs for positional str arguments, the `key=` literal].
    The static prefix filter keeps the partial valid when the model set
    changes; `keyed` membership and the shape lookup are applied at flatten
    time."""
    try:
        text = read(_REPO_ROOT / path)
    except OSError:
        return {}
    if not _KEYCOUNT_ANY_CALL_RE.search(text):
        return {}
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {}
    out: Dict[str, List[list]] = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        called = func.attr if isinstance(func, ast.Attribute) else (func.id if isinstance(func, ast.Name) else None)
        if called is None or not _KEYCOUNT_CALL_RE.match(called):
            continue
        positional = [[i, _literal_key(a)] for i, a in enumerate(node.args) if _literal_key(a) is not None]
        kw = next((_literal_key(kw.value) for kw in node.keywords if kw.arg == "key"), None)
        out.setdefault(called, []).append([len(node.args), positional, kw])
    return out


_SKIPPED_DIRS = frozenset({".venv", "build", ".git", "__pycache__", "node_modules"})


def _project_python_files() -> List[Path]:
    """Every project `*.py`, skipping tool and VCS directories without walking into them
    (a repo-wide `rglob` used to enumerate all of `.venv` and `.git` before filtering)."""
    out: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(str(_REPO_ROOT)):
        dirnames[:] = [name for name in dirnames if name not in _SKIPPED_DIRS]
        out.extend(Path(dirpath) / name for name in filenames if name.endswith(".py"))
    return sorted(out)


@_cached("keycount_hits")
def _keycount_hits() -> Dict[str, List[str]]:
    """Rule 0037 / KEYCOUNT: single-literal-key class helpers, by class name."""
    shapes = _method_shapes()
    class_names = set(_model_base_map()) - POLYMORPHIC_TAG_DISPATCHERS
    keyed: Dict[str, Tuple[str, str, int]] = {}
    for name, places in shapes.items():
        mm = re.match(r"^(get|set)([A-Z]\w+)$", name)
        if not mm or mm.group(2) not in class_names or name in FIXED_TAG_KEYED_HELPERS:
            continue
        for shape in places:
            annotations = shape.annotations + ("",) * len(shape.params)
            if any(_is_tag_key(param, ann) for param, ann in zip(shape.params, annotations)):
                keyed[name] = (mm.group(1), mm.group(2), shape.params.index("key"))
                break
    if not keyed:
        return {}
    calls: Dict[str, List[Optional[str]]] = {}

    def flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, List[str]]:
        for _, payload in parts:
            for called, call_sites in payload.items():
                if called not in keyed:
                    continue
                prefix, _, key_pos = keyed[called]
                required = len(shapes[called][0].params) - 1
                if key_pos >= len(shapes[called][0].params):
                    continue
                for n_args, positional, kw in call_sites:
                    if n_args < required:
                        continue
                    actual = next((lit for i, lit in positional if i == key_pos), None)
                    if actual is None:
                        actual = kw
                    calls.setdefault(called, []).append(actual)
        return {}

    paths = _project_python_files()
    _file_index("source", "keycount_hits", paths, _keycount_partial, flatten)
    hits: Dict[str, List[str]] = {}
    for name, (prefix, cls, _) in sorted(keyed.items()):
        keys = calls.get(name)
        if not keys or any(tag is None for tag in keys) or len(set(keys)) != 1:
            continue
        tag = keys[0]
        if prefix == "set":
            hint = '%s (%s) uses the single literal key "%s" at every call site — drop key, hardcode the tag and rename to write%s (Rule 0037)' % (
                name,
                _shape_where(shapes[name]),
                tag,
                cls,
            )
        else:
            hint = '%s (%s) uses the single literal key "%s" at every call site — drop key, hardcode the tag and rename to read%s(element, %s()) (Rule 0037)' % (
                name,
                _shape_where(shapes[name]),
                tag,
                cls,
                cls,
            )
        hits.setdefault(cls, []).append(hint)
    return hits


def check_keycount(rep: Report, cls: str, enum: bool, index: Optional[Dict[str, List[str]]] = None) -> None:
    """Rule 0037 / KEYCOUNT: a single literal key is a fixed tag, not a dispatch key."""
    if enum:
        rep.ok("KEYCOUNT", "enum — no keyed helper")
        return
    hits = (index if index is not None else _keycount_hits()).get(cls, [])
    if hits:
        for hint in hits:
            rep.fail("KEYCOUNT", hint)
    else:
        rep.ok("KEYCOUNT", "no single-literal-key get/set helper on %s" % cls)


def _camel_to_xml_tag(name: str) -> str:
    """`TDEventVfbReference` -> `TD-EVENT-VFB-REFERENCE`, `Ipv4Rule` -> `IPV-4-RULE`."""
    return "-".join(part.upper() for part in re.findall(r"[A-Z]+(?=[A-Z][a-z])|[A-Z][a-z]*|[0-9]+", name))


def _element_owner_subelement_events(fn: ast.FunctionDef) -> List[Tuple[int, str, str, str]]:
    """Literal `ET.SubElement(parent, "TAG")` assignments in source order: (line, var, parent, tag)."""
    return _element_owner_scan_fn(fn)[0]


def _element_owner_scan_fn(fn: ast.FunctionDef) -> Tuple[List[Tuple[int, str, str, str]], List[Tuple[int, str, ast.expr]]]:
    """One `ast.walk` per function: (subelement events, self.write* calls)."""
    events: List[Tuple[int, str, str, str]] = []
    calls: List[Tuple[int, str, ast.expr]] = []
    for node in ast.walk(fn):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            call = node.value
            if (
                isinstance(call.func, ast.Attribute)
                and call.func.attr == "SubElement"
                and isinstance(call.func.value, ast.Name)
                and call.func.value.id == "ET"
                and len(call.args) > 1
                and isinstance(call.args[1], ast.Constant)
                and isinstance(call.args[1].value, str)
            ):
                parent = ast.unparse(call.args[0])
                tag = call.args[1].value
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        events.append((node.lineno, target.id, parent, tag))
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "self"
            and node.func.attr.startswith("write")
            and node.args
        ):
            calls.append((node.lineno, node.func.attr, node.args[0]))
    return sorted(events), calls


def _element_owner_own_tags(fn: ast.FunctionDef, events: Optional[List[Tuple[int, str, str, str]]] = None) -> Set[str]:
    """Literal tags the writer creates on its own first XML parameter (after `self`)."""
    if len(fn.args.args) < 2:
        return set()
    param0 = fn.args.args[1].arg
    if events is None:
        events = _element_owner_subelement_events(fn)
    tags: Set[str] = set()
    for _line, _var, parent, tag in events:
        if parent == param0:
            tags.add(tag)
    return tags


def _element_owner_arg0_creation(fn: Optional[ast.FunctionDef], line: int, arg0: ast.expr, events: Optional[List[Tuple[int, str, str, str]]] = None) -> Optional[Tuple[str, str]]:
    """If `arg0` is a freshly created literal-tag element, return (parent_expr, tag)."""
    if isinstance(arg0, ast.Call) and isinstance(arg0.func, ast.Attribute) and arg0.func.attr == "SubElement":
        call = arg0
        if isinstance(call.func.value, ast.Name) and call.func.value.id == "ET" and len(call.args) > 1 and isinstance(call.args[1], ast.Constant) and isinstance(call.args[1].value, str):
            return ast.unparse(call.args[0]), call.args[1].value
    if isinstance(arg0, ast.Name):
        if events is None:
            events = _element_owner_subelement_events(fn)
        prior = [e for e in events if e[0] < line and e[1] == arg0.id]
        if prior:
            return prior[-1][2], prior[-1][3]
    return None


@_cached("element_owner_hits")
def _element_owner_hits() -> Dict[str, List[str]]:
    """Rule 0046 / ELEMENT-OWNER: hoisted or double-created class tags, by class name.

    The per-module facts come from `_element_owner_partial`, cached per file, so an
    unchanged writer tree re-parses nothing and an edit re-parses one module."""

    def fold(parts: Sequence[Tuple[str, dict]]) -> Dict[str, List[str]]:
        own_tags: Dict[str, Set[str]] = {}
        for _rel, payload in parts:
            for name, tags in payload["defs"]:
                own_tags.setdefault(name, set()).update(tags)
        hoisted: Dict[str, List[Tuple[str, int, str, str]]] = {}
        polymorphic: Set[str] = set()
        for rel, payload in parts:
            for line, caller, callee, created in payload["calls"]:
                canonical = _camel_to_xml_tag(callee[len("write") :])
                if created != canonical:
                    polymorphic.add(callee)
                    continue
                hoisted.setdefault(callee, []).append((rel, line, caller, canonical))
        hits: Dict[str, List[str]] = {}
        for callee, sites in hoisted.items():
            if callee in polymorphic:
                continue
            for rel, line, caller, tag in sites:
                double = tag in own_tags.get(callee, set())
                kind = "both caller and %s create <%s>" % (callee, tag) if double else "caller creates <%s> but %s does not" % (tag, callee)
                hits.setdefault(callee[len("write") :], []).append("%s:%d (%s) — %s; %s must own its class-named ET.SubElement (Rule 0046)" % (rel, line, caller, kind, callee))
        return hits

    return _file_index("source", "element_owner", _relative_rglob(Path("src/armodel/writer")), _element_owner_partial, fold)


def _element_owner_partial(path: Path) -> Dict[str, list]:
    """One writer module's ELEMENT-OWNER facts, JSON-native: `defs` = [write method, tags it
    creates on its own element] (none for a suppression stub); `calls` = [line, caller,
    callee, literal tag of a freshly created first argument or None] per `self.write*` call."""
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return {"defs": [], "calls": []}
    lines = read(_REPO_ROOT / path).splitlines()
    defs: List[list] = []
    calls: List[list] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.ClassDef):
            continue
        for fn in node.body:
            if not isinstance(fn, ast.FunctionDef):
                continue
            events, fn_calls = _element_owner_scan_fn(fn)
            if fn.name.startswith("write"):
                stub = _is_writer_suppression(lines[fn.lineno - 1 : fn.end_lineno])
                defs.append([fn.name, [] if stub else sorted(_element_owner_own_tags(fn, events))])
            for line, callee, arg0 in fn_calls:
                creation = _element_owner_arg0_creation(None, line, arg0, events)
                calls.append([line, fn.name, callee, creation[1] if creation else None])
    return {"defs": defs, "calls": calls}


def check_element_owner(rep: Report, cls: str, enum: bool, index: Optional[Dict[str, List[str]]] = None) -> None:
    """Rule 0046 / ELEMENT-OWNER: `write<Cls>` must own its class-named `ET.SubElement`."""
    if enum:
        rep.ok("ELEMENT-OWNER", "enum — no writer element")
        return
    hits = (index if index is not None else _element_owner_hits()).get(cls, [])
    if hits:
        for hint in hits:
            rep.fail("ELEMENT-OWNER", hint)
    else:
        rep.ok("ELEMENT-OWNER", "no hoisted or double-created <%s> in writer call sites" % _camel_to_xml_tag(cls))


_SET_LIST_WRAPPER_RE = re.compile(r'(?:(\w+)\s*=\s*)?ET\.SubElement\(\s*\w+\s*,\s*"([A-Z][A-Z0-9-]*S)"\s*\)')
_SET_LIST_LOOP_RE = re.compile(r"for\s+(\w+)\s+in\s+\w+(?:\.\w+\(\))?\s*:")
_SET_LIST_REF_RE = re.compile(r'self\.(?:setChildElementOptionalRefType|setAnyInstanceRef)\(\s*(\w+)\s*,\s*"([A-Z][A-Z0-9-]*)"\s*,\s*(\w+)\s*\)')
_SET_LIST_READER_LOOP_RE = re.compile(r'for\s+(\w+)\s+in\s+self\.findall\(\s*\w+\s*,\s*"(?:[A-Z][A-Z0-9-]*S/)?([A-Z][A-Z0-9-]*)"\s*\)\s*:')
_SET_LIST_READER_ITEM_RE = re.compile(r"self\.(?:getAnyInstanceRefFromElement|getChildElementRefTypeList)\(\s*(\w+)\s*\)")


def check_ref_list_helper(rep: Report, cls: str, enum: bool) -> None:
    """Rule 0013.3 / SET-LIST: emit and read plain ref-list wrappers via the shared *List helpers."""
    if enum:
        rep.ok("SET-LIST", "enum — no ref-list wrapper")
        return
    hits: Set[str] = set()
    for body in _writer_method_bodies("write" + cls):
        for i, line in enumerate(body):
            m = _SET_LIST_WRAPPER_RE.search(line)
            if not m:
                continue
            wrapper, plural = m.group(1), m.group(2)
            window = "\n".join(body[i + 1 : i + 7])
            loop = _SET_LIST_LOOP_RE.search(window)
            ref = _SET_LIST_REF_RE.search(window)
            if loop and ref and ref.group(2) == plural[:-1] and ref.group(3) == loop.group(1) and (wrapper is None or ref.group(1) == wrapper):
                hits.add(plural)
    reader_body = _parser_method_body("read" + cls)
    for i, line in enumerate(reader_body):
        loop = _SET_LIST_READER_LOOP_RE.search(line)
        if not loop:
            continue
        var, singular = loop.group(1), loop.group(2)
        window = "\n".join(reader_body[i + 1 : i + 4])
        item = _SET_LIST_READER_ITEM_RE.search(window)
        if item and item.group(1) == var:
            hits.add(singular + "S")
    if hits:
        rep.fail(
            "SET-LIST",
            "Rule 0013.3: %s hand-rolls ref-list wrapper(s) %s; call self.setChildElementOptionalRefTypeList / self.setAnyInstanceRefList and self.getChildElementOptionalRefTypeList / self.getAnyInstanceRefList directly instead of ET.SubElement/findall + loop"
            % (cls, ", ".join(sorted(hits))),
        )
    else:
        rep.ok("SET-LIST", "%s emits and reads ref-list wrappers via the shared *List helpers" % cls)


def check_write_order(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0001.11: writer XML emission order must follow the XSD group sequence."""
    if enum:
        rep.ok("WRITE-ORDER", "enum — serialized as an attribute value, no element order")
        return
    seq = _xsd_group_sequence(cls)
    if len(seq) < 2:
        rep.info("WRITE-ORDER", "no XSD group sequence for %s — order verified by 9b eye check" % cls)
        return
    entries = [name for name in ("write" + cls, "set" + cls) if _writer_method_body(name)]
    if not entries:
        rep.info("WRITE-ORDER", "no write%s/set%s entry point — order verified by 9b eye check" % (cls, cls))
        return
    for entry in entries:
        tags = _emitted_tags(entry, cls)
        ordered = [t for t in tags if t in seq]
        if len(ordered) < 2:
            continue
        expected = sorted(ordered, key=lambda t: seq.index(t))
        if ordered == expected:
            rep.ok("WRITE-ORDER", "%s emits %d schema elements in XSD group order" % (entry, len(ordered)))
        else:
            first = next((i for i, (a, b) in enumerate(zip(ordered, expected)) if a != b), 0)
            rep.fail(
                "WRITE-ORDER",
                "%s emits schema elements out of XSD order at position %d: got %s, expected %s (full: %s)" % (entry, first + 1, ordered[first], expected[first], " -> ".join(ordered)),
            )
        return
    rep.info("WRITE-ORDER", "fewer than 2 schema elements emitted by %s — order verified by 9b eye check" % "/".join(entries))


@_cached_arg("xsd_group_restricted")
def _xsd_group_restricted(cls: str) -> Dict[str, Set[str]]:
    """tag -> platform set from `mmt.RestrictToStandards` on the target release's
    XSD group elements (empty when the release ships no schema or the group
    carries no restrict tags)."""
    entry = (_xsd_schema(_resolved_xsd_release())["groups"] or {}).get(_upper_group_name(cls))
    if not isinstance(entry, dict):
        return {}
    out: Dict[str, Set[str]] = {}
    for tag, raw in (entry.get("restrict") or {}).items():
        out[tag] = {part.strip() for part in str(raw).split(",") if part.strip()}
    return out


def _xsd_member_coverage(cls: str) -> Tuple[List[str], List[str], List[str], Set[str], bool, Set[str], bool]:
    """The XSD group sequence plus the static writer/reader tag traces:
    `(seq, w_entries, r_entries, emitted, dynamic_w, looked_up, dynamic_r)`."""
    seq = _xsd_group_sequence(cls, include_removed=True)
    w_entries = [name for name in ("write" + cls, "set" + cls) if _writer_method_body(name)]
    r_entries = [name for name in ("read" + cls, "get" + cls) if _parser_method_body(name)]
    emitted: Set[str] = set()
    dynamic_w = False
    for entry in w_entries:
        tags, dynamic = _xsd_member_trace("writer", entry)
        emitted |= tags
        dynamic_w = dynamic_w or dynamic
    looked_up: Set[str] = set()
    dynamic_r = False
    for entry in r_entries:
        tags, dynamic = _xsd_member_trace("parser", entry)
        looked_up |= tags
        dynamic_r = dynamic_r or dynamic
    return seq, w_entries, r_entries, emitted, dynamic_w, looked_up, dynamic_r


def check_xsd_members(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0032 / 0044: every XSD group element is emitted by the writer and looked up by the reader."""
    if enum:
        rep.ok("XSD-MEMBERS", "enum — serialized as an attribute value, no group members")
        return
    seq, w_entries, r_entries, emitted, dynamic_w, looked_up, dynamic_r = _xsd_member_coverage(cls)
    if not seq:
        rep.info("XSD-MEMBERS", "no XSD group sequence for %s — member coverage verified by 9b eye check" % cls)
        return
    if not w_entries and not r_entries:
        rep.info("XSD-MEMBERS", "no reader/writer entry point for %s — member coverage verified by 9b eye check" % cls)
        return
    if not w_entries or not r_entries:
        missing_side = "writer" if not w_entries else "reader"
        present_side = "reader" if not w_entries else "writer"
        missing_prefix = {"writer": "write", "reader": "read"}[missing_side]
        rep.warn(
            "XSD-MEMBERS",
            "no %s entry point for %s while a named %s entry point exists — the inline %s coverage cannot be statically traced (asymmetric naming, Rule 0013.2); extract a named %s%s(element, obj) or verify the inline coverage by hand at 9b (Rule 0032)"
            % (missing_side, cls, present_side, missing_side, missing_prefix, cls),
        )
        return
    missing_w = [tag for tag in seq if tag not in emitted]
    missing_r = [tag for tag in seq if tag not in looked_up]
    if not missing_w and not missing_r:
        rep.ok("XSD-MEMBERS", "all %d XSD group element(s) written and read: %s" % (len(seq), ", ".join(seq)))
        return
    parts: List[str] = []
    if missing_w:
        parts.append("writer %s %s" % ("(dynamic tags) may not emit" if dynamic_w else "never emits", ", ".join(missing_w)))
    if missing_r:
        parts.append("reader %s %s" % ("(dynamic tags) may not look up" if dynamic_r else "never looks up", ", ".join(missing_r)))
    text = "%s — the XSD group declares %s (Rule 0032)" % ("; ".join(parts), " -> ".join(seq))
    asymmetric = bool(missing_w) != bool(missing_r)
    if asymmetric and not (missing_w and dynamic_w) and not (missing_r and dynamic_r):
        rep.fail("XSD-MEMBERS", text)
    elif asymmetric:
        rep.warn("XSD-MEMBERS", "%s — dynamic tag construction hides the literal, verify by hand" % text)
    else:
        hidden = "dynamic tag construction hides the literal" if (dynamic_w or dynamic_r) else "no literal trace on either side"
        rep.warn("XSD-MEMBERS", "%s — %s, verify by hand against the PDF table (an XSD-only element stays unmodeled, Rule 0015; an AP-only element may be modeled under the Rule 0015 AP-only carve-out — see AP-ONLY; obsolete/removed status is governed by Rule 0044)" % (text, hidden))


def check_ap_only(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0015 AP-only carve-out: a group element whose tags appinfo restricts it
    to exactly one platform (`mmt.RestrictToStandards="AP"`) may be absent from the
    defining CP table while documented in that platform's template document. List
    the modeling state of every such element for the 9b review."""
    if enum:
        rep.ok("AP-ONLY", "enum — no group members")
        return
    restricted = _xsd_group_restricted(cls)
    if not restricted:
        rep.ok("AP-ONLY", 'no mmt.RestrictToStandards="AP" group element(s)')
        return
    seq = _xsd_group_sequence(cls, include_removed=True)
    ap_only = [tag for tag in seq if restricted.get(tag) == {"AP"}]
    if not ap_only:
        rep.ok("AP-ONLY", 'no mmt.RestrictToStandards="AP" group element(s)')
        return
    _seq, w_entries, r_entries, emitted, _dynamic_w, looked_up, _dynamic_r = _xsd_member_coverage(cls)
    if not w_entries and not r_entries:
        rep.info("AP-ONLY", "no reader/writer entry point for %s — AP-only member(s) %s cannot be traced; verify the Rule 0015 carve-out by hand" % (cls, ", ".join(ap_only)))
        return
    modeled = [tag for tag in ap_only if tag in emitted or tag in looked_up]
    unmodeled = [tag for tag in ap_only if tag not in modeled]
    if modeled:
        cited = False
        for line in blk_lines:
            if not line.startswith("# Spec:"):
                continue
            m = _CITATION_RE.search(line)
            if m and m.group(1) == "AP":
                cited = True
                break
        rep.ok(
            "AP-ONLY",
            "AP-only element(s) modeled under the Rule 0015 carve-out: %s%s"
            % (", ".join(modeled), "" if cited else " — no `# Spec:` line cites an AUTOSAR_AP_TPS_* document; verify the AP table backing by hand"),
        )
    for tag in unmodeled:
        rep.info(
            "AP-ONLY",
            "%s is not modeled — an AP-only element stays unmodeled until its class re-syncs; confirm (or record the `not modeled (AP-only)` deviation) by hand at 9b (Rule 0015 AP-only carve-out)" % tag,
        )


def check_xsd_removed(rep: Report, cls: str, node: ast.ClassDef, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0044: list each `atp.Status="obsolete"`/`"removed"` group element of
    the target release for the 9b review, with the required skip/warn behavior
    and the AUTOSAR release version in the message."""
    if enum:
        rep.ok("XSD-REMOVED", "enum — no group members")
        return
    status_members = _xsd_group_status_members(cls)
    if not status_members:
        rep.ok("XSD-REMOVED", 'no atp.Status="obsolete"/"removed" group element(s)')
        return
    release = _resolved_xsd_release() or "<release>"
    for status, tag, member, line in status_members:
        where = "%s (%s, xsd line %d)" % (tag, member or "<unresolved>", line) if line else "%s (%s)" % (tag, member or "<unresolved>")
        if status == "removed":
            policy = 'skip it (`atp.Status="removed"`) when a value is set (never emit, no raise, no warning); unset writes nothing'
        else:
            policy = 'write and emit one warning per (class, tag) per save with %s and `atp.Status="obsolete"` in the message' % release
        rep.warn("XSD-REMOVED", "%s %s member %s — %s; list for 9b review (Rule 0044)" % (release, status, where, policy))


def _xsd_group_removed(cls: str) -> Tuple[Tuple[str, str, int], ...]:
    """(tag, spec member name, xsd line) for each atp.Status="removed" group element."""
    return _removed_group_elements(_resolved_xsd_release(), cls)


@_cached_arg("removed_group_elements")
def _removed_group_elements(release: Optional[str], cls: str) -> Tuple[Tuple[str, str, int], ...]:
    entry = _xsd_schema(release)["groups"].get(_upper_group_name(cls))
    return tuple((tag, member, line) for tag, member, line in entry["removed"]) if entry else ()


@_cached_arg("obsolete_group_elements")
def _obsolete_group_elements(release: Optional[str], cls: str) -> Tuple[Tuple[str, str, int], ...]:
    entry = _xsd_schema(release)["groups"].get(_upper_group_name(cls))
    return tuple((tag, member, line) for tag, member, line in entry["obsolete"]) if entry else ()


def _xsd_group_status_members(cls: str) -> Tuple[Tuple[str, str, str, int], ...]:
    """(status, tag, spec member name, xsd line) for obsolete/removed group elements."""
    release = _resolved_xsd_release()
    removed = [(("removed",) + item) for item in _removed_group_elements(release, cls)]
    obsolete = [(("obsolete",) + item) for item in _obsolete_group_elements(release, cls)]
    order = {tag: index for index, tag in enumerate(_xsd_group_sequence(cls, include_removed=True))}
    return tuple(sorted(removed + obsolete, key=lambda item: order.get(item[1], len(order))))


def _class_attr_names(node: ast.ClassDef) -> Set[str]:
    """Fields (`self.x = …`) and methods declared by the class itself."""
    names: Set[str] = set()
    for item in node.body:
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
            names.add(item.name)
    for item in ast.walk(node):
        if isinstance(item, ast.Assign):
            targets = item.targets
        elif isinstance(item, ast.AnnAssign):
            targets = [item.target]
        else:
            continue
        for target in targets:
            if isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "self":
                names.add(target.attr)
    return names


@_cached("deviation_tracker_text")
def _deviation_tracker_text() -> str:
    path = _REPO_ROOT / "docs" / "examples" / "method_deviation_by_class.md"
    return read(path) if path.exists() else ""


def _deviation_section(cls: str) -> str:
    """The `## \\`Class\\`` entry of the deviation tracker, empty when absent."""
    text = _deviation_tracker_text()
    match = re.search(r"^## `%s`\s*$" % re.escape(cls), text, re.M)
    if not match:
        return ""
    rest = text[match.end() :]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def _version_group_sequence(release: str, cls: str) -> List[str]:
    upper = _upper_group_name(cls)
    return list(_version_groups(release).get(upper, ()))


@_cached_arg("version_groups")
def _version_groups(release: str) -> Dict[str, Tuple[str, ...]]:
    """Release XSD group -> its writable direct elements (active plus atp.Status="obsolete"; removed excluded)."""
    return {name: tuple(entry["active"]) + tuple(item[0] for item in entry["obsolete"]) for name, entry in _xsd_schema(release)["groups"].items()}


def _base_writer_tags(cls: str) -> List[str]:
    tags = _emitted_tags("write" + cls, cls)
    return tags or _emitted_tags("set" + cls, cls)


def _reader_entry_names(cls: str) -> List[str]:
    lines = tuple(read(PARSER).splitlines())
    names = [name for name in ("read" + cls, "get" + cls) if _method_body_in(lines, name)]
    if names:
        return names
    ctor = re.compile(r"\b%s\(" % re.escape(cls))
    for line in lines:
        sig = re.match(r"\s*def (\w+)\(([^)]*)\)", line)
        if sig and re.search(r"\b%s\b" % re.escape(cls), sig.group(2)):
            names.append(sig.group(1))
    for i, line in enumerate(lines):
        if not ctor.search(line) or re.match(r"\s*def \w+\(", line):
            continue
        j = i
        while j >= 0 and not re.match(r"\s*def (\w+)\(", lines[j]):
            j -= 1
        if j >= 0:
            names.append(re.match(r"\s*def (\w+)\(", lines[j]).group(1))
    return list(dict.fromkeys(names))


def _base_reader_tags(cls: str) -> Set[str]:
    lines = tuple(read(PARSER).splitlines())
    entries = _reader_entry_names(cls)
    tags: Set[str] = set()
    seen: Set[str] = set()

    def scan(method: str, depth: int) -> None:
        if method in seen or depth > 2:
            return
        seen.add(method)
        body = "\n".join(_method_body_in(lines, method))
        tags.update(re.findall(r'"([A-Z][A-Z0-9-]{2,})(?:[/"]|$)', body))
        for name in re.findall(r"self\.(\w+)\(", body):
            scan(name, depth + 1)

    for entry in entries:
        scan(entry, 0)
    return tags


def _version_writer_tags(release: str, cls: str) -> Optional[List[str]]:
    path = VERSION_WRITERS.get(release)
    if path is None or not (_REPO_ROOT / path).exists():
        return None
    for entry in ("write" + cls, "set" + cls):
        if _file_method_body(path, entry):
            return _emitted_tags(entry, cls, lookup=lambda name: _file_method_body(path, name))
    return None


def _reader_entry_name(cls: str) -> str:
    names = _reader_entry_names(cls)
    return names[0] if names else "read" + cls


def _version_parser_present(release: str, cls: str) -> bool:
    path = VERSION_PARSERS.get(release)
    if path is None or not (_REPO_ROOT / path).exists():
        return False
    return any(_file_method_body(path, name) for name in ("read" + cls, "get" + cls))


def check_version_override(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0030: a class whose XSD group differs between releases must have a
    release-specific parser/writer override (the model is the union of releases)."""
    if enum:
        rep.info("VERSION", "enum — no version-specific parser/writer override required")
        return
    release = _marker_release(blk_lines) or BASE_RELEASE
    other = BASE_RELEASE if release != BASE_RELEASE else "R4.3.1"
    seq_release = _version_group_sequence(release, cls)
    seq_other = _version_group_sequence(other, cls)
    if not seq_release or not seq_other:
        missing = release if not seq_release else other
        rep.info("VERSION", "XSD group absent from %s — single-release class, override not required" % missing)
        return
    if seq_release == seq_other:
        rep.ok("VERSION", "XSD group sequence identical in %s and %s — no version override required" % (release, other))
        return
    allowed = set(seq_release) | set(seq_other)
    base_writer = [tag for tag in _base_writer_tags(cls) if tag in allowed]
    base_reader = _base_reader_tags(cls)
    failures = 0
    for rel, group, other_group in ((release, seq_release, seq_other), (other, seq_other, seq_release)):
        if rel not in VERSION_WRITERS:
            rep.info("VERSION", "no release-specific parser/writer module for %s — confirm the override coverage by hand" % rel)
            continue
        invalid = sorted(set(base_writer) - set(group))
        tags = _version_writer_tags(rel, cls)
        if tags is None:
            if invalid:
                rep.fail("VERSION", "%s must override write%s in the %s writer: the base writer emits %s, absent from the %s XSD group" % (cls, cls, rel, ", ".join(invalid[:4]), rel))
                failures += 1
        else:
            bad = sorted((set(tags) & allowed) - set(group))
            if bad:
                rep.fail("VERSION", "%s: %s writer override emits tag(s) absent from the %s XSD group: %s" % (cls, rel, rel, ", ".join(bad[:4])))
                failures += 1
        unread = sorted((set(group) - set(other_group)) & set(base_writer) - base_reader)
        if unread:
            if not _version_parser_present(rel, cls):
                entry = _reader_entry_name(cls)
                rep.fail("VERSION", "%s must override %s in the %s parser: the base reader does not read %s-only member(s) %s" % (cls, entry, rel, rel, ", ".join(unread[:4])))
                failures += 1
    if not failures:
        rep.ok("VERSION", "version-specific overrides present and schema-valid for the differing groups")


def _release_writer_leaf(release: str) -> Path:
    """The per-release writer module, e.g. `R4.3.1` -> writer/r4x/arxml_writer_r4_3_1.py."""
    suffix = release[1:] if release.startswith("R") else release
    era = "legacy" if suffix.startswith(("2.", "3.")) else "r4x"
    return Path("src/armodel/writer") / era / ("arxml_writer_r" + suffix.replace(".", "_").replace("-", "_") + ".py")


@_cached("all_release_group_members")
def _all_release_group_members() -> Dict[str, Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...]]]]:
    """Release -> XSD group -> (active direct elements, ``atp.Status="removed"``
    elements), for every release that ships both a writer module and a schema.

    Used to parse every bundled schema in the process; read from the persisted
    schema index instead."""
    result: Dict[str, Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...]]]] = {}
    for release in _release_order():
        if _xsd_path(release) is None or not (_REPO_ROOT / _release_writer_leaf(release)).exists():
            continue
        groups = _xsd_schema(release)["groups"]
        result[release] = {name: (tuple(entry["active"]), tuple(removed[0] for removed in entry["removed"])) for name, entry in groups.items() if entry["active"] or entry["removed"]}
    return result


@_cached_arg("release_writer_paths")
def _release_writer_paths(release: str) -> Tuple[Path, ...]:
    """The release writer's modules along its MRO, base first — under the linear
    release chain a body declared in the earliest active leaf resolves for every
    later release, so VERSION-ALL checks the effective (inherited) body."""
    from armodel.factory import ARXMLWriterFactory

    raw = _raw_release_key(release)
    writer_cls = ARXMLWriterFactory._WRITERS.get(raw)
    if writer_cls is None:
        suffix = release[1:] if release.startswith("R") else release
        era_base = BASE_WRITER_LEGACY if suffix.startswith(("2.", "3.")) else BASE_WRITER_R4X
        return tuple(path for path in (WRITER, era_base, _release_writer_leaf(release)) if (_REPO_ROOT / path).is_file())
    paths: List[Path] = []
    for klass in reversed(writer_cls.__mro__):
        code = None
        for fn in klass.__dict__.values():
            candidate = getattr(fn, "__code__", None)
            if candidate is not None:
                code = candidate
                break
        if code is None:
            continue
        try:
            path = Path(code.co_filename).relative_to(_REPO_ROOT)
        except ValueError:
            continue
        if path.as_posix().startswith("src/armodel/writer/") and (_REPO_ROOT / path).is_file():
            paths.append(path)
    if not paths:
        suffix = release[1:] if release.startswith("R") else release
        era_base = BASE_WRITER_LEGACY if suffix.startswith(("2.", "3.")) else BASE_WRITER_R4X
        return tuple(path for path in (WRITER, era_base, _release_writer_leaf(release)) if (_REPO_ROOT / path).is_file())
    return tuple(paths)


def _raw_release_key(release: str) -> str:
    """Canonical `R4.3.1` / `R26-11` -> the `ARXMLWriterFactory._WRITERS` key."""
    if release.startswith("R") and "." in release:
        return release[1:]
    return release


@_cached_arg("release_method_body")
def _release_method_body(release: str, method: str) -> Tuple[str, ...]:
    """Effective method body lines in the release writer's MRO (leaf wins)."""
    body: Tuple[str, ...] = ()
    for path in _release_writer_paths(release):
        found = _file_method_body(path, method)
        if found:
            body = tuple(found)
    return body


@_cached("all_release_obsolete_tags")
def _all_release_obsolete_tags() -> Dict[str, Dict[str, Tuple[str, ...]]]:
    """Release -> XSD group -> atp.Status="obsolete" tags, from the schema index."""
    result: Dict[str, Dict[str, Tuple[str, ...]]] = {}
    for release in _release_order():
        if _xsd_path(release) is None or not (_REPO_ROOT / _release_writer_leaf(release)).exists():
            continue
        result[release] = {name: tuple(item[0] for item in entry["obsolete"]) for name, entry in _xsd_schema(release)["groups"].items() if entry["obsolete"]}
    return result


def check_release_writer_groups(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0030.5 / 0044: check every release writer's ``write<Cls>`` against its XSD group.

    Unlike ``check_version_override`` (which compares only the synced release with
    the base release / R4.3.1), this walks every supported release in
    ``src/armodel/validation/schemas`` and resolves the effective writer method
    along that release's MRO.  An emission of an ``atp.Status="removed"`` member
    is a FAIL (Rule 0044 requires raising on a non-empty value instead); an
    emission of a member absent from that release's group is a FAIL (Rule
    0030.5: that release's schema does not declare it). ``atp.Status="obsolete"``
    members are written with a warning.
    """
    if enum:
        return
    group = _upper_group_name(cls)
    all_releases = _all_release_group_members()
    all_obsolete = _all_release_obsolete_tags()
    union: Set[str] = set()
    for groups in all_releases.values():
        active, removed = groups.get(group, ((), ()))
        union.update(active)
        union.update(removed)
    for groups in all_obsolete.values():
        union.update(groups.get(group, ()))
    if not union:
        rep.info("VERSION-ALL", "XSD group %s absent from all bundled releases" % group)
        return
    findings = 0
    for release in sorted(all_releases, key=_release_sort_key):
        if group not in all_releases[release]:
            continue
        active, removed = all_releases[release][group]
        obsolete = all_obsolete.get(release, {}).get(group, ())
        method = next((name for name in ("write" + cls, "set" + cls) if _release_method_body(release, name)), None)
        if method is None:
            continue
        emitted = set(_emitted_tags(method, cls, lookup=lambda name, rel=release: list(_release_method_body(rel, name)), include_children=True)) & union
        bad_removed = sorted(emitted & set(removed))
        if bad_removed:
            rep.fail(
                "VERSION-ALL",
                '%s %s emits atp.Status="removed" member(s) of %s (%s): %s; skip it (never emit) instead (Rule 0044)' % (release, method, group, release, ", ".join(bad_removed)),
            )
            findings += 1
            continue
        bad_absent = sorted(emitted - set(active) - set(obsolete))
        if bad_absent:
            rep.fail(
                "VERSION-ALL",
                "%s %s emits tag(s) absent from %s's %s XSD group: %s; add a release-specific override or remove the emission (Rule 0030.5)" % (release, method, release, group, ", ".join(bad_absent)),
            )
            findings += 1
    if not findings:
        rep.ok("VERSION-ALL", "every release writer emits only active %s members" % group)


def _release_pairs_encode(pairs: Dict[Tuple[str, str], Tuple[str, ...]]) -> List:
    return [[rel, name, list(releases)] for (rel, name), releases in sorted(pairs.items())]


def _release_pairs_decode(raw: List) -> Dict[Tuple[str, str], Tuple[str, ...]]:
    return {(rel, name): tuple(releases) for rel, name, releases in raw}


@_cached("writer_method_release_pairs", domain="source", encode=_release_pairs_encode, decode=_release_pairs_decode)
def _writer_method_release_pairs() -> Dict[Tuple[str, str], Tuple[str, ...]]:
    """(relative writer path, method name) -> canonical releases resolving to that
    definition, before the XSD-span gate. Importing the writer classes is the
    expensive part and tracks the source domain; the gate is applied per call
    from the schema-derived span index, so an XSD change re-gates without
    re-importing."""
    src = str(_REPO_ROOT / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from armodel.factory import ARXMLWriterFactory
    from armodel.release import AUTOSARRelease

    canonical_by_raw = {r: (r if r.startswith("R") else "R" + r) for r in AUTOSARRelease.RELEASE_XSD_MAPPINGS}
    out: Dict[Tuple[str, str], List[str]] = {}
    for release in sorted(AUTOSARRelease.RELEASE_XSD_MAPPINGS, key=_release_sort_key):
        writer_cls = ARXMLWriterFactory._WRITERS.get(release)
        if writer_cls is None:
            continue
        for name in dir(writer_cls):
            if not name.startswith(("write", "set")):
                continue
            code = getattr(getattr(writer_cls, name, None), "__code__", None)
            if code is None:
                continue
            try:
                rel = Path(code.co_filename).relative_to(_REPO_ROOT).as_posix()
            except ValueError:
                continue
            if not rel.startswith("src/armodel/writer/"):
                continue
            out.setdefault((rel, name), []).append(canonical_by_raw[release])
    return {key: tuple(releases) for key, releases in out.items()}


def _writer_method_release_map() -> Dict[Tuple[str, str], Tuple[str, ...]]:
    """(relative writer path, method name) -> releases resolving to that definition."""
    spans = _release_span_index()
    gated: Dict[Tuple[str, str], Tuple[str, ...]] = {}
    for (rel, name), releases in _writer_method_release_pairs().items():
        for prefix in ("write", "set"):
            if name.startswith(prefix) and len(name) > len(prefix):
                cls = name[len(prefix) :]
                if cls in spans:
                    releases = tuple(r for r in releases if r in spans[cls])
                break
        if releases:
            gated[(rel, name)] = releases
    return gated


def _writer_activation_method(cls: str) -> str:
    """Effective writer entry point: ``write<Cls>`` or the keyed ``set<Cls>`` helper (Rule 0030.6 / 0039.3)."""
    names = {name for _, name in _writer_method_release_pairs()}
    return "write" + cls if "write" + cls in names else "set" + cls


def _writer_release_docstring(releases: Sequence[str]) -> str:
    """Canonical release docstring for a writer method (leading newline keeps the 2-space indent Black-clean)."""
    return "\nWriter for AUTOSAR versions:\n  - " + ", ".join(releases)


_WRITER_RELEASE_DOC_RE = re.compile(r"^\nWriter for AUTOSAR versions:\n  - (.+)$")


def _writer_docstring_release_set(doc: Optional[str]) -> Optional[Set[str]]:
    """Releases asserted by a writer docstring, accepting compact `FIRST - LAST`
    range runs (Rule 0030.6 / 0042.1) in addition to the explicit list."""
    if doc is None:
        return None
    m = _WRITER_RELEASE_DOC_RE.match(doc)
    if not m:
        return None
    checked = set(_span_checked_releases())
    got, unverifiable = _parse_release_runs(m.group(1), checked)
    if unverifiable or got - set(_span_canonical_releases()):
        return None
    return got & checked


def _leading_docstring(text: str, node: ast.AST) -> str:
    """A function's leading docstring with the statement's indent removed; ""
    when its body opens with something else."""
    stmt = node.body[0] if node.body else None
    if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str)):
        return ""
    lines = text.splitlines()[stmt.lineno - 1 : stmt.end_lineno]
    indent = stmt.col_offset
    first = lines[0].lstrip()
    quote = first[:3]
    if len(lines) == 1:
        return first[3:-3]
    body = [first[3:]]
    body += [line[indent:] if line.startswith(" " * indent) else line.lstrip() for line in lines[1:-1]]
    last = lines[-1].lstrip()
    body.append(last[:-3] if last.endswith(quote) else last)
    return "\n".join(body).rstrip()


def _docstrings_in(text: str) -> Dict[str, str]:
    """Function name -> leading docstring for a module ("" when it has none).
    The first definition of a name wins, as the per-method search this
    replaces did; an unparseable module yields nothing."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {}
    out: Dict[str, str] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out.setdefault(node.name, _leading_docstring(text, node))
    return out


def _writer_docstrings_partial(path: Path) -> Dict[str, str]:
    return _docstrings_in(read(_REPO_ROOT / path))


@_cached("writer_docstrings")
def _writer_docstrings() -> Dict[str, Dict[str, str]]:
    """`_docstrings_in` of every writer module, keyed by repo-relative posix path.

    `check_writer_release_doc` used to `ast.parse` the 19k-line base writer for
    every definition it looked at."""
    return _file_index("source", "writer_docstrings", _relative_rglob(Path("src/armodel/writer")), _writer_docstrings_partial, dict)


def _writer_method_docstring(path: Path, method: str) -> Optional[str]:
    """A writer method's leading docstring: None when the method or module has
    none, "" when the body opens with something else. Writer modules come from
    the persisted index; any other file is read on the fly."""
    docstrings = _writer_docstrings().get(Path(path).as_posix())
    if docstrings is None:
        docstrings = _docstrings_in(read(path)) if path.is_file() else {}
    return docstrings.get(method)


def check_writer_release_doc(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0030.6: every ``write<Cls>`` lists every AUTOSAR release it serves."""
    if enum:
        rep.info("VERSION-DOC", "enum — no writeXxx release docstring required")
        return
    release_map = _writer_method_release_map()
    found = 0
    problems: List[str] = []
    for (path_str, name), releases in sorted(release_map.items()):
        if name not in ("write" + cls, "set" + cls):
            continue
        doc = _writer_method_docstring(Path(path_str), name)
        if doc is None:
            continue
        found += 1
        want = _writer_release_docstring(releases)
        if doc != want and _writer_docstring_release_set(doc) != set(releases):
            problems.append("%s %s: %r (expected %r)" % (path_str, name, doc, want))
    if not found:
        rep.info("VERSION-DOC", "no write%s in any writer module" % cls)
        return
    if problems:
        rep.fail("VERSION-DOC", "write%s release docstring mismatch(es): %s" % (cls, "; ".join(problems[:4])))
    else:
        rep.ok("VERSION-DOC", "all %d write%s definition(s) document their AUTOSAR releases" % (found, cls))


def _is_writer_suppression(lines: Sequence[str]) -> bool:
    if isinstance(lines, str):
        lines = lines.splitlines()
    code = [line for line in lines if line.strip() and not line.strip().startswith("#")]
    if not any("notImplemented(" in line for line in code):
        return False
    return not any("SubElement(" in line or "setChildElement" in line or re.search(r"self\.write\w+\(", line) for line in code)


@_cached_arg("xsd_group_status")
def _xsd_group_status(release: str, group: str) -> str:
    path = _xsd_path(release)
    if path is None or not (_REPO_ROOT / path).exists():
        return ""
    entry = (_xsd_schema(release)["groups"] or {}).get(group)
    return str(entry.get("status") or "") if isinstance(entry, dict) else ""


@_cached_arg("effective_writer_definition")
def _effective_writer_definition(release: str, method: str):
    src = str(_REPO_ROOT / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from armodel.factory import ARXMLWriterFactory

    writer_cls = ARXMLWriterFactory._WRITERS.get(release)
    if writer_cls is None:
        return None
    for klass in writer_cls.__mro__:
        fn = klass.__dict__.get(method)
        if fn is None:
            continue
        code = getattr(fn, "__code__", None)
        path = Path(code.co_filename) if code is not None else None
        if path is None or not path.exists():
            continue
        try:
            rel = path.relative_to(_REPO_ROOT).as_posix()
        except ValueError:
            continue
        return rel, tuple(_file_method_body(Path(rel), method))
    return None


_LEAF_WRITER_RE = re.compile(r"src/armodel/writer/(?:legacy|r4x)/arxml_writer_r[^/]+\.py$")
_ADDITIVE_SUBTRACTIVE_BACKLOG = frozenset({"FMFeatureModel"})


@_cached_arg("writer_mro_definitions")
def _writer_mro_definitions(release: str, method: str):
    """[(relative path, body lines)] for `method` along the release writer's MRO, most-derived first."""
    src = str(_REPO_ROOT / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from armodel.factory import ARXMLWriterFactory

    writer_cls = ARXMLWriterFactory._WRITERS.get(release)
    if writer_cls is None:
        return ()
    out: List[Tuple[str, Tuple[str, ...]]] = []
    for klass in writer_cls.__mro__:
        fn = klass.__dict__.get(method)
        if fn is None:
            continue
        code = getattr(fn, "__code__", None)
        path = Path(code.co_filename) if code is not None else None
        if path is None or not path.exists():
            continue
        try:
            rel = path.relative_to(_REPO_ROOT).as_posix()
        except ValueError:
            continue
        out.append((rel, tuple(_file_method_body(Path(rel), method))))
    return tuple(out)


def check_additive(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0039.3: writer activation is additive (opt-in), not subtractive."""
    if enum:
        rep.ok("ADDITIVE", "enum — no writer activation to check")
        return
    spans = _release_span_index()
    if cls not in spans:
        rep.ok("ADDITIVE", "no XSD declaration for %s — additive shape unconstrained" % cls)
        return
    if not _xsd_group_has_members(_upper_group_name(cls)):
        rep.ok("ADDITIVE", "%s owns no XSD group elements — activation is handled by subtype dispatch" % cls)
        return
    active = spans[cls]
    if cls in _ADDITIVE_SUBTRACTIVE_BACKLOG:
        rep.ok("ADDITIVE", "%s writer uses the grandfathered subtractive shape — convert to additive opt-in at its next re-sync (Rule 0039.3)" % cls)
        return
    from armodel.release import AUTOSARRelease

    raw_by_canonical = {r if r.startswith("R") else "R" + r: r for r in AUTOSARRelease.RELEASE_XSD_MAPPINGS}
    method = _writer_activation_method(cls)
    subtractive: List[str] = []
    stub_paths: Set[str] = set()
    for release in _span_canonical_releases():
        if _xsd_path(release) is None:
            continue
        raw = raw_by_canonical.get(release, release)
        release_method = method
        if not _writer_mro_definitions(raw, release_method) and _writer_mro_definitions(raw, "set" + cls):
            release_method = "set" + cls
        defs = _writer_mro_definitions(raw, release_method)
        real_defs = [(p, b) for p, b in defs if not _is_writer_suppression(b)]
        stub_defs = [(p, b) for p, b in defs if _is_writer_suppression(b)]
        for p, _ in stub_defs:
            stub_paths.add(p)
        if release in active:
            if not real_defs:
                subtractive.append("%s (active but only stub)" % release)
        elif real_defs and not (_gapped_xsd_span(cls) and not _release_declares_upper_group(release, cls)):
            subtractive.append("%s (inherits real body from %s)" % (release, real_defs[0][0]))
    if subtractive:
        rep.fail(
            "ADDITIVE",
            "%s writer uses the subtractive shape (real body in a base suppressed in inactive releases): %s; put one raising contract stub in the unsupported base and the real body only in the XSD-active release leaves (Rule 0039.3)"
            % (cls, ", ".join(subtractive[:6])),
        )
        return
    leaf_stubs = [p for p in stub_paths if _LEAF_WRITER_RE.match(p)]
    if leaf_stubs:
        rep.fail(
            "ADDITIVE",
            "%s suppression stub(s) sit in inactive release leaf writer(s) %s; declare one raising contract stub in the unsupported base instead (Rule 0039.3)"
            % (cls, ", ".join(sorted(leaf_stubs)[:6])),
        )
        return
    if stub_paths:
        # Linear-chain additive placement: the real body lives in the earliest
        # active release leaf and later active leaves inherit it. An active leaf
        # may only re-declare the body when its XSD group genuinely differs (a
        # version deviation); an identical duplicate is redundant.
        group = _upper_group_name(cls)
        group_members = _all_release_group_members()
        group_obsolete = _all_release_obsolete_tags()
        segments = _active_span_segments(cls)
        segment_of = {rel: i for i, seg in enumerate(segments) for rel in seg}
        inherited: Dict[Tuple[int, str, Tuple[Tuple[str, ...], Tuple[str, ...]], str], Tuple[str, str]] = {}
        duplicates: List[str] = []
        for release in _release_order():
            if release not in active or _xsd_path(release) is None:
                continue
            raw = raw_by_canonical.get(release, release)
            release_method = method
            if not _writer_mro_definitions(raw, release_method) and _writer_mro_definitions(raw, "set" + cls):
                release_method = "set" + cls
            defs = _writer_mro_definitions(raw, release_method)
            real = [p for p, b in defs if not _is_writer_suppression(b)]
            if not real:
                continue
            signature = (group_members.get(release, {}).get(group, ((), ())), tuple(sorted(group_obsolete.get(release, {}).get(group, ()))))
            owner = real[0]
            family = "legacy" if release.startswith(("R2.", "R3.")) else "r4x"
            key = (segment_of.get(release, 0), family, signature, _xsd_group_status(release, group))
            if key in inherited and inherited[key][0] != owner:
                both_removed = _xsd_group_status(release, group) == "removed" and _xsd_group_status(inherited[key][1], group) == "removed"
                if not both_removed:
                    duplicates.append("%s (duplicates %s's body from %s)" % (release, inherited[key][1], owner))
            else:
                inherited[key] = (owner, release)
        if duplicates:
            rep.fail(
                "ADDITIVE",
                "%s has redundant duplicate real bodies on identical XSD groups: %s; declare one real body in the earliest active release leaf and let later active leaves inherit it down the linear chain, overriding only for genuine XSD deviations (Rule 0039.3)"
                % (cls, "; ".join(duplicates[:6])),
            )
            return
        rep.ok("ADDITIVE", "%s writer is additive opt-in: raising stub in %s, one real body in the earliest active release leaf inherited down the chain" % (cls, ", ".join(sorted(stub_paths))))
    else:
        rep.ok("ADDITIVE", "%s writer has no suppression stubs — activation is inherited uniformly" % cls)


def check_xsd_activation(rep: Report, cls: str, enum: bool, blk_lines: Sequence[str] = ()) -> None:
    """Rule 0039.3: writer activation follows the release XSD declaration span."""
    if enum:
        rep.ok("ACTIVATION", "enum — no writer activation to check")
        return
    spans = _release_span_index()
    if cls not in spans:
        rep.info("ACTIVATION", "no XSD declaration for %s — activation unconstrained" % cls)
        return
    if not _xsd_group_has_members(_upper_group_name(cls)):
        rep.info("ACTIVATION", "%s owns no XSD group elements — activation is handled by subtype dispatch" % cls)
        return
    from armodel.release import AUTOSARRelease

    active = spans[cls]
    raw_by_canonical = {r if r.startswith("R") else "R" + r: r for r in AUTOSARRelease.RELEASE_XSD_MAPPINGS}
    method = _writer_activation_method(cls)
    inactive_active, active_missing = [], []
    for release in _span_canonical_releases():
        if _xsd_path(release) is None:
            continue
        raw = raw_by_canonical.get(release, release)
        definition = _effective_writer_definition(raw, method)
        if definition is None:
            definition = _effective_writer_definition(raw, "set" + cls)
        suppressed = definition is None or _is_writer_suppression(definition[1])
        if release in active:
            if suppressed:
                active_missing.append("%s (%s)" % (release, definition[0] if definition else "absent"))
        elif not suppressed and not (_gapped_xsd_span(cls) and not _release_declares_upper_group(release, cls)):
            inactive_active.append("%s (%s)" % (release, definition[0]))
    if inactive_active:
        rep.fail("ACTIVATION", "%s writer active without XSD declaration in: %s" % (cls, ", ".join(inactive_active[:6])))
    if active_missing:
        rep.fail("ACTIVATION", "%s writer inactive despite XSD declaration in: %s" % (cls, ", ".join(active_missing[:6])))
    if not inactive_active and not active_missing:
        rep.ok("ACTIVATION", "%s writer activated exactly on its XSD declaration span" % cls)


def _model_class_stored_partial(path: Path) -> Dict[str, List[List[str]]]:
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return {}
    out: Dict[str, List[List[str]]] = {}
    for n in ast.walk(tree):
        if not isinstance(n, ast.ClassDef):
            continue
        pairs: List[List[str]] = []
        for item in n.body:
            if isinstance(item, ast.AnnAssign):
                target = item.target.id if isinstance(item.target, ast.Name) else None
                cap = (target[0].upper() + target[1:]) if target else None
                for tn in _annotation_type_names(item.annotation):
                    pairs.append([tn, cap or tn])
        out.setdefault(n.name, pairs)
    return out


def _pair_map_flatten(parts: Sequence[Tuple[str, dict]]) -> Dict[str, Tuple[Tuple[str, str], ...]]:
    out: Dict[str, Tuple[Tuple[str, str], ...]] = {}
    for _, payload in parts:
        for name, pairs in payload.items():
            out.setdefault(name, tuple(tuple(pair) for pair in pairs))
    return out


@_cached("model_class_stored")
def _model_class_stored() -> Dict[str, Tuple[Tuple[str, str], ...]]:
    """(member type, attribute cap) pairs from class-level annotated defaults.

    The mixin pattern (Rule 0020/0021) declares members as class-level annotated
    defaults — `VariationPointCapable.variationPoint: Optional[VariationPoint] = None`
    — which never appear in a concrete class's `__init__`; without this map a mixin
    capability is invisible to the member check, and the exact shape that silently
    dropped VARIATION-POINT on `BswVariableAccess` passes unnoticed. Storage — not
    lookup getters — defines membership."""
    return _file_index("source", "model_class_stored", _relative_rglob(MODELS_DIR), _model_class_stored_partial, _pair_map_flatten)


def _model_class_accessors_partial(path: Path) -> Dict[str, List[List[str]]]:
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return {}
    out: Dict[str, List[List[str]]] = {}
    for n in ast.walk(tree):
        if not isinstance(n, ast.ClassDef):
            continue
        pairs: List[List[str]] = []
        for fn in n.body:
            if not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if fn.name.startswith(("get", "create")) and fn.returns is not None:
                for tn in _annotation_type_names(fn.returns):
                    pairs.append([tn, fn.name])
            elif fn.name.startswith(("set", "add")) and len(fn.args.args) > 1 and fn.args.args[1].annotation is not None:
                for tn in _annotation_type_names(fn.args.args[1].annotation):
                    pairs.append([tn, fn.name])
        out.setdefault(n.name, pairs)
    return out


@_cached("model_class_accessors")
def _model_class_accessors() -> Dict[str, Tuple[Tuple[str, str], ...]]:
    """(member type, accessor name) pairs from accessor method annotations.

    A `get*` return or `set*`/`add*` parameter typed with the member names the
    exact call the parser/writer makes — however the attribute is spelled
    (`self.data_constr_rule` is read through `getDataConstrRules`). These refine
    the dispatch evidence for stored members; they never create members."""
    return _file_index("source", "model_class_accessors", _relative_rglob(MODELS_DIR), _model_class_accessors_partial, _pair_map_flatten)


def _annotation_type_names(ann: Optional[ast.expr]) -> List[str]:
    """Inner type names of an annotation: `X`, `Optional[X]`, `List[X]`, quoted `"X"`."""
    if isinstance(ann, ast.Constant) and isinstance(ann.value, str):
        return [ann.value] if ann.value.isidentifier() else []
    if isinstance(ann, ast.Name):
        return [ann.id]
    if isinstance(ann, ast.Attribute):
        return [ann.attr]
    if isinstance(ann, ast.Subscript):
        return _annotation_type_names(ann.slice)
    if isinstance(ann, ast.Tuple):
        out: List[str] = []
        for elt in ann.elts:
            out.extend(_annotation_type_names(elt))
        return out
    return []


def _is_value_carried(cls: str, base_map: Dict[str, List[str]]) -> bool:
    seen: Set[str] = set()
    frontier = [cls]
    while frontier:
        cur = frontier.pop()
        if cur in _VALUE_CARRIED_ROOTS:
            return True
        if cur in seen:
            continue
        seen.add(cur)
        frontier.extend(base_map.get(cur, []))
    return False


def _member_candidates(node: ast.ClassDef, base_map: Dict[str, List[str]]) -> Dict[str, Set[str]]:
    """Every aggregated member class of `node` mapped to the accessor names it is
    read/written through ({member: {accessorName, ...}}).

    Membership comes from STORAGE: `__init__`/`clear` annotated assignments
    (attribute-cap fallback), base-chain class-level defaults (`_model_class_stored`
    — the mixin pattern), and `createXxx` return types (registry aggregators).
    Accessor methods (`_model_class_accessors`, own + base chain) then name the
    exact calls the reader/writer makes — however the attribute is spelled
    (`self.data_constr_rule` is read through `getDataConstrRules`). Lookup-style
    getters never create members."""
    caps: Dict[str, Set[str]] = {}
    for fn in node.body:
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)) and fn.name.startswith("create") and fn.returns is not None:
            for tn in _annotation_type_names(fn.returns):
                caps.setdefault(tn, set()).add(fn.name)
    for n in ast.walk(node):
        if isinstance(n, ast.AnnAssign):
            target = n.target
            attr = target.attr if isinstance(target, ast.Attribute) else (target.id if isinstance(target, ast.Name) else None)
            cap = attr[0].upper() + attr[1:] if attr else None
            for tn in _annotation_type_names(n.annotation):
                caps.setdefault(tn, set()).add(cap or tn)
    seen: Set[str] = {node.name}
    frontier = list(base_map.get(node.name, []))
    while frontier:
        b = frontier.pop(0)
        if b in seen:
            continue
        seen.add(b)
        for tn, cap in _model_class_stored().get(b, ()):
            caps.setdefault(tn, set()).add(cap)
        frontier.extend(base_map.get(b, []))
    for cls_or_base in [node.name] + [b for b in _all_bases(node.name, base_map)]:
        for tn, acc in _model_class_accessors().get(cls_or_base, ()):
            if tn in caps:
                caps[tn].add(acc)
    # `_model_class_accessors` requires annotations, so an untyped legacy
    # `setXxx`/`addXxx` (e.g. `MlFigure.setFigureCaption(self, value)`) is
    # invisible to CREATE. Match own-class accessor names against the stored
    # member caps so a missing `createXxx(short_name)` cannot hide behind an
    # untyped setter (Rule 0001.6 / Rule 0003).
    by_cap: Dict[str, Set[str]] = {}
    for tn, cs in caps.items():
        for c in cs:
            by_cap.setdefault(c, set()).add(tn)
    for fn in node.body:
        if isinstance(fn, ast.FunctionDef) and fn.name.startswith(("set", "add", "create")):
            cap = fn.name[6:] if fn.name.startswith("create") else fn.name[3:]
            for tn in by_cap.get(cap, ()):
                caps[tn].add(fn.name)
    out: Dict[str, Set[str]] = {}
    for name, cs in caps.items():
        if name in _TYPING_CONTAINERS or name not in base_map or _is_value_carried(name, base_map):
            continue
        out[name] = cs
    return out


def _all_bases(cls: str, base_map: Dict[str, List[str]]) -> List[str]:
    seen: Set[str] = set()
    frontier = list(base_map.get(cls, []))
    while frontier:
        b = frontier.pop(0)
        if b in seen:
            continue
        seen.add(b)
        frontier.extend(base_map.get(b, []))
    return list(seen)


def _has_short_name(cls: str, base_map: Dict[str, List[str]]) -> bool:
    """Rule 0001.6: the child owns a SHORT-NAME iff its model MRO reaches
    `Referrable` — directly or through `Identifiable`, `MultilanguageReferrable`,
    `ARElement`, etc. The spec Base row is the authority; this is the runtime
    cross-check the AST can make."""
    return cls == "Referrable" or "Referrable" in _all_bases(cls, base_map)


def _guarded_abstract_partial(path: Path) -> List[str]:
    tree = _ast_tree(_REPO_ROOT / path, _file_stamp(path))
    if tree is None:
        return []
    lines = read(_REPO_ROOT / path).splitlines()
    out: List[str] = []
    for n in ast.walk(tree):
        if not isinstance(n, ast.ClassDef):
            continue
        for fn in n.body:
            if isinstance(fn, ast.FunctionDef) and fn.name == "__init__":
                if "type(self) is %s" % n.name in "\n".join(lines[fn.lineno - 1 : fn.end_lineno]):
                    out.append(n.name)
    return out


@_cached("guarded_abstract_classes")
def _guarded_abstract_classes() -> FrozenSet[str]:
    """Every class that declares itself abstract through the `if type(self) is X:
    raise TypeError` guard in `__init__`, gathered in one pass over the tree.

    The lookup runs once per subclass of every aggregated member type, so a
    per-class rescan of the tree is quadratic: 1,683 subclasses x 237 files for a
    root-typed member."""
    return _file_index(
        "source",
        "guarded_abstract_classes",
        _relative_rglob(MODELS_DIR),
        _guarded_abstract_partial,
        lambda parts: frozenset(name for _, payload in parts for name in payload),
    )


def _is_abstract_class(cls: str, base_map: Dict[str, List[str]]) -> bool:
    """Abstract meta-classes are marked two ways in this codebase: `ABC` in the
    base list, and a `if type(self) is <Cls>: raise TypeError` guard in `__init__`
    (the guard is what actually blocks instantiation)."""
    if "ABC" in base_map.get(cls, ()):
        return True
    return cls in _guarded_abstract_classes()


@_cached_arg("concrete_subtypes")
def _concrete_subtypes_cached(cls: str, base_items: Tuple[Tuple[str, Tuple[str, ...]], ...]) -> Tuple[str, ...]:
    """Every model class that derives from `cls` and is itself instantiable.

    An abstract family root (`AttributeTailoring`, `ClassTailoring`, …) is never
    constructed — the reader/writer dispatch on its concrete subtypes. A subtype
    counts as concrete when it does not derive from `ABC` and does not declare
    itself abstract through the `if type(self) is X: raise TypeError` guard the
    model uses for abstract meta-classes."""
    base_map = {k: list(v) for k, v in base_items}
    out: List[str] = []
    for sub in base_map:
        if sub == cls or cls not in _all_bases(sub, base_map):
            continue
        if _is_abstract_class(sub, base_map):
            continue
        out.append(sub)
    return tuple(out)


def _concrete_subtypes(cls: str, base_map: Dict[str, List[str]]) -> List[str]:
    return list(_concrete_subtypes_cached(cls, tuple(sorted((k, tuple(v)) for k, v in base_map.items()))))
    return False


def _check_create_shape(rep: Report, members: Dict[str, Set[str]], base_map: Dict[str, List[str]]) -> None:
    bad: List[str] = []
    for m, accs in sorted(members.items()):
        if not _has_short_name(m, base_map):
            continue
        if any(a.startswith("create") for a in accs):
            continue
        # An abstract family root (`AttributeTailoring`, `ClassTailoring`,
        # `TimingClock`, …) is never instantiated, so it needs no factory of
        # its own — Rule 0001.6 gives it one `createXxx<Subtype>(short_name)`
        # factory per concrete subtype instead, and the class's own `create*`
        # factories ARE those per-subtype factories.
        if _is_abstract_class(m, base_map) and any(a.startswith("create") for a in _own_create_factories(members)):
            continue
        non_create = sorted(a for a in accs if a.startswith(("add", "set")))
        if non_create:
            bad.append("%s via %s" % (m, "/".join(non_create[:3])))
    if bad:
        rep.warn(
            "CREATE",
            "Referrable child class(es) reached without a `createXxx(short_name)` factory — use create + get, not add/set (Rule 0001.6): %s" % ", ".join(bad[:6]),
        )


def _own_create_factories(members: Dict[str, Set[str]]) -> Set[str]:
    """Every `create*` accessor the class exposes for its own members."""
    out: Set[str] = set()
    for accs in members.values():
        out |= {a for a in accs if a.startswith("create")}
    return out


def check_members(rep: Report, cls: str, node: ast.ClassDef, enum: bool) -> None:
    """Rule 0001.7, mechanical: a shared helper's existence is not evidence an
    aggregator calls it. Every aggregated member class's reader/writer helper must
    be reachable from the class's own reader/writer entry point — the same
    confirmed-vs-guessed entry-point semantics as BASE, at the deeper dispatch
    nesting members legitimately use.

    Reader-side coverage accepts helper dispatch OR inline construction (the
    parser calling the model's `create<Member>` factory or constructing the member
    directly). Writer-side inline emission is mechanically invisible — getters
    carry no member name — so a writer FAIL is a hand-verify prompt, exactly like
    BASE's indirect-reach warnings."""
    base_map = _model_base_map()
    if enum or _is_value_carried(cls, base_map):
        rep.ok("MEMBER", "value-carried type — serialized as text/attribute value, no member dispatch of its own")
        return
    members = _member_candidates(node, base_map)
    if not members:
        rep.ok("MEMBER", "no aggregated member classes")
        return
    _check_create_shape(rep, members, base_map)
    pcalls = collect_calls(PARSER)
    wcalls = _writer_calls()
    if not pcalls or not wcalls:
        rep.warn("MEMBER", "parser/writer source not found — skipped")
        return
    known_r = known_helper_names(PARSER, ABSTRACT_PARSER)
    known_w = known_helper_names(WRITER, BASE_WRITER_R4X, BASE_WRITER_LEGACY, ABSTRACT_WRITER)
    confirmed_r = [f for f in ("read" + cls, "get" + cls) if f in pcalls]
    confirmed_w = [f for f in ("write" + cls, "set" + cls) if f in wcalls]
    r_pts = confirmed_r or _entry_points(pcalls, ("read" + cls, "get" + cls), (cls, "create" + cls, "get" + cls), cls)
    w_pts = confirmed_w or _entry_points(wcalls, ("write" + cls, "set" + cls), ("get" + cls, "set" + cls, "create" + cls), cls)

    for side, entry_pts, confirmed, known_fns, verb in (("parser", r_pts, confirmed_r, known_r, "reader"), ("writer", w_pts, confirmed_w, known_w, "writer")):
        have, lack = [], []
        for m, maccs in members.items():
            pref = "read" if side == "parser" else "write"
            alt = "get" if side == "parser" else "set"
            # Reader side: building the member inline is legitimate coverage too —
            # through the model's create factory (`documentation.createChapter`), by
            # constructing it directly (`AnyInstanceRef()`), or via the attribute's
            # mutators (`props.setCrcFlags`). Writer side: emission always goes
            # through a model accessor (`props.getCrcFlags()`, `getDataConstrRules`)
            # even when the element is emitted inline — those accessor names are the
            # evidence for otherwise-invisible inline emission.
            mutators = tuple(a for a in maccs if a.startswith(("set", "add"))) if side == "parser" else ()
            getters = tuple(a for a in maccs if a.startswith("get")) if side == "writer" else ()
            # The reader's own construction evidence for a member is the model's
            # `create*` factory (`config.createIdent(...)`) — the factory is named
            # after the ATTRIBUTE (`createIdent`), not always after the child type
            # (`createLinSlaveConfigIdent`), so the member's own factory names
            # are the evidence, not the type-derived guess.
            creators = tuple(a for a in maccs if a.startswith("create")) if side == "parser" else ()
            extra = ((m, "create" + m) + creators + mutators + getters) if side == "parser" else (mutators + getters)
            targets = {t for t in (pref + m, alt + m) + _MEMBER_ALIASES.get((side, m), ()) + extra if t in known_fns or t in extra}
            # An abstract family root (e.g. `AttributeTailoring`, `ClassTailoring`)
            # is never instantiated and never has a helper of its own — the
            # reader/writer dispatch on its CONCRETE subtypes instead
            # (`readPrimitiveAttributeTailoring`, `writeReferenceTailoring`, …).
            # Rule 0001.7's polymorphic-dispatch pattern: the family's dispatch
            # evidence is the subtype helper's, so the root inherits it.
            targets |= {pref + sub for sub in _concrete_subtypes(m, base_map) if pref + sub in known_fns}
            targets |= {alt + sub for sub in _concrete_subtypes(m, base_map) if alt + sub in known_fns}
            # A family root whose subtypes are reached through a shared
            # helper (`readClassTailoringContents` serves both class-tailoring
            # subtypes) has no per-subtype helper to inherit — the model's
            # per-subtype `create*` factory is the reader's dispatch evidence
            # (the reader calls `createAbstractClassTailoring(...)`), and the
            # writer reaches the family through the shared writer helper.
            if _is_abstract_class(m, base_map) and side == "parser":
                targets |= _own_create_factories(members)
            if not targets:
                lack.append(m)
            else:
                have.append((m, targets))
        if lack:
            rep.warn(
                "MEMBER",
                "%d aggregated member class(es) of %s own no %s helper — inline emission is legitimate (Rule 0025 naming); verify their attributes are covered: %s"
                % (len(lack), cls, verb, ", ".join(sorted(lack)[:6])),
            )
        if not entry_pts:
            rep.warn("MEMBER", "no %s entry point found for %s — cannot verify dispatch of %d member class(es): %s" % (verb, cls, len(have), ", ".join(sorted(m for m, _ in have)[:6])))
            continue
        if not have:
            rep.ok("MEMBER", "%s dispatch — no %s-helper members to verify (%d member(s) are inline-emitted or value-carried)" % (verb, verb, len(lack)))
            continue
        reached_direct: List[str] = []
        reached_indirect: List[str] = []
        missing: List[str] = []
        dormant: List[str] = []
        for m, targets in have:
            frozen = frozenset(targets)
            hit_fn = _reaches_any(side, entry_pts, set(targets), _MEMBER_REACH_DEPTH)
            if hit_fn is None:
                # The mixin capability is applied repo-wide in the model but the XSD
                # decides per class whether the element exists at all (Rule 0015) —
                # a missing dispatch on a group that lacks the element is a dormant
                # capability, warned not failed.
                if m == "VariationPoint" and _xsd_group_declares(cls, "VARIATION-POINT") in ("lacks", "unmapped"):
                    dormant.append(m)
                else:
                    missing.append(m)
            elif frozen & (collect_calls(PARSER) if side == "parser" else _writer_calls())[hit_fn]:
                reached_direct.append(m)
            else:
                reached_indirect.append(m)
        if dormant:
            rep.warn(
                "MEMBER",
                "%s does not dispatch %s (mixin capability) but the class's XSD group does not declare VARIATION-POINT / is unmapped — capability dormant, confirm the schema lookup: %s"
                % (verb, ", ".join(sorted(dormant)), cls),
            )
        if missing:
            detail = ", ".join(sorted(missing)[:8])
            if confirmed:
                rep.fail(
                    "MEMBER",
                    "%s entry point(s) %s never dispatch to %d aggregated member class helper(s): %s — the member's elements are silently dropped on round-trip (Rule 0001.7)"
                    % (verb, ", ".join(confirmed[:3]), len(missing), detail),
                )
            else:
                rep.warn(
                    "MEMBER",
                    "%s name-matched candidate(s) %s do not reach %d member helper(s): %s — confirm by hand that the aggregator dispatches them (Rule 0001.7)"
                    % (verb, ", ".join(entry_pts[:3]), len(missing), detail),
                )
            continue
        note = ", ".join(reached_direct[:6]) if reached_direct else ", ".join(reached_indirect[:6])
        shape = "directly" if reached_direct and not reached_indirect else ("indirectly (via shared helpers)" if reached_indirect and not reached_direct else "directly + indirectly")
        if len(have) - len(dormant) > 0:
            rep.ok("MEMBER", "%s dispatch reaches all %d aggregated member class helper(s) (%s): %s" % (verb, len(have) - len(dormant), shape, note))


_PATTERN_EXEMPT_CLASSES = frozenset({"Limit"})


_CLASS_CHECKLIST_INDEX: Optional[Dict[str, Tuple[str, str]]] = None


def _class_checklist_index() -> Dict[str, Tuple[str, str]]:
    """Map every model class with a parity checklist to (file, provenance marker).

    Per-module facts come from `_class_checklist_partial`, cached per file; the
    model tree is resolved against the project root, not the working directory."""
    global _CLASS_CHECKLIST_INDEX
    if _CLASS_CHECKLIST_INDEX is not None:
        return _CLASS_CHECKLIST_INDEX

    def fold(parts: Sequence[Tuple[str, list]]) -> Dict[str, Tuple[str, str]]:
        out: Dict[str, Tuple[str, str]] = {}
        for rel, payload in parts:
            for cls, marker in payload:
                out.setdefault(cls, (rel, marker))
        return out

    _CLASS_CHECKLIST_INDEX = _file_index("source", "class_checklists", _relative_rglob(MODELS_DIR), _class_checklist_partial, fold)
    return _CLASS_CHECKLIST_INDEX


def _class_checklist_partial(path: Path) -> List[list]:
    """One model module's [class, provenance marker] pairs for classes carrying a parity checklist with a `# Spec:` line."""
    out: List[list] = []
    cur: Optional[str] = None
    has_checklist = False
    has_spec = False
    marker = ""
    for line in read(_REPO_ROOT / path).splitlines():
        found = re.match(r"^class\s+(\w+)\b", line)
        if found:
            if cur is not None and has_checklist and has_spec:
                out.append([cur, marker])
            cur = found.group(1)
            has_checklist = False
            has_spec = False
            marker = ""
            continue
        if cur is None:
            continue
        if "method parity checklist" in line:
            has_checklist = True
        stripped = line.strip()
        if stripped.startswith("# Spec:"):
            has_spec = True
        if stripped.startswith(("# Spec verified:", "# XSD verified:")):
            marker = stripped
    if cur is not None and has_checklist and has_spec:
        out.append([cur, marker])
    return out


def check_dep_stamp(rep: Report, cls: str, enum: bool) -> None:
    if enum:
        rep.ok("DEP-STAMP", "enum — no member-type dependencies")
        return
    index = _class_checklist_index()
    deps: Dict[str, List[str]] = {}
    for pairs in (_model_class_stored().get(cls, ()), _model_class_accessors().get(cls, ())):
        for member_type, label in pairs:
            if member_type == cls or member_type not in index:
                continue
            deps.setdefault(member_type, [])
            if label not in deps[member_type]:
                deps[member_type].append(label)
    if not deps:
        rep.ok("DEP-STAMP", "no modeled checklist member-type dependencies")
        return
    missing = sorted(name for name in deps if not index[name][1])
    if missing:
        desc = ", ".join("%s (%s; used by %s)" % (name, index[name][0], "/".join(deps[name][:2])) for name in missing)
        rep.warn(
            "DEP-STAMP",
            "member-type dependency class(es) have no provenance marker: %s — queue dependency-first and sync before 9b, or record an explicit user deferral (Rule 0016.8)" % desc,
        )
        return
    rep.ok("DEP-STAMP", "member-type dependencies stamped (%s)" % ", ".join(sorted(deps)))


def check_pattern(rep: Report, node: ast.ClassDef) -> None:
    """Rule 0028, mechanical: an `ARLiteral` subclass whose docstring carries
    `xml.xsd.pattern=` must declare a `PATTERN` class attribute — a declared
    `PATTERN = None` does not count (the runtime check stays off), and classes
    outside the `ARLiteral` family (`Numerical`/`ARType` numerics, Rule 0028
    point 4) are not reported. `Limit` is exempt by name (Rule 0028 point 4,
    `+INF` real-world tolerance)."""
    doc = ast.get_docstring(node) or ""
    if "xml.xsd.pattern=" not in doc:
        return
    if node.name in _PATTERN_EXEMPT_CLASSES:
        return
    base_map = _model_base_map()
    if node.name in base_map:
        seen: Set[str] = {node.name}
        frontier = list(base_map[node.name])
        while frontier:
            b = frontier.pop(0)
            if b in seen:
                continue
            seen.add(b)
            frontier.extend(base_map.get(b, []))
        if "ARLiteral" not in seen:
            return
    for stmt in node.body:
        if isinstance(stmt, ast.Assign):
            names = [t.id for t in stmt.targets if isinstance(t, ast.Name)]
            value = stmt.value
        elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
            names = [stmt.target.id]
            value = stmt.value
        else:
            continue
        if "PATTERN" not in names:
            continue
        if value is None or (isinstance(value, ast.Constant) and value.value is None):
            continue
        return
    rep.warn(
        "PATTERN",
        "Rule 0028: docstring carries xml.xsd.pattern but no PATTERN attribute is declared — add the XSD-facet regex (an inherited attribute from a pattern-declaring base satisfies the rule; verify by hand) — Numerical/ARType numeric subclasses are exempt (Rule 0028 point 4): do not add PATTERN to them",
    )


# --------------------------------------------------------------------------- #
# driver
# --------------------------------------------------------------------------- #


def check_name(rep: Report, cls: str, node: ast.ClassDef, blk_lines: Sequence[str]) -> None:
    """Rule 0001.5 (name half): the spec `Attribute` base name must survive verbatim.

    `ROWS` compares the checklist against the source, `TREF` checks only the type
    of names already ending in `TRef`, and the annotation gate checks annotation
    *form* — so `firstElementIRefs` for spec `firstElementInstance` passes all of
    them. This is the only check that reads the spec's `Attribute` names.

    A FAIL needs a confident near-miss: a model field with the correct Kind
    suffix whose base is a truncated form of the spec base. Everything else
    (no readable rows, an `aggr`/`attr` plural difference, a reproduction table,
    a missing member with no near-miss) stays INFO so already-stamped classes
    are not broken by heuristic extraction.
    """
    if is_enum(node):
        return
    specs = [x for x in blk_lines if x.startswith("# Spec:")]
    if not specs:
        return
    rows: List[Tuple[str, str, str]] = []
    for spec in specs:
        if "xsd" in spec:
            continue
        m = _CITATION_RE.search(spec)
        if not m:
            continue
        platform, template, table_id = m.group(1), m.group(2), m.group(3)
        doc = f"AUTOSAR_{platform}_TPS_{template}" if platform else f"AUTOSAR_TPS_{template}"
        corpus = _corpus_of(doc, blk_lines, spec)
        captions = ((_spec_tables().get(corpus) or {}).get(doc) or {}).get(table_id) or []
        if captions and not any(cls.lower() in c.lower() or cls.lower().endswith(c.lower()) for c in captions):
            continue  # reproduction / recorded rename — CITATION already reports it
        rows.extend(_spec_attr_rows_for_doc(corpus, doc).get(table_id, []))
    if not rows:
        rep.info("NAME", "no readable `Attribute` rows for the cited table — member names verified by 9b eye check")
        return

    fields: Set[str] = set()
    for stmt in node.body:
        if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
            fields.add(stmt.target.id)
        elif isinstance(stmt, ast.FunctionDef) and stmt.name in ("__init__", "clear"):
            for n in ast.walk(stmt):
                if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Attribute) and isinstance(n.target.value, ast.Name) and n.target.value.id == "self":
                    fields.add(n.target.attr)
    have = {f.lower() for f in fields}

    matched = 0
    problems: List[Tuple[str, str, str, str]] = []
    unmatched: List[str] = []
    for name, mult, kind in rows:
        expected = _expected_spec_member(name, mult, kind)
        if expected is None:
            continue
        if expected.lower() in have:
            matched += 1
            continue
        suffixes = _KIND_SUFFIX.get(kind.lower())
        if suffixes is None:
            continue  # aggr/attr plural form is not mechanically decidable
        suffix = suffixes[1] if "*" in mult else suffixes[0]
        expected_base = expected[: -len(suffix)]
        near = [f for f in fields if f.lower().endswith(suffix.lower()) and f.lower() != expected.lower()]
        close = []
        for f in near:
            base = f[: -len(suffix)]
            b = base.lower()
            e = expected_base.lower()
            if len(b) >= 3 and (e.startswith(b) or e.endswith(b) or b in e):
                close.append(f)
        if len(close) == 1:
            problems.append((name, kind, expected, close[0]))
        else:
            unmatched.append(name)
    if problems:
        for name, kind, expected, found in problems:
            rep.fail(
                "NAME",
                "Rule 0001.5: spec `Attribute` `%s` (Kind `%s`) requires field `%s`, but the model has `%s` — the base name must be verbatim from the spec" % (name, kind, expected, found),
            )
    elif unmatched:
        rep.info("NAME", "%d spec member(s) have no mechanical name match (%s) — verify by hand" % (len(unmatched), ", ".join(unmatched[:5])))
    else:
        rep.ok("NAME", "all %d spec member names match model fields with Kind suffixes" % matched)


def check_tref(rep: Report, node: ast.ClassDef, text: str) -> None:
    if is_enum(node):
        return

    def ann_text(ann: ast.expr) -> str:
        seg = ast.get_source_segment(text, ann)
        if seg:
            return seg
        unparse = getattr(ast, "unparse", None)
        return unparse(ann) if unparse else ""

    def inner(ann: ast.expr) -> Tuple[str, Optional[str]]:
        s = ann_text(ann).strip().strip("'\"").replace("typing.", "")
        for prefix in ("Optional[", "List["):
            if s.startswith(prefix) and s.endswith("]"):
                return s[len(prefix) : -1].strip().strip("'\""), prefix[:-1]
        return s.strip("'\""), None

    def inspect(member: str, ann: ast.expr, where: str) -> None:
        if not (member.endswith("TRef") or member.endswith("TRefs")):
            return
        typ, container = inner(ann)
        expected = "List" if member.endswith("TRefs") else "Optional"
        if typ != "TRefType":
            rep.fail(
                "TREF",
                "`%s` is annotated `%s`; `%s` must use `TRefType` (Kind `tref`), not `%s`" % (where, ann_text(ann), member, typ),
            )
        elif container != expected:
            rep.warn(
                "TREF",
                "`%s` is annotated `%s`; expected `%s[TRefType]` for `%s`" % (where, ann_text(ann), expected, member),
            )

    for stmt in node.body:
        if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
            inspect(stmt.target.id, stmt.annotation, stmt.target.id)
        elif isinstance(stmt, ast.FunctionDef):
            if stmt.name in ("__init__", "clear"):
                for n in ast.walk(stmt):
                    if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Attribute) and isinstance(n.target.value, ast.Name) and n.target.value.id == "self":
                        inspect(n.target.attr, n.annotation, "self." + n.target.attr)
            if stmt.name.startswith("get") and stmt.returns is not None:
                inspect(stmt.name[3:4].lower() + stmt.name[4:], stmt.returns, stmt.name)
            if stmt.name.startswith("set") and len(stmt.args.args) >= 2 and stmt.args.args[1].annotation is not None:
                inspect(stmt.name[3:4].lower() + stmt.name[4:], stmt.args.args[1].annotation, stmt.name)


def _top_level_class_spans(source: str) -> List[Tuple[str, int, int]]:
    if not source.strip():
        return []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    return [(n.name, n.lineno, n.end_lineno or n.lineno) for n in tree.body if isinstance(n, ast.ClassDef)]


def _span_owner(spans: Sequence[Tuple[str, int, int]], line: int) -> Optional[str]:
    for name, start, end in spans:
        if start <= line <= end:
            return name
    return None


_SCOPE_HUNK_RE = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def _scope_violations(cls: str, diff_text: str, old_source: str, new_source: str) -> List[str]:
    """Other top-level classes touched in a model file's uncommitted diff.

    Added lines are mapped through the current file's AST spans; removed lines
    through the HEAD version's spans, so a file-wide citation rewrite cannot
    hide behind line shifts.
    """
    old_spans = _top_level_class_spans(old_source)
    new_spans = _top_level_class_spans(new_source)
    offenders: List[str] = []
    old_line = new_line = 0
    for raw in diff_text.splitlines():
        hunk = _SCOPE_HUNK_RE.match(raw)
        if hunk:
            old_line, new_line = int(hunk.group(1)), int(hunk.group(2))
            continue
        if raw.startswith(("+++", "---", "diff ", "index ", "\\")):
            continue
        if raw.startswith("+"):
            owner = _span_owner(new_spans, new_line)
            if owner is not None and owner != cls:
                offenders.append("%s (new line %d)" % (owner, new_line))
            new_line += 1
        elif raw.startswith("-"):
            owner = _span_owner(old_spans, old_line)
            if owner is not None and owner != cls:
                offenders.append("%s (old line %d)" % (owner, old_line))
            old_line += 1
        elif raw.startswith(" "):
            old_line += 1
            new_line += 1
    return list(dict.fromkeys(offenders))


@_cached_arg("changed_head_files")
def _changed_head_files() -> Optional[FrozenSet[str]]:
    """Repo-relative paths with uncommitted changes vs HEAD; None when git fails."""
    proc = subprocess.run(["git", "-C", str(_REPO_ROOT), "diff", "--name-only", "HEAD"], capture_output=True, text=True)
    return frozenset(proc.stdout.splitlines()) if proc.returncode == 0 else None


def check_scope(rep: Report, cls: str, path: Path) -> None:
    """Rule 0045: the target class's uncommitted model diff stays in its own block."""
    try:
        rel = path.resolve().relative_to(_REPO_ROOT.resolve()).as_posix()
    except ValueError:
        rep.ok("SCOPE", "source file is outside the repository — diff scope not applicable")
        return
    changed = _changed_head_files()
    if changed is None:
        rep.info("SCOPE", "git diff unavailable — verify commit scope by hand (9b eye check)")
        return
    if rel not in changed:
        rep.ok("SCOPE", "no uncommitted changes in shared model file")
        return
    proc = subprocess.run(
        ["git", "-C", str(_REPO_ROOT), "diff", "--no-color", "--unified=0", "HEAD", "--", rel],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        rep.info("SCOPE", "git diff unavailable — verify commit scope by hand (9b eye check)")
        return
    if not proc.stdout.strip():
        rep.ok("SCOPE", "no uncommitted changes in shared model file")
        return
    old = subprocess.run(["git", "-C", str(_REPO_ROOT), "show", "HEAD:" + rel], capture_output=True, text=True)
    new = path.read_text(encoding="utf-8")
    offenders = _scope_violations(cls, proc.stdout, old.stdout if old.returncode == 0 else "", new)
    if offenders:
        rep.fail(
            "SCOPE",
            "uncommitted change(s) in %s touch other class block(s): %s — revert those hunks; one class sync edits only %s's block (Rule 0045)" % (rel, ", ".join(offenders[:8]), cls),
        )
    else:
        rep.ok("SCOPE", "working-tree diff stays within %s's class block" % cls)


def audit_one(cls: str, path: Path) -> Report:
    rep = Report()
    try:
        text, lines, tree = parse_module(path)
    except SyntaxError as exc:
        rep.fail("PARSE", "cannot parse %s: %s" % (path, exc))
        return rep
    node = class_node(tree, cls)
    if node is None:
        rep.fail("FIND", "class %s not found in %s" % (cls, path))
        return rep
    start = class_start(lines, cls)
    end = class_end(lines, start)
    enum = is_enum(node)
    blk = collect_block(lines, cls)
    if blk is None:
        rep.fail("BLOCK", "no `# %s method parity checklist:` header in the class body" % cls)
        return rep
    _, _, blk_lines = blk
    global _CURRENT_RELEASE
    _CURRENT_RELEASE = _marker_release(blk_lines) or BASE_RELEASE
    check_scope(rep, cls, path)
    check_block(rep, cls, lines, start, end)
    check_rows(rep, cls, node, blk_lines)
    check_span(rep, cls, enum, blk_lines)
    check_stamp(rep, blk_lines)
    check_specline(rep, cls, blk_lines)
    check_citation(rep, cls, blk_lines)
    check_location(rep, cls, blk_lines, path)
    check_spec_base(rep, cls, blk_lines, enum)
    check_xsd_base(rep, cls, enum, blk_lines)
    check_docs(rep, node, blk_lines, enum)
    check_spacing(rep, lines, start, end)
    check_type_comments(rep, lines, start, end)
    check_doc_tail(rep, node, lines, start, end)
    check_base(rep, cls, node, enum)
    check_prefix(rep, cls, enum)
    check_pairing(rep, cls, enum)
    check_parent(rep, cls, enum)
    check_dispatch(rep, cls, enum)
    check_abs(rep, cls, enum)
    check_keyed(rep, cls, enum)
    check_keycount(rep, cls, enum)
    check_element_owner(rep, cls, enum)
    check_ref_list_helper(rep, cls, enum)
    check_write_order(rep, cls, enum, blk_lines)
    check_xsd_members(rep, cls, enum, blk_lines)
    check_xsd_removed(rep, cls, node, enum, blk_lines)
    check_ap_only(rep, cls, enum, blk_lines)
    check_version_override(rep, cls, enum, blk_lines)
    check_release_writer_groups(rep, cls, enum, blk_lines)
    check_writer_release_doc(rep, cls, enum, blk_lines)
    check_xsd_activation(rep, cls, enum, blk_lines)
    check_additive(rep, cls, enum, blk_lines)
    check_members(rep, cls, node, enum)
    check_dep_stamp(rep, cls, enum)
    check_name(rep, cls, node, blk_lines)
    check_tref(rep, node, text)
    check_pattern(rep, node)
    return rep


def iter_classes(path: Path) -> List[str]:
    try:
        tree = ast.parse(read(path))
    except SyntaxError:
        return []
    return [n.name for n in tree.body if isinstance(n, ast.ClassDef)]


SYMBOL = {"FAIL": "x", "WARN": "!", "INFO": "i", "ok": "."}
LEGEND = "  legend: " + ", ".join("%s = %s" % (symbol, level) for level, symbol in SYMBOL.items())


def configure_console() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(errors="replace")


def render(name: str, path: Path, rep: Report) -> str:
    out = ["%s  (%s)" % (name, path)]
    width = max((len(c) for _, c, _ in rep.rows), default=0)
    for lvl, code, msg in rep.rows:
        symbol = SYMBOL.get(lvl, "?")
        out.append(f"  {symbol} {code:<{width}} {msg}")
    n_fail = sum(1 for lvl, _, _ in rep.rows if lvl == "FAIL")
    n_warn = sum(1 for lvl, _, _ in rep.rows if lvl == "WARN")
    out.append("  => %s" % ("PASS" if not n_fail else "FAIL (%d failure(s))" % n_fail) + ("" if not n_warn else ", %d warning(s)" % n_warn))
    out.append(LEGEND)
    return "\n".join(out)


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("classes", nargs="*", help="class names to audit")
    ap.add_argument("--file", type=Path, help="restrict the source search to one file")
    ap.add_argument("--all", action="store_true", help="audit every class in the models tree")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--strict", action="store_true", help="treat any WARN as a failure (exit 1; required for batch/writer-resync commits)")
    ap.add_argument("--refresh", action="store_true", help="delete the persistent index cache (.cache/audit_class_cache.json) and rebuild it during this run")
    args = ap.parse_args(argv)

    if args.refresh:
        reset_caches()
        try:
            AUDIT_CACHE_FILE.unlink()
        except OSError:
            pass

    if not args.classes and not args.all and args.file is None:
        ap.error("give one or more class names, or --all, or --file")

    targets: List[Tuple[str, Path]] = resolve_targets(args.classes, args.file, args.all)
    if not targets:
        print("no matching class definitions found", file=sys.stderr)
        return 1

    results: Dict[str, object] = {}
    failed = 0
    with deferred_cache_writes():
        for cls, p in targets:
            rep = audit_one(cls, p)
            results[cls] = rep.as_dict()
            has_warnings = any(lvl == "WARN" for lvl, _, _ in rep.rows)
            if rep.failed or (args.strict and has_warnings):
                failed += 1
            if not args.json:
                print(render(cls, p, rep))
                print()
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print("audited %d class(es); %d with failures%s" % (len(targets), failed, " (--strict)" if args.strict else ""))
    return 1 if failed else 0


def _project_path(value: str) -> str:
    """A --file argument as the project-relative path the audit's relative constants expect."""
    path = Path(value)
    absolute = (path if path.is_absolute() else Path.cwd() / path).resolve()
    try:
        return str(absolute.relative_to(_REPO_ROOT.resolve()))
    except ValueError:
        return str(absolute)


def run_cli(argv: Optional[Sequence[str]] = None) -> int:
    """Command-line entry: the audit resolves `src/...` paths against the project root, so run from there."""
    args = list(sys.argv[1:] if argv is None else argv)
    for i, arg in enumerate(args):
        if arg == "--file" and i + 1 < len(args):
            args[i + 1] = _project_path(args[i + 1])
        elif arg.startswith("--file="):
            args[i] = "--file=" + _project_path(arg[len("--file=") :])
    os.chdir(str(_REPO_ROOT))
    return main(args)


if __name__ == "__main__":
    configure_console()
    sys.exit(run_cli())
