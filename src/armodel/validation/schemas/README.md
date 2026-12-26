# Bundled AUTOSAR XSD Schemas

Copies of the official AUTOSAR XSDs published on autosar.org, shipped here as
package data. Do not edit the copies; refresh them from the official AUTOSAR
distributions. Bundled schemas are covered by
`tests/test_armodel/validation/test_bundled_schemas.py::test_bundled_schema_compiles`.

| Directory | File              | Source                                  |
| --------- | ----------------- | --------------------------------------- |
| R23-11    | AUTOSAR_00052.xsd | AUTOSAR R23-11 XSD (autosar.org)        |
| R4.4.0    | AUTOSAR_00046.xsd | AUTOSAR R4.4.0 XSD                      |
| R4.3.1    | AUTOSAR_00044.xsd | AUTOSAR R4.3.1 XSD                      |
| R19-03    | AUTOSAR_00047.xsd | AUTOSAR R19-03 XSD                      |
| R26-11    | AUTOSAR_00055.xsd | AUTOSAR R26-11 XSD                      |
| R25-11    | AUTOSAR_00054.xsd | AUTOSAR R25-11 XSD (plain variant)      |
| R3.2.3    | AUTOSAR.xsd       | AUTOSAR R3.2.3 XSD                      |

The Classic Platform releases below were extracted from `autosar_standard/Classic_Platform/Releases/<release>/01_Standard/`. The original filename case is preserved. R3.0.1 and R3.2.3 were already bundled byte-identically; the R3.0 source file is byte-identical to the bundled R3.0.0 copy.

| Directory | File        | Directory | File        | Directory | File        |
| --------- | ----------- | --------- | ----------- | --------- | ----------- |
| R2.0      | autosar.xsd | R2.1      | autosar.xsd | R2.1.19   | autosar.xsd |
| R2.1.20   | autosar.xsd | R3.0.2    | AUTOSAR.xsd | R3.0.3    | AUTOSAR.xsd |
| R3.0.4    | AUTOSAR.xsd | R3.0.5    | AUTOSAR.xsd | R3.0.6    | AUTOSAR.xsd |
| R3.0.7    | AUTOSAR.xsd | R3.1.1    | autosar.xsd | R3.1.2    | autosar.xsd |
| R3.1.3    | autosar.xsd | R3.1.4    | autosar.xsd | R3.1.5    | AUTOSAR.xsd |
| R3.2.1    | AUTOSAR.xsd | R3.2.2    | AUTOSAR.xsd |           |             |

R3.1/AUTOSAR.xsd, R3.2/AUTOSAR.xsd and R4.2/AUTOSAR_4-2-2.xsd are not bundled: they were byte-identical aliases of R3.1.5/AUTOSAR.xsd, R3.2.3/AUTOSAR.xsd and R4.2.2/AUTOSAR_4-2-2.xsd respectively.

R3.0.4 and R3.1.2 ship broken upstream: they extend `AR:REF` without defining that simple type. A `REF` definition matching the preceding release (R3.0.3 / R3.1.1) was appended to both bundled copies; both patched files stay self-consistent.

The R23-11 through R26-11 standard schemas (`AUTOSAR_00052.xsd` through `AUTOSAR_00055.xsd`) match the official `AUTOSAR_FO_MMOD_XMLSchema.zip` downloads from `https://www.autosar.org/fileadmin/standards/<release>/FO/` byte-for-byte after CRLF-to-LF line ending normalization. The `COMPACT`, `STRICT`, `STRICT_COMPACT` and `PRIMITIVE_TEST` variants come from the official `AUTOSAR_TR_XMLSchemaSupplement.zip` / `AUTOSAR_FO_TR_XMLSchemaSupplement.zip` auxiliary distributions.

`xml.xsd` is the W3C XML namespace schema imported by the R26-11/R25-11/R23-11/R19-03/R4.4.0/R4.3.1
schemas. A single shared copy lives at the schemas root (not inside any release
directory); the validator's resolver falls back to the schemas root when an
import is not found next to the importing schema, so every release directory
stays self-contained without duplicating the file. `xml.xsd` is shipped only
from the schemas root.
