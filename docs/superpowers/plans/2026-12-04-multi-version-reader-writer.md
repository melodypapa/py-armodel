# Multi-Version Reader/Writer Compatibility (R4.3.1 + R23-11) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Support AUTOSAR R4.3.1 and R23-11 with version-specific reader/writer subclasses selected by a factory from the version declared inside the ARXML file itself. The model always keeps the union (maximal set) of all releases, and XSD validation stays enabled end to end.

**Architecture:** The model class holds every member from every release (`DiagnosticEventNeeds` is the union). `ARXMLParser` / `ARXMLWriter` are the base classes with today's R23-11 behaviour (Template Method). `ARXMLParserR23_11` / `ARXMLParserR4_3_1` and `ARXMLWriterR23_11` / `ARXMLWriterR4_3_1` override the same `readXxx` / `writeXxx` method for the differences. A Simple Factory sniffs the ARXML root's `xsi:schemaLocation` (never a caller-supplied release), maps it to a release, and instantiates the matching class. `load()` / `save()` facades keep XSD validation exactly where it is today.

**Tech Stack:** Python 3.8+ (`typing.Optional`/`typing.List`, no `X | None`), `xml.etree`, pytest, uv, Black 200 cols, ruff + mypy.

---

## Design Patterns

- **Template Method** — the base reader/writer define the `load`/`save` skeleton and common `readXxx`/`writeXxx`; version subclasses override only the differing steps (no method renames).
- **Simple Factory** — `ARXMLParserFactory` / `ARXMLWriterFactory` own the `release -> class` table and are the only place new releases are registered.
- **Facade** — `armodel.arxml_io.load()` / `save()` hide sniffing, factory selection, and validation from callers.
- **Fallback Object** — an unknown or absent release falls back to the base class (R23-11 behaviour) instead of failing.

Not used: Strategy (the differences are inheritance-shaped), Chain of Responsibility (validation already reports all errors), post-write XSD filtering.

## Why No Method Renames

`readARPackage` calls `self.readDiagnosticEventNeeds(...)`, so a subclass that defines `readDiagnosticEventNeeds` is used automatically. The same holds for the writer. A `readDiagnosticEventNeedsR4_3_1` name would need a dispatch table and break that polymorphism.

## Scope And Non-Goals

In scope:
- XSD group comparison utility to locate deviations.
- Central release/XSD mapping + document release storage.
- Add the R4.3.1-only members to the union model `DiagnosticEventNeeds`.
- Reader/writer version subclasses.
- Factories that read the release from the ARXML file, and `load()` / `save()` facades.
- Preserve XSD validation in both directions.
- Class-level pilot: the R4.3.1 writer must not emit `SIGNAL-SERVICE-TRANSLATION-PROPS-SET`.

Non-goals:
- Splitting model classes by release.
- Accepting a caller-supplied release for parsing.
- XML tag renames between releases (none in the pilots).
- Covering every differing class at once; this plan establishes the pattern.

## Current-State Evidence

- `ARXMLParser` class: `src/armodel/parser/arxml_parser.py:2353`. `readDiagnosticEventNeeds` at `4568-4579`.
- `ARXMLWriter` class: `src/armodel/writer/arxml_writer.py:2047`. `writeDiagnosticEventNeeds` at `7804-7822`.
- `_validateARXML` (`arxml_parser.py:22616-22635`) validates the bytes against the XSD detected from the file, and raises `ValueError` unless `options={"warning": True}`.
- `ARXMLValidator.for_document` (`src/armodel/validation/validator.py:144-151`) detects the schema from the document; validation is independent of any stored release.
- `AbstractAUTOSAR.setARRelease` only derives `schema_location`; there is no getter and no stored release (`AutosarTopLevelStructure/__init__.py:483-491`).
- The parser stores the file's `schemaLocation` but not the release (`abstract_arxml_parser.py:660-665`).
- `DiagnosticEventNeeds` (`ServiceNeeds.py:1751`) has the R23-11 members but not the R4.3.1-only `considerPtoStatus` / `dtcKind`.
- R4.3.1 `DIAGNOSTIC-EVENT-NEEDS` order: `CONSIDER-PTO-STATUS, DEFERRING-FID-REFS, DIAG-EVENT-DEBOUNCE-ALGORITHM, DTC-KIND, DTC-NUMBER, INHIBITING-FID-REF, INHIBITING-SECONDARY-FID-REFS, OBD-DTC-NUMBER, REPORT-BEHAVIOR, UDS-DTC-NUMBER`.
- R23-11 order: `DEFERRING-FID-REFS, DIAG-EVENT-DEBOUNCE-ALGORITHM, INHIBITING-FID-REF, INHIBITING-SECONDARY-FID-REFS, PRESTORED-FREEZEFRAME-STORED-IN-NVM, UDS-DTC-NUMBER, USES-MONITOR-DATA`.

## File Structure

Create:
- `scripts/compare_xsd_groups.py` — prints group sequences and deviations for R4.3.1 / R23-11.
- `tests/test_scripts/test_compare_xsd_groups.py`.
- `src/armodel/release.py` — release order, release/XSD mapping, schema-location parsing.
- `tests/test_armodel/test_release.py`.
- `src/armodel/parser/arxml_parser_r23_11.py`, `src/armodel/parser/arxml_parser_r4_3_1.py`.
- `src/armodel/writer/arxml_writer_r23_11.py`, `src/armodel/writer/arxml_writer_r4_3_1.py`.
- `src/armodel/arxml_io.py` — parser/writer factories, file sniffing, `load()`/`save()` facade.
- `tests/test_armodel/test_arxml_io.py`.
- `tests/test_armodel/parser/test_arxml_parser_versioning.py`.
- `tests/test_armodel/writer/test_writer_versioning.py`.
- `tests/test_armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/test_AUTOSAR_release.py`.

Modify:
- `src/armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/__init__.py` — stored release + `getARRelease()` + `setSchemaLocation()`.
- `src/armodel/parser/abstract_arxml_parser.py:660-665` — route `schemaLocation` through `setSchemaLocation`.
- `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py` — add the two R4.3.1-only members to the union model.
- `tests/test_armodel/models/M2/AUTOSARTemplates/CommonStructure/test_ServiceNeeds.py`.
- `docs/development/parser_writer_conventions.md`.

---

### Task 1: XSD Group Deviation Utility

**Files:**
- Create: `scripts/compare_xsd_groups.py`
- Test: `tests/test_scripts/test_compare_xsd_groups.py`

- [ ] **Step 1: Write the failing test**

```python
"""Tests for the XSD group comparison utility."""

from pathlib import Path

from scripts.compare_xsd_groups import RELEASE_XSDS, group_sequence

REPO_ROOT = Path(__file__).parents[2]


def test_pilot_group_deviations():
    r4_3_1 = group_sequence(REPO_ROOT / RELEASE_XSDS["4.3.1"], "DIAGNOSTIC-EVENT-NEEDS")
    r23_11 = group_sequence(REPO_ROOT / RELEASE_XSDS["R23-11"], "DIAGNOSTIC-EVENT-NEEDS")

    assert "CONSIDER-PTO-STATUS" in r4_3_1
    assert "CONSIDER-PTO-STATUS" not in r23_11
    assert "DTC-KIND" in r4_3_1
    assert "DTC-KIND" not in r23_11
    assert "PRESTORED-FREEZEFRAME-STORED-IN-NVM" in r23_11
    assert "PRESTORED-FREEZEFRAME-STORED-IN-NVM" not in r4_3_1
    assert "USES-MONITOR-DATA" in r23_11
    assert "USES-MONITOR-DATA" not in r4_3_1


def test_unknown_group_returns_empty_sequence():
    assert group_sequence(REPO_ROOT / RELEASE_XSDS["R23-11"], "NO-SUCH-GROUP") == []
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `PYTHONPATH=. uv run pytest tests/test_scripts/test_compare_xsd_groups.py -q`
Expected: FAIL with `ModuleNotFoundError: No module named 'scripts.compare_xsd_groups'`.

- [ ] **Step 3: Write the utility**

```python
"""Print and compare an AUTOSAR XSD group sequence between two releases."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List

XSD_NS = "{http://www.w3.org/2001/XMLSchema}"

RELEASE_XSDS: Dict[str, str] = {
    "4.3.1": "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd",
    "R23-11": "autosar/R23-11/xsd/AUTOSAR_00052.xsd",
}


def group_sequence(xsd_path: Path, group_name: str) -> List[str]:
    """Returns the child element names of `group_name` in schema order."""
    root = ET.parse(str(xsd_path)).getroot()
    for group in root.iter(XSD_NS + "group"):
        if group.get("name") != group_name:
            continue
        sequence = group.find(XSD_NS + "sequence")
        if sequence is None:
            return []
        return [element.get("name", "") for element in sequence.findall(XSD_NS + "element")]
    return []


def main(argv: List[str]) -> int:
    if len(argv) != 2:
        print("usage: python scripts/compare_xsd_groups.py <GROUP-NAME>")
        return 2
    group_name = argv[1]
    sequences = {release: group_sequence(Path(path), group_name) for release, path in RELEASE_XSDS.items()}
    for release, sequence in sequences.items():
        print("%s: %s" % (release, sequence))
    only_r4_3_1 = [name for name in sequences["4.3.1"] if name not in sequences["R23-11"]]
    only_r23_11 = [name for name in sequences["R23-11"] if name not in sequences["4.3.1"]]
    print("only in 4.3.1: %s" % only_r4_3_1)
    print("only in R23-11: %s" % only_r23_11)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

- [ ] **Step 4: Run the test and the script**

Run:
```bash
PYTHONPATH=. uv run pytest tests/test_scripts/test_compare_xsd_groups.py -q
uv run python scripts/compare_xsd_groups.py DIAGNOSTIC-EVENT-NEEDS
```
Expected: `2 passed`; the script prints `only in 4.3.1: ['CONSIDER-PTO-STATUS', 'DTC-KIND', ...]` and `only in R23-11: ['PRESTORED-FREEZEFRAME-STORED-IN-NVM', 'USES-MONITOR-DATA']`.

- [ ] **Step 5: Commit**

```bash
git add scripts/compare_xsd_groups.py tests/test_scripts/test_compare_xsd_groups.py
git commit -m "feat: add XSD group deviation comparison script"
```

---

### Task 2: Central Release Mapping And Document Release API

Parsing must use the version inside the ARXML, so the release must be derivable from the document and stored on it for the writer.

**Files:**
- Create: `src/armodel/release.py`
- Test: `tests/test_armodel/test_release.py`
- Modify: `src/armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/__init__.py:151-170, 236-241, 483-491`
- Modify: `src/armodel/parser/abstract_arxml_parser.py:660-665`
- Test: `tests/test_armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/test_AUTOSAR_release.py`

- [ ] **Step 1: Write the failing release tests**

Create `tests/test_armodel/test_release.py`:

```python
"""Tests for the central AUTOSAR release mapping."""

import pytest

from armodel.release import RELEASE_XSD_MAPPINGS, release_from_schema_location, release_index


def test_r4_3_1_precedes_r23_11():
    assert release_index("4.3.1") < release_index("R23-11")


def test_unknown_release_raises():
    with pytest.raises(ValueError):
        release_index("R99-99")


def test_schema_location_maps_back_to_release():
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd") == "4.3.1"
    assert release_from_schema_location("http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd") == "R23-11"


def test_unknown_or_missing_schema_location_returns_none():
    assert release_from_schema_location("http://autosar.org/schema/r4.0 UNKNOWN.xsd") is None
    assert release_from_schema_location(None) is None


def test_mapping_matches_known_xsd_names():
    assert RELEASE_XSD_MAPPINGS["4.3.1"] == "AUTOSAR_00044.xsd"
    assert RELEASE_XSD_MAPPINGS["R23-11"] == "AUTOSAR_00052.xsd"
```

Create `tests/test_armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/test_AUTOSAR_release.py`:

```python
"""Tests for the document AUTOSAR release API."""

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser

R4_3_1_DOC = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd">
  <AR-PACKAGES/>
</AUTOSAR>
"""


def test_setARRelease_stores_and_exposes_release():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.3.1")
    assert document.getARRelease() == "4.3.1"
    assert document.schema_location == "http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd"


def test_setSchemaLocation_derives_release():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setSchemaLocation("http://autosar.org/schema/r4.0 AUTOSAR_00052.xsd")
    assert document.getARRelease() == "R23-11"


def test_clear_resets_release():
    document = AUTOSAR.getInstance()
    document.setARRelease("R23-11")
    document.clear()
    assert document.getARRelease() is None


def test_parser_records_release_from_document_schema_location(tmp_path):
    path = tmp_path / "r4_3_1.arxml"
    path.write_text(R4_3_1_DOC, encoding="utf-8")
    document = AUTOSAR.getInstance()
    document.clear()
    parser = ARXMLParser(options={"validate": False})
    parser.load(str(path), document)
    assert document.getARRelease() == "4.3.1"
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_armodel/test_release.py tests/test_armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/test_AUTOSAR_release.py -q`
Expected: FAIL with `ModuleNotFoundError: No module named 'armodel.release'`.

- [ ] **Step 3: Create the central release module**

```python
"""AUTOSAR release ordering and release/XSD mapping."""

from typing import Dict, Optional, Tuple

RELEASE_XSD_MAPPINGS: Dict[str, str] = {
    "3.2.3": "autosar.xsd",
    "4.0.3": "AUTOSAR_4-0-3.xsd",
    "4.1.0": "AUTOSAR_4-1-0.xsd",
    "4.1.1": "AUTOSAR_4-1-1.xsd",
    "4.1.2": "AUTOSAR_4-1-2.xsd",
    "4.1.3": "AUTOSAR_4-1-3.xsd",
    "4.2.1": "AUTOSAR_4-2-1.xsd",
    "4.2.2": "AUTOSAR_4-2-2.xsd",
    "4.3.0": "AUTOSAR_00043.xsd",
    "4.3.1": "AUTOSAR_00044.xsd",
    "4.4.0": "AUTOSAR_00046.xsd",
    "R19-11": "AUTOSAR_00048.xsd",
    "R20-11": "AUTOSAR_00049.xsd",
    "R21-11": "AUTOSAR_00050.xsd",
    "R22-11": "AUTOSAR_00051.xsd",
    "R23-11": "AUTOSAR_00052.xsd",
    "R24-11": "AUTOSAR_00053.xsd",
    "R25-11": "AUTOSAR_00054_COMPACT.xsd",
}

RELEASES: Tuple[str, ...] = tuple(RELEASE_XSD_MAPPINGS.keys())
_RELEASE_INDEX: Dict[str, int] = {release: index for index, release in enumerate(RELEASES)}
_XSD_TO_RELEASE: Dict[str, str] = {xsd.lower(): release for release, xsd in RELEASE_XSD_MAPPINGS.items()}


def release_index(release: str) -> int:
    try:
        return _RELEASE_INDEX[release]
    except KeyError:
        raise ValueError("unknown AUTOSAR release <%s>" % release)


def release_from_schema_location(schema_location: Optional[str]) -> Optional[str]:
    if not schema_location:
        return None
    tokens = schema_location.split()
    if not tokens:
        return None
    return _XSD_TO_RELEASE.get(tokens[-1].lower())
```

- [ ] **Step 4: Store the release on the document**

In `AutosarTopLevelStructure/__init__.py`, import the central mapping and use it in `__init__`:

```python
from armodel.release import RELEASE_XSD_MAPPINGS
```

```python
        self.release_xsd_mappings: Dict[str, str] = dict(RELEASE_XSD_MAPPINGS)
```

In `clear()`, add the release reset next to `schema_location`:

```python
        self.schema_location: Optional[str] = None
        self.ar_release: Optional[str] = None
```

Replace `setARRelease` with the getter/setter pair:

```python
    def getARRelease(self) -> Optional[str]:
        """Returns the AUTOSAR release selected for this document, if any."""
        return self.ar_release

    def setARRelease(self, release: str):
        if release not in self.release_xsd_mappings:
            raise ValueError("invalid AUTOSAR Release <%s>" % release)
        self.ar_release = release
        if release == "3.2.3":
            self.schema_location = "http://autosar.org %s" % self.release_xsd_mappings[release]
        else:
            self.schema_location = "http://autosar.org/schema/r4.0 %s" % self.release_xsd_mappings[release]
        return self

    def setSchemaLocation(self, schema_location: Optional[str]):
        """Stores the document schema location and derives the release from the XSD filename."""
        self.schema_location = schema_location
        if schema_location is None:
            return self
        tokens = schema_location.split()
        if not tokens:
            return self
        filename = tokens[-1].lower()
        for release, xsd in self.release_xsd_mappings.items():
            if xsd.lower() == filename:
                self.ar_release = release
                break
        return self
```

In `abstract_arxml_parser.py` `getAUTOSARInfo`, route through the new setter:

```python
    def getAUTOSARInfo(self, element: ET.Element, document: AUTOSAR):
        key = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"
        if key in element.attrib:
            document.setSchemaLocation(element.attrib[key])

        self.logger.debug("schemaLocation %s" % document.schema_location)
```

- [ ] **Step 5: Run the tests to verify they pass**

Run: `uv run pytest tests/test_armodel/test_release.py tests/test_armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/test_AUTOSAR_release.py -q`
Expected: `9 passed`.

- [ ] **Step 6: Commit**

```bash
git add src/armodel/release.py src/armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/__init__.py src/armodel/parser/abstract_arxml_parser.py tests/test_armodel/test_release.py tests/test_armodel/models/M2/AUTOSARTemplates/AutosarTopLevelStructure/test_AUTOSAR_release.py
git commit -m "feat: derive and store the AUTOSAR release from the document"
```

---

### Task 3: Add The R4.3.1-Only Members To The Union Model

The model is never split. `DiagnosticEventNeeds` keeps the R23-11 members and gains the two R4.3.1-only members.

**Files:**
- Modify: `src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py:1751`
- Test: `tests/test_armodel/models/M2/AUTOSARTemplates/CommonStructure/test_ServiceNeeds.py`

- [ ] **Step 1: Write the failing tests**

Append to `tests/test_armodel/models/M2/AUTOSARTemplates/CommonStructure/test_ServiceNeeds.py`:

```python
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum


def test_union_model_has_r4_3_1_and_r23_11_members():
    assert hasattr(DiagnosticEventNeeds, "getConsiderPtoStatus")
    assert hasattr(DiagnosticEventNeeds, "getDtcKind")
    assert hasattr(DiagnosticEventNeeds, "getPrestoredFreezeframeStoredInNvm")
    assert hasattr(DiagnosticEventNeeds, "getUsesMonitorData")


def test_r4_3_1_members_keep_none_as_no_op():
    parent = AUTOSAR.getInstance().createARPackage("Pkg")
    needs = DiagnosticEventNeeds(parent, "Needs")
    assert needs.getConsiderPtoStatus() is None
    needs.setConsiderPtoStatus(Boolean().setValue(True))
    assert needs.getConsiderPtoStatus().getValue() is True
    needs.setConsiderPtoStatus(None)
    assert needs.getConsiderPtoStatus().getValue() is True

    needs.setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
    assert needs.getDtcKind().getValue() == DtcKindEnum.EMISSION_RELATED_DTC
    needs.setDtcKind(None)
    assert needs.getDtcKind().getValue() == DtcKindEnum.EMISSION_RELATED_DTC
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_armodel/models/M2/AUTOSARTemplates/CommonStructure/test_ServiceNeeds.py -k "union_model or r4_3_1_members" -q`
Expected: FAIL with `AttributeError: type object 'DiagnosticEventNeeds' has no attribute 'getConsiderPtoStatus'`.

- [ ] **Step 3: Add the members to the union model**

In `ServiceNeeds.py`, add the fields to `DiagnosticEventNeeds.__init__` in spec order (leave the existing R23-11 fields untouched):

```python
        # PTO (Power Take Off) has an impact on the respective emission-related event (OBD). This information shall be provided by SW-C description in order to consider the PTO relevance e.g. for readiness (PID $01) computation. For events with dtcKind set to 'nonEmmissionRelatedDtc' this attribute is typically false.
        # R4.3.1 only; not part of the R23-11 table.
        self.considerPtoStatus: Optional[Boolean] = None

        self.deferringFidRefs: List[RefType] = []

        self.diagEventDebounceAlgorithm: Optional[DiagEventDebounceAlgorithm] = None

        # This attribute indicates the kind of the diagnostic monitor according to the SWS Diagnostic Event Manger. This attribute applies for the UDS diagnostics use case.
        # R4.3.1 only; not part of the R23-11 table.
        self.dtcKind: Optional[DtcKindEnum] = None
```

Add the four accessors before `getDeferringFidRefs`:

```python
    def getConsiderPtoStatus(self) -> Optional[Boolean]:
        """PTO (Power Take Off) has an impact on the respective emission-related event (OBD). This information shall be provided by SW-C description in order to consider the PTO relevance e.g. for readiness (PID $01) computation. For events with dtcKind set to 'nonEmmissionRelatedDtc' this attribute is typically false. R4.3.1 only."""
        return self.considerPtoStatus

    def setConsiderPtoStatus(self, value: Optional[Boolean]) -> "DiagnosticEventNeeds":
        """PTO (Power Take Off) has an impact on the respective emission-related event (OBD). This information shall be provided by SW-C description in order to consider the PTO relevance e.g. for readiness (PID $01) computation. For events with dtcKind set to 'nonEmmissionRelatedDtc' this attribute is typically false. R4.3.1 only."""
        if value is not None:
            self.considerPtoStatus = value
        return self

    def getDtcKind(self) -> Optional[DtcKindEnum]:
        """This attribute indicates the kind of the diagnostic monitor according to the SWS Diagnostic Event Manger. This attribute applies for the UDS diagnostics use case. R4.3.1 only."""
        return self.dtcKind

    def setDtcKind(self, value: Optional[DtcKindEnum]) -> "DiagnosticEventNeeds":
        """This attribute indicates the kind of the diagnostic monitor according to the SWS Diagnostic Event Manger. This attribute applies for the UDS diagnostics use case. R4.3.1 only."""
        if value is not None:
            self.dtcKind = value
        return self
```

Add the checklist rows to `DiagnosticEventNeeds`:

```python
    # [x] getConsiderPtoStatus       [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setConsiderPtoStatus       [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] getDtcKind                 [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setDtcKind                 [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/test_armodel/models/M2/AUTOSARTemplates/CommonStructure/test_ServiceNeeds.py -q`
Expected: all pass (the existing R23-11 accessor tests are untouched).

- [ ] **Step 5: Commit**

```bash
git add src/armodel/models/M2/AUTOSARTemplates/CommonStructure/ServiceNeeds.py tests/test_armodel/models/M2/AUTOSARTemplates/CommonStructure/test_ServiceNeeds.py
git commit -m "feat: keep DiagnosticEventNeeds as the union model with R4.3.1 members"
```

---

### Task 4: Reader Subclasses

**Files:**
- Create: `src/armodel/parser/arxml_parser_r23_11.py`
- Create: `src/armodel/parser/arxml_parser_r4_3_1.py`
- Test: `tests/test_armodel/parser/test_arxml_parser_versioning.py`

- [ ] **Step 1: Write the failing tests**

Create `tests/test_armodel/parser/test_arxml_parser_versioning.py`:

```python
"""Tests for version-specific reader subclasses."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11

R4_3_1_XML = """<DIAGNOSTIC-EVENT-NEEDS>
  <SHORT-NAME>Needs</SHORT-NAME>
  <CONSIDER-PTO-STATUS>true</CONSIDER-PTO-STATUS>
  <DTC-KIND>EMISSION-RELATED-DTC</DTC-KIND>
</DIAGNOSTIC-EVENT-NEEDS>"""

R23_11_XML = """<DIAGNOSTIC-EVENT-NEEDS>
  <SHORT-NAME>Needs</SHORT-NAME>
  <PRESTORED-FREEZEFRAME-STORED-IN-NVM>true</PRESTORED-FREEZEFRAME-STORED-IN-NVM>
  <USES-MONITOR-DATA>false</USES-MONITOR-DATA>
</DIAGNOSTIC-EVENT-NEEDS>"""


def _needs():
    document = AUTOSAR.getInstance()
    document.clear()
    return DiagnosticEventNeeds(document.createARPackage("Pkg"), "Needs")


def test_r4_3_1_parser_reads_r4_3_1_members():
    parser = ARXMLParserR4_3_1(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R4_3_1_XML), needs)
    assert needs.getConsiderPtoStatus().getValue() is True
    assert needs.getDtcKind().getValue() == DtcKindEnum.EMISSION_RELATED_DTC


def test_r23_11_parser_reads_r23_11_members():
    parser = ARXMLParserR23_11(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R23_11_XML), needs)
    assert needs.getPrestoredFreezeframeStoredInNvm().getValue() is True
    assert needs.getUsesMonitorData().getValue() is False


def test_base_parser_remains_r23_11():
    parser = ARXMLParser(options={"validate": False})
    needs = _needs()
    parser.readDiagnosticEventNeeds(ET.fromstring(R23_11_XML), needs)
    assert needs.getUsesMonitorData().getValue() is False
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_armodel/parser/test_arxml_parser_versioning.py -q`
Expected: FAIL with `ModuleNotFoundError: No module named 'armodel.parser.arxml_parser_r4_3_1'`.

- [ ] **Step 3: Create the two version parser classes**

`src/armodel/parser/arxml_parser_r23_11.py`:

```python
"""AUTOSAR R23-11 reader."""

from armodel.parser.arxml_parser import ARXMLParser


class ARXMLParserR23_11(ARXMLParser):
    """Reader for AUTOSAR R23-11.

    The base class already implements the R23-11 behaviour; this class exists so the
    factory can select the release explicitly and host future R23-11-only overrides.
    """
```

`src/armodel/parser/arxml_parser_r4_3_1.py`:

```python
"""AUTOSAR R4.3.1 reader."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.parser.arxml_parser import ARXMLParser, DTC_KIND_XML_MAP


class ARXMLParserR4_3_1(ARXMLParser):
    """Reader for AUTOSAR R4.3.1."""

    def readDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        super().readDiagnosticEventNeeds(element, needs)
        needs.setConsiderPtoStatus(self.getChildElementOptionalBooleanValue(element, "CONSIDER-PTO-STATUS"))
        needs.setDtcKind(self._readEnumToken(element, "DTC-KIND", DtcKindEnum, DTC_KIND_XML_MAP))
```

The union model lets `super()` read the R23-11 members; in an R4.3.1 document those tags are absent, so the setters receive `None` and leave the fields unchanged.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/test_armodel/parser/test_arxml_parser_versioning.py -q`
Expected: `3 passed`.

- [ ] **Step 5: Commit**

```bash
git add src/armodel/parser/arxml_parser_r23_11.py src/armodel/parser/arxml_parser_r4_3_1.py tests/test_armodel/parser/test_arxml_parser_versioning.py
git commit -m "feat: add R4.3.1 and R23-11 reader subclasses"
```

---

### Task 5: Writer Subclasses

**Files:**
- Create: `src/armodel/writer/arxml_writer_r23_11.py`
- Create: `src/armodel/writer/arxml_writer_r4_3_1.py`
- Test: `tests/test_armodel/writer/test_writer_versioning.py`

- [ ] **Step 1: Write the failing tests**

Create `tests/test_armodel/writer/test_writer_versioning.py`:

```python
"""Tests for version-specific writer subclasses."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11


def _needs():
    document = AUTOSAR.getInstance()
    document.clear()
    needs = DiagnosticEventNeeds(document.createARPackage("Pkg"), "Needs")
    needs.setConsiderPtoStatus(Boolean().setValue(True))
    needs.setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
    needs.setPrestoredFreezeframeStoredInNvm(Boolean().setValue(True))
    needs.setUdsDtcNumber(PositiveInteger().setValue(1))
    needs.setUsesMonitorData(Boolean().setValue(False))
    return needs


def test_r4_3_1_writer_emits_legacy_members_in_r4_3_1_order():
    writer = ARXMLWriterR4_3_1(options={"validate": False})
    parent = ET.Element("PARENT")
    writer.writeDiagnosticEventNeeds(parent, _needs())
    child = parent.find("DIAGNOSTIC-EVENT-NEEDS")
    assert [element.tag for element in child] == ["CONSIDER-PTO-STATUS", "DTC-KIND", "UDS-DTC-NUMBER"]


def test_r23_11_writer_emits_new_members_in_r23_11_order():
    writer = ARXMLWriterR23_11(options={"validate": False})
    parent = ET.Element("PARENT")
    writer.writeDiagnosticEventNeeds(parent, _needs())
    child = parent.find("DIAGNOSTIC-EVENT-NEEDS")
    assert [element.tag for element in child] == [
        "PRESTORED-FREEZEFRAME-STORED-IN-NVM",
        "UDS-DTC-NUMBER",
        "USES-MONITOR-DATA",
    ]
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_armodel/writer/test_writer_versioning.py -q`
Expected: FAIL with `ModuleNotFoundError: No module named 'armodel.writer.arxml_writer_r4_3_1'`.

- [ ] **Step 3: Create the two version writer classes**

`src/armodel/writer/arxml_writer_r23_11.py`:

```python
"""AUTOSAR R23-11 writer."""

from armodel.writer.arxml_writer import ARXMLWriter


class ARXMLWriterR23_11(ARXMLWriter):
    """Writer for AUTOSAR R23-11.

    The base class already implements the R23-11 behaviour; this class exists so the
    factory can select the release explicitly and host future R23-11-only overrides.
    """
```

`src/armodel/writer/arxml_writer_r4_3_1.py`:

```python
"""AUTOSAR R4.3.1 writer."""

import xml.etree.cElementTree as ET
from typing import cast

from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.parser.arxml_parser import DTC_KIND_XML_MAP
from armodel.writer.arxml_writer import ARXMLWriter


class ARXMLWriterR4_3_1(ARXMLWriter):
    """Writer for AUTOSAR R4.3.1."""

    def writeDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "CONSIDER-PTO-STATUS", needs.getConsiderPtoStatus())
        refs = needs.getDeferringFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "DEFERRING-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "DEFERRING-FID-REF", ref)
        self.writeDiagEventDebounceAlgorithm(child_element, needs)
        self._writeEnumToken(child_element, "DTC-KIND", needs.getDtcKind(), DTC_KIND_XML_MAP)
        self.setChildElementOptionalRefType(child_element, "INHIBITING-FID-REF", needs.getInhibitingFidRef())
        refs = needs.getInhibitingSecondaryFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "INHIBITING-SECONDARY-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "INHIBITING-SECONDARY-FID-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/test_armodel/writer/test_writer_versioning.py -q`
Expected: `2 passed`.

- [ ] **Step 5: Commit**

```bash
git add src/armodel/writer/arxml_writer_r23_11.py src/armodel/writer/arxml_writer_r4_3_1.py tests/test_armodel/writer/test_writer_versioning.py
git commit -m "feat: add R4.3.1 and R23-11 writer subclasses"
```

---

### Task 6: Parser/Writer Factories That Read The Version From The ARXML

**Files:**
- Create: `src/armodel/arxml_io.py`
- Test: `tests/test_armodel/test_arxml_io.py`

- [ ] **Step 1: Write the failing tests**

```python
"""Tests for release sniffing, factories and the load/save facade."""

import pytest

from armodel.arxml_io import ARXMLParserFactory, ARXMLWriterFactory, load, sniff_release
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1

VALID_R4_3_1 = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd">
  <AR-PACKAGES/>
</AUTOSAR>
"""

INVALID_R4_3_1 = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd">
  <AR-PACKAGES><BOGUS/></AR-PACKAGES>
</AUTOSAR>
"""


def _write(tmp_path, name, content):
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")
    return path


def test_sniff_release_reads_the_schema_location(tmp_path):
    assert sniff_release(str(_write(tmp_path, "a.arxml", VALID_R4_3_1))) == "4.3.1"


def test_factory_selects_by_release_with_base_fallback():
    assert isinstance(ARXMLParserFactory.create("4.3.1"), ARXMLParserR4_3_1)
    assert isinstance(ARXMLParserFactory.create("R23-11"), ARXMLParserR23_11)
    assert type(ARXMLParserFactory.create(None)) is ARXMLParser


def test_factory_selects_from_the_file(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    assert isinstance(ARXMLParserFactory.create_from_file(path), ARXMLParserR4_3_1)


def test_facade_load_records_release_and_writer_matches(tmp_path):
    path = str(_write(tmp_path, "a.arxml", VALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    load(path, document)
    assert document.getARRelease() == "4.3.1"
    assert isinstance(ARXMLWriterFactory.create_for_document(document), ARXMLWriterR4_3_1)


def test_load_keeps_xsd_validation(tmp_path):
    path = str(_write(tmp_path, "bad.arxml", INVALID_R4_3_1))
    document = AUTOSAR.getInstance()
    document.clear()
    with pytest.raises(ValueError, match="failed schema validation"):
        load(path, document)
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_armodel/test_arxml_io.py -q`
Expected: FAIL with `ModuleNotFoundError: No module named 'armodel.arxml_io'`.

- [ ] **Step 3: Implement the factories and facade**

```python
"""Release-aware factory and facade for ARXML reading and writing."""

import xml.etree.ElementTree as ET
from typing import Dict, Optional, Type

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.release import release_from_schema_location
from armodel.writer.arxml_writer import ARXMLWriter
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1

XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"

_PARSERS: Dict[str, Type[ARXMLParser]] = {
    "4.3.1": ARXMLParserR4_3_1,
    "R23-11": ARXMLParserR23_11,
}

_WRITERS: Dict[str, Type[ARXMLWriter]] = {
    "4.3.1": ARXMLWriterR4_3_1,
    "R23-11": ARXMLWriterR23_11,
}


def sniff_release(filename: str) -> Optional[str]:
    """Reads the release from the document's own xsi:schemaLocation."""
    for _, element in ET.iterparse(filename, events=("start",)):
        local_name = element.tag.rsplit("}", 1)[-1]
        if local_name != "AUTOSAR":
            break
        return release_from_schema_location(element.get(XSI_SCHEMA_LOCATION))
    return None


class ARXMLParserFactory(object):
    """Simple factory: release -> reader class, base class as fallback."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLParser:
        parser_class = _PARSERS.get(release or "", ARXMLParser)
        return parser_class(options)

    @classmethod
    def create_from_file(cls, filename: str, options: Optional[Dict] = None) -> ARXMLParser:
        return cls.create(sniff_release(filename), options)


class ARXMLWriterFactory(object):
    """Simple factory: document release -> writer class, base class as fallback."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLWriter:
        writer_class = _WRITERS.get(release or "", ARXMLWriter)
        return writer_class(options)

    @classmethod
    def create_for_document(cls, document: AUTOSAR, options: Optional[Dict] = None) -> ARXMLWriter:
        release = document.getARRelease() or release_from_schema_location(document.schema_location)
        return cls.create(release, options)


def load(filename: str, document: Optional[AUTOSAR] = None, options: Optional[Dict] = None) -> AUTOSAR:
    """Loads an ARXML with the reader matching the version declared in the file."""
    target = document if document is not None else AUTOSAR.getInstance()
    ARXMLParserFactory.create_from_file(filename, options).load(filename, target)
    return target


def save(filename: str, document: AUTOSAR, options: Optional[Dict] = None) -> None:
    """Writes an ARXML with the writer matching the document release."""
    ARXMLWriterFactory.create_for_document(document, options).save(filename, document)
```

Validation is untouched: `create_from_file` only picks the class, and `load()` still runs `_validateARXML` against the schema detected from the file.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/test_armodel/test_arxml_io.py -q`
Expected: `6 passed`.

- [ ] **Step 5: Commit**

```bash
git add src/armodel/arxml_io.py tests/test_armodel/test_arxml_io.py
git commit -m "feat: add release-aware parser/writer factories and load/save facade"
```

---

### Task 7: R4.3.1 Writer Skips The R23-11-Only Class

**Files:**
- Modify: `src/armodel/writer/arxml_writer_r4_3_1.py`
- Test: `tests/test_armodel/writer/test_writer_versioning.py`

- [ ] **Step 1: Write the failing test**

Append to `tests/test_armodel/writer/test_writer_versioning.py`:

```python
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet


def test_r4_3_1_writer_skips_signal_service_translation_props_set():
    writer = ARXMLWriterR4_3_1(options={"validate": False})
    parent = ET.Element("PARENT")
    props_set = SignalServiceTranslationPropsSet(_document_package(), "PropsSet")
    writer.writeSignalServiceTranslationPropsSet(parent, props_set)
    assert parent.find("SIGNAL-SERVICE-TRANSLATION-PROPS-SET") is None
```

Add the helper next to `_needs()`:

```python
def _document_package():
    document = AUTOSAR.getInstance()
    document.clear()
    return document.createARPackage("Pkg")
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `uv run pytest tests/test_armodel/writer/test_writer_versioning.py -k signal_service -q`
Expected: FAIL (the element is currently written by the inherited method).

- [ ] **Step 3: Override the method in the R4.3.1 writer**

Add the import to `src/armodel/writer/arxml_writer_r4_3_1.py`:

```python
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet
```

Add to `ARXMLWriterR4_3_1`:

```python
    def writeSignalServiceTranslationPropsSet(self, element: ET.Element, props_set: SignalServiceTranslationPropsSet):
        self.logger.warning(
            "Skipping SignalServiceTranslationPropsSet <%s>: not defined in AUTOSAR R4.3.1" % props_set.getShortName()
        )
```

- [ ] **Step 4: Run the test to verify it passes**

Run: `uv run pytest tests/test_armodel/writer/test_writer_versioning.py -q`
Expected: `3 passed`.

- [ ] **Step 5: Commit**

```bash
git add src/armodel/writer/arxml_writer_r4_3_1.py tests/test_armodel/writer/test_writer_versioning.py
git commit -m "feat: skip R23-11-only classes in the R4.3.1 writer"
```

---

### Task 8: Documentation And Full Verification

**Files:**
- Modify: `docs/development/parser_writer_conventions.md`

- [ ] **Step 1: Document the pattern**

Append to `docs/development/parser_writer_conventions.md`:

```markdown
## Version-specific reader/writer classes

The model always keeps the union (maximal set) of all supported releases: a class
declares every member from every release and is never split into version subclasses.

`ARXMLParser` and `ARXMLWriter` are the base implementations and carry the default
(R23-11) behaviour (Template Method). Release-specific classes override the same
`readXxx` / `writeXxx` method for the members that differ:

- `armodel.parser.arxml_parser_r23_11.ARXMLParserR23_11`
- `armodel.parser.arxml_parser_r4_3_1.ARXMLParserR4_3_1`
- `armodel.writer.arxml_writer_r23_11.ARXMLWriterR23_11`
- `armodel.writer.arxml_writer_r4_3_1.ARXMLWriterR4_3_1`

The release always comes from the ARXML document, never from a caller-supplied value.
Use the factory or the facade:

```python
from armodel.arxml_io import load, save

document = load("input.arxml")   # sniffs xsi:schemaLocation, picks the reader
save("output.arxml", document)   # picks the writer from the document release
```

`load()` keeps XSD validation: `_validateARXML` still validates the bytes against the
schema detected from the file. An unknown or missing release falls back to the base
(R23-11) class.

Use `scripts/compare_xsd_groups.py <GROUP-NAME>` to list the differences between the
R4.3.1 and R23-11 group sequences before deciding which method to override. A subclass
method must keep the base method's name and signature so polymorphic dispatch continues
to work.
```

- [ ] **Step 2: Run the complete verification**

```bash
uv run pytest tests/test_armodel -q
uv run pytest tests/integration_tests -q
npm run lint
npm run black-check
```

Expected:
- Unit suite: all pass.
- Integration suite: all pass.
- `npm run lint`: `Success: no issues found`.
- `npm run black-check`: `would be left unchanged`.

- [ ] **Step 3: Commit**

```bash
git add docs/development/parser_writer_conventions.md
git commit -m "docs: describe version-specific reader/writer classes"
```

---

## Self-Review

- **Spec coverage:** XSD deviation discovery (Task 1), release mapping + document release (Task 2), union model completion (Task 3), reader subclasses (Task 4), writer subclasses (Task 5), factories + sniffing + facade (Task 6), class-level skip (Task 7), documentation and full verification (Task 8).
- **Release comes from the ARXML:** `sniff_release()` reads the root `xsi:schemaLocation`; parsing never accepts a caller-supplied release. The writer reuses the release stored on the document.
- **XSD validation retained:** the factory only selects a class; `_validateARXML` still validates the file bytes, and `save()` still validates the output (Task 6 test asserts a schema error still raises).
- **Model is never split:** `DiagnosticEventNeeds` holds every member.
- **No method renames:** overrides keep `readDiagnosticEventNeeds` / `writeDiagnosticEventNeeds`.
- **No placeholders:** every code step contains complete code; every run step has a command and expected result.
