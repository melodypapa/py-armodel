# Bundled AUTOSAR XSD Schemas

One canonical XSD per AUTOSAR Classic Platform release, copied from the official
schemas published on autosar.org, so they ship as package data and back the
default-on parser/writer validation gates.

- The supported release set is `armodel.release.RELEASE_XSD_MAPPINGS`; every
  entry there resolves to a directory below (rule: `R<release>`, except
  `4.3.0` which lives in `R4.3`). Releases without a bundled XSD are not
  supported and `AUTOSAR.setARRelease` rejects them.
- Do not edit the copies; refresh them from the `autosar/<release>/xsd/`
  originals when that mirror exists (the unit test
  `tests/test_armodel/validation/test_bundled_schemas.py::test_bundled_schemas_match_repo_copies`
  enforces byte equality and skips mirrors that are not checked out).
- Upstream publishes additional schema variants (COMPACT, STRICT,
  PRIMITIVE_TEST). They are intentionally NOT bundled; their filenames are
  still recognized by the release sniffer in `armodel.release` and resolve to
  the release's canonical schema. The byte-identical duplicate directories
  R3.0.0, R3.1, R3.2, R4.1 and R4.2 (which only repeated the latest patch
  schema of their line) were removed.

| Directory | File              | Target namespace              |
| --------- | ----------------- | ----------------------------- |
| R3.0.1    | AUTOSAR.xsd       | http://autosar.org/3.0.0      |
| R3.0.2    | AUTOSAR.xsd       | http://autosar.org/3.0.0      |
| R3.0.3    | AUTOSAR.xsd       | http://autosar.org/3.0.2      |
| R3.0.4    | AUTOSAR.xsd       | http://autosar.org/3.0.3      |
| R3.0.5    | AUTOSAR.xsd       | http://autosar.org/3.0.4      |
| R3.0.6    | AUTOSAR.xsd       | http://autosar.org/3.0.6      |
| R3.0.7    | AUTOSAR.xsd       | http://autosar.org/3.0.7      |
| R3.1.1    | autosar.xsd       | http://autosar.org/3.1.0      |
| R3.1.2    | autosar.xsd       | http://autosar.org/3.1.1      |
| R3.1.3    | autosar.xsd       | http://autosar.org/3.1.2      |
| R3.1.4    | autosar.xsd       | http://autosar.org/3.1.4      |
| R3.1.5    | AUTOSAR.xsd       | http://autosar.org/3.1.5      |
| R3.2.1    | AUTOSAR.xsd       | http://autosar.org/3.2.1      |
| R3.2.2    | AUTOSAR.xsd       | http://autosar.org/3.2.2      |
| R3.2.3    | AUTOSAR.xsd       | http://autosar.org/3.2.3      |
| R4.0.3    | AUTOSAR_4-0-3.xsd | http://autosar.org/schema/r4.0 |
| R4.1.1    | AUTOSAR_4-1-1.xsd | http://autosar.org/schema/r4.0 |
| R4.1.2    | AUTOSAR_4-1-2.xsd | http://autosar.org/schema/r4.0 |
| R4.1.3    | AUTOSAR_4-1-3.xsd | http://autosar.org/schema/r4.0 |
| R4.2.1    | AUTOSAR_4-2-1.xsd | http://autosar.org/schema/r4.0 |
| R4.2.2    | AUTOSAR_4-2-2.xsd | http://autosar.org/schema/r4.0 |
| R4.3.0    | AUTOSAR_4-3-0.xsd (registry name AUTOSAR_00043.xsd) | http://autosar.org/schema/r4.0 |
| R4.3.1    | AUTOSAR_00044.xsd | http://autosar.org/schema/r4.0 |
| R4.4.0    | AUTOSAR_00046.xsd | http://autosar.org/schema/r4.0 |
| R19-03    | AUTOSAR_00047.xsd | http://autosar.org/schema/r4.0 |
| R19-11    | AUTOSAR_00048.xsd | http://autosar.org/schema/r4.0 |
| R20-11    | AUTOSAR_00049.xsd | http://autosar.org/schema/r4.0 |
| R21-11    | AUTOSAR_00050.xsd | http://autosar.org/schema/r4.0 |
| R22-11    | AUTOSAR_00051.xsd | http://autosar.org/schema/r4.0 |
| R23-11    | AUTOSAR_00052.xsd | http://autosar.org/schema/r4.0 |
| R24-11    | AUTOSAR_00053.xsd | http://autosar.org/schema/r4.0 |
| R25-11    | AUTOSAR_00054.xsd | http://autosar.org/schema/r4.0 |
| R26-11    | AUTOSAR_00055.xsd | http://autosar.org/schema/r4.0 |

Notes on the R3.x lineage (verified against the bundled files):

- AUTOSAR's schema version lags the release number: e.g. the R3.0.3 schema
  declares target namespace `3.0.2`, and no schemas declare `3.0.1`, `3.0.5`
  or `3.1.3` namespaces. Releases 3.0.1 and 3.0.2 share namespace `3.0.0` with
  different schema content; a document that only declares the namespace is
  assumed to be the latest release of the line (3.0.2), with a warning.
- The unversioned legacy namespace `http://autosar.org` (R2.x-era documents)
  is not a release identifier; legacy documents are deliberately validated by
  namespace skipping, not by a mismatching schema.
- R3.0.4 and R3.1.2 ship broken upstream: they extend `AR:REF` without
  defining that simple type. A `REF` definition matching the preceding release
  (R3.0.3 / R3.1.1) was appended to the bundled copies.

`xml.xsd` is the W3C XML namespace schema imported by the
R26-11/R25-11/R23-11/R19-03/R4.4.0/R4.3.1 schemas. A single shared copy lives
at the schemas root (not inside any release directory); the validator's
resolver falls back to the schemas root when an import is not found next to
the importing schema, so every release directory stays self-contained without
duplicating the file.
