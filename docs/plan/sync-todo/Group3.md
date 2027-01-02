# Sync todo: Group 3 — Constants, CompuMethod, DataDictionary, Documentation

Input: `Group 3 — Constants, CompuMethod, DataDictionary, Documentation` of `docs/examples/sync_class_groups.md` · Generated: 2026-08-30 · Queue order = row order
(resume = first class row still `[ ]`; all class rows `[x]` = sync finished — Rule 0017.3)
> **Rule — already-verified short-circuit (added 2026-09-04):** before running the 9-step
> sync for a row, check whether the class already carries `# Spec verified: <RELEASE>` or
> `# XSD verified: <xsd-file>` in its own class body (verify the marker in the source — a
> row in this todo is not proof). If it does **and** a quick deviation check finds nothing
> new (base vs the spec `Base` closure, member types vs its table, verbatim docstrings,
> reader/writer coverage, checklist shape per Rules 0002/0012), **skip the 9 steps**: mark
> the row `- [x] <Class> — already verified (<marker>, <file>)` and move on. If the check
> finds a new deviation, do **not** mark it verified — keep the row queued, run the steps
> for the deviation only, and record it in Step 8 (Rule 0012.3: an existing marker is not
> proof).

## Queue (dependency-first)

> **Moved:** `StructuredReq`, `TraceableText` — wrong-heritage uuid-move blockers — moved into `Group1.md` ahead of the `Identifiable` row
> (dependency-first: the uuid move cannot run until they derive from `Identifiable`).

> **Restructured 2026-09-03** (dependency audit of all pending rows against R23-11 tables + stamp status — full class-body `Spec verified`/`XSD verified` scan):
> - **Added 12 missing dependency rows** (all verified unstamped/unverified, full class-body scan): `Paginateable` (9.75, parent mixin of the 5 GST doc classes),
>   `MultilanguageLongName` (4.6, GeneralAnnotation.label), `Graphic` (9.20, LGraphic.graphic), `LParagraph` (9.92, MultiLanguageParagraph.l1),
>   `TopicContent` (**Table E.81** — appendix letter-numbered table missed by numeric-regex tooling, same as Group2 D.17/D.4; MsrQueryP1.msrQueryResultP1),
>   `CompuConst` (5.71), `Compu` (5.62, CompuMethod.compuInternalToPhys/compuPhysToInternal), `CompuMethod` (5.61, SwAxisIndividual.compuMethod),
>   `DataConstr` (5.82, SwAxisIndividual.dataConstr), `SwRecordLayout` (5.97, SwRecordLayoutGroup.swRecordLayout),
>   `SwRecordLayoutGroupContent` (5.100, SwRecordLayoutGroup.swRecordLayoutGroupContentType), `CompuScale` (5.64, CompuScales.compuScale —
>   replaces the stale "(auto-queued, exists)" note on the CompuScales row; no dedicated row existed).
>   Already stamped (no row needed): ValueSpecification, AbstractRuleBasedValueSpecification, InternalConstrs, PhysConstrs, ValueList, SwValues, Unit,
>   SingleLanguageUnitNames, SwCalprmAxis, SwCalprmAxisTypeProps, SwAxisGeneric, SwVariableRefProxy, SwCalprmRefProxy, MultiLanguageOverviewParagraph,
>   SwBaseType, DocumentationBlock, Caption, MultiLanguageVerbatim, MsrQueryProps, Chapter, Topic1, LanguageSpecific.
> - **Corrections**: `DocumentViewSelectable` moved ahead of its five dependents (was after them); `CompositeValueSpecification` (5.110) moved ahead of
>   `RecordValueSpecification` (5.112)/`ArrayValueSpecification` (5.111) (parent-first); `DataConstr` ordered after `DataConstrRule` (aggr `dataConstrRule`);
>   `SwRecordLayoutGroup` (5.99) moved after `SwRecordLayoutV` (5.98) + `SwRecordLayout` + `SwRecordLayoutGroupContent` (all its member types);
>   Compu family ordered CompuContent → CompuConst → Compu → CompuMethod / CompuScale → CompuScales.
> - **New 16.4 entry**: `SwGenericAxisParamType` (NOT in src; ref target of SwRecordLayoutGroup/V.swGenericAxisParamType).
> - Cross-group deps: `ApplicationPrimitiveDataType` (SwAxisIndividual.inputVariableType / SwAxisGrouped.sharedAxisType) queued in Group2.
>
> **Dependency audit 2026-09-11 (LParagraph closure)** (re-run during the `LParagraph` Step 1 — the 2026-09-03
> restructure and the 2026-09-11 `Graphic` audit both missed this one):
> - `LParagraph` (9.92) has **no own attributes**; its content lives in `Base` = `ARObject , LanguageSpecific ,
>   MixedContentForParagraph`, and `MixedContentForParagraph` (Table 9.2, abstract, 13 attrs) is **NOT in src**.
> - **Added 21 dependency rows** before `LParagraph` (Rule 16.5 dependency-first), all verified NOT-in-src by AST scan:
>   `SingleLanguageLongName` (4.7), `SingleLanguageReferrable` (4.12), `Url` (XSD-only, complexType URL line 128502 —
>   16.4 decision **Derive-from-XSD**), `Br` (9.33), `Std` (9.37), `Xdoc` (9.40), `Xfile` (9.41), `XrefTarget` (9.43),
>   the 10 `Xref` enums (9.46–9.55), `Xref` (9.42), `MixedContentForParagraph` (9.2), `SlParagraph` (**Table E.71**,
>   appendix letter-numbered table — same class of miss as E.81 / Group2 D.17/D.4).
> - Already stamped, no row needed: `EmphasisText` (9.34), `IndexEntry` (9.36), `Superscript` (9.38), `Tt` (9.39),
>   `Traceable` (9.29), `Referrable` (D.54), `MixedContentForLongName` (4.9), `LanguageSpecific`.
> - Primitives not queued (leaf types, same treatment as `String`/`NameToken` in the `Graphic` row): `DateTime`,
>   `String`, `NameToken`.
> - Cycle note: `MixedContentForParagraph.ft` → `SlParagraph` → base `MixedContentForParagraph`; sync order
>   (MixedContentForParagraph first, then SlParagraph) resolves the ref direction.
>
> **Dependency audit 2026-09-11** (re-run for the `Graphic` row during its Step 1 — the 2026-09-03 restructure missed this one):
> - **Added 1 missing dependency row**: `GraphicNotationEnum` (Table 9.22, p.305) — NOT in src; member type of `Graphic.notation`.
>   Queued immediately **before** `Graphic` (Rule 16.5 dependency-first: a dependent must never precede its member type, or Step 3 would fabricate the type — Rule 0001.10).
> - `Graphic` dependency closure otherwise clear: Base `ARObject` + `EngineeringObject` both `# Spec verified: R23-11`, `GraphicFitEnum` `# Spec verified: R23-11`, `String`/`NameToken` are primitives.
> - `Graphic.notation` is the only consumer of `GraphicNotationEnum` (spec `Aggregated by` = `Graphic.notation`), so no other row shifts.

> **Dependency audit 2026-09-12** (run at the start of the `Url` row — the 2026-09-11 LParagraph closure audit queued `Url` but missed this one):
> - **Added 1 missing dependency row**: `MimeTypeString` (**Table 4.55**, `Primitive`, p.111) — NOT in src, and not previously queued anywhere.
>   Member type of `Url.mimeType` → queued immediately **before** `Url` (Rule 0016.5 dependency-first; a dependent must never precede its member type — Rule 0001.10).
> - Before this row, `Url.mimeType` had no implementable PDF type: `MimeTypeString` is a spec `Primitive` (implement as an `ARLiteral` subclass), unlike the class's value type `UriString`, which is stamped.
> - `Url.mimeType` is the only consumer of `MimeTypeString` (XSD `attributeGroup URL`, `aggregated by` `Url.mimeType`), so no other row shifts.

> **Dependency audit 2026-09-14 (`Table` closure)** (run at the start of the `Table` row — every earlier
> restructure/audit missed this cluster; Phase 0 had queued only `Table` itself):
> - `Table` (9.63) has **10 attributes** whose types form the whole **OASIS exchange-table cluster**
>   (`M2::MSR::Documentation::BlockElements::OasisExchangeTable`), **none of them in src** and **none
>   queued anywhere** (AST scan: no `class Table|Tgroup|Tbody|Row|Entry|Colspec|FrameEnum|AlignEnum|ValignEnum|TableSeparatorString`).
> - **Added 10 dependency rows** before `Table` (Rule 0016.5 dependency-first): `FrameEnum` (9.65),
>   `AlignEnum` (9.67), `ValignEnum` (9.69), `OrientEnum` (**XSD-only** — `AUTOSAR_00052.xsd:140997`;
>   no R23-11 § no R4.3.1 table), `TableSeparatorString` (**Table 9.72**, `Primitive`), `Colspec`
>   (**Table E.21** — appendix letter-numbered table, same class of miss as E.71/E.81), `Entry` (9.71),
>   `Row` (9.70), `Tbody` (9.68), `Tgroup` (9.66).
> - **Moved** `DocumentViewSelectable` (Table 9.77) ahead of `Table` + `Row` (it is a `Base` of both;
>   it was queued *after* `Table`, a dependency-order violation).
> - Already stamped, no row needed: `FloatEnum` (9.64), `PgwideEnum` (9.93); `Paginateable` ✓,
>   `Caption` ✓, `DocumentationBlock` ✓. `MlFigure.frame` (Table 9.24) is the other `FrameEnum` consumer.
> - `Table` is now blocked only on the 10 new rows above it.

> **Dependency audit 2026-09-16 (`Area` closure)** (run at the start of the `Area` row — the 2026-09-11
> missing-class audit queued `Area` but missed its two enum member types):
> - **Added 2 missing dependency rows**: `AreaEnumNohref` (Table 9.18, p.301) and `AreaEnumShape`
>   (Table 9.19, p.302) — both NOT in src (grep of src/ and tests/); member types of `Area.nohref` /
>   `Area.shape` → queued immediately **before** `Area` (Rule 0016.5 dependency-first; a dependent must
>   never precede its member type, or Step 3 would fabricate the type — Rule 0001.10).
> - Same class of miss as the 2026-09-11 `GraphicNotationEnum` audit (Graphic's member-type enum).
> - XSD cross-check: `AREA-ENUM-NOHREF--SIMPLE` (line 131467; literal NOHREF, index 0) and
>   `AREA-ENUM-SHAPE--SIMPLE` (line 131484; CIRCLE/DEFAULT/POLY/RECT, indices 0-3); `NOHREF`/`SHAPE`
>   are XML attributes on the AREA attributeGroup (lines 5873/5978).
> - `Area` itself (Table 9.17, p.301): 22 attrs (all 0..1 xml.attribute=true; String except the two
>   enums), Base `ARObject`, Package M2::MSR::Documentation::BlockElements::Figure → `Figure.py`.
> - Dependency closure of the enums otherwise clear (AREnum → ARObject base); primitives not queued.

- [ ] `ChapterEnumBreak` (dependency · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.61 · enum member type of `Paginateable.chapterBreak`) — verified R23-11 (commit 20e6ee88) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 20e6ee88) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 20e6ee88): Deviations  [none: values match XSD, literals match spec, consumed by Spec-verified Paginateable]; Verify (9a) + confirm (9b)  [marker # Spec verified: R23-11 written; commit 20e6ee88]
- [ ] `KeepWithPreviousEnum` (dependency · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.76 · enum member type of `Paginateable.keepWithPrevious`) — verified R23-11 (commit d447cf2a) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit d447cf2a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d447cf2a): Deviations  [none: pre-existing wrong values keep/noKeep corrected to XSD KEEP/NO-KEEP; class now matches spec]; Verify (9a) + confirm (9b)  [marker # Spec verified: R23-11 written; commit d447cf2a]
- [ ] `Paginateable` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.75 (mixin) · parent of `MultiLanguageParagraph`, `MlFigure`, `MsrQueryChapter`, `MsrQueryTopic1`, `MsrQueryP1` below · attrs BREAK/KEEP-WITH-PREVIOUS) — verified R23-11 (model+docstrings/checklist/parser/writer 20e6ee88, LIST aggregator coverage a06638fb) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 20e6ee88, a06638fb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 20e6ee88): Deviations  [none outstanding: spec attr `break` is a Python keyword → field `chapterBreak`, accessors keep the spec name `getBreak`/`setBreak` (precedented like DefItem.def→def_doc)]; Verify (9a) + confirm (9b)  [marker `# Spec verified: R23-11` had been committed early in 20e6ee88; full 9b checklist re-run and confirmed in this pass; ARList aggregator coverage fixed + committed a06638fb]
- [ ] `MultilanguageLongName` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 4.6 · member type of `GeneralAnnotation.label` below) — verified R23-11 (commit 87855dea) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 87855dea) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 87855dea): Deviations  [none: class already conformed to Table 4.6; only docstrings/checklist/tests were missing — now added]; Verify (9a) + confirm (9b)  [marker # Spec verified: R23-11 written; commit 87855dea]
- [ ] `GraphicFitEnum` (dependency · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.21 · enum member type of `Graphic.editfit`/`fit`) — verified R23-11 (commit 5b543a21) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 5b543a21) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5b543a21): Deviations  [none: all 13 literal values + indices 0-12 match XSD GRAPHIC-FIT-ENUM--SIMPLE; class now matches spec]; Verify (9a) + confirm (9b)  [marker # Spec verified: R23-11 written; commit 5b543a21]
- [ ] `GraphicNotationEnum` (dependency · **added 2026-09-11 Graphic dependency audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.22, p.305 · enum member type of `Graphic.notation` below · **was NOT in src — created** · 8 XSD literals BMP/EPS/GIF/JPG/PDF/PNG/SVG/TIFF, indices 0-7 · queued dependency-first per Rule 16.5) — verified R23-11 (commit f25e765d) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit f25e765d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f25e765d): Deviations  [none: all 8 literal values + indices 0-7 match XSD GRAPHIC-NOTATION-ENUM--SIMPLE; class now matches spec]; Verify (9a) + confirm (9b)  [marker # Spec verified: R23-11 written; commit f25e765d]
- [ ] `Graphic` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.20 · member type of `LGraphic.graphic` below · **15 spec attrs (all 0..1, all xml.attribute=true); src had only 6 — all 9 missing ones added** · Base `ARObject`+`EngineeringObject` both stamped ✓ · `GraphicFitEnum` ✓ · `GraphicNotationEnum` ✓) — verified R23-11 (commit 06b46f32) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 06b46f32) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 06b46f32): Deviations  [none: all 15 spec attrs modeled with PDF types (10 String, 1 NameToken, 3 GraphicFitEnum, 1 GraphicNotationEnum), names verbatim, all with reader+writer coverage]; Verify (9a) + confirm (9b)  [marker # Spec verified: R23-11 written; commit 06b46f32]
- [ ] `SingleLanguageLongName` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 4.7 · **NOT in src** · Package M2::MSR::Documentation::TextModel::SingleLanguageData · Base `ARObject , MixedContentForLongName` (MixedContentForLongName stamped ✓) · needed by `SingleLanguageReferrable.longName1` and `Xref.label1`) — verified R23-11 (commit 8aaa2657) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 8aaa2657) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8aaa2657): Deviations  [none: Table 4.7 has **no own Attribute rows** (`-`) — all content inherited from stamped `MixedContentForLongName` (Table 4.9: e/ie/sub/sup/tt); the `<<atpMixedString>>` text content is modeled as `value: Optional[String]` per the established family convention (EmphasisText Table 9.34 / IndexEntry Table 9.36) — not a fabricated attribute; no flattened/relocated members; read+write coverage for every member via `readSingleLanguageLongName`/`setSingleLanguageLongName`; no missing referenced classes (Superscript/EmphasisText/IndexEntry/Tt all stamped); consumers `SingleLanguageReferrable` + `Xref` not yet in src (queued later) — class owns & directly tests its reusable helper]; Verify (9a) + confirm (9b)  [marker `# Spec verified: R23-11` written; commit 8aaa2657]
  - note (2026-09-27, atpMixedString unification — user-directed; supersedes the `value`-field clauses in the Step 1/3/8 lines above, kept as history): MixedContentForLongName re-parented `(ARObject, ABC)` → `(ARObject, AtpMixedString, ABC)` per Rule 0021 (XSD group MIXED-CONTENT-FOR-LONG-NAME appinfo stereotypes "atpMixedString,atpObject", AUTOSAR_00052.xsd L81287+) and this class's concrete `value` member + getValue/setValue REMOVED — the mixed text now rides the inherited mixin (`mixedString`), zero own members (SlOverviewParagraph/LVerbatim shape); serialization text path switched to readMixedStringText/writeMixedStringText (read/writeMixedContentForLongName for E/IE/SUP/SUB/TT unchanged); consumers updated: Std/Xdoc longName1 + Xref.label1 + XrefTarget LONG-NAME-1 tests; battery: touched areas 3734/3734, full suite 12,424 collected ALL TESTS PASSED, lint + black-check clean; 9b re-confirmation of the unified shape pending (stamps retained, changes recorded)
- [ ] `SingleLanguageReferrable` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 4.12 (abstract) · **NOT in src** · Package M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable · Base `ARObject , Referrable` (Referrable stamped ✓) · attr `longName1` SingleLanguageLongName 0..1 aggr · base of `Std`, `Xdoc`, `Xfile`, `XrefTarget`) — verified R23-11 (commit a5910c1b) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit a5910c1b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a5910c1b): Deviations  [none: single spec attr `longName1` (0..1 aggr) modeled with the PDF type `Optional[SingleLanguageLongName]` (that class exists in src and is `# Spec verified: R23-11` from the previous session) and accessors `getLongName1`/`setLongName1` — name verbatim from the Attribute column (no Kind suffix; not a ref/iref/tref); child Base = ARObject+MixedContentForLongName is **not** Referrable → set/get, no `createXxx`/`addXxx` (Rule 0001.6); abstract handled with ABC + TypeError guard like MultilanguageReferrable; `readSingleLanguageReferrable`/`writeSingleLanguageReferrable` own the LONG-NAME-1 group (Rule 0001.7 abstract XML-bearing base) and reuse the previous session's `getSingleLanguageLongName`/`setSingleLanguageLongName`; no flattened/relocated members; no missing referenced classes (Referrable + SingleLanguageLongName both stamped)]; Verify (9a) + confirm (9b)  [9a: 4437 tests + 3 integration round-trips pass; flake8/ruff/black-check clean (ruff I001 + black reflow applied to the widened import); checklist == methods; 9b: 14-item pre-stamp checklist user-confirmed; marker `# Spec verified: R23-11` written; commit a5910c1b]
- [ ] `MimeTypeString` (dependency · **added 2026-09-12 Url closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · **Table 4.55** (`Primitive`, p.111) · **NOT in src** · **NOT queued anywhere before this audit** — missed by all earlier closure passes · Package `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes` → `PrimitiveTypes.py` (same file as `UriString`) · missing **primitive** → implement as an `ARLiteral` subclass (Rule 0001.10) · member type of `Url.mimeType` below → queued immediately before `Url` (dependency-first, Rule 0016.5)) — verified R23-11 (commit 01cc23df) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 01cc23df) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 01cc23df): Deviations  [none: spec table is a `Primitive` (not `Class`/`Enumeration`) → modeled as an `ARLiteral` subclass with no own fields (Rule 0001.10 primitive path); no attributes to type; reader/writer N/A (attribute-only usage — the URL attribute belongs to the `Url` row); no missing referenced classes (Base `ARLiteral`/`ARType` in src); no fabricated/naming/type rows. Note the dependency itself was the deviation being fixed: `MimeTypeString` had been missing from src and from every queue since the 2026-09-11 audits — now queued before `Url` (Rule 0016.5)]; Verify (9a) + confirm (9b)  [9a: 8800 models/parser/writer tests + 3 integration round-trips pass; flake8/ruff/black-check clean; checklist == methods; 9b: 12-item pre-stamp checklist user-confirmed; marker `# Spec verified: R23-11` written; commit 01cc23df]
- [ ] `Url` (dependency · **added 2026-09-11 LParagraph closure audit** · **R26-11 markdown/PDF — spec table discovered 2026-12-17** (earlier sync predated the R26-11 corpus and had treated it as XSD-only) · AUTOSAR_FO_TPS_GenericStructureTemplate **Table 9.38, p.339** · Base `ARObject` · members `mimeType` MimeTypeString 0..1 attr (`xml.attribute=true`) / `value` UriString Mult 1 (`xml.roleElement=false` …) · member type of `Std.url` / `Xdoc.url` / `Xfile.url` (0..1 aggr) · deps: `mimeType` MimeTypeString queued immediately above / value type `UriString` stamped ✓) — already verified (# Spec verified: R26-11, `src/armodel/models/M2/MSR/Documentation/BlockElements/__init__.py`; sync commit 2c9ac2f8d) — **versions drift re-sync queued per issue #1202** (prior R26-11 sync (commit 2c9ac2f8d) kept as audit trail; previous stamp `# Spec verified: R26-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2c9ac2f8d): Deviations  [none: XSD complexType and attributeGroup fully modeled; no PDF/markdown table]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, and black-check pass; full unit suite 8865 passed; integration blocked by existing GBK decoding error; 9b: user-confirmed XSD compliance; marker written]
  - note (2026-12-17, spec-table drift re-sync — supersedes the original XSD-only `# XSD verified: AUTOSAR_00052.xsd` record, original sync commit 4b96ab8d): the R26-11 corpus (`autosar/R26-11/markdown/AUTOSAR_FO_TPS_GenericStructureTemplate.md:8876-8885`, PDF p.339 via `pdf_page.py`) carries **Table 9.38: Url** — the class is not XSD-only; the 2026-09 sync predated that corpus. Re-synced from the standard document: citation `# Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.38, p.339`, marker `# Spec verified: R26-11`, all 5 rows `release R26-11`. Drift fixed: `value` docstring was the paraphrase "The URL value represented by this object." → spec Note verbatim "This is the url itself" + Tags tail (`xml.roleElement=false xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false`); `mimeType` gained its `Tags: xml.attribute=true` tail (Rule 0012.2.5.3, at every level). Base `ARObject` and member types/order unchanged; reader/writer unchanged (text value + MIME-TYPE attr + inherited S/T). Audit `LOCATION` false positive fixed in `audit_class.py`: the R23-11 Table 9.38 (a different class, `Tt`/`Superscript`, Package `InlineTextElements`) was being cross-corpus-matched against R26-11's Url table; cross-corpus Package fallback now applies only when the corpus is unknown, so a known corpus with no Package row stays INFO (Rule 0007). R26-11's own schema sets `mmt.packagePath="MSR::Documentation::BlockElements"`, matching the current module. 9a: 12 Url tests + 299 BlockElements + 27,012 full unit pass, audit PASS, lint/ty/black clean, skill-doc test 46/46; integration 49 pass / 1 pre-existing `test_roundtrip_all_files` failure. 9b user-confirmed 2026-12-17; marker written.
- [ ] `Br` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.33 · **NOT in src** · Package M2::MSR::Documentation::TextModel::InlineTextElements · Base `ARObject` · no own attributes · member type of `MixedContentForParagraph.br`) — verified R23-11 (Rule 0013.2 correction; commit c2a85e6f) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit c2a85e6f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c2a85e6f): Deviations  [initial readBr/writeBr names corrected to concrete-element getBr/setBr per Rule 0013.2; no remaining deviation]; Verify (9a) + confirm (9b)  [9a: 8869 unit tests, lint, Black check, and focused Rule 0013.2 checks pass; 9b: user-confirmed matched concrete helper names getBr/setBr; marker already present]
- [ ] `Std` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.37 · **created** · Package M2::MSR::Documentation::TextModel::InlineTextElements · Base `ARObject , Referrable , SingleLanguageReferrable` · attrs date(DateTime)/position(String)/state(String)/subtitle(String)/url(Url) all 0..1 · member type of `MixedContentForParagraph.std`) — re-verified R23-11 (commit 701ec32dc, confirmed 2026-10-18; superseded c53a2408) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 701ec32dc, c53a2408) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 701ec32dc): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: focused tests, full unit suite, lint, Black check, and diff check pass; 9b: user-confirmed matched base, members, docstrings, reader/writer coverage, and no deviations; marker written]
   - note (defect fix, 2026-10-18): the Step-6 entry above claimed getStd/setStd covered "five attributes" — they covered them as XML ATTRIBUTES, which no release ever used. Table 9.37 lists date/position/state/subtitle with Kind=attr, but their Notes carry `xml.sequenceOffset` and NOT `xml.attribute=true`, so they serialize as child ELEMENTS; `url` is Kind=aggr → URL element. Verified against every R4 revision: 4.0.3 (earliest with these fields), 4.1.3, 4.2.2, 4.3.1, 4.4.0 and R23-11 all declare SUBTITLE(30)/STATE(40)/DATE(50)/URL(60)/POSITION(70) as child elements with zero attribute declarations for those names, and the exhaustive inventory of all 101 XML attribute names spanning all 22 R4 revisions contains none of them; R3.2.3 predates the fields entirely (its STD/Xdoc declare nothing but IDENTIFIABLE). Effect: a valid `<STD>` load silently dropped subtitle/state/date/position and a save was schema-invalid (only URL was right). Fixed element-only on both sides, emitted in sequence order; reading kept deliberately strict with no attribute fallback, since the attribute form never existed in any release. Reachable only through `readMixedContentForParagraph`/`writeMixedContentForParagraph` (i.e. from every `<P>`) and no corpus fixture carries `<STD>`/`<XDOC>`, which is why it survived: reader and writer were wrong in the same way, and a value lost on parse is lost identically on re-parse. Coverage added at the helper level and on the paragraph path. Marker refreshed to `# Spec verified: R23-11 (2026-10-18, user 9b confirmation)`. Sync commit 701ec32dc. `Xfile` was already correct and is untouched. Post-fix schema verification: the library's emitted `<STD>` validates PASS against the official R23-11 `AR:STD` type, while the old attribute form FAILS with `attribute 'DATE' is not allowed` (likewise STATE/SUBTITLE/POSITION); a deliberately bogus child control also fails, confirming the check is not vacuous.
- [ ] `Xdoc` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.40 · **created** · Package M2::MSR::Documentation::TextModel::InlineTextElements · Base `ARObject , Referrable , SingleLanguageReferrable` · attrs date/number/position/publisher/state/url all 0..1 · member type of `MixedContentForParagraph.xdoc`) — re-verified R23-11 (commit 701ec32dc, confirmed 2026-10-18; superseded 294c8aae) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 701ec32dc, 294c8aae) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 701ec32dc): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8887 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched base, members, docstrings, reader/writer coverage, and no deviations; marker written]
   - note (defect fix, 2026-10-18): same defect as the `Std` row above — the Step-6 entry claimed getXdoc/setXdoc covered "six attributes", but five of them were written as XML ATTRIBUTES, which no release ever used. Table 9.40 lists date/number/position/publisher/state with Kind=attr whose Notes carry `xml.sequenceOffset` and NOT `xml.attribute=true` (so: child elements); `url` is Kind=aggr → URL element. Verified across every R4 revision: 4.0.3, 4.1.3, 4.2.2, 4.3.1, 4.4.0 and R23-11 declare NUMBER(30)/STATE(40)/DATE(50)/PUBLISHER(60)/URL(70)/POSITION(80) as child elements, with zero attribute declarations for those names in any of them, and the combined 101-name attribute inventory of all 22 R4 revisions contains none of the six; R3.2.3 predates the fields. Effect: a valid `<XDOC>` load silently dropped number/state/date/publisher/position and a save was schema-invalid. Fixed element-only on both sides in sequence order; reading deliberately strict, no attribute fallback. Same reachability and corpus blind spot as `Std` (paragraph path only, no `<XDOC>` fixture). Coverage added at the helper level and on the paragraph path. Marker refreshed to `# Spec verified: R23-11 (2026-10-18, user 9b confirmation)`. Sync commit 701ec32dc. Post-fix schema verification: the library's emitted `<XDOC>` validates PASS against the official R23-11 `AR:XDOC` type, while the old attribute form FAILS with `attribute 'DATE' is not allowed` (likewise NUMBER/STATE/POSITION/PUBLISHER); a deliberately bogus child control also fails, confirming the check is not vacuous.
- [ ] `Xfile` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.41 · **created** · Package M2::MSR::Documentation::TextModel::InlineTextElements · Base `ARObject , Referrable , SingleLanguageReferrable` · attrs tool/toolVersion/url all 0..1 · member type of `MixedContentForParagraph.xfile`) — verified R23-11 (commit 7038ce55) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 7038ce55) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7038ce55): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8893 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched base, members, XML order, docstrings, reader/writer coverage, and no deviations; marker written]
- [ ] `XrefTarget` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.43 · **created** · Package M2::MSR::Documentation::TextModel::InlineTextElements · Base `ARObject , Referrable , SingleLanguageReferrable` · no own attributes · member type of `MixedContentForParagraph.xrefTarget`) — verified R23-11 (commit 8c9df663) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 8c9df663) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8c9df663): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8898 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched base, no own attributes, inherited XML coverage, docstrings, and no deviations; marker written]
- [ ] `ResolutionPolicyEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.46 · **created** · Package M2::MSR::Documentation::TextModel::InlineAttributeEnums · AREnum; literals noSloppy/sloppy; member type of `Xref.resolutionPolicy`) — verified R23-11 (commit f0a74608) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit f0a74608) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f0a74608): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8899 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker written]
- [ ] `ShowContentEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.47 · **created** · Package M2::MSR::Documentation::TextModel::InlineAttributeEnums · AREnum; literals noShowContent/showContent; member type of `Xref.showContent`) — verified R23-11 (commit e89003bb) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit e89003bb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit e89003bb): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8900 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker written]
- [ ] `ShowResourceAliasNameEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.48 · **created** · Package M2::MSR::Documentation::TextModel::InlineAttributeEnums · AREnum; literals noShowAliasName/showAliasName; member type of `Xref.showResourceAliasName`) — verified R23-11 (commit 3a68e972) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 3a68e972) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 3a68e972): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8901 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker written]
  - [ ] `ShowResourceCategoryEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.49 · **created** · Package M2::MSR::Documentation::TextModel::InlineAttributeEnums · AREnum; literals noShowCategory/showCategory; member type of `Xref.showResourceCategory`) — verified R23-11 (commit d7cd8c58) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit d7cd8c58) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d7cd8c58): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8902 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker written]
 - [ ] `ShowResourceLongNameEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.50 · **created** · Package M2::MSR::Documentation::TextModel::InlineAttributeEnums · AREnum; literals noShowLongName/showLongName; member type of `Xref.showResourceLongName`) — verified R23-11 (commit 835b8aa1) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 835b8aa1) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 835b8aa1): Deviations  [none outstanding]; Verify (9a) + confirm (9b)  [9a: 8903 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker written]
- [ ] `ShowResourceNumberEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · Table 9.51 · **created** · AREnum · member type of `Xref.showResourceNumber`) — verified R23-11 (commit 6f562513) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 6f562513) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 6f562513): Deviations  [none: literals and indices match XSD SHOW-RESOURCE-NUMBER-ENUM--SIMPLE]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, Black check, and diff check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker written]
- [ ] `ShowResourcePageEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · Table 9.52 · **created** · AREnum · member type of `Xref.showResourcePage`) — verified R23-11 (commit 54f4f3e5) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 54f4f3e5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 54f4f3e5): Deviations  [none: literals and indices match XSD SHOW-RESOURCE-PAGE-ENUM--SIMPLE]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, and Black check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `ShowResourceShortNameEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · Table 9.53 · **created** · AREnum · member type of `Xref.showResourceShortName`) — verified R23-11 (commit e2e2c300) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit e2e2c300) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit e2e2c300): Deviations  [none: literals and indices match XSD SHOW-RESOURCE-SHORT-NAME-ENUM--SIMPLE]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, and Black check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `ShowResourceTypeEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · Table 9.54 · **created** · AREnum · member type of `Xref.showResourceType`) — verified R23-11 (commit 447709b7) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 447709b7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 447709b7): Deviations  [none: literals and indices match XSD SHOW-RESOURCE-TYPE-ENUM--SIMPLE]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, and Black check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `ShowSeeEnum` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · Table 9.55 · **created** · AREnum · member type of `Xref.showSee`) — verified R23-11 (commit 5d48c2a6) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 5d48c2a6) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5d48c2a6): Deviations  [none: literals and indices match XSD SHOW-SEE-ENUM--SIMPLE]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, and Black check pass; 9b: user-confirmed matched literals, enum values, docstrings, standalone N/A XML coverage, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `Xref` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.42 · **created** · Package M2::MSR::Documentation::TextModel::InlineTextElements · Base `ARObject` · 12 attrs: label1(SingleLanguageLongName aggr)/referrable(Referrable ref)/resolutionPolicy + showContent + showResourceAliasName/Category/LongName/Number/Page/ShortName/Type + showSee (enums, all 0..1) · member type of `MixedContentForParagraph.xref`) — verified R23-11 (commit db2b4fe0) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit db2b4fe0) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit db2b4fe0): Deviations  [initial Kind=ref naming omission (`referrable` → `referrableRef`) corrected across model/accessors/checklist/parser/writer/tests; no remaining deviation]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, Black check, and diff check pass; 9b: user-confirmed matched base, members, Kind=ref naming, docstrings, reader/writer coverage, member order, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `MixedContentForParagraph` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.2 (abstract, <<atpMixedString>>) · **created** · Package M2::MSR::Documentation::TextModel::InlineTextModel · Base `ARObject` · 13 attrs: br(Br)/e(EmphasisText ✓)/ft(SlParagraph)/ie(IndexEntry ✓)/std(Std)/sub(Superscript ✓)/sup(Superscript ✓)/trace(Traceable ref ✓)/tt(Tt ✓)/xdoc(Xdoc)/xfile(Xfile)/xref(Xref)/xrefTarget(XrefTarget) · parent of `LParagraph` and `SlParagraph`) — verified R23-11 (commit bf9114cb) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit bf9114cb) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit bf9114cb): Deviations  [none: all 13 PDF attrs modeled with PDF types; Kind=ref naming corrected to traceRef; abstract reusable XML helpers cover every member]; Verify (9a) + confirm (9b)  [9a: full unit suite (8943 passed) + flake8/ruff + black-check + set-based checklist==methods + lossless integration round-trip all green; 9b: user-confirmed element kind, most-derived base, no fabrication/type-drift, naming, set shape, reader+writer coverage (incl. added missing FT reader), member order, verbatim docstrings (incl. spec "refeernce" quirk), PEP 526 form, package location, no deviations; marker `# Spec verified: R23-11` written]
- [ ] `SlParagraph` (dependency · **added 2026-09-11 LParagraph closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · **Table E.71** (appendix letter-numbered table; class table has no own attributes) · **created** · Package M2::MSR::Documentation::TextModel::SingleLanguageData · Base `ARObject , MixedContentForParagraph` (cyclic with MixedContentForParagraph; resolved by syncing this class after the base) · `MixedContentForParagraph.ft` member type · XSD `SL-PARAGRAPH` defines mixed text, inherited paragraph content, and deprecated optional `L` attribute; marker deferred pending 9b) — verified R23-11 (commit b7748b3) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit b7748b3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b7748b3): Deviations  [none blocking: appendix Table E.71 has no own attributes; the deprecated `L` is handled via inherited LanguageSpecific (readSlParagraph reads/writes the L attribute, matching the spec Note "attribute l is there only for backwards compatibility"); recursive FT dispatch confirmed via readSlParagraph→readMixedContentForParagraph→SlParagraph recursion and the symmetric writer path; PDF page E.71 located at p.465 via direct PDF search (pdf_page.py does not index appendix tables, so the # Spec line was corrected manually); no remaining deviation]; Verify (9a) + confirm (9b)  [9a: lint + black-check + 27 unit tests (parser/writer/model) + lossless integration round-trip all green; 9b: user-confirmed element kind (no own attributes, content inherited), most-derived base (MixedContentForParagraph + LanguageSpecific for l/value, matching stamped LParagraph), no fabrication/type-drift, reader+writer coverage via shared readSlParagraph/writeSlParagraph helpers (tested), verbatim class Note from Table E.71, package location, and resolved Step 8 deviation (PDF E.71 located p.465 manually; deprecated L + recursive FT confirmed); marker `# Spec verified: R23-11` written]
- [ ] `LParagraph` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.92 (p.348) · member type of `MultiLanguageParagraph.l1` below · **no own spec attributes (`-` row); content comes from `Base` = ARObject , LanguageSpecific , MixedContentForParagraph** · unblocked once `MixedContentForParagraph` stamped) — verified R23-11 (commit 7fa4a01f) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 7fa4a01f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 7fa4a01f): Deviations  [PDF page 348 confirmed by direct PDF text search; base chain corrected to include MixedContentForParagraph (was LanguageSpecific-only); reader/writer DISPATCH extended beyond the model body (getLParagraphs/writeLParagraphs) so the inherited mixed content round-trips — writer guarded by isinstance to avoid regressing LOverviewParagraph/LLongName; no remaining deviation]; Verify (9a) + confirm (9b)  [9a: 8952 unit + 2 integration round-trip green, flake8/ruff/black clean, set-based checklist==methods OK (`{__init__}`); 9b: user-confirmed element kind (no own attributes), most-derived base (MixedContentForParagraph + LanguageSpecific), no fabrication/type-drift, reader+writer coverage via shared helpers (tested), verbatim class Note from Table 9.92, package location; marker `# Spec verified: R23-11` written]
- [ ] `FrameEnum` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.65 · Package M2::MSR::Documentation::BlockElements::OasisExchangeTable → `OasisExchangeTable.py` · AREnum; literals all/bottom/none/sides/top/topbot indices 0-5 · aggregated by `Table.frame` + `MlFigure.frame`) — already verified (# Spec verified: R23-11, OasisExchangeTable.py); only the checklist `release` column was added (Rule 0012.3 drift-pass fix) (commit 531991e0) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 531991e0) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 531991e0): Deviations  [none beyond the checklist-format fix]; Verify (9a) + confirm (9b)  [9a: 7 tests pass, flake8/ruff/black-check clean; 9b: already verified — marker confirmed in source]
- [ ] `AlignEnum` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.67 · **NOT in src — created** · Package OasisExchangeTable → `OasisExchangeTable.py` · AREnum; literals center/justify/left/right indices 0-3 · aggregated by `Colspec.align`, `Entry.align`, `Tgroup.align`) — verified R23-11 (commit fa74a474) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit fa74a474) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit fa74a474): Deviations  [none: literals + indices match XSD ALIGN-ENUM--SIMPLE; no own XML element]; Verify (9a) + confirm (9b)  [9a: 8963 unit + test_model_imports + ruff + black-check all green; 9b: user-confirmed matched literals/indices, docstrings verbatim, N/A XML coverage, package location, no deviations; marker # Spec verified: R23-11 written]
- [ ] `ValignEnum` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.69 · **NOT in src — created** · Package OasisExchangeTable → `OasisExchangeTable.py` · AREnum; literals bottom/middle/top indices 0-2 · aggregated by `Entry.valign`, `Row.valign`, `Tbody.valign`) — verified R23-11 (commit 52d3272b) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 52d3272b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 52d3272b): Deviations  [none: literals + indices match XSD VALIGN-ENUM--SIMPLE; no own XML element]; Verify (9a) + confirm (9b)  [9a: 8967 unit + test_model_imports + ruff + black-check all green; 9b: user-confirmed matched literals/indices, docstrings verbatim, N/A XML coverage, package location, no deviations; marker # Spec verified: R23-11 written]
- [ ] `OrientEnum` (dependency · **added 2026-09-14 Table closure audit** · **XSD-only** (no R23-11 § no R4.3.1 markdown/PDF table) · `AUTOSAR_00052.xsd` `simpleType name="ORIENT-ENUM--SIMPLE"` line 140997 · **NOT in src — created** · Package OasisExchangeTable → `OasisExchangeTable.py` · AREnum; literals land/port · member type of `Table.orient`) — **verified R26-11** (original XSD-only commit: 9223f504; R26-11 spec-table re-sync 2026-12-18: d307a1058) — **versions drift re-sync queued per issue #1202** (prior R26-11 sync (commit 9223f504, d307a1058) kept as audit trail; previous stamp `# Spec verified: R26-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9223f504): Deviations  [none: literals + indices match XSD ORIENT-ENUM--SIMPLE; no own XML element]; Verify (9a) + confirm (9b)  [9a: 8970 unit + test_model_imports + ruff + black-check all green; 9b: user-confirmed XSD-only status, matched literals/indices, docstrings verbatim, N/A XML coverage, package location, no deviations; marker # XSD verified: AUTOSAR_00052.xsd written]
  - note (2026-12-18, spec-table drift re-sync — supersedes the original XSD-only `# XSD verified: AUTOSAR_00052.xsd` record like the `Url` row): the R26-11 corpus (`autosar/R26-11/markdown/AUTOSAR_FO_TPS_GenericStructureTemplate.md:9312-9323`, PDF p.353 via `pdf_page.py`) carries **Table 9.65: OrientEnum** — same enum name/numbers collide with R23-11 Table 9.65 (FrameEnum), but cross-corpus citation resolution picks the right class. Re-synced from the standard document: citation `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.65, p.353`, marker `# Spec verified: R26-11`, single row `release R26-11`. Drift fixed: class docstring was the paraphrase "Indicate whether a table should be represented as landscape or portrait." → R26-11 Note verbatim "This enumerator specifies how the table shall be oriented."; two new tests pin the Note and both literal descriptions (with `atp.EnumerationLiteralIndex` tails). Wire values `LAND`(0)/`PORT`(1), index order, literal comments, base `AREnum`, and `Table.orient` consumer coverage already matched — unchanged. 9a: 31 OasisExchangeTable + 3 gate + 11,238 parser/writer + 50 integration + 27,260 passed/23 skipped full suite, audit PASS, lint/ty/black clean. 9b user-confirmed 2026-12-18; marker written.
- [ ] `TableSeparatorString` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.72 (`Primitive`) · **NOT in src — created** · Package OasisExchangeTable → `OasisExchangeTable.py` · **primitive** → `ARLiteral` subclass (Rule 0001.10); Tags `xml.xsd.customType=TABLE-SEPARATOR-STRING` `xml.xsd.pattern=[0-1]` `xml.xsd.type=string` · member type of every `colsep`/`rowsep` in the cluster) — verified R23-11 (commit 211031ea) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 211031ea) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 211031ea): Deviations  [none: spec table is a `Primitive` (not `Class`/`Enumeration`) → modeled as an `ARLiteral` subclass with no own fields (Rule 0001.10 primitive path); no attributes to type; reader/writer N/A (attribute-only usage — the COLSEP/ROWSEP attributes belong to the consuming Colspec/Row rows); no missing referenced classes (Base `ARLiteral`/`ARType` in src); no fabricated/naming/type rows]; Verify (9a) + confirm (9b)  [9a: 18 OasisExchangeTable tests (incl. TestTableSeparatorString ×2) + ruff + black-check + import-chain resolution all green; 9b: user-confirmed matched element kind (Primitive, no attrs), most-derived base (ARLiteral), no fabrication/type-drift, docstrings verbatim from Table 9.72 (incl. the "• 0 : no line is displayed • 1 : line is displayed" wording + Tags block), package location, and no deviations; marker `# Spec verified: R23-11` written; commit 211031ea]
- [ ] `NameTokens` (dependency · **discovered 2026-09-14 during `DocumentViewSelectable` Step 1 closure audit (gap missed by the 2026-09-14 Table closure audit)** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 4.56 (`Primitive`) · **NOT in src — created** · Package `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes` → `PrimitiveTypes.py` (same file as `NameToken`/`MimeTypeString`) · **primitive** → `ARLiteral` subclass (Rule 0001.10) · Tags `xml.xsd.customType=NMTOKENS-STRING` `xml.xsd.type=NMTOKENS` · member type of `DocumentViewSelectable.si` (Table 9.77, mult 1) · queued immediately before `DocumentViewSelectable` (Rule 0016.5)) — verified R23-11 (commit c8a3ff50) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit c8a3ff50) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c8a3ff50): Deviations  [none: spec table is a `Primitive` (not `Class`/`Enumeration`) → modeled as an `ARLiteral` subclass with no own fields (Rule 0001.10 primitive path); no attributes to type; reader/writer N/A (attribute-only usage — the SI attribute belongs to the consuming `DocumentViewSelectable` row); no missing referenced classes (Base `ARLiteral`/`ARType` in src); no fabricated/naming/type rows. Note the dependency itself was the deviation being fixed: `NameTokens`+`ViewTokens` were missing from src and from the Table 9.77 closure — now queued before `DocumentViewSelectable` (Rule 0016.5)]; Verify (9a) + confirm (9b)  [9a: 107 test_PrimitiveTypes tests (incl. TestNameTokens ×2) + ruff + black-check + `armodel.NameTokens` resolution all green; 9b: user-confirmed matched element kind (Primitive, no attrs), most-derived base (ARLiteral), no fabrication/type-drift, docstrings verbatim from Table 4.56, package location, no deviations, and the closure-gap fix (NameTokens/ViewTokens queued before DocumentViewSelectable); marker `# Spec verified: R23-11` written; commit c8a3ff50]
- [ ] `ViewTokens` (dependency · **discovered 2026-09-14 during `DocumentViewSelectable` Step 1 closure audit (gap missed by the 2026-09-14 Table closure audit)** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.78 (`Primitive`) · **NOT in src — created** · Package `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes` → `PrimitiveTypes.py` · **primitive** → `ARLiteral` subclass (Rule 0001.10) · Tags `xml.xsd.customType=VIEW-TOKENS` `xml.xsd.pattern=(-?[a-zA-Z_]+)(( )+-?[a-zA-Z_]+)*` `xml.xsd.type=string` · member type of `DocumentViewSelectable.view` (Table 9.77, 0..1) · queued immediately before `DocumentViewSelectable` (Rule 0016.5)) — verified R23-11 (commit 82c86af7) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 82c86af7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 82c86af7): Deviations  [none: Primitive modeled as ARLiteral; note/tags match Table 9.78; no own XML element]; Verify (9a) + confirm (9b)  [9a: 109 PrimitiveTypes tests, model-import test, lint, Black check, and diff check pass; 9b: user-confirmed Primitive kind, ARLiteral base, verbatim Note/Tags, N/A standalone XML coverage, package location, and no deviations; marker `# Spec verified: R23-11` written; commit 82c86af7]
- [ ] `DocumentViewSelectable` (tracker input · **moved 2026-09-14 Table closure audit ahead of `Table`/`Row`** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.77 · abstract `ARObject` mixin · **in src** (`PaginationAndView.py`) · needs 2 new attrs `si`(NameTokens 1)/`view`(ViewTokens 0..1) + reusable read/write helpers (Rule 0001.7) · **unblocked after `NameTokens` + `ViewTokens` synced** · Base of `Table`, `Row`, and `MultiLanguageParagraph`/`MlFigure`/`MsrQueryChapter`/`MsrQueryTopic1`/`MsrQueryP1`) — verified R23-11 (commit ba2c324b) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit ba2c324b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ba2c324b): Deviations  [none: both PDF attrs modeled with PDF types; abstract reusable XML helper covers every member; no fabrication or missing dependencies]; Verify (9a) + confirm (9b)  [9a: 18 model + 4 parser/writer focused tests, model imports, lint, Black check, and diff check pass; 9b: user-confirmed abstract ARObject base, member order/types, verbatim docs, SI/VIEW reader+writer coverage, package location, and no deviations; marker `# Spec verified: R23-11` written; commit ba2c324b]
- [ ] `Colspec` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · **Table E.20** (appendix letter-numbered table; the markdown `Table E.21: Colspec` title is a rendering mislabel — that block is actually the `Compiler` class; Colspec located via PDF text search p.433) · Package M2::MSR::Documentation::BlockElements::OasisExchangeTable → `OasisExchangeTable.py` · Base ARObject; attrs align(AlignEnum 0..1)/colname(String 0..1)/colnum(String 0..1)/colsep(TableSeparatorString 0..1)/colwidth(String 0..1)/rowsep(TableSeparatorString 0..1) all attr · member type of `Tgroup.colspec`) — already verified (# Spec verified: R23-11, OasisExchangeTable.py); citation corrected E.21/p.434 → E.20/p.433 (Rule 0012.3 drift fix); full model+parser+writer+tests green in prior session, changes committed this pass (commit 2bd0d075) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 2bd0d075) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2bd0d075): prior 9-step pass completed; per-step evidence retained in git history at commit 2bd0d075.
- [ ] `Entry` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.71 · **NOT in src — created** · Package OasisExchangeTable · Base `ARObject` · 12 attrs align(AlignEnum)/bgcolor(String 1)/colname/colsep(TableSeparatorString)/entryContents(DocumentationBlock 1 aggr)/morerows/nameend/namest/rotate/rowsep/spanname/valign(ValignEnum) · member type of `Row.entry`) — verified R23-11 (commit 9005f622) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 9005f622) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9005f622): Deviations  [none: all 12 PDF attrs modeled with PDF types (6 String, 2 TableSeparatorString, 1 AlignEnum, 1 ValignEnum, 1 DocumentationBlock aggr), names verbatim from the Attribute column, member order = markdown displayed order, reader+writer coverage for every member; XSD-only removed BGCOLOR element not modeled (Rule 0015)]; Verify (9a) + confirm (9b)  [9a: 8989 unit + 2 integration round-trips pass, flake8/ruff/black-check clean, `armodel.Entry` resolves, set-based checklist==methods (25 rows); 9b: 11-item pre-stamp checklist user-confirmed; marker `# Spec verified: R23-11` present; commit 9005f622]
 - [ ] `Row` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.70 · **NOT in src — created** · Package OasisExchangeTable · Base `ARObject , DocumentViewSelectable , Paginateable` · attrs entry(Entry 1..* aggr)/rowsep(TableSeparatorString)/valign(ValignEnum) · member type of `Tbody.row`) — verified R23-11 (commit b43b8601) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit b43b8601) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b43b8601): Deviations  [none: all three Table 9.70 members modeled with PDF types; inherited DocumentViewSelectable/Paginateable XML coverage reused; no fabrication or missing dependencies]; Verify (9a) + confirm (9b)  [9a: 8996 unit tests, focused Row tests, lint, and Black check pass; 9b: user-confirmed matched base, members, docstrings, reader/writer coverage, member order, package location, and no deviations; marker `# Spec verified: R23-11` written; commit b43b8601]
 - [ ] `Tbody` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.68 · **NOT in src — created** · Package OasisExchangeTable · Base `ARObject` · attrs row(Row 1..* aggr)/valign(ValignEnum) · member type of `Tgroup.tbody`/`tfoot`/`thead`) — verified R23-11 (commit 004d3f12) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 004d3f12) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 004d3f12): Deviations  [none: both Table 9.68 members modeled with PDF types; XSD sequence offset 20 preserved; no fabrication or missing dependencies]; Verify (9a) + confirm (9b)  [9a: 9001 unit tests, focused Tbody tests, lint, Black check, and diff check pass; 9b: user-confirmed matched base, members, docstrings, reader/writer coverage, member order, package location, and no deviations; marker `# Spec verified: R23-11` written; commit 004d3f12]
 - [ ] `Tgroup` (dependency · **added 2026-09-14 Table closure audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.66 · **NOT in src — created** · Package OasisExchangeTable · Base `ARObject` · attrs align(AlignEnum)/cols(Integer 1)/colsep(TableSeparatorString)/colspec(Colspec * aggr)/rowsep(TableSeparatorString)/tbody(Tbody 1)/tfoot(Tbody 0..1)/thead(Tbody 0..1) · member type of `Table.tgroup`) — verified R23-11 (commit 278d4674) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 278d4674) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 278d4674): Deviations  [none: all seven Table 9.66 members modeled with PDF types; XSD sequence offsets 20/40/50/60 preserved; no fabrication or missing dependencies]; Verify (9a) + confirm (9b)  [9a: 9006 unit tests, focused Tgroup tests, lint, Black check, and diff check pass; 9b: user-confirmed matched member/accessor order, base, members, docstrings, reader/writer coverage, XSD XML order, package location, and no deviations; marker `# Spec verified: R23-11` written; commit 278d4674]
- [ ] `Table` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.63 · member type of `TopicContent.table` + `TraceableTable.table` · **NOT in src — created** · Package OasisExchangeTable · Base `ARObject , DocumentViewSelectable , Paginateable` · 10 attrs colsep(TableSeparatorString)/float(FloatEnum ✓)/frame(FrameEnum)/helpEntry(String)/orient(OrientEnum)/pgwide(NameToken)/rowsep(TableSeparatorString)/tableCaption(Caption ✓ aggr)/tabstyle(NameToken)/tgroup(Tgroup 1..* aggr) · **unblocked once the 10 dependency rows above are synced**) — commit: e347fbbf — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit e347fbbf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit e347fbbf): Deviations; Verify (9a) + confirm (9b)  [9a: 9 focused Table tests (model 4/parser 2/writer 3), lint, Black check pass; 9b: user-confirmed matched member/accessor order, base, members, docstrings, reader/writer coverage, package location, resolved quoted Caption forward-reference, and no blocking deviations (float modeled 0..1 vs spec 1, uniform optional handling); marker `# Spec verified: R23-11` written; commit e347fbbf]
- [ ] `TraceableTable` (dependency · R26-11 `AUTOSAR_FO_TPS_GenericStructureTemplate.pdf` Table 9.31, p.334 — newest corpus carrying the Class table; the identical R26-11 StandardizationTemplate Table B.93, p.153 is an appendix reproduction · member type of `TopicContent.traceableTable`) — stamped R26-11 2026-12-19 (user 9b confirmation; original XSD stamp commit: fa79c73d; checklist drift re-sync 2026-12-17: 7c4d79a62; PDF re-sync stamp commit: 49befaecf) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit fa79c73d, 7c4d79a62, 49befaecf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit fa79c73d): Deviations  [tracker `## TraceableTable` section added: provenance change (XSD-only → R26-11 Table 9.31), PDF-Note differences vs the XSD documentation (class Note and `table` Note with `Tags: atp.Splitkey=table` tail), base-closure parallel branches, and the `0..1`/non-Referrable `get/setTable` shape — all resolved/provenance-only, no to-fix or legacy rows (the class is live in R26-11). No model-shape or reader/writer change]; Verify (9a) + confirm (9b) — 9a passed 2026-12-19 (25 model tests incl. 2 new full-Note/tail tests + Rule 0022 gate 3 passed + coverage snippet PASS + scoped post-9b marker check PASS; audit PASS with no warnings — CITATION/LOCATION-hand-off/SPEC-BASE/XSD-BASE/BLOCK/ROWS/SPECLINE/DOC/DOCTAIL/SPACING/TYPE-COMMENT/BASE/WRITE-ORDER/XSD-MEMBERS/XSD-REMOVED/VERSION/MEMBER/NAME clean; parser/writer folders 11277 passed / 3 confirmed clean-HEAD baseline failures in `test_writer_version_overrides.py` (GBK `read_text`); npm run lint incl. ty clean; black-check clean; integration round-trip 49 passed / 1 confirmed clean-HEAD baseline failure `test_roundtrip_all_files`); 9b user-confirmed 2026-12-19 (approve & finish: R26-11 defining Table 9.31, p.334 over the stale XSD-only provenance — the R26-11 corpus arrived after the original sync; full PDF class Note and `table` Note with `Tags: atp.Splitkey=table` tail replacing the XSD documentation; no model-shape or reader/writer change; no Rule 0019 legacy merge — class live in R26-11): `# Spec verified: R26-11` written (stamp commit: 49befaecf)
  - note (2026-12-17, checklist drift re-sync): `audit_class.py TraceableTable` FAIL — `ROWS`: the checklist carried `getTraceRefs`/`addTraceRef` rows with trailing prose after the release column (not strict 6-column), and once parsed those rows were "not a method" (inherited from `Traceable`, outside the class body). Removed both inherited rows (Rule 0024 / `HwPin` mixin precedent), kept a note line documenting that their reader/writer coverage lives in `readTraceableTable`/`setTraceableTable`. No model/docstring/reader-writer changes; XSD-BASE/XSD-MEMBERS/BASE/DOC/SPACING/STAMP all clean. 9a: audit PASS, 24 model + 3 gate + 11,224 parser/writer + 50 integration + 27,218 passed/23 skipped full suite, lint + black clean. 9b user-confirmed; single `# XSD verified: AUTOSAR_00052.xsd` marker retained.
  - Step 1 note: The original 2026-09-16 sync called this XSD-only — no PDF table found in the R23-11/R4.3.1 corpora — because the R26-11 corpus was added later (commit `a26783a17`). Re-verified 2026-12-19 with markdown + PDF: `autosar/R26-11/markdown/AUTOSAR_FO_TPS_GenericStructureTemplate.md` line 8711 carries `Table 9.31: TraceableTable` (body l.8713–8719) and `pdf_page.py` resolves p.334; the R26-11 StandardizationTemplate Table B.93, p.153 is byte-identical (appendix reproduction, not the defining table). Table header `Class`; no `Package` row (XSD comment L125344 ⇒ `MSR::Documentation::BlockElements::RequirementsTracing` → RequirementsTracing.py ✓, LOCATION INFO); Note (verbatim) "This meta-class represents a table which can be referenced in order to establish requirements tracing. It supports specific kinds of tracing such as requirements / constraints. The following approach applies: • shortName : represents the tag for tracing • longName : represents the headline • category : represents the kind of the tagged table" — replaces the XSD's shorter "ability to denote a traceable table item such as requirements etc.."; Base `ARObject , DocumentViewSelectable , Identifiable , MultilanguageReferrable , Paginateable , Referrable , Traceable` → most-derived direct base `Traceable` (schema parent group), with `Identifiable` and `Paginateable` as the parallel branches named in the row — `class TraceableTable(Traceable, Identifiable, Paginateable)` unchanged; single attribute `table` (Table, `0..1`, aggr) Note "This represents a table with a traceable table. Tags: atp.Splitkey=table" — replaces the XSD's longer "…This aggregation contains a variation point although it is not variant. See constr_2638." (Rule 0015: newer PDF table wins; that caveat is an XSD-appinfo artifact for an aggregation the model deliberately has no VP for). No model-shape change: `Optional[Table]` + `get/setTable` (non-Referrable child, Rule 0001.6) and XSD-order `TABLE` serialization already correct; `traceableTable` is live in R26-11, so no Rule 0019 legacy merge.
- [ ] `TopicContent` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · **AUTOSAR_FO_TPS_GenericStructureTemplate Table E.81 (appendix letter-numbered table missed by numeric-regex tooling, same as Group2 D.17/D.4 cases)** · member type of `MsrQueryP1.msrQueryResultP1` below · <<atpMixed>> · `traceableTable` TraceableTable remains pending 16.4) — verified R23-11 (commit 6d7e3257) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 6d7e3257) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 6d7e3257): Deviations  [none blocking: (1) `table` PDF Mult 0..1 vs XSD maxOccurs=* (atpVariation raise, previous value 1) → PDF authoritative per Rule 0015, modeled 0..1 Optional; (2) `blockLevelContent`/`traceableTable` PDF Mult 1 vs XSD choice minOccurs=0 → uniform-optional Optional modeling (same accepted handling as Table.float / TraceableTable.table); (3) `traceableTable` Referrable-derived child → createTraceableTable(short_name)+getTraceableTable shape is the Rule 0001.6 compliance, not a deviation; (4) atpMixed stereotype with XSD mixed="false" and no text content → no value field modeled (matches spec); (5) MsrQueryP1.msrQueryResultP1 → TopicContent wiring stays deferred to the MsrQueryP1 stub row (queued below); Step-3 referenced classes all stamped: Table ✓, TraceableTable ✓, DocumentationBlock ✓ — no missing classes, no naming/type rows]; Verify (9a) + confirm (9b)  [9a: 9,034 unit + integration round-trips pass; flake8/ruff/black-check clean; set-based checklist==methods exact match in order; 9b: user-confirmed element kind, base ARObject, no fabrication (3 fields ↔ 3 spec rows, PDF types), verbatim docstrings (byte-diffed incl. Tags/Stereotypes tails), Rule 0001.6 shape (set/get non-Referrable; create+get for Referrable-derived traceableTable), reader+writer coverage, member order vs markdown + XSD choice order, package location, no blocking deviations (PDF-authoritative table 0..1 vs XSD *; uniform-optional Mult-1 attrs; MsrQueryP1 wiring deferred to its stub row); marker `# Spec verified: R23-11` written]
- [ ] `MultiLanguageParagraph` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.4 · after `Paginateable` (parent) + `DocumentViewSelectable` (parent, moved above) + `LParagraph` (aggr `l1`)) — verified R23-11 (commit 77074563) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 77074563) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 77074563): Deviations  [none remaining: all four Step-1 src deviations were FIXED during this sync and per Rule 0014 no rows are kept — (1) base VariationPointCapable removed (spec Base wins, Rule 0001.2), (2) l1 retyped LLongName → LParagraph (spec type wins), (3) missing helpEntry added, (4) addL1 None-append fixed to no-op; accepted handling notes: XSD generated VARIATION-POINT element (atpVariation, Applicable for DocumentationBlock.p) not modeled per Rule 0015 PDF-Base-wins, consistent with the stamped Paginateable family (Table/Tgroup/SlParagraph model no VP); l1 pureMM minOccurs=1 vs XSD element minOccurs=0 → list defaults [] (uniform-optional family handling); Step-3 referenced classes all stamped: LParagraph ✓ Paginateable ✓ DocumentViewSelectable ✓]; Verify (9a) + confirm (9b)  [9a: 9,032 unit + integration round-trips pass; flake8/ruff/black-check clean (ruff I001 import order fixed in the new writer test); set-based checklist==methods exact match in order; 9b: user-confirmed base collapse to (Paginateable) with VariationPointCapable removal, l1 retype LLongName→LParagraph, added helpEntry with XSD HELP-ENTRY coverage, addL1 None no-op, verbatim docstrings incl. spec typo "partiucular", reader+writer mixin coverage (SI/VIEW/BREAK/KEEP/HELP-ENTRY) with single readARObject, member order, Rule 0015 VP arbitration, package location, no remaining deviations; marker `# Spec verified: R23-11` written]
> **Dependency audit 2026-09-16 (`Area` closure)** (run at the start of the `Area` row — the 2026-09-11
> missing-class audit queued `Area` but missed its two enum member types):
> - **Added 2 missing dependency rows**: `AreaEnumNohref` (Table 9.18, p.301) and `AreaEnumShape`
>   (Table 9.19, p.302) — both NOT in src (grep of src/ and tests/); member types of `Area.nohref` /
>   `Area.shape` → queued immediately **before** `Area` (Rule 0016.5 dependency-first; a dependent must
>   never precede its member type, or Step 3 would fabricate the type — Rule 0001.10).
> - Same class of miss as the 2026-09-11 `GraphicNotationEnum` audit (Graphic's member-type enum).
> - XSD cross-check: `AREA-ENUM-NOHREF--SIMPLE` (line 131467; literal NOHREF, index 0) and
>   `AREA-ENUM-SHAPE--SIMPLE` (line 131484; CIRCLE/DEFAULT/POLY/RECT, indices 0-3); `NOHREF`/`SHAPE`
>   are XML attributes on the AREA attributeGroup (lines 5873/5978).
> - `Area` itself (Table 9.17, p.301): 22 attrs (accesskey/alt/class/coords/href/nohref/onblur/onclick/
>   ondblclick/onfocus/onkeydown/onkeypress/onkeyup/onmousedown/onmousemove/onmouseout/onmouseover/
>   onmouseup/shape/style/tabindex/title, all 0..1 xml.attribute=true; String except the two enums),
>   Base `ARObject`, Package M2::MSR::Documentation::BlockElements::Figure → `Figure.py`.
> - Dependency closure of the enums otherwise clear (AREnum → ARObject base); primitives not queued.
>
- [ ] `AreaEnumNohref` (dependency · **added 2026-09-16 Area dependency audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.18, p.301 · **NOT in src — created** · Package M2::MSR::Documentation::BlockElements::Figure → `Figure.py` · AREnum; literal nohref (XSD NOHREF) index 0 · aggregated by `Area.nohref` · queued dependency-first per Rule 0016.5) — verified R23-11 (commit 1d6f8c0a) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 1d6f8c0a) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 1d6f8c0a): Deviations  [none: 1 spec literal nohref → NOHREF index 0 matches XSD AREA-ENUM-NOHREF--SIMPLE (line 131467); AREnum modeled per Rule 0001.10 enum path — no attributes, no fabricated members; reader/writer N/A (standalone enum, serialized as the NOHREF attribute on Area — coverage belongs to the Area row); docstrings byte-verbatim from Table 9.18; no missing referenced classes (AREnum → ARObject base, both in src)]; Verify (9a) + confirm (9b)  [9a GREEN: 9,036 unit + integration round-trips pass; flake8/ruff/black-check clean; checklist==methods exact; XSD cross-check NOHREF index 0; docstrings byte-verbatim; 9b: re-confirmed on main after PR #730 merge (full suite + 37 Figure tests + lint + black green), user-confirmed the 14-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `AreaEnumShape` (dependency · **added 2026-09-16 Area dependency audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.19, p.302 · **NOT in src — created** · Package M2::MSR::Documentation::BlockElements::Figure → `Figure.py` · AREnum; literals circle/default/poly/rect (XSD CIRCLE/DEFAULT/POLY/RECT) indices 0-3 · aggregated by `Area.shape` · queued dependency-first per Rule 0016.5) — verified R23-11 (commit 966320f6) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 966320f6) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 966320f6): Deviations  [none: 4 spec literals circle/default/poly/rect → XSD CIRCLE/DEFAULT/POLY/RECT indices 0-3 match AREA-ENUM-SHAPE--SIMPLE (line 131489); AREnum modeled per Rule 0001.10 enum path — no attributes, no fabricated members; reader/writer N/A (standalone enum, serialized as the SHAPE attribute on Area — coverage belongs to the Area row); docstrings byte-verbatim from Table 9.19; no missing referenced classes (AREnum → ARObject base, both in src)]; Verify (9a) + confirm (9b)  [9a GREEN: 8991 unit + full suite incl. integration round-trips pass; flake8/ruff/black-check clean; checklist==methods exact; XSD cross-check indices 0-3; docstrings byte-verbatim; 9b: user-confirmed the pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `Area` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.17, p.301 · member type of `Map.area` · **NOT in src — created** · 22 attrs (see 2026-09-16 audit note) · Base `ARObject` · deps `AreaEnumNohref` + `AreaEnumShape` queued immediately above) — verified R23-11 (commit c9f24649) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit c9f24649) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit c9f24649): Deviations  [none: all 22 PDF attrs modeled with PDF types (20 String, 1 AreaEnumNohref, 1 AreaEnumShape), names verbatim (class_ = Python keyword accommodation), reader+writer coverage for every member, no missing referenced classes (both enums stamped); Map.area aggregation wiring (unbounded 1..*) stays deferred to the Map row queued next; 9a caught ruff F401 (unused enum imports in writer) — fixed before 9b]; Verify (9a) + confirm (9b)  [9a GREEN: 9,060 tests + integration round-trips pass; flake8/ruff/black-check clean (black reflowed 1 file); set-based checklist==methods (45 rows = __init__ + 44 accessors); docstrings byte-verbatim re-verified post-black; 9b: user-confirmed the 11-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `Map` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.23 · after `Area` (aggr `area`) — Area NOT in src, pending 16.4 below) — verified R23-11 (commit 43ec8ade) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 43ec8ade) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 43ec8ade): Deviations  [fixed mid-sync per Rule 0014: initial extraction stopped at the `Table 9.23: Map` caption and missed the page-split fragment 2 (9 attrs) rendered AFTER the caption — user flagged the multi-fragment pattern; all 9 attrs added to model/tests/checklist/parser/writer before 9b; none remaining: 14 PDF attrs ↔ 14 fields (13 attrs + area list), XSD-only removed STYLE not modeled (Rule 0015), LGraphic.map dispatch wiring stays deferred to the LGraphic row queued next]; Verify (9a) + confirm (9b)  [9a GREEN: 9,073 tests + integration round-trips pass; flake8/ruff/black-check clean (fixed ruff I001 duplicate import + black reflow); set-based checklist==methods (29 rows = __init__ + 28 own accessors, inherited ARObject methods excluded); docstrings byte-verbatim re-verified post-black; 9b: user-confirmed the 10-item pre-stamp checklist incl. the page-split fix; marker `# Spec verified: R23-11` written]
- [ ] `LGraphic` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.25 · after `Graphic` (aggr `graphic`) + `Map` (aggr `map`) · parent `LanguageSpecific` stamped ✓ · *(existing member)*) — verified R23-11 (commit e4b1acf6) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit e4b1acf6) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit e4b1acf6): Deviations  [none remaining — all four Step-1 findings were FIXED this pass and per Rule 0014 no rows are kept: (1) `# type:` comments → PEP 526 annotations (Rule 0003), (2) LGraphic.map reader/writer wired in both MlFigure and MlFormula paths and the Formula.py Deviation row removed, (3) getter docstring "Returns:" paraphrase wiped → Note verbatim (Rule 0001.4), (4) checklist upgraded to 6-column format with release column; graphic Mult 1 vs XSD minOccurs=0 → uniform-optional Optional modeling, same accepted handling as Table.float/TraceableTable.table (non-blocking note)]; Verify (9a) + confirm (9b)  [9a GREEN: 9,084 tests + integration round-trips pass; flake8/ruff/black-check clean; set-based checklist==methods (5 rows); 9b: user-confirmed the 10-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `MlFigure` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.24 · after `DocumentViewSelectable`+`Paginateable` (parents) + `LGraphic` (aggr `lGraphic`) · deps stamped: `figureCaption` Caption ✓ / `verbatim` MultiLanguageVerbatim ✓) — verified R23-11 (commit 9225ed15) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 9225ed15) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9225ed15): Deviations  [none remaining — all six Step-1 findings FIXED this pass, per Rule 0014 no rows kept: (1) base VP removed, (2) frame member added, (3) PEP 526 annotations, (4) docstrings wiped/rewritten verbatim, (5) reader/writer wired for all 6 members, (6) checklist rewritten to 6-column format; accepted handling notes: XSD generated VARIATION-POINT element (atpVariation, Applicable for DocumentationBlock.figure) not modeled per Rule 0015 PDF-Base-wins, consistent with the Paginateable family (Table/MultiLanguageParagraph precedent); verbatim XSD element doc carries the constr_2638 VP sentence — PDF/markdown Note authoritative, no value field affected; lGraphic pureMM wrapperElement=false → direct L-GRAPHIC children under FIGURE (readMlFigureLGraphics, already existing), not a wrapper list; Step-3 referenced classes all stamped: Caption ✓, FrameEnum ✓, PgwideEnum ✓, MultiLanguageVerbatim ✓, LGraphic ✓]; Verify (9a) + confirm (9b)  [9a GREEN: 9,093 tests + integration round-trips pass; flake8/ruff/black-check clean (black reflowed 1 file); checklist==methods (13 rows = __init__ + 12 own accessors); docstrings byte-verbatim re-verified post-black; 9b: user-confirmed the 11-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `MsrQueryResultChapter` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.87 · member type of `MsrQueryChapter.msrQueryResultChapter` · **NOT in src** — class must be created when this row is synced) — verified R23-11 (commit fb505d35) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit fb505d35) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit fb505d35): Deviations  [none: 1 spec attr `chapter (ordered)` (Chapter * aggr) modeled as `chapters: List[Chapter]` + addChapter/getChapters (family precedent ChapterOrMsrQuery.addChapter/getChapters, MsrQueryProps.addMsrQueryArg); XSD CHAPTER minOccurs=0 unbounded → list defaults [] (uniform-optional family handling); XSD element doc's constr_2638 VP sentence is XSD-only text — PDF/markdown Note authoritative; S/T attrs covered by readARObject/writeARObject; consumer MsrQueryChapter.msrQueryResultChapter wiring stays deferred to the MsrQueryChapter stub row (queued next); no missing referenced classes (Chapter ✓ stamped); test-side only: HELP-ENTRY attribute form fixed]; Verify (9a) + confirm (9b)  [9a GREEN: 9,102 tests + integration round-trips pass; flake8/ruff/black-check clean (black reflowed 1 file); checklist==methods (3 rows); docstrings byte-verbatim re-verified post-black; 9b fix round: user asked whether the quoted `List["Chapter"]` was necessary — analysis showed the only runtime cycle edge was Chapters.py's annotation-only MsrQueryP1 import; moved to TYPE_CHECKING (lazy annotations) and Chapter is now a direct runtime import with unquoted `List[Chapter]` (TraceableTable precedent); both import orders verified; full suite re-run green; 9b: user-confirmed the 11-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `MsrQueryChapter` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.84 · after `DocumentViewSelectable`+`Paginateable` (parents) · deps: `msrQueryProps` MsrQueryProps stamped ✓ / `msrQueryResultChapter` NOT in src — pending 16.4 below) — verified R23-11 (commit 50103018) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 50103018) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 50103018): Deviations  [none remaining — all five Step-1 findings FIXED this pass, per Rule 0014 no rows kept: (1) base → (Paginateable), (2) msrQueryResultChapter added with the stamped MsrQueryResultChapter type (stub NOTE removed), (3) docstrings wiped/rewritten verbatim, (4) checklist rewritten to 6-column format, (5) reader/writer wired for the mixin chain + result child; accepted handling notes: msrQueryProps pureMM minOccurs=1 vs XSD element minOccurs=0 → uniform-optional Optional modeling (family precedent msrQueryResultChapter/MsrQueryP2); no missing referenced classes (MsrQueryProps ✓, MsrQueryResultChapter ✓, Paginateable ✓)]; Verify (9a) + confirm (9b)  [9a GREEN: 9,111 tests + integration round-trips pass; flake8/ruff/black-check clean (black reflowed 1 file); checklist==methods (5 rows); docstrings byte-verbatim re-verified post-black; 9b: user-confirmed the 11-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `MsrQueryResultTopic1` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.88 · member type of `MsrQueryTopic1.msrQueryResultTopic1` · **created** · one ordered `topic1` aggregation) — verified R23-11 (commit 09314bd3) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 09314bd3) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 09314bd3): Deviations  [none for this class: PDF attr and XSD group fully modeled with typed list and matched reader/writer helpers; accepted consumer deferral: MsrQueryTopic1 remains queued next and will own MSR-QUERY-RESULT-TOPIC-1 placement/coverage]; Verify (9a) + confirm (9b)  [9a: 9118 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed 8-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `MsrQueryTopic1` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.83 · after `DocumentViewSelectable`+`Paginateable` (parents) · deps: `msrQueryProps` stamped ✓ / `MsrQueryResultTopic1` stamped ✓ · deferred stub completed) — verified R23-11 (commit a09f0cdf) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit a09f0cdf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit a09f0cdf): Deviations  [none: all two spec attrs modeled with PDF types and matched reader/writer coverage; most-derived Paginateable base restored; XSD order respected; MsrQueryResultTopic1 dependency stamped ✓; no fabricated or flattened members]; Verify (9a) + confirm (9b)  [9a: 9128 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed 9-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `MsrQueryP1` (tracker input · R23-11 markdown · AUTOSAR_FO_TPS_GenericStructureTemplate · Table 9.82 · after `DocumentViewSelectable`+`Paginateable` (parents) + `TopicContent` (aggr `msrQueryResultP1`) · `msrQueryProps` stamped ✓ · deferred stub completed) — verified R23-11 (commit 8da723c4) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 8da723c4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 8da723c4): Deviations  [none: both PDF attrs modeled with PDF types and matched reader/writer coverage; most-derived Paginateable base restored; XSD order respected; TopicContent dependency stamped ✓; no fabricated or flattened members]; Verify (9a) + confirm (9b)  [9a: 9138 unit tests, lint, Black check, and diff check pass; 9b: user-confirmed 9-item pre-stamp checklist; marker `# Spec verified: R23-11` written]
- [ ] `CompuContent` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.63 (abstract) · parent of `CompuScales` below · member of `Compu.compuContent` below · existing stub completed) — verified R23-11 (commit 9f67b3e2) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 9f67b3e2) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9f67b3e2): Deviations  [none: abstract class has no own attributes; ARObject base and abstract guard match the class shape; no XML coverage applicable; concrete consumers remain responsible for serialization]; Verify (9a) + confirm (9b)  [9a: focused model tests, full test module, lint, and Black check pass; 9b: user-confirmed no-own-attributes abstract shape, ARObject base, supplied Note verbatim, and concrete-consumer XML coverage; marker `# Spec verified: R23-11` written]
- [ ] `CompuConstContent` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.72 (abstract) · parent of `CompuConstTextContent`, `CompuConstNumericContent`, `CompuConstFormulaContent` · member type of `CompuConst.compuConstContentType`) — verified R23-11 (commit b473f524) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit b473f524) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b473f524): Deviations  [none: abstract class has no own attributes; ARObject base and abstract guard match the class shape; no XML coverage applicable]; Verify (9a) + confirm (9b)  [9a: 45 focused model tests, lint, Black check, and diff check pass; 9b: user-confirmed abstract shape, ARObject base, verbatim Note, and concrete-consumer XML coverage; marker written]
- [ ] `CompuConstTextContent` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.67 · subtype of `CompuConstContent`) — verified R23-11 (commit 4cb82851) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 4cb82851) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4cb82851): Deviations  [none: one PDF attribute modeled with its exact VerbatimString type; inherited abstract base not flattened; parser/writer coverage present]; Verify (9a) + confirm (9b)  [9a: 294 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed base, typed member, naming, docstrings, reader/writer coverage, and no deviations; marker written]
- [ ] `CompuConstNumericContent` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.68 · subtype of `CompuConstContent`) — verified R23-11 (commit 4b82220e) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 4b82220e) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 4b82220e): Deviations  [none: one PDF attribute modeled with the established ARNumerical wrapper type; inherited abstract base not flattened; parser/writer coverage present]; Verify (9a) + confirm (9b)  [9a: 295 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed base, typed member, naming, docstrings, reader/writer coverage, and no deviations; marker written]
- [ ] `CompuConstFormulaContent` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · **Table B.1** (appendix; stale queue citation was 5.70) · subtype of `CompuConstContent`) — verified R23-11 (commit 045d6fb5) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 045d6fb5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 045d6fb5): Deviations  [none: appendix class table is authoritative despite stale numeric queue citation; one PDF attribute modeled with ARNumerical; parser/writer coverage present]; Verify (9a) + confirm (9b)  [9a: 296 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed appendix table citation p.900, base, typed member, naming, docstrings, reader/writer coverage, and no deviations; marker written]
- [ ] `CompuConst` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.71 · member type of `Compu.compuDefaultValue` + `CompuScale.compuInverseValue` below) — verified R23-11 (commit eddddc99) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit eddddc99) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit eddddc99): Deviations  [none: one optional PDF aggregate modeled with exact type/name; reader and writer coverage already present]; Verify (9a) + confirm (9b)  [9a: focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed Table 5.71 base/member/type/naming/docstrings/reader-writer coverage and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `CompuScaleContents` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.66 (abstract) · parent of `CompuScaleRationalFormula` and `CompuScaleConstantContents` · member type of `CompuScale.compuScaleContents` below) — verified R23-11 (commit 88acf483) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 88acf483) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 88acf483): Deviations  [none: abstract ARObject base, no own attributes, exact Note, and consumer coverage match the spec]; Verify (9a) + confirm (9b)  [9a: 300 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed abstract base, no own attributes, verbatim Note, consumer reader/writer coverage, package location, and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `CompuNominatorDenominator` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.75) — verified R23-11 (commit ff6ef186) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit ff6ef186) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ff6ef186): Deviations  [none: ARObject base, one ordered Numerical list, spec naming, typed parser/writer coverage, and XML order match]; Verify (9a) + confirm (9b)  [9a: 300 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed ARObject base, ordered Numerical list, API naming, verbatim docs, typed reader/writer coverage, XML order, package location, and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `CompuRationalCoeffs` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.69 · member type of `CompuScaleRationalFormula.compuRationalCoeffs`) — verified R23-11 (commit 26100b4c) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 26100b4c) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 26100b4c): Deviations  [none: ARObject base, both PDF aggregates typed and ordered, verbatim docs, and existing reader/writer coverage match]; Verify (9a) + confirm (9b)  [9a: 300 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed ARObject base, typed denominator/numerator aggregates, API naming, verbatim docs, reader/writer coverage, XML order, package location, and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `CompuScaleRationalFormula` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.73 · subtype of `CompuScaleContents` · member type of `CompuScale.compuScaleContents`) — verified R23-11 (commit 5a21470c) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 5a21470c) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 5a21470c): Deviations  [none: CompuScaleContents base, one PDF aggregate, verbatim docs, and existing reader/writer coverage match]; Verify (9a) + confirm (9b)  [9a: 300 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed CompuScaleContents base, typed aggregate, API naming, verbatim docs, reader/writer coverage, package location, and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `CompuScaleConstantContents` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.74 · subtype of `CompuScaleContents` · member type of `CompuScale.compuScaleContents`) — verified R23-11 (commit 3d859c80) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 3d859c80) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 3d859c80): Deviations  [none: CompuScaleContents base, one PDF aggregate, verbatim docs, and existing reader/writer coverage match]; Verify (9a) + confirm (9b)  [9a: 300 focused model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed CompuScaleContents base, typed aggregate, API naming, verbatim docs, reader/writer coverage, package location, and no deviations; marker `# Spec verified: R23-11` written]
 - [ ] `Compu` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.62 · member type of `CompuMethod.compuInternalToPhys`/`compuPhysToInternal` below · after `CompuContent` (aggr `compuContent`) + `CompuConst` (aggr `compuDefaultValue`)) — verified R23-11 (commit dac94a9f) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit dac94a9f) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit dac94a9f): Deviations  [none: both PDF aggregates modeled with PDF types, names/order/docstrings match, and existing reader/writer helpers cover both]; Verify (9a) + confirm (9b)  [9a: focused Compu model/parser/writer tests, lint, and Black check pass; 9b: user-confirmed base, members, naming, docstrings, reader/writer coverage, member order, package location, and no deviations; marker written]
 - [ ] `CompuMethod` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.61 · ref target of `SwAxisIndividual.compuMethod` below · after `Compu` (aggr `compuInternalToPhys`/`compuPhysToInternal`) · `unit` Unit stamped ✓) — verified R23-11 (commit 135f42e5) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 135f42e5) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 135f42e5): Deviations  [none: all four PDF members modeled with PDF types, ref naming uses unitRef, docstrings/order match, and reader/writer coverage exists]; Verify (9a) + confirm (9b)  [9a: 12 focused CompuMethod tests, lint, Black check, and diff check pass; 9b: user-confirmed base, members, naming, docstrings, reader/writer coverage, member order, package location, and no deviations; marker written]
 - [ ] `CompuScale` (dependency · **added 2026-09-03 restructure — replaces the stale '(auto-queued, exists)' note on the CompuScales row, no dedicated row existed** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.64 · member type of `CompuScales.compuScale` below · after `CompuConst` (aggr `compuInverseValue`) + `CompuScaleContents` (aggr `compuScaleContents`) · `desc` MultiLanguageOverviewParagraph stamped ✓) — verified R23-11 (commit 057a1039) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 057a1039) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 057a1039): Deviations  [none: all nine PDF members modeled with PDF types, names/order/docs match, and parser/writer coverage exists]; Verify (9a) + confirm (9b)  [9a: 30 isolated CompuScale model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed base, all nine members, naming, docstrings including inline member comments, reader/writer coverage, XML order, package location, and no deviations; marker written]
 - [ ] `CompuScales` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.65 · after `CompuScale` (aggr `compuScale`, row added 2026-09-03) + `CompuContent` (parent)) — verified R23-11 (commit 94d4eed6 — **stamped `# Spec verified: R23-11` 2026-09-26** (user 9b confirmation — stamp commit: 64d125ffa; original commit: 94d4eed6) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 94d4eed6, 64d125ffa) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 94d4eed6): Deviations  [none: one ordered PDF aggregation modeled with exact type/name/order; existing reader/writer helpers cover it]; Verify (9a) + confirm (9b)  [9a: 45 focused Compu model/parser/writer tests, lint, Black check, and diff check pass; 9b: user-confirmed base, ordered aggregation, naming, docstrings, reader/writer coverage, XML order, package location, and no deviations; marker written] — **correction 2026-09-26: the claimed marker was absent from src (record-vs-src mismatch); user 9b confirmation re-run → `# Spec verified: R23-11` written (stamp commit: 64d125ffa)**
- [ ] `DataConstrRule` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.83 · deps stamped: `internalConstrs` InternalConstrs ✓ / `physConstrs` PhysConstrs ✓ · member type of `DataConstr.dataConstrRule` below) — verified R23-11 (commit fa640a0d) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit fa640a0d) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit fa640a0d): Deviations  [none: all three PDF members modeled with PDF types, names/order/docs match, and existing parser/writer coverage exists]; Verify (9a) + confirm (9b)  [9a: focused DataConstrRule model/parser/writer tests, lint, and Black check pass; 9b: user-confirmed matched base, members, naming, docstrings, reader/writer coverage, XML order, package location, and no deviations; marker `# Spec verified: R23-11` written; commit fa640a0d]
- [ ] `DataConstr` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.82 · ref target of `SwAxisIndividual.dataConstr` below · after `DataConstrRule` (aggr `dataConstrRule`)) — verified R23-11 — commit: 9927cc9e — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 9927cc9e) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9927cc9e): Deviations  [none: AtpBlueprintable base, one ordered PDF aggregation, typed API, verbatim docs, and reader/writer coverage match]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, Black check, and diff check passed; 9b: user-confirmed base, member order, naming, docstrings, reader/writer coverage, package location, and no deviations; marker written; commit 9927cc9e]
- [ ] `CompositeValueSpecification` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.110 · **moved 2026-09-03 restructure ahead of its Record/Array subtypes** · parent `ValueSpecification` stamped ✓ · member type of `CompositeRuleBasedValueSpecification.argument` below) — verified R23-11 — commit: cc842d74 — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit cc842d74) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit cc842d74): Deviations  [none: abstract ValueSpecification base, no own attributes, no fabricated accessors, exact Note, and concrete reader/writer coverage match]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, Black check, and diff check passed; 9b: user-confirmed abstract kind, empty member table, inherited base behavior, concrete XML coverage, package location, and no deviations; marker written; commit cc842d74]
- [ ] `ArrayValueSpecification` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.111 · after `CompositeValueSpecification` (parent, Table 5.110) · `element` ValueSpecification stamped ✓) — completed with deviation; **stamped `# Spec verified: R23-11` 2026-09-26** (user 9b re-confirmation accepted the `element` naming deviation — stamp commit: 043de7436; original commit: b1c7030b) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 043de7436, b1c7030b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 043de7436): Deviations  [Rule 0001.5 naming deviation — the `*` aggregation role `element` is backed by singular `self.element`; required plural backing field is `self.elements` — **ACCEPTED by user 9b re-confirmation 2026-09-26** (supersedes the earlier leave-unresolved-and-do-not-stamp instruction); deviation retained as accepted, stamp written]; Verify (9a) + confirm (9b)  [9a: focused tests, lint, Black check, and diff check passed; 9b: user confirmed marking complete with the unresolved `self.element` naming deviation; no `# Spec verified: R23-11` marker] — **re-confirmed 2026-09-26 → `# Spec verified: R23-11` written to Constants/__init__.py (stamp commit: 043de7436)**
- [ ] `RecordValueSpecification` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.112 · after `CompositeValueSpecification` (parent, Table 5.110) · `field` ValueSpecification stamped ✓) — verified R23-11 (initial sync commit b1c7030b; Steps 2-3 follow-up synced this batch) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit b1c7030b) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit b1c7030b): Deviations  [fixed this batch: field member Note had been paraphrased, now verbatim; none remaining: field aggregation uses dedicated typed plural list `fields`; all spec members have reader/writer coverage]; Verify (9a) + confirm (9b)  [9a re-run this batch: 588 focused tests, lint, Black pass; 9b: user-confirmed matched base, member type/order, verbatim Note, reader/writer coverage; marker `# Spec verified: R23-11` present — batch stamp confirmation deferred (user instruction 2026-09-22)]
- [ ] `CompositeRuleBasedValueArgument` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.136 · member type of `CompositeRuleBasedValueSpecification.compoundPrimitiveArgument` below · base ARObject, no complex members) — verified R23-11 (commit 0c916371) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 0c916371) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 0c916371): Deviations  [none: abstract ARObject base and empty Attribute table match the spec; concrete consumer coverage retained]; Verify (9a) + confirm (9b)  [9a: 24 focused tests, lint, and Black check passed; 9b: user-confirmed abstract kind, ARObject base, empty Attribute table, exact Note, N/A XML coverage, package location, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `CompositeRuleBasedValueSpecification` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.135 · after `CompositeValueSpecification` (aggr `argument`) + `CompositeRuleBasedValueArgument` (aggr `compoundPrimitiveArgument`) · parent `AbstractRuleBasedValueSpecification` stamped ✓) — verified R23-11 (commit 13a010bf) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 13a010bf) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 13a010bf): Deviations  [resolved: concrete ApplicationRuleBasedValueSpecification retained explicit ValueSpecification inheritance for inherited SHORT-LABEL XML coverage; MAX-SIZE-TO-FILL corrected from Integer to PositiveInteger; no remaining deviations]; Verify (9a) + confirm (9b)  [9a: 21 focused tests, lint, Black check, and diff check passed; 9b: user-confirmed element kind, base chain, member types/order, typed XML coverage, concrete inherited SHORT-LABEL coverage, verbatim docs, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `SwValueCont` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.121 · deps stamped: `swArraysize` ValueList ✓ / `swValuesPhys` SwValues ✓ / `unit` Unit ✓ / `unitDisplayName` SingleLanguageUnitNames ✓) — verified R23-11 (commit 6db47de6) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 6db47de6) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 6db47de6): Deviations  [none: all four PDF members modeled with PDF types, Kind=ref represented as unitRef, member order and XML sequence offsets preserved, reader/writer coverage complete]; Verify (9a) + confirm (9b)  [9a: focused model/parser/writer tests, lint, Black check, and diff check passed; 9b: user-confirmed cross-page class Note, blank lines between members, base, member types/order, complete XML coverage, and no deviations; marker `# Spec verified: R23-11` written]
- [ ] `SwCalprmAxisSet` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.46 · deps stamped: `swCalprmAxis` SwCalprmAxis ✓) — already verified (# Spec verified: R23-11, `src/armodel/models/M2/MSR/DataDictionary/CalibrationParameter.py`; commit 9209b83e) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 9209b83e) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 9209b83e): Deviations  [none: one PDF aggregation modeled with dedicated typed plural list, XML order and concrete helpers preserved]; Verify (9a) + confirm (9b)  [9a rerun after correcting the cross-page class Note: 601 focused tests + lint + black green (batch4 2026-09-21); 9a run at batch level; 9b: user-confirmed batch stamp 2026-09-24 — marker `# Spec verified: R23-11` already present in src]
 - [ ] `SwAxisIndividual` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.50 · after `CompuMethod` (ref `compuMethod`) + `DataConstr` (ref `dataConstr`) · `inputVariableType` ApplicationPrimitiveDataType queued in Group2 ✓ · deps stamped: `swAxisGeneric` SwAxisGeneric ✓ / `swVariableRef` SwVariableRefProxy ✓ / `unit` Unit ✓ / parent SwCalprmAxisTypeProps ✓) — verified R23-11 (commit 842e1e42) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 842e1e42) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 842e1e42): Deviations [none outstanding]; Verify (9a) + confirm (9b) [9a: 208 focused tests, lint, Black check, diff check pass; 9b: user-confirmed member spacing, types, naming, order, docstrings, reader/writer coverage, and no deviations; marker # Spec verified: R23-11 written]
 - [ ] `SwAxisGrouped` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.55 · deps stamped: `swCalprmRef` SwCalprmRefProxy ✓ / `sharedAxisType` ApplicationPrimitiveDataType queued in Group2 ✓ / parent SwCalprmAxisTypeProps ✓) — verified R23-11 (commit 12a2e017) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 12a2e017) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 12a2e017): Deviations [none outstanding]; Verify (9a) + confirm (9b) [9a: 209 focused tests, lint, Black check, diff check pass; 9b: user-confirmed member spacing, types, naming, order, docstrings, reader/writer coverage, and no deviations; marker # Spec verified: R23-11 written]
- [ ] `SwRecordLayoutGroupContent` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.100 · member type of `SwRecordLayoutGroup.swRecordLayoutGroupContentType` below) — already verified (# Spec verified: R23-11, `src/armodel/models/M2/MSR/DataDictionary/RecordLayout.py`; commit 0f19d490) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 0f19d490) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 0f19d490): Deviations [none outstanding]; Verify (9a) + confirm (9b) [9a: 407 focused tests, lint, Black check, diff check pass; 9b: user-confirmed member spacing, types, naming, order, docstrings, reader/writer coverage, and no deviations; marker # Spec verified: R23-11 written]
- [ ] `SwGenericAxisParamType` (dependency · **added 2026-09-11 missing-class audit** · R23-11 markdown · ref target of `SwRecordLayoutGroup.swGenericAxisParamType` + `SwRecordLayoutV.swGenericAxisParamType` · **NOT in src** — class must be created when this row is synced) — already verified (# Spec verified: R23-11, `src/armodel/models/M2/MSR/DataDictionary/Axis.py`; commit 1eacd1a7) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 1eacd1a7) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 1eacd1a7): Deviations [none outstanding]; Verify (9a) + confirm (9b) [9a: 392 focused tests, lint, Black check, diff check pass; 9b: user-confirmed inheritance, member spacing, type, naming, order, docstrings, reader/writer coverage, and no deviations; marker # Spec verified: R23-11 written]
- [ ] `SwRecordLayoutV` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.98 · deps stamped: `baseType` SwBaseType ✓ / `desc` MultiLanguageOverviewParagraph ✓ / `swGenericAxisParamType` SwGenericAxisParamType ✓) — verified R23-11 (drift re-sync 2026-12-13, commit ab363c687; prior stamp 9c0c3f85) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit ab363c687, 9c0c3f85) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ab363c687): Deviations [stale `category — missing` row replaced by the accepted `legacy (R4.3.1 Table 5.106, p.432); removed in R23-11` row; page 421→422; Re-sync note added]; Verify (9a) + confirm (9b) [9a: 26639 parser/writer/models/scripts, 50 integration, lint+ty, Black, audit PASS, coverage snippet ok; 9b: user-confirmed Rule 0019 merge + typed-accessor upgrade, marker `# Spec verified: R23-11` re-written]
- [ ] `SwRecordLayout` (dependency · **added 2026-09-03 restructure** · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.97 · ref target of `SwRecordLayoutGroup.swRecordLayout` below · cyclic record-layout family) — verified R23-11 (commit f8149880) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit f8149880) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit f8149880): Deviations [none outstanding]; Verify (9a) + confirm (9b) [423 focused tests; lint/Ruff/Black/diff checks pass; user confirmed Step 9b]
 - [ ] `AsamRecordLayoutSemantics` (dependency · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 5.103 · value-carried primitive, consumer `SwRecordLayoutV.category`) — verified R23-11 (drift re-sync 2026-12-13, commit d434df8d4; prior stamp 2acaf7a4) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit d434df8d4, 2acaf7a4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit d434df8d4): Deviations  [none — no attributes to type; the legacy `category` record stays on the SwRecordLayoutV entry; the record-layout dependency primitives keep no tracker section (same as AxisIndexType/RecordLayoutIteratorPoint)]; Verify (9a) + confirm (9b)  [9a: audit PASS (0 failure; accepted warnings: BLOCK without `__init__`, STAMP with no `[x]` rows — inherent to the no-methods form), 468 focused, 26643 passed/1 skipped, 50 integration, lint+ty, Black, writer-override --check clean; 9b: user-confirmed 2026-12-13 — Base/primitive path, no members, docstring verbatim, typed leaf pair both directions, single release, no deviations; stamp re-written]
 - [ ] `RecordLayoutIteratorPoint` — finished, stamped `# Spec verified: R23-11` (commit: 2acaf7a4) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 2acaf7a4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2acaf7a4): Deviations  [none: Primitive table → ARLiteral subclass (Rule 0001.10 primitive path); no attributes to type; Steps 5/6 N/A (elements belong to the consumer); the From/To retype to the precise PDF types was this dependency row's purpose, recorded on the SwRecordLayoutGroup row; no missing referenced classes (ARLiteral/ARType in src)]; Verify (9a) + confirm (9b)  [9a: 11336 unit tests + flake8 + ruff + black-check green; PROCESS CORRECTION 2026-09-24: stamp was initially committed (2acaf7a4) before 9b, with the confirmation record written in error; 9b then properly run — full Rule 0006.1 checklist vs Table 5.102 (primitive ARLiteral subclass, Note verbatim + Tags incl. pattern, no own attrs, reader/writer [—], From/To consumer retype verified in source) — user-confirmed 2026-09-24; stamp `# Spec verified: R23-11` stands]
 - [ ] `SwRecordLayoutGroup` — finished, stamped `# Spec verified: R23-11` (commit: 2acaf7a4) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 2acaf7a4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 2acaf7a4): Deviations [none outstanding]; Verify (9a) + confirm (9b) [9a: 11336 unit tests + flake8 + ruff + black-check green; PROCESS CORRECTION 2026-09-24: stamp was initially committed (2acaf7a4) before 9b, with the confirmation record written in error; 9b then properly run — full Rule 0006.1 checklist vs Table 5.99 (11/11 attrs both directions; PDF-typed fields incl. AsamRecordLayoutSemantics/RecordLayoutIteratorPoint; member order = markdown displayed order; all 11 accessor docstrings verbatim incl. ContentType pair; PEP 526 + blank lines between blocks; reader/writer coverage parser getSwRecordLayoutGroup L8255 / writer setSwRecordLayoutGroup L7746; 43 RecordLayout tests green; observation: accessor signatures lack return annotations — pre-existing file style, Rule 0003 satisfied by PEP 526 members) — user-confirmed 2026-09-24; stamp `# Spec verified: R23-11` stands]
- [ ] `GeneralAnnotation` (tracker input · R23-11 markdown · AUTOSAR_CP_TPS_SoftwareComponentTemplate · Table 4.56 (multiple tables — resolve in per-class Phase 0) · after `MultilanguageLongName` (aggr `label`) · `annotationText` DocumentationBlock stamped ✓) — verified R23-11 (commit ab2daa77) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit ab2daa77) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ab2daa77): Deviations  [resolved deviation: annotationOrigin was ARLiteral (spec String); consumers all use getValue(), no fallout. XSD preserves the class Note's paragraph breaks — flattened to the PDF-table single-cell form for the docstring]; Verify (9a) + confirm (9b)  [9a run at batch level; 9b: user-confirmed batch stamp 2026-09-24; marker `# Spec verified: R23-11` written]
- [ ] `FirewallActionEnum` (dependency · R26-11 `AUTOSAR_AP_TPS_ManifestSpecification.pdf` Table 12.103, p.716 — newest corpus carrying the Enumeration table; the identical R26-11 CP SystemTemplate Table 6.229, p.681 and R22-11 AP ManifestSpecification Table 10.104, p.506 are reproductions · consumed by `StateDependentFirewall.defaultAction` + `FirewallRuleProps.action`) — stamped R26-11 2026-12-19 (user 9b confirmation incl. the literal-order reversal; original XSD stamp commit ab2daa77; PDF re-sync stamp commit: 4e19f2b32) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit ab2daa77, 4e19f2b32) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit ab2daa77): Deviations  [tracker `## FirewallActionEnum` added: provenance change (XSD-only → R26-11 Table 12.103), literal-order reversal to displayed row order (Rule 0001.11 over the old XSD-index arbitration), and the reproductions listed — no to-fix or legacy rows; wire values and validation unchanged]; Verify (9a) + confirm (9b) — 9a passed 2026-12-19 (25 model tests + enum/XSD gate 3 passed + Rule 0022 gate 3 passed + coverage snippet PASS + scoped post-9b marker check PASS with tuple `('ALLOW','BLOCK')`; audit PASS with no warnings — CITATION/LOCATION-hand-off/BLOCK/ROWS/SPECLINE/DOC/DOCTAIL/SPACING/TYPE-COMMENT/BASE/WRITE-ORDER/XSD-MEMBERS/XSD-REMOVED/VERSION/MEMBER clean; STAMP ok with `# Spec verified: R26-11`; parser/writer folders 11277 passed / 3 confirmed clean-HEAD baseline failures in `test_writer_version_overrides.py` (GBK `read_text`); npm run lint incl. ty clean; black-check clean; integration round-trip 49 passed / 1 confirmed clean-HEAD baseline failure `test_roundtrip_all_files`); 9b user-confirmed 2026-12-19 (approve & finish: R26-11 defining Table 12.103, p.716 over the stale XSD-only provenance, with the identical CP SystemTemplate Table 6.229 and R22-11 Table 10.104 as reproductions; explicit reversal of the 2026-09-22 XSD-index arbitration to PDF-displayed literal order `(ALLOW, BLOCK)` per Rule 0001.11, index tags 1/0 kept as metadata comments; wire tokens and enum gate unaffected; no Rule 0019 legacy merge): `# Spec verified: R26-11` written (stamp commit: 4e19f2b32)
  - Step 1 note: The original 2026-09-22 sync re-confirmed XSD-only — no PDF caption found — because the R22-11/R26-11 corpora arrived later. Re-verified 2026-12-19 with markdown + PDF: `autosar/R26-11/markdown/AUTOSAR_AP_TPS_ManifestSpecification.md` line 23056 carries `Table 12.103: FirewallActionEnum` (body l.23058–23064) and `pdf_page.py` resolves p.716; R26-11 `AUTOSAR_CP_TPS_SystemTemplate.md` l.19328 Table 6.229 (p.681) and R22-11 `AUTOSAR_TPS_ManifestSpecification.md` l.14438 Table 10.104 (p.506) are byte-identical literal tables. Header `Enumeration` ⇒ `AREnum`. Note unchanged: "List of actions that the Firewall is able to perform." (R22-11's `Tags: atp.Status=candidate` tail is absent in the newer R26-11 table, so no tail per Rule 0015). **Literal order: `allow` displayed first, `block` second**, with explicit `atp.EnumerationLiteralIndex` tags `allow=1` / `block=0` — this REVERSES the 2026-09-22 XSD-index arbitration (BLOCK first); with a real PDF table, Rule 0001.11 gives displayed row order for enum literals, and the index tags are metadata in provenance comments, not the order. Wire tokens stay uppercase `ALLOW`/`BLOCK` per Rule 0011; set-based enum/XSD gate is order-insensitive.
- [ ] `CompuGenericMath` — already verified (# Spec verified: R23-11, DataDefProperties.py; spec table CP SWCT Table 5.60 p.374; reader arxml_parser.py readSwDataDependency LEVEL + writer getLevel; re-parent drift fix to FormulaExpression in 359ba3db2) — row closed 2026-09-26 via already-verified short-circuit, no sync needed (old 5-column checklist gains release column on next drift pass, Rule 0012.3); 2026-09-26 location drift fix (Rule 0007, user-directed): class moved DataDefProperties.py → M2/MSR/AsamHdo/ComputationMethod.py per spec Package row M2::MSR::AsamHdo::ComputationMethod (commit 1de6c0ef2); 2026-09-26 **RE-SYNCED — short-circuit superseded** by full 9-step run (user gate: "run the full 9-steps again and verify everything"): G1–G5 fixed (LEVEL typed PrimitiveIdentifier, atpMixedString text round-trips, readARObject S/T symmetry, verbatim Tags tail, 6-col checklist), deviation-tracker entry added — verified R23-11 (commit 4dd42b2d4) — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 359ba3db2, 1de6c0ef2, 4dd42b2d4) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 359ba3db2): Deviations — none [tracker entry `method_deviation_by_class.md`; no missing referenced classes]; Verify (9a) + confirm (9b) [9a: 12268 tests + flake8 + ruff + black-check + set-based script + 11 integration round-trips green; 9b: 14-item Rule 0006.1 checklist user-confirmed 2026-09-26; stamp `# Spec verified: R23-11` written (commit 4dd42b2d4)]
  - note (2026-09-26): row RE-OPENED — the short-circuit was never backed by a 9-step run (Steps 1–9 all `[ ]`, index/report say `[ ] Pending`) and the stamp was found removed from the working tree; full 9-step re-sync now queued in `docs/plan/sync-todo/CompuGenericMath.md` (user gate: "run the full 9-steps again and verify everything") — DONE, evidence in the queue file


- [ ] `Ref` — Primitive `Ref`, CP SWCT Table 5.35, p.318 — finished, stamped `# Spec verified: R23-11` (commit: 0518a7bca, confirmed 2026-09-27) · dependency added 2026-09-27 (dependency-first: member type of `AbstractEnumerationValueVariationPoint.enumTableRef`, Group8) · NOT in src before the sync — v1 ships the unrelated legacy class `RefType` — **versions drift re-sync queued per issue #1202** (prior R23-11 sync (commit 0518a7bca) kept as audit trail; previous stamp `# Spec verified: R23-11` cleared at resync session start per Rule 0012.3)
  - [ ] Step 1 — Sync members & description from spec
  - [ ] Step 2 — Write model class unit test (Red)
  - [ ] Step 3 — Implement model class (Green)
  - [ ] Step 4 — Sync docstrings (wipe + rewrite)
  - [ ] Step 5 — Write reader/writer round-trip test (Red)
  - [ ] Step 6 — Update parser & writer (Green)
  - [ ] Step 7 — Update checklist comment
  - [ ] Step 8 — Deviations
  - [ ] Step 9 — Verify (9a) + confirm (9b)
  - Prior sync audit trail (commit 0518a7bca): Deviations [Rule 0001.7 recorded, not faked: the schema **does** define BASE/BLUEPRINT-VALUE/INDEX on AR:REF element content (attributeGroup REF L96322) but no src element consumes the `AR:REF` complexType — the sole consumer of this class is `ENUM-TABLE`, typed `AR:REF--SIMPLE` (value-only) — so reader/writer stay `[—]` on all 3 attribute rows with the structural note rather than being invented; no `dest` field (Rule 0001.3 — the table has no such row and DEST is per-element); `value` not added as a field (no spec row — inherited from ARLiteral); `RefType` deliberately left alone (still used by 743 writer + 751 parser element-ref sites, its own class, out of scope here); no missing referenced classes (Identifier/String/PositiveInteger all stamped); no doc fabrication]; Verify (9a) + confirm (9b) — 9a passed 2026-09-27: target files 210/210 (test_PrimitiveTypes.py 66 = 57 pre-existing + 9 new TestRef, test_AttributeValueVariationPoints.py 29, test_arxml_parser_variation_point.py + test_writer_variation_point.py), full suite `uv run python scripts/run_tests.py --no-coverage` **12425 passed / 0 failed** (baseline 12416 + 9 net-new), `npm run lint` clean (flake8 E9,F63,F7,F82 + ruff E/F/W/I), `npm run black` + `black` 1265 files unchanged; 9b blind-spot checks walked: Rule 0001.1 class table ↔ exactly the 3 attribute rows modeled (test-enforced), Rule 0001.2 most-derived base = `ARLiteral` (rules.md:311 missing-primitive rule; `ARType`/`ARLiteral` are the literal hierarchy, not … (full per-step evidence retained at commit 0518a7bca)
  - module: M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/PrimitiveTypes.py (spec Package `M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes`; placed directly before `RefType`)
  - kind: missing **primitive** → implemented as an `ARLiteral` subclass (`.claude/skills/sync-autosar-class/rules.md:311`); `RefType` (base/dest/value) does **not** match the primitive (base/blueprintValue/index) and is left untouched for element refs


## Pending 16.4 resolution (NEW — not in src)

- `Area` — not in `src` (NEW) · R23-11 markdown · Table 9.17 · **(NEW)**; 16.4 decision required: **Skip** (deviation row) or **Derive-from-XSD** (then move into the queue with a 9-step sub-checklist) → **QUEUED 2026-09-11** as a 9-step row before `Map`
- `MsrQueryResultChapter` — not in `src` (NEW) · R23-11 markdown · Table 9.87 · **(NEW)**; 16.4 decision required: **Skip** (deviation row) or **Derive-from-XSD** (then move into the queue with a 9-step sub-checklist) → **QUEUED 2026-09-11** as a 9-step row before `MsrQueryChapter`
- `MsrQueryResultTopic1` — not in `src` (NEW) · R23-11 markdown · Table 9.88 · **(NEW)**; 16.4 decision required: **Skip** (deviation row) or **Derive-from-XSD** (then move into the queue with a 9-step sub-checklist) → **QUEUED 2026-09-11** as a 9-step row before `MsrQueryTopic1`
- `SwGenericAxisParamType` — **added 2026-09-03 restructure** · not in `src` · R23-11 markdown · ref target of `SwRecordLayoutGroup.swGenericAxisParamType` + `SwRecordLayoutV.swGenericAxisParamType`; 16.4 decision required: **Skip** (deviation row) or **Derive-from-XSD** (then move into the queue with a 9-step sub-checklist) → **QUEUED 2026-09-11** as a 9-step row before `SwRecordLayoutV`
- `TraceableTable` — **added 2026-09-11 dependency audit** · not in `src` · R23-11 markdown · member type of `TopicContent.traceableTable` (the TopicContent row already said "traceableTable TraceableTable remains pending 16.4", but no entry existed here); 16.4 decision required: **Skip** (deviation row) or **Derive-from-XSD** (then move into the queue with a 9-step sub-checklist) → **QUEUED 2026-09-11** as a 9-step row before `TopicContent`

## Not queued

_(none)_
