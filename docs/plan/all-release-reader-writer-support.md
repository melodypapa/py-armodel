# All-Release ARXML Reader/Writer Support — Plan

**Status:** PROPOSED 2026-12-18 — decisions recorded, not yet approved to implement.
**Prior blocker resolved:** the generator root-cause fix (choice → `xsd:group ref` members dropped
from version writers) shipped on main as `e2d7d3f32` ("stop release writers dropping legal
elements"); the whole-project review plan was deleted as completed (`0130b759e`). No regen blocker
remains.

## 1. Decisions (user-ruled 2026-12-17/18)

| # | Decision | Ruling |
| - | -------- | ------ |
| D1 | Writer-family base release | **Rebase onto R26-11** (newest). Base `ARXMLWriter`/`ARXMLParser` implement R26-11; `DEFAULT_RELEASE` flips to `R26-11` |
| D2 | Tier 1 scope | **Full writer support down through R3.x** (R3.0.0 → R26-11). R2.x = validate-only |
| D3 | Schema packaging | **One canonical variant per release** shipped |
| D4 | R25-11 canonical variant | **Plain `AUTOSAR_00054.xsd`** (matches schemas README, doc ID 230). All four variant filenames stay recognized by release sniffing |
| D5 | Class hierarchy | (REVISED 2026-12-18, user ruling: overridden methods shall be abstract) `AbstractARXMLWriter`/`AbstractARXMLParser` stay the ABC machinery parents; `ARXMLWriter` becomes `ABC` and declares the **union delta set** (every method overridden by any release) as `@abstractmethod`, keeping machinery + all-release-stable emission concrete; **each release child implements the full abstract set with the body derived from its own release XSD** — fragment duplication across releases is accepted and generator-owned. `ARXMLWriter()` direct instantiation raises → factory `release=None` returns `ARXMLWriterR26_11` explicitly. `ARXMLParser` stays concrete (no parser method is ever release-overridden); marker subclasses removed in Phase 3 |
| D6 | Supported set | (2026-12-18, user ruling: "only support the XSDs in the codebase") the registry contains **only releases whose XSD is vendored**; schemaless rows are removed (`4.1.0` dropped, `setARRelease` raises). R3.x rows were added for the vendored dirs only — releases 3.0.0/3.1/3.2 have no true vendored schema (their dirs repeated the line's latest patch) and stay unregistered until their real XSDs are vendored |

Documented consequence of D1: files saved without an explicit release round-trip through R26-11
emission; the default-ON XSD gate flags any tag illegal in R26-11. Unlabeled old files are
inherently ambiguous; users should `setARRelease` explicitly.

## 2. Current state (verified 2026-12-18)

- **Registry** `src/armodel/release.py`: 19 releases mapped (3.2.3, 4.0.3–4.4.0, R19-03 → R26-11).
  `RELEASES` / `release_index` / `schema_location_for_release` derive from the map.
  `schema_location_for_release` hardcodes the legacy namespace only for `"3.2.3"`.
- **Bundled schemas** `src/armodel/validation/schemas/`: 40 dirs / 230 MB. Variant duplication:
  R25-11 has 5 files (58 MB: plain/COMPACT/STRICT/STRICT_COMPACT/PRIMITIVE_TEST), R4.0.3 has 4
  (15 MB). R2.x-era dirs (R2.0, R2.1, R2.1.19, R2.1.20, ~0.7 MB) are NOT in the registry.
  Hash-sync test: `tests/test_armodel/validation/test_bundled_schemas.py`.
- **Factory** `src/armodel/arxml_io.py`: `_PARSERS`/`_WRITERS` map only `4.3.1` and `R23-11`.
  Unknown release → warning + base fallback (R23-11 behaviour). `sniff_release` matches the
  schemaLocation **basename only**; `release_from_schema_location` lowercases and matches last token.
- **Parser**: lenient union reader by design; `ARXMLParserR4_3_1`/`ARXMLParserR23_11` are empty
  factory markers. Reading is already multi-release.
- **Writer generator** `scripts/generate_version_writer_overrides.py`: hardcodes the pair
  `{R4.3.1, R23-11}` (`RELEASE_XSDS`, `overrides` dicts), **drop-only** (computes
  `base_emitted − target_legal`). Collector now recurses through sequences/choices/alls and group
  refs (`e2d7d3f32`). Escape hatches: `MANUAL_OVERRIDES`, `CLASS_GROUP_OVERRIDES`,
  `R4_ONLY_MEMBERS`.
- **Gates**: XSD validation default-ON in `ARXMLParser.load` + `ARXMLWriter.save`;
  enum gate `tests/test_armodel/test_enum_xsd_gate.py` unions **two** XSDs (R4.3.1 + R23-11) with
  `R23_11_ONLY_ENUMS` allowlist (68 entries). Model enums = union over release XSDs (sync skill
  Rule 0011).
- **Compression fact**: release XSDs compress ≈12:1 in the wheel (R23-11: 9.2 MB → 0.78 MB).

## 3. Target support matrix

| Tier | Releases | Reader | Writer | Validate |
| ---- | -------- | ------ | ------ | -------- |
| 1 | R3.0.0 → R26-11 (every registry release incl. new R3.x rows) | union parser (already) | generated per-release writer | release XSD, default-ON |
| 3 | R2.0, R2.1, R2.1.19, R2.1.20 | not wired (R2-era structure) | raises | standalone `ARXMLValidator` use |
| — | unknown release strings | warn | **raise** (no silent fallback) | n/a |

Scale note: Tier 1 ≈ 30+ releases. Patch releases within a minor line differ by tiny XSD diffs;
the generator detects zero-diff releases and emits **factory aliases** (e.g. `3.0.1`–`3.0.7` →
`ARXMLWriterR3_0_0`) instead of identical files. Expensive per-spec work (model-union audit) runs
per minor line, not per patch.

## 4. Design

### 4.1 Writer family

Class hierarchy (D5, revised per user ruling 2026-12-18: *methods overridden by children shall be
abstract; the actual implementation shall live in the children; fragment duplication accepted*):

```
AbstractARXMLWriter(ABC)        machinery only: options, save() pipeline, validation
  │                             gate invocation, namespace/schemaLocation, helpers
  └─ ARXMLWriter(ABC)           stable emission (concrete — no release ever overrides it)
      │                         + the UNION DELTA SET as @abstractmethod;
      │                         NOT directly instantiable
      ├─ ARXMLWriterR26_11      full implementation of the abstract set, body derived
      │                         from the R26-11 XSD
      ├─ ARXMLWriterR25_11      full implementation from the R25-11 XSD — identical
      │                         fragments are duplicated BY DESIGN
      └─ … one per Tier-1 release; factory aliases for zero-diff patch releases

AbstractARXMLParser(ABC)        machinery only
  └─ ARXMLParser                union reader for ALL releases (concrete — no parser
                                method is ever release-overridden); marker subclasses
                                (ARXMLParserR23_11 …) removed in Phase 3
```

Rulings:

- **Abstract set** = every emission method whose derived body differs between ANY two releases
  (the union of all per-release deltas). Machinery and methods identical in every release stay
  concrete in `ARXMLWriter` — otherwise Phase 3 would emit ~30 × 20k-line files.
- **Bodies derive from the release's own XSD** (legal members + target-release ordering), not
  from a base body ± delta math. The cross-release comparison only decides *which methods are
  abstract*; it no longer generates override bodies. This simplifies the generator: one
  body-emitter per release, no add/drop inversion.
- **Duplication is generator-owned.** Identical bodies across releases are expected; never
  hand-dedup them or hoist shared fragments into mixins/helpers — per-release explicitness is the
  point of D5. The per-release round-trip oracle stays the correctness net.
- **`ARXMLWriter()` direct instantiation raises** (`TypeError: abstract`). Factory `release=None`
  explicitly returns `ARXMLWriterR26_11` (D1 default); unknown release raises. All direct
  instantiation sites migrate in Phase 3 — including the round-trip battery, which builds base
  classes today (review finding F3: release writers never ran end-to-end; this fixes it).
- **Sanity gate (Phase 3 pre-step):** measure the abstract-set size before generating; expected
  low hundreds of methods (R4.3.1 needed ~130 deltas vs R23-11). If it exceeds ~2,000, stop and
  report — that would mean release drift is method-wide, not fragment-wide.
- Optional perf follow-up (P7): the ~1,100-branch `writeARPackageElement` isinstance chain could
  become an O(1) registry — out of scope unless profiling demands it.

- One `ARXMLWriter<Release>` subclass per Tier-1 release in
  `src/armodel/writer/arxml_writer_<release>.py` (existing naming ruling: release-suffix class
  names, `r`-prefixed lowercase modules — `arxml_writer_r24_11.py`, never `R2411`).
- Overrides relative to base are generated as two blocks per class:
  - **drop** (existing capability): base emits a tag the target XSD forbids → skip it;
  - **add** (NEW generator capability): target XSD legal tag the base never emits → emit it.
    Required for every release ≠ R26-11 (all older releases both gain and lose members vs newest).
  - **ordering**: emission order must follow the *target* release's group definition, not base's.
- `MANUAL_OVERRIDES` / `CLASS_GROUP_OVERRIDES` / `R4_ONLY_MEMBERS` generalize to per-release
  dicts (rename `R4_ONLY_MEMBERS` → `RELEASE_ONLY_MEMBERS`).
- Factory tables in `arxml_io.py` become generated output of the same run (release → class incl.
  aliases), so "add a release" = drop XSD into `autosar/<release>/xsd/` + one `release.py` line +
  regen.

### 4.2 Generator (N-way)

- `RELEASE_XSDS` → every Tier-1 release read from `autosar/<release>/xsd/<mapped file>`.
- One diff per release **vs base R26-11** (linear, no pairwise matrix).
- Zero-diff detection → alias rows in the factory table, no subclass file.
- `--check` gate stays in CI (`tests/test_scripts/test_generate_version_writer_overrides.py`),
  extended to all releases.
- Fold in P8 while touching the generator: move the `audit_class` import out of
  `.agents/skills/sync-autosar-class/` into `scripts/` (skill dir must not be load-bearing CI).

### 4.3 Reader & release sniffing

Three-tier resolution in `release_from_schema_location` (today: basename only):

1. **filename**: match any known basename incl. non-canonical variants (`AUTOSAR_00054_COMPACT.xsd`
   → `R25-11`) so wild files resolve even after variant cleanup;
2. **path**: basename matched anywhere inside the token, not just the exact last token;
3. **namespace fallback**: `targetNamespace` → minor line (`http://autosar.org/3.0.0`,
   `.../3.1.x`, `.../3.2.x`, R4 namespace). Verified: R3.0.x releases **share** ns `3.0.0`
   (R3.0.2 declares 3.0.0), so patch release stays ambiguous → default to the latest patch of the
   line + warning. (Verify the R3.1/R3.2 lines' shared namespaces from bundled XSDs in Phase 1.)
- `load()`/`save()` gain an explicit release override option
  (`options={"release": "4.2.2"}`) for files sniffing cannot resolve.
- `schema_location_for_release` generalizes from the single `"3.2.3"` special case to a
  per-line namespace map (LEGACY lines vs R4 namespace).

### 4.4 Model union (the heavy Tier-1-for-R3.x cost)

- Generalize Rule 0011 from enum literals to **classes and members**: per release XSD vs model,
  inventory (a) release-legal classes absent from the model, (b) release-legal members absent,
  (c) model members illegal in that release (writer drops handle these), (d) enum literal sets.
- New script `scripts/audit_release_union.py` (audit_class.py family) emits sync-todo rows under
  `docs/plan/sync-todo/`.
- **Corpora reality**: markdown spec corpora exist only for R3.2.3, R4.1.3, R4.2.1, R22-11,
  R23-11, R26-11 (+ ECUC). Other releases get **XSD-only sync** — members derived from XSD groups,
  `# Spec:` lines cite XSD type names; audit gates (SPEC-BASE, Rule 0001.x) need an XSD-only mode
  plus sync-skill rule amendments.
- R3.x-era shapes ride the union model (precedent: R3.2.3 `ConfigurationVariant` already modeled);
  the audit quantifies any deeper drift before sync work starts.

### 4.5 Gates & oracles

- **Per-release round-trip oracle (built BEFORE the base flip — Phase 2)**: construct a union-soup
  document (one instance of every ARElement with sentinel values) → save per release → validate
  against that release's bundled XSD → parse → compare. Mechanically catches generator drop/add/
  ordering errors without hand fixtures. Runs `slow`-marked in nightly/pre-merge; CI subset keeps
  runtime bounded. Starts RED for every release without a writer — that is the Phase 3 driver.
- **Enum gate** extends to the union over all Tier-1 XSDs; `R23_11_ONLY_ENUMS` becomes per-release
  `*_ONLY` lists.
- Full battery (`pytest tests/`, 26k+ tests) green between every regen batch.

### 4.6 Packaging (D3/D4)

- Delete non-canonical variants: R25-11 `{COMPACT, STRICT, STRICT_COMPACT, PRIMITIVE_TEST}`,
  R4.0.3 `{COMPACT, STRICT, STRICT_COMPACT}`. Keep canonical plain XSDs + R2.x dirs (Tier 3).
- Sniffing still recognizes deleted-variant basenames (4.3 tier 1).
- Rewrite the schemas README table; extend the hash-sync test to every bundled dir.
- Post-cleanup target: ≈110 MB installed / ≈10 MB wheel (measured 12:1 compression).

## 5. Phases

| Phase | Content | Shape |
| ----- | ------- | ----- |
| 1 | Registry + sniffing + packaging (R3.x rows, per-line namespaces, R25-11 plain flip, 3-tier sniff, release override option, variant cleanup) | mechanical, no emission change, one PR |
| 2 | Per-release round-trip oracle harness | RED for all but 4.3.1/R23-11; test-infra only |
| 3 | N-way generator + base flip to R26-11; `ARXMLWriter` → ABC with abstract union-delta set, per-release full implementations (D5 revised); measure abstract-set size FIRST (sanity gate); migrate direct-instantiation sites; factory generation (incl. parser mapping, marker-subclass removal); alias detection; P8 helper move | behavior change, single atomic PR, oracle GREEN per release |
| 4 | Model-union audit + R3.x fill (XSD-only mode, sync-todo rows, sync batches per minor line) | iterative sync work, several PRs |
| 5 | Docs: README multi-release section, changelog, release notes | docs PR |

Execution discipline: branch off main (never commit to `feature/sync-url-r26-11` — the user's
active corpus branch); run `git branch --show-current` before every commit; run the full battery
and `npm run lint` before each push.

## 6. Risks & open items

- R3.1.x / R3.2.x shared-namespace verification (R3.0.x confirmed shared) — Phase 1 task.
- STRICT-variant semantics: canonical validation uses plain; STRICT-produced files may be a strict
  subset — acceptable, documented.
- Gate runtime with 30+ XSD loads: memoize schema instances in the validator and the enum gate.
- R2.x stays genuinely unsupported for read/write (R2-era structure) — disclosed in README.
- The D1 flip changes behaviour of unlabeled-file round-trips — called out in changelog.
- Manual-override surface grows per release (today: 2 hand-written classes); audit each release's
  generator report during Phase 3 rather than deferring.

## 7. Implementer notes (known traps)

- Generator `_merge_imports` only adds imports — prune dead ones by hand after every regen, then
  re-run `--check`.
- `CLASS_GROUP_OVERRIDES` exists because wrapper-group matching false-positives
  (COMMUNICATION-CONTROLLER vs -CONTENT precedent, `e2d7d3f32`-era). Expect the same class of
  false positive per new release; verify each legit empty override before "fixing" it
  (`DiagnosticMemoryDestination` R4.3.1 `pass` was legal).
- Scripted regex edits: indent groups must be `[ ]+`, never `\s+` (past mid-file corruption).
- Python 3.8 typing only (`typing.Optional` / `typing.List`); black at 200; do not add comments;
  do not re-sort imports in `models/**`, parser, writer (ruff per-file ignores are intentional).
- Writer/parser naming: class `ARXMLWriterR24_11`, module `arxml_writer_r24_11.py`.
- Per D5: never hoist duplicated release bodies into shared helpers/mixins, and never hand-edit
  a generated release body — regen from the release XSD instead; the generator owns the
  duplication by design.
- Never bundle new-feature work into the user's in-flight sync branch; use worktrees for
  multi-PR phases.
