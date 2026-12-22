# Writer implementation review

Review of `src/armodel/writer/` and the code that drives it: `src/armodel/factory.py`, `src/armodel/release.py` and the schema gate in `src/armodel/validation/validator.py`. Reviewed on `main` at `683b59bdf` (2026-12-21). Nothing was changed. Every item marked "reproduced" was run against that commit.

Levels: **Fix** is a defect with a reproduced wrong result, **Consider** is a design or robustness point, **Note** is hygiene.

## Shape of the package

| Class | File | Methods | Role |
|---|---|---:|---|
| `AbstractARXMLWriter` | `base/abstract_arxml_writer.py` | 45 | Options, error reporting, `setChildElementOptional*` helpers, `saveToFile` |
| `ARXMLWriter` | `base/arxml_writer.py` (22,738 lines) | 1,961 | Every class writer; the union of all releases |
| `BaseARXMLWriterLegacy` | `legacy/base_arxml_writer_legacy.py` | 14 | 2.x/3.x ECUC value writers, R3.2.3 shapes |
| `ARXMLWriterR2_0` to `ARXMLWriterR3_2_3` | `legacy/arxml_writer_r*.py` | 0 each, 19 classes | Factory targets only |
| `BaseARXMLWriterR4x` | `r4x/base_arxml_writer_r4x.py` | 0 | Guard only |
| `ARXMLWriterR4_0_3` | `r4x/arxml_writer_r4_0_3.py` | 0 | Factory target, identical to the base |
| `ARXMLWriterR4_3_1` | `r4x/arxml_writer_r4_3_1.py` | 128 | Overrides for members that changed between 4.3.1 and R23-11 |
| `ARXMLWriterR23_11` | `r4x/arxml_writer_r23_11.py` | 23 | Suppresses the members R23-11 marks as removed |

## Summary

| # | Level | Finding |
|---|---|---|
| F1 | Fix | Three element names match no bundled XSD |
| F2 | Fix | The base dispatch calls `writeModuleConfiguration`, which only the legacy branch defines |
| F3 | Fix | The two "XSD file to release" lookups disagree for legacy files |
| F4 | Fix | `unescape_entities=True` writes ill-formed XML when an attribute holds a quote |
| C1 | Consider | Only three release behaviours exist; 16 releases fall back to the oldest R4 class |
| C2 | Consider | `save()` ignores the writer's release |
| C3 | Consider | Legacy documents never pass the schema gate |
| C4 | Consider | Schema location matching uses the whole last token, so a path prefix disables release sniffing and validation |
| C5 | Consider | Unknown option keys are dropped silently |
| C6 | Consider | 301 sequential `isinstance` tests per packageable element |
| N1 to N7 | Note | File size, nominal legacy classes, logging, dead and duplicated code, docs drift, coverage by release, public surface |

## Fix

### F1. Three element names match no bundled XSD

| Model class | Written as | XSD name | Reader | Writer |
|---|---|---|---|---|
| `TcpProps` | `TCP-FIN-WAIT2TIMEOUT` | `TCP-FIN-WAIT-2-TIMEOUT` | `parser/arxml_parser.py:12214` | `writer/base/arxml_writer.py:5531` |
| `IEEE1722TpConfig` | `IEEE-1722-TP-CONNECTION-REF` | `IEE-E-1722-TP-CONNECTION-REF` | `parser/arxml_parser.py:15577` | `writer/base/arxml_writer.py:4517` |
| `DiagnosticServiceInstance` | `SERVICE-CLASS-REF` | Not an element in any release; `DIAGNOSTIC-CUSTOM-SERVICE-INSTANCE` uses `CUSTOM-SERVICE-CLASS-REF` | `parser/arxml_parser.py:12682` | `writer/base/arxml_writer.py:9707` |

Reader and writer share each spelling, so round-trip tests pass. The effects are elsewhere:

- A file written by another tool loses the member on read, because the reader looks for the other name.
- A document that carries the member fails the save-time schema gate (`ValueError` with default options) or is written schema-invalid with `validate: False` or `warning: True`.
- Two spellings are locked in by unit tests: `tests/test_armodel/writer/r4x/test_diagnostic_service_instance.py:54` and `test_writer_ieee_1722_tp_config.py:82`. `TCP-FIN-WAIT2TIMEOUT` has no test.

How this was checked: every string literal the package passes as an element name to `ET.SubElement` or to a `set*` helper, 4,583 distinct names, was compared with the exact `name` set of the 52 bundled schemas. The other 4,580 are declared by at least one schema.

### F2. The base dispatch calls a method only the legacy branch defines

`writeARPackageElementRest` (`writer/base/arxml_writer.py:14949-14950`) handles a `ModuleConfiguration` with `self.writeModuleConfiguration(...)`. That method exists only on `BaseARXMLWriterLegacy`.

Reproduced: load `tests/integration_tests/test_files/Os_ECUC.arxml` (legacy), call `setARRelease("R23-11")` and save through the factory. The result is `AttributeError: 'ARXMLWriterR23_11' object has no attribute 'writeModuleConfiguration'`. Any writer on the R4 branch raises `AttributeError` here instead of reporting through `notImplemented`.

### F3. The two "XSD file to release" lookups disagree for legacy files

| Lookup | Tie-break | Result for `autosar.xsd` |
|---|---|---|
| `release_from_schema_location` (`release.py:58`, `:74`) | Last mapping wins | `3.2.3` |
| `AUTOSAR.setSchemaLocation` (`models/M2/AUTOSARTemplates/AutosarTopLevelStructure/__init__.py:486-489`) | First match wins | `2.0` |

Reproduced: after `load()` of `Os_ECUC.arxml` the sniffer reports `3.2.3`, the document reports `2.0`, and `ARXMLWriterFactory.create_for_document` picks `ARXMLWriterR2_0`. The output is unaffected today because the 19 legacy classes are identical, but the release stored on the document is wrong. One shared lookup would settle it.

### F4. `unescape_entities=True` writes ill-formed XML when an attribute holds a quote

`patch_xml` (`writer/base/abstract_arxml_writer.py:291-293`) replaces `&quot;` and `&apos;` in the whole serialized document, attribute values included. Reproduced: an attribute `NOTE` with the value `say "hi"` is written as `NOTE="say "hi""`, which fails to re-parse.

The option exists because the `minidom` re-serialisation escapes quotes in text content, which `ET.tostring` does not. The replacement should be limited to text.

## Consider

### C1. Only three release behaviours exist; 16 releases fall back to the oldest R4 class

`ARXMLWriterFactory.create` (`factory.py:107-109`) maps every release without a class to `ARXMLWriterR4_0_3`, which adds nothing to the base. That covers 4.1.0 to 4.1.3, 4.2.1, 4.2.2, 4.3.0, 4.4.0, R19-03 to R22-11 and R24-11 to R26-11. The base is the union of all releases, so:

- 4.1.x to 4.3.0 documents are written with R23-11-era shapes, not 4.x ones.
- R24-11 to R26-11 documents do not get the R23-11 removals that an R23-11 document gets.

This was not reproduced with the bundled corpus: 31 of its 32 files save under R23-11, R25-11, R26-11, 4.3.1 and 4.2.2 alike, and the last one is F2. It follows from the class structure. A fallback by release order (at or after R23-11 means `ARXMLWriterR23_11`, at or after 4.3.1 means `ARXMLWriterR4_3_1`) closes both gaps, and the log line "using ARXMLWriterR4_0_3" would stop describing an R25-11 document as 4.0.3.

### C2. `save()` ignores the writer's release

The root shape is chosen from `document.schema_location` alone (`writer/base/arxml_writer.py:11064-11080`). `self.release`, which the factory sets, is never read. A writer and a document of different releases produce output for the document's release without a warning.

### C3. Legacy documents never pass the schema gate

`ARXMLValidator.for_document` (`validation/validator.py:171-178`) returns `None` when the root namespace is `http://autosar.org`, because the bundled 2.x and 3.x schemas carry versioned target namespaces. `_validateDocument` (`writer/base/arxml_writer.py:11034-11059`) then logs "No XSD schema found; validation skipped" and writes anyway. Reproduced with `Os_ECUC.arxml`. The validator docstring calls this deliberate, but it means no 2.x or 3.x output is checked at save time.

### C4. Schema location matching uses the whole last token

`release_from_schema_location` (`release.py:74`) and `ARXMLValidator.detect_schema_info` (`validation/validator.py:128`) both look up `schemaLocation.split()[-1]`. A reference with a path prefix (`./schemas/AUTOSAR_00052.xsd`, a URL, a Windows path) gives release `None` (base parser, a DEBUG message only) and skips validation with the "No XSD schema found" warning. Reproduced for the release lookup with four prefixed forms. Matching the basename fixes both, and the rule would then live in one place instead of three (`AUTOSAR.setSchemaLocation` is the third).

### C5. Unknown option keys are dropped silently

`_processOptions` (`writer/base/abstract_arxml_writer.py:76-83`) copies three known keys and ignores the rest. `{"warn": True}` or `{"validation": False}` keeps the default behaviour without any message.

### C6. 301 sequential `isinstance` tests per packageable element

`writeARPackageElement` and `writeARPackageElementRest` (`writer/base/arxml_writer.py:14391-15003`) test 161 and 140 conditions, `writeDiagnosticElement` (`:15004`) adds 100 more, and one branch dispatches on a class-name prefix (`:14850`). flake8 rates the complexity of the three functions at 162, 143 and 101; 45 functions in the package are above the CI threshold of 10. This is the item deferred as P7 in the 2026-12-05 design review. The order is correct today: no branch is shadowed by an earlier test against one of its base classes.

## Note

- **N1. File size.** `arxml_writer.py` holds one 22,738-line class with 1,961 methods. 374 import statements precede the class, the last one at line 1607. Splitting by template, as `models/` is, would make review and merges smaller.
- **N2. Legacy classes are nominal.** All 19 `ARXMLWriterR2_0` to `ARXMLWriterR3_2_3` classes are empty, so every 2.x and 3.x release is written with the R3.2.3 shapes documented in `BaseARXMLWriterLegacy`. Writer key `3.0.0` has no bundled schema of that revision; `RELEASES` lists `3.0.0` and `4.1.0`, the bundle starts at 3.0.1 and 4.1.1.
- **N3. Logging.** The writer logs to the root logger (`writer/base/abstract_arxml_writer.py:68`) and colours messages with `colorama.Fore` whatever the destination. 472 of its 510 `logger.debug` calls build the message eagerly (`"… %s" % obj.getShortName()`), which runs even when DEBUG is off.
- **N4. Dead and duplicated code.**
  - `import xml.etree.cElementTree`, a deprecated alias, in five files: `abstract_arxml_writer.py:4`, `arxml_writer.py:1`, `legacy/base_arxml_writer_legacy.py:3`, `r4x/arxml_writer_r23_11.py:3`, `r4x/arxml_writer_r4_3_1.py:3`.
  - `saveToFile` branches on `sys.version_info <= (3, 9)` (`abstract_arxml_writer.py:298-301`). Both branches feed `minidom`, which writes its own declaration, and the package supports 3.8 and later only.
  - A commented-out helper kept as a string (`abstract_arxml_writer.py:120-125`).
  - Three places read `Numerical._text` and `_value` directly (`abstract_arxml_writer.py:139-142`, `arxml_writer.py:2517-2518`, `arxml_writer.py:10204-10207`), which is what `Numerical.getText()` already does.
  - `setChildElementOptionalNumerical` (8 call sites) and `setChildElementOptionalNumericalValue` (44 sites, plus 200 through `setChildElementOptionalIntegerValue`) differ only in whether `SHORT-LABEL` is written.
  - Twelve `set*` helpers take no `key` argument and hard-code their tag (`setShortNameFragments`, `setSwValueBlockSizeMults`, `writeEcucMultiplicityConfigurationClasses`, among others), the pattern the conventions doc lists as D5.
- **N5. Docs drift.** `docs/development/parser_writer_conventions.md` was not updated with the `set*` to `write*` rename. D4, D5 and D7 are fixed in the code but still listed as open, and every `writer:NNNN` anchor points elsewhere now (`writePPortComSpec` 1297 is at 18955, `writeCommunicationController` 8897 is at 16427).
- **N6. Coverage by release.** The writer has 6,345 tests, in 958 files under `tests/test_armodel/writer/r4x` and 3 under `legacy`. The whole-file round-trip corpus has 32 files and declares five releases: R21-11 (24 files), 4.0.3 (5), 3.2.3, 4.3.0 and 4.4.0 (1 each). 19 of the 22 writer keys never reach a whole-file round-trip, including `4.3.1` and `R23-11`, the two releases that own override classes.
- **N7. Public surface.** `armodel.writer` exports only `ARXMLWriter` (`writer/__init__.py`), which refuses instantiation. Users reach the concrete classes through `armodel.factory` or the submodules.

Performance is not a concern at the corpus scale: the largest file (1.6 MB) parses in 0.19 s and saves in 0.26 s, of which the `minidom` re-serialisation takes 0.09 s. Larger documents were not measured.

## Checked and fine

- `ruff`, `ty` and Black 24.8.0 are clean on the package.
- The 151 overrides in `ARXMLWriterR4_3_1` and `ARXMLWriterR23_11` keep the base signatures.
- Every element-level writer that creates an element for a short-name class reaches `writeIdentifiable`, the invariant in conventions section 3.1. No violations.
- No `write<Name>` method is annotated with an unrelated class. The only empty writer, `writeDiagnosticConditionGroup`, mirrors an abstract class and a `pass` reader.
- Python 3.8 typing throughout, and no `assert`, `print` or bare `except` in the package.

## Suggested order

1. F1: correct the three names and the two tests that assert them.
2. F2 and F3: report `ModuleConfiguration` through `notImplemented`, and use one lookup for "XSD file to release".
3. C1 and C2: fall back by release order, and warn when the writer and document releases differ.
4. C3: validate legacy documents. This needs a decision on the bundled legacy schemas first.
5. F4, C4, C5 and the notes as one sweep.
