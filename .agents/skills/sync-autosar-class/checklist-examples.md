# Checklist examples (Rule 0002)

Every method gets one row in the 6-column form; the `release` column records the corpus
the row's text came from. Full detail: *Rule 0002*.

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

The `release` column records the AUTOSAR release whose spec table supplied that row's
text — the newest corpus carrying the table (`R23-11`, or a newer release such as
`R26-11`), or an older fallback release (e.g. `R4.3.1`):

```
# CanTpChannelModeType method parity checklist:
# Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 6.200, p.389
# Spec verified: R4.3.1
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
# [x] setAddressingFormat [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# [x] getAddressingFormat [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
```

Checklists stamped before the `release` column existed gain it on their next
sync/drift pass (Rule 0012.3).

**Combine case — legacy attribute from an older corpus (Rule 0019).** If the class
**has** a target-release table but an individual attribute is absent from it while
documented in an older verified corpus (e.g. R4.3.1), do **not** switch the class and
do **not** remove the attribute: merge it as an optional legacy member (full
reader/writer coverage, docstrings verbatim from the older table) with **one `# Spec:`
line per corpus** in the unified format `# Spec: <RELEASE>/<pdf name>, Table N.M, pages
(RELEASE)`, mixed per-row `release` values, and an accepted
`legacy (<OLDER> Table N.M, pp.X-Y); removed in <TARGET>` deviation row — subject to
explicit user confirmation at 9b. Never edit integration fixtures to force either
outcome:

```
# ReferenceBase method parity checklist:
# Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.14, p.72 (R23-11)
# Spec: R4.3.1/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 4.5, pp.54-55 (R4.3.1)
# Spec verified: R23-11
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] getIsGlobal           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
# [x] setIsGlobal           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
# ...all other rows carry release R23-11...
```

**Multi-release checklist (per-member provenance).** The `release` column is
member-scoped: every row records the corpus whose spec table supplied that row's
verbatim `Note`, so a single checklist may mix any number of AUTOSAR releases
(e.g. `R26-11`, `R4.0.3`, `R2.0.3`) while the marker stays on the newest corpus
carrying the class's own table (Rule 0016.3). Write **one `# Spec:` line per
distinct row release, newest first**, in unified format
`# Spec: <RELEASE>/<pdf name>, Table N.M, p.NN (RELEASE)`, and one
`# Spec verified: <PRIMARY>` after the last `# Spec:` line. `# Releases:` (Rule
0042) is the separate XSD activation span, not the list of cited corpora. Rule
0019 is the specific legacy-merge case (removed attribute kept for a fixture,
with a confirmed deviation); general per-member release provenance needs no
deviation when every member's `Note` is verbatim from its cited corpus:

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

**XSD-only class (no PDF/markdown table) — `# XSD verified:` variant.** Use
`# XSD verified: <xsd-file>` (e.g. `# XSD verified: AUTOSAR_00052.xsd`) **instead of**
`# Spec verified: <RELEASE>`. "No PDF/markdown table" means no `Class`/`Enumeration`
table in any corpus on disk (newest first — a newer release's `CP_TPS`/`FO_TPS`
corpus, an older pre-split corpus such as R4.3.1, **or an external PDF-only root**
such as `../autosar_standard/`, searched only after the newer lookups fail,
Rule 0016.3 step 6) — an
Adaptive-Platform class whose upstream document is outside the corpus (e.g.
`CAN-XL-PROPS`, upstream `AUTOSAR_AP_TPS_SystemDesign`) counts as XSD-only; name the
upstream document in the `# Spec:` line when known (omit it for e.g. a concrete
`<name>InstanceRef` backed only by an XSD group). In place of a PDF page (`p.NN`),
cite the class's **XSD line number** — the `<xsd:complexType … name="…">` line (or
the `<xsd:group …>` line for a group-only class), found with
`grep -n 'name="<CLASS-NAME>"' src/armodel/validation/schemas/<release>/<xsd-file>` (e.g.
`src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd`). Apply it only
when there is no PDF/markdown table for the class; cross-check every attribute against
the XSD first, and withhold the marker if any deviation remains (Rule 0001.9):

```
# ClassName method parity checklist:
# Spec: AUTOSAR_AP_TPS_SystemDesign (AdaptivePlatform), class CAN-XL-PROPS, AUTOSAR_00052.xsd line 16295 (XSD-only; no own table in repo corpus)
# XSD verified: AUTOSAR_00052.xsd
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
# [x] setFoo       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
# [x] getFoo       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
```

The `release` column carries the release of the XSD used (`AUTOSAR_00052.xsd` →
`R23-11`, `AUTOSAR_00044.xsd` → `R4.3.1`).

**Framework helper class (no own spec table and no XSD group) — `# Framework verified:` variant.** Use `# Framework:` + `# Framework verified: no own spec table` **instead of** `# Spec:` / `# Spec verified:`. This applies to code-side framework helpers such as `AbstractAUTOSAR` and `AUTOSARDoc`, which hold the attributes of an associated spec class (e.g. `AUTOSAR` Table E.1). Never borrow that class's `# Spec:` citation via a suffix match (`AbstractAUTOSAR` → `AUTOSAR` Table E.1 is a false citation) and never add a `# Releases:` span from a table that does not define this class. Two sections in source order: accessors with verbatim `Note`s from the associated spec table carry that table's **real release token** and `reader [x]`/`writer [x]` coverage; internal members with no spec counterpart carry `framework` and `[—] reader [—] writer`:

```
# AbstractAUTOSAR method parity checklist:
# Framework: no own spec table in any corpus and no XSD group; holds the four
# attributes of AUTOSAR (cf. R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443
# — not a defining table for this class). Accessors with verbatim Table E.1 Notes carry R26-11;
# internal framework members carry `framework`.
# Framework verified: no own spec table
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# Spec-backed accessors (from AUTOSAR, Table E.1, R26-11):
# [x] getAdminData    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
# [x] setAdminData    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
# Internal members (no spec counterpart):
# [x] __init__        [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
# [x] removeAdminData [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  framework
```

**External PDF-only corpus table (no repo markdown corpus carries it) — `# Spec verified:` variant.** After the repo corpora fail, search external PDF-only roots (`pdf_page.py --root`, or a direct pypdf caption scan) before declaring a class XSD-only (Rule 0016.3 step 6). A table there is authoritative: its `Note`, `Package`, `Base` and `Attribute`/`Literal` rows are read from the **PDF**, and the module follows that table's `Package` row — never an XSD `mmt.packagePath` tag (Rule 0007):

```
# SoAdProtocolType method parity checklist:
# Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.0.3), Table 5.87, p.198; R23-11 XSD AUTOSAR_00052.xsd L143088 (external R4.0.3 corpus; no repo markdown)
# Spec verified: R4.0.3
# Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
# (no methods) — enum value form serialized on SocketConnection.socketProtocol
# [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.0.3
```

Citing both the PDF table and the release XSD lets the audit's CITATION check verify
provenance even though the external corpus has no markdown index; its "XSD-only class"
verdict is a known limitation, answered in the deviation tracker and at 9b.

**Citation source:** the `# Spec:` table name, `Table N.M` id, and `Note` text come from
the **markdown** (`autosar/R23-11/markdown/AUTOSAR_*_TPS_*.md` — covers `CP_TPS` and `FO_TPS`;
a class with no R23-11 table cites the R4.3.1 fallback corpus `autosar/R4.3.1/markdown/...`,
Rule 0016.3; for an external PDF-only corpus, all text is read from that PDF table);
only the `p.NN` **page** is read from the **PDF** (`autosar/R23-11/pdf/...` — look it up with
`pdf_page.py <ClassName>`, or `pdf_page.py --root <dir>` for an external corpus) — the
markdown carries no page numbers. In the `# Spec:` line,
`<Platform>` is `CP` (Classic) or `FO` (Foundation), taken from the spec markdown filename
(R4.3.1 filenames carry no platform segment — `AUTOSAR_TPS_<Template>.pdf`). The
`<RELEASE>` in the marker and every row's `release` column record the corpus the text
was actually read from per row — normally the newest corpus (`R23-11` or
`R26-11`), or an older corpus such as `R4.3.1` on the rows whose text came from
it; the marker records the newest corpus carrying the class's table, never
swapped with a row's release.

`reader [x]` on the **mutator** row (reader's `readXxx` calls `setXxx`/`createXxx`/
`addXxx`); `writer [x]` on the **getter** row (writer's `writeXxx` calls `getXxx`);
`[—]` for no-XML members (`__init__`, `atpDerived`, convenience properties). An `AREnum`
class has `# (no methods)` and reader/writer coverage is the enum value form.
