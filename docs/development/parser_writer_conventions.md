# Parser/Writer Naming Conventions

Source of truth: `src/armodel/parser/arxml_parser.py` (1966 methods), `src/armodel/writer/base/arxml_writer.py` (1978 methods), their dispatch tables `src/armodel/writer/base/writer_dispatch.py`, and their abstract bases `parser/abstract_arxml_parser.py` / `writer/abstract_arxml_writer.py`. Statistics and deviations below were derived from a static scan of the current tree.

## 1. Method-Naming Matrix

| Layer | Parser (ARXML → model) | Writer (model → ARXML) |
|---|---|---|
| Class-level (whole element) | `read<ClassName>(element, instance)` | `write<ClassName>(element, instance)` |
| Composite child helper | `get<Name>(element, key)` | `set<Name>(element, key, value)` |
| Primitive child helper (abstract base) | `getChildElementOptional<X>(element, key)` | `setChildElementOptional<X>(element, key, value)` |
| Top-level entry | `load()` | `save()` |

### 1.1 Class-level readers — `read<ClassName>(element, instance)`

- `element` is already positioned **at** the object's own element (the caller found it).
- Starts the heritage chain: `readIdentifiable(element, instance)` → `readMultilanguageReferrable` → `readReferrable` → `readARObjectAttributes`.
- Fills the instance exclusively through model mutators (`setXxx`, `addXxx`), never by touching fields directly.
- Logs via `self.logger.debug("Read <ClassName> %s" % instance.getShortName())` (optional).
- Never creates elements — the parser is read-only over the tree it was given.

### 1.2 Class-level writers — `write<ClassName>(element, instance)`

- `element` is the **parent**; the writer creates its own element first:
  `child_element = ET.SubElement(element, "TAG-NAME")`.
- Then calls the heritage chain: `writeIdentifiable(child_element, instance)` (which reaches `writeReferrable` → `setShortName`).
- Reads the instance exclusively through model getters (`getXxx()`).

### 1.3 Composite helpers

- Parser `get<Name>(element, key) -> Optional[Model]`: finds child `key`; if present, constructs the model object (see §2 for the short-name argument) and returns it, otherwise returns `None`. Example: `getShortNameFragments(element, key)` (parser:2759).
- Writer `set<Name>(element, key, value)`: if `value is None`, writes nothing; otherwise creates `ET.SubElement(element, key)` and fills it. Example: `setShortNameFragments(element, key, fragments)` (writer:2342).
- Naming is mirrored: `getDoIpEntity` ↔ `setDoIpEntity`, `getCouplingPortDetails` ↔ `setCouplingPortDetails`, etc.
- Keyed helpers are reserved for classes with **no** SHORT-NAME whose XML tag varies or is caller-selected (Rule 0037). A no-SHORT-NAME class emitted under one fixed tag uses the whole-object `read<Cls>` / `write<Cls>` pair with the tag hardcoded in the writer.

### 1.5 Multi-tag SHORT-NAME classes: `read<Cls>Content`

This is an exception to Rule 0037: the class **has** a SHORT-NAME, but the
`key` argument of the writer is not that short name — it is the **wrapper XML
tag** selected by the caller, and the same class is emitted under several
tags. The short name remains the `SHORT-NAME` child inside the object.

| Class | Wrapper tags (`key`) | Keyed writer (wrapper) | Content pair (Rule 0013.2) |
|---|---|---|---|
| `Caption` | `FIGURE-CAPTION`, `TABLE-CAPTION`, `FORMULA-CAPTION` | `setCaption(element, key, caption)` | `readCaptionContent` ↔ `writeCaptionContent` |
| `SwServiceArg` | `SW-SERVICE-ARG`, `RETURN-TYPE` | `setSwServiceArg(element, key, arg)` | `readSwServiceArgContent` ↔ `writeSwServiceArgContent` |

Keep the keyed writer (the key varies, so it is a real dispatch key per Rule
0033). Do **not** name the parser helper `read<Cls>` (cross pair with the keyed
writer, Rule 0034) or `get<Cls>` (construct-and-return would fabricate a parent
/ short name, Rule 0035). Name it `read<Cls>Content(element, obj)` and have it
fill an instance created by the enclosing object's factory:

```python
# writer: keyed wrapper + content writer
def setCaption(self, element, key, caption):
    child = ET.SubElement(element, key)
    self.writeCaptionContent(child, caption)

def writeCaptionContent(self, element, caption):
    self.writeMultilanguageReferrable(element, caption)
    self.setMultiLanguageOverviewParagraph(element, "DESC", caption.getDesc())

self.setCaption(element, "FIGURE-CAPTION", figure.getFigureCaption())
self.setCaption(element, "TABLE-CAPTION", table.getTableCaption())

# parser: content reader pairs with writeCaptionContent
def readCaptionContent(self, element, caption):
    self.readMultilanguageReferrable(element, caption)
    caption.setDesc(self.getMultiLanguageOverviewParagraph(element, "DESC"))

# caller keeps the factory-created parent/short-name
self.readCaptionContent(child_element, figure.createFigureCaption(self.getShortName(child_element)))
```

See sync-autosar-class Rules 0037 (multi-key exemption) and 0038 (this rule).

### 1.4 Primitive helpers (abstract bases)

- Parser `getChildElementOptionalLiteral/RefType/IntegerValue/BooleanValue/TimeValue/...` return a parsed value or `None`.
- Writer `setChildElementOptionalLiteral/RefType/IntegerValue/...` skip emission when the value is `None`.
- Both sides accept the tag name as the `key` argument — the tag is never hardcoded inside these helpers.

## 2. Short-Name vs No-Short-Name Classes

The model splits cleanly at `Referrable` (`models/M2/AUTOSARTemplates/GenericStructure/GeneralTemplateClasses/Identifiable.py`):

- **Short-name classes** — every subclass of `Referrable` (≈ half of the ~1127 model classes): `__init__(self, parent, short_name)`; `short_name` is mandatory and immutable after construction (read-only `shortName` property, no `setShortName`).
- **No-short-name classes** — direct `ARObject` descendants (enums, `ARLiteral`/`ARNumerical` value types, `AdminData` inner structures, `VariationPoint`, instance-ref value objects, ...): constructed without `short_name`, and no `SHORT-NAME` is ever read or written for them.

### 2.1 Parser rules for short-name classes

1. The `SHORT-NAME` is read **once, at the construction site**, via `self.getShortName(element)` (442 call sites) and passed into the constructor:
   `instance = ClassName(parent, self.getShortName(child_element))` — or via the class factory `parent.createXxx(self.getShortName(child_element))`.
2. The heritage reader `readReferrable` does **not** read `SHORT-NAME` — it only reads `SHORT-NAME-FRAGMENTS/SHORT-NAME-FRAGMENT` (`ROLE`, `FRAGMENT`).
3. Content-level readers (see §2.2) never handle the short name.

### 2.2 Element-level vs content-level methods

Not every `read<ClassName>`/`write<ClassName>` handles the whole element. Two shapes exist and both are legitimate:

- **Element-level**: owns the element. Reader starts with `readIdentifiable`; writer creates the `ET.SubElement` and calls `writeIdentifiable`. Applies to `ARElement` subclasses and composite children.
- **Content-level**: fills a fragment whose element was created/positioned by the caller (e.g. `readCommunicationController` fills `ETHERNET-COMMUNICATION-CONTROLLER-CONDITIONAL`; `writeTraceable` fills `TRACE-REFS` inside an already-created element). These deliberately do **not** touch `SHORT-NAME` or the identifiable chain — the outer element-level method owns it.

When reviewing, a short-name class reader/writer without a chain call is only a defect if the method is element-level.

### 2.3 get/set legality by scenario

`AUTOSAR.find(path)` resolves path segments via `getElement(short_name)`, which reads `element_mappings` — populated **exclusively by `addElement()`** (Identifiable.py). It never walks the `parent` chain (that is `getFullName()`). Therefore the legality of a `setXxx()` accessor depends on *where the attached object lives in the object graph*, not on whether the object has a short name:

| Scenario | Correct API | Rationale |
|---|---|---|
| No-short-name value object (SoAdConfig, AdminData inner parts, DhcpServerConfiguration, value specs, ...) | `setXxx()` / `getXxx()` | Never find-reachable; plain field storage is the intended pattern (e.g. `setSoAdConfig`, CoreTopology.py) |
| Short-name child of a **package-level collection** (findable: `AUTOSAR` → `ARPackage` → `CollectableElement`) | `create<Name>(short_name)` + `add<Name>()` (which call `addElement`) | A plain setter bypassing `addElement` would hide the child from `find()` **and** from `IsElementExists` duplicate detection — such a setter is invalid |
| Short-name child of a **nested composite** (coupling ports, shapers, captions, events inside behaviors, ...) | `setXxx(child)` with the child constructed as `Child(parent, short_name)` | The container does not implement `getElement`, so the child was never `find()`-reachable regardless of attach method; constructor-bound `parent` keeps `getFullName()` correct and the parser round-trips. Plain get/set is the valid, intended pattern here |
| Reference to any Referrable | `set<Name>Ref(RefType)` | No object ownership involved |

Audit result (static scan of all model setters whose parameter is a short-name class): 11 exist (`setShaper`, `setFormulaCaption`, `setBulkNvBlock`, `setRamBlock`, `setIdent` variants, `setServiceNeeds`, `setTimingConditionFormula`, `setHwPinGroup`, `setRootSwCompositionPrototype`) — all attach nested-composite children, none target a `find()`-traversable collection. So no actual `find()` breakage exists today.

Borderline case: `setRootSwCompositionPrototype(ARElement)` on the `AUTOSAR` root — the root **is** a find-traversal container, but the prototype is field-stored and therefore not `find()`-reachable. Harmless today (nothing references it by path), but it is the one place where the "collected child must go through `addElement`" rule has a real target.

## 3. Inheritance Chaining in Parser & Writer

AUTOSAR model classes form a hierarchy (e.g. `EthernetCommunicationController` → `CommunicationController` → `Identifiable` → `MultilanguageReferrable` → `Referrable`). Both parser and writer must serialize every level of that hierarchy exactly once.

### 3.1 The standard writer chain

For a class `C(P)` serialized as element `TAG`:

1. **Element creation** — `writeC(element, instance)` creates its own element: `child = ET.SubElement(element, "TAG")`. The caller owns the parent element.
2. **Root chain** — `writeIdentifiable(child, instance)` → `writeMultilanguageReferrable()` → `writeReferrable()`, emitting SHORT-NAME / SHORT-NAME-FRAGMENTS / LONG-NAME, then CATEGORY, DESC / PARENT-REF / INTRODUCTION, ADMIN-DATA, VARIATION-POINT.
3. **Parent field fragments** — if the parent class defines fields of its own (e.g. `writeCommunicationController` writes WAKE-UP-BY-CONTROLLER-SUPPORTED, [writer](../../src/armodel/writer/base/arxml_writer.py)), the derived writer calls the parent's writer before its own fields.
4. **Own fields** — in XSD/spec order.

Invariant: *element creation → root chain → parent fragments → own fields*. Example: `writeCanCommunicationController` → `writeIdentifiable` → (conditional) → `writeAbstractCanCommunicationController` → `writeCommunicationController` → CAN attributes ([writer](../../src/armodel/writer/base/arxml_writer.py)).

### 3.2 The standard parser chain

Mirror image of the writer: `readC(element, instance)` calls `readIdentifiable` (→ `readMultilanguageReferrable` → `readReferrable`), then navigates into the variant/conditional wrapper when the XSD wraps derived fields (e.g. `CAN-COMMUNICATION-CONTROLLER-VARIANTS/CAN-COMMUNICATION-CONTROLLER-CONDITIONAL`, [parser](../../src/armodel/parser/arxml_parser.py)), then calls the parent-class reader and reads own fields via mutators. Deep chains are preserved: `readCouplingPortFifo` → `readCouplingPortSchedulerCouplingPortStructuralElement` (parent) → `readIdentifiable` ([parser](../../src/armodel/parser/arxml_parser.py)).

### 3.3 Polymorphic dispatch

- **Writer**: class-to-writer registry tables in [writer_dispatch.py](../../src/armodel/writer/base/writer_dispatch.py) (`AR_PACKAGE_ELEMENT_WRITERS`, `AR_PACKAGE_ELEMENT_REST_WRITERS`, `DIAGNOSTIC_ELEMENT_WRITERS`) map model classes to `write<Cls>` method names. `_dispatchWriter` walks `type(ar_element).__mro__` to find the most-derived registered class and invokes the mapped method; unknown types hit `notImplemented` (warning, not exception). `AbstractARXMLWriter.writeModuleConfiguration` provides a `notImplemented` default for the legacy-only `ModuleConfiguration` entry; `BaseARXMLWriterLegacy.writeModuleConfiguration` replaces it through normal Python method resolution, so no string probes or class-name prefix checks are needed in the dispatcher.
- **Parser**: XML tag-name dispatch that mirrors the writer branch-for-branch — `readEcuInstanceCommControllers`, coupling ports, communication connectors ([parser](../../src/armodel/parser/arxml_parser.py)), and the `ARPackage` element reader. Unknown tags hit `notImplemented`.
- **Symmetry requirement**: every registry entry in a writer dispatch table must have a tag-name counterpart in the parser, and vice versa. Adding a `write<Cls>` method for a packageable element without the matching parser tag branch (or removing one side) breaks round-trip parity.

### 3.4 Audit result (2026-08-29; dispatch tables refreshed 2026-12-23)

Verified symmetric end-to-end: the CAN controller family, the Ethernet controller family ([writer](../../src/armodel/writer/base/arxml_writer.py) ↔ [parser](../../src/armodel/parser/arxml_parser.py)), the communication-connector family, and the CouplingPort FIFO family. Chain ordering is structurally consistent (intermediate readers such as `readAbstractCanCommunicationController` deliberately skip `readIdentifiable` because the caller has already processed it on the outer element). Deviations found: D9 — now fixed.

## 4. Deviations Found

Each item: location, what violates which rule, impact.

### D1 — `writeInternalTriggerOccurredEvent` is a `pass` stub (round-trip data loss) — FIXED

- [arxml_writer.py:2851](../../src/armodel/writer/base/arxml_writer.py): was `def writeInternalTriggerOccurredEvent(self, element, event: DataReceivedEvent): pass`
- Violated §1.2 (a class-level writer must serialize its instance) and used the **wrong type annotation** (`DataReceivedEvent` instead of `InternalTriggerOccurredEvent`).
- It **is dispatched** by the SWC events writer (arxml_writer.py:2896-2897), while the parser reads the event normally (arxml_parser.py:4471, dispatched via `readSwcInternalBehaviorEvents` tag dispatch).
- Impact: any SWC `INTERNAL-TRIGGER-OCCURRED-EVENT` was silently dropped on write — parse → write → re-parse lost the event.
- **Fix applied**: implemented the writer mirroring the parser and the sibling `writeAsynchronousServerCallReturnsEvent` — element creation → `setRTEEvent` → `EVENT-SOURCE-REF`; annotation corrected to `InternalTriggerOccurredEvent`. The writer test that previously *asserted the empty-output bug* (`assert len(parent) == 0`) now asserts the event and its `EVENT-SOURCE-REF` are emitted, plus a `None` no-op case and the dispatch assertion in `test_writeSwcInternalBehaviorEvents`.

### D2 — Parser `read*` methods that create elements

Rule §1.1: the parser must not create elements. Four readers call `ET.SubElement`:

- `readSdgSdxRefs` ([arxml_parser.py:918](../../src/armodel/parser/arxml_parser.py))
- `readSdgSdxfRefs` ([arxml_parser.py:922](../../src/armodel/parser/arxml_parser.py))
- `readHwPinGroup` ([arxml_parser.py:7718](../../src/armodel/parser/arxml_parser.py))
- `readAbstractCanCommunicationControllerCanControllerAttributes` ([arxml_parser.py:9168](../../src/armodel/parser/arxml_parser.py))

Impact: low today (they build detached scratch elements), but they break the parser-is-read-only invariant and mirror nothing on the writer side.

### D3 — Private method named like a public convention

- `_readVariableAccesses` ([arxml_parser.py:1292](../../src/armodel/parser/arxml_parser.py)) — a `read*`-shaped method hidden behind a `_` prefix. Either rename to `getVariableAccesses` (if it is a normal helper) or restructure; the underscore hides it from the naming-based audits used above.

### D4 — Concrete `getChildElement*/setChildElement*` names colliding with the primitive-helper namespace — FIXED

The abstract bases own the `getChildElementOptional*` / `setChildElementOptional*` namespace (§1.4). Two concrete composite helpers squat in the same `getChildElement*`/`setChildElement*` namespace with a *class-name* suffix instead of following the `get<Name>`/`set<Name>` convention:

- Parser: `getChildElementRxIdentifierRange` ([arxml_parser.py:868](../../src/armodel/parser/arxml_parser.py)), `getChildElementJ1939NodeName` ([arxml_parser.py:877](../../src/armodel/parser/arxml_parser.py))
- Writer: `setChildElementRxIdentifierRange` ([arxml_writer.py:805](../../src/armodel/writer/base/arxml_writer.py)), `setChildElementJ1939NodeName` ([arxml_writer.py:811](../../src/armodel/writer/base/arxml_writer.py))

Should be `getRxIdentifierRange`/`setRxIdentifierRange`, `getJ1939NodeName`/`setJ1939NodeName`.
The helpers now use those names.

### D5 — `setTimeSynchronization` hardcodes its tag — FIXED

- [arxml_writer.py:7185](../../src/armodel/writer/base/arxml_writer.py): `setTimeSynchronization(self, element, sync)` writes a literal `"TIME-SYNCHRONIZATION"` tag, while every sibling composite helper takes the tag as `key` — including its parser counterpart `getTimeSynchronization(element, key)` and its own sibling `setDoIpEntity(element, key, entity)`.
- Impact: signature asymmetry; callers cannot reuse the helper for a differently-keyed element.
- Fixed: `setTimeSynchronization(element, key, sync)` now takes the tag as `key`.

### D6 — Short-name-fragment handling is asymmetric — FIXED

- Writer: `setShortNameFragments(element, key, fragments)` (writer:2342) / `setShortNameFragment` now take the wrapper tag as `key` like every sibling composite helper.
- Parser: `getShortNameFragments(element, key)` (parser:2759) exists and is called by `readReferrable`, replacing the former inline parsing of `SHORT-NAME-FRAGMENTS`.
- Impact: the writer/reader mirror (§1.3) is restored for this member.

### D7 — Minor abstract-base asymmetries — FIXED

- Writer has `setChildElementOptionalNumberValue` ([abstract_arxml_writer.py:85](../../src/armodel/writer/base/abstract_arxml_writer.py)) but the parser has no `getChildElementOptionalNumberValue` (only `...NumericalValue`). One of the two names is superfluous.
- Both sides share the `DataTime` typo (`getChildElementOptionalDataTime` / `setChildElementOptionalDataTime`) — symmetric, but should be `DateTime`.
- Fixed: the unused `setChildElementOptionalNumberValue` helper and the `DataTime` typo are gone.

### D8 — Broken duplicate guards in `create<Name>()` factory methods (model-side, related to §2.3) — FIXED

- The pattern `if short_name not in self.elements` was used in **56 `create<Name>()` factory methods across 13 model files**. `self.elements` is a list of *objects*, so the string-membership test was always true. `addElement`'s internal guard prevented duplicate mappings, but side-lists (e.g. `networkEndpoints`) still received duplicates on repeated create calls (double emission by the writer).
- Additionally, **166 pre-existing type-less guards** `IsElementExists(short_name)` (in `create*`/`_create*` factory methods) were also qualified with the constructed type — a type-less check wrongly *blocks* the legal AUTOSAR case of same short name / different type (per §2.3).
- **Fix applied (three parts):**
  1. Replace the broken test with `IsElementExists(short_name, TYPE)` — **type-qualified**, because AUTOSAR allows the same short name to coexist across *different* element types (per §2.3). A type-less check would wrongly block e.g. an `ISignalTriggering` and a `PduTriggering` both named `X` under the same `EthernetPhysicalChannel`.
  2. Also qualify the paired fallback lookup: `return self.getElement(short_name, TYPE)` — otherwise a same-short-name element of a different type could be returned.
  3. Remove the redundant `if hasattr(new_element, "getShortName"): self.addElement(...)` wrapper (every constructed element is a `Referrable` subclass, so the check was always true) — `addElement` is called directly.
- One of the 56 broken guards lived in a misnamed factory: `NmCluster.readUdpNmNode` (a create-style factory with a `read` prefix; see `arxml_parser_code_review.md` §10). Its guard was fixed; the method name is kept to avoid touching callers — renaming is tracked separately.
- Affected files: CoreTopology.py (12), ResourceConsumption (12), NetworkManagement (6), Implementation.py (7), SystemTemplate/\_\_init\_\_.py (4), InternalBehavior.py (4), ServiceNeeds.py (3), BswBehavior/\_\_init\_\_.py (18), BswOverview/\_\_init\_\_.py (10), SwcInternalBehavior (29+21), PortInterface/\_\_init\_\_.py (10), ECUCParameterDefTemplate (19), and others (FlatMap, CryptoKeySlot, ImplementationDataTypes, EthernetTopology, ServiceInstances, CoreCommunication, EcuInstance, TransportProtocols, Transformer, ModeDeclaration, Timing*, Composition, Datatypes, EndToEndProtection, ImplicitCommunicationBehavior, EcuResourceTemplate, ECUCDescriptionTemplate, Keyword).
- Verified by [test_same_short_name_different_type.py](../../tests/integration_tests/test_same_short_name_different_type.py): an ARXML containing an `I-SIGNAL-TRIGGERING` and a `PDU-TRIGGERING` sharing one short name under one `ETHERNET-PHYSICAL-CHANNEL` survives load -> save -> load; same short name with different types coexist and return distinct instances, same type returns the existing instance, side-lists stay singleton. Full unit suite, lint, and black-check pass.
- **Rule going forward:** every new `create<Name>()` factory method must guard with `IsElementExists(short_name, <ConstructedType>)` and fall back via `getElement(short_name, <ConstructedType>)`; never guard against `self.elements` directly and never wrap `addElement` in a `hasattr(..., "getShortName")` check.

### D9 — Wrong type annotation `ET.SubElement` (writer, §3) — FIXED

- `writeAbstractCanCommunicationControllerCanControllerAttributes` annotated its parameter as `element: ET.SubElement`. `ET.SubElement` is a *function* (a factory for elements), not a type — corrected to `ET.Element`. Cosmetic (annotation only; runtime unaffected).

### Related-but-previously-reported

The dedicated review `arxml_parser_code_review.md` already documents parser-side defects (stub readers, cross-wired names, dead code, etc.); the items above cover only the naming/short-name conventions defined in this document.

## 5. Scan Methodology (for reproducibility)

1. Enumerate `def` methods per file; group by prefix (`read*`/`write*`/`get*`/`set*`/`getChildElement*`/`setChildElement*`/other).
2. Build the static class graph from model sources; `Referrable`-reachability defines the short-name class set.
3. For every short-name-class `read<Name>`/`write<Name>`, walk the transitive `self.read*/get*` (parser) and `self.write*/set*` (writer) call graph; element-level methods that never reach `readIdentifiable`/`readReferrable` (parser) or `writeIdentifiable`/`writeReferrable` (writer) are flagged, then manually triaged as content-level (OK) vs defect.
4. Scan `read*` bodies for `ET.SubElement` and constructions of short-name classes lacking `getShortName`.

## Version-specific reader/writer classes

The model always keeps the union (maximal set) of all supported releases: a class
declares every member from every release and is never split into version subclasses.

`ARXMLParser` is the base reader and carries the default (R23-11) behaviour.
`ARXMLWriter` is abstract: it holds `save()`, `_validateDocument()` and the writer
methods shared across releases. `BaseARXMLWriterLegacy` and `BaseARXMLWriterR4x`
are siblings, both inheriting `ARXMLWriter` directly; the 2.x/3.x legacy writers
live in the first, and the second is currently empty. Release-specific classes override the
same `readXxx` / `writeXxx` method for the members that differ:

- `armodel.parser.arxml_parser_r23_11.ARXMLParserR23_11`
- `armodel.parser.arxml_parser_r4_3_1.ARXMLParserR4_3_1`
- `armodel.writer.legacy.arxml_writer_r2_0.ARXMLWriterR2_0` … `armodel.writer.legacy.arxml_writer_r3_2_3.ARXMLWriterR3_2_3`
- `armodel.writer.r4x.arxml_writer_r4_0_3.ARXMLWriterR4_0_3`
- `armodel.writer.r4x.arxml_writer_r23_11.ARXMLWriterR23_11`
- `armodel.writer.r4x.arxml_writer_r4_3_1.ARXMLWriterR4_3_1`

The release normally comes from the ARXML document's `xsi:schemaLocation` (or `setARRelease()`).
Use the factories:

```python
from armodel.factory import ARXMLParserFactory, ARXMLWriterFactory

document = ARXMLParserFactory.load("input.arxml")   # sniffs xsi:schemaLocation, picks the reader
ARXMLWriterFactory.save("output.arxml", document)   # picks the writer from the document release
```

`ARXMLParserFactory.load()` keeps XSD validation: `_validateARXML` still validates the bytes against the
schema detected from the file. An unknown or missing release falls back to the base
(R23-11) parser and, for writing, `ARXMLWriterFactory` falls back by release order:
at or after R23-11 uses `ARXMLWriterR23_11`, at or after 4.3.1 uses
`ARXMLWriterR4_3_1`, and older releases use `ARXMLWriterR4_0_3`. Legacy 2.x/3.x
documents are validated against the bundled R3.2.3 schema with their namespace
rewritten; schema mismatch errors are reported as warnings because legacy files may
omit optional-in-practice `DEST` attributes. The release/XSD map lives in
`src/armodel/release.py` and covers every release through R26-11; a release that ships
only newer XSDs (no parser/writer override module) is loaded by the base parser and
written by the release-order fallback writer, i.e. the union model minus that
release's own overrides.
At save time, `ARXMLWriter.save()` treats an explicitly set `writer.release` as authoritative: when it differs from the document release, it warns and selects `xsi:schemaLocation` from the writer release so the declared schema matches the writer class's serialization behaviour. Factory-created writers get their release from the document, so normally the two agree.
Spec corpora are discovered from `autosar/<release>/`
(`markdown/`, `pdf/`, `xsd/`), and the bundled validation schemas mirror them under
`src/armodel/validation/schemas/<release>/`.

Use `scripts/compare_xsd_groups.py <GROUP-NAME>` to list the differences between two
release group sequences (the R4.3.1/R23-11 pair by default) before deciding which method
to override. A subclass
method must keep the base method's name and signature so polymorphic dispatch continues
to work.

### Writer hierarchy and where a new method goes

`ARXMLWriter` is abstract and holds `save()`, `_validateDocument()` and every
writer method shared across releases. `BaseARXMLWriterLegacy` and
`BaseARXMLWriterR4x` are siblings below it: the first holds the 13 writer methods
for the legacy classes that exist only in AUTOSAR 2.0–3.2.3 (the ECUC value and
container family, `ModuleConfiguration` and `ConfigReferenceValue`), the second
holds 361 writer methods for classes whose XSD span is 4.0.3 → R26-11 and that are
not on a shared call path. The concrete writers inherit one of the two bases; `ARXMLWriterR4_3_1` and
`ARXMLWriterR23_11` add only overrides that drop members removed by their XSD.

Placement of a new writer method follows the class's XSD span:

- declared only by a 2.x/3.x XSD → `src/armodel/writer/legacy/base_arxml_writer_legacy.py`;
- declared from 4.0.3 through the latest 4.x release (R26-11), absent from 2.x/3.x,
  and not reachable from `ARXMLWriter` or `BaseARXMLWriterLegacy` →
  `src/armodel/writer/r4x/base_arxml_writer_r4x.py`;
- everything else, including shared helpers and classes introduced after 4.0.3 →
  `src/armodel/writer/base/arxml_writer.py`.

Because `ARXMLWriter` is the parent of both sibling bases, a method that `ARXMLWriter`
or `BaseARXMLWriterLegacy` calls (directly or through the dispatch tables in
`writer_dispatch.py`) must stay in `arxml_writer.py`. Writer tests construct
`ARXMLWriterR4_0_3()` or, for a legacy method, an `ARXMLWriterR2_*` or `ARXMLWriterR3_*` leaf.

All 2.x and 3.x releases are registered in `ARXMLWriterFactory`, but their schemas
share one filename, so schema-location sniffing resolves every legacy document to
`3.2.3`; use `setARRelease()` to select an earlier writer explicitly.
