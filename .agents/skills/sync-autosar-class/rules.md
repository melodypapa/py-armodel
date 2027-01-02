# AUTOSAR Model Class Check Rules

Self-contained rule reference for syncing any AUTOSAR model class in py-armodel.
`ClassName` denotes the class under check:

- source: `src/armodel/models/M2/AUTOSARTemplates/<package>/<Pkg>.py`
  (leaf package → file named after the package tail; non-leaf package →
  `<package>/__init__.py`; never a class-named submodule — Rule 0007)
- mirrored test: `tests/test_armodel/models/M2/AUTOSARTemplates/<package>/test_<ClassName>.py`
- spec table: the class's attribute table, searched **newest corpus first** — every
  `autosar/<release>/markdown/*.md` present on disk (release order from
  `src/armodel/release.py`; `CP_TPS`/`FO_TPS` naming for R23-11 and later, pre-split
  `AUTOSAR_TPS_*` naming without a platform prefix for R4.3.1/R4.2.1/R4.1.3) with its
  sibling PDF in `autosar/<release>/pdf/`; a class with no table in the newest corpus
  falls back to the next older corpus (Rule 0016.3). **External PDF-only corpora count** —
  e.g. `../autosar_standard/Classic_Platform/Releases/<release>/01_Standard/*.pdf` when no
  `autosar/*/markdown` corpus carries the table (Rule 0016.3 step 6). XSD ground truth is
  the bundled `src/armodel/validation/schemas/<release>/<schema>.xsd` (release ↔ schema map in
  `src/armodel/release.py`). **All text** —
  `Note`, `Attribute`, `Base`, the `Table N.M` id, and the table name (from the markdown
  filename) — **is read from the markdown**; for a PDF-only corpus, read them from the
  PDF table itself. The **PDF is opened only for the page
  number** (`p.NN`), because the markdown carries no page numbers — look it up with the
  page-number script `python .agents/skills/sync-autosar-class/pdf_page.py <ClassName>`
  (`--pdf PATH` for a single PDF, `--root DIR` (repeatable) for external PDF corpora,
  `--table N.M` by table id, `--refresh` to rescan;
  Rule 0012.2.1). The script normalizes PDF ligatures (U+FB00–U+FB06) before matching
  captions; if it still reports no hit, run a direct pypdf caption scan before falling
  back to a markdown-line citation (Rule 0002).

**IDs:** rules carry contiguous 4-digit IDs (`Rule 0001` …). Each notes its former
number for traceability. The 9-step workflow in `SKILL.md` references these IDs.

**Source of truth:** the AUTOSAR PDF spec table. When the XSD disagrees with the PDF,
follow the PDF. AUTOSAR version **must** be set before parse or write — the class's
synced release, or the parser/writer base release (`DEFAULT_RELEASE`, today `R23-11`):
`AUTOSAR.getInstance().setARRelease('R23-11')`.

---

## Table of contents

Every rule and sub-rule heading below, in file order. Sub-rule numbers are written
as they appear in the headings (`1.1` and `16.1` are the short forms Rule 0001 and
Rule 0016 use).

- Rule 0001 — Spec Sync: 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.11
- Rule 0002 — Method Parity Checklist
- Rule 0003 — Type Hints
- Rule 0004 — Getter / Setter Behavior: Rule 0004.1
- Rule 0005 — Formatting
- Rule 0006 — Tests: 0006.1
- Rule 0007 — Package Location & File Shape
- Rule 0008 — Attribute Spacing
- Rule 0009 — Method Signatures
- Rule 0010 — Enums Inherit `AREnum`
- Rule 0011 — Enum Specification Sync
- Rule 0012 — Docstring & Comment Sync: 0012.1, 0012.2, 0012.2.5.3, 0012.3
- Rule 0013 — Reader / Writer Source Style: 0013.1, 0013.2, 0013.3
- Rule 0014 — Deviation Tracking
- Rule 0015 — XSD vs PDF/markdown attribute authority
- Rule 0016 — Class Closure & Spec Availability Discovery: 16.1, 16.2, 16.3, 16.4, 16.5, 16.6, 16.7, 16.8
- Rule 0017 — Per-class session loop, commit & completion: 17.1, 17.2, 17.3, 17.4, 17.5
- Rule 0018 — Step-level session todos: 18.1, 18.2, 18.3, 18.4
- Rule 0019 — Cross-release legacy attribute merge
- Rule 0020 — Variation point capability
- Rule 0021 — `<<atpMixedString>>` stereotype
- Rule 0022 — Member quota annotation gate
- Rule 0023 — Legacy checklist format
- Rule 0024 — The class checklist is one contiguous block above `__init__`
- Rule 0025 — Reader/writer base-helper symmetry
- Rule 0026 — The todo row is a claim; the source is the evidence
- Rule 0027 — The emitted XML must satisfy the XSD
- Rule 0028 — Constrained literal classes carry `PATTERN`
- Rule 0029 — Writer XML emission order must follow the XSD group sequence
- Rule 0030 — Version-deviation classes override the parser/writer: 30.1, 30.2, 30.3, 30.4, 30.5, 30.6
- Rule 0031 — Enum values are XSD tokens
- Rule 0032 — XSD member coverage (read + write)
- Rule 0033 — Reader/writer entry-point prefix matches its parameter shape
- Rule 0034 — Cross-side prefix parity
- Rule 0035 — Parser parent is the enclosing object
- Rule 0036 — Unsupported dispatch must be reported
- Rule 0037 — Keyed get/set reserved for no-SHORT-NAME classes whose tag varies
- Rule 0038 — Multi-tag SHORT-NAME classes: keyed writer + read<Cls>Content
- Rule 0039 — Release-writer placement ladder; factory code is dispatch truth: 39.1, 39.2, 39.3
- Rule 0040 — Adding a release writer: one registration chain, enforced by gates
- Rule 0041 — Overridden accessors declare the contract and raise: 41.1, 41.2
- Rule 0042 — The class checklist records the class's AUTOSAR release span: 42.1, 42.2
- Rule 0044 — XSD member status policy (`obsolete`, `removed`)
- Rule 0045 — Class-sync diff scope and strict writer-resync audit gate
- Rule 0046 — Element-level `write<Cls>` owns its class-named `ET.SubElement`

---

## Rule 0001 — Spec Sync *(formerly Rule 1)*

The class must reflect the AUTOSAR PDF specification for its attributes.

### 1.1 Attribute existence and element kind

- Every attribute in the class exists in its spec table (search the markdown for the
  class name). The class is the right kind of element: a spec table headed `Class`
  with `Attribute` rows → a model class with fields/accessors, **not** an enum. A table
  headed `Enumeration` with `Literal` rows → an `AREnum`. Check the header **and**
  column structure; the `Base` column alone does not decide enum vs class.
- A placeholder enum from an earlier stage that does not match its `Class` spec table is
  a Rule 0001 violation.

### 1.2 Base class and inheritance chain

- The spec `Base` column determines the Python base and constructor signature.
  `Referrable`/`Identifiable` in `Base` → inherit that and
  `__init__(self, parent, short_name)`. `ARObject` only (no `Referrable`/`Identifiable`)
  → `__init__(self)` with all fields defaulted.
- Inherit the **most-derived** model class in the `Base` chain as the direct parent
  (never a more general ancestor); when `Base` lists a sibling/mid-hierarchy abstract
  class, choose it over the ancestor it extends.
- `ARElement` in the `Base` chain → inherit `ARElement` (it is the most-derived model
  class); do not downgrade to `Identifiable` because a sibling was. The parser/writer
  need no extra handling (`readIdentifiable`/`writeIdentifiable` is shared).
- A `Base` row naming two parallel inheritance chains selects one role-matching branch
  (the abstract base the codebase already provides for the class's primary role); do not
  add the second chain via Python multiple inheritance.
- "`InstanceRef`"-named classes take their base from the spec `Base` column — the name
  and `context`/`target` shape do **not** justify a `RefType`/`AtpInstanceRef` base.
- **The schema is the second opinion on the base, and it is mechanical.** Every
  AUTOSAR complexType spells the inheritance chain out in its `xsd:sequence`:
  `AR:AR-OBJECT`, then one `xsd:group ref` per ancestor, closing with the class's own
  group. The model's direct base must be the class of the group right before the own
  group (`AR:AR-OBJECT` → `ARObject`). `audit_class.py XSD-BASE` compares exactly
  that, and it is the check that survives a citation the `SPEC-BASE` reader cannot
  resolve. The failure it caught (`EcucImplementationConfigurationClass`, 2026-12-13)
  is the dangerous shape: the class derived `EcucAbstractConfigurationClass` and let
  the two members live there, so `SPEC-BASE` (reading an older-corpus `Base` row that
  the resolver had mis-named) stayed INFO, `BASE` was satisfied by the model's own
  MRO, every round-trip passed — and the members sat one level away from the class
  the schema says owns them. When a table's `Base` row and the schema disagree, the
  schema wins the hierarchy question (it is what the parser/writer actually
  serialize); record the discrepancy as a deviation and say which side was followed.

### 1.3 Attribute-level completeness

- Every spec attribute maps to a field **plus** an accessor pair. The checklist (Rule
  0002) only tracks methods, so a class can be checklist-complete while missing
  accessors. For an `Identifiable` aggregator, a spec `*` `aggr` row still maps to its
  **own** typed list field (Rule 0004); the getter reads the field, not a
  `list(filter(isinstance, elements))` view of the registry.
- **XSD status `atp.Status="removed"` or `"obsolete"`** is governed by Rule 0044:
  a `removed` attribute is **not modeled** by default (a non-empty value is skipped
  silently — never emitted, no raise, no warning), and an `obsolete` attribute is
  written with a deduped release-bearing warning. Do **not** record
  `"deprecated (atp.Status=removed), not implemented"` as a
  blanket deviation.
- **The PDF is the source of truth for the attribute type.** When the parser/writer use
  a looser type than the PDF, upgrade them to the spec-typed helper (e.g.
  `getChildElementOptionalPositiveInteger`), the writer to `setChildElementOptional…`,
  and the field/getter/setter to `Optional[PositiveInteger]` — no deviation. Only when
  the XML form genuinely forces a different model type is a type deviation recorded.
- **No untyped accessors.** Every getter return and setter parameter must carry the
  concrete type. Field annotation, getter return, setter parameter, parser, and writer
  must all agree on the same type.
- **No fabricated attributes.** Every field must trace to a spec attribute. Three
  fabrication shapes, all fixed by **removing** the fabricated field(s) and adding the
  spec-synced replacement(s) — not by recording a deviation:
  1. *N:1 collapse* — one generic field stands in for several spec refs (e.g. one
     `AnyInstanceRef` for two mutually-exclusive refs) → N spec-synced fields, each
     with its concrete `RefType` + `Ref` suffix.
  2. *Shadowing rename* — an invented field name shadows a real spec attribute
     semantically → rename to the spec name **and** re-type to the spec primitive.
  3. *Whole-class stub* — every field fabricated; the class models none of its spec
     attributes → full rewrite from the spec table.
  Detector for shape 3: a class with no `# Spec:` line and no `# Spec verified:` marker
  (and a fully-`[ ]` checklist) has never had a field-to-spec pass; treat its entire
  field set as unverified. Exception: a class with **no own spec table** (attributes
  XSD-only, e.g. a concrete `<name>InstanceRef`) legitimately lacks these — excluded.
- **PDF-table omission vs fabricated API.** An attribute absent from the PDF
  `Attribute` column is **not** modeled, even when present in the XSD (with or without a
  documentation block, and no `atp.Status="removed"`) — the PDF/markdown attribute set is
  authoritative; see Rule 0015. Do **not** keep XSD-only attributes as a "rendering gap".
  A field with **no spec basis anywhere** is fabricated — **remove**. Grep the XSD to
  decide.
  *Stale-XSD caveat:* if the repo's XSD predates the class's verified release, an
  XSD-only attribute may be an upstream deletion (not a rendering gap) — leave it
  unmodeled when absent from all verified-release PDF renderings. "Deleted Constraints
  in R\<release\>" appendix rows are **not** attribute-removal signals (they drop
  *constraints*, not attributes). Integration fixtures are authoritative — if a fixture
  carries an element, keep round-tripping it. An XSD-only attribute a fixture carries
  therefore **stays modeled**, recorded as an accepted deviation (Rule 0015, fixture
  carve-out), subject to any `atp.Status` policy in Rule 0044.
- **Cross-table aggregation:** an attribute whose definition lives in another class's
  table (discoverable via that table's `Aggregated by` row) is a spec attribute of the
  aggregator like its own rows.
- **Inherited-attribute relocation (missing spec base class).** When the class's own spec
  table lists only a *subset* of its modeled fields, and the remaining fields come from a
  **separate spec table named in the `Base` column** (not an `Aggregated by` parent), those
  fields belong to a **base class that must exist as its own model class** — they are *not*
  owned by the subclass. This is the classic flattening deviation: the subclass re-declares
  inherited members as if they were its own. The fix is to **model the base class** (from its
  own spec table, with its own checklist + marker) and **relocate** the inherited members
  there, then strip them from the subclass so the subclass declares only its own attributes:
  1. Create the base class from its own `Table N.M` (e.g. `MixedContentForLongName`, Table
     4.9) — spec `Base` column decides its Python parent (often `ARObject`, possibly
     `ABC` if the spec marks it abstract; add the `type(self) is BaseClass: raise TypeError`
     guard like `LanguageSpecific`).
  2. Move each inherited field + accessor pair (in spec row order) into the base class;
     keep the verbatim `Note` comments/docstrings and the None-no-op setter behavior.
  3. Change the subclass `Base` to **multiple-inherit** the new base class **and** its other
     existing base(s), preserving MRO order (`Subclass(BaseClass, OtherBase)`). Verify the
     `__init__` chain via `super().__init__()` initializes every field exactly once.
  4. Reduce the subclass checklist (Rule 0002) to **only its own methods** (`__init__` +
     its own accessors); the relocated members are tracked by the base class's own checklist.
  5. The subclass keeps its `# Spec verified:` marker only if **its own** table is fully
     synced; the base class gets its own marker. Reader/writer dispatch is unchanged — they
     reference the subclass by name and reach inherited members through inheritance, so no
     parser/writer edit is needed (re-run the round-trip to confirm).
  - **Detector:** the subclass spec table's `Attribute` column has fewer rows than the
    subclass has fields. Grep the `Base` column for a named class; if that class's table
    holds the "missing" rows, it is a flattening deviation, **not** a legitimate
    cross-table aggregation. A fully-`[x]` checklist + clean round-trip **will not** catch
    this (the checklist only lists the subclass's own methods) — the field-to-spec
    cross-check (Rule 0002, both directions) is the gate. See `LLongName` (Table 4.7 owns
    only `blueprintValue`; `e/ie/sub/sup/tt` belong to `MixedContentForLongName` Table 4.9).
- **Read-only derived convenience property** (`@property`, no backing field, no setter,
  e.g. a ms value derived from a `TimeValue`) is **kept**, not fabricated — give it a
  checklist row, test it, and record it as an "added convenience property".

### 1.4 Multiplicity

The spec `Mult.` column decides the Python shape — and the **type annotations must
match it exactly** (field, getter return, setter parameter, and parser/writer helper
all agree; Rule 0001.3). Do not stop at the field default:

- `*` (or any bounded many like `0..2`) → `List[T]` field (default `[]`) with plural
  accessors (`getXxxs`/`addXxx`); `getXxxs() -> List[T]`, `addXxx(value: T)`.
- `0..1` **or `1`** → **optional single**: the field, the getter return, **and** the
  setter parameter must ALL be annotated `Optional[T]` (default `None`) — not bare `T`.
  A multiplicity-1 (`1`) attribute is modeled the **same** way as `0..1`: the field is
  `Optional[T] = None` so the in-memory object can exist unset and the None-no-op setter
  of Rule 0004 applies. Only the many (`*`) shape differs (`List[T]`).
  ```python
  self.regularExpression: Optional[RegularExpression] = None

  def getRegularExpression(self) -> Optional[RegularExpression]:
      return self.regularExpression

  def setRegularExpression(self, value: Optional[RegularExpression]) -> RegularExpression:
      if value is not None:
          self.regularExpression = value
      return self
  ```
  A bare `self.x: T = None` (or `getXxx(self) -> T` / `setXxx(self, value: T)`) is a
  Rule 1.4 violation even if the field defaults to `None` and the tests pass. The
  parser/writer helpers stay optional-typed too (`getChildElementOptional…` /
  `setChildElementOptional…`), so a bare-`T` annotation on any one of them is drift.
  Because tests/black/ruff do **not** catch a bare-`T` single-valued (`0..1`/`1`)
  annotation (the value is still `None` at runtime), re-verify annotations against the
  `Mult.` column as part of the Step 9b field-to-spec cross-check — a class whose
  single-valued (`0..1`/`1`) fields were written in an earlier release often carries
  bare `T`; fix them rather than re-stamping over them.
- A spec-`*` member whose **name is singular** still maps to a **plural** Python list
  field + plural accessors (`revisionLabel` `*` → `revisionLabels` +
  `addRevisionLabel`/`getRevisionLabels`). The per-item XML element keeps the singular
  form; pluralization lives only in Python naming.
- A `type (spec many vs py single)` (or reverse) deviation row is a **to-fix**, not an
  accepted deviation — convert the field/accessors to the list shape, add the
  wrapper-element parser/writer (1.7), update tests, and **remove** the row. A
  `type (spec many vs py single)` whose "many" came from the XSD (PDF Mult `0..1`) is a
  stale row to remove — the single-field model is PDF-correct.

### 1.5 Naming

- Kind suffix: `ref` → `Ref`/`Refs`, `tref` → `TRef`/`TRefs`, `iref` → `IRef`/`IRefs`.
  Each Kind also fixes the element type: `ref` → `RefType`, `tref` → `TRefType`
  (`Optional[TRefType]` for a single value, `List[TRefType]` for a many — **never**
  `RefType`), and `iref` → a concrete `<name>InstanceRef` class (the list annotation is
  that class, **not** `RefType`). Within a `<name>InstanceRef` class, the inner
  attributes are ordinary Kind `ref` rows → `Optional[RefType]` with the plain `Ref`
  suffix appended to the full camelCase name. `audit_class.py`'s `TREF` check fails a
  `…TRef`/`…TRefs` member or accessor typed `RefType` (or any other element type) and
  warns when the `Optional`/`List` container does not match the suffix.
- The field **base name** comes **verbatim** from the spec `Attribute` column; the Kind
  suffix is appended to that exact base. An already-plural base keeps its plural form
  (`measurableSystemConstantValues` → `…ValuesRefs`). A name mismatch is fixed by
  **renaming** (field + accessors + checklist + consumers), never recorded as a
  `naming` deviation — remove the row once renamed.

### 1.6 `createXxx` vs `setXxx` (does the child have a short name?)

- **The test is the child's short name, not the accessor's convenience.** If the
  aggregated child's model class reaches `Referrable` — directly or through
  `Identifiable`, `MultilanguageReferrable`, `ARElement`, `PackageableElement`, i.e.
  `Referrable in Child.__mro__` — the parent exposes `createXxx(short_name)` +
  `getXxxs()`. If the child has no short name (plain `ARObject`/value object) →
  `setXxx` (`0..1`) or `addXxx(value)` (`*`).
- **Run the MRO check; do not eyeball the spec Base row.** The Base row is the
  authority for *why* (it must list `Referrable`), but the runtime class catches
  inheritance through an intermediate the row names instead (e.g.
  `MultilanguageReferrable`):
  ```python
  from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Referrable
  from armodel.models... import Child
  assert issubclass(Child, Referrable)   # True → createXxx(short_name) + getXxxs()
  ```
  `audit_class.py` reports a `CREATE` warning for a `Referrable` child reached
  through `addXxx`/`setXxx` with no `createXxx` factory. The check matches both
  **typed** accessors (`_model_class_accessors`) and **untyped legacy** own-class
  accessors by name against the stored member caps — a stamped class with
  `setFigureCaption(self, value)` (no annotations) used to slip past `CREATE`
  even though Rule 0003 requires annotations, so a `# Spec verified:` marker is
  no evidence that every `Referrable` child has a `createXxx` factory. Regression
  tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_create.py`.
- A working `setXxx`/`getXxx` pair for a `0..1` `Referrable` child is a **violation
  even when implemented/tested** — migrate to `createXxx(short_name)` + `getXxx()`.
- For a `*` non-Identifiable child: `addXxx(value)` + `getXxxs()` — do **not** invent a
  `createXxx(short_name)` factory (no short name to duplicate-check) and do **not**
  invent a no-arg `createXxx()` (the parser instantiates and hands to `addXxx`).
- An **abstract aggregated child** gets one `createXxx<Subtype>(short_name)` factory per
  concrete subtype (the abstract type is not instantiable); for `0..1` each assigns the
  single field, for `*` each appends. The parser dispatches on the XSD child tag, the
  writer on `isinstance`.
- An already-synced sibling in the wrong shape is a prior deviation, not a template —
  the shape rule wins; record the sibling to reconcile later.
- A factory named after the child type does **not** make a `*` member "missing": for
  `ClientServerInterface.possibleError` (type `ApplicationError`), `createApplicationError`
  is the factory, `getPossibleErrors` is the getter — a `missing` row for `possibleError`
  is stale; remove it.
- **Regression (DefItem/DefList, 2026-10-21):** `DefList.defItem` (1..*, aggr) has
  `DefItem` with Base `ARObject, DocumentViewSelectable, MultilanguageReferrable,
  Paginateable, Referrable` — `issubclass(DefItem, Referrable)` is `True`, so
  `DefList` must expose `createDefItem(short_name)` + `getDefItems()`, not
  `addDefItem(value)`. The old shape passed every model/round-trip test, which is
  exactly why the check must be the child class's MRO, not the test suite. Reader
  side: `def_list.createDefItem(getShortName(element))` then
  `readDefItem(element, def_item)` — never `DefItem(...)` + `addDefItem(...)`;
  writer side: `writeDefItem` reads `getDefItems()`. Pair names follow Rule 0013.2
  (`readDefItem`/`writeDefItem`, `readDefList`/`writeDefList`).

### 1.7 Reader (parser) and writer coverage

- Every implemented attribute must be covered by **both** the reader and the writer; an
  attribute with field + accessors but no reader/writer element is silently dropped on
  round-trip. The checklist (Rule 0002) is **blind** to this — verify by grepping the
  reader and writer for each field's XML tag. A shared `readXxx`/`writeXxx` helper's
  existence is **not** evidence a given aggregator calls it — grep each aggregator.
  **Mechanical (MEMBER):** `audit_class.py` derives each class's aggregated member
  classes from its model AST — `__init__`/`clear` annotated members, `createXxx`
  return types, and base-chain class-level members (the Rule 0020/0021 mixin pattern,
  e.g. `VariationPointCapable.variationPoint`) — filtering out value-carried types
  (`ARLiteral`/`AREnum`/`ARType` families and `RefType`), then verifies the class's
  reader entry point reaches `read<Member>`/`get<Member>` and the writer reaches
  `write<Member>`/`set<Member>` (same confirmed-vs-guessed entry-point semantics as
  Rule 0025). A confirmed entry point that reaches no helper for a member is a FAIL;
  a member with no helper of its own (legitimate inline emission) warns. This is what
  catches the `BswVariableAccess` shape: the class mixed in `VariationPointCapable`,
  the XSD group declared `VARIATION-POINT`, and neither reader nor writer ever
  dispatched it — while every checklist row read `[x]`.
- **Polymorphic dispatch (five-place pattern):** a concrete subtype of an abstract base
  needs (a) the subtype class, (b) the aggregator's `createXxx`/`getXxxs` + checklist
  rows, (c) the reader dispatch branch, (d) the writer dispatch branch, (e) reader
  **and** writer dispatch tests. A top-level package element (`Aggregated by:
  ARPackage.element`) applies the same pattern with `ARPackage` as aggregator. Dispatch
  **nests** — a subtype that itself aggregates is its own dispatcher.
- A concrete `<name>InstanceRef` subclass is polymorphic like any subtype: needs a
  reader `readXxx`/`getXxxIRef` branch + writer branch + dispatch tests. Inner
  `atpAbstract` attributes are concretized by subclasses; `atpDerived` inner attributes
  have no XML element (exempt).
- **Typed vs polymorphic iref shape.** A fixed-concrete iref (XSD element `type` is the
  `<name>InstanceRef` class) is read/written **flat** — inner refs directly under the
  attribute-named element, no nested wrapper, no flat-ref text. Polymorphic irefs
  (choice of subtype elements) use the nested wrapper. Mixing the shapes silently drops
  inner refs on round-trip.
- **Exception:** an `atpDerived` attribute has no XML element — no reader/writer
  coverage, but still a field + accessor pair; record `atpDerived`.
- **Wrapper-element lists.** A spec-`*` attribute whose items live in a wrapper element
  (`<REVISION-LABELS><REVISION-LABEL>`) → the field is the flat list, no model field for
  the wrapper. Reader: iterate `WRAPPER/ITEM` and `addXxx` each; writer: emit the
  wrapper **only when non-empty**, one item per entry. The item tag is XSD-driven (may
  be the type's element name, a `<NAME>-REF-CONDITIONAL`, or `<BASE>-IREF` for iref
  wrappers) — read it from the XSD, do not derive by rule of thumb.
- **`atpVariation`** classes wrap attributes in `VARIANTS/CONDITIONAL`; read/write the
  conditional transparently into the owning object (no separate Conditional model).
  Attribute-level `atpVariation` flattens to a plain wrapper list, **not**
  `VARIANTS/CONDITIONAL`.
- **Identity-only child serialization** (a not-yet-synced child) is debt: a synced
  model whose aggregator still emits an empty item element is a Rule 1.7 violation; when
  the child's sync lands, replace the placeholder with a real `readXxx`/`writeXxx`
  in the same change, and assert the child's field values in the round-trip test.
- **Aggregator sequenced after the child:** an aggregator with zero serialization whose
  only child is unsynced defers its own reader/writer coverage (recorded as pending),
  while its **model** is fully synced in the meantime. This exception does not apply to
  an abstract XML-bearing base: that base still owns reusable reader/writer helpers under
  the Abstract XML-bearing bases rule below; only effective subclass coverage waits for
  the concrete child.
- A shared `readXxx`/`writeXxx` that calls `readIdentifiable`/`writeIdentifiable` is not
  reusable by every sibling subtype — check the subtype's own XSD complexType; a
  non-`Referrable` subtype must call `readARObjectAttributes`/`writeARObjectAttributes`
  and may need a companion `<Name>Ident` (`IdentCaption`) class as its reference target.
- **Inherited base attributes** must trace to an element in the subtype's effective
  element set, not just to the model field — grep the base **and** subtype reader/writer
  for the element tag; an inherited attribute with an XSD element but no reader/writer is
  dropped on round-trip.
- **Abstract XML-bearing bases own reusable helpers.** If an abstract class has spec
  attributes serialized through concrete subclasses, Steps 5/6 are not N/A merely
  because the base has no standalone element. The abstract class must provide named
  reusable `read<ClassName>`/`write<ClassName>` helpers for its own XML group, and
  concrete subclasses must call them. Only an abstract class with no own XML-bearing
  attributes may use the standalone N/A exception.

### 1.8 Cross-package types

- A field whose type lives in a different package that imports back → import it for
  real at the BOTTOM of the module (cycle-breaker, `# noqa: E402` — see Rule 0005) and
  annotate with the bare type name (do **not** quote it, Rule 0003). Do NOT reach for a
  `TYPE_CHECKING`-only import: the name must exist at runtime for the `get_type_hints`
  pin tests to pass on Python 3.8 (bpo-39291). The reader/writer may import it directly
  (they sit below the model graph).
- A shared spec enum used by classes in >1 package is defined once in the lowest common
  package (typically `CommonStructure`) and imported directly by consumers.

### 1.9 Deviations

- Intentional deviations are recorded in the deviation tracker (Rule 0014) with the
  reason (`PDF-only`, `deprecated, not implemented`, `atpDerived`, `added convenience
  property`, …).

### 1.10 Missing referenced classes — collect and report later *(formerly "implement first")*

- The class may reference other model classes (a `ref`/`tref`/`iref` target, an
  `<name>InstanceRef` element type, an aggregated child type, a `Base` parent/sibling, a
  shared enum, a primitive container type). When such a type is declared in the spec but
  does **not** exist in the codebase, **implement it first** per these rules (create it
  from its own spec table, mirroring siblings/abstract parent, give it a checklist,
  tests, reader/writer coverage), then type the referencing attribute against it.
- **Workflow relaxation:** in the 9-step workflow, do **not** block on this — collect
  the referenced non-existent classes and **report them later** (Step 8), use a
  placeholder, and switch to the real type when that class gets its own pass. Rule
  0001.10 remains the standard for the referenced class's own sync.
- A referenced class that **exists but is a stub** (no `# Spec:` line / marker, or
  fabricated fields) counts as missing — sync it in the same pass. The same applies to
  a referenced enum whose members don't match its `Enumeration` table. A stub can be a
  whole family (sync the transitive closure).
- A missing **primitive** has a `Primitive <Name>` table (not `Class`/`Enumeration`),
  possibly in a different PDF — implement it as an `ARLiteral` subclass.
- Exception: a class with no own spec table (XSD-only attributes) is **not** a stub.
- A placeholder substitute (`RefType` for a concrete class) is a last resort; record
  "class not yet implemented" and switch to the real type once implemented.

### 1.11 Member order follows the PDF

- **Two independent orders exist — never merge them:**
  1. **Class member order** (fields, accessor methods, checklist rows) follows the
     **markdown/PDF table's displayed row order** (top-to-bottom, page-by-page for
     split tables), taken exactly as rendered — **even when that rendered order is
     alphabetical or otherwise doesn't match `sequenceOffset`**. Do not "correct" the
     displayed order using `sequenceOffset` — `sequenceOffset` is not a signal for
     class member order at all.
  2. **Reader/writer XML element order** follows the XSD `sequenceOffset` order,
     independent of the Python member order above.
  Reordering class members to match `sequenceOffset` (because the markdown table
  looked alphabetical, e.g. a page-split table whose rows render as
  `appliesTo, conflicts, date, dependencies, description, importance, issuedBy,
  rationale, remark, supportingMaterial, testedItem, type, useCase`) is a **Rule
  0001.11 violation** — the markdown order is still the displayed order, alphabetical
  render or not.
- **Group accessors per attribute, in spec row order** — one attribute's accessor pair(s)
  are contiguous, then the next attribute's. Grouping by method kind (all `create*` then
  all `get*`) is a violation even when every method is present. `audit_class.py`'s `ROWS` check compares the
  checklist rows with the methods in source order; a set comparison would be
  order-blind.
- Within one attribute, pair order depends on accessor kind: scalar `getXxx`/`setXxx` →
  **getter first** (`getName`/`setName`); list/aggregated `addXxx`/`getXxxs` or
  `createXxx`/`getXxxs` → **mutator first** (`createOperation`/`getOperations`). The
  "getter first" rule applies only to the scalar shape.
- Page-split tables: displayed order is the concatenation of per-page row groups. A
  class rendered in >1 PDF: verify the order agrees across renderings. A polymorphic
  family can span PDFs — each subtype cites its **own** table.

---

## Rule 0002 — Method Parity Checklist *(formerly Rule 2)*

A comment block at the top of the class lists every method with six columns:
`impl`, `docstring`, `test`, `reader`, `writer`, `release`. The first five must be
`[x]` (`[—]` where no XML element applies); `release` records the AUTOSAR release whose
spec table supplied that row's text — the newest corpus carrying the table (today
`R23-11`, or a newer release such as `R26-11` once its markdown/PDF corpus is in
`autosar/`), an older fallback release for a Rule 0016.3 class (e.g. `R4.3.1`), and
per-row `<OLDER>` for attributes merged from an older corpus under
Rule 0019 (a class may then carry mixed per-row releases; see Rule 0019). A
**framework helper class** (no own spec table and no XSD group) may carry the
non-release token `framework`, but **only** on internal-member rows with no spec
counterpart; accessors implementing an associated spec class's attributes keep that
spec table's real release token — see the category below. The `# Spec:`
line and the method rows are written in **Step 7**; the `# Spec verified: <RELEASE>` marker is
added in **Step 9b** (after the user confirms every rule-compliance item) — never in
Step 7. The block's final form (marker present only once 9b has passed;
`<RELEASE>` = the release of the corpus the table came from):

```
# ClassName method parity checklist:
# Spec: AUTOSAR_<Platform>_TPS_<Template>.pdf, Table X.Y, p.NN
# Spec verified: <RELEASE>
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
# [x] createFoo    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
# [x] getFoos      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
# [x] setBar       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
# [x] getBar       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
```

**Multi-release checklist (per-member provenance).** The `release` column is
**member-scoped, not class-scoped**: each row records the corpus release whose spec
table supplied **that row's** verbatim `Note`/docstring text, so one checklist can
carry any number of distinct AUTOSAR releases across its rows (e.g. `R26-11`,
`R4.0.3`, `R2.0.3`, `R4.3.1` together — no limit to two, and no requirement that
all rows share the marker release). The rules that make a mixed checklist verifiable:

- **One `# Spec:` line per distinct release appearing in the rows**, newest first,
  in the unified form `# Spec: <RELEASE>/<pdf name>, Table N.M, p.NN (RELEASE)`
  (the older-corpus line may add a `legacy combine member` note). The first
  `# Spec:` line is the class's defining/newest carrying table — the line
  `CITATION`, `LOCATION` and `SPEC-BASE` verify against `cls`; every additional
  line is checked by `CITATION` too. `SPECLINE` accepts any count ≥ 1.
- **A single `# Spec verified: <PRIMARY>` marker**, where `<PRIMARY>` is the
  newest corpus carrying the class's own table (Rule 0016.3), placed immediately
  after the last `# Spec:` line (Rule 0012.1). The marker certifies the class's
  table; the per-row tokens certify each member's source corpus. Never stamp a
  release for a row whose text came from a different corpus, and never put
  `framework` on a spec-backed row.
- **Every member's docstring/inline comment must be verbatim from the corpus named
  on its row** (Rule 0012.2 applies per corpus, including `Tags:`/`Stereotypes:`
  tails). `# Releases:` (Rule 0042) is a separate concept: it states the XSD
  activation span of the class, not the set of corpus releases cited in the rows.
- **Rule 0019 is a specific multi-release case** (a legacy attribute **absent** from
  the target table but documented in an older corpus and kept for fixture round-trips,
  with a confirmed deviation); general per-member release provenance — where the
  member **is** in the target table and its verbatim `Note` is sourced from an older
  corpus — needs no Rule 0014 deviation because each member's `Note` traces verbatim
  to its cited corpus. Never mix releases to paper over a word-for-word `Note`
  mismatch — sync that member properly instead.

```
# ClassName method parity checklist:
# Spec: R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.14, p.72 (R26-11)
# Spec: R4.0.3/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.5, p.54 (R4.0.3)
# Spec: R2.0.3/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.2, p.41 (R2.0.3 legacy combine member)
# Spec verified: R26-11
# Releases: R2.0 - R26-11
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
# [x] getNewMember   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
# [x] setNewMember   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
# [x] getMiddle      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.0.3
# [x] setMiddle      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.0.3
# [x] getLegacy      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R2.0.3
# [x] setLegacy      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R2.0.3
```

**Older-corpus fallback class (no table in the newest corpus) — `# Spec verified: <OLDER>`.**
When the class has no `Class`/`Enumeration` table anywhere in the newest corpus but one
exists in an older corpus under `autosar/<OLDER>/markdown/` (Rule 0016.3 fallback — the
pre-split R4.x corpora use `AUTOSAR_TPS_*.md`, no platform prefix), sync it
**end-to-end against that older release**: read `Note`/`Attribute`/`Base` from its
markdown, take `p.NN` from the matching PDF, stamp `# Spec verified: <OLDER>`, and set
every row's `release` column to `<OLDER>`:

```
# CanTpChannelModeType method parity checklist:
# Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 6.200, p.389
# Spec verified: R4.3.1
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
# [x] setAddressingFormat [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# [x] getAddressingFormat [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
```

Checklists stamped before the `release` column existed are grandfathered until their
next sync/drift pass (Rule 0012.3), which adds it.

- **XSD-only class — `# XSD verified:` variant.** When a class's information exists
  **solely** in an XSD (no PDF/markdown `Class`/`Enumeration` table **in any corpus on
  disk** — neither a repo `autosar/<release>/markdown/` corpus nor an external PDF-only
  root such as `../autosar_standard/` — e.g. an Adaptive-Platform class such
  as `CAN-XL-PROPS` whose upstream document is outside every corpus, or a concrete
  `<name>InstanceRef` backed only by an XSD group), use `# XSD verified:
  <xsd-file>` **instead of** `# Spec verified: <RELEASE>`. The `# Spec:` line names
  the upstream document when known (`AUTOSAR_AP_TPS_SystemDesign (AdaptivePlatform)`)
  and — in place of a PDF page `p.NN` — cites the class's **XSD line number** (the
  `<xsd:complexType … name="…">` line, or the `<xsd:group …>` line for a group-only
  class; find it with `grep -n 'name="<CLASS-NAME>"'
  src/armodel/validation/schemas/<release>/<xsd-file>` — e.g. `src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd`).
  The marker records the XSD provenance where the stamp would go; method rows may be
  `[x]` once the class is fully synced from the XSD:

  ```
  # ClassName method parity checklist:
  # Spec: AUTOSAR_AP_TPS_SystemDesign (AdaptivePlatform), class CAN-XL-PROPS, AUTOSAR_00052.xsd line 16295 (XSD-only; no own table in repo corpus)
  # XSD verified: AUTOSAR_00052.xsd
  # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
  # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
  # [x] setFoo       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
  # [x] getFoo       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
  ```

  The `release` column carries the release of the XSD used — the schema filename maps
  back through `src/armodel/release.py` (`AUTOSAR_00052.xsd` → `R23-11`,
  `AUTOSAR_00044.xsd` → `R4.3.1`, `AUTOSAR_00055.xsd` → `R26-11`).

  `# XSD verified:` is used **only** when there is **no** PDF/markdown table in any
  corpus on disk (repo markdown corpora **or** external PDF-only roots); if a table
  exists, you MUST use `# Spec verified: <RELEASE>` (the PDF is authoritative,
  Rule 0015). **XSD-only provenance is provisional:** newly added corpora can
  supply a previously missing Class/Enumeration table, so at every 9a (and before
  stamping `# XSD verified:`) re-scan every `autosar/<release>/markdown/*.md`
  caption; `audit_class.py CITATION` FAILs a stale XSD-only claim or a
  `# Spec verified:` release older than the newest corpus carrying the table (Rule 0016.3).
  Worked case: `ComFindServiceGrant` was synced XSD-only on 2026-12-16; the R22-11
  adaptive corpus added on 2026-12-19 supplied `AUTOSAR_TPS_ManifestSpecification.pdf`
  Table 10.80 (p.480), so the marker had to be corrected to `# Spec verified: R22-11`
  with the PDF's verbatim `Tags:`/`Stereotypes:` tails. Before stamping
  `# XSD verified:`, **cross-check every attribute against the XSD first** — if any
  attribute cannot be resolved from the XSD, or conflicts with a PDF table, it is a
  deviation and the `XSD verified` marker is **withheld** (Rule 0001.9). `XSD verified`
  with no open deviation certifies the class is synced to the XSD to the same effect as
  `Spec verified` certifies a PDF-synced class.

- **Framework helper class — `# Framework:` + `# Framework verified:` variant.**
  A class with **no own `Class`/`Enumeration` table in any corpus on disk** and **no XSD
  group or complexType in any bundled schema** is a code-side framework helper (e.g.
  `AbstractAUTOSAR`, `AUTOSARDoc`). Such a class has **no own spec table to cite** — do
  **not** write a `# Spec:` line borrowed from an associated class's table (a suffix match
  like `AbstractAUTOSAR` → `AUTOSAR` is a false citation), do **not** stamp
  `# Spec verified:`, and do **not** claim a `# Releases:` span from a table that does
  not define it. Instead:
  - `# Framework:` states that the class has no own spec table or XSD group, names the
    associated spec class's table as the source of any spec-backed rows it implements
    (`cf. AUTOSAR, R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443`),
    explicitly **not** as this class's defining citation, and states that internal-member
    rows carry the `framework` token.
  - `# Framework verified: no own spec table` sits immediately after the `# Framework:`
    line (Rule 0012.1 placement) and is added in **Step 9b** after explicit user
    confirmation, in place of `# Spec verified:` / `# XSD verified:`. The value is never
    an AUTOSAR release token — it certifies framework completeness, not spec provenance.
  - **Two sections, in source order (Rule 0024):**
    1. **Spec-backed accessor rows** — accessors whose docstrings are verbatim `Note`s
       from the associated spec class's table (e.g. `getAdminData`/`setAdminData` for
       `adminData` in `AUTOSAR` Table E.1) keep that table's **real release token**
       (`R26-11`), verbatim Notes, and `reader [x]` on the mutator / `writer [x]` on the
       getter as called by the associated class's `read<Spec>`/`write<Spec>`. These are
       spec members; **never** tag them `framework`.
    2. **Internal-member rows** — members with no spec counterpart (constructor,
       `removeAdminData`, `reload`/`fullName`/`clear`, registry/lookup/UUID helpers,
       release/schema management) carry the literal `framework` (the non-release token
       reserved for this category) and `reader [—]` / `writer [—]`.
  - `framework` is **valid only** on internal-member rows of a framework helper class
    (and only when both `reader` and `writer` are `[—]`); every other row — and every
    row of a spec-table or XSD-only class — carries a real AUTOSAR release token
    (`audit_class.py ROWS` enforces both directions).

  ```
  # AbstractAUTOSAR method parity checklist:
  # Framework: no own spec table in any corpus and no XSD group; holds the four
  # attributes of AUTOSAR (cf. R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443
  # — not a defining table for this class). Accessors with verbatim Table E.1 Notes carry R26-11;
  # internal framework members carry `framework`.
  # Framework verified: no own spec table
  # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
  # [x] getAdminData    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
  # [x] setAdminData    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
  # [x] __init__        [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
  # [x] removeAdminData [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  framework
  ```

- **`reader [x]` on the mutator row** (`setXxx`/`addXxx`/`createXxx`) — the reader's
  `readXxx` populates the model via that method. **`writer [x]` on the getter row**
  (`getXxx`/`getXxxs`) — the writer's `writeXxx` reads via that method. **`[—]`** (N/A)
  for members with no XML element: `__init__`, `atpDerived` attributes, read-only
  convenience properties. The split matches how coverage is verified (grep the reader
  for the mutator call, the writer for the getter call) and closes the Rule 0001.7
  blind spot. The `__init__` row's `docstring` column marks the **class docstring** (the
  class-level `Note`) — `__init__` itself has no docstring (Rule 0012.2.4).
- The checklist covers every method 1:1 (no missing/extra); a `@property` counts as a
  method (needs a row + test). A commented-out member block is dead code — remove it.
- Every row fully `[x]` (impl **and** docstring **and** test **and** reader/writer as
  applicable); a `[ ]` whose obligation is actually done is stale — cross it. A row is
  `[x]` only when all obligations are complete and verified.
- Rows in **source order** matching the methods (Rule 0001.11).
- The `# Spec:` line names the correct PDF/table/page — the table name and the `Table
  N.M` id are read from the **markdown** of the class's corpus
  (`autosar/<release>/markdown/*.md`, newest corpus first; `CP_TPS`/`FO_TPS` naming
  for R23-11 and later); only the **`p.NN` page number** is read from the **PDF**
  (`autosar/<release>/pdf/`) — the markdown carries no page numbers. In
  `AUTOSAR_<Platform>_TPS_<Template>.pdf`, `<Platform>` is `CP` (Classic) or `FO`
  (Foundation), from the spec markdown filename (a Rule 0016.3 fallback sync reads an
  older pre-split corpus such as `autosar/R4.3.1/markdown|pdf/AUTOSAR_TPS_*.md`; those
  filenames carry no platform segment — `AUTOSAR_TPS_<Template>.pdf`). Cite the
  header-row page
  (where `Class <Name>` first appears), in format `Table X.Y, p.NN`. A class rendered in >1 PDF
  cites the PDF its sibling family uses. For the enum attribute type, cite the PDF that
  renders the enum's own `Enumeration` table (independent of the class's PDF). A class
  with members sourced from more than one corpus (Rule 0019 legacy merge, or the
  general multi-release per-member provenance above) carries **one `# Spec:` line
  per distinct release, newest first**, in the unified format `# Spec:
  <RELEASE>/<pdf name>, Table N.M, pages (RELEASE)` — e.g. `# Spec:
  R4.3.1/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.5, pp.54-55 (R4.3.1)`
  — in addition to the newest/target-release line; a checklist may cite three or
  more releases (e.g. `R26-11`, `R4.0.3`, `R2.0.3`).
- **PDF page check (mandatory before Step 7):** the `# Spec:` line carries `p.NN`
  whenever the class's caption exists in a bundled PDF — a markdown-line citation is
  valid **only** when the caption is genuinely absent. Run
  `python .agents/skills/sync-autosar-class/pdf_page.py <ClassName>` (`--pdf` for a
  single PDF, `--refresh` to rescan). The script normalizes typographic ligatures
  (U+FB00–U+FB06) extracted by pypdf: legacy PDFs such as
  `R3.2.3/AUTOSAR_ECU_Configuration.pdf` render `ConfigurationVariant` as
  `ConﬁgurationVariant`, which previously truncated the caption to `Con` and hid
  the page. If the script still reports `no spec table found`, run a direct caption
  scan (`[l for l in page.extract_text().splitlines() if "Table N.M" in l]`) on the
  candidate PDF before citing a markdown line. Example (R3.2.3 corpus — pre-split
  filename, no `CP_`/`FO_` segment):
  `# Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.11, p.56`.
- **Exception — no own spec table (XSD-only class):** a class whose attributes exist
  **only** in an XSD (no PDF/markdown table — e.g. a concrete `<name>InstanceRef`, or
  an Adaptive-Platform class such as `CAN-XL-PROPS` from `AUTOSAR_00052.xsd`) carries
  **no** `# Spec verified: <RELEASE>` marker. When the class is **fully synced from
  the XSD with no deviation**, record provenance with **`# XSD verified: <xsd-file>`**
  placed where the `# Spec verified:` stamp would go (and the `# Spec:` line names the
  XSD source); method rows may be `[x]` to reflect completed implementation. Rows stay
  all-`[ ]` only when the class has **not** yet been synced (no provenance recorded
  yet). `XSD verified` replaces `Spec verified` **only** when the class's information
  is XSD-exclusive — if a PDF/markdown table exists, use `# Spec verified:
  <RELEASE>` (PDF is authoritative, Rule 0015). An empty-attribute-rendering class
  (own table, all attrs inherited) is **not** this exception — it has the line, the
  `Spec verified` marker, and `[x]` rows for the methods it defines.
- **Exception — no own spec table and no XSD group (framework helper class):** a
  code-side framework helper with neither a PDF/markdown table nor an XSD group carries
  **`# Framework:` + `# Framework verified: no own spec table`**; spec-backed accessors
  implementing an associated spec class's attributes keep that table's real release token,
  and only internal-member rows carry `framework` — see the `# Framework:` variant above.
  It must **not** borrow a `# Spec:` citation from a related spec class's table (e.g.
  `AbstractAUTOSAR` cannot cite `AUTOSAR`'s Table E.1 as its own defining table), even
  when a suffix match passes `audit_class.py CITATION`.
- **Field-to-spec cross-check (both directions):** walk each model field → spec (catches
  fabricated fields) **and** each spec attr → code (catches missing). A tracker built
  only spec→code is not evidence of completeness. Strip suffixes, search the `Attribute`
  column + `Aggregated by` rows; if not found, grep the XSD (keep if present with docs,
  else remove). **When a field maps to a `Base`-column class's own table** (not an
  `Aggregated by` parent), it is an *inherited* member — see Rule 0001.3 relocation; it
  belongs on the base class, and the subclass's own table must still account for every
  field the subclass keeps (no net field loss after relocation).
- The checklist is method-only — it cannot detect fabricated attributes; the field-to-spec
  cross-check is the gate.

---

## Rule 0003 — Type Hints *(formerly Rule 3)*

Python 3.8-compatible: `Optional[T]` / `List[T]` / `Dict[K,V]` from `typing` — **never**
`T | None`, `list[…]`, `dict[…]` (runtime errors on 3.8–3.9) unless
`from __future__ import annotations`.

| kind | signature |
|---|---|
| list getter | `def getFoos(self) -> List[Foo]:` |
| single getter | `def getFoo(self) -> Optional[Foo]:` |
| setter | `def setFoo(self, value: Optional[Foo]) -> Foo:` |
| add | `def addFoo(self, value: Optional[Foo]) -> Foo:` |
| create | `def createFoo(self, short_name: str) -> Foo:` |

- **Annotations are bare names — never quoted strings, top-level OR nested.** Model
  modules use `from __future__ import annotations` (PEP 563), which stores a quoted
  annotation **verbatim, quotes included**: `-> "Foo"` survives as the string `"Foo"`, and
  `typing.get_type_hints()` on Python 3.8 returns an unresolved `ForwardRef` instead of
  the class (3.9+ double-resolves it in a second pass, masking the bug outside the 3.8
  CI job). A bare name is always safe at import time — PEP 563 defers evaluation, so it
  also works for classes defined later in the module. Quotes are forbidden EVERYWHERE in
  model annotations, including nested positions (`Optional["Foo"]`, `List["Foo"]`): the
  nested form broke the 3.8 CI job the same way as the top-level form.
- **A name used in a pinned annotation must exist in the defining module's RUNTIME
  globals.** `get_type_hints` resolves at call time, not import time: a
  `TYPE_CHECKING`-only import puts the name nowhere at runtime, and on Python 3.8
  (bpo-39291) `get_type_hints(fn, globalns=...)` IGNORES the caller-supplied namespace
  for functions — so no test-side injection can rescue it. When the real import is
  circular, place it at the BOTTOM of the module (runtime cycle-breaker, `# noqa: E402`;
  see Rule 0005) so the name is a module global once the module finishes loading. The
  model tests pin this with PLAIN calls: `typing.get_type_hints(cls.setXxx).get("return")
  is <ClassName>` must hold on every supported Python version — no `globalns` argument.
- Getters for collections return `List[T]`; getters that may return `None` return
  `Optional[T]`. Setters/adds declare `value` and return `ClassName` (bare — see the
  PEP 563 warning above). Factories accept
  `short_name: str` and return the concrete type. `Optional`/`List` imported from
  `typing`. `__init__` fields annotated, matching getter/setter type.
- **`__init__` members are PEP 526 annotated assignments with the spec `Note` above**
  (`self.foo: Optional[T] = None`, `self.foo: List[T] = []`) and the attribute's spec
  `Note` as the inline comment directly above the assignment. Do **not** write trailing
  `# type:` comments on a bare assignment (`self.foo = None  # type: Optional[T]` is the
  wrong form). The annotated member type must equal the getter return type
  (`Optional[T]` for maybe-`None` fields, `List[T]` for collections). Established
  pattern: `AbstractAccessPoint.returnValueProvision`,
  `RunnableEntity.arguments`.
- **No untyped accessors** — every getter return and setter parameter carries the
  concrete type even if the field is annotated.
- A `None`-defaulted single-valued field (`0..1` or `1`) is annotated `Optional[T]`,
  never bare `T = None`.
- **No looser-union coercion setters** — `value` is exactly the field type, never
  `Optional[Union[String, str]]` with an `isinstance` branch (dead convenience API that
  breaks the Rule 0004 None no-op). Callers construct typed primitives
  (`CseCodeType().setValue("100")`).

---

## Rule 0004 — Getter / Setter Behavior *(formerly Rule 4)*

- Setters return `self` (chaining). Setters/adds are **no-ops on `None`** — they must
  not overwrite or append `None` (parser helpers return `None` for missing elements).
  Validation setters run only for non-`None`. Getters return the field directly.
- `createXxx` returns the existing element when the short name already exists (no
  duplicate creation), else appends. In an `Identifiable` aggregator the check uses the
  `elements` registry (`IsElementExists`/`getElement`); in a plain `ARObject` aggregator
  it scans the owning field list. Exposing `createXxx` forces the child to be
  constructible as `Child(self, short_name)`.
- `createXxx(short_name)` for every child whose model MRO reaches `Referrable`
  (`issubclass(Child, Referrable)` — including `Identifiable`/`MultilanguageReferrable`);
  children with no short name use `setXxx`/`addXxx` (Rule 0001.6).
- **A spec-`*` aggregated attribute on an `Identifiable` aggregator is backed by a
  dedicated typed list field, not by filtering the `elements` registry.** Each spec `*`
  `aggr` row maps to its own field (`self.operations: List[ClientServerOperation] = []`),
  declared in `__init__` in spec row order with the spec `Note` as comment. `createXxx`
  appends to it **in addition to** `addElement`; `getXxxs()` returns the field **directly
  — never** `list(filter(isinstance, elements))`. Filtering the registry gives the
  attribute no model field (Rule 0001.3 fails) and discriminates by Python type rather
  than spec role. Established pattern: `ParameterInterface.parameters`,
  `ClientServerInterface.operations`/`possibleErrors`. The registry keeps the
  duplicate-detection job; only the getter reads the field.
- **An `Identifiable` aggregator that handles members *only* via the `elements` registry
  is a to-fix, not an accepted shape.** Tell-tale: a getter
  `list(filter(isinstance, elements))` (or `sorted(filter(...))`) for a spec `*` `aggr`
  attribute with no dedicated field. It survives a fully-`[x]` checklist and a passing
  round-trip — so do not treat those as evidence. Migrate per attribute: add the
  dedicated typed list field; make `createXxx` append after `addElement`; rewrite
  `getXxxs()` to `return self.<field>`; assert the `[]` default in the test. The
  reader/writer need no change. `ClientServerInterface` is the worked example; a
  fully-`[x]` sibling still in the old shape (e.g. `NvDataInterface.getNvDatas`) is a
  deviation to reconcile, not a pattern to copy.

### Rule 0004.1 — Abstract base + concrete subclass uniformity

Every setter across a base + subclass hierarchy guards with `if value is not None:`.
A `@property` setter is a setter too and must guard.

---

## Rule 0005 — Formatting *(formerly Rule 6)*

- All imports at the top (module docstring, then `from __future__`, then imports, then
  code — PEP 8 E402). One sanctioned exception: a BOTTOM-of-module runtime import that
  breaks a cycle for a name used in annotations (`# noqa: E402` + a comment naming the
  cycle) — required whenever a `get_type_hints` pin test must resolve that name on
  Python 3.8 (bpo-39291), where `TYPE_CHECKING`-only imports cannot work. Never move the
  cycle INTO the other module: if the imported-back package defines the name AFTER its
  own import of this module, move that import below the name's definition there too.
  `TYPE_CHECKING` remains available only for names no test ever resolves at runtime.
  `from __future__ import annotations` also resolves intra-module forward references (a
  class annotated with a type declared later in the same module).
- A blank line separates each attribute block (comment + assignment) in `__init__`.
- Black `line-length = 200` (`pyproject.toml`, `npm run black-check`); the 79-char limit
  is obsolete.
- No trailing whitespace (`W291`/`W293`), at most one blank line between definitions
  (`E303`). Two linters: `npm run flake8` (CI, syntax-only `E9/F63/F7/F82`) and
  `npm run ruff-check` (broader `E/F/W/I` from `pyproject.toml` `[tool.ruff]`, ignoring
  only `E501`) — ruff **enforces** `W291`/`W293`/`E303` and unused-import `F401` that
  flake8 leaves as warnings, so new/edited code must pass both `npm run ruff-check` and
  `npm run black-check`.
- No comments unless they carry spec information.

---

## Rule 0006 — Tests *(formerly Rule 7)*

Every method has coverage in the mirrored test file. TDD: **write the test first (Red),
then implement (Green)** — for the model (Step 2→3) and for the reader/writer (Step 5→6).

**Test placement & naming** — the Red test for each phase lives in a different folder:

| Phase | Folder | File ↔ test class |
|---|---|---|
| model (Step 2) | `tests/test_armodel/models/M2/AUTOSARTemplates/<package>/` | `test_<ClassName>.py` → `class Test<ClassName>`, pairs 1:1 with source `<ClassName>.py` |
| parser (Step 5) | `tests/test_armodel/parser/` | `test_*.py` → `class Test*`, organized by feature/handler (load with `ARXMLParser`, assert model fields) |
| writer (Step 5) | `tests/test_armodel/writer/` | `test_*.py` → `class Test*`, organized by feature (set → save → reload round-trip) |

- `test_initialization` asserts all `__init__` field defaults (`None`/`[]`).
- Abstract classes: test `__init__` defaults + base accessors through a concrete subclass
  (`test_<name>_base_properties`: exercise every base getter/setter, assert chaining +
  round-trip, finish with None no-op for the whole set).
- Getter/setter pairs: combined `test_get_set_*` — (1) setter returns `self`, (2) value
  round-trips, (3) `setXxx(None)` is a no-op.
- Construct typed primitives (`CseCodeType().setValue("100")`), never bare `str`/`int`.
  For **numericals** pass the value as a **string** (`PositiveInteger().setValue("4")`)
  so the writer serializes `_text`; read back with `getValue() == 4`. To set an enum
  attribute, construct an instance (`MyEnum().setValue(MyEnum.MEMBER)`), never pass the
  bare member.
- `add*`: appending, return value, None no-op. `create*`: short name + appended +
  duplicate returns existing. Plain getters: default-value test.
- When a class gains reader/writer support, run the full **round-trip** (set → save →
  reload → assert) end-to-end — the write path also serializes inherited base fields,
  and base deviations surface only here. Assert **field values**, not just
  `len(...) == n` / `getXxx() is not None` (a lossy empty-element round-trip passes
  those), including aggregated children one level down.
- A wrapper-element list needs an **empty-list** round-trip case: assert the serialized
  file has **no** wrapper tag and re-parsing yields `[]`, paired with `None`-valued
  optional attributes.

**Verification — the 9a battery (run in repo root; replace paths). Stop on any failure:**

```bash
python -m pytest tests/test_armodel/models/M2/AUTOSARTemplates/<package>/test_<ClassName>.py -q
python -m pytest tests/test_armodel/parser/ tests/test_armodel/writer/ -q
uv run pytest tests/test_armodel/models/test_member_annotations.py -q
python .agents/skills/sync-autosar-class/audit_class.py <ClassName>
npm run lint
npm run black-check
python -m pytest tests/integration_tests/ -q
```

- Line 2 runs the Step 5 reader/writer tests — they live in their own folders
  (`tests/test_armodel/parser/test_<feature>.py`,
  `tests/test_armodel/writer/test_writer_<feature>.py`); the battery runs the two folders whole (they are fast), and a batch 9b scopes this line to the files that name the batch's classes (Rule 0026).
- Line 3 is the Rule 0022 member-annotation gate.
- Line 4 is the mechanical checklist audit. `BLOCK`/`ROWS` must be clean and every
  other verdict is read through the Rule 0006.1 table, which names the step a `FAIL`
  sends you back to. `XSD-MEMBERS` (Rule 0032) proves every element declared by the
  class's XSD group is both emitted and read — the coverage that `WRITE-ORDER` only
  checks for ordering, not for presence. `XSD-REMOVED` (Rule 0044) **lists** every
  `atp.Status="obsolete"` and `atp.Status="removed"` group element of the target
  release for the 9b status review, with the AUTOSAR release version and required
  skip/warn behavior in the message; it does not require modeling a `removed` member.
- `npm run lint` is the flake8 syntax pass + `ruff check src tests scripts` + `npm run
  ty` (`uv run ty check src/armodel` — about a second). **The type checker is part of
  the battery**: `ty check src/armodel` must stay green on new code, so "CI runs it
  anyway" is not a reason to leave it out. A red `ty` is a 9a failure.
- Line 7 is the lossless integration round-trip.
- Between the *0022* gate (line 3) and the audit (line 4), run the **coverage snippet
  below** — it is part of this battery; SKILL.md Step 9 lists it there.

Test coverage (adapt paths + `CLASS_NAME`). Checklist == methods is the audit's
`BLOCK`/`ROWS`; this snippet keeps the two asserts the audit does not have — every
method named in the mirrored test file (runs in 9a), and marker existence (runs
**after** 9b has written the marker — during 9a the marker is legitimately absent):

```python
import re, ast
CLASS_NAME = "ClassName"
SRC = "src/armodel/models/M2/AUTOSARTemplates/<package>/<ClassName>.py"
TEST_SRC = "tests/test_armodel/models/M2/AUTOSARTemplates/<package>/test_<ClassName>.py"
src = open(SRC, encoding="utf-8").read(); test_src = open(TEST_SRC, encoding="utf-8").read()
cls = next(n for n in ast.parse(src).body if isinstance(n, ast.ClassDef) and n.name == CLASS_NAME)
methods = {n.name for n in cls.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
untested = [m for m in methods if m != "__init__" and m not in test_src]
assert not untested, f"methods without test coverage: {untested}"
nine_b_done = False  # 9a leaves this False; after 9b writes the marker, set True and re-run
if nine_b_done and "# Spec:" in src and "not yet implemented" not in src and "carried as a" not in src:
    assert re.search(r"# Spec verified: (R\d\d-\d\d|R4\.3\.1)|# XSD verified: \S+\.xsd", src), "missing # Spec verified / # XSD verified (with XSD filename) marker"
```

### 0006.1 Post-sync rule-compliance confirmation (gate)

Step 9 has two phases. **9a** is the automated battery in Rule 0006 — stop on any
failure. **9b** is a human confirmation gate that runs **after** 9a passes and
**before** the class is stamped `# Spec verified: <RELEASE>` or the next queue item starts (a confirmation the user defers is the Rule 0017.2 exception: the row waits for the batch ask, not for this gate).

A clean 9a proves what the audit and the tests can see. It does not prove the class
matches its spec table: a fully-`[x]` checklist, passing tests, and a clean round-trip
do **not** certify a class (Rule 0012.1). 9b is the **complete pre-stamp sign-off** for
everything else, and the user's explicit confirmation is required before the marker is
written.

**The table is the single map from rule to audit check to the step a failure sends you
back to.** A row with an audit check is proven by that check's `ok` line in the
session's own audit output — SKILL.md's Step 9 list does not repeat it, and a reviewer
does not re-check it by eye. A row without an audit check is a 9b item: SKILL.md lists
exactly these rows, and the ask reports each one with what was compared.

| # | 9b check | Rule | Audit | Redo step |
|---|---|---|---|---|
| 1 | Spec table is headed `Class` (not `Enumeration`); every spec `Attribute` row has a field + accessor pair | 0001.1 | — | 1, 3 |
| 2 | Python base is the most-derived modeled class of the spec `Base` chain; `__init__` signature matches (`ARObject`→`(self)`, `Referrable`/`Identifiable`→`(self, parent, short_name)`) — compare the **direct** base; "the chain eventually reaches `ARObject`" does not satisfy a `Base` row of `ARObject` | 0001.2 | SPEC-BASE | 3 |
| 3 | No N:1 collapse, shadowing rename, whole-class stub, or flattened inherited members; field, parser and writer types are exactly the PDF's (no `ARNumerical` where the PDF says `PositiveInteger`, no `ARLiteral` where it says an enum); no untyped accessors | 0001.3 | — | 1, 3 |
| 4 | Field base name verbatim from the `Attribute` column with the Kind suffix (`ref`→`Ref`/`Refs`, `tref`→`TRef`, `iref`→`IRef`/`IRefs`); a singular spec-`*` name still maps to a plural list + plural accessors | 0001.5 | NAME, TREF | 1, 3 |
| 5 | `createXxx(short_name)` for every child whose model MRO reaches `Referrable` — caught even when the legacy `setXxx`/`addXxx` is untyped (the `CREATE` check matches accessor names against stored member caps, not just annotated accessors) | 0001.6 | CREATE | 3 |
| 6 | `setXxx` (`0..1`) / `addXxx` (`*`) only for children with no short name; one `createXxx<Subtype>` per concrete subtype of an abstract child | 0001.6 | — | 3 |
| 7 | Every kept attribute has **both** a reader element and a writer element, and the names form matched pairs at every layer (0013.2) — a cross pair (`setX1` ↔ `getX2`) fails | 0001.7 | — | 5, 6 |
| 8 | The reader and the writer entry points reach the helper of every aggregated class | 0001.7 | MEMBER | 5, 6 |
| 8a | Every modeled member-type dependency class carries a provenance marker (`# Spec verified:` / `# XSD verified:`), or the user explicitly deferred it at 9b — an existing unstamped member class is an unsynced stub blocker | 0016.8 | DEP-STAMP | 1 |
| 9 | Fields, accessor groups and checklist rows follow the displayed PDF row order | 0001.11 | — | 1, 3, 7 |
| 10 | Class docstring, then every member's inline comment, getter docstring and setter docstring — each diffed individually against its spec `Note` **verbatim from the markdown** (walk the 0012.2 loop; diff, no spot-checks); every docstring was written fresh in this pass after the 0012.2.3 wipe | 0012.2 | — | 4 |
| 11 | `__init__` carries no docstring | 0012.2 | DOC | 4 |
| 12 | A `Tags:`/`Stereotypes:` tail on a member comment reaches the accessor docstrings | 0012.2.5.3 | DOCTAIL | 4 |
| 13 | A blank line separates every pair of `__init__` attribute blocks | 0008 | SPACING | 3 |
| 14 | A blank line separates `super().__init__()` from the first attribute block; no consecutive blank lines | 0008 | — | 3 |
| 15 | Every `__init__` member is an annotated assignment with no trailing `# type:` comment (the Rule 0022 gate test covers the annotation) | 0003 | TYPE-COMMENT | 3 |
| 16 | Member quota shape matches the table's multiplicity column (`0..1`/`1` → `Optional[T]`, `0..*` → `List[T]`) and the annotation equals the getter return type — the gate test verifies form only | 0022 | — | 3 |
| 17 | The defining module matches the cited table's `Package` row; that row outranks XSD `mmt.packagePath` (Rule 0007) | 0007 | LOCATION | 1 |
| 18 | What `LOCATION` hands off (file shape, tail naming, an `X.py` + `X/` shadowing pair), the runtime import chain (explicit imports, `armodel.<ClassName>` resolves), and membership in neither `INTENTIONALLY_UNEXPORTED_MODULES` nor `KNOWN_NAME_COLLISION_CLASSES` | 0007 | — | 1, 3 |
| 19 | Every `# Spec:` line is in Rule 0002 form (one per distinct per-row release, newest first; single corpus, older-corpus fallback, or multi-corpus Rule 0019 combine), or a framework-only helper class carries `# Framework:` with no `# Spec:` line | 0002, 0019 | SPECLINE | 7 |
| 20 | Every cited `# Spec:` table id exists in its cited document and is captioned for this class (a suffix-match caption that is itself a distinct modeled class's own table is a false citation); every distinct per-row release is backed by a `# Spec:` line (or the marker release); XSD-only provenance is not contradicted by any corpus table and the stamp matches the newest corpus carrying the table; a framework-only helper class carries no `# Spec:` citation | 0002, 0016.3 | CITATION | 1, 7 |
| 21 | The checklist is one contiguous block above `__init__` | 0024 | BLOCK | 7 |
| 22 | Block rows equal the class's methods in source order; a legacy 4- or 5-column block is a full re-sync (0023); every row's `release` token is a real AUTOSAR release, or `framework` iff the class is a framework helper **and** the row is an internal member (`[—] reader [—] writer`) — spec-backed accessor rows keep their real release | 0002, 0023 | ROWS | 1 (legacy block), else 7 |
| 23 | Exactly one marker (`# Spec verified:` / `# XSD verified:` / `# Framework verified:`), present iff every row is `[x]`, immediately after the last `# Spec:` (or `# Framework:`) line | 0012.1 | STAMP | 8 |
| 24 | Reader and writer entry points call a base helper (`readARObject`/`writeARObject`, `readReferrable`/`writeReferrable`, `readIdentifiable`/`writeIdentifiable`) — once, never zero times | 0025, 0013.1 | BASE | 5, 6 |
| 25 | The writer emits schema elements in the XSD group's `xsd:sequence` order | 0029 | WRITE-ORDER | 6 |
| 26 | A class whose XSD group differs between its synced release and the base release has the matching release parser/writer override | 0030 | VERSION | 6 |
| 27 | A constrained literal class declares `PATTERN` from the XSD facet (numerical subclasses exempt) | 0028 | PATTERN | 3 |
| 28 | Every `naming`/`type`/`missing` deviation row is fixed and **removed**; only accepted deviations remain (`atpDerived`, `added convenience property`, a Rule 0015 fixture carve-out, a user-confirmed Rule 0019 `legacy (…)` row, an `atp.Status` review row under Rule 0044) | 0014 | — | 8 |
| 29 | `# Spec verified: <RELEASE>` (or `# XSD verified:` / `# Framework verified: no own spec table` for the Rule 0002 exceptions) is placed iff no to-fix deviation or Rule 0001.10 placeholder remains | 0012.1 | — | 8 |
| 30 | Each row's `release` records the corpus that supplied **that member's** verbatim `Note` (a checklist may mix any number of AUTOSAR releases; `framework` only for internal members of a framework helper), while the marker's `<RELEASE>` records the newest corpus carrying the class's table — never one stamped for the other; `# Releases:` is the separate XSD activation span (Rule 0042) | 0002, 0016.3 | — | 1, 7 |
| 31 | A Rule 0019 legacy merge is confirmed explicitly by the user — combine case only | 0019 | — | 8 |
| 32 | Every element declared by the class's XSD group is emitted by the writer entry point **and** looked up by the reader entry point — presence, not order (an element nobody reads is silently dropped on parse; one nobody writes vanishes on save); `atp.Status="removed"`/`"obsolete"` group elements are **listed for 9b status review** by `XSD-REMOVED` with the AUTOSAR release version (Rule 0044), not required to be modeled as legacy members | 0032, 0044 | XSD-MEMBERS, XSD-REMOVED | 5, 6 |
| 33 | The direct Python base is the class the release schema's complexType sequences as the parent group (`AR:AR-OBJECT` when the type lists no modeled parent) — the schema-side cross-check of row 2, independent of whether the citation resolved | 0001.2 | XSD-BASE | 3 |
| 34 | The class's reader/writer entry points carry the prefix their parameter shape requires — `write<Cls>`/`set<Cls>(element, key, value)` on the writer and `read<Cls>`/`get<Cls>(element, key)` on the parser; a `set<Cls>` that writes a class-named child without a key is a misnamed class writer (0033) | 0033 | PREFIX | 5, 6 |
| 35 | The parser and writer helpers share a prefix family — `read<Cls>` ↔ `write<Cls>` and `get<Cls>` ↔ `set<Cls>`; a cross pair or stray double helper is fixed | 0034 | PAIRING | 5, 6 |
| 36 | The parser never constructs a `Referrable` child with `AUTOSAR.getInstance()`, `None`, or an empty short name; `createXxx(short_name)` from the enclosing object sets the parent and the real SHORT-NAME | 0035 | PARENT | 5 |
| 37 | A dispatch loop over tags/types reaches `self.notImplemented(...)` for an unsupported case — no `else: continue` or silent fallthrough | 0036 | DISPATCH | 5, 6 |
| 38 | Keyed `get<Cls>(element, key)` / `set<Cls>(element, key, value)` helpers are reserved for classes with no SHORT-NAME whose XML tag varies or is caller-selected; short-name children use `createXxx(short_name)` + `readXxx`/`writeXxx`, single fixed-tag no-SHORT-NAME classes use whole-object `read<Cls>`/`write<Cls>` with the tag hardcoded, and a keyed class helper whose `key` is the same literal tag at every call site is a fixed tag in disguise | 0037 | KEYED, KEYCOUNT | 5, 6 |
| 39 | A SHORT-NAME class emitted under multiple wrapper tags keeps keyed `set<Cls>` and uses `read<Cls>Content` (not `read<Cls>`/`get<Cls>`) to fill the factory-created instance | 0038 | — | 5 |
| 40 | An accessor overridden below a stub/bare parent is a declared contract: the parent carries `@abstractmethod` **with** the raising `notImplemented` body and a satisfaction point exists below it; a union-body parent with a release-leaf or sibling-era override stays concrete (case B) | 0041 | ABS | 6 |
| 41 | Every supported release writer's effective `write<Cls>` emits only that release's active or `atp.Status="obsolete"` XSD group members (an `atp.Status="removed"` member is never emitted, even when a value is set; no absent member) | 0030.5, 0044 | VERSION-ALL | 6 |
| 42 | Every `write<Cls>` / `set<Cls>` definition in a writer module opens with a leading-newline docstring `"""\nWriter for AUTOSAR versions:\n  - <release>, <release>, ...\n"""` listing every effective release whose XSD declares the class on one 2-space-indented `- ` line (or a canonical Rule 0042 range run covering the same releases) | 0030.6 | VERSION-DOC | 6 |
| 43 | The `# Releases:` checklist line states the releases whose schema declares the class (XSD presence span, FIRST-LAST runs over the release-table spellings) and SPAN verifies it against the schemas | 0042 | SPAN | 7 |
| 44 | The effective `write<Cls>` is active exactly on the releases whose XSD declares the class — inactive releases resolve to no definition or a static `notImplemented` suppression | 0039.3 | ACTIVATION | 6 |
| 45 | Writer activation is **additive (opt-in)** on the linear release chain: the unsupported base declares `write<Cls>` as a raising `notImplemented` contract stub (no `@abstractmethod`), and **one** real `write<Cls>` body lives in the earliest XSD-active release leaf, inherited by later active leaves (later leaves override only for genuine XSD deviations; no duplicate bodies on unchanged groups) — never implement in a base and override with suppression stubs in unsupported subclasses | 0039.3 | ADDITIVE | 6 |
| 46 | XSD member status (`atp.Status="obsolete"`/`"removed"`, read from the target release XSD, never hand-coded) follows Rule 0044: obsolete → write + one deduped warning per (class, tag) per save naming the AUTOSAR release; removed non-empty → skip silently (never emit, no raise, no warning); removed unset → write nothing. `XSD-REMOVED` lists both statuses for 9b review | 0044 | XSD-REMOVED, VERSION-ALL | 6 |
| 47 | The target class's uncommitted model-source diff touches only the target class block — no unrelated class's checklist, citation or body line is rewritten in the same pass; a file-wide mechanical fix is reverted and redone per class | 0045 | SCOPE | 7 |
| 48 | Every concrete `write<Cls>` whose callers create its canonical class-named `ET.SubElement(parent, "<TAG>")` owns that creation itself (callers pass the parent): no hoisted tag, no double creation | 0046 | ELEMENT-OWNER | 6 |
| 49 | A `write<Cls>` emitting a `<KEY>S` wrapper whose only content is `<KEY>` ref or `AnyInstanceRef` children calls `self.setChildElementOptionalRefTypeList(parent, "<KEY>", getter())` or `self.setAnyInstanceRefList(parent, "<KEY>", getter())` directly, and the matching `read<Cls>` calls `self.getChildElementOptionalRefTypeList(element, "<KEY>")` or `self.getAnyInstanceRefList(element, "<KEY>")` — no hand-rolled `ET.SubElement(parent, "<KEY>S")` + `for` loop or `self.findall(element, "<KEY>S/<KEY>")` + `for` loop (Rule 0013.3) | 0013.3 | SET-LIST | 6 |
| 50 | Every `mmt.RestrictToStandards="AP"` group element is either modeled under the Rule 0015 AP-only carve-out (field + accessors + reader/writer coverage, a second `# Spec:` line citing the AP document) or its absence is explicitly confirmed at 9b as a `not modeled (<platform>-only)` deviation | 0015 | AP-ONLY | 1 |

**Reading the table:**

- A `FAIL` sends you to the "Redo step" column; fix and re-run 9a. A batch session
  routes every failing row the same way (Rule 0026).
- An audit `WARN` line is never noise, whatever check emits it: fix it, or answer
  it at 9b. For a writer resync or an autonomous/batch commit, run the audit with
  `--strict`: any remaining `WARN` exits 1 and blocks the commit (Rule 0045). An
  audit `INFO` line is one of two kinds, and the wording tells them
  apart: a **hand-off** carries `by hand` or `9b eye check` (`… confirm the module
  by hand (Rule 0007)`, `… base verified by 9b eye check`) and is a 9b item for its
  row — answer it in the ask with your finding; a **state note** (`no marker,
  checklist incomplete — correct for an unsynced class`, `tail kept verbatim …
  nothing to fix`, `enum — no version-specific parser/writer override required`)
  needs nothing. `.agents/skills/sync-autosar-class/tests/test_sync_skill_docs.py` holds the audit to
  this: every `INFO` line it emits is a hand-off or a listed state note. A `PASS`
  verdict with an unanswered hand-off is not a clean 9a.
- **Docstrings are diffed, not read (Rule 0012.2).** The text in the inline
  `__init__` comment, the getter docstring, and the setter docstring must be the spec
  `Note` copied **verbatim** — character for character, including the spec's own
  spelling and grammar quirks (e.g. "an numerical value", "Ecuc DefintionElements"). A
  paraphrase such as "Gets the X" prefixed to the Note, or a truncated summary
  ("Global reference to find an element…") that drops the spec's full sentence, is a
  Rule 0012.2 violation even when field, getter, setter, reader and writer are all
  correct. `DOCTAIL` sees a dropped tail; no audit check sees a paraphrase — that is
  why this row is diffed at 9b and during Step 4's wipe-and-rewrite. It applies to
  **every** class in the queue, including member types that are not yet stamped.
- **Package location (Rule 0007)** has failed twice after a stamp (ReferenceBase,
  2026-08 — the user had to request the check; LifeCycleState, 2026-12 — hosted in
  another package's module while Steps 1–8 and the full battery passed), which is why
  `LOCATION` FAILs a directory mismatch and its hand-off lines are a gate item.

The `# Spec verified:` marker is the **output** of 9b — written only after the user
confirms every audit-less row and every hand-off is answered. A marker that already
exists in the file (from a prior sync) is **not** evidence that 9b ran for *this*
pass: on any re-sync or drift pass (Rule 0012.3), re-run the full 9b checklist before
re-stamping. Never treat a pre-existing stamp as a substitute for 9b.

Do **not** stamp the class or advance to the next queue item until the user
confirms every item — unless the user defers the confirmation, which leaves the
class in the deferred-9b state (Rule 0017.2): the row then waits for the batch ask
(Rule 0026) and the queue is not blocked. If any item failed, fix it and re-present 9b. This gate is the
post-sync analogue of the Phase 0 membership gate (Rule 0016.2): both exist because the
agent must not silently certify work the automation cannot check. After 9b passes,
finish the class per **Rule 0017.2** (commit to the feature branch, flip the todo row
to `[x]` with the commit hash, stop the session); when the user defers the
confirmation, leave the class in the deferred-9b state (**Rule 0017.2**).

---

## Rule 0007 — Package Location & File Shape *(formerly Rule 8)*

The class is defined in the module matching its spec `Package` row (`M2::…::Pkg` →
`…/Pkg.py` or `…/Pkg/__init__.py`). **Precedence:** the `Package` row of the spec table
you sync from — the newest corpus carrying that table (Rule 0016.3), including an
external PDF-only corpus — is authoritative. An XSD `mmt.packagePath` tag is a
**fallback only** for a genuine XSD-only class (no table anywhere); it must **never**
override a table's `Package` row, and the two may legitimately differ across releases
as packages are relocated. Worked failure: `SoAdProtocolType` has R26-11 XSD
`mmt.packagePath="...::Fibex::Fibex4Ethernet::ObsoleteModel"`, but the R4.0.3
SystemTemplate PDF Table 5.87, p.198 (external corpus) gives
`...::Fibex::Fibex4Ethernet::EthernetCommunication` — the PDF row wins, so the module is
`EthernetCommunication.py`. Decide the file shape by whether the package has
subpackages:

- **Leaf package (no subpackages/directories of its own) → `Pkg.py`.** The class(es)
  live directly in a file named after the package tail
  (`M2::…::OasisExchangeTable` → `…/OasisExchangeTable.py`). **This is the preferred
  default** — use `Pkg.py` unless the package also contains subpackages.
- **Non-leaf package (has subpackages) → `Pkg/__init__.py`.** When the package itself
  contains subpackage directories (e.g. `…/SomeGroup/SubA/`, `…/SomeGroup/SubB/`),
  define the package-level classes in `SomeGroup/__init__.py`; the subpackages stay as
  their own directories.
- Never name a submodule after the class (`SomeGroup/ClassName.py` implies package
  `…::SomeGroup::ClassName` — wrong); the class is a direct member of `Pkg.py` or
  `Pkg/__init__.py`. Element-type packages whose tail **is** the class
  (`BswImplementation` → `BswImplementation.py`) are the correct synced case.
- All classes in a spec package live in that single module. Split into per-class
  submodules only when the package is large, and never name a submodule after the class.
- **Package-name match anti-pattern:** when the package tail (`SomeGroup`) differs from
  the class (`ClassName`), do not nest it as `SomeGroup/ClassName.py` (implies package
  `…::SomeGroup::ClassName`). The class is a direct member of `SomeGroup.py` (leaf) or
  `SomeGroup/__init__.py` (non-leaf).
- Classes sharing a parent package tail are all direct members of that `__init__.py`
  (consolidate placeholder submodule families into the package `__init__.py`); break
  resulting cycles with `from __future__ import annotations` + `TYPE_CHECKING` for names
  no test resolves at runtime, else a bottom-of-module runtime import (Rule 0003/0005).
- **Shadowing:** if `X.py` and a directory `X/` both exist, the file wins and classes in
  `X/*.py` are dead code — migrate them to `X.py` (or make `X/` a real package) and
  update `KNOWN_NAME_COLLISION_CLASSES` in `tests/test_armodel/test_model_imports.py`.
  A `KNOWN_NAME_COLLISION_CLASSES` entry is a live signal of possible shadowing.
- Import statements match the location: consumers import from the defining package, never
  from a class-named submodule. Latent broken imports surface when an aggregator first
  imports a sibling subpackage — run the full import + test suite after cross-package
  imports.
- **Prefer explicit imports over `import *`.** New model classes are imported by name, not
  via wildcard: `from ...OasisExchangeTable import FloatEnum, PgwideEnum` — never
  `from ...OasisExchangeTable import *`. Aggregator `__init__.py` files that re-export
  names must make that intent explicit with an `__all__` list
  (`__all__ = ["FloatEnum", "PgwideEnum"]`); do not rely on `import *` + `# noqa: F403`
  for newly added classes. Pre-existing `import *` lines elsewhere in `models/__init__.py`
  may stay until converted, but new additions should be explicit.
- **Top-level export chain:** a synced class must be importable as `armodel.<ClassName>`
  (`hasattr(armodel, "<ClassName>")`); export it explicitly (or via a parent package's
  `__all__`) so it reaches `models/__init__.py`, and remove it from
  `INTENTIONALLY_UNEXPORTED_MODULES`. A name colliding at top level goes into
  `KNOWN_NAME_COLLISION_CLASSES`.
- **Wrong-module remediation (the LifeCycleState move):** when the class under sync is
  physically defined in a module other than its spec `Package` row — typical hosts:
  batch-generated stubs and the shared mega-modules (`ARPackage.py`, `ArObject.py`,
  `Identifiable.py`) — the move is part of this sync, not a deferred cleanup:
  `audit_class.py LOCATION` FAILs the class at the session-entry gate, at Step 7, and at
  9a until the move is done. Move the class **and** its mirrored test to the Rule-0007
  module, update **every** import site (parser, writer, ARPackage aggregator, tests),
  break aggregator cycles with `TYPE_CHECKING` + function-local imports where needed
  (Rules 0003/0005), preserve the top-level `armodel.<ClassName>` export chain, then
  re-run the full battery — the move surfaces latent broken imports. Never sync in place
  on a `LOCATION` FAIL: the checklist and stamp would certify the wrong home (the
  2026-12 LifeCycleState case — the mismatch was even written into a source comment and
  Steps 1–8 still passed).

---

## Rule 0008 — Attribute Spacing *(formerly Rule 9)*

Each member is separated by exactly one blank line.

- Every `__init__` attribute has a blank line before/after its comment + assignment block.
  **Mechanical for pairs of attribute blocks:** `audit_class.py`'s `SPACING` check FAILs
  glued-together blocks, which Black leaves untouched and ruff's `E303` does not flag
  (it caps the *maximum* blank lines, never a minimum). **Still a 9b item:** the blank
  line between `super().__init__()` and the first attribute block — `SPACING` compares
  attribute blocks with each other only.

- Every enum literal block separated by one blank line. Every method preceded/followed by
  a blank line (except the first after `__init__`). No consecutive blank lines.

---

## Rule 0009 — Method Signatures *(formerly Rule 10)*

Each method definition and all its parameters fit on the same logical line; Black
collapses a signature that fits within 200 chars, so do not hand-break one that fits.

- `def` starts the signature; all parameters in parentheses; return annotation via `->`
  on the same logical line; body starts on a new line after `:`. `npm run black-check`
  passes. A trailing "magic comma" forces the exploded form — keep it only when the
  signature genuinely exceeds 200 chars.

---

## Rule 0010 — Enums Inherit `AREnum` *(formerly Rule 11)*

Every enum inherits `AREnum` (not `Enum`, `str`+`Enum`, `IntEnum`, …), imported from
`…GenericTemplateClasses.PrimitiveTypes`. The body has members with string values, each
value being the **exact XSD enumeration-facet spelling** (see Rule 0011).

---

## Rule 0011 — Enum Specification Sync *(formerly Rule 12)*

- Locate the enum's spec `Enumeration` table; members 1:1 with the `Literal` rows — no
  extra, no missing. Placeholder shapes keep the right count with wrong values — verify
  each value against the `Literal` column (`mmt.qualifiedName`).
- Member **name**: spec literal → UPPER_SNAKE (`derivedFrom` → `DERIVED_FROM`).
- Member **value**: the **exact enumeration facet of the XSD `--SIMPLE` simpleType**
  (`src/armodel/validation/schemas/<release>/<schema>.xsd`, e.g. R23-11 →
  `AUTOSAR_00052.xsd`) — for the synced release this
  is UPPER-KEBAB (`DERIVED_FROM = "DERIVED-FROM"`, `NoteTypeEnum.CAUTION = "CAUTION"`).
  The spec PDF/markdown literal (often camelCase) is the source for the member **name**,
  never the value. Find the simpleType by converting the class name to kebab-case with
  digit-boundary rules (`J1939` → `J-1939`, `Aes3` → `AES-3`), then try `<NAME>` and
  `<NAME>--SIMPLE`. Reproduce XSD spelling quirks verbatim — double-hyphen tokens
  (`J-1939-NM--AAC`, `AUTO-IP--DOIP`) and merged tokens (`AUTO-IPDHCPV-4`) are what
  XSD-valid arxml contains. The writer serializes the member value **verbatim** — there
  is no camelCase↔token translation step.
- Class docstring: the spec `Note` **verbatim from the markdown** (do not paraphrase).
  Each member has an inline comment citing the literal's description + Tags
  (`atp.EnumerationLiteralIndex=N`).
- Each literal also gets its own adjacent release-provenance comment; a class-level
  `# Spec:` citation is not a substitute. Build the provenance by scanning **every
  release corpus on disk**, newest-first per `src/armodel/release.py`: the markdown
  corpora for active-table provenance and the bundled schemas
  (`src/armodel/validation/schemas/<release>/`) for XSD-status provenance. Cite every
  release where the claim holds — no "superseded, so don't cite" filter and no anchor
  abbreviation; a contiguous run of releases carrying the identical declaration may be
  written `FIRST-LAST` after checking each release in the run — and the selected
  release's XSD is always among them. Confirm each literal's table presence by
  locating its row in the table body: captions can carry a pre-split short name
  (R3.2.3 lists `EcucConfigurationVariantEnum` as `ConfigurationVariant`) and the
  body can render above its caption, so never infer absence from a caption-name
  mismatch or from prose hits alone. Keep this provenance line separate from the
  verbatim description + Tags line.
- Active-tuple membership follows the table rows: a literal whose row carries
  `atp.Status="obsolete"` — or any status other than `removed` — **keeps its
  active-table membership** in `__init__`/`getEnumValues()` and names the status in
  its provenance line (`(active PDF literal; atp.Status=obsolete in <RELEASE>)`).
  Only `atp.Status="removed"` moves a token to the compatibility path below.
- **The release XSD is the validity authority of an arxml file**: every enumeration
  token declared by ANY supported release's XSD must pass `validateEnumValue` — via
  the active tuple or the compatibility tuple — so parsing a schema-valid document
  never raises (Rule 0031's gate test pins the facets). A compatibility token's
  description + Tags come from the declaring XSD's own `xsd:documentation`/appinfo
  (newest release declaring it); it has no table row to read them from. When a
  document carries a token the model rejects, treat it as a sync gap: traverse every
  release corpus's XSD facets for that enum to rebuild the whole value list, then
  place the token per these bullets.
- In a combined-release sync, `__init__` passes the union of literals active in the
  selected PDF/markdown tables, in XSD facet order. A token declared only by XSD and
  marked `atp.Status="removed"`, with no active row in any selected table, is not an
  active enum value and must stay out of `__init__`/`getEnumValues()`. If lossless
  compatibility is required, accept it through a separate compatibility path (such as
  `validateEnumValue`) and test both that it is excluded from the active list and that
  parse/write preserves the wire token.
- **Tests use enum constants, not strings:** read and set via members
  (`MyEnum().setValue(MyEnum.MEMBER_NAME)`, assert `getValue() == MyEnum.MEMBER_NAME`).
  Plain strings are reserved for (a) XML wire-format fixtures in parser/writer tests,
  (b) constant↔literal pin-tests (`assert MyEnum.MEMBER == "<facet>"`), and (c)
  intentionally invalid values in leniency tests. Tests also pin each literal's release
  comment and, when applicable, active-list exclusion plus legacy round-trip acceptance.
- A synced enum defines `__init__(self)` passing the tuple to `AREnum` in XSD facet
  order, so `MyEnum()` is instantiable.

## Rule 0012 — Docstring & Comment Sync *(formerly Rule 13)*

The class-level `Note` lives in the **class docstring**; per-attribute `Note`s live in
inline `__init__` **comments** and getter/setter docstrings — all copied **verbatim from
the markdown table** of the class's spec corpus (`autosar/<release>/markdown/*.md`
for the release the class syncs from — a Rule 0016.3 fallback class reads its older
corpus; the release is recorded in the marker and the per-row `release` column),
never summarized,
paraphrased, or rephrased, and staying synced across AUTOSAR upgrades. **`__init__` has
no docstring** —
do not write the class `Note` into an `__init__` docstring (0012.2.4, 0012.2.5.2). The PDF
(`autosar/<release>/pdf/*.pdf`, same release as the markdown) is opened **only to read the page number** for the `p.NN` citation;
all `Note`/`Attribute`/`Base` text (and the `Table N.M` id) comes from the markdown. Sync
is **wipe-then-rewrite**: every existing docstring in the file (class, method, member)
is removed *before* the new spec text is written (0012.2.3), so no stale sentence
survives a re-sync. This
is one ordered procedure per class (Rule 0006's mechanical check only confirms the marker
*string* exists, not that content is correct).

### 0012.1 Versioning

- The `# Spec verified: <RELEASE>` marker sits immediately after the `# Spec:` line — the
  **very next comment line**, before `# Columns:` and the method rows (block shape:
  `Spec → Spec verified → Columns → rows`). A dual-corpus class (Rule 0019) lists **all**
  of its `# Spec:` lines first and puts the marker after the **last** one. A wrapped
  citation (a continuation `#` line under `# Spec:`) counts as part of the citation; the
  marker follows the citation's final line. `audit_class.py`'s STAMP check enforces this
  adjacency. Found in the wild (2026-10 repo sweep, 14 blocks): `ARObject` carried the
  marker *above* the `# Spec:` line; `MemorySection` put the R4.3.1 citation *below* the
  marker; `Implementation`, `Collection`, `CompositeRuleBasedValueSpecification` and 9
  more deferred the marker past `# Columns:` or all the way past the rows — each shape
  came from a different stamping pass, which is exactly the drift adjacency forbids.
  `<RELEASE>` is the release of the corpus the class was synced from — the newest
  corpus under `autosar/` that carries its table (e.g. `R26-11` or `R23-11`), or an
  older pre-split corpus (Rule 0016.3 fallback: no table in any newer corpus). It is
  **written in Step 9b** (after the user
  confirms), not in
  Step 4/7/8 — a file that hasn't passed 9b carries the `# Spec:` line and method rows
  but no marker. Verify during every sync pass.
- **Exactly one provenance marker per block, and it must certify every row.** Stamping
  is a single action, taken once in 9b, so a later drift or extension re-stamp must
  **replace** the existing marker line rather than append a second one. Two markers mean
  two passes each believed they owned the class, and the block's provenance — the one
  signal the whole workflow rests on (Rule 0012.1) — becomes ambiguous. Before writing
  the marker, re-read the block: if a `# Spec verified:` or `# XSD verified:` line is
  already there, edit that line in place. `audit_class.py`'s STAMP check fails a block
  carrying more than one marker, and fails a marker sitting over any `[ ]` row, because a
  stamp must never certify work that is not done. Found in the wild: `DoIpConfig`
  (`AUTOSAR_CP_TPS_SystemTemplate.pdf`, Table 6.202) carried two identical
  `# Spec verified: R23-11` lines, left by two separate stamping passes.
- **The marker is the single review gate.** A class is reviewed/synced iff its source
  carries `# Spec verified: <RELEASE>`; a fully-`[x]` checklist, passing tests, or a
  clean round-trip do **not** by themselves certify a class. **No marker ⇒ sync from
  the beginning** — run the full 9-step workflow (SKILL.md), trusting no pre-existing
  field/checklist/docstring (Rule 0001.3 shape-3 detector; Rule 0002 field-to-spec
  cross-check is the gate, both directions) — unless the todo row records checked
  steps: then resume at its first open step (Rule 0017.1); the entry audit runs first
  in both cases. The only marker-less classes that are
  *not* "unreviewed" are XSD-only classes with no own spec table (the Rule 0002 /
  0012.1 exception below) — confirm the exception before a from-scratch pass.
- **The marker certifies all spec info, including member types** — do not claim it while a
  member is a placeholder. When a Rule 0001.10 placeholder remains, **keep the `# Spec:`
  line but omit the stamp**; the affected rows stay `[ ]`. The stamp flips back on once
  the real type lands. (Rule 0006's `assert` allows a `# Spec:` line with no stamp when a
  placeholder comment is present.)
- **Exception — no own spec table (XSD-only class):** a class whose attributes exist
  **only** in the XSD (no PDF/markdown table) carries no `# Spec verified: <RELEASE>`
  marker. When fully synced from the XSD with no deviation, record provenance with
  **`# XSD verified: <xsd-file>`** (e.g. `# XSD verified: AUTOSAR_00052.xsd`) placed
  where the marker would go; method rows may be `[x]`. Rows stay all-`[ ]` only when
  the class has **not** yet been synced (no provenance recorded yet). `XSD verified`
  replaces `Spec verified` **only** when information is XSD-exclusive; if a PDF/markdown
  table exists, use `# Spec verified: <RELEASE>` (PDF is authoritative, Rule 0015).
  An empty-attribute-rendering class (own table, attrs inherited) is **not** this
  exception — it gets the `Spec verified` marker and `[x]` rows.
- **Exception — no own spec table and no XSD group (framework helper class):** a
  code-side framework helper (e.g. `AbstractAUTOSAR`, `AUTOSARDoc`) carries no
  `# Spec verified:` marker; when complete, record `# Framework:` +
  `# Framework verified: no own spec table`, with that table's real release token on
  spec-backed accessor rows and `framework` on internal-member rows (Rule 0002). It is a
  completed class, not an unreviewed one — verify both the no-table and no-XSD-group
  conditions before treating it as this exception.

### 0012.2 Per-class sync procedure (run in order)

0. **Exception gate:** XSD-only class (no own PDF/markdown table in the repo corpus) or
   framework helper class (no own table **and** no XSD group)?
   If it has **not** been synced, stop — no `# Spec:`, no marker, `[ ]` rows; record in
   the tracker. If it **has** been fully synced from the XSD with no deviation, it
   carries `# Spec: … <xsd-file> line <NNNN> (XSD-only; …)` and
   `# XSD verified: <xsd-file>` (Rule 0002) and the workflow is done — treat it like a
   `Spec verified` class. If it is a completed framework helper, it carries
   `# Framework:` + `# Framework verified: no own spec table`, with real release tokens
   on spec-backed rows and `framework` on internal-member rows — workflow done.
   Otherwise continue.
1. Locate the spec table in the **markdown of the class's corpus** (`grep "Table N.M: <ClassName>" autosar/<release>/markdown/*.md`, searching corpora newest-first; see Rule 0016.3) — its `Note`/`Attribute`/`Base` text and the `Table N.M` id are
   the extraction source; then read **only the page number** for the `p.NN` citation with the
   page-number script: `python .agents/skills/sync-autosar-class/pdf_page.py <ClassName>`
   (prints one line per match: `<release>/<pdf> | Table N.M: <ClassName> | p.<page>`; scan every
   `autosar/R*/pdf/*.pdf` by default, or pass `--pdf <path>` to search one PDF and `--table <N.M>`
   to search by table id; the per-PDF index is cached in `.pdf_table_cache.json` at the repo root,
   keyed by the PDF's mtime — run with `--refresh` after replacing corpus PDFs).
2. Add the `# Spec:` citation line (the `# Spec verified:` marker is **not** added here —
   it is written in Step 9b after the user confirms).
3. **Wipe ALL existing docstrings & member comments first.** Before writing any new
   docstring, remove from the class file: the class docstring, **every** method
   docstring (`__init__`, getters, setters, `create*`/`add*`/`set*`, any other
   method), and every inline `__init__` member comment. Run the wipe even when the
   file already looks partially synced: an in-place "update" only touches the
   docstrings the agent happens to re-read and silently leaves stale wording behind
   on renamed, removed, or overlooked members — wiping guarantees the surviving
   docstring set is exactly what this pass writes from the spec. Only docstrings and
   member comments are removed; the code, the `# Spec:` checklist comment block
   (steps 2/7 manage it), and Rule 0001.10 placeholder comments are untouched.
4. **Class docstring** = the spec `Note` **copied verbatim from the markdown table** (no
   invented recap prose, no `Base` chain summary); append class-level `constr_*` rows
   (including ones targeting inherited attributes). For a terse citation Note, append the
   XSD complexType doc as an elaboration (also verbatim). The class `Note` lives **only**
   here — **do not** also write it into an `__init__` docstring; `__init__` carries no
   docstring (step 5.2's inline comments hold the per-attribute `Note`).
5. **Per-attribute loop** (all five, per attribute, before the next):
   1. Referenced type must exist and be synced before typing (Rule 0010/0011); its
      `# Spec:` cites its **own** table, independent of the owning class.
   2. Inline `__init__` **comment** (not a docstring — `__init__` has no docstring): the
       attribute's `Note` (markdown) semantic sentence, copied verbatim — **including any
       `Stereotypes:`/`Tags:` tail** (see 0012.2.5.3); append any `constr_*` wording + id.
       The member is then declared **directly below the comment** as a PEP 526 annotated
       assignment — `self.<attr>: Optional[T] = None` / `self.<attr>: List[T] = []`
       (never a trailing `# type:` comment on a bare assignment; Rule 0003).
   3. Getter docstring: the spec `Note` **copied verbatim from the markdown** + constraint
      — never summarize or rephrase into "Gets the value of X"; for an `iref`, name the
      concrete `<name>InstanceRef` class.
   4. Setter docstring: the spec `Note` **copied verbatim from the markdown** (same
      wording as the getter) + constraint; the (if guarded) None-no-op line is **an added code-behavior note, not Note content** — append it without altering the Note text: *"A None value is a no-op and does not overwrite an
      existing `<attr>`."* Setters carry only the Note (and tail) plus this line — no "Returns self" prose
      (`return self` in the code is self-evident; exactly one setter in the tree carries
      such a line).
   5. Cross-check comment/getter/setter for consistency.
   Items 1–5 are cited as 0012.2.5.1–0012.2.5.5. The number 0012.2.5.3 also names the
   tails rule (next section): here it is the getter-docstring item; a text about a
   `Tags:`/`Stereotypes:` tail always means the tails rule.

6. Verify by **diff**, not status — no mechanical check proves wording matches the spec;
   re-open the markdown `Note` (and the XSD doc) and diff against the comment and both
   docstrings. Re-open the PDF only if the page number is in doubt.

#### 0012.2.5.3 — `Tags:`/`Stereotypes:` tails are kept verbatim *(settled 2026-10-05 after the Group15 review; supersedes the earlier "drop the tail" reading)*

The spec `Note` is copied **verbatim, including any `Stereotypes:` / `Tags:` tail** — at
every level: the class docstring, the `__init__` member comment, the getter/setter
docstrings, and the `AREnum` literal comment. The tail is not a rendering artefact to be
cleaned up; it carries real metadata (`atpSplitable`, `atp.Splitkey`,
`atp.recommendedPackage`, `atp.Status`, `xml.sequenceOffset`, `vh.latestBindingTime`,
`atp.EnumerationLiteralIndex`) that the markdown renders as part of the same cell.

*This section is the tails rule.* The same number also labels item 3 of the step-5 loop
above (the getter docstring); wherever a text cites 0012.2.5.3 for a `Tags:` /
`Stereotypes:` tail — `DOCTAIL`, Rule 0019, SKILL.md — it means this section.

**Why this is stated and why it reverses the earlier wording.** Rule 0012.2.5.2 used to
carry an inline "(drop `Stereotypes:`/`Tags:` tail)" parenthetical, and 0012.2.5.3 (added
2026-10-05 during the Group16 closeout) generalised that into "strip from class / member /
accessor docstrings". Counting the repo settled it the other way:

| Location | Stamped sites that KEEP the tail |
|---|---|
| class docstrings | 107 |
| method docstrings | 968 |
| `__init__` member comments | 543 |
| enum literal comments | 160 |

Those are **stamped** classes — i.e. classes that already passed a 9b gate, including
explicit user confirmations as recent as 2026-09-26/27 (`NumericalValueSpecification.getValue`
keeps `Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime.`;
`CryptoKeySlot` keeps `Tags: atp.Status=candidate`). Stripping the tail makes a class
diverge from ~1000 siblings for no functional gain, and it is not something a reviewer can
judge consistently — which is exactly how Group16's three drops (`TcpOptionFilterSet`,
`TpPort`, `NetworkEndpoint`) ended up inconsistent with their own neighbours.

**Practical consequences:**

- Do **not** "clean up" a tail during a wipe-and-rewrite (0012.2.3). Copy the `Note` cell
  as it renders, tail included. The one thing the wipe removes is *stale* wording from a
  previous release.
- `audit_class.py DOC` reports a tail as `INFO`, not `FAIL` — there is nothing to fix.
- If a tail genuinely looks wrong (a stale release token inside the tag, say), that is a
  spec-drift question for the owning table, not a formatting cleanup.

### 0012.3 Drift on upgrade

An AUTOSAR upgrade is the identical per-member walk diffed against the new PDF;
the 0012.2.3 wipe **re-runs on every drift pass** — old-release docstrings are removed
before the new-release text is written, so stale sentences cannot survive the upgrade.
**Re-run the full Step 9b checklist** (the old `# Spec verified:` marker is not
proof — see Rule 0006.1), then update the marker, run tests, commit with the spec
notes.

**The marker is honored only if the class still passes the mechanical audit.** The
entry audit (`audit_class.py <Class>`, Rule 0017.1) runs on every row a session takes.
A FAIL means the class was certified under an older bar (legacy/5-column checklist,
missing base reader/writer call, rows ≠ methods) → treat it as drift: remove the
marker at session start and re-sync from Step 1. A marker never licenses skipping the
workflow — trusting it alone is what let exactly those defects survive to 9b.

---

## Rule 0013 — Reader / Writer Source Style *(formerly Rule 14)*

The reader/writer must not use chained `set`/`create`/`add` calls — each is its own
statement on the receiver. Setters return `self` for consumer convenience; the
reader/writer source does not exploit it.

- No statement chains two+ `set`/`create`/`add` on one receiver (`obj.setA(x).setB(y)`),
  including a multi-line chain that continues after a closing paren. A chain beginning
  with a factory (`AUTOSAR.getInstance().addXxx(...)`) is split by binding the shared
  object to a local first (`document = AUTOSAR.getInstance(); document.addXxx(...)`).
- Getter/attribute chains **used as values** (`ref.getDest()`,
  `event.getPeriod().getValue()`) are read-only sub-expressions — left as-is.

### 0013.1 Reader helpers mirror the model inheritance chain

A `readXxx` helper models the class's own attribute level and calls the reader helper
of its **direct model base** — it never re-reads an ancestor from outside:

- `readIdentifiable` → `readMultilanguageReferrable` → `readReferrable` →
  `readARObjectAttributes` (T/UUID + `addARObject`).
- `readImplementationProps` → `readReferrable` + the `SYMBOL` element
  (`ImplementationProps` is a direct child of `Referrable`, so its helper owns the
  `readReferrable` call).
- A concrete subclass reads only one level: `readExecutableEntityActivationReason`
  calls `readImplementationProps` (which handles `readReferrable`) plus its own element
  (`BIT-POSITION`) — never `readReferrable` again.

Calling `readReferrable` both in a base helper **and** in the subclass **double-registers**
the object: `readARObjectAttributes` → `AUTOSAR.getInstance().addARObject` →
`UUIDMgr.addObject` appends to `uuid_object_mappings[uuid]` with no dedupe, so duplicate
entries surface in `getObjects`/`getDuplicateUUIDs`. Fix = remove the explicit
`readReferrable` from the subclass call site (worked example: `readSymbolicNameProps` and
`readExecutableEntityActivationReason` each dropped their redundant call once
`readImplementationProps` gained it).

The writer keeps the same leveling (`writeImplementationProps` calls `writeReferrable` at
its own level) — the reader and writer must stay symmetric. A shared base reader helper's
existence is not evidence a given subclass calls it; audit each subclass
(`audit_class.py <Subclass>` — its `BASE` check verifies the call mechanically,
Rule 0025) or grep each subclass:

```bash
grep -nE '(readReferrable|readImplementationProps|readIdentifiable)\([^)]*\)' src/armodel/parser/arxml_parser.py
```

Verify (must return nothing):

```bash
grep -nE '(^|[^.a-zA-Z_])([a-zA-Z_][a-zA-Z0-9_]*)\.(set|create|add)[A-Z][a-zA-Z0-9_]*\([^)]*\)\.(set|create|add)' \
    src/armodel/parser/arxml_parser.py src/armodel/writer/base/arxml_writer.py
grep -nE 'AUTOSAR\.getInstance\(\)\.' \
    src/armodel/parser/arxml_parser.py src/armodel/writer/base/arxml_writer.py
```

After any reader/writer edit, run `npm run ruff-check`, `npm run black-check`, and the
full suite; the round-trip must remain lossless for every integration fixture.

### 0013.2 Matched reader/writer helper pairs (all types)

Names are paired **1:1 by suffix at every layer** — the two sides of a pair must carry the
**same name**. A cross pair (`setX1` on one side, `getX2` on the other) is incorrect and is
fixed by renaming to the common name, never by documenting the mismatch:

| Layer | Reader side | Writer side | Example |
|---|---|---|---|
| Model field accessor | `setXxx(value)` / `addXxx(item)` | `getXxx()` | `setValue` / `getValue` |
| Shared base structure | `readXxx(element, obj)` | `writeXxx(element, obj)` | `readEcucParameterValue` / `writeEcucParameterValue` |
| Concrete ARXML element | `readXxx(element, obj)` — populates the passed instance | `writeXxx(element, obj)` — emits + populates | `readEcucNumericalParamValue` / `writeEcucNumericalParamValue` |
| XML leaf / primitive type | `getChildElementOptional<T>(element, key)` | `setChildElementOptional<T>(element, key, value)` | `<T>` = `Numerical`, `VerbatimString`, `RevisionLabelString`, … |

- **Model classes (`src/armodel/models/**`) use only `getXxx` / `setXxx` / `addXxx` for
  field accessors** (plus `createXxx(short_name)` factories for `Referrable` children,
  Rule 0001.6). Never rename a model accessor to `readXxx` / `writeXxx`: those prefixes
  belong to the parser/writer helper layers (Rule 0033) and a `setXxx` → `writeXxx`
  sweep must never touch `models/`.
- This applies to **every** type, not just primitives: when a sync adds, retypes, or renames
  an attribute, **both sides of every affected layer** take the same suffix name in the same
  pass (model accessor, leaf helper, and the `readXxx`/`writeXxx` or `getXxx`/`setXxx`
  call sites that use them).
- Writer-side leaf helpers for `ARLiteral`-family types are **one-line delegations** to
  `setChildElementOptionalLiteral` — they exist for naming/type symmetry with the reader,
  not new serialization (precedent: `RevisionLabelString`, `DateTime`, `Numerical`).
- Never route a value through a helper typed/named for a **different** model class:
  - Writing a `Numerical` via `setChildElementOptionalNumericalValue(ARNumerical)`
    dereferences ARNumerical-only members (`getShortLabel()`, `_text`) → `AttributeError`.
  - Reading a spec type through the generic literal reader (`getChildElementOptionalLiteral`)
    materializes plain `ARLiteral`, so the model field no longer holds the spec class and
    `isinstance(value, <SpecType>)` round-trip assertions fail.
- Worked examples: `EcucTextualParamValue` (`VerbatimString` pair),
  `EcucNumericalParamValue` (`Numerical` pair). Anti-pairs found and fixed during sync:
  `get/setDefinitionRef` aliases renamed to spec-named `get/setDefinition`
  (EcucParameterValue, EcucModuleConfigurationValues); `setValueIRef`/`getValueIRef`
  backed by the wrong field `valueRef` (EcucInstanceReferenceValue — queued fix).

### 0013.3 Reuse `setChildElementOptionalRefTypeList` / `setAnyInstanceRefList` for plain ref-list wrappers

When a `write<Cls>` emits a `<KEY>S` wrapper whose sole content is `<KEY>` ref children
drawn from a `get<...>Refs()` list, call the shared helper directly —
`setChildElementOptionalRefTypeList` for `RefType` lists
(`src/armodel/writer/base/abstract_arxml_writer.py`) or `setAnyInstanceRefList` for
`AnyInstanceRef` lists (`src/armodel/writer/base/arxml_writer.py`):

```python
self.setChildElementOptionalRefTypeList(child_element, "ELEMENT-REF", collection.getElementRefs())
self.setAnyInstanceRefList(child_element, "COLLECTED-INSTANCE-IREF", collection.getCollectedInstanceIRefs())
```

The matching `read<Cls>` uses the paired plural getter — `getChildElementOptionalRefTypeList`
(`src/armodel/parser/abstract_arxml_parser.py`) or `getAnyInstanceRefList`
(`src/armodel/parser/arxml_parser.py`):

```python
for element_ref in self.getChildElementOptionalRefTypeList(element, "ELEMENT-REF"):
    collection.addElementRef(element_ref)
for instance_ref in self.getAnyInstanceRefList(element, "COLLECTED-INSTANCE-IREF"):
    collection.addCollectedInstanceIRef(instance_ref)
```

Do **not** hand-roll the wrapper and loop on either side:

```python
refs_tag = ET.SubElement(child_element, "ELEMENT-REFS")   # wrong: re-implements the helper
for element_ref in collection.getElementRefs():
    self.setChildElementOptionalRefType(refs_tag, "ELEMENT-REF", element_ref)

irefs_tag = ET.SubElement(child_element, "COLLECTED-INSTANCE-IREFS")   # wrong: same duplication
for instance_ref in collection.getCollectedInstanceIRefs():
    self.setAnyInstanceRef(irefs_tag, "COLLECTED-INSTANCE-IREF", instance_ref)

for child_element in self.findall(element, "COLLECTED-INSTANCE-IREFS/COLLECTED-INSTANCE-IREF"):   # wrong: re-implements the getter
    collection.addCollectedInstanceIRef(self.getAnyInstanceRefFromElement(child_element))
```

Nor add a thin per-class `write<Cls>Refs` / `read<Cls>Refs` wrapper whose body is a single
delegation to these helpers — call the shared helper from `write<Cls>` / `read<Cls>` itself.
The origin helpers already create the plural wrapper only when the list is non-empty and
emit each `<KEY>` child in XSD order (`key + "S"`), and `audit_class.py` traces that plural
wrapper through the literal `key` on both sides (`SET-LIST`, `XSD-MEMBERS`). Hand-rolled loops
duplicate the helper's logic across every release override.

---

## Rule 0014 — Deviation Tracking *(conventions from the project deviation tracker)*

Intentional spec/code deviations are recorded per class in the project's deviation
tracker, `docs/examples/method_deviation_by_class.md`. Each class entry has a header
and a deviation table:

```
## `ClassName`
- **PDF:** `AUTOSAR_<Platform>_TPS_<Template>.pdf`  | **page:** NN
- **Package:** `M2::AUTOSARTemplates::…`
- **Source:** `src/armodel/models/M2/AUTOSARTemplates/…/<ClassName>.py`

| Name in source code | Type (source) | Member name (spec) | Type (PDF) | Kind | Deviation |
|---|---|---|---|---|---|
| `<field>` | `<PyType>` | `<specMember>` | `<PDFType>` | `<kind>` | `<reason>` |
| — *(missing)* | `—` | `<specMember>` | `<PDFType>` | — | missing |
```

- The PDF `Kind` suffix (`Ref`/`TRef`/`IRef`/`Refs`) is appended to the member name and
  is recognized in matching (spec `type` kind `TRef` → implemented by `typeTRef`).
  `variationPoint`/`shortLabel` are excluded as framework-level.
- **Reason codes** (use precisely):
  - `missing` — spec attr has no code (but first check Rule 0001.10: a referenced class
    may need implementing first).
  - `type (spec many vs py single)` / `type (spec one vs py list)` — multiplicity
    mismatch. **To-fix**, not accepted: convert to the list/single shape and **remove**
    the row.
  - `type (PDF <X> vs py <Y>; parser <helper> produces <Y>)` — type deviation; only when
    the XML form forces it. Otherwise upgrade the parser/writer to the spec type (Rule
    0001.3) and clear the row.
  - `naming` — base-name mismatch. **To-fix**: rename and **remove** the row.
  - `atpDerived`, `present in XSD, absent from PDF table rendering; kept …`,
    `removed upstream: …; not modeled`, `added convenience property`,
    `legacy (<OLDER> Table N.M, pp.X-Y); removed in <TARGET>` — Rule 0019 merged
    legacy attribute; accepted once user-confirmed at 9b,
    `atp.Status="obsolete"/"removed" in <RELEASE>` — Rule 0044 status review.
  - **`atp.Status="removed"` members follow Rule 0044, not the legacy merge path.**
    A `removed` member is not modeled by default; if a field is retained (Rule 0015
    fixture carve-out or a confirmed Rule 0019 merge), a non-empty value is skipped
    silently on write — never emitted, no raise, no warning, regardless of
    `options={"warning": True}` — and an unset value writes nothing. An `obsolete` member is written with
    one deduped release-bearing warning per (class, tag) per save. `audit_class.py`'s
    `XSD-REMOVED` check (Rule 0044) lists both statuses for 9b review; it does not
    require modeling a `removed` member.
- **Stale rows are removed, not left:** a `naming`/`type`/`missing` row for a member that
  is now correctly implemented is removed in the same pass. A surviving such row means
  the field-to-spec cross-check has not actually been done.
- A class with no deviations records `No deviations — …` with a one-line summary.
- **The `# Spec verified:` stamp (Rule 0012.1) is not set while any non-`atpDerived`/
  non-`convenience` deviation remains unresolved.**

---

## Rule 0015 — XSD vs PDF/markdown attribute authority *(added after the Obd*ServiceNeeds sync)*

When the XSD and the human-readable PDF/markdown spec tables disagree on a class's
**attribute set**, the **PDF/markdown tables are authoritative** for what the model class
contains. This is the final arbiter; it overrides the former "keep XSD-only attrs as a
rendering gap" guidance in Rule 0001.3.

- **XSD-only attributes are not added.** If an attribute exists in the XSD (an element or
  attribute, including one carrying `atp.Status="removed"` or `atp.Status="obsolete"`)
  but is **absent from the class's PDF `Attribute` column and from the clean markdown
  table**, it is **not** modeled as a field/accessor pair. Do not add it "because the
  XSD has it." If it was already added, **remove** the field(s) and revert the parser
  reader, writer, and reader/writer/unit tests accordingly — the model must match the
  PDF/markdown exactly — **unless an integration fixture carries the element** (next
  bullet) or Rule 0044's status policy applies to a retained legacy field.
- **Fixture carve-out — a carried element stays.** Fixtures are never edited and the
  round-trip over them must stay lossless (Rule 0001.3, Rule 0013.1), so when a file
  under `tests/integration_tests/` carries the element, the attribute **stays modeled**
  exactly as it is: field, accessors, reader and writer support, and tests are kept.
  Record it as an accepted deviation with the reason code
  `present in XSD, absent from PDF table rendering; kept — carried by integration fixture <fixture file>`
  (Rule 0014); it does not block the stamp. Remove the attribute only if the user
  agrees to change the fixture — never to make a removal pass. An attribute that is
  also documented in an older verified corpus is the Rule 0019 combine case instead.

- **AP-only carve-out — `mmt.RestrictToStandards` is evidence, not an obstacle.** An XSD
  group element whose tags appinfo restricts it to exactly one platform
  (`mmt.RestrictToStandards="AP"`) is often absent from the class's defining CP table
  while being documented in that platform's template document (typically
  `AUTOSAR_AP_TPS_ManifestSpecification`). When that platform's clean markdown table
  lists the attribute for this class, the element **is a legitimate member source**:
  model it — field, accessors, reader and writer coverage gated by the releases whose
  XSD declares it — exactly as if the defining table had listed it. Back it with a
  **second `# Spec:` line** citing the platform document and table (a same-release
  cross-document citation; `SPECLINE`/`CITATION` accept multi-citation blocks), and set
  that member's checklist row `release` to the corpus that supplied its verbatim `Note`.
  The restrict value itself is preserved nowhere — it is provenance evidence, never a
  field. An element restricted to a platform whose corpora document **no** table for the
  class stays unmodeled under the first bullet; record it as an accepted
  `not modeled (<platform>-only)` deviation. `audit_class.py`'s `AP-ONLY` check lists
  the modeling state of every AP-only element: modeled → ok (with a hand-off note when
  no `# Spec:` line cites an `AUTOSAR_AP_TPS_*` document); not modeled → INFO hand-off
  for the 9b confirmation — an unmodeled AP-only element is not drift, backfilling the
  existing classes is a separate ruling.
- **Worked example (PortInterface, R26-11).** The `NAMESPACES` group element carries
  `mmt.RestrictToStandards="AP"` and is absent from the defining CP SWCT Table 4.1, but
  AP ManifestSpecification Table 4.7 documents `namespace | SymbolProps | *`. It is
  modeled as `namespaces: List[SymbolProps]` + `createNamespace(short_name)` /
  `getNamespace(short_name)` / `getNamespaces()` (a Referrable child → `createXxx`, Rule
  0001.6), with `# Spec: AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 4.7, p.164` as
  the second citation line and the writer emitting `NAMESPACES` only on the releases
  whose XSD declares it (`R4.3.1 - R26-11`).
- Treat an XSD-only attribute as an upstream XSD artifact, **not** a rendering gap to
  preserve. The Stale-XSD caveat in Rule 0001.3 reaches the same conclusion: no field.
- **`atp.Status="obsolete"` / `"removed"` members follow Rule 0044.** A `removed` group
  element is **not** modeled by default; a retained field skips a non-empty value
  silently on write (never emitted, no raise, no warning, regardless of
  `options={"warning": True}`), and unset writes nothing; an `obsolete` element is written with one deduped release-bearing
  warning per (class, tag) per save. `audit_class.py`'s `XSD-REMOVED` (Rule 0044) lists
  both statuses for 9b review; it does not fail an unmodeled `removed` member. A field
  retained for an integration fixture (fixture carve-out) must honor the same status
  policy on write.
- **Scope.** This rule governs *attribute membership only*. It does **not** relax:
  - type-typing (Rule 0001.3 still applies — kept attributes use the spec-typed reader
    `getChildElementOptional…` / writer `setChildElementOptional…` helpers and
    `Optional[PositiveInteger]` etc.);
  - reader/writer coverage for attributes that *are* kept (Rule 0001.7);
  - the "no fabricated attributes" direction (Rule 0001.3) — both point the same way:
    model only what the PDF lists, add nothing the PDF lacks.
- **Worked example (Obd*ServiceNeeds, R23-11).** The XSD defines `DATA-LENGTH`,
  `INFO-TYPE`, `PARAMETER-ID`, `STANDARD`, `ON-BOARD-MONITOR-ID`, `TEST-ID` on the OBD
  service-needs classes, but PDF Tables 13.47–13.49 and the clean DEXT 5.9 / BSW D.44
  markdown omit them. The synced model now matches the PDF: `ObdInfoServiceNeeds` and
  `ObdPidServiceNeeds` are attribute-less (inherit `DiagnosticCapabilityElement` only);
  `ObdMonitorServiceNeeds` keeps only `applicationDataTypeRef`, `eventNeedsRef`,
  `unitAndScalingId`, `updateKind`. The dropped XSD-only members are recorded as accepted
  `removed upstream: …; not modeled` deviations where the XSD element carries
  `atp.Status="removed"` (listed for 9b status review by Rule 0044 `XSD-REMOVED`); members
  without that marker are simply not modeled.

---

## Rule 0016 — Class Closure & Spec Availability Discovery *(Phase 0)*

Pre-flight phase. Runs once per sync invocation before the per-class 9-step loop
(Steps 1–9). Produces the ordered sync queue and resolves spec-source availability
for every related class. The 9-step workflow assumes this closure exists.

### 16.1 Build the related-class closure

For input class C, the closure contains:

- C itself.
- **Inheritance chain** — every class named in C's `Base` column (markdown), walked
  transitively up to `ARObject`/`Identifiable`/`ARElement`. Each named base is in the
  closure.
- **Member types** — for every row in C's `Attribute` column, the referenced type:
  - `ref`/`tref`/`iref` target (the `<name>InstanceRef` element type for `iref`).
  - Aggregated child type (`aggr`).
  - Shared enum type.
  - Primitive container type (a class with a `Primitive <Name>` table — Rule 0001.10).

Recursion depth: member types of member types are **not** pulled in automatically;
each closure class gets its own Phase 0 pass when its sync turn arrives. Only the
referenced classes of C are collected here.

**Read the rows with the helper, not by grepping the markdown.** The corpus renders class
tables as very wide, page-split markdown; grep cannot reliably tie a row to its table.
`python .agents/skills/sync-autosar-class/spec_table.py <C> [<Base> ...]` prints, for the
newest release carrying each table, its `Package`, `Base` and `Attribute | Type | Mult. |
Kind` rows (PDF line-wrap spaces removed), using the same table attribution as
`audit_class.py`; `--all` adds the older releases and `--json` is machine-readable. The
member type is the **Type** cell, never the attribute name. A class with no markdown table
exits 1 — continue with the PDFs (16.3) before calling it missing. Regression tests:
`.agents/skills/sync-autosar-class/tests/test_spec_table.py`.

### 16.2 Confirm the closure with the end user (gate)

Before locating any spec sources, present the **entire collected set** to the end
user for confirmation. This is a *membership* gate — distinct from the
missing-class resolution gate in 16.4, which decides Skip-vs-XSD for classes that
later turn out to be unfindable.

Present, for every collected class:

- its **role** — `input` (C), `base` (a transitive parent), or `member`
  (referenced by one of C's `Attribute` rows);
- for member types, the **referencing attribute** (the row that pulled it in), so
  the user can judge why each class is in the set.

Ask one question: *is this set correct and complete — any class to add or drop?*

- **Confirm as-is** → proceed to 16.3 (locate spec source).
- **Add a class** → re-collect the closure (the added class may pull in its own
  parents/member types) and re-present.
- **Drop a class** → remove it and re-present; any attribute that now references
  nothing is recorded as a placeholder (Rule 0001.10).

Do **not** locate specs, resolve missing classes, or build the queue until the
user confirms the set. A class the user drops never enters the queue; a class the
user adds is ordered as a member type.

### 16.3 Locate spec source for each closure class

For each class K in the closure:

1. `grep "Table N.M: K" autosar/<release>/markdown/*.md`, newest corpus first (order
   from `src/armodel/release.py`; `CP_TPS` + `FO_TPS` naming for R23-11 and later).
2. Found → record `source = <release> markdown`, capture `Table N.M` id, table name,
   `Note`, `Attribute` rows, `Base` column.
3. Not found in the newest corpus markdown → search that release's PDFs with the
   page-number script (`python .agents/skills/sync-autosar-class/pdf_page.py
   <ClassName>` — it scans every `autosar/<release>/pdf/` directory) for K's table.
4. Found in PDF only → record `source = pdf` and re-extract via the same markdown
   convention; if the PDF is the only carrier, mark `source = pdf-only`.
5. **Not found in the newest corpus → walk the older corpora, newest-first:**
   `grep "Table N.M: K" autosar/<release>/markdown/*.md` for each older release
   present under `autosar/` (pre-split R4.x corpora use `AUTOSAR_TPS_*.md` — no
   `CP_`/`FO_` platform prefix). Found → record `source = <release> markdown`; not
   found there → check `autosar/<release>/pdf/` the same way. K then syncs
   **end-to-end against that release**: `p.NN` from its PDF, marker
   `# Spec verified: <release>`, and `release = <release>` on every checklist row
   (Rule 0002 / Rule 0012.1). K is **not** `missing` and **not** XSD-only.
6. **Not found in any `autosar/<release>/` corpus → search external PDF-only corpora
   on disk before declaring the class missing or XSD-only.** Typical root:
   `../autosar_standard/Classic_Platform/Releases/<release>/01_Standard/*.pdf`. Use
   `pdf_page.py --root <dir>` (repeatable) or a direct pypdf caption scan over
   `**/*.pdf` under each root; work newest-first by the release in the path. A hit
   here is **not** XSD-only: record `source = <release> external pdf`, capture the
   `Table N.M` id, `Note`, `Attribute`/`Literal` rows and `Package`/`Base` rows from
   that PDF table, and sync end-to-end against it (`p.NN` from that PDF, marker
   `# Spec verified: <release>`, `release = <release>` on every checklist row).
   Worked case: `SoAdProtocolType` has no table in any `autosar/*/markdown` corpus,
   but R4.0.3 `AUTOSAR_TPS_SystemTemplate.pdf` Table 5.87, p.198 (external corpus)
   is an `Enumeration` table — syncing from it, not from the R23-11 XSD tag, is
   required.
7. **XSD-only is provisional — re-check at every 9a.** A corpus added after the
   initial sync can supply a Class/Enumeration table that was absent when the
   XSD-only stamp was written (e.g. R22-11 adaptive added 2026-12-19 supplied
   `ComFindServiceGrant` Table 10.80, p.480). Re-scan all
   `autosar/<release>/markdown/*.md` captions: on a hit, sync end-to-end from the
   **newest** corpus carrying the table, replace `# XSD verified:` with
   `# Spec verified: <RELEASE>`, and restore the PDF `Note` verbatim including
   `Tags:`/`Stereotypes:` tails (Rule 0012.2.5.3). `audit_class.py CITATION`
   enforces both the stale XSD-only and the older-stamp cases as FAIL.
8. Not found in any corpus on disk → record `source = missing`.

> **Class-scoped only.** The fallback switches the *whole class* to the older release.
> If the class **has** a newest-release table but individual attributes exist only in
> the older corpus, do **not** switch the class — apply **Rule 0019** (cross-release
> legacy attribute merge) to those attributes instead.

### 16.4 Missing-class resolution (interactive, batched)

For every class recorded `source = missing`, present a **single batched**
`AskUserQuestion` to the user. Do not sync any further until the user answers —
the choice gates how each missing class is treated in the queue.

Per missing class, two mutually-exclusive options:

- **Skip** — the class is excluded from this sync pass. Record in the deviation
  tracker (Rule 0014) with reason `class not in markdown/PDF — skipped per user`.
  Any attribute of C that references it uses a placeholder (Rule 0001.10) and the
  `# Spec:` line stays without the stamp.
- **Derive from XSD** — read the bundled `src/armodel/validation/schemas/<release>/<schema>.xsd` (release ↔ schema map in
  `src/armodel/release.py`), for K's complexType. K is
  then synced as an XSD-only class: no `# Spec verified: <RELEASE>` marker
  (Rule 0002 / Rule 0012.1 exception). The `# Spec:` line names the upstream document
  when known and cites the XSD file **and line number** (`grep -n 'name="<K>"'
  src/armodel/validation/schemas/<release>/<xsd-file>`), and once K is fully synced from the XSD with no
  deviation it carries
  `# XSD verified: <xsd-file>` (e.g. `# XSD verified: AUTOSAR_00052.xsd`) with
  method rows `[x]`; checklist rows stay all-`[ ]` only if K was not yet synced.
  The 9-step workflow still runs for K, but Step 1 derives attributes from the XSD
  group, not a PDF table.

If multiple missing classes, one `AskUserQuestion` call lists all of them
(multi-select per class). The agent must not invent a third option or proceed
without the user's decision.

### 16.5 Build the ordered sync queue

Order the closure **dependency-first**: a class that other queued classes depend
on is generated (queued) **before** its dependents — never the reverse.

1. Topological order over the closure's dependency edges: a class referenced by
   another queued class (as a `Base` or as an `Attribute` member type — `ref` /
   `tref` / `iref` target / `aggr` child / shared enum / primitive container)
   comes **before** the class that references it.
2. **Bases before member types**: all `Base`-chain classes are queued first,
   each chain deepest-ancestor-first (root-last) — this is the same rule
   applied to the `Base` edges, and it fixes the order between sibling bases
   of unrelated classes (any deterministic base-first order is valid; keep
   closure-collection order among independent chains).
3. Ties left after 1–2 (member types with no dependency between them) keep
   spec-row order of C's `Attribute` column.
4. C last.

A queue where a dependent class precedes the class it references is malformed —
the member type would not exist when the dependent's Step 3 needs it, inviting
fabrication (Rule 0001.10). If dependency order and spec-row order conflict,
dependency order wins.

Skip classes that already carry `# Spec verified: <RELEASE>` **unless** the spec
changed (Rule 0012.3 drift) or the class is being extended — those re-enter the
queue at Step 1. The skip is conditional: run `audit_class.py <Class>` on each and
skip only on a PASS. A FAIL, a legacy
4- or 5-column checklist (Rule 0023), or a marker for another corpus queues the
class at Step 1 like an unstamped one.

An un-stamped member type is **not** skipped — it is queued. A member type that
**exists but is a stub** (no `# Spec verified:` marker, or its fields/literals don't
match its own table) counts as missing and is queued for the same pass exactly like an
absent class (Rule 0001.10) — e.g. an enum member type whose `Literal` rows don't match
its `Enumeration` table, or a class whose `Attribute` rows are missing/fabricated.
"Exists in the codebase" is not a stamp; verify the marker before treating a member
type as already-synced.

A class marked Skip in 16.4 stays out of the queue; a class marked XSD-derived
enters the queue with the XSD-only flag.

### 16.6 Phase 0 output — the persistent sync todo list

Phase 0 produces a **sync todo list persisted to a repo file**:
`docs/plan/sync-todo/<InputClassName>.md` (one file per sync run; the input class
names the file). **The queue lives in this file, never only in the conversation**
— a conversation-only queue dies with the session and loses the 16.4 Skip/XSD
decisions with it.

File format:

```markdown
# Sync todo: <InputClassName>

Input class: <InputClassName> · Generated: <YYYY-MM-DD> · Queue order = row order
(resume = first class row still `[ ]` and not deferred to a batch 9b; all class rows `[x]` = sync finished)

## Queue (dependency-first)
- [ ] `ParentK` (base · R23-11 markdown · Table A.B)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
- [x] `ParentJ` (base · markdown · Table C.D · commit abc1234)
- [ ] `MemberK` (member · xsd-derived · XSD-only → `# XSD verified:` once synced (16.4))
- [ ] `LegacyK` (member · older corpus (e.g. R4.3.1) markdown · Table 6.200 → marker = that release (16.3 fallback))
- [ ] `C` (input · R26-11 markdown · Table X.Y)

## Not queued (16.4 decisions)
- MemberK2 — Skip per user; deviation row recorded (Rule 0014).
```

- One **class row** per queued class, in 16.5 order (dependency-first: deepest
  ancestor first, referenced member types before their referrers, input class
  last), with role · source (release + carrier) · table · notes in the parentheses. The parenthetical
  notes carry what later sessions need: `enum` (Steps 5/6 N/A — round-trip via
  the consuming class), `XSD-only` (no marker until synced, then
  `# XSD verified: <xsd-file>` — 16.4), `<release> markdown` (16.3 fallback —
  no table in the newest corpus; marker and per-row release = that older release),
  `drift <RELEASE>` (re-opened
  row), and the commit hash once finished.
- The class name in a row is **backticked** (`- [ ] `ParentK` (…)`).
  `scripts/regen_sync_todo.py` recognises only that shape: a row written
  without the backticks is invisible to `SyncTodoIndex.md` and
  `sync-report.md`, and their `--check` then passes vacuously.
- **Every queued class row carries a 9-step sub-checklist** — the exact step
  names from Rule 18.1, all `[ ]`, **written when the file is first created in
  Phase 0**, before any class is synced. The steps are part of the file from the
  start so they can never be missing from the todo list. A step checkbox flips
  `[x]` the moment that step finishes (Rule 18.2 — same moment as the session
  todo); a legitimately N/A step is checked with the reason appended
  (`- [x] Step 5 — … (N/A: standalone enum)`). A finished class row keeps its
  sub-checklist fully `[x]` as the audit trail of the run.
- A class row flips `[ ]` → `[x]` only per Rule 0017.2 (commit hash recorded in
  the parenthetical) and **only when all 9 of its step checkboxes are `[x]`**.
  Classes resolved **Skip** in 16.4 never get a queue row —
  they are listed under "Not queued" so the decision survives session death.
- **A class deferred to the batch 9b (Rule 0017.2) stays `[ ]`** with Steps 1–8 `[x]`
  and an unchecked Step 9 line that carries the evidence and the `sync commit`:

  ```markdown
  - [ ] Step 9 — Verify (9a) + confirm (9b) — 9a passed <date> (<battery evidence>); 9b deferred to batch confirmation (user instruction); sync commit `0a1b2c3d4`
  ```

  It flips `[x]` only when the batch ask confirms it (Rule 0026), which checks Step 9
  and the row in the same edit — the all-9-`[x]` condition above is for a class
  finished by its own session.
- Every queued row carries its full 9-step sub-checklist — there is no marker-only
  row shape (the former already-verified short-circuit row was removed with the
  Rule 0017.1 short-circuit on 2027-01-02).

- Already-stamped classes skipped by 16.5 are not queued either; list them under
  "Not queued" with "already stamped `# Spec verified: <RELEASE>`".
- The Phase 0 session **ends** after writing this file. Every 9-step run happens
  in its own fresh session (Rule 0017).

The 9-step workflow (Phase 1) consumes this file one row at a time.

### 16.7 Class-row checkbox lines stay short *(added after the Group 4, 2026-09-18 incident)*

The parenthetical after the class name in the row format above is for the short,
fixed fields only — role · source (release + carrier) · table id · a one-clause
tag (`enum`, `XSD-only`, `<release> markdown`, `drift <RELEASE>`, the commit hash).
It is **not** a place for the Step 1 finding write-up, base-chain reasoning, or
deviation analysis. That text is long and rich in markup (nested backticks,
arrows, em/en dashes), and its presence on the same line as the `- [ ]`/`- [x]`
checkbox has repeatedly made the checkbox unreliable to toggle with exact-line
text edits — on Group 4 (2026-09-18), six fully-synced and user-confirmed rows
stayed stuck at `- [ ]` for an entire follow-up session because every attempt to
flip the checkbox on that line either failed to match or risked corrupting a
neighboring row.

Put the long write-up on its **own bullet directly under the class row**, never
appended to the row itself:

```markdown
- [ ] `DiagnosticControlNeeds` (input · R23-11 markdown · Table 13.63)
  - Note: own table = Swc TPS Table 13.63, p.812; concrete Class; Base
    most-derived = `DiagnosticCapabilityElement` — FIXED from src's
    `ServiceNeeds` (Rule 0001.2); dispatch was MISSING → added full 5-place
    pattern + `createDiagnosticControlNeeds` factory.
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  ...
```

- A class-row line longer than roughly 200 characters is a signal this rule is
  being violated, not a tolerable variance — split it before doing anything else
  to that row.
- If a prior session already wrote a row in the long, single-line shape, the
  **next edit that touches that row** (a step checkbox flip, a 9b confirmation,
  a `[ ]` → `[x]` finish) must also split it into the short-row + separate-note
  shape as part of the same edit — do not toggle the checkbox in place and leave
  the long line intact "for later."
- **Never work around a failed row edit with an out-of-band note.** If a
  checkbox edit fails, the fix is to shorten/restructure the row (above), not to
  record the class's status in a side "Confirmed Status" or "Batch confirmation"
  section elsewhere in the file — see Rule 0017.4.

---

### 16.8 Dependency-stamp gate — unstamped member-type blockers *(added after the ComFindServiceGrantDesign → RPortPrototypeInExecutableInstanceRef incident, 2026-12-27)*

"Exists in the codebase" is not a sync guarantee (16.5): a member-type class that
already has a model class and a parity checklist but no `# Spec verified:` /
`# XSD verified:` marker is still an **unsynced stub dependency**. A class MUST NOT
reach 9b while any modeled member-type dependency (the classes referenced by its
stored members and accessor annotations, excluding primitives and checklist-less
helpers) lacks a provenance marker.

- `audit_class.py` emits `DEP-STAMP` for this gate: a `WARN` naming each unstamped
  dependency class, its module and the consuming accessor (`ok` when every modeled
  dependency is stamped or none exists). Every `DEP-STAMP` WARN is a 9b blocker, not
  a hand-off to waive silently.
- At **Step 1** of every class — especially a row coming from a re-queued backlog —
  run `audit_class.py <Class>` (or at latest at Step 7 / 9a). When `DEP-STAMP` warns,
  insert the unstamped dependency class(es) into the sync queue **dependency-first**
  and sync them before returning to the dependent class. If the user explicitly
  defers a dependency at 9b, record the deferral in the 9b ask and in the class's
  Step 8 deviation note; a later session must still treat it as open queue work.
- Only modeled classes with a parity checklist containing a `# Spec:` line are
  checked; primitives such as `RefType` / `Boolean` and checklist-less helpers are
  ignored.

## Rule 0017 — Per-class session loop, commit & completion

Phase 1 execution discipline: one class per fresh session, a commit per finished
class, and an explicit whole-sync termination condition. This rule exists because
the per-class workload (verbatim Note diffs per member, the 9b checklist) degrades
silently in a context loaded with earlier classes, and because conversation-only
state (queue, Skip/XSD decisions) is lost the moment a session dies.

### 17.1 Entry — resume, never rebuild

- On every skill invocation, check for `docs/plan/sync-todo/<ClassName>.md` first.
  **File exists ⇒ resume:** read it. Do **not** re-run Phase 0, re-collect the closure,
  or re-ask the 16.2/16.4 gates — they were already confirmed when the file was
  written. **File missing ⇒ run Phase 0** (which ends by writing it).
- **Take the first row that still owes sync work** — a `[ ]` row that is not deferred
  to the batch 9b (17.2). A deferred row does not block the queue: the next class
  syncs in a new session and the batch ask (Rule 0026) confirms the deferred rows
  together. If the user is present and wants a deferred row confirmed now, re-run the
  class-scoped battery in this session and send a one-class 9b ask instead of syncing
  on.
- **Run `audit_class.py <ClassName>` on that row, then resume where the table says.**
  The audit is the cheapest moment to learn a class is stale, and its verdict
  overrides what the checkboxes claim:

  | Row state | Audit | Resume at |
  |---|---|---|
  | 9 steps `[ ]`, marker in the class's own body | any | Step 1 — the full workflow; a marker is provenance, never a skip (remove a stale marker first: audit FAIL or a Rule 0023 legacy checklist; replace the marker at 9b) |
  | 9 steps `[ ]`, no marker | any | Step 1 — the full workflow, both Red→Green pairs |
  | steps 1–k `[x]`, the rest `[ ]` | PASS | step k+1 |
  | steps 1–k `[x]`, the rest `[ ]` | FAIL | re-open the step the failing check maps to (Rule 0006.1 table); redo it and the steps after it |
  | deferred to the batch 9b (a 17.2 evidence line) | any | never resumed as sync work — Rule 0026's batch ask confirms it; take the next non-deferred row |

  A row with checked steps is one a session died inside. On a PASS its checked steps
  are not re-walked: their tests already exist (do not re-create Step 2's Red — run the
  existing model test instead), and 9b re-verifies every step's output against the
  rules. A FAIL is the one piece of evidence that a checked step drifted, which is why
  it re-opens steps.
- **No already-verified short-circuit (removed 2027-01-02, user ruling).** The former
  marker-based skip — a stamped class with an audit PASS, a 6-column checklist and
  clean deviation checks was confirmed and its row flipped without running the 9
  steps — no longer exists. A marker in the class body is provenance, never a
  substitute for the workflow: every row a session takes runs the full 9 steps, and
  the 9b confirmation replaces (never appends) the marker. An audit FAIL on a stamped
  class is drift (Rule 0012.3): remove the marker at session start.
- **One class per session.** After a class leaves 9a — confirmed, or deferred to the
  batch (17.2) — stop and tell the user to start a new session for the next class,
  even when the context "still feels fresh". A session may run Phase 0 (then stop) or
  exactly one 9-step class, never both, never two classes. **A user request to continue
  in-session does not override this rule** — neither the agent nor the user can detect
  the silent degradation of the 9b verbatim diffs, and the persistent todo file makes a
  fresh session cost near zero (16.6); explain that and stop.
- **Drift/extension exception:** to re-sync a class whose row is already `[x]`
  (Rule 0012.3 drift or an extension), the user must say so explicitly; reset
  that row to `[ ]` with a `drift <RELEASE>` note, then sync it in a fresh
  session.

### 17.2 Finish — commit, then mark `[x]`

A class is **finished** only after Step 9b passes (user confirmed every item) **and**
the `# Spec verified:` marker — or, for an XSD-only class, the `# XSD verified:`
marker — is written.
Then, in this order:

1. **Commit** the class's changes to the **current feature branch**: model
   source, mirrored model test, parser/writer tests, parser, writer, deviation
   tracker updates, and the todo file itself. Message: `feat: <ClassName> synced.`
   If the working branch is `main`, ask the user which feature branch to use
   before committing.
2. **Mark the todo row `[x]`** and record the commit hash in Notes — in the same
   commit (or an immediate follow-up commit amending the todo file and the regenerated reports — `docs: record <ClassName> sync commit hash + regenerate reports.`).
3. **Regenerate the derived reports** — run `python3 scripts/regen_sync_todo.py
   --write` so `docs/plan/sync-todo/SyncTodoIndex.md` and `sync-report.md` pick
   up the `[x]` flip (row status, commit cells, report Summary counts/percent),
   then `python3 scripts/regen_sync_todo.py --check` must pass (exit 0). The
   regenerated reports go into the same commit as the row flip / hash record —
   a stamp or row change committed with stale reports is an incomplete commit.
   The two report files are pure derivations of the Group files: **never
   hand-edit them**; the same regeneration applies whenever a queue row is
   added or its status otherwise changes, not only at 9b.
4. **Report and stop.** Tell the user: class finished (hash), N of M rows done,
   start a new session for the next class — or, if all rows are `[x]`, that the
   sync is complete.
**No `[x]` before the commit exists** — the hash is part of the row. **No deferred
bulk commit** ("I'll commit after all classes") — a session death then loses every
finished class's work.

**Deferred 9b — the one sanctioned interim state.** When 9a is clean in this session
and the user has not confirmed 9b by the time the session ends — no answer, or an
explicit "I'll confirm it with the batch" — the class is *code-complete and committed: unstamped, deferred to the batch 9b* — not left uncommitted in the working tree:

1. **Marker withheld.** No `# Spec verified:` / `# XSD verified:` line is written;
   the method rows stay `[x]`.
2. **Commit the class's work** — the same file set as step 1 above. Message:
   `feat: <ClassName> synced (9b deferred).` On `main`, ask which feature branch to
   use, as above.
3. **Write the evidence on the Step 9 line and leave it unchecked** (the hash is an
   example; record it in a follow-up commit carrying the todo file and the regenerated reports
   (`docs: record <ClassName> sync commit hash + regenerate reports.`), exactly as
   step 2 records it for a finished class):

   ```markdown
   - [ ] Step 9 — Verify (9a) + confirm (9b) — 9a passed 2026-12-12 (audit PASS; class model test + parser/writer test files + 0022 gate passed; npm run lint incl. ty clean; black-check clean; integration round-trip passed); 9b deferred to batch confirmation (user instruction); sync commit `0a1b2c3d4`
   ```

   Write `(user instruction)` only when the user asked for a batch; otherwise
   `(no 9b answer before session end)`. Keep the `sync commit` token spelled exactly
   like this — `scripts/regen_sync_todo.py` harvests it. Older rows spell the same
   state `9b deferred to batch stamp` or `9b DEFERRED to batch stamp confirmation`;
   they are the same state, not a defect to rewrite.
4. **Row `[ ]`, Step 9 `[ ]`.** The class row and its Step 9 checkbox stay unchecked
   and the Step 9 session todo stays open; regenerate the reports (step 3 above
   applies to any row change), then report and stop. The row is picked up by the next
   batch ask (Rule 0026), not by a sync session (17.1).

The state protects a session's work — the same reason "no deferred bulk commit"
exists — and nothing more. It does **not** mean the class is synced: only the marker
does (Rule 0012.1), the row is not `[x]`, and the sync is not finished (17.3). The
evidence line is what lets a later session tell a deferred row from one that died
before 9a.

**Not allowed inside the state:** writing the marker because "9a passed"; flipping the
row or Step 9; a deferred line whose 9a was not run or not clean in that session (a
failing 9a is a defect to fix, not a pending confirmation); using the state for a
confirmation the user already gave (17.4).

### 17.3 Termination — all rows `[x]`

After marking a row `[x]`, re-read the todo file: every queue row `[x]` ⇒ the sync
is **finished**. Report the summary (classes synced, commit hashes, remaining
deviations, "Not queued" decisions). Any `[ ]` remaining ⇒ the next session picks it
up (17.1). Never declare the sync finished while a `[ ]` queue row exists.

A row deferred to the batch 9b is such a `[ ]` row, and it keeps the sync unfinished.
When the only open rows are deferred ones there is no sync work left: say so, send
the batch ask (Rule 0026), and do not start another class to fill the session.

### 17.4 Forbidden workarounds

- Keeping the queue/sync map only in the conversation (Rule 0016.6).
- Rebuilding the queue by grepping `# Spec verified:` stamps instead of reading
  the todo file — stamps carry no queue order, roles, or Skip/XSD decisions.
- Syncing a second class "because the context still feels fresh" (17.1).
- Marking `[x]` without a commit hash, or deferring commits to the end (17.2).
- Re-running Phase 0 when the todo file already exists (17.1).
- Deferring a 9b the user already gave — writing `9b deferred to batch
  confirmation` on the Step 9 line instead of capturing the confirmation the
  moment it arrives. The deferred-9b state (17.2) exists only for a confirmation
  the user has not given yet, or explicitly postponed to a batch; a
  deferred-confirmation note is never the confirmation, and a deferred line
  without that session's 9a evidence and `sync commit` is a placeholder.

- Recording a class's confirmed/finished status in a side note ("Confirmed
  Status", "Batch confirmation") instead of flipping the class row and its
  Step 9 line in place (Rule 0016.7) — the row **is** the single source of
  truth for the 17.3 resume/termination check; a side note papers over a
  failed row edit instead of fixing it, and produces exactly the drift a
  2026-09-18 cleanup pass on Group 4 had to reconcile by hand.
- Skipping the 17.2 step-3 report regeneration with "the daily automation
  regenerates them anyway" — the automation's run is separate and can lag;
  `regen_sync_todo.py --check` failing right after your commit is **your**
  regression.
- Skipping it with "the stamp is comment-only, nothing to regenerate" — the
  `[x]` flip changes row status, commit cells and the report Summary
  percentages; only the script records them.
- Hand-editing `SyncTodoIndex.md` / `sync-report.md` "just this one row" —
  they are generated files; hand edits are overwritten by the next regen and
  drift from the Group files. Run the script with `--write` instead.

### 17.5 Autonomous mode — chaining classes

When the user asks the sync to run **automatically** (e.g. "continue the sync
automatically", "do the remaining classes in one go"), automation relaxes exactly
**one** thing: the **between-class session pause** (17.1). Everything else is
unchanged:

- **9b stays mandatory for every class, in every mode.** Present the complete 9b
  checklist to the user and wait for explicit confirmation before writing
  `# Spec verified:` — automation never self-stamps from subagent evidence
  (user correction, 2026-08-21).
- **Chaining = isolated per-class subagents.** The orchestrator dispatches one
  subagent per class — a fresh context each, which is what preserves 17.1's
  no-degradation property — applies the subagent's result, then presents 9b to
  the user itself. The orchestrator session never runs a second class's 9-step
  workflow in its own context.
- After the user confirms 9b for a class: write the stamp, do the 17.2 commit,
  flip the todo row to `[x]` with the hash, then dispatch the next class
  **without** asking the user to start a new session.
- **An unanswered 9b neither stops the chain nor stamps anything.** A subagent whose
  class finished 9a with no user confirmation leaves it in the deferred-9b state
  (17.2 — committed, unstamped, evidence on the Step 9 line); the orchestrator moves
  to the next class and puts every such row into one batch ask (Rule 0026) for when
  the user returns. What still **stops the chain**: a subagent failure or a red 9a —
  fix it or leave the row open, never stamp over it. The gate is never *skipped*:
  every deferred row still owes its explicit confirmation before any marker is
  written.

## Rule 0018 — Step-level session todos (per class)

While running the 9-step workflow, mirror the steps into the **session todo
list** so per-step progress is visible and verifiable in real time. This rule
exists because a 9-step run is long: without step-level todos, "which steps are
actually done" lives only in the conversation, and a skipped or half-finished
step (e.g. Step 4 wipe skipped on some members, Step 5 written after Step 6)
surfaced nothing until 9b — or never.

### 18.1 Create — 9 todos at workflow start

Immediately after taking the `[ ]` row (17.1) and **before starting Step 1**,
create exactly **9 session todo items** — one per workflow step, named:

1. `Step 1 — Sync members & description from spec`
2. `Step 2 — Write model class unit test (Red)`
3. `Step 3 — Implement model class (Green)`
4. `Step 4 — Sync docstrings (wipe + rewrite)`
5. `Step 5 — Write reader/writer round-trip test (Red)`
6. `Step 6 — Update parser & writer (Green)`
7. `Step 7 — Update checklist comment`
8. `Step 8 — Deviations`
9. `Step 9 — Verify (9a) + confirm (9b)`

Not fewer. Merging steps into one todo (`"Steps 2+3 model TDD"`,
`"Steps 5+6 reader/writer"`) hides exactly the Red→Green ordering Rule 0006
exists to enforce.

### 18.2 Check off — one step, one check, in both places

- Mark a step todo `in_progress` when the step begins.
- Mark it `completed` **immediately when that step finishes** — one completed
  step = exactly one newly checked todo item, checked at that moment.
- **In the same action, flip the matching step checkbox in
  `docs/plan/sync-todo/<InputClassName>.md`** (Rule 0016.6 sub-checklist) from
  `[ ]` to `[x]`. The session todo is the live display; the file checkbox is the
  durable record that survives session death. Neither check substitutes for the
  other.
- **Never batch-check**: marking several step todos completed at once (or all of
  them at the end) defeats the rule — the todo list would show progress the work
  doesn't have.
- Never mark completed early: Step 2/5 complete only when the failing test
  exists and was seen failing; Step 3/6 only when tests pass; Step 9 only per
  18.3.
- A step that is legitimately N/A for the class shape (Workflow adaptations —
  e.g. Steps 5/6 for a standalone `AREnum`) is marked completed **with the N/A
  reason in the todo**, not deleted and not left open.

### 18.3 Gates and boundaries

- **Step 9's todo completes only after 9b user confirmation** and the
  `# Spec verified:` marker (or `# XSD verified:` for an XSD-only class) is
  written — passing 9a's automated checks alone does not complete it. A class left
  in the deferred-9b state (17.2) therefore ends the session with Step 9 open in
  both places.
- **Before the 17.2 commit: all 9 step todos must be completed AND all 9 of the
  class's step checkboxes in the todo file must be `[x]`** — or the class is
  committed as deferred 9b (17.2), where Steps 1–8 are `[x]` and Step 9 is open in
  both places with its evidence line. Any other open step todo or checkbox ⇒
  the class is not finished — resolve it before committing, never check it off to
  "clean up". The class row itself flips `[x]` only after the commit exists (17.2).
- **On a mid-class resume (17.1)** create the 9 todos with the already-checked
  steps created `completed`, so the list mirrors the file from the first moment.
- Session todos are **ephemeral progress display only**. The persistent record
  is the sync-todo file's per-class row **and its 9-step sub-checklist**
  (Rule 0016.6 / 17.2) — every step completion is written to the file's step
  checkbox at the moment it happens (18.2). Session death discards the session
  todos — that is fine, the todo file carries the real state, including
  mid-class step progress when a session dies between steps.

### 18.4 Forbidden workarounds

- Creating one todo for the whole class ("Sync ClassName") instead of 9.
- Merging Red→Green pairs into single todos (2+3, 5+6).
- Batch-checking or end-of-run checking of step todos.
- Writing the todo file **without** the per-class 9-step sub-checklist, or
  adding it only when the first class starts — the checklist is written at file
  creation in Phase 0 (Rule 0016.6), so it exists before any step runs.
- Checking off a step in the session todos but **not** flipping the file's step
  checkbox (or vice versa) — one finished step = one check in each place
  (Rule 18.2).
- Checking off a step todo "because 9b will re-verify it anyway" — 9b verifies
  the class against the rules; the step todos verify the workflow was actually
  walked, step by step.

---

## Rule 0019 — Cross-release legacy attribute merge (combine case) *(added after the ReferenceBase sync)*

The Rule 0016.3 fallback is **class-scoped** (fires only when the class has no
table in any newer corpus). This rule covers the **attribute-scoped** variant: the
class has a newest-release table (so it does **not** qualify for 16.3), but one or more
of its legacy attributes are absent from that table while being documented — with full
`Note` text — in an older verified corpus (R4.3.1, R4.2.1, R4.1.3, … any older
`autosar/<release>/markdown` corpus).

**Trigger — all three must hold:**

1. The attribute is absent from the target release's PDF/markdown table (its PDF
   `Attribute` column, Rule 0001.3) — typically the XSD still carries it with
   `atp.Status="removed"` or `"obsolete"`. A `removed` status on the **target** release
   puts the member under **Rule 0044** (skipped silently when non-empty — never emitted, no raise, no warning), not this merge path; Rule 0019 applies only
   where an integration fixture carries the element and the user confirms a legacy merge
   at 9b.
2. The attribute **is** documented in an older verified corpus (e.g. the last release
   where it was live — `autosar/<OLDER>/markdown/*.md` and/or that release's PDF class
   table/diagram, or the release XSD's own `documentation` when no older table lists
   it).
3. Removing it would break the lossless integration round-trip (Rule 0013) over
   fixtures that carry the element — and **integration fixtures must never be edited**
   to make a merge or removal pass (user constraint, applies project-wide). Fixtures are
   the deciding evidence here, not the XSD declaration alone.

**Decision — merge, do not remove:** keep the attribute as an **optional legacy
member**: field `Optional[T]` (Rules 0001.4/0003), getter/setter pair, full reader and
writer coverage. Reader/writer treat it as optional: absent XML elements are a no-op on
read, unset fields emit nothing on write. When the target release XSD marks the element
`obsolete` or `removed`, the writer applies **Rule 0044** to any non-empty value (write
+ deduped release-bearing warning for `obsolete`; raise naming the release, downgraded
to a release-bearing warning under `warning=True`, for `removed`). Docstrings and inline
comments are copied **verbatim from the older corpus's table `Note`s** (Rules
0012.2.5.2–5.4 apply unchanged, tails included — a `Tags:`/`Stereotypes:` tail in the
older table's `Note` is kept at every level, 0012.2.5.3).

**Checklist (Rule 0002) — dual `# Spec:` citation lines in unified format.** One line
per corpus, identical shape — `# Spec: <RELEASE>/<pdf name>, Table N.M, pages (RELEASE)`
— the release directory prefix and the trailing `(RELEASE)` tag distinguish the lines;
the class's own marker stays `# Spec verified: <TARGET>` (the class table is the target
corpus). Rows supplied by the older corpus carry `release = <OLDER>` in the per-row
column; all other rows stay `<TARGET>`:

```
# ReferenceBase method parity checklist:
# Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.14, p.72 (R23-11)
# Spec: R4.3.1/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.5, pp.54-55 (R4.3.1)
# Spec verified: R23-11
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] getIsGlobal           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
# [x] setIsGlobal           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# [x] getBaseIsThisPackage  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
# [x] setBaseIsThisPackage  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# ...all other rows carry release R23-11...
```

(R4.3.1 markdown tables render table bodies **before** their captions — the body rows
for `Table N.M` may sit under the preceding caption; verify Class/Package/Note rows
belong to the class before copying, and take page numbers from the older PDF with
`python .agents/skills/sync-autosar-class/pdf_page.py <ClassName> --pdf autosar/R4.3.1/pdf/<name>.pdf`.)

**Deviation (Rule 0014) — accepted reason code:**
`legacy (<OLDER> Table N.M, pp.X-Y); removed in <TARGET>` — one row per merged
attribute. This code is **accepted** (like `atpDerived`): it does not block the
`# Spec verified: <TARGET>` stamp, **provided** the end user explicitly confirmed the
merge at the 9b gate (Rule 0006.1) — an unconfirmed merge blocks the stamp like any
other unresolved deviation. Record the fixture constraint and the XSD
`atp.Status="removed"` evidence in the deviation row. If the target release XSD marks
the element `removed`, also list it in the Rule 0044 status review for 9b.

**Precedence over Rule 0015:** Rule 0015 governs attributes with **no** PDF/markdown
basis anywhere (XSD-only → remove, not modeled). Rule 0019 governs attributes with an
**older-corpus PDF/markdown basis** (spec basis exists → merge). When both could seem
to apply, the presence of a spec table in a verified corpus decides: Rule 0019 wins.

**Forbidden workarounds:**
- Editing integration fixture `.arxml` files to make a strict-removal round-trip pass.
- Syncing the whole class "end-to-end" against the older corpus because one attribute
  lives there (class has a target table — 16.3 does not apply).
- Omitting the older corpus's `# Spec:` line, or stamping `# Spec verified: <OLDER>`
  on a class whose table is the newest corpus.

## Rule 0020 — Variation point capability (VariationPointCapable mixin) *(added after the RootSwCompositionPrototype/Identifiable research, 2026-09-03)*

AUTOSAR attaches a structural `VARIATION-POINT` aggregation to individual meta-classes
via the `atpVariation` stereotype + the Variant Handling patterns
(`AUTOSAR_FO_TPS_GenericStructureTemplate.md` §7.2 aggregation pattern, §7.3 association
pattern; [TPS_GST_00195], [TPS_GST_00200], constr_2638). It is **not** part of the
`IDENTIFIABLE` group — the XSD declares `VARIATION-POINT` individually on **337 anchor
classes** (`AUTOSAR_00052.xsd`, R23-11), and concrete subclasses inherit the slot
through the base-class `xsd:group ref`. When syncing a class (Step 1), determine
whether it is VP-capable and model it by inheriting the `VariationPointCapable` mixin
(`GenericStructure/GeneralTemplateClasses/VariationPointCapable.py` — field +
get/setVariationPoint; **never** declare a per-class field).

**The markdown/PDF indicator (the trigger)** — an **attribute row with `Kind = aggr`**
whose `Note` carries `Stereotypes: … atpVariation` (Tags `<role>.variationPoint.shortLabel`,
optional `vh.latestBindingTime=`, optional leading `atpVariation: <explanation>.`).
The row's **Type** class (the PartClass) gains VP capability, **and so do all its
subclasses**. Measured correlation against the 337 XSD anchors: 842/861 aggr rows
direct, remainder via ancestor anchors or acronym-cased name fixes (verified
empirically 2026-09-03). Examples:
`System.rootSoftwareComposition` → `RootSwCompositionPrototype`;
`SwComponentType.port` → `PortPrototype` **and** P/R/PR-PortPrototype;
`ARPackage.element` → `ARPackage`.
The PartClass's own table `Note` usually echoes a `… is subject to variability …`
sentence (PortPrototype Table 3.2) — a readable consequence, **not** the trigger; a
subclass table without it does **not** mean no capability (`PRPortPrototype` Table 3.7
has no marker yet is capable via `PortPrototype`).

**NOT indicators — do not use these to grant capability:**

| Markdown shape | Meaning |
|---|---|
| `Kind = ref` row with `atpVariation` | Association pattern §7.3: capability lands on the generated `<Role>RefConditional` wrapper class (e.g. `APPLICATION-ENDPOINT-REF-CONDITIONAL`), **not** the referenced Type |
| `Kind = attr` row with `atpVariation` | Attribute-value variation (`AttributeValueVariationPoint` on the property); no class capability |
| Class-row stereotype `<<atpVariation>>` | The class itself may exist variantly; not a VP-aggregation indicator (only 1 of 32 such classes is an XSD anchor) |
| `atpSplitable` alone / Tags with `atp.Splitkey=<x>.shortName` but **no** `variationPoint.shortLabel` | Splitability only, no VP |

**XSD verification (authoritative, cf. Rule 0015):** a class is VP-capable iff its
`<xsd:complexType name="<CLASS-UPPER-KEBAB">` or `<xsd:group name="…">` block contains
`<xsd:element name="VARIATION-POINT">` — directly, or in an ancestor class's group that
the complexType refs. The element's annotation records the provenance and is the
ground-truth cross-check:

```
<xsd:element maxOccurs="1" minOccurs="0" name="VARIATION-POINT" type="AR:VARIATION-POINT">
   <xsd:documentation>This element was generated/modified due to an atpVariation stereotype.
Applicable for: SwComponentType.port</xsd:documentation>
   <xsd:appinfo source="tags">mmt.qualifiedName="PortPrototype.variationPoint";…;xml.sequenceOffset="10000"</xsd:appinfo>
```

`Applicable for: <WholeClass>.<role>` names the atpVariation aggregation that created
it; `xml.sequenceOffset="10000"` keeps VARIATION-POINT the **last** element
(constr_2599 for `atpMixed` classes — e.g. `StructuredReq` writes it after all
Traceable content). The full anchor list is extracted with
`scripts/extract_vp_anchors.py` → `docs/superpowers/plans/vp_anchors.txt`.

**Sync workflow consequence:** a class that is VP-capable per markdown + XSD adds
`VariationPointCapable` to its bases (before `ABC`); its checklist carries no
variationPoint rows (they live on the mixin); a class that is **not** capable must not
accept VARIATION-POINT in reader/writer (parser warns, writer skips — same gating as
`readIdentifiable`/`writeIdentifiable`). An old `Identifiable.variationPoint`
reference in a stamped class's checklist comments means "inherited capability" and
should be updated to reference the mixin.

## Rule 0021 — `<<atpMixedString>>` stereotype (AtpMixedString mixin) *(added after the atpMixedString support sync, PR #785, 2026-09-24; redesigned 2026-09-25 — interface-level mixin in the unified `StereotypeMixins.py` module)*

`<<atpMixedString>>` marks meta-classes whose XML element may carry **unqualified text
mixed in between the formally defined elements**
(`AUTOSAR_FO_TPS_GenericStructureTemplate.md` §2.3.1, [TPS_GST_00025] — "This is a mixed
content model with intermixed text. This is applied to metaclasses only."). Serialization:
`AUTOSAR_FO_TPS_XMLSchemaProductionRules.md` §3.2.4.2, [TPS_XMLSPR_00047] (p.41) —
`xml.ordered=false`, `xml.text=true`, no role/type wrappers, text allowed in-between.

**The markdown indicator (the trigger):** the class table's Class row carries the
stereotype prefix — `<<atpMixedString>> <ClassName>` (e.g.
`<<atpMixedString>> AttributeValueVariationPoint (abstract)`, FormulaExpression §6.1 note
L3154). **XSD verification (authoritative, cf. Rule 0015):** the class's
`<xsd:complexType name="<CLASS-UPPER-KEBAB">` block carries **`mixed="true"`**
(e.g. `CONDITION-BY-FORMULA`, `AUTOSAR_00052.xsd`).

**Implementation convention (never declare a per-class text field):** the class inherits
the `AtpMixedString` mixin
(`GenericStructure/GeneralTemplateClasses/StereotypeMixins.py`, unified with
`VariationPointCapable` — `mixedString` field + `getMixedString`/`setMixedString`,
chaining, None no-op; spec refs in the base's header comment; accessors have **no spec
rows** — stereotype-inherent). The mixin is **interface-level** (2026-09-25 redesign,
exact `VariationPointCapable` parity): it derives from `ABC` only — **not** from
`ARObject` — and has **no `__init__` and no instantiation guard**, so consumers anchor
their own spec `Base`. Three repo-specific traps, settled in PR #785 + the redesign:

- **Why `AtpMixedString` has no `__init__`:** the mixin carries a **class-level
  default** `mixedString: Optional[str] = None` as the ONLY initialization — reads fall
  back to the class attribute until `setMixedString` assigns the instance attribute. This
  default is **immutable**, so sharing it across instances carries no correctness hazard;
  do not remove it. (`Referrable.__init__` no longer bypasses `super()` — see the MRO
  dispatch note below — so a mixin `__init__` *would* now run, but adding one buys nothing
  here and would force the same `__init__` row onto every consumer's checklist.)
- **MRO dispatch — cooperative `super()`.** `Referrable.__init__` used to call
  `ARObject.__init__` directly, which ended the chain early and made every mixin
  `__init__` in this family dead code. It now calls `super().__init__()`, so a mixin
  placed after `Referrable` **does** initialize. Two consequences:
  - A mixin `__init__` is now a real option — use it when the default is **mutable**
    (`list`/`dict`/`set`), which is precisely what `AbstractVariationRestriction`
    `validBindingTimes` does. Order it `super().__init__()` first, then assign.
  - **Do not "fix" the one remaining direct call.** `DiagnosticAbstractParameter.__init__`
    takes no arguments and the next MRO link is `Identifiable.__init__(self, parent,
    short_name)`, so `super().__init__()` there raises `TypeError` on every
    instantiation. `DiagnosticParameterElement` sidesteps it by calling both bases
    explicitly. That explicit-two-call idiom is correct for a base whose signature cannot
    join the cooperative chain.
  - `tests/test_armodel/models/test_mro_dispatch.py` sweeps every model class and fails
    if any MRO places an argument-requiring `__init__` after `Referrable`.
- **Base order — the consumer anchors `ARObject`:** mixin **after** the
  ARObject-anchored primary base, `ABC` last. Where the spec Base is `ARObject` itself,
  name it explicitly: `ConditionByFormula(ARObject, AtpMixedString)` (Table 7.5),
  `AttributeValueVariationPoint(ARObject, AtpMixedString, ABC)` (Table 7.2). Where the
  spec Base chain reaches `ARObject` via `Referrable`, keep
  `TimingConditionFormula(Referrable, AtpMixedString)` (same for
  `TDEventOccurrenceExpressionFormula` — MRO `Cls → Referrable → ARObject →
  AtpMixedString`).

**Checklist consequence (Rule 0002):** the class checklist carries **no** rows for the
text member/accessors; it carries the standard annotation line instead:
`# getMixedString / setMixedString provided by the AtpMixedString base (mixin) — no spec row (stereotype-inherent)`.

**Reader/writer (Rule 0013):** use the shared helpers — parser
`readMixedStringText(element, obj)` / writer `writeMixedStringText(element, obj)`
(`arxml_parser.py` / `arxml_writer.py`). Call sites **keep the pre-existing guards**:
parser keeps the strip-guard (`element.text is not None and element.text.strip() != ""`;
storage inside the helper is verbatim, whitespace preserved), writer keeps the None-check
(`if text is not None:`) so no empty text nodes are emitted.

**Scope boundary — pure-text vs mixed content:** this mixin covers the **pure-text
shape** only (the element text is the whole value; 25 classes — VP family + formula
family: 4 migrated in PR #785, 21 queued in `docs/plan/sync-todo/` Group8×17 / Group3×1
/ Group19×3). The **Documentation mixed-content classes** (17, e.g. the
`SingleLanguageLongName` / `MixedContentForLongName` family) interleave text segments
*in order* with child elements and need a segmented/ordered content model — do **not**
migrate them onto `AtpMixedString`; that is a separate project (Phase 2).

---

## Rule 0022 — Member quota annotation gate (`__init__`/`clear` self-assignments) *(added after the member-quota survey + cleanup, issue #881 / PR #882, 2026-10-01)*

Every `self.<member>` assignment that **creates** a member — in `__init__` and in
`clear()`-style reset methods that (re)create the member set — must be a **PEP 526
annotated assignment** carrying the member's quota shape, per Rule 0003: `Optional[T]`
for **every** single-valued member — both `0..1` **and `1`** (a `Mult.` of `1` is
`Optional[T]`, never bare `T`) — and `List[T]` for `0..*`. The annotation type
must equal the getter return type. This is the mechanical, repo-wide form of Rule 0003's
"`__init__` fields annotated" bullet; it exists because the 2026-10-01 AST survey found
20 untyped member assignments (4 classes) hiding behind getter/setter-only coverage.

**Mechanical gate (Step 9a — stop on failure):**
`tests/test_armodel/models/test_member_annotations.py` enforces three invariants over
`src/armodel/models/**`:

1. `test_all_init_and_clear_self_assignments_annotated` — no bare `self.x = ...`
   assignment in any `__init__`/`clear`.
2. `test_no_quoted_annotations_in_pep563_models` — no quoted identifier annotation
   (top-level or nested) in any module that has `from __future__ import annotations`.
3. `test_no_nested_quoted_refs_in_optional_or_list` — no `Optional["X"]`/`List["X"]`
   anywhere in models, PEP 563 module or not (extends Rule 0003's bare-name ban to
   modules the policy test `test_pep563_annotations.py` does not reach).

**Exemptions (not violations — the scan hits are false positives):**

- **Property/setter bodies.** Assignments inside `@value.setter` properties and setter
  methods re-write an already-annotated member (e.g. the `ARType.value` property writing
  `self._value`, annotated in `ARType.__init__`). Annotate the creation site, not the
  re-assignment.
- **Mixin class-level-default pattern (Rules 0020/0021).** `VariationPointCapable`,
  `AtpMixedString`, `SdgElementWithGid`, `AbstractValueRestriction` carry annotated
  class attributes (`mixedString: Optional[str] = None`) as the ONLY initialization.
  Every one of those defaults is **immutable** (`Optional[...] = None`), so sharing it
  across instances is harmless — do **not** convert these to `__init__` assignments.
  `AbstractVariationRestriction` was the one exception: its
  `validBindingTimes: List[FullBindingTimeEnum] = []` default is **mutable**, so
  instances leaked into each other. It now initializes in a cooperative `__init__`; see
  the MRO-dispatch note in Rule 0021 for how that became possible.
- **`clear()`-initialized members.** Where the annotation lives in `clear()`
  (e.g. `AbstractAUTOSAR.adminData: Optional[AdminData]`), setter re-assignments stay
  untyped.

**Sync-time obligations:**

- **Step 1/3:** when a spec attribute is modeled, its `__init__` assignment lands as an
  annotated assignment in the same edit — a bare assignment is a Step 3 defect, fixed
  before Step 4.
- **Step 9a:** run the gate test (`uv run pytest
  tests/test_armodel/models/test_member_annotations.py`) alongside pytest/lint.
- **Step 9b:** the gate test verifies **form only**; the quota shape itself
  (single-valued `0..1`/`1` vs `0..*`) is confirmed against the spec table's multiplicity column —
  automation is blind to that. Also: if the sync adds `from __future__ import
  annotations` to a module that did not have it, **all** of that module's quoted
  signatures must be unquoted in the same change (`test_pep563_annotations.py` bans
  top-level quotes in PEP 563 modules).

---

## Rule 0023 — Legacy checklist format (rows ending at `test`, or any non-6-column block) forces a full re-sync *(added after the skill-format review, 2026-10-01; scope widened 2026-10-07)*

A checklist whose method rows **end at the `test` column** — `# [x] __init__  [x] impl
[x] docstring  [x] test` — with **no `reader`/`writer` columns and no per-row release
token** is **legacy format** (it predates the 6-column format of Rule 0002; the header
usually also lacks the `(RELEASE)` suffix on the `# Spec:` line). Found in the wild:
`MeasuredHeapUsage` (`BSWModuleDescriptionTemplate`, Table 8.15) and dozens of sibling
blocks across `src/armodel/models/**`.

**The same applies to a 5-column block** — one that carries `reader`/`writer` but
**omits the per-row `release` token**. It predates Rule 0002's 6-column format just as
much, and `audit_class.py`'s ROWS check treats the two identically (both fail). Do not
treat "it has reader/writer columns" as "not legacy" — the release token is part of the
bar, and a block without it was certified under an older one.

**The stamp does not exempt it.** `# Spec verified:` on a legacy block certifies the
**old** pass only — that pass predates the reader/writer ownership columns (Rules 0006 /
0001.7) and the per-row release provenance. Against the current bar the class is **not**
synced.

**The stale marker goes first.** A legacy block's `# Spec verified: <RELEASE>` or
`# XSD verified: <xsd-file>` marker is **removed at session start** (before Step 1), not
at 9b — removal drops the class onto the *No marker* path (sync from the beginning), and
the marker is re-written only by a fresh 9b confirmation. Never leave a legacy block
stamped between sessions: the marker claims a review the class has not passed under the
current bar.

**Mandate:** when a sync is invoked for (or touches) a class carrying a legacy-format
checklist, run the **full 9-step workflow from Step 1** — including both Red→Green pairs
(2→3 and 5→6) — and at **Step 7** write the checklist in the current 6-column format
(`impl / docstring / test / reader / writer / release`, `[—]` where a column owns no XML
element). Rule 0017 applies unchanged: one class per session, 9b confirmation before the
stamp is refreshed. Do **not** merely re-format the block — the missing columns are
exactly the reader/writer coverage the re-run must prove; reformatting without the
re-sync is a Step 9b finding.

**Single mechanical authority.** "Legacy" is defined by `audit_class.py`'s ROWS check:
any checklist that is not the current 6-column form — a row missing the per-row
`release` token, whether it stops at `test` or at `writer` — fails ROWS and marks the
class not-synced. An earlier, narrower scan (rows ending at `test` only) was retired: two definitions
of "legacy" let 5-column blocks — reader/writer present, only the release token
missing — escape both gates, which is exactly how the Group21 blocks survived. Run `audit_class.py <Class>`
**at session entry** (Rule 0017.1) and drain failures through per-class sync sessions,
one at a time.

## Rule 0024 — The class checklist is one contiguous block above `__init__` *(added after the Group16 batch-9b closeout, 2026-10-05)*

Rule 0002 requires one row per method, in source order. It does **not** say where the
rows live — and that omission is load-bearing, because the most natural place to type a
row while writing an accessor is next to the field it belongs to, i.e. inside the
`__init__` body where the spec-`Note` member comment already lives.

What comes out of that is a file where **every row is `[x]`**, the block at the top
still shows `__init__`, the row *count* looks plausible to a text reader, and the whole
test suite passes. Before the `BLOCK` check existed every gate was blind to it:

- `pytest` cannot see a comment, and a row count does not ask where the rows live;
- a 9b reviewer reading the block sees a complete-looking checklist and stops.

**The rule:** the checklist is a **single contiguous run of comment lines that starts
above `def __init__` and ends before it**, and **every** `[x] <method>` checklist row in
the class lives inside that run. Exactly one header per class. A row found elsewhere in
the class body is a defect even when its content is correct — move it into the block; do
not re-derive the row.

**Why this is stated as its own rule rather than a clarification of 0002:** a
clarification would be read as "the rows should be in the block, ideally". The Group16
evidence is that the shape is not a style preference but the difference between a class
whose checklist means anything and one that does not — 6 of the 14 classes confirmed on
2026-10-05 (`DoIpEntity`, `TpPort`, `VlanConfig`, `GenericTp`, `TcpTp`, `UdpTp`) carried
1 row in the block and 2–16 rows inside `__init__`, and had done so since 2026-09-28
while their rows reported "6-col checklist" done.

**Mechanical (this one is fully checkable — do not eyeball it):**

```bash
python .agents/skills/sync-autosar-class/audit_class.py <ClassName>   # BLOCK + ROWS
```

`BLOCK` fails when the block starts after `__init__`, runs past it, or when a checklist
row appears anywhere outside it; `ROWS` fails when the block's rows are not exactly the
class's methods in source order (AST, not text). Run it at **Step 7** (after writing the
checklist) and again at **9a**.

## Rule 0025 — Reader/writer base-helper *symmetry*: never call it zero times either *(added after the Group16 batch-9b closeout, 2026-10-05)*

Rule 0013.1 governs calling the base reader helper **twice** (which double-registers the
object in `UUIDMgr`). Its mirror image — **never calling it** — is the more common
failure and is completely silent, because the parse still succeeds and the assertions
still pass; the class simply loses the state the base level owns:

| Base level | What is lost when its helper is skipped |
|---|---|
| `ARObject` | `S` (checksum) / `T` (timestamp) attributes |
| `Referrable` | the above + `SHORT-NAME-FRAGMENTS` |
| `Identifiable` | the above + `UUID`, `CATEGORY`, `ADMIN-DATA`, `DESC`, `INTRODUCTION` |

Group16 2026-10-05: **7 of 14** classes (`DoIpEntity`, `TpPort`, `VlanConfig`,
`GenericTp`, `TcpTp`, `UdpTp`, `RequestResponseDelay`) each dropped `AR:AR-OBJECT` `S`/`T`
in **both** directions while their Step 8 read "no deviations".

**The asymmetry case is the one to watch for.** `VlanConfig`'s writer already called
`writeIdentifiable`, so its checklist row read `writer [x]` and the class looked covered;
only the reader was short. One-sided coverage is exactly what a `[x]`-everywhere
checklist cannot express, so **check the two sides independently** — never infer the
reader from the writer or the reverse.

**Naming is not uniform, so match on behaviour, not on a name:**

- the reader helper may be `readXxx` (`readTcpTp`) **or** `getXxx` (`getTpPort`,
  `getDoIpEntity`, `getRequestResponseDelay`);
- the writer helper may be `writeXxx` (`writeGenericTp`) **or** `setXxx`
  (`setTpPort`, `setDoIpEntity`, `setRequestResponseDelay`);
- a class with no helper of its own is read/written **inline by its aggregator** under the
  parent's attribute name — `VlanConfig` is emitted by `writeEthernetPhysicalChannelVlan`
  through `channel.getVlan()`. That is legitimate; the base-helper call still has to
  happen somewhere on that path.

The obligation is therefore: **on whichever function constructs or emits the class, some
base reader/writer helper for one of its ancestors is called.** A concrete intermediate
base that owns no helper (an abstract placeholder like `TcpUdpConfig`) does not satisfy
it — the obligation is discharged at the nearest ancestor that does (`readARObject`).

**Mechanical:**

```bash
python .agents/skills/sync-autosar-class/audit_class.py <ClassName>   # BASE
```

`BASE` resolves the ancestor chain, keeps only the ancestors that actually own a
`read<Name>` helper (which excludes mixins like `ABC` / `VariationPointCapable` and
placeholders like `PackageableElement`), finds the entry points by the naming rules
above, and fails when none of them calls a base helper. It reports `WARN`, not `FAIL`,
when it cannot identify an entry point at all — that is the signal to trace the path by
hand, not a pass. When the audit adds `readARObject`/`writeARObject` (or
`readIdentifiable`/…) to satisfy `BASE`, add a round-trip assertion that sets and reads
back the attributes that level owns, so the fix is pinned by a test instead of by a
comment.

## Rule 0026 — The todo row is a claim; the source is the evidence *(added after the Group16 batch-9b closeout, 2026-10-05)*

Rule 0012.1 makes the marker the review gate and warns that "an existing marker is not
proof". It says nothing about the **todo row's own text**, which is where a deferred
batch actually goes wrong: a row carries a prose summary of a past session's work
("steps 1-8; verbatim Note + attr notes, PEP 526 types, 6-col checklist"), and a later
session reading it has no way to tell a summary that was true from one that was
hoped-for.

Group16 2026-10-05 is the worked example. All 14 pending rows reported Steps 1-8
complete with a 6-column checklist. **13 of 14 had drifted**, in ways the summaries
actively concealed: 6 had their accessor rows outside the block (Rule 0024), 7 were
missing a base-helper call (Rule 0025), 2 had dropped a `Tags:` tail from an accessor
docstring (Rule 0012.2.5.3 — the tail is kept verbatim at every level), 1 had a
malformed `# Spec:` form. Nothing in the row text hinted at any of it. Conversely
`MacMulticastGroup`'s row said "6-col checklist" and the class was clean apart from the
absent marker — so the row text was wrong in **both** directions and neither direction
was a reliable signal.

**The rule — a batch or deferred 9b re-runs the class-scoped battery over every row in
the confirming session, before the ask leaves it.** "The source is the evidence" cuts
both ways: the row prose is not evidence, and neither is a past session's "9a passed" —
including the `sync commit` on a deferred row (17.2). Concretely, before the first 9b
ask of a batch:

1. re-run the battery **scoped to the batch** over every row — not a sample, not
   from memory:

   ```bash
   python .agents/skills/sync-autosar-class/audit_class.py <Class> [<Class> ...]
   uv run pytest tests/test_armodel/models/test_member_annotations.py -q
   npm run ty
   ```

   plus, for the batch's classes: their own model tests, every parser/writer test file
   that names them (`grep -rl "<Class>" tests/test_armodel/parser tests/test_armodel/writer`,
   then run those files), the Rule 0006 test-coverage snippet,
   `tests/integration_tests/` (the round-trip set — small and cheap), and `ruff check`
   / `flake8` / `black --check` on the batch's source and test files. `npm run ty`
   (`uv run ty check src/armodel`, about a second) is not scoped — it runs whole, as it
   does in a class's own 9a; a `ty` error in a file outside the batch is quoted in the
   ask as an outside finding, not hidden and not a reason to hold clean rows. The full
   `pytest tests/` suite and whole-tree lint/black are **not** part of the batch ask:
   they certify code outside the batch, and an unrelated failure there (a stray
   unformatted file somewhere else) must not block stamping clean classes. They stay
   where change happens — the syncing session's 9a and CI. **Escape:** if the
   confirming session edited files under `src/` or `tests/` — a repair, a reformat —
   it is a syncing session for that ask: run the full suite before sending it.
   Checkbox and note edits in a todo file are not such edits.

   `audit_class.py` alone is **not** the battery: an audit-only batch has verified the
   checklist shape and nothing else, and "tests present" read from file existence is
   not a test run.

2. a row with **any** failing check does not go to 9b. Send it back through the step
   the failing check maps to in the Rule 0006.1 table (a failing test, lint or
   round-trip → the Step 2–6 work it points at), and record what the check caught in
   that row's Step 8 note, so the next reader of the file learns from the near-miss
   rather than repeating it.

3. a row whose battery is clean still needs the 9b items no audit check covers — the
   audit-less rows of the Rule 0006.1 table (verbatim `Note` diff, reader + writer
   coverage, member order, quota shape, …) — and an answer to every audit hand-off
   line (0006.1). Do the comparisons per row and put each row's result in the ask; a
   clean battery narrows 9b, it never replaces it. Most-derived base is **not** one of
   them: `SPEC-BASE` checks it wherever the table's `Base` row is readable, and where it is not, the audit hands the base off and the ask answers that hand-off.

4. **the ask carries this session's output.** Quote the per-class audit verdict lines,
   the scoped test counts, the `ty` result, and the audit-less rows' results in the
   ask itself, one block per row. An ask that asserts "all checks pass" — or cites a
   todo row's, a prior ask's, or a prior session's "9a passed" — without this session's
   output is not a 9b ask; send nothing and run the battery.

   **The ask is a plain-text message, never a dialog.** Collect the verdict as a chat
   reply; an unanswered ask is not consent, and a blanket "confirm them all" said before
   the ask is a scheduling instruction, not the confirmation — the confirmation is the
   user's reply to the ask, made against its evidence. A user instruction to skip the
   re-run does not override this rule: "they passed two weeks ago" is exactly the claim
   it exists to test.

5. on the user's confirmation — the ask asks for the confirmation and the commit in
   the same reply, because the `stamp commit` token can only be recorded once the
   commit exists — per row: write the marker (Rule 0012.1), check Step 9
   and the class row, keep the deferred evidence on the Step 9 line and append the
   confirmation, re-run the class's audit (its `STAMP` line must read `ok` with the
   marker in place) and the coverage snippet, regenerate the reports (17.2 step 3) and
   commit
   (`chore: confirm <Class> (deferred 9b)`):

   ```markdown
   - [x] Step 9 — Verify (9a) + confirm (9b) — 9a passed 2026-12-12 (<that session's battery evidence>); 9b deferred to batch confirmation (user instruction); sync commit `0a1b2c3d4`; 9b confirmed 2026-12-19 (batch stamp wave, user instruction) — # Spec verified: R23-11 written; stamp commit `5e6f7a8b9`
   ```

   (the hashes are examples). Both tokens are what `scripts/regen_sync_todo.py`
   harvests — stamp commit over sync commit — so spell them exactly like this.

Corollary for the **row text itself**: a Step 1-8 summary is a *description of intent*.
When a later pass re-verifies a row against source, the finding worth writing down is
the **delta from what the row claimed** ("row said 6-col checklist; the accessor rows
were inside `__init__`"), not a restatement of the work. A row that says only
"9a passed, 9b confirmed" teaches the next session nothing and will be re-litigated.

**What "already synced" claims mean here.** A marker in the source is provenance about
a past pass, never a license to skip the source audit of rows, and it never shortens a
batch 9b: confirming N classes at once is precisely the situation where the per-class
verification is most likely to have been skipped and least likely to be noticed.

## Rule 0027 — The emitted XML must satisfy the XSD, not just the round-trip *(added after the 2026-10-11 schema-gate exposures)*

The 9-step workflow verifies the model against the spec table and the round-trip
tests verify the writer against the parser — but both are blind to the *XML
shape*: a writer and a parser that agree on a wrong shape round-trip cleanly
forever. The release XSD (the class's synced release, defaulting to the base release
`R23-11` → `src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd`, bundled under
`src/armodel/validation/schemas/`, and
enforced by the parser/writer validation gates) is the serialization source of
truth, and a synced class is not done until its emitted XML validates.

The defect classes this rule closes, all found live in one session once the gate
actually ran:

- **Wrapper elements** — a spec-`*` attribute serialized inside a wrapper
  element (`ALIAS-NAMES` for ALIAS-NAME-SET, `SW-COMPONENT-DOCUMENTATIONS` for
  the splitable documentation role) must be emitted wrapped; a bare child of
  the owning element is schema-invalid even though the round-trip passes.
- **Inline block content** — groups whose choice embeds the DOCUMENTATION-BLOCK
  group (NOTE, TRACEABLE-TEXT) take the block's children *directly*, with no
  wrapper element (`NOTE-TEXT`, `TEXT` are fabrications). The block's own S/T
  attributes have no XML home in this shape — the owning element carries the
  identity.
- **Tag spelling** — the XSD element name is authoritative where the markdown
  rendering lost a dash (`MSR-QUERY-P-2`, `MSR-QUERY-RESULT-P-2` — not `P2`).
- **simpleContent** — a complexType with `xsd:simpleContent` (`MSR-QUERY-ARG`)
  carries its value as the element TEXT plus attributes; child elements are
  schema-invalid. The spec table's `xml.roleElement=false` tag on the attribute
  is the tell.
- **Required attributes** — an attribute with `use="required"` in the XSD
  (`xml:space` on the WHITESPACE-CONTROLLED group: L-PLAIN-TEXT, L-VERBATIM) is
  emitted unconditionally, defaulting to the semantic value (`preserve`) when
  the model leaves it unset.
- **atpDerived has no XML element** — an association the XSD explicitly skips
  (`Association <<atpDerived>>base skipped` in ANY-INSTANCE-REF) must not be
  read or written, however complete the model member is.

**Mechanical:** the writer validation gate (`ARXMLWriter.save` →
`_validateDocument`, default-ON, bundled per-release schemas) fails the save of
any schema-invalid document, and the parser gate validates every load. A class
whose round-trip test passes but whose save raises a schema error is NOT synced
— fix the shape, never bypass the gate with `validate: False`.

**Golden fixture:** the gate only checks what tests actually write, so the
documentation constructs are pinned by a hand-validated full-document fixture
(round-tripped through parser and writer, both gates active) rather than left
to per-class unit tests.

**SPEC-BASE (audit):** `audit_class.py SPEC-BASE` derives the Base row of the
cited table from the corpus markdown and fails a class whose most-derived
modeled ancestor is less derived than the Base row's — the under-derived class
silently drops the inherited members (SHORT-NAME, LONG-NAME, UUID) from its
XML. Late-bound classes (the `__bases__ = (ARElement,)` pattern) are judged by
their effective runtime chain. Over-derivation warns: it may be a recorded
deviation.

**XSD-BASE (audit) — the schema side of the same question:** the check reads the
release schema's complexType for the class, whose `xsd:sequence` lists the
ancestor groups root-first and closes with the class's own group, and compares
the **direct** Python base with the group preceding the own one. It is the check
that still runs when `SPEC-BASE` cannot: an XSD-only class (no PDF table) and a
citation whose document or table is re-numbered across releases both leave
`SPEC-BASE` at INFO. A marked class whose direct base contradicts the schema
FAILs. Two lessons are baked into it, both from
`EcucImplementationConfigurationClass` (2026-12-13): a table's `Base` row is
satisfied only by the direct base, never by "the chain reaches it eventually";
and a class whose members come from an XSD group must take its base from the
complexType's sequence, not from whichever existing class already carries those
members.

**Sanctioned suppression — the known-writer-defect register** *(added
2026-12-24)*. "Never bypass the gate" has exactly one sanctioned form, for a
live defect that cannot be fixed inside the current change: construct the
affected test's writer (and parser, for the reload half) with
`options={"validate": False}`, each marked
`# known writer defect: <cause> (docs/plan/xsd-validation-known-writer-defects.md)`,
and add a row to that register — one row group per shared root cause. Keep the
round-trip assertions intact: suppression exists so fidelity is still verified
while validation is off. Burn-down is per root cause: fix the product
(writer/parser/model — **never the gate, never the bundled XSD copies**), then
remove the marker + option and delete the rows (the register is currently
drained; the C1 closeout is the worked example). Everything else stays
forbidden: `warning: True` as a quiet bypass, whitelisting in
`_validateDocument`, editing the bundled XSDs (official autosar.org copies —
refresh, don't patch, content), skipping/weakening assertions, and unilateral
PDF-vs-XSD rulings — the wire shape is XSD-arbitrated even where the PDF wins
at the model layer, so a genuine conflict is a 9b user decision. Two adjacent
mechanisms, distinct from the register: a full-document gate that is
*unreachable* through the model is satisfied by building the real subtree and
asserting `ARXMLValidator` returns 0 errors over minimal hand-built scaffolding,
with the unreachability recorded in the docstring — no opt-out
(`TestCseCodeTypeXsdValidation` precedent); and a *static* malformed ARXML
fragment in test data takes `# xsd-skip: <reason>` (enforced by
`tests/test_armodel/validation/test_test_data_fragments.py`). Release-scoped
emission checks (`test_versioned_writer_loss.py`, `test_version_mapping.py`,
`test_xsd_corpus_audit.py`) are listed in Rule 0040.

## Rule 0028 — Constrained literal classes carry `PATTERN` *(added after the primitive pattern validation feature, 2026-10-14)*

An `ARLiteral` subclass whose value space is regex-constrained — its docstring carries
`xml.xsd.pattern=...` and/or its `xml.xsd.customType` has an `<xsd:pattern>` facet in the release
XSD — must declare a `PATTERN` class attribute holding that regex:

1. The release XSD is authoritative; the docstring's `xml.xsd.pattern` line is the fallback only
   when the XSD has no matching facet. Never copy the markdown rendering verbatim (escapes are
   mangled).
2. Declare it as a raw string immediately after the method-parity checklist block, before
   `__init__`: `PATTERN = r"..."`.
3. Classes without a constraint inherit `ARLiteral.PATTERN = None` and are skipped by the
   runtime check — do not add `PATTERN` to them.
4. `Numerical`/`ARType` numeric subclasses are excluded (they parse values numerically, not
   by regex). `Limit` is exempt by name as well: its XSD facet rejects `+INF`, which real-world
   data-constraint files (including the integration corpus) legitimately contain, so runtime
   enforcement is intentionally left off.
5. `audit_class.py` reports a `PATTERN` warning when an `ARLiteral` subclass's docstring carries
   `xml.xsd.pattern=` but no `PATTERN` attribute is declared on the class; an attribute inherited
   from a pattern-declaring base satisfies the rule (verify by hand). Classes outside the
   `ARLiteral` family (e.g. `Numerical`/`ARType` numerics) are not reported, and neither is
   `Limit` (see point 4). A bare `PATTERN: <type>` annotation without an assigned value does
   not satisfy the rule.

## Rule 0029 — Writer XML emission order must follow the XSD group sequence *(added after the BswInternalBehavior ordering fix, 2026-12-01)*

Rule 0001.11 requires the reader/writer XML element order to match the XSD `sequenceOffset`,
independent of the Python member order. `audit_class.py` enforces this mechanically with the
`WRITE-ORDER` check:

1. Locate the class's writer entry points (`write<Cls>` then `set<Cls>`) and collect the literal
   XML tag names emitted directly on the class element, in source order, following same-class
   helper methods up to two delegations deep. Ignore commented-out calls, the class-element
   creation line, and tags emitted inside nested wrappers (a parent variable other than the class
   element). If that entry point yields fewer than two schema elements, try the next entry point
   before falling back to a manual 9b check.
2. Read the release XSD group named after the class (`BswInternalBehavior` → `BSW-INTERNAL-BEHAVIOR`)
   and take the direct `xsd:element` children of its top-level `xsd:sequence` (nested child
   elements inside wrapper types are not part of this sequence).
3. Compare the emitted tags that belong to that sequence against their XSD positions. An
   out-of-order emission is a `FAIL`; a class with no matching group, no writer entry point,
   or fewer than two schema-level emissions across all entry points is `INFO` (verify by hand
   at 9b). Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_write_order.py`.

A real finding: `writeBswInternalBehavior` emitted `MODE-RECEIVER-POLICYS` before
`MODE-SENDER-POLICYS` and eight other elements out of sequence; the emitted XML was invalid
against the bundled R23-11 XSD, but round-trip tests passed because validation was skipped or
in warning mode. Keep XSD validation on (Rule 0027) so such defects surface, and fix the
emission order in the writer — never silence the check by opting out of validation.

`WRITE-ORDER` compares only the order of the elements that *are* emitted. That every element
the XSD group declares is actually emitted **and** read is *Rule 0032* (`XSD-MEMBERS`).

---

## Rule 0030 — Version-deviation classes override the parser/writer *(added after the multi-release reader/writer work, 2026-12-04)*

A **version-deviation class** is a model class whose XSD group exists in two releases
whose group `xsd:sequence` differs (members added, removed, or reordered). The model
stays the **union** of those releases; only the reader/writer diverge. The override
modules that exist today cover the parser/writer base release (`R23-11`) and R4.3.1; a
class synced from a newer release is compared against the base release, and a differing
group whose release has no module yet is reported as an INFO hand-off.

### 30.1 Class layout

- `src/armodel/parser/arxml_parser.py` / `src/armodel/writer/base/arxml_writer.py` remain the shared
  base classes.
- Since PR #1155 the writer side has a **dedicated class per release** under two
  era bases: `ARXMLWriterR4_0_3` … `ARXMLWriterR26_11` below
  `BaseARXMLWriterR4x` (`writer/r4x/`) and `ARXMLWriterR2_0` …
  `ARXMLWriterR3_2_3` below `BaseARXMLWriterLegacy` (`writer/legacy/`); the
  parser side keeps `ARXMLParserR4_3_1` and `ARXMLParserR23_11`. Placement
  within the writer ladder is Rule 0039; the factory registration chain is
  Rule 0040.
- A version subclass **overrides the same-named `read<ClassName>` / `write<ClassName>` method**.
  Do not add suffixed dispatch methods (`readFooR4_3_1`): the base aggregator calls
  `self.readFoo(...)`, so inheritance is the dispatch.

### 30.2 Override shape

Override the **full method body** in the base style: copy the base method, remove the
emissions that are invalid for that release, and add release-only members at their XSD
position. Do not call `super()` for a method that would emit invalid tags, and do not add a
shared post-processing helper that deletes an already-written subtree (e.g.
`_write_dropping`) — the override must be readable/reviewable as the release's serialization.

- Writer override required when the base writer emits a tag outside the target release's group.
  Every tag the override emits must belong to that group.
- Parser override required when the release has a modeled member that the base reader cannot
  read. Reading a tag absent from the document is a no-op, so a common reader is acceptable
  when it already covers both releases.
- Classes that exist in only one release are **out of scope**: a document of the other release
  does not contain them, so they stay in the base model/reader/writer unchanged.

### 30.3 Generation

Writer overrides are generated mechanically (never hand-copied) by
`scripts/generate_version_writer_overrides.py`:

- `--check` verifies the generated block is current; `--write` regenerates it.
- Generated methods live between `# BEGIN GENERATED VERSION OVERRIDES` and
  `# END GENERATED VERSION OVERRIDES` in each version writer.
- The generator must not emit `super()` or any post-write filtering.

### 30.4 Validator

`audit_class.py` reports `VERSION`. For every class whose group exists in the class's
synced release (its marker, else the base release) and differs from the comparison
release (`R4.3.1` when the class is base-release-synced, else the base release):

1. Read both XSD group sequences (filtering `atp.Status="removed"` and
   `atp.Status="obsolete"`, Rule 0044).
2. Collect the base writer's direct child tags and the base reader's read tags. The reader
   entry is `read<Cls>`/`get<Cls>`, else the method that constructs `Cls(...)` or receives it
   as a typed parameter; tags read by every `self.<helper>()` reachable from those entries are
   included (depth 2). Nested-wrapper child tags are ignored: writer tags are filtered to the
   union of both releases' group sequences.
3. For each release: if the base writer emits a tag outside the group, the release writer module
   **itself** must define `write<Cls>`/`set<Cls>` and every tag it emits must be in the group
   (`FAIL` otherwise). This is a per-module check: an inherited body from an earlier leaf does
   not satisfy `VERSION`, so a generated or hand-written release-module override required here
   must stay even when its body is identical to an earlier leaf's body. If a group-only member
   the base writer emits is not read by the base reader, the release parser must define the
   same-named `read<Cls>`/`get<Cls>` entry (`FAIL` otherwise).
4. No finding is `ok`; a group missing from either release is `INFO`.

Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_version_override.py`.

### 30.5 All-release per-class writer gate (`VERSION-ALL`)

`check_version_override` (§30.4) only compares the class's synced release with the
base release / R4.3.1 and only knows the two `VERSION_WRITERS` modules. That
misses `atp.Status="removed"` children on the other release leaves — the
`ClientServerToSignalGroupMapping` fix (2026-12-25) needed 11 hand-added
overrides that no gate had flagged.

`audit_class.py` therefore also runs `check_release_writer_groups` for every
class, reporting `VERSION-ALL`:

1. Read every bundled release XSD through `_all_release_group_members()` and
   `_all_release_obsolete_tags()`, keeping the class's own `xsd:group` direct
   `xsd:sequence` elements split into active, `atp.Status="removed"` and
   `atp.Status="obsolete"` sets; take the union of all three across all releases.
2. For each release with a dedicated writer leaf (Rule 0039), resolve the
   effective `write<Cls>` / `set<Cls>` along that release's MRO
   (`_release_method_body`) and collect literal tags emitted directly on the
   class element plus tags created by whole-object `self.write<Other>(container,
   obj)` calls (`_emitted_tags(..., include_children=True)`).
3. Filter collected tags to the cross-release union (so inherited base helpers
   such as `writeDataMapping` / `writeIdentifiable` are not misread as members of
   this class's group). Any tag marked `atp.Status="removed"` in that release's
   group is a **FAIL** (Rule 0044 requires raising on a non-empty value with the
   release in the message rather than emitting it); an `atp.Status="obsolete"` tag
   is written with a deduped release-bearing warning; any tag absent from that
   release's group is a **FAIL** — that release's schema does not declare the
   element, so the writer must add a release-specific override or remove the
   emission. The old 2.x/3.x absent-tag WARN let a class report `PASS` while
   still emitting schema-invalid XML (e.g. `HwPin` R4.0.3–R4.2.2 writing
   `FUNCTION-NAMES`/`PACKAGING-PIN-NAME`), so the sync gate treats it as a
   defect, not backlog.

This check is per-class and read-only: it finds every `write<Cls>` release
deviation for the class being synced, including releases that have no generated
override section. Do not add release leaves to
`scripts/generate_version_writer_overrides.py` just to satisfy `VERSION-ALL` —
implement the class's overrides in the release writers per Rule 0030.2 and
re-run `audit_class.py <ClassName>` until `VERSION-ALL` is green.

Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_version_override.py::TestReleaseWriterGroups`.

### 30.6 Writer-method release docstring (`VERSION-DOC`)

Every `write<ClassName>` / `set<ClassName>` definition in `src/armodel/writer/` opens with a
leading-newline (PEP 257) docstring listing **every** AUTOSAR release whose effective writer
resolves to that definition **and whose XSD declares the class** (the writer is XSD-activated;
a release whose schema lacks the class gets no emission — enforced statically by the
Rule 0039 writer hierarchy and the Rule 0027 validation gate, never by a runtime judgment)
on a single comma-separated line indented by two spaces before `-`, in canonical release order
(`AUTOSARRelease.RELEASE_XSD_MAPPINGS`), using the canonical `R`-prefixed release IDs
of Rule 0042 (`R2.0`, `R2.1.20`, `R3.2.3`, `R4.0.3`, `R4.2.2`, `R4.3.1`, `R23-11`, …)
so the docstring spells the same releases as the class's `# Releases:` line:

```python
    def writeClientServerToSignalGroupMapping(self, element, mapping):
        """
        Writer for AUTOSAR versions:
          - 4.0.3, 4.1.1, 4.1.2, 4.1.3, 4.2.1
        """
```

The opening newline is required: Black normalizes inline-opening multi-line docstrings and
strips the 2-space indent before `-`, while a leading-newline docstring keeps it.

Never abbreviate the list with vague family names such as `2.x/3.x` or `4.x`: a base writer can
serve many discrete releases and a reader must see all of them. A class present in **every**
release (`ARObject`) may instead spell the canonical Rule 0042 range run (`R2.0 - LAST`), which
resolves to the same release set. The effective releases are resolved through
`ARXMLWriterFactory._WRITERS` (the same MRO chain `VERSION-ALL` uses) and intersected with
the class's XSD declaration span (Rule 0042), so a release leaf lists its own single release
when the schema declares the class, while a shared base lists only the XSD-active releases
that inherit that method.

`scripts/generate_version_writer_overrides.py` preserves a base method's docstring and rewrites
its release list to the generated leaf's releases (`\nWriter for AUTOSAR versions:\n  - <release>`);
only methods whose base defines a docstring are touched.

`audit_class.py` reports `VERSION-DOC`: for every `write<Cls>` / `set<Cls>` definition in any
writer module, the raw docstring (base indentation stripped, 2-space `- ` indent preserved) must
equal `\nWriter for AUTOSAR versions:\n  - ` followed by the comma-separated effective releases,
or a canonical Rule 0042 range run resolving to that same release set.
A missing or mismatched docstring is a `FAIL`; no definition or an enum is `INFO`.

Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_version_override.py::TestWriterReleaseDoc`.


## Rule 0031 — Enum values are XSD tokens; validation lives in the `AREnum.value` setter *(updated 2026-12-06)*

The parser/writer token maps (`*_XML_MAP`) and their helpers (`_readEnumToken`/`_writeEnumToken`) are
**removed**. An enum's literal values ARE its XML tokens, and acceptance is decided by the model:

- `AREnum.value` validates via `validateEnumValue` and raises `ValueError` for values outside the
  class literals; an empty string is not a valid enumeration value. `setValue(None)` keeps the
  previous value (`None` is "leave unset"), but **no code may assign `.value` on an enum directly
  except the model/parser leaf helper** — go through `setValue` or the reader helper so validation
  and the warning-mode policy always apply. An enum literal MUST be the wire token
  from the spec `Enumeration` table / the XSD `--SIMPLE` enumeration — never a spec camelCase literal
  (`VariantPreCompile` → `VARIANT-PRE-COMPILE`) and never an invented value. `CalprmAxisCategoryEnum`
  (kebab → `COM_AXIS`/`FIX_AXIS`/`RES_AXIS`/`STD_AXIS`) is the precedent; the old kebab forms are
  `atp.Status="removed"` in the XSD.
- Reader: `self.getChildElementOptionalEnumValue(element, "TAG", EnumCls)` — a `ValueError` from the
  `value` setter routes through `notImplemented`, preserving the "Unsupported <TAG> <value>" message
  and warning-mode policy (strict mode raises, warning mode logs and leaves the member unset, which
  also covers an empty enum element). Writer: `self.setChildElementOptionalEnumValue(element, "TAG", value)`
  emits `getValue()` directly; add no translation or re-validation at the call site. Both enum helpers
  delegate to the literal helpers, so the inherited `T` timestamp is read and written; either the
  literal helper or the enum helper is acceptable for an enum member.
- **Do not re-introduce token maps or reverse-lookup loops** for enum tokens. If a wire token is not
  a member, fix the enum's literals (or the document) — not the call site.
- Gate: `tests/test_armodel/test_enum_xsd_gate.py` cross-checks the literals of every `AREnum`
  subclass against the R4.3.1 and R23-11 XSD enumerations, per type and in both directions; when a
  newer corpus (e.g. R26-11) is added to `autosar/`, extend the gate to that release's enumerations
  the same way. The model
  is the union of both releases: a literal active in only one release is legal, but every literal the
  release enumerates must be representable by the model. An enum whose *type* exists only in the newer
  release (R23-11-only feature domains: DDS_*, IPsec, IEEE1722, MACsec, TLS, newer DIAGNOSTIC_*, …)
  must be added to `R23_11_ONLY_ENUMS`; any other missing literal is a FAIL. There are no per-literal
  exception tables — fix the model instead of allowlisting.
- Checklist semantics are unchanged: the reader/writer columns for an enum-typed attribute are
  satisfied by the two helpers above; `audit_class.py` (Rule 0001.7 MEMBER) keeps treating enums as
  value-carried types and needs no per-member entry.

---

## Rule 0032 — XSD member coverage (read + write) *(added after the EcucDefinitionCollection audit gap, 2026-12-13)*

Rule 0029 checks the order of what the writer emits; it never asks whether every element the
class's XSD group declares is emitted **and** looked up. An element missing from one side is
silent data loss — the reader drops it on parse, the writer drops it on save, and the
round-trip tests still pass because both sides agree on the omission. Rule 0001.7 requires a
reader element and a writer element per kept attribute; Rule 0027 requires the emitted XML to
validate. `audit_class.py` enforces the coverage mechanically with the `XSD-MEMBERS` check:

1. Read the release XSD group named after the class (`EcucDefinitionCollection` →
   `ECUC-DEFINITION-COLLECTION`, `DiagnosticJ1939FreezeFrame` → `DIAGNOSTIC-J-1939-FREEZE-FRAME`)
   and take the direct `xsd:element` children of its top-level `xsd:sequence`, skipping
   `atp.Status="removed"` and `atp.Status="obsolete"` elements (they are the
   `XSD-REMOVED` check's subject, step 6 / Rule 0044).
2. Trace the writer entry points (`write<Cls>` then `set<Cls>`) and the reader entry points
   (`read<Cls>` then `get<Cls>`), following **every** same-side helper to three delegations deep —
   class helper → base helper → base base helper (`readChapterBody` → `readIdentifiable` →
   `readIdentifiableLevel`) — so a member written through inheritance counts as covered. Writer
   tags are collected regardless of the parent element: this check asks *presence*, not position.
3. Reader coverage counts tag literals in helper calls
   (`self.getChildElement…(element, "TAG")`, `self.getChildValueSpecification(element, "TAG")`)
   and `element.findall("./xmlns:TAG/*")` paths, normalized to the top-level segment.
4. Verdicts: an element traced on **exactly one** side is a `FAIL` (asymmetric — real round-trip
   loss; redo Steps 5 and 6 and add the missing reader/writer element). An element traced on
   neither side is a `WARN`: the class models none of it, which the PDF table decides — an
   XSD-only element stays unmodeled (Rule 0015) and the WARN is answered in 9b. A tag built from a
   variable (`for tag, getter in (…)`) cannot be traced statically and warns instead of failing.
   No matching group, no entry point on **either** side (both serialized inline by the
   aggregator), or an enum (serialized as an attribute value) is `INFO`/`ok` and stays a 9b eye
   item — but an entry point missing on exactly **one** side while the other side has a named
   entry point is a `WARN` (asymmetric naming — the inline side is invisible to static tracing,
   Rule 0013.2): extract the missing named entry point (`read<Cls>`/`write<Cls>`, filling a
   passed instance) or verify the inline coverage by hand at 9b. *(The one-sided branch upgraded
   from silent `INFO` after the `readIoHwAbstractionServerAnnotation` gap, 2027-01-01.)*
5. Run it whenever the class gains or changes a reader/writer element, and always in the 9a
   battery (Rule 0006). Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_xsd_members.py`.
6. **`XSD-REMOVED` — list `atp.Status="obsolete"`/`"removed"` members for 9b review
   (Rule 0044).** The same XSD group scan collects every direct `xsd:element` whose
   `appinfo` carries `atp.Status="removed"` or `atp.Status="obsolete"` together with its
   `mmt.qualifiedName` member name and source line. Verdicts:
   - each status element → `WARN` naming the target AUTOSAR release, the status, the
     required behavior (Rule 0044), and the 9b review requirement;
   - no status group element, an enum, or no XSD group → `ok`/`INFO`.
   A `removed` member is **not** required to be modeled; if a legacy field remains, its
   writer path skips it silently on a non-empty value (never emitted, no raise, no
   warning).
   Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_xsd_removed.py`.

---

## Rule 0033 — Reader/writer entry-point prefix matches its parameter shape *(added after the writer-method rename, PR #1134, 2026-12-20)*

Rule 0013.2 makes the two sides of a helper pair carry the same *suffix*, but says
nothing about the *prefix* — and the prefix is not arbitrary: it encodes the
method's parameter shape. A mismatch is silent, because the method still emits or
reads the right XML and the round-trip stays lossless; only the API lies to its
callers. Commit `f8b188792` (PR #1134) fixed 29 such methods: class writers named
`set<Name>` that create a class-named child **without a `key` parameter**.

| Side | Whole object (no `key`) | Keyed child (`key` parameter) |
|---|---|---|
| Writer | `write<Name>(element, obj)` | `set<Name>(element, key, value)` |
| Parser | `read<Name>(element, obj)` | `get<Name>(element, key)` |

- A `set<Name>` with no `key` is valid **only** when it writes a fixed tag that is
  not the class name: `setShortName` → `SHORT-NAME`, `setAnnotations` →
  `ANNOTATIONS`, `setApplicationArrayElement` → `ELEMENT`, and the other 28
  intentional fixed-tag singular setters. If its first literal child tag
  normalizes to the method's own `<Name>` (`ADMIN-DATA` → `AdminData`), it is a
  **class writer** and must be `write<Name>`. The commit's fixes:
  `setAdminData` → `writeAdminData`, `setStructuredReq` → `writeStructuredReq`,
  `setFileInfoComment` → `writeFileInfoComment`, `setShortNameFragment` →
  `writeShortNameFragment`, plus the SDG / axis / constraint helpers — 29 names,
  30 definitions including one release override.
- The inverse holds too: a `write<Name>` carrying `key` is a keyed child helper and
  must be `set<Name>`; a `read<Name>` carrying `key` is a keyed child reader and
  must be `get<Name>`.
- A `get<Name>` with no `key` that **fills a passed instance** is a class reader
  and must be `read<Name>`. A self-contained `get<Name>(element)` that constructs
  and returns the object is a legacy reader and must be reworked to
  `read<Name>(element, obj)`, moving the construction to the caller (prefer the
  enclosing object's `create<Name>(short_name)` factory when the class has a
  SHORT-NAME); `audit_class.py` reports it as `PREFIX` FAIL. A tag dispatcher
  `get<Name>(element, tag_name)` that selects a concrete subclass by XML tag stays
  exempt (see Rule 0034).
- Rule 0025's "naming is not uniform" (`readXxx` *or* `getXxx`, `writeXxx` *or*
  `setXxx`) is about **which ancestor's base helper is called**, not a licence for
  a keyed helper to use the class-level prefix or the other way round.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `PREFIX`. It indexes every parser/writer method — base, abstract, release
override, and the legacy base/leaf modules — by name, then checks the class's four
entry points `write<Cls>` / `set<Cls>` / `read<Cls>` / `get<Cls>`. The
class-named-child test uses the first literal `ET.SubElement` tag, normalized
`ADMIN-DATA` → `AdminData`; a method whose child tag comes from a variable is left
alone. `ok` quotes the entry points it found, and `WARN`/`FAIL` name the file and
line plus the rename to apply. Regression tests:
`.agents/skills/sync-autosar-class/tests/test_audit_class_prefix.py`.

When a rename lands, update every caller and test in the same pass (the commit
touched 34 files) and regenerate the writer table and checklist; writer output
must remain byte-identical. Prove the old names are gone:

```bash
grep -nE '\b(setAdminData|setStructuredReq|setFileInfoComment|setShortNameFragment)\b' src/armodel/writer tests || echo "old writer names gone"
```

---

## Rule 0034 — Cross-side prefix parity: `readXxx` pairs with `writeXxx`, `getXxx` pairs with `setXxx` *(added after the inline-content pairing fix, 2026-12-22)*

Rule 0013.2 pairs helpers 1:1 by *suffix* and Rule 0033 fixes each side's *prefix against
its own parameter shape*; neither says the two sides of one pair must sit in the same
prefix family — and a cross pair is silent: both sides work, the round-trip stays
lossless, only the naming lies to its callers. The families are:

| Family | Parser side | Writer side | Shape |
|---|---|---|---|
| Whole object | `read<Name>(element, obj)` — fills the passed instance | `write<Name>(element, obj)` — creates its own child tag | no `key` |
| Keyed child | `get<Name>(element, key)` | `set<Name>(element, key, value)` | `key` parameter |

- A **cross pair** (`readXxx` + `setXxx`, or `getXxx` + `writeXxx`) is a defect and is
  fixed by moving one side into the family the conformant side already occupies — never
  by documenting the mismatch:
  - Parser side already whole-object → the writer loses its `key`, hard-codes its tag
    internally (`writeAdminData` is the precedent), and every call site drops the tag
    argument. Worked example (2026-12-22): the inline-content cluster
    `setStd`→`writeStd`, `setXdoc`→`writeXdoc`, `setXfile`→`writeXfile`,
    `setXrefTarget`→`writeXrefTarget`, `setEmphasisText`→`writeEmphasisText`,
    `setIndexEntry`→`writeIndexEntry`, `setTt`→`writeTt` — seven keyed setters whose
    parser counterparts are `readXxx(element, obj)`; the call sites live in
    `writeMixedContentForParagraph` and its LongName/OverviewParagraph/Verbatim
    siblings, and writer output stayed byte-identical.
  - Parser side already keyed (a `get<Name>(element, key)` construct-and-return reader
    paired with a whole-object `write<Name>`) → per-case arbitration: either the writer
    grows a `key` and becomes `set<Name>`, or the reader is reworked to `read<Name>`.
    These are 9b calls, tracked in the Rule 0034 pairing-backlog sweep — do not resolve
    them silently during an unrelated sync.
- A tag dispatcher `get<Name>(element, tag_name)` that constructs the concrete subclass
  selected by the XML tag (e.g. `getValueSpecification`) is a self-contained legacy
  dispatch helper outside the keyed `get`/`set` family — it feeds the class's keyed
  wrapper pair (e.g. `getChildValueSpecification` ↔ `setChildValueSpecification`) and
  does not trigger `PAIRING`; the class's own `read<Name>` ↔ `write<Name>` pair stands.
- A suffix carrying **both** writer helpers (`set<Name>` and `write<Name>`) keeps only
  the one its parser side pairs with; the stray helper is deleted or merged.
- Rule 0025's "naming is not uniform" is about which ancestor's base helper is *called*,
  not a licence for cross prefixes — same caveat as Rule 0033's last bullet.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `PAIRING` (FAIL since the backlog sweep landed):
a cross pair names the rename with file:line on both sides, a stray double says
delete-or-merge, a proper pair emits `ok`. Regression tests:
`.agents/skills/sync-autosar-class/tests/test_audit_class_pairing.py` — its real-tree test pins the renamed
cluster and asserts the swept `Sdg` pair is clean (`readSdg` ↔ `writeSdg`).

Verify the cluster rename landed (model accessors such as `content.setTt(...)` are
Rule 0013.2 model-row setters and stay):

```bash
grep -rnE '\.set(Std|Xdoc|Xfile|XrefTarget|EmphasisText|IndexEntry|Tt)\(' src/armodel/writer tests/test_armodel/writer || echo "old writer names gone"
```

---

## Rule 0035 — Parser parent is the enclosing object, never `AUTOSAR.getInstance()` *(added after the root-parent constructor sweep, 2026-12-22)*

`Referrable.parent` is non-Optional (Rule 0001.6): the containment link and the
short name are set once at construction and `fullName` derives the qualified path
from them. The document root (`AUTOSAR.getInstance()`) is the parent **only** of
top-level `ARPackage`s; every nested `Referrable` child must be constructed by
the enclosing object's `createXxx(short_name)` factory, which passes `self` as
the parent and the real `SHORT-NAME` as the short name.

A legacy `get<Cls>(element, key)` construct-and-return helper that reaches for
`AUTOSAR.getInstance()`, `None`, or `""` as a stand-in parent/short name silently
disconnects the child from its container and fabricates a root-level `fullName`.
The same defect hides in an optional `read<Cls>(element, obj=None)` fallback that
constructs `Cls(AUTOSAR.getInstance(), "")`. Neither is a shortcut:

- Delete the legacy `get<Cls>` helper and construct the child in the enclosing
  reader via `obj.createXxx(short_name)` + `self.readXxx(child_element, child)`
  (the pattern `Table.createTableCaption`, `MlFormula.createFormulaCaption`,
  `MlFigure.createFigureCaption`, `MixedContentForParagraph.createStd` all use).
- If the model has no `createXxx` factory yet, add one (`self.xxx = Xxx(self, short_name)`)
  with the verbatim spec `Note` docstring, a checklist row, and a test asserting
  `getParent() is container` and `getShortName() == short_name`; drop the
  `setXxx` setter for that `Referrable` child (Rule 0001.6).
- Make `read<Cls>(element, obj)` take the instance created by the caller's
  `createXxx` factory — no `obj=None` fallback that fabricates a parent.

`AUTOSAR.getInstance()` calls that populate **document-level registries** rather
than a parent (`addARObject` for UUID registration, `addImplementationBehaviorMap`,
`addCompositionSwComponentType`, `addDataTypeMap`, `setRootSwCompositionPrototype`,
`addSystem`) are legitimate and are not flagged.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `PARENT` (FAIL) with file:line whenever the parser constructs that
`Referrable`-derived class with `AUTOSAR.getInstance()`, `None`,
`cast(ARObject, None)`, or an empty short name as the parent/short-name arguments;
a clean class emits `ok`. Regression tests:
`.agents/skills/sync-autosar-class/tests/test_audit_class_parent.py`. Verify the parser tree directly:

```bash
grep -nE 'AUTOSAR\.getInstance\(\)' src/armodel/parser/arxml_parser.py
```



---

## Rule 0036 — Unsupported dispatch must be reported *(added after the silent-skip dispatch sweep, 2026-12-22)*

A parser reader that loops over `findall(element, "CHILDREN/*")` and dispatches
on `getTagName`, and a writer that loops over a member collection and dispatches
on `isinstance`, must **report** an unrecognized tag/type. `else: continue` (or
a missing `else`) silently drops the element on parse or write: both sides stay
green while the ARXML loses data.

The required terminal shape is `self.notImplemented("Unsupported <X> <%s>" % tag_name)`
(or `% type(obj).__name__` on the writer side). `notImplemented` raises
`NotImplementedError` by default and logs an error in `warning=True` mode, so
the two modes are covered. A `notImplemented` anywhere in the loop body counts
— e.g. `if target is None: self.notImplemented(...)` after the dispatch chain.

Do not apply this to loops that legitimately skip tags handled elsewhere
(e.g. `SUP`/`SUB` in `readMixedContentForLongName` are consumed by `find`
before the inline loop) — make the skip explicit if such a loop is audited.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `DISPATCH` (WARN while the backlog remains) with file:line for in-loop
tag/type dispatch chains that contain no `notImplemented`; a clean class emits
`ok`. Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_dispatch.py`.
Parser/writer raise-mode and warning-mode coverage:
`tests/test_armodel/parser/test_unsupported_dispatch.py` and
`tests/test_armodel/writer/test_unsupported_dispatch.py`.


---

## Rule 0037 — Keyed get/set reserved for no-SHORT-NAME classes whose tag varies *(added after the helper-shape sweep, 2026-12-22; clarified 2026-12-22)*

The keyed child family is defined by its parameter shape (Rule 0033):

| Family | Parser side | Writer side | Applies to |
|---|---|---|---|
| Whole object | `read<Cls>(element, obj)` | `write<Cls>(element, obj)` | any class — SHORT-NAME or no SHORT-NAME |
| Keyed child | `get<Cls>(element, key)` | `set<Cls>(element, key, value)` | classes with **no** SHORT-NAME whose XML tag varies or is caller-selected |

The restriction is **one-directional**: keyed `get<Cls>`/`set<Cls>` is never
allowed for a `Referrable` child, but a no-SHORT-NAME class does **not** have to
be keyed. The `key` exists because the XML tag is chosen by the caller and may
differ across call sites; when the class is always emitted under one fixed tag,
the key is a constant repeated at every call site and buys nothing.

- **SHORT-NAME child** — a `Referrable` child gets its parent and real
  `SHORT-NAME` from its aggregator's `createXxx(short_name)` factory (Rule
  0001.6), then `read<Cls>` / `write<Cls>` fill or emit it. A keyed
  `get<Cls>`/`set<Cls>` for such a class drops the containment link and
  fabricates a root-level `fullName` — the same defect class as Rule 0035,
  reached from the other side. (Rule 0038 covers the multi-wrapper-tag
  exception.)
- **No-SHORT-NAME, tag varies** — the same class is emitted under different
  tags selected by the caller (e.g. `AutosarVariableRef` under
  `USED-DATA-ELEMENT`, `ACCESSED-VARIABLE`, `NV-RAM-BLOCK-ELEMENT`, …). Use
  keyed `get<Cls>(element, key)` / `set<Cls>(element, key, value)`; the key
  must be a genuine dispatch key (two or more literal tags across call sites).
- **No-SHORT-NAME, single fixed tag** — when the class is always emitted under
  one fixed tag (e.g. `BswModeReceiverPolicy`, `SpecificationScope`,
  `RuleArguments`), use whole-object `read<Cls>(element, obj)` /
  `write<Cls>(element, obj)` with the tag hardcoded in the writer (Rule 0033's
  `writeAdminData` precedent; section A converted the single-key setters this
  way, and the section-B non-star classes stay `read`/`write`). A keyless
  `get<Cls>(element)` construct-and-return is the legacy form of this case —
  Rule 0033 warns on it; prefer `read<Cls>`. A single-literal-key keyed helper
  (`SwTextProps`, `ReceptionComSpecProps`, `BswModeSwitchAckRequest`, …) is
  reported by `KEYCOUNT` (FAIL) and converted to whole-object `read`/`write`.

Fixed-tag setters (`setShortName` → `SHORT-NAME`, `setApplicationArrayElement`
→ `ELEMENT`) have no `key` parameter and are exempt; they are not keyed child
helpers. A `get<Cls>` with a `key` that fills a passed instance is a fill helper
misnamed `get` (Rule 0033) and is reported by `PREFIX`, not `KEYED`.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `KEYED` (WARN while the backlog remains) with file:line when a keyed
`get<Cls>`/`set<Cls>` helper targets a class whose MRO reaches `Referrable`;
a clean class emits `ok`. Whole-object `read`/`write` on a no-SHORT-NAME class
is always `ok`. Regression tests:
`.agents/skills/sync-autosar-class/tests/test_audit_class_keyed.py`.

`KEYCOUNT` (FAIL) covers the single-literal-key case: a keyed `get<Cls>` /
`set<Cls>` helper for a model class whose `key` is the same literal tag at every
repo-wide call site is a fixed tag in disguise and must drop `key`, hardcode
the tag and become `read<Cls>` / `write<Cls>`. Genuine multi-tag helpers and
the polymorphic tag dispatcher `TransportProtocolConfiguration` stay silent.
Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_keycount.py`.


---

## Rule 0038 — Multi-tag SHORT-NAME classes: keep keyed writer, use `read<Cls>Content` *(added after the pairing sweep, 2026-12-22)*

This is an **explicit exception to Rule 0037**, which says keyed `get<Cls>` /
`set<Cls>` helpers are for classes with no SHORT-NAME. Here the class **does**
have a SHORT-NAME (`Referrable` in MRO), and the key is **not** the short name —
it is the **wrapper XML tag** chosen by the caller. The same class is emitted
under several different tags, e.g. `Caption` as `FIGURE-CAPTION` /
`TABLE-CAPTION` / `FORMULA-CAPTION`, `SwServiceArg` as `SW-SERVICE-ARG` /
`RETURN-TYPE`. The short name still lives inside the object as its `SHORT-NAME`
child.

Because the key varies, the writer keeps a keyed wrapper
`set<Cls>(element, key, value)` (Rule 0033) that creates the wrapper tag and
delegates to a content writer **`write<Cls>Content(element, obj)`**. The parser
side has no class-named `read<Cls>` (cross pair with the keyed writer, Rule 0034)
and no `get<Cls>` construct-and-return (would fabricate a parent / short name for
a class that has one, Rule 0035). Name the parser helper
**`read<Cls>Content(element, obj)`** to pair with the content writer:

- it fills an instance created by the enclosing object's factory
  (`entry.createArgument(short_name)`, `table.createTableCaption(short_name)`,
  `figure.createFigureCaption(short_name)`, …), so parent and SHORT-NAME stay
  correct;
- the `Content` suffix marks it as a content-level fill helper, not a class
  reader — no cross pair is formed, and `PAIRING` sees only the keyed writer;
- it calls the heritage chain (`readIdentifiable` / `readMultilanguageReferrable`)
  on the passed instance like any class-level reader;
- the writer's `write<Cls>Content` mirrors it exactly, so the two content
  helpers carry the same suffix and satisfy Rule 0013.2.

Concrete examples: `readCaptionContent` (key = FIGURE-/TABLE-/FORMULA-CAPTION),
`readSwServiceArgContent` (key = SW-SERVICE-ARG / RETURN-TYPE). Rule 0037's
multi-key exemption covers the writer side; this rule covers the reader side.

**Cross-era wrapper differences follow the same pattern.** When an era or release
wraps the same model class under a different tag (e.g. legacy `APPLICATION-ERRORS` /
`APPLICATION-ERROR-MAPPING` vs R4.0.3+ `APPLICATION-ERROR`, both carrying
`ApplicationErrorMapping`), override the **member class's** `write<Cls>` in the
era base (Rules 0030 / 0039.1) and factor the shared content into
`write<Cls>Content` / `read<Cls>Content`. The enclosing `write<Parent>` /
`read<Parent>` calls the member helper once — never duplicate `writeARObject` /
the member's element statements inside the aggregator. `audit_class.py`'s `MEMBER`
check now inspects `BaseARXMLWriterLegacy` as well as `ARXMLWriter` and
`BaseARXMLWriterR4x`, so a legacy override cannot hide a missing helper call;
`BASE` accepts a direct `read<Cls>` → `read<Cls>Content` → `readARObject` chain.

**Verification.** No mechanical check enforces the suffix; confirm at 9b that
(a) the class has a SHORT-NAME, (b) the writer key genuinely varies across call
sites, (c) the reader fills a factory-created instance, and (d) the content
helpers are named `read<Cls>Content` / `write<Cls>Content`. See
`docs/development/parser_writer_conventions.md` §1.5.

---

## Rule 0039 — Release-writer placement ladder; the factory code is the dispatch truth *(added after the dedicated-release-writer split, PR #1155, 2026-12-24)*

Since PR #1155 every supported release owns a writer class. The ladder, top to
bottom:

| Layer | File | Holds |
| --- | --- | --- |
| `AbstractARXMLWriter` (ABC) | `src/armodel/writer/base/abstract_arxml_writer.py` | options processing, `notImplemented()`, the `setChildElementOptional*` primitives |
| `ARXMLWriter` (abstract — direct instantiation raises `TypeError`) | `src/armodel/writer/base/arxml_writer.py` | `save()`, `_validateDocument()`, every writer method shared across releases, and every method reachable from the shared dispatch chains (`writeARPackageElement`, `writeARPackageElementRest`, `writeDiagnosticElement`) |
| `BaseARXMLWriterLegacy` / `BaseARXMLWriterR4x` — sibling era bases, both direct children of `ARXMLWriter` | `src/armodel/writer/legacy/base_arxml_writer_legacy.py` / `src/armodel/writer/r4x/base_arxml_writer_r4x.py` | overrides shared by every release of one era (R2.0–R3.2.3 / 4.0.3–latest) |
| `ARXMLWriterR<release>` leaves | `src/armodel/writer/{legacy,r4x}/arxml_writer_<release>.py` | a **linear inheritance chain** (each release subclass inherits the previous release's leaf: `ARXMLWriterR4_0_3(BaseARXMLWriterR4x)`, `ARXMLWriterR4_1_1(ARXMLWriterR4_0_3)`, `ARXMLWriterR4_1_2(ARXMLWriterR4_1_1)`, … `ARXMLWriterR26_11(ARXMLWriterR25_11)`; legacy `ARXMLWriterR2_0(BaseARXMLWriterLegacy)` → … → `ARXMLWriterR3_2_3`, with removed `3.0.0` and `4.1.0` leaves skipped), so a real override lives in the earliest release that needs it and later releases inherit it; an empty shell subclass is correct (R24-11, R25-11, R26-11 ship zero overrides) |

### 39.1 Placement

- **The class's XSD span decides**, same logic as Rule 0030 one layer up:
  declared only by a 2.x/3.x XSD → `BaseARXMLWriterLegacy`; declared from 4.0.3
  through the latest release *and not reachable from a shared dispatch chain* →
  `BaseARXMLWriterR4x`; everything else (shared helpers, cross-era members) →
  `ARXMLWriter`. A single-release deviation overrides the same method name and
  signature in the release leaf.
- Place an override at the **lowest base class shared by every release that
  needs it** — never copy one override into sibling leaves, never widen an era
  base with a single-release deviation. Because the release leaves form a linear
  chain, a real body declared in the **earliest** release that needs it is
  inherited by every later release; a later leaf overrides it when its XSD group
  differs from the base/union group. For additive opt-in classes (a suppression
  stub exists), an identical duplicate real body in a later active leaf on an
  unchanged group signature is a redundant copy and fails `ADDITIVE`; an
  unstubbed class skips that duplicate check, and a release-module override
  required by Rule 0030.4 (`VERSION`) or Rule 30.3 generation stays even when its
  body matches an earlier leaf's body. When a group shrinks and later regains
  members (e.g. `HwPin`: reduced `R4.0.3`–`R4.3.0` shape, then `FUNCTION-NAMES`
  /`PACKAGING-PIN-NAME` restored at `R23-11`), the leaf that regains the members
  declares a manual override because the earlier leaf's reduced body shadows
  `ARXMLWriter`.
- **Cross-era placement is span-driven, not effective-release-driven.** A class
  declared on both sides of the era split keeps its union body in `ARXMLWriter`
  even when every R4 leaf overrides it and `VERSION-DOC` lists only one side; do
  not move that body into an era base merely because that era is its only
  remaining inheritor (precedent: `writeClientServerToSignalGroupMapping`). Use
  `BaseARXMLWriterLegacy` / `BaseARXMLWriterR4x` only for an era-shared override
  when that era's XSD genuinely needs a different serialization. Keep the
  `ARXMLWriter` body as the **union** emission of all active group members:
  `XSD-MEMBERS` traces that shared body statically (not leaf overrides), so
  shrinking it to a sub-span subset produces a strict-audit `WARN` that the
  missing tags are never emitted. Put a sub-span shape in the earliest release
  leaf that needs it, inherited forward.
- **Hard architectural invariants** (enforced by
  `tests/test_armodel/writer/r4x/test_base_arxml_writer_r4x.py`):
  - `ARXMLWriter` and `BaseARXMLWriterR4x` define **disjoint** method names
    (`test_no_method_is_defined_in_both_writer_classes`). A method cannot be
    declared in `ARXMLWriter` and implemented in `BaseARXMLWriterR4x`.
  - `BaseARXMLWriterR4x` holds only methods spanning `4.0.3`–`R26-11`
    (`test_base_r4x_methods_match_xsd_span_rule`); a class removed before
    `R26-11` cannot move there even if its body only serves early 4.x releases.
  - `ARXMLWriter` carries no `@abstractmethod`: `test_base_writer_is_abstract`
    pins the direct-instantiation `TypeError` message, which `ABCMeta` would
    pre-empt.
  Consequently, a cross-era accessor whose `ARXMLWriter` body is fully
  overridden by `BaseARXMLWriterLegacy` (e.g.
  `writeClientServerToSignalGroupMapping`, used only by `4.0.3`–`4.2.1`) stays
  a **concrete union body in `ARXMLWriter`** — Rule 0041 case B — not an
  abstract contract. `VERSION-DOC` on that body lists its exact effective
  releases so the single-era usage is explicit.
- The model stays the union of all releases (Rule 0030); versioning lives only
  in this writer hierarchy, never in runtime `if release` checks.

### 39.2 Dispatch — trust `factory.py`, not prose

- `ARXMLWriterFactory._WRITERS` maps release string → class. A **declared but
  unmapped release falls back flat to `ARXMLWriterR4_0_3` with one WARNING**;
  `create(None)` falls back silently. There is **no release-order fallback
  ladder**.
- ⚠️ **Trust `factory.py` + `tests/test_armodel/test_factory.py` over any prose.**
  An older revision of `docs/development/parser_writer_conventions.md`
  described a release-order fallback ("at or after R23-11 →
  `ARXMLWriterR23_11` …") and a session that trusted the prose over the code
  answered the dispatch question wrong; the doc has since been corrected
  (together with its "the second era base is currently empty" claim), but the
  lesson stands: verify every dispatch claim against the factory code and its
  tests, and fix prose that contradicts them when you touch this area.
- Class names are machine-derived
  (`test_factory.py::test_factory_has_a_dedicated_writer_for_every_release`):
  `"ARXMLWriter" + release.replace(".", "_").replace("-", "_")`, with a leading
  `R` added when the release does not start with one — `"4.3.1"` →
  `ARXMLWriterR4_3_1`, `"R23-11"` → `ARXMLWriterR23_11`. Release-suffix naming
  only; version-prefixed forms (`R431ARXMLWriter`) are rejected.
- The factory stamps `writer.release`, which is **authoritative for
  `xsi:schemaLocation` at `save()`** (mismatch → warning, writer release wins).
  New call sites go through `ARXMLWriterFactory` — never construct a release
  writer directly in CLI/lib paths.
- Parser contrast: `ARXMLParserFactory._PARSERS` maps only `4.3.1` and
  `R23-11`; every other release rides the base parser (which behaves as
  `DEFAULT_RELEASE` R23-11) — silent for `None`, warning for
  declared-but-unmapped.

### 39.3 XSD-gated writer activation (`ACTIVATION`, `ADDITIVE`)

The class's XSD declaration span (Rule 0042) — **not** Python inheritance —
decides where `write<ClassName>` may live and which releases may activate it.
A release whose XSD does not declare the UPPER-SNAKE name must resolve to
**no** `write<ClassName>` definition or to a static `notImplemented`
suppression in that release's writer layer; a release whose XSD declares it
must resolve to a real implementation. Consequently a 4.x-only class must
never be left in the shared `ARXMLWriter` (inherited by legacy writers), and a
class starting after 4.0.3 placed in `BaseARXMLWriterR4x` needs an explicit
suppression in `ARXMLWriterR4_0_3` plus one in `BaseARXMLWriterLegacy`.
No runtime `if release` or per-call XSD scan is used — placement and
suppression are static in the writer hierarchy. An abstract class whose own
XSD group is an empty `<xsd:sequence/>` owns no element writer; its wrapper
element is emitted by the aggregator with subtype dispatch, so `ACTIVATION`
reports an INFO hand-off rather than requiring a `write<Cls>` definition.

**Placement is additive (opt-in), never subtractive.** For a class active on
only some releases, put the **raising contract stub** in the highest shared
base that covers the inactive releases (e.g. `ARXMLWriter` for a class starting
at R22-11), and put **one** real `write<ClassName>` body in the **earliest
XSD-active release leaf** (e.g. `ARXMLWriterR22_11`); because the release
leaves form a linear chain, the later active leaves (R23-11 … R26-11) inherit
that body with zero overrides. A later active leaf declares its own real body
when its XSD group deviates from the group the inherited body was written for;
for additive opt-in classes (stub present), an identical duplicate body in a
later active leaf on an unchanged group signature is a redundant copy and fails
`ADDITIVE`. That duplicate check runs only when a suppression stub exists, and
a release-module override required by Rule 0030.4 stays even if its body matches
an earlier leaf's body. A group that shrinks and regains members needs a manual
override at the leaf where the members return. The stub is an ordinary
`def write<ClassName>(self, element, obj): self.notImplemented("Unsupported <ClassName> ...")`
— with **no** `@abstractmethod` decorator, so every unsupported release leaf stays
instantiable with zero overrides and `ARXMLWriterFactory` can still create it.
Never implement the real body in a base and scatter `notImplemented`
suppression overrides across the unsupported subclasses: the subtractive
shape hides which releases actually support the class and forces a reader to
check each leaf. `ADDITIVE` enforces the opt-in shape: a real body in a base
with suppression stubs below it, or a duplicate real body on an unchanged XSD
group, is a FAIL. (Existing subtractive classes such as `FMFeatureModel` are
grandfathered until their own re-sync.)

`VERSION-DOC` (Rule 0030.6) is what ties the single body to the span it serves:
its docstring lists **every** release whose effective writer resolves to that
definition (e.g. `- R22-11, R23-11, R24-11, R25-11, R26-11`), so a reader sees
at the one definition which releases activate it.

**Mechanical.** `audit_class.py ACTIVATION` resolves the effective writer
method along each release's MRO and compares it with `_release_span_index()`;
`ADDITIVE` walks each writer layer's `write<ClassName>` definitions and
forbids a real body above a suppression stub (the subtractive shape) as well as
redundant duplicate real bodies on an unchanged XSD group, while allowing a
raising stub above one real leaf body inherited down the chain (the additive
shape). `_release_writer_paths` follows the release writer's MRO so
`VERSION-ALL` checks the effective (inherited) body against each release's XSD
group. `test_base_r4x_methods_match_xsd_span_rule` enforces the R4x placement
and suppression invariant. Backlog classes still in the shared base are exposed
as `ACTIVATION` FAILs when audited and are fixed by the same static move.

---

## Rule 0040 — Adding a release writer: one registration chain, enforced by gates *(added after the dedicated-release-writer split, PR #1155, 2026-12-24)*

A new release (example `R27-05`) touches the files below; land them together —
the gates compare whole-table states, so a partial chain fails CI:

1. `src/armodel/release.py` — add `"R27-05": "AUTOSAR_00056.xsd"` to
   `AUTOSARRelease.RELEASE_XSD_MAPPINGS` (after the newest existing entry).
   Everything derives from this table: `RELEASES`, ordering, schema-location
   sniffing, `schema_location_for_release()`, and `setARRelease()` acceptance.
2. Writer file — `src/armodel/writer/r4x/arxml_writer_r27_05.py` (pre-4.0
   releases → `writer/legacy/`), named per Rule 0039, a shell subclass of the
   era base:
   `class ARXMLWriterR27_05(BaseARXMLWriterR4x):` + a one-line docstring. Add
   real overrides only when the release genuinely deviates.
3. `src/armodel/writer/r4x/__init__.py` — import + `__all__` entry.
4. `src/armodel/writer/__init__.py` — import + `__all__` entry.
5. `src/armodel/factory.py` — import + `"R27-05": ARXMLWriterR27_05` in
   `_WRITERS`, after the previous release. This is the dispatch registration.
6. Bundle the release XSD at `src/armodel/validation/schemas/R27-05/` (official
   copies from autosar.org — never hand-edit content,
   `validation/schemas/README.md`) and register it in `ARXMLValidator._SCHEMA_PATHS`
   (`src/armodel/validation/validator.py`, lowercased filename key).
7. Docs table — add the release to `VERSION_WRITERS` in
   `scripts/generate_version_writer_class_table.py` and regenerate
   `docs/plan/writer/version-writer-class-table.md`. ⚠️ Two constants share the
   name `VERSION_WRITERS`: the class-table script lists **every** release;
   `scripts/generate_version_writer_overrides.py` lists **only releases with
   generated overrides** (`R4.3.1`, `R23-11`) — add there only when the release
   first needs real overrides. `scripts/generate_writer_checklist.py` picks
   releases up automatically from `AUTOSARRelease.RELEASES`.
8. Run the gates — most checks are table-driven and go green automatically once
   steps 1+5+6 land: `tests/test_armodel/test_factory.py` (registry parity,
   derived class name, silence for mapped releases),
   `tests/test_armodel/test_release_tables.py` (bundled schema, validation on
   save, round-trip per release),
   `tests/test_armodel/validation/test_bundled_schemas.py` (schema compiles;
   slow-marked).

Release-scoped writer gates to extend when the release needs its own
verification (sample-based, not table-driven — extend deliberately):

- `tests/integration_tests/test_versioned_writer_loss.py` — a release writer
  may drop an element **only** when its release XSD marks the member removed or
  obsolete (Rule 0044) or the release lacks it; the `RELEASES` tuple lists the
  verified writers (`R4.3.1`, `R23-11`).
- `tests/integration_tests/test_version_mapping.py` — canonical release↔XSD
  mapping; also rejects removed legacy `4_3` schema names.
- `tests/integration_tests/test_xsd_corpus_audit.py` — every schema-gated
  corpus file validates clean, no allowlist.

Escape hatches: if the XSD genuinely cannot be bundled yet, add the release to
`RELEASES_WITHOUT_BUNDLED_SCHEMA` **and** `KNOWN_UNVALIDATED_RELEASES` in
`tests/test_armodel/test_release_tables.py` — currently empty (`frozenset()`), since
the removed `4.1.0` release is no longer in `RELEASES`. The
parser side needs nothing: unmapped releases ride the base parser (Rule 0039).

**Mechanical.** steps 1–8 are gated by the named tests; run them before
committing a release-writer addition.

---

## Rule 0041 — Overridden accessors: the parent declares the contract and raises, children implement *(added 2026-12-25, after the accessor-contract design review)*

Scope: class-level accessors only — `write<Cls>`/`set<Cls>` on the writer side
and `read<Cls>`/`get<Cls>` on the parser side. Out of scope: `__init__` and the
`type(self) is X` direct-instantiation guards, `save`/`load`, the
`setChildElementOptional*` primitive helpers, and the whole `models/` layer
(its guard idiom is a separate convention).

### 41.1 Two accessor shapes; only one makes the parent abstract

The decision is one question: does the parent have a real cross-release body?

- **Contract accessor — the parent body is, or would be, a whole-body
  `notImplemented` stub.** The parent has no serialization of its own; the
  children own the work. The parent declares the accessor `@abstractmethod`
  **and keeps the raising body** (`self.notImplemented("Unsupported <Cls>
  <%s>" % ...)`). Two mechanisms, two moments: `ABCMeta` freezes
  `__abstractmethods__` and blocks *instantiation* of any subclass that does
  not define the name — inheriting the abstract function object does **not**
  satisfy the contract, so a conversion must place a satisfaction point below
  the parent (Rule 0039 ladder: an accessor reachable from a shared dispatch
  chain is satisfied in `ARXMLWriter`; an era-only accessor in its era base;
  a supporting era implements it for real —
  `BaseARXMLWriterLegacy.writeModuleConfiguration` is the precedent). A
  contract declared on `ARXMLWriter` or `AbstractARXMLWriter` **cannot** be
  satisfied by `BaseARXMLWriterR4x`: Rule 0039.1's disjoint-name invariant
  forbids the same method in both `ARXMLWriter` and `BaseARXMLWriterR4x`, so
  such contracts are satisfied in `BaseARXMLWriterLegacy` or in the R4x release
  leaves. Because `@abstractmethod` never fires at call time, the body is what raises
  on a `super().writeXxx(...)` hand-up or a class-qualified call
  (`AbstractARXMLWriter.writeXxx(inst, ...)`): strict mode raises
  `NotImplementedError`, warning mode logs — the Rule 0036 two-mode
  contract. `@abstractmethod` over a bare `pass`/docstring body violates this
  rule. Worked example: `AbstractARXMLWriter.writeModuleConfiguration`
  (`abstract_arxml_writer.py:99`) is this rule's shape minus the decorator;
  its real implementation is `BaseARXMLWriterLegacy` (:34), dispatched from
  the shared chain (`arxml_writer.py:14803`).
- **Refinement accessor — the parent carries the union body; a release leaf
  narrows it.** The parent body **stays**; no abstractness. Rule 0030
  version-deviation overrides are refinements, not contracts — e.g.
  `writeSwRecordLayoutV`: `ARXMLWriter` emits `CATEGORY` (:15723) and the
  R23-11 leaf re-implements the method without it. Declaring such a parent
  abstract would force a re-implementation into every sibling release and
  strand the other era (each of its leaves would need a stance for an
  element its releases never contain), while `test_factory.py` reports the
  damage only as a wave of instantiation `TypeError`s. Case-B overrides keep
  the Rule 0030.2 full-body shape — no `super()` hand-up, the dropped member
  sits mid-sequence. Even when one era fully overrides the parent (so the
  parent body in practice serves only the other era), the body stays concrete:
  `writeClientServerToSignalGroupMapping` (`arxml_writer.py:16119`) is
  overridden by `BaseARXMLWriterLegacy` for 2.0–3.2.3 with no `super()` call,
  leaving `ARXMLWriter`'s union body for `4.0.3`–`4.2.1` only; `VERSION-DOC`
  lists those six releases explicitly. Moving it to an `@abstractmethod` in
  `ARXMLWriter` plus a body in `BaseARXMLWriterR4x` violates all three
  invariants in Rule 0039.1.

### 41.2 Decision procedure (at accessor creation or next class sync)

1. Parent has real cross-release behavior → concrete parent; Rule 0030
   overrides refine it (case B).
2. Parent would be a stub → `@abstractmethod` + raising body; implementations
   in the era base(s)/leaves that support the concept; a non-supporting era
   defines its stance explicitly at its Rule 0039 level so its leaves
   instantiate (case A).
3. Never: a stub without the decorator (an unenforced contract — a
   half-implemented leaf fails only at write time); the decorator without a
   raising body; a leaf with no reachable implementation (the machine gate is
   `test_factory.py::test_factory_has_a_dedicated_writer_for_every_release`).
4. `pass`-body parent accessors with **no** overriding children
   (`writeDiagnosticConditionGroup`, `readDiagnosticConditionGroup`,
   `readJ1939NmEcu`) are shared internal helpers, not contracts — outside
   this rule's trigger.

**Exception — additive opt-in activation stub (Rule 0039.3).** When a base
declares `write<Cls>` as a raising `notImplemented` contract stub and **one**
real body lives in the earliest XSD-active release leaf (inherited by later
active leaves down the linear chain), the decorator is deliberately omitted:
`@abstractmethod` would make the inactive release leaves abstract and
un-instantiable, breaking `ARXMLWriterFactory`. Such a stub is a third,
legitimate shape — an *opt-in contract* — and `ABS` does not warn on it
(`ADDITIVE` validates the shape instead). See Rule 0039.3.

Parser side: the same two shapes govern `read<Cls>`/`get<Cls>`; the raiser is
the parser's `self.notImplemented` (`abstract_arxml_parser.py:92`). The
parser release shells (`ARXMLParserR4_3_1`, `ARXMLParserR23_11`) currently
override nothing, so the rule is prospective there.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `ABS`: a whole-body `notImplemented` stub (or bare body) accessor
overridden below without `@abstractmethod` **warns** — while the
`writeModuleConfiguration` backlog remains — unless the definitions form the
Rule 0039.3 additive opt-in shape (one raising stub in a base, one real body in
the earliest active release leaf); `@abstractmethod` without a
raising body, or with no satisfaction point below it in the ladder, **fails**;
a union-body parent with a release-leaf override is `ok` (case B).
Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_abs.py`. A conversion
additionally adds an abstractness assertion beside the
existing tests in
`tests/test_armodel/writer/r4x/test_abstract_arxml_writer.py`
(`assert "writeModuleConfiguration" in AbstractARXMLWriter.__abstractmethods__`),
updates the `ConcreteARXMLWriter` test helper (it must define the converted
name or it cannot instantiate), and adjusts the guard-message test —
`ABCMeta` raises before `__init__` runs, so the
`"AbstractARXMLWriter is an abstract class."` match becomes the ABCMeta
message (wording varies across 3.8–3.13; match loosely). Enforcement is
forward-looking: apply when creating the accessor or when next touching the
class; existing Rule 0030 override pairs are grandfathered until their class
syncs — no retroactive sweep.
`docs/development/parser_writer_conventions.md` (the "Writer" dispatch
paragraph) documents today's `writeModuleConfiguration` design; update it
when a conversion changes the shape.

---

## Rule 0042 — The class checklist records the class's AUTOSAR release span (`# Releases:`) *(added 2026-12-25, after the release-span design review)*

The `# Spec:` lines and the `# Spec verified:` stamp record which **corpus the
class's text came from**; neither says which AUTOSAR releases the class
itself exists in — the question every release-writer decision (Rules
0039/0040) starts from. The checklist therefore carries one more header line,
placed between the stamp and the `# Columns:` line:

```
# Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.2, p.54
# Spec verified: R23-11
# Releases: R2.1.20-R4.0.3, R4.1.1-R4.2.2, R4.3.1-R26-11
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
```

### 42.1 Meaning and format

- **The span is XSD presence**: a release belongs to the span when its schema
  declares the class's UPPER-SNAKE name (`_upper_group_name`) as a `group`,
  `complexType`, `element`, `simpleType` **or** `attributeGroup` — legacy
  schemas declare classes as `<xsd:element>` rather than groups, and
  attribute-only classes (`ARObject`) live in an `<xsd:attributeGroup>` from
  R2.0 onward, so all five kinds count.
- The line is exactly `# Releases: <run>(, <run>)*` — nothing else on the
  line. A run is `FIRST`, `LAST`, a single release, or `A - B` over the
  release-table spellings (`src/armodel/release.py` `RELEASE_XSD_MAPPINGS`
  keys, `R`-prefixed, oldest→newest); alias directory spellings (`R4.3`,
  `R3.1`) never appear. **` - ` (spaced hyphen) is the range separator** —
  never an unspaced `-`, because release IDs themselves contain `-`
  (`R22-11-R26-11` is ambiguous, whereas `R22-11 - R26-11` is unambiguous).
  Disjoint spans are comma-separated runs. `FIRST` / `LAST` anchor to the
  oldest / newest release.
- **Unreadable-schema releases are not asserted**: the span is verified only
  over releases whose schema the audit can actually read (all 36 releases in
  `RELEASES` have a bundled schema today). A run *across* any unreadable
  release is fine; the derived span's runs therefore break at unreadable
  releases when any are present. A *standalone* release the audit cannot read
  warns as unverifiable.

### 42.2 Workflow

- Written at **Step 7** with the rest of the checklist. Derive it, don't
  guess: the audit prints the derived span in its missing-line warning, or
  scan the bundled schemas for the class's group name before writing.
- The `SPAN` audit check verifies at 9a: missing line on a class whose span
  **WARNs** (backlog — existing classes pick the line up at their next sync,
  no retroactive sweep); a line that contradicts the schema-derived span
  **FAILs**; a standalone unverifiable release **WARNs**; a class with no
  schema declaration at all (`IPsecSaProps` today) is an **INFO** hand-off —
  no line required, verify by hand at 9b.
- The stamp and the span are independent: a class stamped `R23-11` may have
  span `R2.1.20-LAST` (verified against the R23-11 corpus, present since
  R2.1.20).

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `SPAN`. Regression tests:
`.agents/skills/sync-autosar-class/tests/test_audit_class_span.py` — run-notation expansion
(hyphenated names, FIRST/LAST, disjoint runs, single release), the
verifiable/unverifiable distinction, backlog WARN, mismatch FAIL, INFO
hand-off, and real-tree pins (`SwRecordLayoutV` present through `R26-11` and
absent from `R2.0`; `ModuleConfiguration` legacy-only through `R3.2.3`).

---

## Rule 0044 — XSD member status policy (`obsolete`, `removed`) *(added 2026-12-26, XSD-profile writer engine design)*

A member's status is **read from the target release XSD's `atp.Status`**, never hand-coded
in the writer or the checklist. An unmarked member of an `obsolete` class inherits
`obsolete`; a `removed` class or group makes its members `removed`. `candidate` and
`draft` members are active and written with no warning. This rule governs **class
members**; enum literal status stays under Rule 0011 (an `obsolete` literal keeps its
active tuple slot; only `removed` leaves it).

**Writer behavior on save:**

| Member status | Value set | Message requirement |
|---|---|---|
| `obsolete` | Write it and emit **one warning per (class, tag) per save** (deduped) | warning names the AUTOSAR release and `atp.Status="obsolete"` |
| `removed` (member, class or group) | **Skip** it — never emit, and raise/warn nothing (the member does not exist in that release); unset/empty writes nothing | no message (silent skip) |

Every obsolete-member warning message **must contain the AUTOSAR release version**
(e.g. `R26-11`, `4.3.1`) so the offending standard is visible without a stack trace.
Removed members are skipped silently regardless of `options={"warning": True}`.

**Interaction with other rules:** `atp.Status="removed"` does **not** create the
Rule 0019 legacy round-trip obligation; a `removed` member is not modeled by default
(Rules 0001.3, 0015), and a retained legacy field (fixture carve-out, Rule 0015, or
user-confirmed Rule 0019 merge) must honor this status policy on write (a non-empty
legacy value is skipped, not emitted). `VERSION-ALL`
(Rule 0030.5) FAILs static emission of a `removed` member; an `obsolete` tag is written with the deduped warning and is not flagged
as absent.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `XSD-REMOVED`, which **lists** every `atp.Status="obsolete"` and
`atp.Status="removed"` group element of the target release for the 9b status review,
each with the release version and required behavior in the message; it does not FAIL
an unmodeled `removed` member. `VERSION-ALL` enforces non-emission of `removed`
members and of members absent from any release's active/obsolete group. Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_xsd_removed.py` and
`.agents/skills/sync-autosar-class/tests/test_audit_class_version_override.py`.

---

## Rule 0045 — Class-sync diff scope and strict writer-resync audit gate *(added 2026-12-26, after the mechanical writer-resync review)*

Two review failures passed `audit_class.py` and shipped in per-class commits:

1. **File-wide checklist rewrites.** A mechanical citation fixer removed the bare
   `(R23-11)` suffix from every `# Spec:` line in a shared model file, silently
   editing `AssemblySwConnector`, `DelegationSwConnector`,
   `CompositionSwComponentType`, `BlueprintMapping`, `AutoCollectEnum`,
   `CollectableElement` and `Identifiable.py` neighbours inside the commits for
   other classes. The audit only loaded the target class, so the other blocks
   were invisible.
2. **`PASS` with real writer defects.** `VERSION-ALL` reported absent-tag
   emissions as `WARN` ("legacy backlog"), `audit_class.py` exited 0 on
   `PASS, N warning(s)`, and the batch driver committed docstring-only
   "resyncs" while `writeHwPin`/`writeHwElement`/`writeIdentifiable`/
   `writeCollection`/`writeModeDeclarationGroupPrototype` still emitted tags
   their release XSDs do not declare.

**Rules:**

- **One class edit = one class block.** In a shared model file, a class sync or
  writer resync changes only the target class's own AST span (docstring,
  checklist block, fields, methods). Another class's citation, checklist row or
  body line is never touched in the same pass; fix it in that class's own pass
  so history keeps one class per commit. Mechanical helpers must scope their
  regex/edit to the target class's block, never the file.
- **SCOPE validation.** `audit_class.py <ClassName>` emits `SCOPE`: it reads
  `git diff --no-color --unified=0 HEAD -- <target-model-file>` and maps every
  added/deleted line through the current/HEAD top-level class spans. Any change
  inside another class's span is a **FAIL** naming the classes and lines; no
  diff, a diff confined to the target class, or a single-class file passes. A
  non-git checkout is an `INFO` hand-off ("verify commit scope by hand (9b eye
  check)"). The check runs on uncommitted changes, so run it at 9a before
  committing.
- **Strict audit for writer resync and batch/autonomous commits.** Run
  `audit_class.py --strict <ClassName>` in the 9a battery for any writer resync
  or autonomous/batch class commit. `--strict` changes any `WARN` to a failure
  (exit 1), closing the gap where `PASS, N warning(s)` was accepted. A clean
  9a for these modes therefore requires zero `FAIL` **and** zero `WARN`; do not
  suppress a warning with a code comment or a note — fix the underlying check
  (for `VERSION-ALL` absent tags: add the release-specific writer override per
  Rule 0030; for `SPAN`/`SPECLINE`: fix the target class header; for
  `XSD-REMOVED`: implement/review Rule 0044 behavior).

**Mechanical.** `SCOPE` check and `--strict` flag in
`.agents/skills/sync-autosar-class/audit_class.py`; regression tests:
`.agents/skills/sync-autosar-class/tests/test_audit_class_scope.py` and the `VERSION-ALL` tests in
`.agents/skills/sync-autosar-class/tests/test_audit_class_version_override.py`.

---

## Rule 0046 — Element-level `write<Cls>` owns its class-named `ET.SubElement` *(added after the hoisted-element sweep, 2026-12-29)*

Rule 0034's whole-object family says `write<Name>(element, obj)` "creates its own
child tag", and Rule 0038 reserves content-level helpers for multi-tag classes.
Between those two rules a third shape slipped in: a concrete `write<Cls>` whose
caller creates the class's canonical tag and passes that freshly created element
as `element`, while the `write<Cls>` body fills `element` directly. Both sides
work and the round-trip stays lossless, so no pairing or member-coverage check
catches it — but the writer method does not own its element, contrary to the
element-level convention (§1.2 and §3.1 of `parser_writer_conventions.md`).

The defect is the caller/callee pair, not the bare absence of `ET.SubElement`:

```python
# defect — caller hoists the class tag
blueprint_map_tag = ET.SubElement(blueprint_maps_tag, "PORT-INTERFACE-BLUEPRINT-MAPPING")
self.writePortInterfaceBlueprintMapping(blueprint_map_tag, blueprint_map)

# fix — caller passes the parent; write<Cls> creates its own child
self.writePortInterfaceBlueprintMapping(blueprint_maps_tag, blueprint_map)

def writePortInterfaceBlueprintMapping(self, element: ET.Element, blueprint_map: PortInterfaceBlueprintMapping):
    child_element = ET.SubElement(element, "PORT-INTERFACE-BLUEPRINT-MAPPING")
    self.writeAtpBlueprintMapping(child_element, blueprint_map)
    ...
```

The mirror defect is **double creation**: both caller and callee emit the same
class tag, producing nested duplicates (`<TAG><TAG>…</TAG></TAG>`).

- A `write<Cls>` used on more than one caller-chosen tag, or called on an
  already-created element from a subclass/base helper, is a **content-level
  helper** (Rule 0038) and stays content-level: name it `write<Cls>Content`, or
  use a keyed `set<Cls>(element, key, value)` when the tag varies. Examples:
  `writeTbody` (`THEAD`/`TFOOT`/`TBODY`), `writeTDEventVfb` (also a base helper
  for `TD-EVENT-VFB-REFERENCE`), `writeTransportLayerRule` (`TCP-RULE`,
  `UDP-RULE`, `TRANSPORT-LAYER-RULE`).
- Primitive leaf emission stays in `setChildElementOptional*` helpers (Rule
  0013.2 / Rule 0033); this rule only governs class-named elements created by a
  caller immediately before `self.write<Cls>(...)`.

**Mechanical.** `python .agents/skills/sync-autosar-class/audit_class.py <ClassName>`
emits `ELEMENT-OWNER` (FAIL) with file:line on every hoisted or double-created
call site of `write<Cls>`; a clean class emits `ok`. The check derives the
canonical tag from `Cls` (`TDEventVfbReference` → `TD-EVENT-VFB-REFERENCE`,
`Ipv4Rule` → `IPV-4-RULE`) and stays silent for tag-polymorphic content-level
helpers. Regression tests: `.agents/skills/sync-autosar-class/tests/test_audit_class_element_owner.py`.
