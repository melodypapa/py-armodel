# Bundled AUTOSAR XSD Schemas

Copies of the official AUTOSAR XSDs published on autosar.org, shipped here as
package data. Do not edit the copies (except the two documented `AR:REF` repairs
below); refresh them from the official AUTOSAR distributions. Bundled schemas are
covered by `tests/test_armodel/validation/test_bundled_schemas.py::test_bundled_schema_compiles`.

Every directory is named after the release its plain (non-variant) schema header declares.

| Directory | Plain schema | Directory | Plain schema | Directory | Plain schema |
| --------- | ------------ | --------- | ------------ | --------- | ------------ |
| R2.0      | autosar.xsd  | R2.1.18   | autosar.xsd  | R2.1.20   | autosar.xsd  |
| R3.0.1    | AUTOSAR.xsd  | R3.0.2    | AUTOSAR.xsd  | R3.0.3    | AUTOSAR.xsd  |
| R3.0.4    | AUTOSAR.xsd  | R3.0.5    | AUTOSAR.xsd  | R3.0.6    | AUTOSAR.xsd  |
| R3.0.7    | AUTOSAR.xsd  | R3.1.1    | autosar.xsd  | R3.1.2    | autosar.xsd  |
| R3.1.3    | autosar.xsd  | R3.1.4    | autosar.xsd  | R3.1.5    | AUTOSAR.xsd  |
| R3.2.1    | AUTOSAR.xsd  | R3.2.2    | AUTOSAR.xsd  | R3.2.3    | AUTOSAR.xsd  |
| R4.0.3    | AUTOSAR_4-0-3.xsd | R4.1.1 | AUTOSAR_4-1-1.xsd | R4.1.2 | AUTOSAR_4-1-2.xsd |
| R4.1.3    | AUTOSAR_4-1-3.xsd | R4.2.1 | AUTOSAR_4-2-1.xsd | R4.2.2 | AUTOSAR_4-2-2.xsd |
| R4.3.0    | AUTOSAR_4-3-0.xsd | R4.3.1 | AUTOSAR_00044.xsd | R4.4.0 | AUTOSAR_00046.xsd |
| R19-03    | AUTOSAR_00047.xsd | R19-11 | AUTOSAR_00048.xsd | R20-11 | AUTOSAR_00049.xsd |
| R21-11    | AUTOSAR_00050.xsd | R22-11 | AUTOSAR_00051.xsd | R23-11 | AUTOSAR_00052.xsd |
| R24-11    | AUTOSAR_00053.xsd | R25-11 | AUTOSAR_00054.xsd | R26-11 | AUTOSAR_00055.xsd |

`R4.0.3`, `R4.1.1` and `R25-11` also bundle the official auxiliary `_COMPACT`,
`_STRICT`, `_STRICT_COMPACT` (and `R25-11` `_PRIMITIVE_TEST`) variants from
`AUTOSAR_TR_XMLSchemaSupplement.zip` / `AUTOSAR_FO_TR_XMLSchemaSupplement.zip`.

Alias directories were dropped or renamed so each folder matches its schema
release: `R3.1`, `R3.2` and `R4.2` were byte-identical aliases of `R3.1.5`,
`R3.2.3` and `R4.2.2`; `R2.1.19` was renamed to `R2.1.18` and `R4.3` to
`R4.3.0` to match their header release; `R3.0.0` was a duplicate of `R3.0.7`.
The R2.x/R3.x copies came from `autosar_standard/Classic_Platform/Releases/<release>/01_Standard/`.
R3.0.4 and R3.1.2 ship broken upstream: they extend `AR:REF` without defining
that simple type. A `REF` definition matching the preceding release (R3.0.3 /
R3.1.1) was appended to both bundled copies; both patched files stay self-consistent.

The R23-11 through R26-11 standard schemas (`AUTOSAR_00052.xsd` through
`AUTOSAR_00055.xsd`) match the official `AUTOSAR_FO_MMOD_XMLSchema.zip` downloads
from `https://www.autosar.org/fileadmin/standards/<release>/FO/` byte-for-byte
after CRLF-to-LF line ending normalization. The schema-to-release mapping through
`AUTOSAR_00055` = R26-11 is confirmed by `AUTOSAR_FO_TR_ReleaseOverview.pdf` §1.4.3.

`xml.xsd` is the W3C XML namespace schema imported by the R26-11/R25-11/R23-11/R19-03/R4.4.0/R4.3.1
schemas. A single shared copy lives at the schemas root (not inside any release
directory); the validator's resolver falls back to the schemas root when an
import is not found next to the importing schema, so every release directory
stays self-contained without duplicating the file. `xml.xsd` is shipped only
from the schemas root.
