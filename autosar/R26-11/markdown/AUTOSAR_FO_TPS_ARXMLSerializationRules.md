![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000000_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

| Document Title           | ARXML Serialization Rules    |
|--------------------------|------------------------------|
| Document Category        | Template specification (TPS) |
| Document UID             | 779                          |
| Document Status          | published                    |
| Part of AUTOSAR Standard | Foundation                   |
| Part of Standard Release | R26-11                       |

| Document Change History   | Document Change History   | Document Change History    | Document Change History                                                |
|---------------------------|---------------------------|----------------------------|------------------------------------------------------------------------|
| Date                      | Release                   | Changed by                 | Description                                                            |
| 2026-11-26                | R26-11                    | AUTOSAR Release Management | • No content changes                                                   |
| 2025-11-27                | R25-11                    | AUTOSAR Release Management | • No content changes                                                   |
| 2024-11-27                | R24-11                    | AUTOSAR Release Management | • No content changes                                                   |
| 2023-11-23                | R23-11                    | AUTOSAR Release Management | • Minor clarifications                                                 |
| 2022-11-24                | R22-11                    | AUTOSAR Release Management | • Minor clarifications                                                 |
| 2021-11-25                | R21-11                    | AUTOSAR Release Management | • no content changes                                                   |
| 2020-11-30                | R20-11                    | AUTOSAR Release Management | • no content changes                                                   |
| 2019-11-28                | R19-11                    | AUTOSAR Release Management | • no content changes • Changed Document Status from Final to published |
| 2018-10-31                | 4.4.0                     | AUTOSAR Release Management | • editorial changes                                                    |
| 2017-12-08                | 4.3.1                     | AUTOSAR Release Management | • update of pattern for AUTOSAR XML Schema location hint               |

▽

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000001_ba1a10e149ec500eb3fae62ce1712bf11633524f1df05933fdbf52a7eb4b9f40.png)

## △

| 2016-11-30   | 4.3.0   | AUTOSAR Release Management   | • Initial document structure   |
|--------------|---------|------------------------------|--------------------------------|

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000002_bb4644e64476a388b8bfd6d2aef455dfc45b2762c2824add41ca3be9e51ce296.png)

## Disclaimer

This work (specification and/or software implementation) and the material contained in it, as released by AUTOSAR, is for the purpose of information only. AUTOSAR and the companies that have contributed to it shall not be liable for any use of the work.

The material contained in this work is protected by copyright and other types of intellectual property rights. The commercial exploitation of the material contained in this work requires a license to such intellectual property rights.

This work may be utilized or reproduced without any modification, in any form or by any means, for informational purposes only. For any other purpose, no part of the work may be utilized or reproduced, in any form or by any means, without permission in writing from the publisher.

The work has been developed for automotive applications only. It has neither been developed, nor tested for non-automotive applications.

The word AUTOSAR and the AUTOSAR logo are registered trademarks.

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000003_2bbcffb1400a4194a48ca70c71566ae39a2506932d7539c9c529535f4fdd2fe0.png)

## Table of Contents

| 1 Introduction                                                                                                                                                | 1 Introduction                                                                                                                                                | 8                                                                                                                                                             |                                                                                                                                                               |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.1 Document Conventions . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | 1.1 Document Conventions . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | 9                                                                                                                                                             |                                                                                                                                                               |
| ARXML Serialization Rules                                                                                                                                     | ARXML Serialization Rules                                                                                                                                     | 11                                                                                                                                                            |                                                                                                                                                               |
| 2.1                                                                                                                                                           | 2.1                                                                                                                                                           | 11                                                                                                                                                            |                                                                                                                                                               |
| 2.1.1                                                                                                                                                         | Physical Level . . . . . . . . . . . . . . . . . .                                                                                                            | 11                                                                                                                                                            |                                                                                                                                                               |
| 2.1.2                                                                                                                                                         | File separation . . . . . . . . . . . . . . . . . . . . .                                                                                                     | 11                                                                                                                                                            |                                                                                                                                                               |
| File names . . . . . . . . . . . . . . . . . . . . . . . . . 2.2 Data                                                                                         | File names . . . . . . . . . . . . . . . . . . . . . . . . . 2.2 Data                                                                                         | 11                                                                                                                                                            |                                                                                                                                                               |
| 2.2.1 XML Character Encoding .                                                                                                                                | 2.2.1 XML Character Encoding .                                                                                                                                | 11                                                                                                                                                            |                                                                                                                                                               |
| 2.2.2                                                                                                                                                         | . . . . . . . . . . . . . . . . . . . XML Version . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                       | 12                                                                                                                                                            |                                                                                                                                                               |
| 2.2.3                                                                                                                                                         | XML Comments and Processing Instructions . . . . . . . . . . . .                                                                                              | 12                                                                                                                                                            |                                                                                                                                                               |
| 2.2.4                                                                                                                                                         | XML Root Element . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | 13                                                                                                                                                            |                                                                                                                                                               |
| 2.2.5                                                                                                                                                         | XML Formatting / Indention . . . . . . . . . . . . . . . . . . . . . . .                                                                                      | 15                                                                                                                                                            |                                                                                                                                                               |
| A Reference Material                                                                                                                                          | A Reference Material                                                                                                                                          | 20                                                                                                                                                            |                                                                                                                                                               |
| A.1 Abbreviations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | A.1 Abbreviations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | 20                                                                                                                                                            |                                                                                                                                                               |
|                                                                                                                                                               |                                                                                                                                                               | 21                                                                                                                                                            |                                                                                                                                                               |
| B Change history of AUTOSAR traceable items B.1 Traceable item history of this document according to AUTOSAR Release                                          | B Change history of AUTOSAR traceable items B.1 Traceable item history of this document according to AUTOSAR Release                                          | B Change history of AUTOSAR traceable items B.1 Traceable item history of this document according to AUTOSAR Release                                          |                                                                                                                                                               |
|                                                                                                                                                               |                                                                                                                                                               | 21                                                                                                                                                            |                                                                                                                                                               |
| B.1.1 Added Specification Items . . . . . . . . . . . . .                                                                                                     | B.1.1 Added Specification Items . . . . . . . . . . . . .                                                                                                     | B.1.1 Added Specification Items . . . . . . . . . . . . .                                                                                                     |                                                                                                                                                               |
| B.1.2 Changed Specification Items . . . . .                                                                                                                   | B.1.2 Changed Specification Items . . . . .                                                                                                                   | 22                                                                                                                                                            |                                                                                                                                                               |
| B.1.3 Deleted Specification Items . . . . . . . . . . B.2 Traceable item history of this document according                                                   | B.1.3 Deleted Specification Items . . . . . . . . . . B.2 Traceable item history of this document according                                                   | 22                                                                                                                                                            |                                                                                                                                                               |
| R4.3.1                                                                                                                                                        | R4.3.1                                                                                                                                                        | 23                                                                                                                                                            |                                                                                                                                                               |
| B.2.1 Added Specification Items in R4.3.1 . . . .                                                                                                             | B.2.1 Added Specification Items in R4.3.1 . . . .                                                                                                             | 23                                                                                                                                                            |                                                                                                                                                               |
| B.2.2 Changed Specification Items in R4.3.1                                                                                                                   | B.2.2 Changed Specification Items in R4.3.1                                                                                                                   | 23                                                                                                                                                            |                                                                                                                                                               |
| B.2.3 Deleted Specification Items in                                                                                                                          | B.2.3 Deleted Specification Items in                                                                                                                          | 23                                                                                                                                                            |                                                                                                                                                               |
| B.2.4 Added Constraints in R4.3.1                                                                                                                             | B.2.4 Added Constraints in R4.3.1                                                                                                                             | 23                                                                                                                                                            |                                                                                                                                                               |
| B.2.5 Changed Constraints in R4.3.1 .                                                                                                                         | B.2.5 Changed Constraints in R4.3.1 .                                                                                                                         | 23                                                                                                                                                            |                                                                                                                                                               |
| B.2.6 Deleted Constraints in R4.3.1 . . . . . . . . . . .                                                                                                     | B.2.6 Deleted Constraints in R4.3.1 . . . . . . . . . . .                                                                                                     | 23                                                                                                                                                            |                                                                                                                                                               |
| R4.4.0 . . . . . . . . . . . . . . . . . . .                                                                                                                  | R4.4.0 . . . . . . . . . . . . . . . . . . .                                                                                                                  | 23                                                                                                                                                            |                                                                                                                                                               |
| B.3.1 Added Specification Items in R4.4.0                                                                                                                     | B.3.1 Added Specification Items in R4.4.0                                                                                                                     | 23 23                                                                                                                                                         |                                                                                                                                                               |
| B.3.2 Changed Specification Items in R4.4.0 B.3.3 Deleted Specification Items in R4.4.0                                                                       | B.3.2 Changed Specification Items in R4.4.0 B.3.3 Deleted Specification Items in R4.4.0                                                                       | 24                                                                                                                                                            |                                                                                                                                                               |
| B.3.4 Added Constraints in R4.4.0                                                                                                                             | B.3.4 Added Constraints in R4.4.0                                                                                                                             | 24                                                                                                                                                            |                                                                                                                                                               |
| . .                                                                                                                                                           | . .                                                                                                                                                           | 24                                                                                                                                                            |                                                                                                                                                               |
| B.3.5 Changed Constraints in R4.4.0 . . . . . B.3.6 Deleted Constraints in R4.4.0 . . . . . .                                                                 | B.3.5 Changed Constraints in R4.4.0 . . . . . B.3.6 Deleted Constraints in R4.4.0 . . . . . .                                                                 | B.3.5 Changed Constraints in R4.4.0 . . . . . B.3.6 Deleted Constraints in R4.4.0 . . . . . .                                                                 |                                                                                                                                                               |
| . . . . . . . . . . . . . . . . 24 B.4 Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . 24 B.4 Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . 24 B.4 Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . 24 B.4 Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . . . . . . . . . . . . . . . |
| R19-11 . . . . . . . . . . . .                                                                                                                                | R19-11 . . . . . . . . . . . .                                                                                                                                | 24                                                                                                                                                            |                                                                                                                                                               |
| B.4.1 Added Specification Items in R19-11 . . . . .                                                                                                           | B.4.1 Added Specification Items in R19-11 . . . . .                                                                                                           | 24                                                                                                                                                            |                                                                                                                                                               |
| B.4.2 Changed Specification Items in R19-11                                                                                                                   | B.4.2 Changed Specification Items in R19-11                                                                                                                   | 24                                                                                                                                                            |                                                                                                                                                               |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000004_ba1a10e149ec500eb3fae62ce1712bf11633524f1df05933fdbf52a7eb4b9f40.png)

| B.4.3                                                                                                                                                                                                                                                                                 | Deleted Specification Items in                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | R19-11 . . .                                                                                                                                                                                                                                                                                                                                                                            | . . . . .                                                                                                                                                                                                                                                                 | . . . .                                                                                                                                                                                  | . . . . . 24                                                                                                                                                                                                                          |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| B.4.4                                                                                                                                                                                                                                                                                 | Added Constraints in R19-11 .                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                         | . . . . . .                                                                                                                                                                                                                                                               | . . .                                                                                                                                                                                    | . . . . 24                                                                                                                                                                                                                            |
| B.4.5                                                                                                                                                                                                                                                                                 | Changed Constraints in R19-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | . . . . . . .                                                                                                                                                                                                                                                                                                                                                                           | . . . . . . .                                                                                                                                                                                                                                                             | . . .                                                                                                                                                                                    | . . . 24                                                                                                                                                                                                                              |
| B.4.6                                                                                                                                                                                                                                                                                 | Deleted Constraints in R19-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | . .                                                                                                                                                                                                                                                                                                                                                                                     | . .                                                                                                                                                                                                                                                                       | . . .                                                                                                                                                                                    | 25                                                                                                                                                                                                                                    |
| . . . . . . . . . . . . . . B.5 Traceable item history of this document according to AUTOSAR Release R20-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25                                                                                              | . . . . . . . . . . . . . . B.5 Traceable item history of this document according to AUTOSAR Release R20-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25                                                                                                                                                                                                                                                                                                                       | . . . . . . . . . . . . . . B.5 Traceable item history of this document according to AUTOSAR Release R20-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25                                                                                                                                                                                                | . . . . . . . . . . . . . . B.5 Traceable item history of this document according to AUTOSAR Release R20-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25                                                                                  | . . . . . . . . . . . . . . B.5 Traceable item history of this document according to AUTOSAR Release R20-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25 | . . . . . . . . . . . . . . B.5 Traceable item history of this document according to AUTOSAR Release R20-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25                                              |
| B.5.1                                                                                                                                                                                                                                                                                 | Added Specification Items in R20-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | . . . . . .                                                                                                                                                                                                                                                                                                                                                                             | . . . . .                                                                                                                                                                                                                                                                 | . . . . . .                                                                                                                                                                              | . 25                                                                                                                                                                                                                                  |
| B.5.2                                                                                                                                                                                                                                                                                 | Changed Specification Items in R20-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | . . . . .                                                                                                                                                                                                                                                                                                                                                                               | . . . . . . .                                                                                                                                                                                                                                                             | . .                                                                                                                                                                                      | . . 25                                                                                                                                                                                                                                |
| B.5.3                                                                                                                                                                                                                                                                                 | Deleted Specification Items in R20-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | . . . . . .                                                                                                                                                                                                                                                                                                                                                                             | . .                                                                                                                                                                                                                                                                       | . . .                                                                                                                                                                                    | . 25                                                                                                                                                                                                                                  |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | . .                                                                                                                                                                                                                                                                                                                                                                                     | . .                                                                                                                                                                                                                                                                       | .                                                                                                                                                                                        |                                                                                                                                                                                                                                       |
| B.5.4                                                                                                                                                                                                                                                                                 | Added Constraints in R20-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | . .                                                                                                                                                                                                                                                                                                                                                                                     | .                                                                                                                                                                                                                                                                         | .                                                                                                                                                                                        | 25                                                                                                                                                                                                                                    |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | . . . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                   | . . .                                                                                                                                                                                                                                                                     | .                                                                                                                                                                                        | . .                                                                                                                                                                                                                                   |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | .                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                           | .                                                                                                                                                                                        |                                                                                                                                                                                                                                       |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                         | .                                                                                                                                                                                                                                                                         |                                                                                                                                                                                          |                                                                                                                                                                                                                                       |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | .                                                                                                                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                           | .                                                                                                                                                                                        |                                                                                                                                                                                                                                       |
| B.5.5                                                                                                                                                                                                                                                                                 | Changed Constraints in R20-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                         | .                                                                                                                                                                                                                                                                         | .                                                                                                                                                                                        | . .                                                                                                                                                                                                                                   |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | . .                                                                                                                                                                                                                                                                                                                                                                                     | .                                                                                                                                                                                                                                                                         | .                                                                                                                                                                                        | 25                                                                                                                                                                                                                                    |
|                                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | .                                                                                                                                                                                                                                                                                                                                                                                       | .                                                                                                                                                                                                                                                                         |                                                                                                                                                                                          |                                                                                                                                                                                                                                       |
| B.5.6                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                           | .                                                                                                                                                                                        | 25                                                                                                                                                                                                                                    |
|                                                                                                                                                                                                                                                                                       | Deleted Constraints in R20-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                       | . . . . .                                                                                                                                                                                                                                                                 | . .                                                                                                                                                                                      | . .                                                                                                                                                                                                                                   |
| B.6 Traceable item history of this document according to AUTOSAR Release                                                                                                                                                                                                              | B.6 Traceable item history of this document according to AUTOSAR Release                                                                                                                                                                                                                                                                                                                                                                                                                                       | B.6 Traceable item history of this document according to AUTOSAR Release                                                                                                                                                                                                                                                                                                                | B.6 Traceable item history of this document according to AUTOSAR Release                                                                                                                                                                                                  | B.6 Traceable item history of this document according to AUTOSAR Release                                                                                                                 | B.6 Traceable item history of this document according to AUTOSAR Release                                                                                                                                                              |
| R21-11                                                                                                                                                                                                                                                                                | . . . . . . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | . . . . . . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                             | . . . . . .                                                                                                                                                                                                                                                               | . . .                                                                                                                                                                                    | . . 25                                                                                                                                                                                                                                |
| B.6.1                                                                                                                                                                                                                                                                                 | Added Specification Items in R21-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | . . . . . . .                                                                                                                                                                                                                                                                                                                                                                           | . . . .                                                                                                                                                                                                                                                                   | . . .                                                                                                                                                                                    | . . 25                                                                                                                                                                                                                                |
| B.6.2                                                                                                                                                                                                                                                                                 | Changed Specification Items in R21-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | . . . . .                                                                                                                                                                                                                                                                                                                                                                               | . . . . . .                                                                                                                                                                                                                                                               | .                                                                                                                                                                                        | . . 26                                                                                                                                                                                                                                |
| B.6.3                                                                                                                                                                                                                                                                                 | Deleted Specification Items in R21-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | . . . .                                                                                                                                                                                                                                                                                                                                                                                 | . . . . . . .                                                                                                                                                                                                                                                             | . . .                                                                                                                                                                                    | . . . . 26                                                                                                                                                                                                                            |
| B.6.4 Added B.6.5 Changed B.6.6 Deleted B.7 Traceable R22-11 B.7.1 Added B.7.2 Changed B.7.3 Deleted B.7.4 Added B.7.5 Changed B.7.6 Deleted B.8 Traceable R23-11 B.8.1 Added B.8.2 Changed B.8.3 Deleted B.8.4 Added B.8.5 Changed B.8.6 Deleted B.8.7 Added B.8.8 Changed B.8.9 B.9 | Constraints in R21-11 Constraints in R21-11 Constraints in R21-11 item history of this . . . . . . . . . . . . . . Specification Items in Specification Items Specification Items Constraints in R22-11 Constraints in R22-11 Constraints in R22-11 item history of this . . . . . . . . . . . . . . Specification Items in Specification Items Specification Items Constraints in R23-11 Constraints in R23-11 Constraints in R23-11 Advisories in R23-11 Advisories in R23-11 Deleted Advisories in R23-11 . | . . . . . . . . . . . . . . . . . . . . . . . . . document according . . . . . . . . . . R22-11 . . . . . in R22-11 . . . in R22-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . document according . . . . . . . . . . R23-11 . . . . . in R23-11 . . . in R23-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . to AUTOSAR . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . to AUTOSAR . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . . . . 26 . . . . 26 . . . . 26 Release . . . . 26 . . . . 26 . . . . 26 . . . . 26 . . . . 27 . . . . 27 . . . . 27 Release . . . . 27 . . . . 27 . . . . 27 . . . . 27 . . . . 27 . . . . 27 . . . . 28 . . . . 28 . . . . 28 . 28 |
| Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . .                                                                                                                                                                                          | Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                                                                   | Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . .                                                                                                                                                                                                                                                                                            | Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . .                                                                                                                                                                              | Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . .                                                                                             | Traceable item history of this document according to AUTOSAR Release . . . . . . . . . . . .                                                                                                                                          |
| R24-11                                                                                                                                                                                                                                                                                | . . . . . . . . . . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | . . .                                                                                                                                                                                                                                                                                                                                                                                   | . .                                                                                                                                                                                                                                                                       | . .                                                                                                                                                                                      | 28                                                                                                                                                                                                                                    |
| B.9.1                                                                                                                                                                                                                                                                                 | Added Specification Items in R24-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                         | . . .                                                                                                                                                                                                                                                                     | . .                                                                                                                                                                                      | . . 28                                                                                                                                                                                                                                |
| B.9.2                                                                                                                                                                                                                                                                                 | Changed Specification Items in R24-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | . . . . . . . . .                                                                                                                                                                                                                                                                                                                                                                       | . . . . .                                                                                                                                                                                                                                                                 | . . .                                                                                                                                                                                    | . . 28                                                                                                                                                                                                                                |
| B.9.3                                                                                                                                                                                                                                                                                 | Deleted Specification Items in R24-11                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | . . . . . .                                                                                                                                                                                                                                                                                                                                                                             | . . . . . .                                                                                                                                                                                                                                                               | . . .                                                                                                                                                                                    | . . 28                                                                                                                                                                                                                                |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000005_ba1a10e149ec500eb3fae62ce1712bf11633524f1df05933fdbf52a7eb4b9f40.png)

|                                                                                                                                                                       | B.9.4 Added Constraints in R24-11 . . . . . . . . . . . . . . . .                                                                                                     | 28                                                                                                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| B.9.5                                                                                                                                                                 | Changed Constraints in R24-11 . . . . . . . . . . . . . .                                                                                                             | 28                                                                                                                                                                    |
| B.9.6                                                                                                                                                                 | Deleted Constraints in R24-11 . . . . . . . . . . . . . . .                                                                                                           | 29                                                                                                                                                                    |
| B.9.7                                                                                                                                                                 | Added Advisories in R24-11 . . . . . . . . . . . . . . . .                                                                                                            | 29                                                                                                                                                                    |
| B.9.8                                                                                                                                                                 | Changed Advisories in R24-11 . . . . . . . . . . . . . . .                                                                                                            | 29                                                                                                                                                                    |
| B.9.9                                                                                                                                                                 | Deleted Advisories in R24-11                                                                                                                                          | 29                                                                                                                                                                    |
| . . . . . . . . . . . . . . . . . . . . . . B.10 Traceable item history of this document according to AUTOSAR Release . . .                                           | . . . . . . . . . . . . . . . . . . . . . . B.10 Traceable item history of this document according to AUTOSAR Release . . .                                           | . . . . . . . . . . . . . . . . . . . . . . B.10 Traceable item history of this document according to AUTOSAR Release . . .                                           |
| R25-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | R25-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | 29                                                                                                                                                                    |
| B.10.1Added Specification Items in R25-11 . . . . .                                                                                                                   | . . . . . . .                                                                                                                                                         | 29                                                                                                                                                                    |
| B.10.2Changed Specification Items in R25-11 . . . .                                                                                                                   | . . . . . .                                                                                                                                                           | 29                                                                                                                                                                    |
| B.10.3Deleted Specification Items in R25-11 . . . .                                                                                                                   | . . . . . . .                                                                                                                                                         | 29                                                                                                                                                                    |
| B.10.4Added Constraints in R25-11 . . . . . .                                                                                                                         | . . . . . . . . . .                                                                                                                                                   | 29                                                                                                                                                                    |
| B.10.5Changed Constraints in R25-11 . . . . . .                                                                                                                       | . . . . . . . .                                                                                                                                                       | 29                                                                                                                                                                    |
| B.10.6Deleted Constraints in R25-11 . . . . . . .                                                                                                                     | . . . . . . . .                                                                                                                                                       | 30                                                                                                                                                                    |
| B.10.7Added Advisories in R25-11 . . . . .                                                                                                                            | . . . . . . . . . . .                                                                                                                                                 | 30                                                                                                                                                                    |
| B.10.8Changed Advisories in R25-11 . . . . . . .                                                                                                                      | . . . . . . . .                                                                                                                                                       | 30                                                                                                                                                                    |
| B.10.9Deleted Advisories in R25-11 . . . . . . . . . . . . . . . . . .                                                                                                | B.10.9Deleted Advisories in R25-11 . . . . . . . . . . . . . . . . . .                                                                                                | 30                                                                                                                                                                    |
| . . . . B.11 Traceable item history of this document according to AUTOSAR Release R26-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 | . . . . B.11 Traceable item history of this document according to AUTOSAR Release R26-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 | . . . . B.11 Traceable item history of this document according to AUTOSAR Release R26-11 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 |
| B.11.1Added Specification Items in R26-11 . .                                                                                                                         | . . . . . . . . . .                                                                                                                                                   | 30                                                                                                                                                                    |
| B.11.2Changed Specification Items in R26-11 . . . .                                                                                                                   | . . . . . .                                                                                                                                                           | 30                                                                                                                                                                    |
| B.11.3Deleted Specification Items in R26-11 . . . . .                                                                                                                 | . . . . . .                                                                                                                                                           | 30                                                                                                                                                                    |
| B.11.4Added Constraints in R26-11 . . . .                                                                                                                             | . . . . . . . . . . . .                                                                                                                                               | 30                                                                                                                                                                    |
| B.11.5Changed Constraints in R26-11 . . . . . . . .                                                                                                                   | . . . . . .                                                                                                                                                           | 30                                                                                                                                                                    |
| B.11.6Deleted Constraints in R26-11 . . . . . .                                                                                                                       | . . . . . . . . .                                                                                                                                                     | 31                                                                                                                                                                    |
| B.11.7Added Advisories in R26-11 . . . .                                                                                                                              | . . . . . . . . . . . .                                                                                                                                               | 31                                                                                                                                                                    |
| B.11.8Changed Advisories in R26-11 . . . . . . .                                                                                                                      | . . . . . . . .                                                                                                                                                       | 31                                                                                                                                                                    |
| B.11.9Deleted Advisories in R26-11 . . . . . .                                                                                                                        | . . . . . . . . . .                                                                                                                                                   | 31                                                                                                                                                                    |
| Glossary                                                                                                                                                              | Glossary                                                                                                                                                              | 32                                                                                                                                                                    |
| Mentioned Class Tables                                                                                                                                                | Mentioned Class Tables                                                                                                                                                | 35                                                                                                                                                                    |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000006_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

## References

- [1] AUTOSAR XML Schema Production Rules AUTOSAR\_FO\_TPS\_XMLSchemaProductionRules
- [2] Software Component Template AUTOSAR\_CP\_TPS\_SoftwareComponentTemplate
- [3] System Template AUTOSAR\_CP\_TPS\_SystemTemplate
- [4] Specification of ECU Configuration AUTOSAR\_CP\_TPS\_ECUConfiguration
- [5] Meta Model AUTOSAR\_FO\_MMOD\_MetaModel
- [6] Meta Model-generated XML Schema AUTOSAR\_FO\_MMOD\_XMLSchema
- [7] Standardization Template AUTOSAR\_FO\_TPS\_StandardizationTemplate
- [8] Extensible Markup Language (XML), v1.0 http://www.w3.org/TR/REC-xml/
- [9] XML Schema 1.0 http://www.w3.org/TR/xmlschema-1
- [10] Generic Structure Template AUTOSAR\_FO\_TPS\_GenericStructureTemplate
- [11] Unified Modeling Language: Superstructure, Version 2.0, OMG Available Specification, ptc/05-07-04 http://www.omg.org/cgi-bin/apps/doc?formal/05-07-04
- [12] Software Process Engineering Meta-Model Specification http://www.omg.org/spec/SPEM/2.0/

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000007_3e5ce72ea1f9b06825e2088891b4bec3745950d0d3d292e60dc55c7ecd76f91f.png)

## 1 Introduction

This document specifies rules on how AUTOSAR models are serialized into AUTOSAR XML descriptions. The intention of this specification is to support the interoperability between AUTOSAR tools by specifying additional constraints on the AUTOSAR XML descriptions that go beyond the definition of the XML structure that is defined by the AUTOSAR XML schema. Benefits include:

- Comparison of AUTOSAR XML descriptions is simplified by defining a normalized representation that avoids meaningless differences such as indention, character encoding.
- Effort for tool implementation is reduced by restricting the amount of different flavors of XML. E.g. different namespace prefixes, character encoding, files names, etc.

AUTOSAR template specifications define the AUTOSAR Data Exchange Format. Figure 1.1 shows the relationship between the AUTOSAR ARXML Serialization Rules (this specification) and other template specifications:

- The AUTOSAR XML Schema Production Rules [1] and this document focus on the physical representation and the XML data format.
- The Software Component Template [2], System Template [3], ECU Configuration Template [4], etc. address the data structure and its semantics.

Figure 1.1: Overview Template Specifications

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000008_046ca7171189b43a3ad8f7b9f69799297fd438830ceb93968d7f639291142c6d.png)

AUTOSAR formalizes and maintains the data structure and semantics of the AUTOSAR Data Exchange Format in the AUTOSAR Meta Model [5]. The mapping between that meta model and the AUTOSAR XML Schema [6] is described in AUTOSAR XML Schema Production Rules [1] (see figure 1.2).

An AUTOSAR Tool that produces an AUTOSAR XML Description has to serialize the AUTOSAR model in a way that it validates successfully against the AUTOSAR XML

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000009_63b8a8682851b13a1aeeb05448bc20fd75ea8508eabbb06131b6afdc8697f2a8.png)

Schema. Additional constraints that go beyond XML Schema validation are described in this document.

Figure 1.2: Relationship between XML Schema Production Rules and ARXML Serialization Rules

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000010_7ab846361a908506dbbfdae785fadbfb3d89219d192af605d657f7777caa9ae8.png)

## 1.1 Document Conventions

Technical terms are typeset in mono spaced font, e.g. PortPrototype . As a general rule, plural forms of technical terms are created by adding 's' to the singular form, e.g. PortPrototype s. By this means the document resembles terminology used in the AUTOSAR XML Schema.

This document contains constraints in textual form that are distinguished from the rest of the text by a unique numerical constraint ID, a headline, and the actual constraint text starting after the ⌈ character and terminated by the ⌋ character.

The purpose of these constraints is to literally constrain the interpretation of the AUTOSAR meta-model such that it is possible to detect violations of the standardized behavior implemented in an instance of the meta-model (i.e. on M1 level).

Makers of AUTOSAR tools are encouraged to add the numerical ID of a constraint that corresponds to an M1 modeling issue as part of the diagnostic message issued by the tool.

The attributes of the classes introduced in this document are listed in form of class tables. They have the form shown in the example of the top-level element AUTOSAR:

Please note that constraints are not supposed to be enforceable at any given time in an AUTOSAR workflow. During the development of a model, constraints may legitimately be violated because an incomplete model will obviously show inconsistencies.

However, at specific points in the workflow, constraints shall be enforced as a safeguard against misconfiguration.

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000011_de9a8dd39b2e183b9526ed38a245ae2d9f6cb28e3ddab43dac73af78d9ebf01e.png)

The points in the workflow where constraints shall be enforced, sometimes also known as the 'imposition time' of the constraint, are different for each model category, e.g. on the classic platform, the constraints defined for software-components are typically enforced prior to the generation of the RTE while the constraints against the definition of an Ecu extract shall be applied when the Ecu configuration for the Com stack is created.

For each document, possible imposition times of constraints are defined and the imposition times are typically mentioned in the constraint themselves to give a proper orientation for implementers of AUTOSAR authoring tools.

Let AUTOSAR be an example of a typical class table. The first rows in the table have the following meaning:

Class : The name of the class as defined in the UML model.

Package : The UML package the class is defined in. This is only listed to help locating the class in the overall meta model.

Note : The comment the modeler gave for the class (class note). Stereotypes and UML tags of the class are also denoted here.

Base Classes : If applicable, the list of direct base classes.

The headers in the table have the following meaning:

Attribute : The name of an attribute of the class. Note that AUTOSAR does not distinguish between class attributes and owned association ends.

Type : The type of an attribute of the class.

Mul. : The assigned multiplicity of the attribute, i.e. how many instances of the given data type are associated with the attribute.

Kind : Specifies, whether the attribute is aggregated in the class ( aggr aggregation), an UML attribute in the class ( attr primitive attribute), or just referenced by it ( ref reference). Instance references are also indicated ( iref instance reference) in this field.

Note : The comment the modeler gave for the class attribute (role note). Stereotypes and UML tags of the class are also denoted here.

Please note that the chapters that start with a letter instead of a numerical value represent the appendix of the document. The purpose of the appendix is to support the explanation of certain aspects of the document and does not represent binding conventions of the standard.

The verbal forms for the expression of obligation specified in [TPS\_STDT\_00053] shall be used to indicate requirements, see [7, Standardization Template].

Please note: By intent, TPS documents (and their traceable items) do not trace up to an RS (requirement item).

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000012_e81147e93aac5779556dd5d54ca46a116f03ef8d2bf8a53db09fbee901ddc180.png)

## 2 ARXML Serialization Rules

## 2.1 Physical Level

## 2.1.1 File separation

[TPS\_ASR\_00001] File separation ⌈ An AUTOSAR model may be shipped in several AUTOSAR XML description files. ⌋

## Example 2.1

Some files could contain data types others could contain interfaces, etc.

## 2.1.2 File names

[TPS\_ASR\_00002] File Name Extension: .arxml ⌈ AUTOSAR XML descriptions shall use the file extension '.arxml' (short for AUTOSAR XML). ⌋

[TPS\_ASR\_00003] File Name Length ⌈ The maximum length of the filename is restricted to 255 characters. ⌋

## 2.2 Data Format

In order to support a direct comparison of AUTOSAR XML descriptions with a text comparison tool it is essential that the XML is generated in a reliable and standardized manner.

## 2.2.1 XML Character Encoding

[TPS\_ASR\_00004] UTF-8 Character Encoding ⌈ The character encoding of AUTOSAR XML descriptions shall be UTF-8. No other encodings are allowed. ⌋

[TPS\_ASR\_00005] UTF-8 Encoding in XML Declaration ⌈ AUTOSAR XML descriptions shall start with an XML declaration that declares UTF-8 encoding. ⌋

```
Example 2.2
```

```
<?xml ....
```

encoding="UTF-8"?&gt;

[TPS\_ASR\_00006] Avoid UTF BOM ⌈ AUTOSAR XML descriptions should NOT start with a 'UTF Byte Order Mask' (BOM). ⌋

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000013_3e5ce72ea1f9b06825e2088891b4bec3745950d0d3d292e60dc55c7ecd76f91f.png)

The byte order mask is a Unicode character that can be used at the start of a text stream in order to communicate information about:

- The fact that the stream is encoded in Unicode
- Which Unicode encoding is used (UTF-8, UTF-16, ...)
- The endianness of the Unicode encoding

According to [TPS\_ASR\_00004] and [TPS\_ASR\_00005] the character encoding of AUTOSAR XML descriptions shall be UTF-8 and this information shall be explicitly described in the XML declaration.

UTF-8 is agnostic of the endianness. Thus, using a BOM does not add additional information.

## 2.2.2 XML Version

[TPS\_ASR\_00007] XML Version 1.0 ⌈ AUTOSAR XML descriptions shall conform to XML version 1.0 [8]. No other XML version is allowed. ⌋

[TPS\_ASR\_00008] XML Version 1.0 in XML Declaration ⌈ AUTOSAR XML descriptions shall start with an XML declaration that declares XML version 1.0 [8]. ⌋

## Example 2.3

<!-- formula-not-decoded -->

## 2.2.3 XML Comments and Processing Instructions

[TPS\_ASR\_00009] XML Comments ⌈ AUTOSAR XML descriptions may contain XML comments. ⌋

Note: XML comments do not contribute to the actual AUTOSAR model. AUTOSAR tools may silently ignore XML comments and do not need to serialize them again.

[TPS\_ASR\_00010] XML Processing Instructions ⌈ An AUTOSAR XML description may contain XML processing instructions. 1 ⌋

Note: AUTOSAR tools may silently ignore XML Processing instructions and do not need to serialize them again.

1 The only exception from this rule is the declaration of the XML version and the XML character encoding. These processing instructions shall be supported as required by [TPS\_ASR\_00005] and [TPS\_ASR\_00008]

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000014_ab3843d78a0d55865e2900178ca1ea8cb509a884a5cf7486f57d4f2cd86579f5.png)

## 2.2.4 XML Root Element

Traditionally, AUTOSAR has implemented a three-element version scheme consisting of major, minor, and patch version. Versions specified this way have been used in ARXML files as part of the definition of the xsi:schemaLocation , for example:

xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR\_4-3-0.xsd"

With the advent of the AUTOSAR adaptive platform, AUTOSAR decided to implement a different versioning scheme for the releases of the adaptive platform (the classic platform would just keep the existing approach to versioning).

This new version scheme for the adaptive platform consists of just two elements, the year and month of release.

The original approach was to simply use the two-element scheme of the adaptive releases also for the definition of the xsi:schemaLocation for ARXML files containing models for the adaptive platform.

xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR\_2017-03.xsd"

Over time, this approach would have created a hard-to-disentangle history of threeelement and two-element values for xsi:schemaLocation and it would have been hard to guess which releases of the AUTOSAR XML Schema were actually backwardscompatible to a given ARXML file.

In order to mitigate the problem, AUTOSAR also decided to invent a completely new versioning scheme for the schema releases, independent of whether the individual schema release would be triggered by the AUTOSAR classic platform or the AUTOSAR adaptive platform.

The new versioning scheme for being used in the xsi:schemaLocation foresees the existence of just one element, a positive number that is increased with every AUTOSAR release, whether the release focuses on the classic or adaptive platform does not matter.

xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR\_00044.xsd"

Each value of the one element in the xsi:schemaLocation can be unambiguously identified with a specific AUTOSAR release. Plus, it is still easily possible to understand the backwards compatibility status of a given ARXML file.

The XML schema contains the latest releases of the AUTOSAR standards. This means that there is no dedicated AUTOSAR XML schema that contains only model elements of AUTOSAR classic or adaptive platform.

[TPS\_ASR\_00011] AUTOSAR XML Namespace ⌈ The AUTOSAR XML namespace for all AUTOSAR XML elements and attributes is http://autosar.org/schema/r&lt;major&gt;.&lt;minor&gt;.

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000015_7185653424d04884843fe34ed5b2d083be68b2ca73b4d1a11131f99098bf2fbb.png)

The namespace is kept across multiple releases of the AUTOSAR XML Schema as long as backward compatibility is kept. &lt;major&gt; and &lt;minor&gt; are the major and minor version numbers of the AUTOSAR release that starts a sequence of backwards compatible AUTOSAR XML Schema. ⌋

## Example 2.4

The XML namespace http://autosar.org/schema/r4.0 corresponds to the AUTOSAR XML Schema of AUTOSAR releases 4.0.1. The AUTOSAR XML Schema of the following releases (4.0.2, 4.0.3, 4.1.0, 4.1.1, 4.1.2, 4.1.3, 4,2.1, 4.2.2, 4.3.0, etc.) are intended to be backwards compatible to this release.

[TPS\_ASR\_00017] AUTOSAR XML Namespace Declaration ⌈ The AUTOSAR XML namespace is the default namespace. No namespace prefix shall be applied for AUTOSAR elements. ⌋

## Example 2.5

&lt;AUTOSAR xmlns='http://autosar.org/schema/r4.0' ... &gt; instead of &lt;AR:AUTOSAR xmlns:AR='http://autosar.org/schema/r4.0' ... &gt;

[TPS\_ASR\_00018] No Third-Party XML Namespaces ⌈ The only valid XML namespaces that are allowed in AUTOSAR XML descriptions are:

- the AUTOSAR XML namespace (http://autosar.org/schema/r&lt;major&gt;.&lt;minor&gt;) [TPS\_ASR\_00017] and
- the XML Schema Instance namespace (http://www.w3.org/2001/XMLSchemainstance)

No other Third-Party XML namespaces are allowed. ⌋

[TPS\_ASR\_00012] AUTOSAR Revision Declaration ⌈ The AUTOSAR XML description shall declare the AUTOSAR revision which was the basis for its creation via the schema location hint URI [TPS\_ASR\_00013] that is mapped to the AUTOSAR namespace [TPS\_ASR\_00011] in the xsi:schemaLocation attribute.

The attribute xsi:schemaLocation and the declaration of the AUTOSAR schema location hint for the AUTOSAR namespace is mandatory. ⌋

Note: According to the W3C XML Schema specification [9], chapter 4.3.2 'How schema definitions are located on the Web', the attribute xsi:schemalocation specifies pairs of URI references (one for the XML namespace, and one for a hint as to the location of a schema document defining names for that XML namespace).

It is expected that a tool that validates a AUTOSAR XML descriptions is able to identify an appropriate XML Schema document in its own resources.

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000016_e81147e93aac5779556dd5d54ca46a116f03ef8d2bf8a53db09fbee901ddc180.png)

This approach allows the validation of AUTOSAR XML descriptions against newer AUTOSAR XML Schema as long as the AUTOSAR XML Schema is backwards compatible.

Additionally, the tool can try to validate the AUTOSAR XML description against an older AUTOSAR XML Schema as long as the AUTOSAR XML description does not use newer features.

## Example 2.6

Example of a AUTOSAR revision declaration for AUTOSAR revision 4.3.0:

```
<AUTOSAR ... xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_4-3-0.xsd> </AUTOSAR>
```

[TPS\_ASR\_00013] Pattern for AUTOSAR XML Schema location hint URI ⌈ The AUTOSAR XML Schema location hint URI in the AUTOSAR XML description shall be the file name of a XML Schema document provided by AUTOSAR. This file name follows the pattern:

```
AUTOSAR_{number}.xsd
```

{number} corresponds to the specific AUTOSAR release the given AUTOSAR XML Schema belongs to.

In particular no path shall be part of the AUTOSAR XML Schema location hint URI . ⌋

Example of AUTOSAR XML Root Element is provided in the listing below:

```
<?xml version=''1.0 '' encoding=''UTF-8 '' ?> <AUTOSAR xmlns:xsi=''http://www.w3.org/2001/XMLSchema-instance '' xsi:schemaLocation=''{AUTOSAR XML Namespace} {Revision Hint URI} '' xmlns=''{AUTOSAR XML Namespace} '' > <!-- model content --> </AUTOSAR>
```

## 2.2.5 XML Formatting / Indention

The formatting and indention that is specified in this section does not change the semantics of the AUTOSAR model.

The main purpose is the reduction of meaningless differences when comparing two AUTOSAR XML descriptions using textual diff tools. The XML description should be formatted as shown in [TPS\_ASR\_00019].

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000017_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

## [TPS\_ASR\_00019] Formating of AUTOSAR XML Descriptions

⌈

| Applied to                                                                    | Strategy                                 | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------------------------------------------------------------------------------|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| default approach                                                              | NewLine : Element is a block of its own  | NewLine means in particular: • indentation should be 2 characters per level • the start tag of the element should be on a new line • the XML attributes should be sorted alphabetically. If more than one XML attribute, each one should be on its own line • the start should be indented according to the nesting level of XML tag • the end tag should be on a new line and indented like the start tag • the content should be indented one step more than the start tag |
| Primitives (either modeled as UML-attribute or as aggregation of a primitive) | OneLine Element is displayed in one line | The element should start on a new line. The end tag should be in the same line as the start tag and the content of the element.                                                                                                                                                                                                                                                                                                                                              |
| Properties of ≪ atpMixedString ≫                                              | InLine : Element is floating within text | Surrounding whitespace of the element should not be changed. No new line should be inserted before or after the tags. Whitespace within the element should not be changed. In the following example the element <E> is formatted according to the InLine approach. <L-1 L="EN">This                                                                                                                                                                                          |
| VerbatimString elements with xml:space set to preserve                        | keepWhitespace                           | White space in the element should be kept as is.                                                                                                                                                                                                                                                                                                                                                                                                                             |
| elements with no xml:space or set to default                                  | normalizeWhitespace                      | Normalize whitespace includes: • leading and trailing whitespace should be removed • consecutive white spaces should be replaced by a single blank • no wrapping should be performed • carriage returns should be replaced by blank • child(inline)-elements should be treated as one non whitespace character                                                                                                                                                               |

⌋

## The following example 2.1 illustrates these approaches:

```
<UNIT> <SHORT-NAME> Perc </SHORT-NAME> <!--OneLine --> <DESC> <!--NewLine --> <L-2 L="EN"> a percentage... </L-2> <!--OneLine --> </DESC> <DISPLAY-NAME> % </DISPLAY-NAME> <!--OneLine --> </UNIT> <UNIT> <SHORT-NAME> PercPerSec </SHORT-NAME> <!--OneLine --> <DESC> <!--NewLine --> <L-2 L="EN"> time-derivative of percent </L-2> <!--NewLine NormalizeWhitespace --> </DESC> <DISPLAY-NAME> %/s </DISPLAY-NAME> <!--OneLine -->
```

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000018_7e45959ba201995117b5da0d880b605115afc4bf23320d2f4955a9c9fa460f34.png)

&lt;/UNIT&gt;

⌋

```
Example of a valid AUTOSAR XML description according to [TPS_ASR_00016]: <?xml version="1.0" encoding="UTF-8"?> <AUTOSAR xmlns="http://autosar.org/schema/r4.0"
```

## Listing 2.1: Serialization Example

[TPS\_ASR\_00015] Empty elements represented by start-end tag pairs ⌈ Empty elements should be serialized as start/end tag, not as 'emptytag'. ⌋

## Example 2.7

An empty VALUE tag should be serialized as &lt;VALUE&gt;&lt;/VALUE&gt; instead of the technically possible alternative &lt;VALUE/&gt;.

[TPS\_ASR\_00016] No empty wrappers ⌈ Some attributes and references in AUTOSAR models are mapped to a hierarchy of two or more XML elements.

The AUTOSAR XML description should not contain incomplete hierarchies. The semantics of those incomplete hierarchies is equivalent to 'the value is not set'.

These rules applies for attributes, aggregations and references for which the following XML Schema production rules apply [1]:

- [TPS\_XMLSPR\_00008] XML Schema production rule: composite property representation (1111)
- [TPS\_XMLSPR\_00009] XML Schema production rule: composite property representation (1101)
- [TPS\_XMLSPR\_00023] XML Schema production rule: composite property representation (1100)
- [TPS\_XMLSPR\_00022] XML Schema production rule: composite property representation (1011)
- [TPS\_XMLSPR\_00010] XML Schema production rule: composite property representation (1001)
- [TPS\_XMLSPR\_00011] XML Schema production rule: composite property representation (0111)
- [TPS\_XMLSPR\_00012] XML Schema production rule: composite property representation (0101)
- [TPS\_XMLSPR\_00014] XML Schema production rule: composite property representation (0011)
- [TPS\_XMLSPR\_00017] XML Schema production rule: reference property representation with role wrapper element

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000019_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

```
xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" <!-- .... --> </AUTOSAR>
```

xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR\_00055.xsd"&gt; Listing 2.2: Valid example for hierarchy Example of an invalid AUTOSAR XML description according to [TPS\_ASR\_00016]:

```
<?xml version="1.0" encoding="UTF-8"?> <AUTOSAR xmlns="http://autosar.org/schema/r4.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR_00055.xsd"> <AR-PACKAGES> </AR-PACKAGES> </AUTOSAR>
```

Listing 2.3: Invalid example for hierarchy

The AUTOSAR meta model explicitly defines if the order of elements that are owned by an attribute is relevant. The order of an attribute is relevant if

- the attribute is owned by a mixed content class (a class with stereotype «atpMixed» or «atpMixedString» as defined by [TPS\_GST\_00024], [TPS\_GST\_ 00025], [TPS\_GST\_00032] in [10]) or
- the attribute with upper multiplicity &gt; 1 is flagged as {ordered} according to the UML specification [11].

Tools shall not change the order of elements whose order is semantically relevant. However, if the order of elements is not relevant, then a tool may serialize the elements in an arbitrary order.

This often results in meaningless differences when comparing AUTOSAR XML descriptions using textual diff tools. In order to reduce those meaningless differences the following rules should apply.

[TPS\_ASR\_00014] Sorting elements if their order is semantically meaningless ⌈ Attributes with upper multiplicity greater than 1 whose order of elements is semantically meaningless (i.e. the collection is not qualified as {ordered} and not owned by a class with stereotype ≪ atpMixed ≫ or ≪ atpMixedString ≫ ) should be serialized using the following heuristics:

1. If the AUTOSAR meta model decorates the aggregation or reference with stereotype ≪ atpSplitable ≫ , then the contained elements shall be sorted alphabetically in ascending order using a key that is calculated according to the expression mentioned in the generated atp.Splitkey.

If, for example, the tag atp.Splitkey is set to the value ' shortName,variationPoint.shortLabel ', then the elements shall be sorted by a sorting key that is calculated out of the concatenation of the values of the OCL expressions in the atp.Splitkey :

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000020_ebc3974a7c423e5081aec511bc4c97099eb5d6d7b9e8d59e7c90d53240473f21.png)

shortName + ',' + variationPoint.shortLabel .

2. If no decoration with ≪ atpSplitable ≫ exists, then the sorting key shall be constructed of all properties of the aggregated class stereotyped with ≪ atpIdentityContributor ≫ , for example:

shortName,shortLabel,variationPoint.shortLabel .

An element, where the value of a property that is decorated with the stereotype ≪ atpIdentityContributor ≫ exists, precedes in the sorting order another element where the value of this property does not exist.

If the attribute is of kind reference , then the following rule applies: The sorting key is either the specified absolute shortName path, see [TPS\_GST\_00169], or the combination of the base attribute with the relative path according to [TPS\_ GST\_00170].

In case of array elements, the index is also appended to the sorting key.

The strategy for calculation of the sort key might not be able to calculate unique keys for all sets of elements. This is a known limitation.

For those cases, the producing tool should define its own custom strategy in order to ensure deterministic serialization of elements for which the order is semantically meaningless. ⌋

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000021_ccf7e65e68954fc6e4cf607c615e5813ae9a96626dd126c3009c28a9dc93afc5.png)

## A Reference Material

The content of this appendix chapter is informative in nature and shall not be considered as normative content.

This chapter contains some relevant reference material for this specification.

## A.1 Abbreviations

The following table contains a list of abbreviations used in the scope of this document along with the spelled-out meaning of each of the abbreviations.

Table A.1: Abbreviations used in the scope of this Document

| Abbreviation   | Meaning                       |
|----------------|-------------------------------|
| BOM            | Byte Order Mark               |
| UTF            | Unicode Transformation Format |
| W3C            | World Wide Web Consortium     |
| XML            | Extensible Markup Language    |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000022_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

## B Change history of AUTOSAR traceable items

The content of this appendix chapter is informative in nature and shall not be considered as normative content.

## B.1 Traceable item history of this document according to AUTOSAR Release R4.3.0

## B.1.1 Added Specification Items

| ID              | Heading                            | Origin in R4.2.2                                                                                            |
|-----------------|------------------------------------|-------------------------------------------------------------------------------------------------------------|
| [TPS_ASR_00001] | File separation                    | Extends: [TR_IOAT_00010] AUTOSAR tool SHALL support sets of files                                           |
| [TPS_ASR_00002] | File Name Extension: .arxml        | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text) |
| [TPS_ASR_00003] | File Name Length                   | Subset of: [TR_IOAT_00069]                                                                                  |
| [TPS_ASR_00004] | UTF-8 Character Encoding           | Replaces: [TR_APRXML_00049] UTF-8 Character Encoding                                                        |
| [TPS_ASR_00005] | UTF-8 Encoding in XML Declaration  | Replaces: [TR_APRXML_00050] UTF-8 Encoding in XML Declaration                                               |
| [TPS_ASR_00006] | Avoid UTF BOM                      | Replaces: [TR_APRXML_00051] Avoid UTF BOM                                                                   |
| [TPS_ASR_00007] | XML version 1.0                    | Subset of: [TR_IOAT_00012] AUTOSAR tool SHALL support AUTOSAR XML descriptions                              |
| [TPS_ASR_00008] | XML version 1.0 in XML Declaration | Subset of: [TR_IOAT_00012] AUTOSAR tool SHALL support AUTOSAR XML descriptions                              |
| [TPS_ASR_00009] | XML Comments                       | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text) |
| [TPS_ASR_00010] | XML Processing Instructions        | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text) |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000023_e814c4a64b988b30ae4c4a45bd1a8734a32e014bb3104b5998ea19711751494a.png)

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000024_2bbcffb1400a4194a48ca70c71566ae39a2506932d7539c9c529535f4fdd2fe0.png)

△

Table B.1: Changed Specification Items in 4.3.0

| [TPS_ASR_00011]   | AUTOSAR XML Namespace                             | Supplements: [TR_APRXML_00035] XML schema version, Subset of: [TR_APRXML_00052] AUTOSAR namespace declaration   |
|-------------------|---------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| [TPS_ASR_00012]   | AUTOSAR Revision Declaration                      | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)     |
| [TPS_ASR_00013]   | Pattern for AUTOSAR Revision Hint URI             | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)     |
| [TPS_ASR_00014]   | Order of Elements                                 | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)     |
| [TPS_ASR_00015]   | Empty elements represented by start-end tag pairs | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)     |
| [TPS_ASR_00016]   | No empty wrappers                                 | Replaces: [TR_IOAT_00075] No empty wrappers                                                                     |
| [TPS_ASR_00017]   | No empty wrappers                                 | Replaces: [TR_IOAT_00075] No empty wrappers                                                                     |
| [TPS_ASR_00018]   | No Third-Party XML Namespaces                     | Subset of: [1] chapter 'XML description production'                                                             |
| [TPS_ASR_00019]   | Formating of AUTOSAR XML Descriptions             | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)     |

## B.1.2 Changed Specification Items

none

## B.1.3 Deleted Specification Items

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000025_ccf7e65e68954fc6e4cf607c615e5813ae9a96626dd126c3009c28a9dc93afc5.png)

## B.2 Traceable item history of this document according to AUTOSAR Release R4.3.1

- B.2.1 Added Specification Items in R4.3.1

none

- B.2.2 Changed Specification Items in R4.3.1

none

- B.2.3 Deleted Specification Items in R4.3.1

none

- B.2.4 Added Constraints in R4.3.1

none

- B.2.5 Changed Constraints in R4.3.1

none

- B.2.6 Deleted Constraints in R4.3.1

none

- B.3 Traceable item history of this document according to AUTOSAR Release R4.4.0
- B.3.1 Added Specification Items in R4.4.0

none

- B.3.2 Changed Specification Items in R4.4.0

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000026_55bc374452fa8ed89f88466185bd2cdd45c740ed7d57328b5e793aa9772ca09d.png)

## B.3.3 Deleted Specification Items in R4.4.0

none

## B.3.4 Added Constraints in R4.4.0

none

- B.3.5 Changed Constraints in R4.4.0

none

- B.3.6 Deleted Constraints in R4.4.0

none

## B.4 Traceable item history of this document according to AUTOSAR Release R19-11

## B.4.1 Added Specification Items in R19-11

none

## B.4.2 Changed Specification Items in R19-11

none

- B.4.3 Deleted Specification Items in R19-11

none

- B.4.4 Added Constraints in R19-11

none

## B.4.5 Changed Constraints in R19-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000027_ccf7e65e68954fc6e4cf607c615e5813ae9a96626dd126c3009c28a9dc93afc5.png)

## B.4.6 Deleted Constraints in R19-11

none

- B.5 Traceable item history of this document according to AUTOSAR Release R20-11
- B.5.1 Added Specification Items in R20-11

none

- B.5.2 Changed Specification Items in R20-11

none

- B.5.3 Deleted Specification Items in R20-11

none

- B.5.4 Added Constraints in R20-11

none

- B.5.5 Changed Constraints in R20-11

none

- B.5.6 Deleted Constraints in R20-11

none

- B.6 Traceable item history of this document according to AUTOSAR Release R21-11

## B.6.1 Added Specification Items in R21-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000028_ccf7e65e68954fc6e4cf607c615e5813ae9a96626dd126c3009c28a9dc93afc5.png)

## B.6.2 Changed Specification Items in R21-11

none

## B.6.3 Deleted Specification Items in R21-11

none

- B.6.4 Added Constraints in R21-11

none

- B.6.5 Changed Constraints in R21-11

none

## B.6.6 Deleted Constraints in R21-11

none

## B.7 Traceable item history of this document according to AUTOSAR Release R22-11

## B.7.1 Added Specification Items in R22-11

none

## B.7.2 Changed Specification Items in R22-11

Table B.2: Changed Specification Items in R22-11

| Number          | Heading                                                     |
|-----------------|-------------------------------------------------------------|
| [TPS_ASR_00014] | Sorting elements if their order is semantically meaningless |

## B.7.3 Deleted Specification Items in R22-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000029_55bc374452fa8ed89f88466185bd2cdd45c740ed7d57328b5e793aa9772ca09d.png)

## B.7.4 Added Constraints in R22-11

none

## B.7.5 Changed Constraints in R22-11

none

## B.7.6 Deleted Constraints in R22-11

none

## B.8 Traceable item history of this document according to AUTOSAR Release R23-11

## B.8.1 Added Specification Items in R23-11

none

## B.8.2 Changed Specification Items in R23-11

Table B.3: Changed Specification Items in R23-11

| Number          | Heading                               |
|-----------------|---------------------------------------|
| [TPS_ASR_00019] | Formating of AUTOSAR XML Descriptions |

## B.8.3 Deleted Specification Items in R23-11

none

## B.8.4 Added Constraints in R23-11

none

## B.8.5 Changed Constraints in R23-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000030_55bc374452fa8ed89f88466185bd2cdd45c740ed7d57328b5e793aa9772ca09d.png)

## B.8.6 Deleted Constraints in R23-11

none

## B.8.7 Added Advisories in R23-11

none

- B.8.8 Changed Advisories in R23-11

none

- B.8.9 Deleted Advisories in R23-11

none

## B.9 Traceable item history of this document according to AUTOSAR Release R24-11

## B.9.1 Added Specification Items in R24-11

none

- B.9.2 Changed Specification Items in R24-11

none

- B.9.3 Deleted Specification Items in R24-11

none

- B.9.4 Added Constraints in R24-11

none

## B.9.5 Changed Constraints in R24-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000031_55bc374452fa8ed89f88466185bd2cdd45c740ed7d57328b5e793aa9772ca09d.png)

## B.9.6 Deleted Constraints in R24-11

none

## B.9.7 Added Advisories in R24-11

none

- B.9.8 Changed Advisories in R24-11

none

- B.9.9 Deleted Advisories in R24-11

none

## B.10 Traceable item history of this document according to AUTOSAR Release R25-11

## B.10.1 Added Specification Items in R25-11

none

## B.10.2 Changed Specification Items in R25-11

none

- B.10.3 Deleted Specification Items in R25-11

none

- B.10.4 Added Constraints in R25-11

none

## B.10.5 Changed Constraints in R25-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000032_55bc374452fa8ed89f88466185bd2cdd45c740ed7d57328b5e793aa9772ca09d.png)

## B.10.6 Deleted Constraints in R25-11

none

## B.10.7 Added Advisories in R25-11

none

- B.10.8 Changed Advisories in R25-11

none

## B.10.9 Deleted Advisories in R25-11

none

## B.11 Traceable item history of this document according to AUTOSAR Release R26-11

## B.11.1 Added Specification Items in R26-11

none

## B.11.2 Changed Specification Items in R26-11

none

- B.11.3 Deleted Specification Items in R26-11

none

- B.11.4 Added Constraints in R26-11

none

## B.11.5 Changed Constraints in R26-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000033_6584415aedd284c3f7ce0cf30412d012ed2ba2cffdb51d65c13da66816436990.png)

## B.11.6 Deleted Constraints in R26-11

none

## B.11.7 Added Advisories in R26-11

none

## B.11.8 Changed Advisories in R26-11

none

## B.11.9 Deleted Advisories in R26-11

none

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000034_3e5ce72ea1f9b06825e2088891b4bec3745950d0d3d292e60dc55c7ecd76f91f.png)

## C Glossary

The content of this appendix chapter is informative in nature and shall not be considered as normative content.

- Artifact This is a Work Product Definition that provides a description and definition for tangible work product types. Artifacts may be composed of other artifacts ([12]).

At a high level, an artifact is represented as a single conceptual file.

- AUTOSAR Tool This is a software tool which supports one or more tasks defined as AUTOSAR tasks in the methodology. Depending on the supported tasks, an AUTOSAR tool can act as an authoring tool, a converter tool, a processor tool or as a combination of those (see separate definitions).
- AUTOSAR Authoring Tool An AUTOSAR Tool used to create and modify AUTOSAR XML Descriptions. Example: System Description Editor.
- AUTOSAR Converter Tool An AUTOSAR Tool used to create AUTOSAR XML files by converting information from other AUTOSAR XML files. Example: ECU Flattener
- AUTOSAR Definition This is the definition of parameters which can have values. One could say that the parameter values are Instances of the definitions. But in the meta model hierarchy of AUTOSAR, definitions are also instances of the meta model and therefore considered as a description. Examples for AUTOSAR definitions are: PortPrototype , PostBuildVariantCriterion , SwSystemconst .
- AUTOSAR XML Description In AUTOSAR this means 'filled Template'. In fact an AUTOSAR XML description is the XML representation of an AUTOSAR model.

The AUTOSAR XML description can consist of several files. Each individual file represents an AUTOSAR partial model and shall validate successfully against the AUTOSAR XML schema.

- AUTOSAR Meta-Model This is an UML2.0 model that defines the language for describing AUTOSAR systems. The AUTOSAR meta-model is an UML representation of the AUTOSAR templates. UML2.0 class diagrams are used to describe the attributes and their interrelationships. Stereotypes, UML tags and OCL expressions (object constraint language) are used for defining specific semantics and constraints.
- AUTOSAR Meta-Model Tool The AUTOSAR Meta-Model Tool is the tool that generates different views (class tables, list of constraints, diagrams, XML Schema etc.) on the AUTOSAR meta-model.
- AUTOSAR Model This is a representation of an AUTOSAR product. The AUTOSAR model represents aspects suitable to the intended use according to the AUTOSAR methodology.

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000035_7185653424d04884843fe34ed5b2d083be68b2ca73b4d1a11131f99098bf2fbb.png)

Strictly speaking, this is an instance of the AUTOSAR meta-model. The information contained in the AUTOSAR model can be anything that is representable according to the AUTOSAR meta-model.

- AUTOSAR Partial Model In AUTOSAR, the possible partitioning of models is marked in the meta-model by ≪ atpSplitable ≫ . One partial model is represented in an AUTOSAR XML description by one file. The partial model does not need to fulfill all semantic constraints applicable to an AUTOSAR model.
- AUTOSAR Processor Tool An AUTOSAR Tool used to create non-AUTOSAR files by processing information from AUTOSAR XML files. Example: RTE Generator
- AUTOSAR Specification Element An AUTOSAR Specification Element is a named element that is part of an AUTOSAR specification. Examples: requirement, constraint, specification item, class or attribute in the meta model, methodology, deliverable, methodology activity, model element, bsw module etc.
- AUTOSAR Template The term 'Template' is used in AUTOSAR to describe the format different kinds of descriptions. The term template comes from the idea, that AUTOSAR defines a kind of form which shall be filled out in order to describe a model. The filled form is then called the description.

In fact the AUTOSAR templates are now defined as a meta-model.

- AUTOSAR Validation Tool A specialized AUTOSAR Tool which is able to check an AUTOSAR model against the rules defined by a profile.
- AUTOSAR XML Schema This is a W3C XML schema that defines the language for exchanging AUTOSAR models. This Schema is derived from the AUTOSAR meta-model. The AUTOSAR XML Schema defines the AUTOSAR data exchange format.
- Blueprint This is a model from which other models can be derived by copy and refinement. Note that in contrast to meta model resp. types, this process is not an instantiation.
- Instance Generally this is a particular exemplar of a model or of a type.
- Life Cycle Life Cycle is the course of development/evolutionary stages of a model element during its life time.
- Meta-Model This defines the building blocks of a model. In that sense, a Meta-Model represents the language for building models.
- Meta-Data This includes pertinent information about data, including information about the authorship, versioning, access-rights, timestamps etc.
- Model A Model is an simplified representation of reality. The model represents the aspects suitable for an intended purpose.
- Partial Model This is a part of a model which is intended to be persisted in one particular artifact.

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000036_ebc3974a7c423e5081aec511bc4c97099eb5d6d7b9e8d59e7c90d53240473f21.png)

- Pattern in GST This is an approach to simplify the definition of the meta model by applying a model transformation. This transformation creates an enhanced model out of an annotated model.
- Property A property is a structural feature of an object. As an example a 'connector' has the properties 'receive port' and 'send port'.

Properties are made variant by the ≪ atpVariation ≫ .

- Prototype This is the implementation of a role of a type within the definition of another type. In other words a type may contain Prototypes that in turn are typed by 'Types'. Each one of these prototypes becomes an instance when this type is instantiated.
- Type A type provides features that can appear in various roles of this type.
- Value This is a particular value assigned to a 'Definition'.
- Variability Variability of a system is its quality to describe a set of variants. These variants are characterized by variant specific property settings and / or selections. As an example, such a system property selection manifests itself in a particular 'receive port' for a connection.

This is implemented using the ≪ atpVariation ≫ .

- Variant A system variant is a concrete realization of a system, so that all its properties have been set respectively selected. The software system has no variability anymore with respect to the binding time.

This is implemented using EvaluatedVariantSet .

- Variation Binding A variant is the result of a variation binding process that resolves the variability of the system by assigning particular values/selections to all the system's properties.

This is implemented by VariationPoint .

- Variation Binding Time The variation binding time determines the step in the methodology at which the variability given by a set of variable properties is resolved.

This is implemented by vh.latestBindingTime at the related properties.

- Variation Definition Time The variation definition time determines the step in the methodology at which the variation points are defined.
- Variation Point A variation point indicates that a property is subject to variation. Furthermore, it is associated with a condition and a binding time which define the system context for the selection / setting of a concrete variant.

This is implemented by VariationPoint .

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000037_5f3871fd79989c1800ce6691a73cb61de35659119916838c502e82807ccd3739.png)

## D Mentioned Class Tables

For the sake of completeness, this chapter contains a set of class tables representing meta-classes mentioned in the context of this document but which are not contained directly in the scope of describing specific meta-model semantics.

| Class            | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                                                                                                                                 |
|------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note             | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true                                                                                                              |
| Base             | ARObject                                                                                                                   | ARObject                                                                                                                   | ARObject                                                                                                                   | ARObject                                                                                                                                                                                                                                |
| Attribute        | Type                                                                                                                       | Mult.                                                                                                                      | Kind                                                                                                                       | Note                                                                                                                                                                                                                                    |
| adminData        | AdminData                                                                                                                  | 0..1                                                                                                                       | aggr                                                                                                                       | This represents the administrative data of an Autosar file. Tags: atp.Splitkey=adminData xml.sequenceOffset=10                                                                                                                          |
| arPackage        | ARPackage                                                                                                                  | *                                                                                                                          | aggr                                                                                                                       | This is the top level package in an AUTOSAR model. Stereotypes: atpVariation Tags: atp.Splitkey=arPackage, arPackage.shortName, ar Package.variationPoint.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=30 |
| fileInfo Comment | FileInfoComment                                                                                                            | 0..1                                                                                                                       | aggr                                                                                                                       | This represents a possibility to provide a structured comment in an AUTOSAR file. Stereotypes: atpStructuredComment Tags: atp.Splitkey=fileInfoComment xml.roleElement=true xml.sequenceOffset=-10                                      |
| introduction     | DocumentationBlock                                                                                                         | 0..1                                                                                                                       | aggr                                                                                                                       | This represents an introduction on the Autosar file. It is intended for example to represent disclaimers and legal notes. Tags: atp.Splitkey=introduction xml.sequenceOffset=20                                                         |

Table D.1: AUTOSAR

| Class   | EvaluatedVariantSet                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note    | This meta class represents the ability to express if a set of ARElements is able to support one or more particular variants. In other words, for a given set of evaluatedElements this meta class represents a table of evaluated variants, where each PredefinedVariant represents one column. In this column each descendant sw SystemconstantValue resp. postbuildVariantCriterionValue represents one entry. In a graphical representation each swSystemconstantValueSet / postBuildVariantCriterionValueSet could be used as an intermediate headline in the table column. If the approvalStatus is "APPROVED" it expresses that the collection of CollectableElements is known be valid for the given evaluatedVariants. Note that the EvaluatedVariantSet is a CollectableElement. This allows to establish a hierarchy of EvaluatedVariantSets. Tags: atp.recommendedPackage=EvaluatedVariantSets |
| Base    | ARElement , ARObject , CollectableElement , Identifiable , MultilanguageReferrable , Packageable Element , Referrable                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000038_bb704b1b56ff260a3571bedbc7f9c0ca560a254680635484ad40312e54be010e.png)

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000039_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

△

| Class             | EvaluatedVariantSet   | EvaluatedVariantSet   | EvaluatedVariantSet   | EvaluatedVariantSet                                                                                                                                                                                                                                                                                                         |
|-------------------|-----------------------|-----------------------|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Aggregated by     | ARPackage.element     | ARPackage.element     | ARPackage.element     | ARPackage.element                                                                                                                                                                                                                                                                                                           |
| Attribute         | Type                  | Mult.                 | Kind                  | Note                                                                                                                                                                                                                                                                                                                        |
| approvalStatus    | NameToken             | 0..1                  | attr                  | Defines the approval status of a predefined variant. Two values are predefined: "APPROVED" and "REJECTED": • Approved variants are known to work. • Rejected variants are known NOT to work. Further values can be approved on a per-company basis; within AUTOSAR only "APPROVED" and "REJECTED" should be recognized.     |
| evaluated Element | CollectableElement    | *                     | ref                   | This represents a particular element which is evaluated in context of the EvaluatedVariants. The approvalStatus applies to this element (and all of its descendants). In other words, the referenced elements are those that were considered when the predefined variant was evaluated. Tags: atp.Splitkey=evaluatedElement |
| evaluated Variant | PredefinedVariant     | *                     | ref                   | This metaclass represents one particular variant which was evaluated. LowerMultiplicity is set to 0 to support a stepwise approach. Tags: atp.Splitkey=evaluatedVariant                                                                                                                                                     |

Table D.2: EvaluatedVariantSet

Table D.3: PortPrototype

| Class         | PortPrototype (abstract)                                                                   | PortPrototype (abstract)                                                                   | PortPrototype (abstract)                                                                   | PortPrototype (abstract)                                                                   |
|---------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| Note          | Base class for the ports of an AUTOSAR software component.                                 | Base class for the ports of an AUTOSAR software component.                                 | Base class for the ports of an AUTOSAR software component.                                 | Base class for the ports of an AUTOSAR software component.                                 |
| Base          | ARObject , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable | ARObject , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable | ARObject , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable | ARObject , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable |
| Subclasses    | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                              | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                              | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                              | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                              |
| Aggregated by | AtpClassifier .atpFeature, SwComponentType .port                                           | AtpClassifier .atpFeature, SwComponentType .port                                           | AtpClassifier .atpFeature, SwComponentType .port                                           | AtpClassifier .atpFeature, SwComponentType .port                                           |
| Attribute     | Type                                                                                       | Mult.                                                                                      | Kind                                                                                       | Note                                                                                       |
| -             | -                                                                                          | -                                                                                          | -                                                                                          | -                                                                                          |

Table D.4: PostBuildVariantCriterion

| Class         | PostBuildVariantCriterion                                                                                                            | PostBuildVariantCriterion                                                                                                            | PostBuildVariantCriterion                                                                                                            | PostBuildVariantCriterion                                                                                                            |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Note          | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions                | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions                | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions                | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions                |
| Base          | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable |
| Aggregated by | ARPackage.element                                                                                                                    | ARPackage.element                                                                                                                    | ARPackage.element                                                                                                                    | ARPackage.element                                                                                                                    |
| Attribute     | Type                                                                                                                                 | Mult.                                                                                                                                | Kind                                                                                                                                 | Note                                                                                                                                 |
| compuMethod   | CompuMethod                                                                                                                          | 0..1                                                                                                                                 | ref                                                                                                                                  | The compuMethod specifies the possible values for the variant criterion serving as an enumerator. Tags: atp.Splitkey=compuMethod     |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000040_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

Table D.5: Ref

| Primitive      | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note           | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string |
| Attribute      | Type                                                                                                                                                                                                                                                                                                                                                                                                                                | Mult.                                                                                                                                                                                                                                                                                                                                                                                                                               | Kind                                                                                                                                                                                                                                                                                                                                                                                                                                | Note                                                                                                                                                                                                                                                                                                                                                                                                                                |
| base           | Identifier                                                                                                                                                                                                                                                                                                                                                                                                                          | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                | attr                                                                                                                                                                                                                                                                                                                                                                                                                                | This attribute reflects the base to be used for this reference. Tags: xml.attribute=true                                                                                                                                                                                                                                                                                                                                            |
| blueprintValue | String                                                                                                                                                                                                                                                                                                                                                                                                                              | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                | attr                                                                                                                                                                                                                                                                                                                                                                                                                                | This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=valid xml.attribute=true                                                                                                                                                                                                                                                                     |
| index          | PositiveInteger                                                                                                                                                                                                                                                                                                                                                                                                                     | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                | attr                                                                                                                                                                                                                                                                                                                                                                                                                                | This attribute supports the use case to point on specific elements in an array. This is in particular required if arrays are used to implement particular data objects. The counting of array indices starts with the value 0, i.e. the index of the first array element is 0. Tags: xml.attribute=true                                                                                                                             |

Table D.6: Referrable

| Class              | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                              | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                              | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                              | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                              |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note               | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                              | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                              | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                              | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                              |
| Base               | ARObject                                                                                                                                                                                                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                                                                                                                                                                                           |
| Subclasses         | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Tp ConnectionIdent | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Tp ConnectionIdent | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Tp ConnectionIdent | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Tp ConnectionIdent |
| Attribute          | Type                                                                                                                                                                                                                                                                                                                                                                                                               | Mult.                                                                                                                                                                                                                                                                                                                                                                                                              | Kind                                                                                                                                                                                                                                                                                                                                                                                                               | Note                                                                                                                                                                                                                                                                                                                                                                                                               |
| shortName          | Identifier                                                                                                                                                                                                                                                                                                                                                                                                         | 1                                                                                                                                                                                                                                                                                                                                                                                                                  | attr                                                                                                                                                                                                                                                                                                                                                                                                               | This specifies an identifying shortName for the object. It needs to be unique within its context and is intended for humans but even more for technical reference. Stereotypes: atpIdentityContributor Tags: xml.enforceMinMultiplicity=true xml.sequenceOffset=-100                                                                                                                                               |
| shortName Fragment | ShortNameFragment                                                                                                                                                                                                                                                                                                                                                                                                  | *                                                                                                                                                                                                                                                                                                                                                                                                                  | aggr                                                                                                                                                                                                                                                                                                                                                                                                               | This specifies how the Referrable.shortName is composed of several shortNameFragments. Tags: atp.Splitkey=shortNameFragment xml.sequenceOffset=-90                                                                                                                                                                                                                                                                 |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000041_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

| Class           | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note            | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts |
| Base            | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable                                                                                                                                                                                                                                         | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable                                                                                                                                                                                                                                         | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable                                                                                                                                                                                                                                         | ARElement , ARObject , AtpDefinition , CollectableElement , Identifiable , MultilanguageReferrable , PackageableElement , Referrable                                                                                                                                                                                                                                         |
| Aggregated by   | ARPackage.element                                                                                                                                                                                                                                                                                                                                                            | ARPackage.element                                                                                                                                                                                                                                                                                                                                                            | ARPackage.element                                                                                                                                                                                                                                                                                                                                                            | ARPackage.element                                                                                                                                                                                                                                                                                                                                                            |
| Attribute       | Type                                                                                                                                                                                                                                                                                                                                                                         | Mult.                                                                                                                                                                                                                                                                                                                                                                        | Kind                                                                                                                                                                                                                                                                                                                                                                         | Note                                                                                                                                                                                                                                                                                                                                                                         |
| swDataDef Props | SwDataDefProps                                                                                                                                                                                                                                                                                                                                                               | 0..1                                                                                                                                                                                                                                                                                                                                                                         | aggr                                                                                                                                                                                                                                                                                                                                                                         | This denotes the data definition properties of the system constant. This supports to express the limits and optionally a conversion within the internal to physical values by a compu method. Tags: atp.Splitkey=swDataDefProps xml.sequenceOffset=40                                                                                                                        |

Table D.7: SwSystemconst

| Class                      | VariationPoint                                                                                                                                                                                                                          | VariationPoint                                                                                                                                                                                                                          | VariationPoint                                                                                                                                                                                                                          | VariationPoint                                                                                                                                                                                                                                                                               |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note                       | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariant Criterion is fulfilled. | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariant Criterion is fulfilled. | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariant Criterion is fulfilled. | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariant Criterion is fulfilled.                                                      |
| Base                       | ARObject                                                                                                                                                                                                                                | ARObject                                                                                                                                                                                                                                | ARObject                                                                                                                                                                                                                                | ARObject                                                                                                                                                                                                                                                                                     |
| Attribute                  | Type                                                                                                                                                                                                                                    | Mult.                                                                                                                                                                                                                                   | Kind                                                                                                                                                                                                                                    | Note                                                                                                                                                                                                                                                                                         |
| blueprint Condition        | DocumentationBlock                                                                                                                                                                                                                      | 0..1                                                                                                                                                                                                                                    | aggr                                                                                                                                                                                                                                    | This represents a description that documents how the variation point shall be resolved when deriving objects from the blueprint. Note that variationPoints are not allowed within a blueprintCondition. Tags: xml.sequenceOffset=28                                                          |
| desc                       | MultiLanguageOverview Paragraph                                                                                                                                                                                                         | 0..1                                                                                                                                                                                                                                    | aggr                                                                                                                                                                                                                                    | This allows to describe shortly the purpose of the variation point. Tags: xml.sequenceOffset=20                                                                                                                                                                                              |
| formalBlueprint Generator  | BlueprintGenerator                                                                                                                                                                                                                      | 0..1                                                                                                                                                                                                                                    | aggr                                                                                                                                                                                                                                    | This represents a description that documents how the variation point shall be resolved when deriving objects from the blueprint by using ARMQL. Note that variationPoints are not allowed within a formal BlueprintGenerator. Tags: atp.Status=draft xml.sequenceOffset=30                   |
| postBuildVariant Condition | PostBuildVariant Condition                                                                                                                                                                                                              | *                                                                                                                                                                                                                                       | aggr                                                                                                                                                                                                                                    | This is the set of post build variant conditions which all shall be fulfilled in order to (postbuild) bind the variation point. Tags: xml.sequenceOffset=40                                                                                                                                  |
| sdg                        | Sdg                                                                                                                                                                                                                                     | 0..1                                                                                                                                                                                                                                    | aggr                                                                                                                                                                                                                                    | An optional special data group is attached to every variation point. These data can be used by external software systems to attach application specific data. For example, a variant management system might add an identifier, an URL or a specific classifier. Tags: xml.sequenceOffset=50 |

![Image](AUTOSAR_FO_TPS_ARXMLSerializationRules_artifacts/image_000042_7b073e7982c3a07c4764bbaa3136543188e91d4f2e57ed54155f696ad6dc49ed.png)

△

Table D.8: VariationPoint

| Class      | VariationPoint     | VariationPoint   | VariationPoint   | VariationPoint                                                                                                                                                                                                                                                                                                                                                                      |
|------------|--------------------|------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| shortLabel | Identifier         | 0..1             | attr             | This provides a name to the particular variation point to support the RTE generator. It is necessary for supporting splitable aggregations and if binding time is later than codeGenerationTime, as well as some RTE conditions. It needs to be unique with in the enclosing Identifiables with the same ShortName. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=10 |
| swSyscond  | ConditionByFormula | 0..1             | aggr             | This condition acts as Binding Function for the Variation Point. Note that the multiplicity is 0..1 in order to support pure postBuild variants. Tags: xml.sequenceOffset=30                                                                                                                                                                                                        |

Table D.9: VerbatimString

| Primitive      | VerbatimString                                                                                                                                                          | VerbatimString                                                                                                                                                          | VerbatimString                                                                                                                                                          | VerbatimString                                                                                                                                                                                                                                               |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Note           | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve                                                                                      |
| Attribute      | Type                                                                                                                                                                    | Mult.                                                                                                                                                                   | Kind                                                                                                                                                                    | Note                                                                                                                                                                                                                                                         |
| blueprintValue | String                                                                                                                                                                  | 0..1                                                                                                                                                                    | attr                                                                                                                                                                    | This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true                                                                                              |
| xmlSpace       | XmlSpaceEnum                                                                                                                                                            | 0..1                                                                                                                                                                    | attr                                                                                                                                                                    | This attribute is used to signal an intention that in that element, white space should be preserved by applications. It is defined according to xml:space as declared by W3C. Tags: xml.attribute=true xml.attributeRef=true xml.name=space xml.nsPrefix=xml |