![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000000_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

| Document Title             | Feature Model Exchange Format   |
|----------------------------|---------------------------------|
| Document Owner             | AUTOSAR                         |
| Document Responsibility    | AUTOSAR                         |
| Document Identification No | 606                             |
| Document Classification    | Standard                        |

| Document Status         | Final   |
|-------------------------|---------|
| Part of AUTOSAR Release | 4.2.1   |

| Document Change History   | Document Change History    | Document Change History   |
|---------------------------|----------------------------|---------------------------|
| Release                   | Changed by                 | Description               |
| 4.2.1                     | AUTOSAR Release Management | • Added [TPS_FMDT_00064]  |
| 4.1.2                     | AUTOSAR Release Management | • Editorial changes       |
| 4.1.1                     | AUTOSAR Administration     | • Initial release         |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000001_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## Disclaimer

This specification and the material contained in it, as released by AUTOSAR, is for the purpose of information only. AUTOSAR and the companies that have contributed to it shall not be liable for any use of the specification.

The material contained in this specification is protected by copyright and other types of Intellectual Property Rights. The commercial exploitation of the material contained in this specification requires a license to such Intellectual Property Rights.

This specification may be utilized or reproduced without any modification, in any form or by any means, for informational purposes only.

For any other purpose, no part of the specification may be utilized or reproduced, in any form or by any means, without permission in writing from the publisher.

The AUTOSAR specifications have been developed for automotive applications only. They have neither been developed, nor tested for non-automotive applications.

The word AUTOSAR and the AUTOSAR logo are registered trademarks.

## Advice for users

AUTOSAR specifications may contain exemplary items (exemplary reference models, "use cases", and/or references to exemplary technical solutions, devices, processes or software).

Any such exemplary items are contained in the specifications for illustration purposes only, and they themselves are not part of the AUTOSAR Standard. Neither their presence in such specifications, nor any later documentation of AUTOSAR conformance of products actually implementing such exemplary items, imply that intellectual property rights covering such exemplary items are licensed under the same rules as applicable to the AUTOSAR Standard.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000002_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## Table of Contents

| 1 Introduction and functional Overview   | 1 Introduction and functional Overview                                                                                       | 1 Introduction and functional Overview                                                                                                                               | 9     |
|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|
|                                          | 1.1                                                                                                                          | Variant Handling in AUTOSAR . . . . . . . . . . . . . . . .                                                                                                          | 9     |
|                                          | 1.2                                                                                                                          | The case for Feature Models . . . . . . . . . . . . . . . .                                                                                                          | 9     |
|                                          | 1.3                                                                                                                          | Sample Feature Model . . . . . . . . . . . . . . . . . . . .                                                                                                         | 10    |
|                                          | 1.4                                                                                                                          | Overview . . . . . . . . . . . . . . . . . . . . .                                                                                                                   | 10    |
|                                          | 1.5                                                                                                                          | . . . . . . . Document Conventions . . . . . . . . . . . . . . . . . . . . [TPS_FMDT_00064] Usage of Life Cycle . . . . . . . . . .                                  | 11 13 |
|                                          | 1.6                                                                                                                          | Requirements Tracing . . . . . . . . . . . . . . . . . . . .                                                                                                         | 13    |
| 2                                        | Terminology                                                                                                                  | Terminology                                                                                                                                                          | 15    |
|                                          | [TPS_FMDT_00002] Definition of                                                                                               | Feature . . . . . . . . . . . . .                                                                                                                                    | 15    |
|                                          | [TPS_FMDT_00003] Definition of Feature                                                                                       | Selection . . . . . . .                                                                                                                                              | 15    |
|                                          | [TPS_FMDT_00004] Definition of Feature Model                                                                                 | . . . . . . . . .                                                                                                                                                    | 15    |
|                                          | [TPS_FMDT_00005] Definition of Product Model . . . . . . . . . .                                                             | [TPS_FMDT_00005] Definition of Product Model . . . . . . . . . .                                                                                                     | 16    |
|                                          | [TPS_FMDT_00006] Definition of Product Line Model . .                                                                        | . . . .                                                                                                                                                              | 16    |
|                                          | [TPS_FMDT_00007] Definition of Product . . . . . . . . . . .                                                                 | [TPS_FMDT_00007] Definition of Product . . . . . . . . . . .                                                                                                         | 16    |
|                                          | . . . .                                                                                                                      | . . . .                                                                                                                                                              | 16    |
|                                          | [TPS_FMDT_00008] Definition of Product Line . . . . . . . . . . . . .                                                        | [TPS_FMDT_00008] Definition of Product Line . . . . . . . . . . . . .                                                                                                | 17    |
| 3                                        | 2.1 Terminology from graph theory . . . . . . . . . . . . . . . . . Overview                                                 | 2.1 Terminology from graph theory . . . . . . . . . . . . . . . . . Overview                                                                                         | 18    |
|                                          | 3.1                                                                                                                          | Feature Model . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 18    |
|                                          | 3.2                                                                                                                          | Feature Selection . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 18    |
|                                          | 3.3                                                                                                                          | Feature Map . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 18    |
| 4                                        | Feature Model                                                                                                                | Feature Model                                                                                                                                                        | 20    |
|                                          | 4.1                                                                                                                          | Class FMFeatureModel . . . . . . . . . . . . . . . . . . [TPS_FMDT_00043] Purpose of FMFeatureModel . . . . [TPS_FMDT_00013] Feature Models are optional . . . . . . | 20 21 |
|                                          |                                                                                                                              |                                                                                                                                                                      | 21    |
|                                          | [TPS_FMDT_00001] Feature Models may be empty . . . . . .                                                                     | [TPS_FMDT_00001] Feature Models may be empty . . . . . .                                                                                                             | 21    |
|                                          | 4.1.1 Reference feature . . . . . . . . . . . . . . .                                                                        | .                                                                                                                                                                    | 21    |
|                                          | [TPS_FMDT_00035] Definition of Features of a FMFeatureModel                                                                  | [TPS_FMDT_00035] Definition of Features of a FMFeatureModel                                                                                                          | 21    |
|                                          | Feature twice . . . . . . . . . . . .                                                                                        | . .                                                                                                                                                                  | 22    |
|                                          | [constr_5020] Every FMFeature shall be contained in a FMFea-                                                                 | tureModel                                                                                                                                                            | 22    |
|                                          | . . . . . . . . . . . . . . . . . . . . [TPS_FMDT_00047] Feature models are splitable . . . . . .                            | . . . . . . . . . . . . . . . . . . . . [TPS_FMDT_00047] Feature models are splitable . . . . . .                                                                    | 22    |
|                                          | root                                                                                                                         | root                                                                                                                                                                 | 22    |
|                                          | 4.1.2 Reference . . . . . . . . . . . . . . . . . . . . .                                                                    | 4.1.2 Reference . . . . . . . . . . . . . . . . . . . . .                                                                                                            |       |
|                                          | . [TPS_FMDT_00036] Definition of Root Feature of a FMFeature-                                                                | . [TPS_FMDT_00036] Definition of Root Feature of a FMFeature-                                                                                                        | 22    |
|                                          | Model . . . . . . . . . . . . . . . . . . . . . . . . [constr_5009] Root feature shall be present if and only if the feature | Model . . . . . . . . . . . . . . . . . . . . . . . . [constr_5009] Root feature shall be present if and only if the feature                                         |       |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000003_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

|     | [constr_5008] If present, the root feature shall be part of the feature                                                                                  | [constr_5008] If present, the root feature shall be part of the feature   |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| 4.2 | model . . . . . . . . . . . . . . . . . . . . . . . . . Class FMFeature . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | 23 23                                                                     |
|     | [TPS_FMDT_00042] Purpose of FMFeature . . . . . . . . . . . . . .                                                                                        | 24                                                                        |
|     | 4.2.1 Name and Documentation of a Feature . . . . . . . . . . .                                                                                          | 24                                                                        |
|     | [TPS_FMDT_00039] Name of a FMFeature . . . . . . . . . . .                                                                                               | 24                                                                        |
|     | [TPS_FMDT_00040] Description for a FMFeature . . . . . . . .                                                                                             | 25                                                                        |
|     | 4.2.2 Intended Binding Time . .                                                                                                                          | 25                                                                        |
|     | . . . . . . . . . . . . . . . . . . [TPS_FMDT_00054] Semantics of attributes minimumIntended- BindingTime and maximumIntendedBinding-                    |                                                                           |
|     | Time . . . . . . . . . . . . . . . . . . . . . . . . . . [TPS_FMDT_00024] Attributes maximumIntendedBinding-                                             | 25                                                                        |
| 4.3 | only a hint . . . . . . . . . . . . . . . . . . . . . . . Attributes of a Feature . . . . . . . . . . . . . . . . . . . . . . . . . . FMAttributeDef . . | 25 26 26                                                                  |
|     | [TPS_FMDT_00051] Purpose of . . . . . . . .                                                                                                              |                                                                           |
|     | [constr_5026] Semantics of attributes max and min in class FMAt- tributeDef . . . . . . . . . . . . . . . . . . . . . . . . . .                          | 26                                                                        |
| 4.4 | Class FMFeatureDecomposition . . . . . . . . . . . . . . . . . .                                                                                         | 26 27                                                                     |
|     | [TPS_FMDT_00041] Purpose of FMFeatureDecomposition . . . . 4.4.1 Constraints and Terminology for FMFeatureDecomposition                                  | 27                                                                        |
|     | [TPS_FMDT_00014] Definition of Parent Feature , Child Feature                                                                                            | 27                                                                        |
|     | [constr_5005] FMFeature shall not be referenced from more than one FMFeatureDecomposition . . . . . . . . .                                              | 27                                                                        |
|     | [TPS_FMDT_00034] Definition of Underlying Graph of a FMFea- tureModel . . . . . . . . . . . . . . . . . . . . . . a                                      | 28 28                                                                     |
|     | [constr_5021] The underlying graph of a feature model shall be tree. . . . . . . . . . . . . . . . . . . . . . . . . . .                                 |                                                                           |
|     | [constr_5022] The root feature of a FMFeatureModel refers to the root of the underlying tree. . . . . . . . . . . . . . . . . .                          | 28 28                                                                     |
|     | 4.4.2 Categories of Feature Decompositions . . . . . . . . [TPS_FMDT_00015] MANDATORYFEATURE . . . . . . . . . . . .                                     | 28                                                                        |
|     | [TPS_FMDT_00016] OPTIONALFEATURE . . . . . . . . . . . . . [TPS_FMDT_00017] ALTERNATIVEFEATURE . . . . . . . .                                           | 28 28                                                                     |
|     | . . . .                                                                                                                                                  |                                                                           |
|     | [TPS_FMDT_00018] MULTIPLEFEATURE . . . . . . . . . . .                                                                                                   | 29                                                                        |
|     | 4.4.3 Attributes min and max . . . . . . . . . . . . . . . . . of                                                                                        | 29                                                                        |
|     | .                                                                                                                                                        | 29                                                                        |
|     | [TPS_FMDT_00046] Semantics of FMFeatureDecomposition . .                                                                                                 |                                                                           |
|     | . [TPS_FMDT_00012] Default values for attributes min and max FMFeatureDecomposition . . . . . . . . . . . .                                              | 29 30                                                                     |
|     | [constr_5013] Attributes min and max of FMFeatureDecomposi- tion reserved for category MULTIPLEFEATURE . .                                               | 30                                                                        |
|     | 4.4.4 Hierarchical decomposition of Feature Models . . . . . .                                                                                           |                                                                           |
|     | [constr_5010] FMFeatureDecomposition may refer to a root feature of another feature model, but only once. .                                              | 30                                                                        |
|     | . 4.4.5 Why use referencing for FMFeature instead of aggregation? FMFeatureRestriction                                                                   | 30                                                                        |

4.5

Class

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

31

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000004_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

|     | [TPS_FMDT_00045] Semantics of FMFeatureRestriction . . .                                                                                                      | . 31      |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
|     | . 4.5.1 Identifying and documenting FMFeatureRestriction s .                                                                                                  | . 32      |
|     | [TPS_FMDT_00062] Identifying FMFeatureRestriction s . .                                                                                                       | . 32      |
|     | [TPS_FMDT_00063] Documenting FMFeatureRestriction s .                                                                                                         | . 32      |
|     | 4.5.2 Example . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . 32      |
| 4.6 | Class FMFeatureRelation . . . . . . . . . . . . . . . . . . . . . .                                                                                           | . 33      |
|     | [TPS_FMDT_00020] Structure of FMFeatureRelation . . . . . . .                                                                                                 | . 33      |
|     | [constr_5001] FMFeatureRelation shall not establish self-references                                                                                           | 34        |
|     | 4.6.1 Attribute category . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . 34      |
|     | [TPS_FMDT_00021] category attribute of FMFeatureRelation                                                                                                      | 34        |
|     | [TPS_FMDT_00023] Extensibility of category attribute of FM- FeatureRelation . . . . . . . . . . . . . . . .                                                   |           |
|     | .                                                                                                                                                             | . 34      |
|     | 4.6.2 Identifying and documenting FMFeatureRelation s . . . [TPS_FMDT_00052] Identifying FMFeatureRelation s . . . . .                                        | . 34 . 34 |
|     | [TPS_FMDT_00061] Documenting FMFeatureRelation s . . .                                                                                                        | . 34      |
|     | 4.6.3 Predefined Relations . . . . . . .                                                                                                                      | . 35      |
|     | . . . . . . . . . . . . . .                                                                                                                                   | FM-       |
|     | [TPS_FMDT_00019] Predefined values for the category of FeatureRelation . . . . . . . . . . . . . . . . .                                                      | . 35      |
| 4.7 | [TPS_FMDT_00044] Semantics of FMFeatureRelation . . . . Hierarchy, Restrictions and Relations . . . . . . . . . . . . . . . . . .                             | . 35 . 36 |
|     | Feature Selection                                                                                                                                             |           |
|     |                                                                                                                                                               | 38        |
|     | [TPS_FMDT_00060] Purpose of FMFeatureSelectionSet . . . . . . . . 5.1 . . . . . . . . . . . . . . . . .                                                       | . 38 . 39 |
|     | Example . . . . . . . . . . . . . . . . .                                                                                                                     |           |
| 5.2 | Class FMFeatureSelection . . . . . . . . . . . . . . . . . . . . . 5.2.1 Reference feature . . . . . . . . . . . . . . . . . . . . . .                        | . 39 . 40 |
|     | 5.2.2 Attribute state . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . 41      |
|     | 5.2.3 FMAttributeValue . . . . . . . . . .                                                                                                                    | . 41      |
|     | . . . . . . . . . . . [TPS_FMDT_00053] Semantics of FMAttributeValue . .                                                                                      | .         |
|     | . . [constr_5027] Semantics of attributes max and min of FMAt-                                                                                                | 42        |
|     | tributeDef in class FMAttributeValue . . . . [constr_5028] Only one FMAttributeValue per FMAttribut- eDef . . . . . . . . . . . . . . . . . . . . . . . . . . | . 42 . 42 |
|     | 5.2.3.1 Example . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | . 42      |
|     | 5.2.4 Selected Binding Time . . . . . . . . . . . . . . . . . .                                                                                               |           |
|     | . .                                                                                                                                                           | . 43      |
|     | [TPS_FMDT_00055] Semantics of minimumSelectedBinding- Time and maximumSelectedBindingTime . . .                                                               | . 43      |
|     | [TPS_FMDT_00056] minimumSelectedBindingTime and                                                                                                               | 43        |
|     | maximumSelectedBindingTime are only hints . .                                                                                                                 | .         |
| 5.3 | Class FMFeatureSelectionSet . . . . . . . . . . . . . . . . . . 5.3.1 Terminology and constraints . . . . . . . . . . . . . . .                               | . 43 .    |
|     | . . [constr_5018] FMFeatureSelectionSet shall not include the .                                                                                               | 43        |
|     | same feature twice . . . . . . . . . . . . . . . . . [TPS_FMDT_00009] Definition of Feature Set of a FMFeatureS-                                              | . 44      |

electionSet

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

44

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000005_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

|    | Feature s from                                         | [constr_5023] FMFeatureSelectionSet may only refer to FM- the associated FMFeatureModel .                                                                                                           | 44    |
|----|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|
|    |                                                        | 5.3.2 Relation include . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                | 44    |
|    |                                                        | . [constr_5024] FMFeatureSelectionSet shall not include itself .                                                                                                                                    | 44    |
|    |                                                        | [TPS_FMDT_00032] Inclusion graph for FMFeatureSelection- Set s . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | 45    |
|    |                                                        | [constr_5002] FMFeatureSelectionSet shall not have cycles in the include relation . . . . . . . . . . . . . . . . . .                                                                               | 45    |
|    | 5.4                                                    | state and include . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                           | 45    |
|    |                                                        | [constr_5003] FMFeatureSelectionSet shall not overwrite the state of included features . . . . . . . . . . . . . . . . . . . . . . .                                                                | 45    |
|    |                                                        | [constr_5025] FMFeatureSelectionSet shall not overwrite the state of included features . . . . . . . . . . . . . . . . . . . . . . .                                                                | 46    |
|    | 5.5                                                    | Valid Feature Selection . . . . . . . . . . . . . . . . . . . . . . . . . . . [TPS_FMDT_00030] Definition of Valid Feature Selection . . . . . . . .                                                | 48 48 |
| 6  | Feature Map                                            | Feature Map                                                                                                                                                                                         | 49    |
|    | 6.1 . . . . . . . . . . . . .                          | Example . . . . . . . . . . . . . . . . . . . . . .                                                                                                                                                 | 49    |
|    | 6.2                                                    | Overview . . . . . . . . . . . . . . . . . . .                                                                                                                                                      | 51    |
|    | 6.3                                                    | . . . . . . . . . . . . . . . . Class FMFeatureMap . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                            | 52    |
|    | 6.4                                                    | Class FMFeatureMapElement . . . . . . . . . . . . . . . . . . . . . .                                                                                                                               | 52    |
|    | 6.5                                                    | Relationship with PredefinedVariant . . . . . . . . . . . . . . . . .                                                                                                                               | 53    |
|    | 6.6                                                    | So, how does it work? . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                                     | 54    |
|    |                                                        | [TPS_FMDT_00037] Semantics of FMFeatureMapElement . . . Which variation points are affected by a particular FMFeature ? . . .                                                                       | 54    |
|    | 6.7                                                    | . .                                                                                                                                                                                                 | 55    |
|    |                                                        | [TPS_FMDT_00025] Set of affected variation points for a FMFea- . .                                                                                                                                  | 57    |
|    |                                                        | tureMapElement . . . . . . . . . . . . . . . . . . . . . . [TPS_FMDT_00038] Definition of Affected Variation Points for a FMFea- ture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 58    |
| 7  | Common Concepts                                        | Common Concepts                                                                                                                                                                                     | 59    |
|    | 7.1                                                    | Special Data in Context of Feature Models . . . . . . . . . . . . . . . . [TPS_FMDT_00033] Special data for feature models . . . . . . . . . . .                                                    | 59 59 |
|    | 7.2 . . .                                              | Formulas that use Features . . . . . . . . . . . . . . . . . . . . .                                                                                                                                | 60    |
|    | [constr_5011] FMFormulaByFeaturesAndAttributes can re- | 7.2.1 FMFormulaByFeaturesAndAttributes . . . . . . . . . .                                                                                                                                          | 60    |
|    | 7.2.2                                                  | fer to FMFeature s and FMAttributeDef s, but not to system constants . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                            | 61 61 |
|    |                                                        | [TPS_FMDT_00049] The result of FMConditionByFeature- sAndAttributes is interpreted as a boolean value.                                                                                              | 61    |
|    |                                                        | 7.2.3 FMFormulaByFeaturesAndSwSystemconsts . . . . . .                                                                                                                                              |       |
|    |                                                        | . [TPS_FMDT_00048] FMFormulaByFeaturesAndSwSystem-                                                                                                                                                  | 61    |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000006_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

|               | [TPS_FMDT_00050] value. 7.2.5 Evaluating [TPS_FMDT_00059]                                                                          | The result of FMConditionByFeature- sAndSwSystemconsts is interpreted as a boolean . . . . . . . . . . . . . . . . . . . . . . . . . . 62 Expressions that use Features and Attributes . . 63 Definition of recursive feature set of a FM- FeatureSelectionSet . . . . . . . . . . . . . . . 63 Definition of state of a FMFeature in a FM-   |
|---------------|------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|               | [TPS_FMDT_00058] FeatureSelectionSet                                                                                               | The result of FMConditionByFeature- sAndSwSystemconsts is interpreted as a boolean . . . . . . . . . . . . . . . . . . . . . . . . . . 62 Expressions that use Features and Attributes . . 63 Definition of recursive feature set of a FM- FeatureSelectionSet . . . . . . . . . . . . . . . 63 Definition of state of a FMFeature in a FM-   |
|               | . . . . . [TPS_FMDT_00057] Evaluating an Expression that .                                                                         | The result of FMConditionByFeature- sAndSwSystemconsts is interpreted as a boolean . . . . . . . . . . . . . . . . . . . . . . . . . . 62 Expressions that use Features and Attributes . . 63 Definition of recursive feature set of a FM- FeatureSelectionSet . . . . . . . . . . . . . . . 63 Definition of state of a FMFeature in a FM-   |
|               | and Attributes . . . . . . . . . . .                                                                                               | The result of FMConditionByFeature- sAndSwSystemconsts is interpreted as a boolean . . . . . . . . . . . . . . . . . . . . . . . . . . 62 Expressions that use Features and Attributes . . 63 Definition of recursive feature set of a FM- FeatureSelectionSet . . . . . . . . . . . . . . . 63 Definition of state of a FMFeature in a FM-   |
| A             | Glossary                                                                                                                           | 65                                                                                                                                                                                                                                                                                                                                            |
| B Mentioned C | Class Tables                                                                                                                       | 68 78                                                                                                                                                                                                                                                                                                                                         |
|               | Constraint History . . . .                                                                                                         | 78 78                                                                                                                                                                                                                                                                                                                                         |
|               | C.1 Change History for AUTOSAR R4.1.1 . . . . . . . . . . . . . C.1.1 Added Constraints R4.1.1 . . . . . . . . . . . . . . . . . . |                                                                                                                                                                                                                                                                                                                                               |
|               | . .                                                                                                                                | 78                                                                                                                                                                                                                                                                                                                                            |
|               | C.1.2 Changed Constraints R4.1.1 . . . . . . . . . . . . . .                                                                       |                                                                                                                                                                                                                                                                                                                                               |
|               | C.1.3 Deleted Constraints R4.1.1 . . . . . . . . . . . . . . . . . C.1.4 Added Traceables R4.1.1 . . . . . . . . . . . . . .       | 78                                                                                                                                                                                                                                                                                                                                            |
|               | . . . . . . . .                                                                                                                    | 79                                                                                                                                                                                                                                                                                                                                            |
|               | C.1.5 Changed Traceables R4.1.1 . . . . . . . . . . . .                                                                            | 80                                                                                                                                                                                                                                                                                                                                            |
| C.2           | C.1.6 Deleted Traceables R4.1.1 . . . . . . . . . . . . . . . . . Change History for AUTOSAR R4.2.1 against R4.1.3 . . . . . . . . | 80 80                                                                                                                                                                                                                                                                                                                                         |
|               | C.2.1 Added Constraints in 4.2.1 . . . . . . . . . . . . . . . . .                                                                 | 80                                                                                                                                                                                                                                                                                                                                            |
|               | C.2.2 Changed Constraints in 4.2.1 . . . . . . . . . . . . . . . .                                                                 | 80                                                                                                                                                                                                                                                                                                                                            |
|               | C.2.3 Deleted Constraints in 4.2.1 . . . . . . . . . . . .                                                                         | 80                                                                                                                                                                                                                                                                                                                                            |
|               | . . . . C.2.4 Added Traceables in 4.2.1 . . . . . . . . . . . . . . . . .                                                          |                                                                                                                                                                                                                                                                                                                                               |
|               | . . . . . . .                                                                                                                      | 80                                                                                                                                                                                                                                                                                                                                            |
|               | C.2.5 Changed Traceables in 4.2.1 . . . . . . . . . .                                                                              | 81                                                                                                                                                                                                                                                                                                                                            |
|               | C.2.6                                                                                                                              | 81                                                                                                                                                                                                                                                                                                                                            |
|               | Deleted Traceables in 4.2.1 . . . . . . . . . . . . . . . . .                                                                      |                                                                                                                                                                                                                                                                                                                                               |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000007_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## References

- [1] AUTOSAR Feature Model Exchange Format Requirements AUTOSAR\_RS\_FeatureModelExchangeFormat
- [2] Generic Structure Template AUTOSAR\_TPS\_GenericStructureTemplate
- [3] Standardization Template AUTOSAR\_TPS\_StandardizationTemplate
- [4] Methodology AUTOSAR\_TR\_Methodology
- [5] Software Process Engineering Meta-Model Specification http://www.omg.org/spec/SPEM/2.0/

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000008_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## 1 Introduction and functional Overview

## 1.1 Variant Handling in AUTOSAR

Release 4 of AUTOSAR has added support for Variant Handling, which contributes two new aspects to the AUTOSAR metamodel as it was defined in release 3.

First, variation points have been introduced to AUTOSAR models. An AUTOSAR model with variation points describes a set of AUTOSAR models which have a common structure but differ at certain locations. A variant-free AUTOSAR model is created from such a model by binding the variation points, that is, by keeping some variations and discarding others.

Second, AUTOSAR defines means to express what constitutes a specific variant, for example which variation points are selected in an 'economy' variant and which variation points are selected in a 'luxury' variant. This is necessary because an AUTOSAR model with variation points may describe a very large number of variants, but few of them are actually used.

Variant Handling in AUTOSAR is described in chapter on variant handling of the Generic Structure Template [2].

## 1.2 The case for Feature Models

To summarize the previous section, AUTOSAR Variation points are intended to exchange information about where variation occurs in an AUTOSAR model, and to state what the relevant variants are. There are however two aspects that are not yet covered by this concept:

- Variation points are expressed on a rather low level. For example, the variants 'economy' and 'luxury' typically consist of a large number of variation points, but the fact that these variation points act conjointly is not explicitly visible in the model.
- There are dependencies between variation points. For example, 'economy' and 'luxury' variants are mutually exclusive, but this relationship is again not explicitly visible in the model. For variation points that are not PostBuild, this could be implemented by appropriately extending the formula language used for the conditions, although this would be difficult to maintain and would also intertwine two independent concepts, variation points and feature modeling. However, such an extension would not work for PostBuild because such variation points only use simple conditions.

The Feature Model Exchange Format which we are presenting in this document covers these additional aspects.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000009_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## 1.3 Sample Feature Model

An example for a feature model is shown in Figure 1.1.

Figure 1.1: A sample Feature Model

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000010_805ef9ff5048de7bc0ac9e644dee040933405a3335875252adb8c81b0e62f790.png)

## 1.4 Overview

1. Features reside in the 'problem domain'. They are even independent from the implementation respectively the product architecture. They are much more abstract than variation points which reside in the 'solution domain'. Features express common and variable characteristics of the finished product instead of annotating individual locations in a model. A feature model provides a high-level view of an AUTOSAR model with variations.
2. A feature model describes the dependencies between individual features. Examples for dependencies include hierarchical structuring of features, features that model alternatives, and features that require or prohibit other features.
3. An individual product can be described by selecting a set of features. Of course, such a selection has to obey the dependencies stated in the feature model. A

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000011_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

mapping from features to variation points 1 specifies which variation points are affected by the selection.

4. The Feature Model Exchange Format establishes an efficient way to exchange feature models between different feature modeling tools.
5. Feature models will be optional in AUTOSAR. This means that feature models are an extension; it is still possible to develop and use AUTOSAR models that do not contain feature models.

## 1.5 Document Conventions

Technical terms are typeset in mono spaced font, e.g. PortPrototype . As a general rule, plural forms of technical terms are created by adding "s" to the singular form, e.g. PortPrototype s. By this means the document resembles terminology used in the AUTOSAR XML Schema.

This document contains constraints in textual form that are distinguished from the rest of the text by a unique numerical constraint ID, a headline, and the actual constraint text starting after the glyph[ceilingleft] character and terminated by the glyph[floorright] character.

The purpose of these constraints is to literally constrain the interpretation of the AUTOSAR meta-model such that it is possible to detect violations of the standardized behavior implemented in an instance of the meta-model (i.e. on M1 level).

Makers of AUTOSAR tools are encouraged to add the numerical ID of a constraint that corresponds to an M1 modeling issue as part of the diagnostic message issued by the tool.

The attributes of the classes introduced in this document are listed in form of class tables. They have the form shown in the example of the top-level element AUTOSAR:

| Class     | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    |
|-----------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             |
| Note      | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true |
| Base      | ARObject                                                                                                                   | ARObject                                                                                                                   | ARObject                                                                                                                   | ARObject                                                                                                                   |
| Attribute | Datatype                                                                                                                   | Mul.                                                                                                                       | Kind                                                                                                                       | Note                                                                                                                       |
| adminData | AdminData                                                                                                                  | 0..1                                                                                                                       | aggr                                                                                                                       | This represents the administrative data of an Autosar file. Tags: xml.sequenceOffset=10                                    |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000012_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table 1.1: AUTOSAR

| Attribute     | Datatype            | Mul.   | Kind   | Note                                                                                                                                                                                                                   |
|---------------|---------------------|--------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| arPackage     | ARPackage           | *      | aggr   | This is the top level package in an AUTOSAR model. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=shortName, variation Point.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=30 |
| introductio n | Documentation Block | 0..1   | aggr   | This represents an introduction on the Autosar file. It is intended for example to rpresent disclaimers and legal notes. Tags: xml.sequenceOffset=20                                                                   |

The first rows in the table have the following meaning:

Class : The name of the class as defined in the UML model.

Package : The UML package the class is defined in. This is only listed to help locating the class in the overall meta model.

Note : The comment the modeler gave for the class (class note). Stereotypes and UML tags of the class are also denoted here.

Base Classes : If applicable, the list of direct base classes.

The headers in the table have the following meaning:

Attribute : The name of an attribute of the class. Note that AUTOSAR does not distinguish between class attributes and owned association ends.

Datatype : The datatype of an attribute of the class.

Mul. : The assigned multiplicity of the attribute, i.e. how many instances of the given data type are associated with the attribute.

Kind : Specifies, whether the attributes is aggregated in the class ( aggr ), an UML attribute in the class ( attr ), or just referenced by it ( ref ). Instance references are also indicated ( iref ) in this field.

Note : The comment the modeler gave for the class attribute (role note). Stereotypes and UML tags of the class are also denoted here.

The verbal forms for the expression of obligation specified in [TPS\_STDT\_00053] shall be used to indicate requirements, see Standardization Template, chapter Support for Traceability ([3]).

The representation of requirements in AUTOSAR documents follows the table specified in [TPS\_STDT\_00078], see Standardization Template, chapter Support for Traceability ([3]).

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000013_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## [TPS\_FMDT\_00064] Usage of Life Cycle glyph[ceilingleft]

Life Cycles in the FeatureModelExchangeFormat are described by making use of the Life Cycle Support as described in the Generic Structure Template [2]. glyph[floorright] (RS\_FMDT\_00012)

## 1.6 Requirements Tracing

The following table references the requirements specified in [1] and links to the fulfillments of these.

| Requirement     | Description                               | Satisfied by                                                                                                                                                                               |
|-----------------|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [RS_FMDT_00001] | Support Product Lines                     | [TPS_FMDT_00004] [TPS_FMDT_00005] [TPS_FMDT_00006] [TPS_FMDT_00007] [TPS_FMDT_00008] [TPS_FMDT_00033] [TPS_FMDT_00043]                                                                     |
| [RS_FMDT_00002] | Features                                  | [TPS_FMDT_00002] [TPS_FMDT_00024] [TPS_FMDT_00035] [TPS_FMDT_00036] [TPS_FMDT_00042] [TPS_FMDT_00054] [TPS_FMDT_00055] [TPS_FMDT_00056]                                                    |
| [RS_FMDT_00003] | Feature Selection                         | [TPS_FMDT_00003] [TPS_FMDT_00009] [TPS_FMDT_00030] [TPS_FMDT_00032] [TPS_FMDT_00058] [TPS_FMDT_00059] [TPS_FMDT_00060]                                                                     |
| [RS_FMDT_00004] | Features should have names                | [TPS_FMDT_00039] [TPS_FMDT_00040] [TPS_FMDT_00052] [TPS_FMDT_00061] [TPS_FMDT_00062] [TPS_FMDT_00063]                                                                                      |
| [RS_FMDT_00005] | Feature Decomposition                     | [TPS_FMDT_00014] [TPS_FMDT_00030] [TPS_FMDT_00034] [TPS_FMDT_00036] [TPS_FMDT_00041]                                                                                                       |
| [RS_FMDT_00006] | Characteristics of Subfeatures            | [TPS_FMDT_00015] [TPS_FMDT_00016] [TPS_FMDT_00017] [TPS_FMDT_00018] [TPS_FMDT_00046]                                                                                                       |
| [RS_FMDT_00007] | Multiplicity of Features                  | [TPS_FMDT_00012]                                                                                                                                                                           |
| [RS_FMDT_00008] | Relationships between features            | [TPS_FMDT_00019] [TPS_FMDT_00020] [TPS_FMDT_00021] [TPS_FMDT_00023] [TPS_FMDT_00030] [TPS_FMDT_00044] [TPS_FMDT_00045] [TPS_FMDT_00048] [TPS_FMDT_00049] [TPS_FMDT_00050] [TPS_FMDT_00057] |
| [RS_FMDT_00009] | Attributes for features                   | [TPS_FMDT_00051] [TPS_FMDT_00053]                                                                                                                                                          |
| [RS_FMDT_00010] | Integration with AUTOSAR variant handling | [TPS_FMDT_00025] [TPS_FMDT_00037] [TPS_FMDT_00038] [TPS_FMDT_00048] [TPS_FMDT_00049] [TPS_FMDT_00050] [TPS_FMDT_00057]                                                                     |
| [RS_FMDT_00011] | Feature Model should be splitable         | [TPS_FMDT_00047]                                                                                                                                                                           |
| [RS_FMDT_00012] | Distributed maintenance of Feature Models | [TPS_FMDT_00033] [TPS_FMDT_00064]                                                                                                                                                          |
| [RS_FMDT_00013] | Integration in AUTOSAR Methodology        | [TPS_FMDT_00033]                                                                                                                                                                           |
| [RS_FMDT_00014] | Feature Models are optional               | [TPS_FMDT_00001] [TPS_FMDT_00013]                                                                                                                                                          |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000014_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

Table 1.2: RequirementsTracing

| [RS_FMDT_00015]   | Features may Specify Binding Times           | [TPS_FMDT_00054]   |
|-------------------|----------------------------------------------|--------------------|
| [RS_FMDT_00016]   | Feature Selections may Specify Binding Times | [TPS_FMDT_00055]   |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000015_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 2 Terminology

Figure 2.1: Overview of Feature Model Terminology

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000016_1f696ae1a6ffc15c793c05692f310ab56c088adeaca87e0282a920810d7bece8.png)

Figure 2.1 presents an overview of the terminology used for feature modeling. We define seven terms that are specific to the Feature Model Exchange Format , namely Feature , Feature Selection , Feature Model , Product Model , Product Line Model , Product and Product Line :

- [TPS\_FMDT\_00002] Definition of Feature glyph[ceilingleft] A Feature describes an essential characteristic of a product. Features usually differentiate one product from similar products - in our context, features differentiate the individual products in a product line. glyph[floorright] (RS\_FMDT\_00002)
- [TPS\_FMDT\_00003] Definition of Feature Selection glyph[ceilingleft] A Feature Selection is a set of Features

that describes a specific product.

A Feature Selection is always paired with a Feature Model . All dependencies and relations that are defined in the Feature Model shall be obeyed. glyph[floorright] (RS\_FMDT\_00003)

- [TPS\_FMDT\_00004] Definition of Feature Model glyph[ceilingleft] A Feature Model describes the available features of a product line and their interrelations / interdependencies. In other words, a Feature Model describes a Product Line Model in the problem domain.

For example, a car may have either a gasoline or a diesel engine, so the features Gasoline and Diesel are alternatives. A seven-seat configuration of a car might require air conditioning, so the feature Seven Seats requires the feature Air Conditioning .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000017_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

A Feature Model is usually paired with a Product Line Model. glyph[floorright] (RS\_FMDT\_00001)

## · [TPS\_FMDT\_00005] Definition of Product Model

- glyph[ceilingleft]

A Product Model describes a product. A Product Model does not contain variation points anymore (except for PostBuild variation points). It is derived from the Product Line Model by 'binding' the variation points.

In AUTOSAR, a Product Model is a collection of M1 artifacts that describes a particular Product .

Except for PostBuild variation points, The Product Model conforms to the Pure Metamodel as defined in the chapter on variant handling in the Generic Structure Template [2]. glyph[floorright] (RS\_FMDT\_00001)

- [TPS\_FMDT\_00006] Definition of Product Line Model glyph[ceilingleft] A Product Line Model is similar to a Product Model , but contains variation points of all binding times. A Product Model is created out of a Product Line Model by keeping certain variations, and discarding others (i.e., binding). The only variation points that are still allowed in a Product Model are PostBuild variation points.

In the context of feature modeling, this selection process is steered by a Feature Selection (more precisely, the variant selection Process (binding) is controlled by variant selectors ( SwSystemconst ) who's values in turn may be derived from Feature selection).

In AUTOSAR, A Product Line Model is a collection of M1 artifacts which describe a set of Product Models with common characteristics. A Product Line Model is an instance of an extended metamodel as defined in the chapter on variant handling in the Generic Structure Template [2]. glyph[floorright] (RS\_FMDT\_00001)

## · [TPS\_FMDT\_00007] Definition of Product glyph[ceilingleft]

A Product is an artifact that is the outcome of some type of process, for example a software that runs on one or more ECUs.

In AUTOSAR, a Product is a collection of M0 artifacts. In our terminology, it is described by a Product Model on M1 Level. glyph[floorright] (RS\_FMDT\_00001)

## · [TPS\_FMDT\_00008] Definition of Product Line

- glyph[ceilingleft]

A Product Line is a collection of Product s that are related. A Product Line usually consists of a set of Product s that have a certain amount of common aspects and a number of aspects that differentiate the individual Products from each other.

In our terminology, a Product Line is described by a Product Line Model , which in turn is described by a Feature Model . glyph[floorright] (RS\_FMDT\_00001)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000018_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## A note on the terminology

In this section, we define several terms that already have a meaning in AUTOSAR or elsewhere. This is especially true for the terms Feature and Product . A more concise definition might be AUTOSAR Featuremodel Feature or AUTOSAR Featuremodel Product .

However, it is easy to see that readability of this document would be significantly impacted by such a choice of words. Terms such as Feature have been established in the literature on feature modeling for some time, so using a different term would not be helpful for anybody familiar with the field.

Hence, we have decided to go with the established terms despite the overlap with existing AUTOSAR terminology. Since these terms are only used in the context of feature modeling, it should always be clear which definition is intended.

## 2.1 Terminology from graph theory

In this document, we do occasionally use concepts from graph theory to provide formal descriptions for constraints. The following sections defines these terms.

- A directed 1 graph is a tuple ( V, E ) where E ⊆ V × V . V are called the nodes of G , and E are called the edges of G .
- A path p in a graph G = ( V, E ) is a sequence p = v 1 , v 2 , . . . , v n of nodes with v i ∈ V and ∀ i ∈ { 1 , . . . n -1 } : ( v i , v i +1 ) ∈ E . p starts at v 1 and ends at v n .
- A circle in a graph G = ( V, E ) is a path v 1 , v 2 , . . . , v n where v 1 = v n .
- A self loop in a graph G = ( V, E ) is an edge ( v, v ) ∈ E .
- An isolated node in a graph G = ( V, E ) is a node v ∈ V where ¬∃ v ′ : (( v, v ′ ) ∈ E ∨ ( v ′ , v ) ∈ E ) . In other words, an isolated node is one that has no edges.
- A tree is a graph G = ( V, E ) with root r ∈ V that has the following properties:
1. ∀ v ∈ V : ∃ path p = { r, v 2 , . . . , v } . In other words, for every node v ∈ V , there exists a path that starts at r and ends at v .
2. ¬∃ v ∈ V : ( v, r ) ∈ E . In other words, the root node has no incoming edge.

glyph[negationslash]

3. ∀ v ∈ V, v = r : ˙ ∃ v ′ ∈ V : ( v ′ , v ) ∈ E . In other words, any node that is not the root node has exactly one incoming edge.
4. G has no circles and no self loops.
5. size( V ) = size( E ) + 1 .

Note: Items 4 and 5 are a consequence of items 1, 2 and 3.

1 In this document, we need only directed graphs, so we are using the term graph synonymous with directed graph .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000019_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 3 Overview

An AUTOSAR feature model consists of three different structures 1 : the feature model itself, the feature selection , and finally the feature map .

## 3.1 Feature Model

A feature model ( FMFeatureModel ) consists of a number of features ( FMFeature ), which are organized hierarchically ( FMFeatureDecomposition ). That is, each feature may contain a number of subfeatures, which in turn may contain subfeatures of their own and so on. In other words: a feature model consists of one or more feature trees.

As a special case, it is possible to distribute (split) feature models over several AUTOSAR files. It is also possible to partition a large feature tree into subtrees.

Also, there may be interdependencies between features. For example, features may represent alternatives and are thus mutually exclusive ( FMFeatureDecomposition ), or a feature may require one or more other features, contradict other features ( FMFeatureRelation ), or features may include an expression that restricts their applicability ( FMFeatureRestriction ).

## 3.2 Feature Selection

A feature selection is a set of features that describe an actual product. For example, a specific car model is described by its set of features. This is implemented by a FMFeatureSelectionSet , which contains a number of FMFeatureSelection s, each of which defines the state of a FMFeature within this particular feature selection.

A feature selection is said to be valid if all the restrictions and relations defined for its features as well as the hierarchical structure of the feature model are obeyed.

Feature selections are handled separately from feature models because there usually are many different feature selections for a single feature model. For example, different cars are represented by different feature selections.

## 3.3 Feature Map

In AUTOSAR Variant Handling, variation points are controlled by system constants. An expression that is based on system constants is used to determine whether a particular

1 Many concepts described in this document are adapted from Generative Programming: Methods, Tools, and Applications , Krzysztof Czarnecki and Ulrich W. Eisenecker, ACM Press/Addison-Wesley Publishing Co, 2000

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000020_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

variation point is 'on' or 'off'. One consequence is that the same system constant may be used to control several variation points.

Hence, features cannot be mapped directly to variation points, but need to choose values for the system constants which are used in the variation points' expressions.

This is done by feature maps ( FMFeatureMap ). In a nutshell, each element of a feature map ( FMFeatureMapElement ) contains a set of conditions ( FMFeatureMapCondition ) that are based on features and feature attributes and a set of assertions ( FMFeatureMapAssertion ) that are based on features and system constants. If any of the conditions and all of the assertions evaluate to true , then the mapping lists a number of system constants and chooses values for them.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000021_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 4 Feature Model

Figure 4.1: Class FMFeatureModel

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000022_0c67accd3c55535de9f059973331ae771fa302baa564e4dcd6b67312c677b59b.png)

## 4.1 Class FMFeatureModel

| Class     | FMFeatureModel                                                                                                                                                                         |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                             |
| Note      | A Feature model describes the features of a product line and their dependencies. Feature models are an optional part of an AUTOSAR model. Tags: atp.recommendedPackage=FMFeatureModels |
| Base      | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                              |
| Attribute | Datatype Mul. Kind Note                                                                                                                                                                |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000023_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table 4.1: FMFeatureModel

| Attribute   | Datatype   | Mul.   | Kind   | Note                                                                                                                                                                                                                               |
|-------------|------------|--------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| feature     | FMFeature  | *      | ref    | "feature" holds the list of features of the feature model. No FMFeature may be contained twice in this list. Also, each FMFeature may be contained on only one feature model. Stereotypes: atpSplitable Tags: atp.Splitkey=feature |
| root        | FMFeature  | 0..1   | ref    | The features of a feature model define a tree. The attribute root points to the root of this tree.                                                                                                                                 |

[TPS\_FMDT\_00043] Purpose of FMFeatureModel glyph[ceilingleft] A FMFeatureModel describes the available features of a product line, as defined in [TPS\_FMDT\_00004]. glyph[floorright] (RS\_FMDT\_00001)

A feature model is implemented by the class FMFeatureModel . As FMFeatureModel is an ARElement , an AUTOSAR model may contain any number of feature models, including zero .

[TPS\_FMDT\_00013] Feature Models are optional glyph[ceilingleft] An AUTOSAR model that does not contain a feature model is still a valid AUTOSAR model. glyph[floorright] (RS\_FMDT\_00014)

Especially, feature models may be empty, i.e., contain no features.

[TPS\_FMDT\_00001] Feature Models may be empty glyph[ceilingleft] A FMFeatureModel may have zero references to FMFeature elements in the role feature . glyph[floorright] (RS\_FMDT\_00014)

If an AUTOSAR model contains more than one feature model, then these feature models may interact with each other in two ways. First, feature models may use other feature models as sub-models, as defined in Section 4.4.4. Second, restrictions (4.5) and relations (4.6) between features may refer to features that are defined in other feature models.

## 4.1.1 Reference feature

Each FMFeatureModel contains a number of FMFeature elements in the role feature . These elements represent the features of the feature model.

[TPS\_FMDT\_00035] Definition of Features of a FMFeatureModel glyph[ceilingleft] Let F be a FMFeatureModel and let { f 1 , f 2 , . . . , f n } be the set of FMFeature s that are referenced from F in the role feature . Then { f 1 , f 2 , . . . , f n } are the features of F . glyph[floorright] (RS\_FMDT\_00002)

A FMFeature can only be part of a single FMFeatureModel :

[constr\_5007] FMFeature shall only be referenced from one FMFeatureModel in the role feature glyph[ceilingleft] Let f be a FMFeature , and F , F ′ be FMFeatureModel s where

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000024_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

F references f in the role feature , and F ′ also references f in the role feature . Then F = F ′ . glyph[floorright] ()

Obviously, a FMFeatureModel shall not contain the same feature twice.

glyph[negationslash]

[constr\_5019] FMFeatureModel shall not contain the same FMFeature twice glyph[ceilingleft] Let F be a FMFeatureModel , and let f, f ′ be FMFeature s that are referenced from F in the role feature . Then f = f ′ . glyph[floorright] ()

On the other hand, there are no 'isolated' features; every FMFeature is part of a FMFeatureModel .

[constr\_5020] Every FMFeature shall be contained in a FMFeatureModel glyph[ceilingleft] For every FMFeature f , there shall be a FMFeatureModel that refers to f in the role feature . glyph[floorright] ()

Constraint [constr\_5020] makes sure that there are no 'standalone' features, which would be technically possible because FMFeature is an ARElement , but is not useful in this context.

Finally, feature models can be distributed over several physical ARXML files if necessary.

[TPS\_FMDT\_00047] Feature models are splitable glyph[ceilingleft] The relation feature has the stereotype glyph[lessmuch] atpSplitable glyph[greatermuch] . That is, a FMFeatureModel may be distributed over several ARXML files. glyph[floorright] (RS\_FMDT\_00011)

## 4.1.2 Reference root

As the features of a feature model are organized in a tree structure (see Section 4.4), there is exactly one feature that sits at the top of the tree. The feature model has an extra reference root which points to that feature.

root is not strictly necessary because it would be possible to infer the root feature from the hierarchical structure of a feature model (see Section 4.4). However, root is included for convenience and to assist tools in checking the integrity of the model.

[TPS\_FMDT\_00036] Definition of Root Feature of a FMFeatureModel glyph[ceilingleft] Let F be a FMFeatureModel that refers to a FMFeature f in the role root . Then f is called the root feature of F . glyph[floorright] (RS\_FMDT\_00002, RS\_FMDT\_00005)

We need to define two constraints for the root feature. First, if the feature model is not empty - that is, it has features - then one feature shall be the root feature:

[constr\_5009] Root feature shall be present if and only if the feature model is not empty glyph[ceilingleft] If a FMFeatureModel refers to one or more FMFeature elements in the role feature , then exactly one of them shall be referenced by FMFeatureModel in the role root .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000025_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

On the contrary, if FMFeatureModel does not refer to any FMFeature s in the role feature , then root shall be empty. glyph[floorright] ()

Second, the root feature of a feature model shall be one of its own features:

[constr\_5008] If present, the root feature shall be part of the feature model glyph[ceilingleft] Let r be the FMFeature referenced from FMFeatureModel in the role root , and { f 1 , f 2 , . . . , f n } the set of features referenced from the same FMFeatureModel in the role feature .

Then the following condition shall hold: r ∈ { f 1 , f 2 , . . . , f n } . glyph[floorright] ()

We will come back to the root feature later with constraint [constr\_5022] where we require that the root feature points to the root of the feature tree, and [constr\_5010] where we allow a feature to use the root feature (but only that) of another feature model as a subfeature.

## 4.2 Class FMFeature

Each FMFeatureModel consists of a number of FMFeature s, which in turn are organized in a hierarchical, tree-like structure. This hierarchy establishes a parent-child relation among features, where every feature that is not the root feature has exactly one parent, and any number of children, including zero.

| Class                        | FMFeature                                                                                                                                                               | FMFeature                                                                                                                                                               | FMFeature                                                                                                                                                               | FMFeature                                                                                                                                                                                                       |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                      |
| Note                         | A FMFeature describes an essential characteristic of a product. Each FMFeature is contained in exactly one FMFeatureModel. Tags: atp.recommendedPackage=FMFeatureModels | A FMFeature describes an essential characteristic of a product. Each FMFeature is contained in exactly one FMFeatureModel. Tags: atp.recommendedPackage=FMFeatureModels | A FMFeature describes an essential characteristic of a product. Each FMFeature is contained in exactly one FMFeatureModel. Tags: atp.recommendedPackage=FMFeatureModels | A FMFeature describes an essential characteristic of a product. Each FMFeature is contained in exactly one FMFeatureModel. Tags: atp.recommendedPackage=FMFeatureModels                                         |
| Base                         | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                               | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                               | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                               | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                       |
| Attribute                    | Datatype                                                                                                                                                                | Mul.                                                                                                                                                                    | Kind                                                                                                                                                                    | Note                                                                                                                                                                                                            |
| attributeDe f                | FMAttributeDef                                                                                                                                                          | *                                                                                                                                                                       | aggr                                                                                                                                                                    | This defines the attributes of the given feature.                                                                                                                                                               |
| decomposi tion               | FMFeatureDeco mposition                                                                                                                                                 | *                                                                                                                                                                       | aggr                                                                                                                                                                    | Lists the sub-features of a feature.                                                                                                                                                                            |
| maximumI ntendedBi ndingTime | BindingTimeEn um                                                                                                                                                        | 0..1                                                                                                                                                                    | attr                                                                                                                                                                    | Defines an upper bound for the binding time of the variation points that are associated with the FMFeature. This attribute is meant as a hint for the development process.                                      |
| minimumIn tendedBin dingTime | BindingTimeEn um                                                                                                                                                        | 0..1                                                                                                                                                                    | attr                                                                                                                                                                    | Defines a lower bound for the binding time of the variation points that are associated with the FMFeature. This attribute is meant as a hint for the development process.                                       |
| relation                     | FMFeatureRelat ion                                                                                                                                                      | *                                                                                                                                                                       | aggr                                                                                                                                                                    | Defines relations for FMFeatures, for example dependencies on other FMFeatures, or conflicts with other FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if all its relations are fulfilled. |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000026_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table 4.2: FMFeature

| Attribute   | Datatype              | Mul.   | Kind   | Note                                                                                                                                                |
|-------------|-----------------------|--------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| restriction | FMFeatureRestr iction | *      | aggr   | Defines restrictions for FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if at least one of its restrictions evaluates to true. |

[TPS\_FMDT\_00042] Purpose of FMFeature glyph[ceilingleft] A FMFeature describes an essential characteristic of a product, as defined in [TPS\_FMDT\_00002]. glyph[floorright] (RS\_FMDT\_00002)

A FMFeature aggregates the following elements:

- FMFeatureDecomposition A decomposition defines how features are organized hierarchically. It also imposes certain constraints among features: there are mandatory , optional , alternative and multiple -features.

Feature decomposition is described in Section 4.4.

- FMFeatureRestriction A restriction contains a formula that constrains the inclusion of a feature into a valid feature selection ([TPS\_FMDT\_00030]). There may also be more than one restriction. A feature may only be part of a valid feature selection if at least one its restrictions evaluates to true .

Feature restrictions are described in Section 4.5.

- FMFeatureRelation A relation expresses constraints among features. A relation points from one feature to one or more other features and defines a relationship between these features. For example, relationships may be used to express that one feature requires another feature, or conflicts with several other features.

Feature relations are described in Section 4.6.

- FMAttributeDef An attribute defines a numerical attribute of a feature. Attributes are used by restrictions (see Section 4.5) and feature maps (see Section 6 6.4). Features themselves define only the attribute and an optional default value; the actual value may be further refined in a feature selection (Section 5).

Feature attributes are described in Section 4.3.

FMFeature has two attributes, maximumIntendedBindingTime and minimumIntendedBindingTime , which specify the intended binding time for the variation points that are associated with this feature (see Section 4.2.2).

## 4.2.1 Name and Documentation of a Feature

[TPS\_FMDT\_00039] Name of a FMFeature glyph[ceilingleft] The attribute shortName may be used to identify a feature. Furthermore, the attribute longName may be used to provide a human readable name for a FMFeature . glyph[floorright] (RS\_FMDT\_00004)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000027_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

[TPS\_FMDT\_00040] Description for a FMFeature glyph[ceilingleft] The attributes introduction and desc may be used to provide a human readable description for a FMFeature . glyph[floorright] (RS\_FMDT\_00004)

As outlined in [2], introduction and desc are intended to be used as follows:

- introduction [TPS\_GST\_00103] contains introductory documentation about how the feature may be used .
- desc [TPS\_GST\_00100] contains a brief description about what the feature is .

The attributes shortName , longName , introduction and desc are not visible in Figure 4.1, but stem from the fact that FMFeature is based on ARElement , which in turn is based on Identifiable and Referrable .

## 4.2.2 Intended Binding Time

The class FMFeature contains two optional attributes minimumIntendedBindingTime and maximumIntendedBindingTime , which define lower and upper bounds for the intended binding time 1 of the variation points that are associated with the FMFeature .

[TPS\_FMDT\_00054] Semantics of attributes minimumIntendedBindingTime and maximumIntendedBindingTime glyph[ceilingleft] Let f be a FMFeature and V be the set of affected variation points of f as defined in [TPS\_FMDT\_00038]. Then the following conditions are implied for every variation point v ∈ V :

1. If the attribute minimumIntendedBindingTime exists and has value min , then min ≤ bindingtime ( v ) .
2. If the attribute maximumIntendedBindingTime exists and has value max , then bindingtime ( v ) ≤ max .

glyph[floorright] (RS\_FMDT\_00002, RS\_FMDT\_00015)

[TPS\_FMDT\_00054] refers to the variation points that are associated with a FMFeature . This information is not available through a FMFeatureModel , but is defined in a FMFeatureMap (see Section 6). Hence, the attributes minimumIntendedBindingTime and maximumIntendedBindingTime can only be interpreted when a FMFeatureMap is also available.

[TPS\_FMDT\_00024] Attributes maximumIntendedBindingTime and minimumIntendedBindingTime are only a hint glyph[ceilingleft] The values of maximumIntendedBindingTime and minimumIntendedBindingTime are only meant as a hint for the development process to guide the selection of correct variability implementation. glyph[floorright] (RS\_FMDT\_00002)

1 Binding times are explained in the AUTOSAR Methodology[4].

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000028_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## 4.3 Attributes of a Feature

Each FMFeature aggregates zero or more FMAttributeDef elements, each of which defines an attribute of a feature.

Table 4.3: FMAttributeDef

| Class         | FMAttributeDef                                                            | FMAttributeDef                                                            | FMAttributeDef                                                            | FMAttributeDef                                                            |
|---------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------|
| Package       | M2::AUTOSARTemplates::FeatureModelTemplate                                | M2::AUTOSARTemplates::FeatureModelTemplate                                | M2::AUTOSARTemplates::FeatureModelTemplate                                | M2::AUTOSARTemplates::FeatureModelTemplate                                |
| Note          | This metaclass represents the ability to define attributes for a feature. | This metaclass represents the ability to define attributes for a feature. | This metaclass represents the ability to define attributes for a feature. | This metaclass represents the ability to define attributes for a feature. |
| Base          | ARObject,Identifiable,MultilanguageReferrable,Referrable                  | ARObject,Identifiable,MultilanguageReferrable,Referrable                  | ARObject,Identifiable,MultilanguageReferrable,Referrable                  | ARObject,Identifiable,MultilanguageReferrable,Referrable                  |
| Attribute     | Datatype                                                                  | Mul.                                                                      | Kind                                                                      | Note                                                                      |
| defaultValu e | Numerical                                                                 | 0..1                                                                      | attr                                                                      | This represents the default value of the attribute.                       |
| max           | Limit                                                                     | 1                                                                         | ref                                                                       | Maximum possible value for the value of this attribute                    |
| min           | Limit                                                                     | 1                                                                         | ref                                                                       | Minimum possible value for the value of this attribute                    |

[TPS\_FMDT\_00051] Purpose of FMAttributeDef glyph[ceilingleft] FMAttributeDef defines attributes for features. Each FMAttributeDef contains an optional defaultValue and defines limits for its value with the attributes max and min . glyph[floorright] (RS\_FMDT\_00009)

[constr\_5026] Semantics of attributes max and min in class FMAttributeDef glyph[ceilingleft] The following conditions shall hold for all instances of the class FMAttributeDef :

- min ≤ defaultValue ≤ max ( min and max
- min &lt; defaultValue ≤ max ( min is an open interval, max
- min &lt; defaultValue &lt; max ( min and max
- min ≤ defaultValue &lt; max ( min is a closed interval, max glyph[floorright] ()

```
are both closed intervals) is a closed interval) are both open intervals) is an open interval)
```

Since FMAttributeDef s are Identifiable s, they have a shortName that can be used as the name of the attribute.

An example on how to use attributes is presented in Section 5.2.3.1.

## 4.4 Class FMFeatureDecomposition

Each FMFeature aggregates one or more FMFeatureDecomposition elements. A FMFeatureDecomposition contains references to other features, and thus establishes a hierarchical organization of features. This hierarchy imposes certain restrictions on FMFeature s, for example declares some features as optional or mutually exclusive. It may also connect one FMFeatureModel to another FMFeatureModel by referring to its root feature.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000029_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table 4.4: FMFeatureDecomposition

| Class     | FMFeatureDecomposition                                                                                                                                                                                                             | FMFeatureDecomposition                                                                                                                                                                                                             | FMFeatureDecomposition                                                                                                                                                                                                             | FMFeatureDecomposition                                                                                                                                                                                                                  |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                         | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                         | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                         | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                              |
| Note      | A FMFeatureDecomposition describes dependencies between a list of features and their parent feature (i.e., the FMFeature that aggregates the FMFeatureDecomposition). The kind of dependency is defined by the attribute category. | A FMFeatureDecomposition describes dependencies between a list of features and their parent feature (i.e., the FMFeature that aggregates the FMFeatureDecomposition). The kind of dependency is defined by the attribute category. | A FMFeatureDecomposition describes dependencies between a list of features and their parent feature (i.e., the FMFeature that aggregates the FMFeatureDecomposition). The kind of dependency is defined by the attribute category. | A FMFeatureDecomposition describes dependencies between a list of features and their parent feature (i.e., the FMFeature that aggregates the FMFeatureDecomposition). The kind of dependency is defined by the attribute category.      |
| Base      | ARObject                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                |
| Attribute | Datatype                                                                                                                                                                                                                           | Mul.                                                                                                                                                                                                                               | Kind                                                                                                                                                                                                                               | Note                                                                                                                                                                                                                                    |
| category  | CategoryString                                                                                                                                                                                                                     | 1                                                                                                                                                                                                                                  | attr                                                                                                                                                                                                                               | The category of a FMFeatureDecomposition defines the type of dependency that is defined by the FMFeatureDecomposition. There are four different categories: MANDATORYFEATURE, OPTIONALFEATURE, ALTERNATIVEFEATURE, and MULTIPLEFEATURE. |
| feature   | FMFeature                                                                                                                                                                                                                          | 1..*                                                                                                                                                                                                                               | ref                                                                                                                                                                                                                                | The features that are affected by the dependency defined by the FMFeatureDecomposition.                                                                                                                                                 |
| max       | PositiveInteger                                                                                                                                                                                                                    | 0..1                                                                                                                                                                                                                               | attr                                                                                                                                                                                                                               | For a dependency of category MULTIPLEFEATURE, this defines the maximum number of features allowed.                                                                                                                                      |
| min       | PositiveInteger                                                                                                                                                                                                                    | 0..1                                                                                                                                                                                                                               | attr                                                                                                                                                                                                                               | For a dependency of category MULTIPLEFEATURE, this defines the minimum number of features allowed.                                                                                                                                      |

[TPS\_FMDT\_00041] Purpose of FMFeatureDecomposition glyph[ceilingleft] Each FMFeature aggregates zero or more FMFeatureDecomposition elements in the role decomposition . FMFeatureDecomposition thus establishes a hierarchical organization of FMFeature s. glyph[floorright] (RS\_FMDT\_00005)

A FMFeature that has no FMFeatureDecomposition is a leaf in the feature tree.

## 4.4.1 Constraints and Terminology for FMFeatureDecomposition

[TPS\_FMDT\_00014] Definition of Parent Feature , Child Feature glyph[ceilingleft] Let f be a FMFeature which aggregates a FMFeatureDecomposition that references a FMFeature f ′ in the role feature . Then f is the parent feature of f ′ , and f ′ is a child feature of f . glyph[floorright] (RS\_FMDT\_00005)

Each feature has at most one parent feature, but can have any number of child features, including zero. This is established by the fact that a feature model is organized as a tree, as determined by constraint [constr\_5021] below.

[constr\_5005] FMFeature shall not be referenced from more than one FMFeatureDecomposition glyph[ceilingleft] Let f be a FMFeature that is referenced from a FMFeatureDecomposition in the role feature . Then no other FMFeatureDecomposition shall reference f in the role feature . glyph[floorright] ()

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000030_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Constraint [constr\_5005] makes sure that every FMFeature has at most one parent feature (the number of child features is not limited for obvious reasons). This paves the way for the following definition of the underlying graph of a FMFeatureModel , which is in fact an underlying tree.

[TPS\_FMDT\_00034] Definition of Underlying Graph of a FMFeatureModel glyph[ceilingleft] Let F be a FMFeatureModel and { f 1 , f 2 , . . . , f n } be the set of FMFeature s that are referenced from F in the role feature .

Then the underlying graph of F is a graph G = ( V, E ) where

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

and glyph[floorright] (RS\_FMDT\_00005)

[constr\_5021] The underlying graph of a feature model shall be a tree. glyph[ceilingleft] Let F be a FMFeatureModel and G be the underlying graph of F as defined in [TPS\_FMDT\_00034]. Then G shall be a tree. Hence, we also refer to G as the underlying tree of F . glyph[floorright] ()

[constr\_5022] The root feature of a FMFeatureModel refers to the root of the underlying tree. glyph[ceilingleft] Let F be a FMFeatureModel and G be the underlying tree of F as defined in [TPS\_FMDT\_00034]. Furthermore, let r be the FMFeature referred to by the root feature of the FMFeatureModel .

Then the node in G which corresponds to r is the root of the tree G . glyph[floorright] ()

## 4.4.2 Categories of Feature Decompositions

The attribute category of a FMFeatureDecomposition defines the semantics for the FMFeature s referenced in the role feature . We define four categories for FMFeatureDecomposition , namely MANDATORYFEATURE , OPTIONALFEATURE , ALTERNATIVEFEATURE and MULTIPLEFEATURE :

- [TPS\_FMDT\_00015] MANDATORYFEATURE glyph[ceilingleft] All FMFeature s referenced in the role feature from a FMFeatureDecomposition that has the category MANDATORYFEATURE shall be present in a feature selection if and only if its parent FMFeature is included in the feature selection. glyph[floorright] (RS\_FMDT\_00006)
- [TPS\_FMDT\_00016] OPTIONALFEATURE glyph[ceilingleft] FMFeature s referenced in the role feature from a FMFeatureDecomposition that has the category OPTIONALFEATURE may be present in a feature selection if and only if its parent FMFeature is included in the feature selection. glyph[floorright] (RS\_FMDT\_00006)
- [TPS\_FMDT\_00017] ALTERNATIVEFEATURE glyph[ceilingleft] Exactly one of the FMFeature s referenced in the role feature from a FMFeatureDecomposition that has the category ALTERNATIVEFEATURE shall be present in a feature selec-

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000031_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

tion if and only if its parent FMFeature is included in the feature selection. glyph[floorright] (RS\_FMDT\_00006)

- [TPS\_FMDT\_00018] MULTIPLEFEATURE glyph[ceilingleft] One or more of the FMFeature s referenced in the role feature from a FMFeatureDecomposition that has the category MULTIPLEFEATURE shall be present in a feature selection if and only if its parent FMFeature is included in the feature selection. This is further constrained by the attributes min and max (see [TPS\_FMDT\_00012] and [con-str\_5013]). glyph[floorright] (RS\_FMDT\_00006)

These definitions are formalized in [TPS\_FMDT\_00046].

[TPS\_FMDT\_00046] Semantics of FMFeatureDecomposition glyph[ceilingleft] Let S be a set of FMFeature s and let f, f 1 , f 2 , . . . , f n be FMFeature s where f is the parent feature for f 1 , f 2 , . . . , f n . Furthermore, let d be the FMFeatureDecomposition that is aggregated by f in the role decomposition where { f 1 , f 2 , . . . , f n } are all referenced from d in the role feature .

Based on the category of the FMFeatureDecomposition d , the following conditions are defined:

## MANDATORYFEATURE

<!-- formula-not-decoded -->

## OPTIONALFEATURE

<!-- formula-not-decoded -->

## ALTERNATIVEFEATURE

<!-- formula-not-decoded -->

## MULTIPLEFEATURE

<!-- formula-not-decoded -->

## glyph[floorright] (RS\_FMDT\_00006)

Note that [TPS\_FMDT\_00046] does not require that the conditions are fulfilled. Only if S is a valid feature selection (see [TPS\_FMDT\_00030]), then all conditions have to be fulfilled. This is necessary because a feature selection may be incomplete, for example if features are selected in a step-by-step process where only the 'final' feature selection fulfills all constraints.

## 4.4.3 Attributes min and max

If the optional attributes min and max are present, they restrict how many multiple features may be selected.

[TPS\_FMDT\_00012] Default values for attributes min and max of FMFeatureDecomposition glyph[ceilingleft] If min and max are missing, then the values 1 (for min ) and ∞ (for max ) are assumed in [TPS\_FMDT\_00046]. glyph[floorright] (RS\_FMDT\_00007)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000032_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

In other words, if min and max are not specified, then a valid feature selection shall contain at least one of the features, but there is no upper bound. Technically, ∞ in [TPS\_FMDT\_00012] translates to the maximum number that can be represented by PositiveInteger .

[constr\_5013] Attributes min and max of FMFeatureDecomposition reserved for category MULTIPLEFEATURE glyph[ceilingleft] The optional attributes min and max of FMFeatureDecomposition are only allowed to be present if the category of the FMFeatureDecomposition is MULTIPLEFEATURE . glyph[floorright] ()

## 4.4.4 Hierarchical decomposition of Feature Models

There is a special case where FMFeatureDecomposition may reference a feature in another FMFeatureModel . This is useful for hierarchical decomposition of FMFeatureModel s. However, this is only allowed if the referenced feature is the root feature.

[constr\_5010] FMFeatureDecomposition may refer to a root feature of another feature model, but only once. glyph[ceilingleft] Let f A be a FMFeature that is referenced by FMFeatureModel A in the role feature , but is also referenced from a FMFeatureDecomposition that is aggregated by a FMFeature f B in the role decomposition .

glyph[negationslash]

Furthermore, let B be the FMFeatureModel that references f B in the role feature with A = B . That is, f A and f B belong to different feature models.

Then both the following conditions shall hold:

1. f A is referenced from A in the role root .
2. There is no other FMFeatureDecomposition (neither in B nor in any other FMFeatureModel ) that references f B in the role feature .

glyph[floorright] ()

The second condition in [constr\_5010] is necessary to make sure that the overall structure of the combined feature models is still a tree (see also [TPS\_FMDT\_00034] and [constr\_5021]).

## 4.4.5 Why use referencing for FMFeature instead of aggregation?

We could also have defined feature models such that FMFeatureModel aggregates a single FMFeature (the root feature), and FMFeatureModel then recursively aggregates other FMFeature s. With this approach, several of the constraints defined earlier in this section would have been unnecessary because this aggregation naturally forms a tree.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000033_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

However, this approach would not work for the decomposition of feature models as described in Section 4.4.4. In this case, a FMFeatureDecomposition refers to the root of a different FMFeatureModel . This cannot easily be done by aggregation.

## 4.5 Class FMFeatureRestriction

The hierarchy established by FMFeatureDecomposition (see Section 4.4) covers many use cases for constraining the inclusion of a feature into a feature selection.

There are however circumstances where more elaborate constraints are necessary. FMFeatureDecomposition defines constraints for features which share the same parent features. For example, it may express that several features are alternatives within the context of their parent (typically, a 'Car' either contains a 'Diesel' or a 'Gasoline' engine, but not both), but it cannot express that a FMFeature depends on another FMFeature accross the tree, or contradicts a combination of two other features.

A FMFeature may aggregate a number of FMFeatureRestriction elements that further limit its inclusion in a feature selection. A FMFeatureRestriction aggregates a boolean 2 expression in the role restriction which constrains whether a particular feature is allowed to become part of a FMFeatureSelection .

More precisely, a feature may only become part of a feature selection if at least one of its restrictions evaluate to true . That is, all the restrictions are merged into a single boolean expression; the individual restrictions are combined by a ∨ operator. For simlicity, there are no priorities among the restrictions.

Table 4.5: FMFeatureRestriction

| Class       | FMFeatureRestriction                                                                                                                               | FMFeatureRestriction                                                                                                                               | FMFeatureRestriction                                                                                                                               | FMFeatureRestriction                                                                                                                               |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Package     | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                         | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                         | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                         | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                         |
| Note        | Defines restrictions for FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if at least one of its restrictions evaluate to true. | Defines restrictions for FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if at least one of its restrictions evaluate to true. | Defines restrictions for FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if at least one of its restrictions evaluate to true. | Defines restrictions for FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if at least one of its restrictions evaluate to true. |
| Base        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                           | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                           | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                           | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                           |
| Attribute   | Datatype                                                                                                                                           | Mul.                                                                                                                                               | Kind                                                                                                                                               | Note                                                                                                                                               |
| restriction | FMConditionBy FeaturesAndAttr ibutes                                                                                                               | 1                                                                                                                                                  | aggr                                                                                                                                               | A formula that contains the actual restriction.                                                                                                    |

[TPS\_FMDT\_00045] Semantics of FMFeatureRestriction glyph[ceilingleft] Let S be a feature selection for a FMFeatureModel , and f be a FMFeature with a set of FMFeatureRestriction s { R 1 , R 2 , . . . , R n } . Let { C 1 , C 2 , . . . , C n } be the FMFormulaByFeaturesAndAttributes elements that are aggregated by R i in the role restriction . Then the feature defines the following condition:

<!-- formula-not-decoded -->

2 I.e., its value is interpreted as a boolean value.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000034_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## glyph[floorright] (RS\_FMDT\_00008)

Note that [TPS\_FMDT\_00045] only defines a condition, but does not require that the condition is fulfilled by the feature selection. Only a valid feature selection (see [TPS\_FMDT\_00030]) requires that the condition is fulfilled.

The condition stated in [TPS\_FMDT\_00045] works only in one direction. Even if all conditions are true , a specific feature may still be left out of a valid feature selection. On the contrary, if the feature is contained in a valid feature selection, at least one restriction has to be true. This is different from a FMFeatureRelation , which may force a feature to be part of a valid feature selection (see Section 4.6).

glyph[negationslash]

We do not impose further constraints on the restrictions that can be used with FMFeatureRestriction . This means that it is in the responsibility of the creator 3 of the restriction to make sure that no circular dependencies or conflicts are introduced. For example, it is perfectly legal for a feature f to have the restriction = f , although this may not very useful because the feature can never be selected.

## 4.5.1 Identifying and documenting FMFeatureRestriction s

Because FMFeatureRestriction is based on Identifiable , it may contain the optional attributes shortName , introduction , and desc .

[TPS\_FMDT\_00062] Identifying FMFeatureRestriction s glyph[ceilingleft] The attribute shortName can be used to distinguish relations in case a FMFeature aggregates several FMFeatureRestriction s. glyph[floorright] (RS\_FMDT\_00004)

[TPS\_FMDT\_00063] Documenting FMFeatureRestriction s glyph[ceilingleft] The attributes introduction and desc may be used to provide a human readable description for a FMFeatureRestriction . glyph[floorright] (RS\_FMDT\_00004)

## 4.5.2 Example

Consider a feature f that has the following restriction:

<!-- formula-not-decoded -->

This restriction defines that f may only be part of a feature selection if f 1 , f 2 and f 3 are also included in that feature selection. This cannot be expressed with a feature tree because f would have to be a mandatory child of all three features, which is clearly a violation of the tree structure.

On the opposite side, it would be possible to define mandatory, optional, alternative and multiple features solely with restrictions. For example, the fact that features f and

3 The creator of the restriction can be one or more people, or even a tool.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000035_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

f ′ are mutually exclusive (that is, alternate features) could be expressed by assigning the restriction ¬ f ′ to f and the restriction ¬ f to f ′ .

By extending this approach, it would be possible to replace the different categories defined for FMFeatureDecomposition in Section 4.4. We did not follow this direction because it would be easy to generate such restrictions from a decomposition, but it would be hard to translate them back into decompositions without proper annotation.

## 4.6 Class FMFeatureRelation

As we have seen in Section 4.5, a FMFeatureRestriction is a boolean expression that restricts whether a feature may be included in a feature selection or not. In this section, we define FMFeatureRelation s, which work differently in that they impose requirements instead of restrictions.

For example, the relation F 1 requires F 2 states that the inclusion of feature F 1 in a feature selection requires that feature F 2 is also selected. Similarly, the relation F 1 excludes F 2 states that if feature F 1 is part of a feature selection then it is required that feature F 2 is not present.

Relations are implemented by the class FMFeatureRelation . A FMFeatureRelation refers to a number of FMFeature s in the role feature ; these are the target features of the relation.

Table 4.6: FMFeatureRelation

| Class     | FMFeatureRelation                                                                                                                                                                                               | FMFeatureRelation                                                                                                                                                                                               | FMFeatureRelation                                                                                                                                                                                               | FMFeatureRelation                                                                                                                                                                                               |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                      |
| Note      | Defines relations for FMFeatures, for example dependencies on other FMFeatures, or conflicts with other FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if all its relations are fulfilled. | Defines relations for FMFeatures, for example dependencies on other FMFeatures, or conflicts with other FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if all its relations are fulfilled. | Defines relations for FMFeatures, for example dependencies on other FMFeatures, or conflicts with other FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if all its relations are fulfilled. | Defines relations for FMFeatures, for example dependencies on other FMFeatures, or conflicts with other FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if all its relations are fulfilled. |
| Base      | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                                        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                                        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                                        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                                        |
| Attribute | Datatype                                                                                                                                                                                                        | Mul.                                                                                                                                                                                                            | Kind                                                                                                                                                                                                            | Note                                                                                                                                                                                                            |
| feature   | FMFeature                                                                                                                                                                                                       | 1..*                                                                                                                                                                                                            | ref                                                                                                                                                                                                             | The FMFeature that is targeted by this FMFeatureRelation.                                                                                                                                                       |

[TPS\_FMDT\_00020] Structure of FMFeatureRelation glyph[ceilingleft] A FMFeatureRelation R establishes a binary relation between two features:

1. The FMFeature f which aggregates R .
2. The FMFeature f ′ which R refers to in the role feature .

A FMFeatureRelation is always directed from f to f ′ .

If R refers to features { f 1 , f 2 , . . . , f n } in the role feature , then R establishes n such binary relations. glyph[floorright] (RS\_FMDT\_00008)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000036_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

The particular type of a relation is specified by its category attribute, which is covered in Section 4.6.1. We have defined a number of predefined relation types, which are listed in Section 4.6.3.

Obviously, a feature shall not establish a relation to itself.

[constr\_5001] FMFeatureRelation shall not establish self-references glyph[ceilingleft] A FMFeatureRelation that is aggregated by a FMFeature f shall not reference f in the role feature . In other words: self-references are not allowed. glyph[floorright] ()

[constr\_5001] helps to avoid conflicting relations such as ' f conflicts f '. Note that [con-str\_5001] cannot prevent all possible conflicts; for example a feature f might require a feature f ′ which in turn conflicts with f . Since the category of a FMFeatureRelation is designed to be extensible (see [TPS\_FMDT\_00023]), it is not feasible to formulate constraints that cover all possible conflicts.

## 4.6.1 Attribute category

Because a FMFeatureRelation is an Identifiable , it has a category attribute.

[TPS\_FMDT\_00021] category attribute of FMFeatureRelation glyph[ceilingleft] The attribute category of a FMFeatureRelation specifies the kind of relation that is implemented here. glyph[floorright] (RS\_FMDT\_00008)

Section 4.6.3 presents an overview of all predefined relations.

[TPS\_FMDT\_00023] Extensibility of category attribute of FMFeatureRelation glyph[ceilingleft] The attribute category of FMFeatureRelation can be extended by proprietary relation types that go beyond those that are defined in this section. glyph[floorright] (RS\_FMDT\_00008)

For example, a company may define proprietary relations that are only used in-house (or shared with selected customers). It is obviously no longer possible to safely exchange such a model with everybody , but it is a valid use case for a limited audience.

## 4.6.2 Identifying and documenting FMFeatureRelation s

Because FMFeatureRelation is based on Identifiable , it may contain the optional attributes shortName , introduction , and desc .

[TPS\_FMDT\_00052] Identifying FMFeatureRelation s glyph[ceilingleft] The attribute shortName can be used to distinguish relations in case a FMFeature aggregates several FMFeatureRelation s. glyph[floorright] (RS\_FMDT\_00004)

[TPS\_FMDT\_00061] Documenting FMFeatureRelation s glyph[ceilingleft] The attributes introduction and desc may be used to provide a human readable description for a FMFeatureRelation . glyph[floorright] (RS\_FMDT\_00004)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000037_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 4.6.3 Predefined Relations

[TPS\_FMDT\_00019] Predefined values for the category of FMFeatureRelation glyph[ceilingleft] In the following list, f is the feature that aggregates a FMFeatureRelation R in the role relation , and f 1 , f 2 , . . . , f n are the features that R refers to in the role feature .

- REQUIRES f shall only be part of a feature selection if f 1 , f 2 , . . . , f n are also part of this feature selection.
- EXCLUDES If f is part of a feature selection, then f 1 , f 2 , . . . , f n shall not be part of this feature selection.
- RECOMMENDED\_FOR If one or more of the referenced features are selected then it is recommended to also include this one.
- DISCOURAGED\_FOR Opposite of RECOMMENDED\_FOR : it is not recommended to include this feature if one or more of the referenced features are selected.
- IMPACTS Selecting this feature has impact on all of the referenced features. 'Impacted by' means that if one or more of the referenced features are selected then this feature has impact on the selected referenced features.
- FUNCTIONAL\_DEPENDENT There is a functional dependency between this feature and the referenced features.

For the following relation, assume that FMFeature s f ′ 1 , f ′ 2 , . . . , f ′ m is a set of features each of which aggregates a FMFeatureRelation R i in the role relation , and f 1 , f 2 , . . . , f n are the common 4 features that all R i refer to in the role feature .

PROVIDES If f 1 , f 2 , . . . , f n are part of a feature selection, then at least one of f ′ 1 , f ′ 2 , . . . , f ′ m shall be part of this feature selection.

The details for RECOMMENDED\_FOR , DISCOURAGED\_FOR , IMPACTS and FUNC-TIONAL\_DEPENDENT shall be given in attributes introduction and desc because they cannot be formalized. For tools, this means that these relations give hints to the user making the configuration. In contrast, a corresponding restriction can be derived automatically for relations REQUIRES and EXCLUDES .

glyph[floorright] (RS\_FMDT\_00008)

[TPS\_FMDT\_00044] Semantics of FMFeatureRelation glyph[ceilingleft] Let S be a feature selection and f be a FMFeature with a FMFeatureRelation R that references FMFeature s f 1 , f 2 , . . . , f n in the role feature . Then R defines the following conditions:

category of R is REQUIRES

<!-- formula-not-decoded -->

category of R is EXCLUDES

<!-- formula-not-decoded -->

4 The individual R i may to refer to additional FMFeature s, but here we are only interested in the common subset.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000038_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Next, S be a feature selection and f ′ 1 , f ′ 2 , . . . , f ′ m be FMFeature s, each of which aggregates a FMFeatureRelation R i that references a set of features FMFeature s F i in the role feature . Assume that all R i have the same category , and let { f 1 , f 2 , . . . , f n } = F 1 ∩ F 2 ∩ . . . ∩ F m be the common features of all relations R i . Then R defines the following condition:

category of R i is PROVIDES

<!-- formula-not-decoded -->

All other relations do not define formal relations. Instead, the attributes introduction and desc (which exist because FMFeatureRelation is based on Identifiable ) may provide a human-readable description of the meaning of the restriction.

glyph[floorright] (RS\_FMDT\_00008)

Note that a FMFeatureRelation just defines a condition and does not demand that this condition is actually fulfilled. This is because a feature selection might be incomplete. Only in a valid feature selection (see [TPS\_FMDT\_00030]) the conditions have to be obeyed.

## 4.7 Hierarchy, Restrictions and Relations

In this chapter, we have defined three different ways to introduce relationships between features: the hierarchy (Section 4.4), restrictions (Section 4.5) and relations (Section 4.6):

1. The hierarchy ( FMFeatureDecomposition ) only affects features of the same category that have the same parent 5 in the feature tree. That is, alternative features only depend on their parent and on siblings that are also alternative features, multiple features only depend on their parent and on siblings that are also multiple features, and optional and mandatory features only depend on their parent.
2. Features with restrictions ( FMFeatureRestriction ) depend on other features in the same feature model or even in another feature model. Unlike before, the relative position within the hierarchy does not play a role here.

This is a more powerful approach than hierarchical dependencies, but restrictions need to be handled with more care than those defined by hierarchy. For example, it is easy to introduce circular dependencies or contradictions with restrictions.

3. Relations among features ( FMFeatureRelation ) may also introduce dependencies between features regardless of their position in the feature tree, but their scope is more limited.

5 More precisely, FMFeature which are referenced from the same FMFeatureDecomposition in the role feature .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000039_d01776cffb006531343f8a631a37e15329160005f122df8dccb66a4157013fbd.png)

However, unlike in a restriction, where a feature depends on other features, a relation may influence other features. If feature A requires feature B , then a feature selection which includes A also has to include B .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000040_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 5 Feature Selection

A feature model does not describe a single product, but a set of products with common characteristics - a product line . An individual product is described by a specific combination of features. To be valid, such a combination of features needs to adhere to the various constrains defined in the feature model: hierarchical structure (Section 4.4), restrictions (Section 4.5), and relations (Section 4.6).

[TPS\_FMDT\_00060] Purpose of FMFeatureSelectionSet glyph[ceilingleft] In AUTOSAR, a set of features that describes a product is implemented by the class FMFeatureSelectionSet . glyph[floorright] (RS\_FMDT\_00003)

Figure 5.1: Class FMFeatureSelectionSet

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000041_87beb16ca965656c6c33e00d8ea7043b568a84c058b63604e31283d38f999afb.png)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000042_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 5.1 Example

Table 5.1 shows an example for a feature selection.

| Feature                    | Sports Edition   | Family Edition   |
|----------------------------|------------------|------------------|
| Engine                     | +                | +                |
| Gasoline Engine            | +                | -                |
| Diesel Engine              | -                | +                |
| Engine Controller          | +                | +                |
| Gasoline Engine Controller | +                | -                |
| Diesel Engine Controller   | -                | +                |
| Doors                      | +                | +                |
| Two Doors                  | +                | +                |
| Four Doors                 | -                | +                |
| Convertible                | +                | -                |
| Sunroof                    | -                | +                |
| Electric window lift       | +                | +                |
| Halogen lights             | +                | +                |

Table 5.1: Sample Feature Selection

We are re-using the example feature model 1.1 from Section 1.3 here. In our example, two feature selections are defined: Sports Edition and Family Edition , which correspond to two different car models. Some features, for example the halogen lights, are available in both models, while others are different: then Sports Edition uses a gasoline engine, while the Family Edition uses a diesel engine.

So, in its basic form, a feature selection is simply a list of features that are included in a variant 1 , as indicated by the plus sign in example 5.1.

In our specification, we also allow variants to inherit from other variants. For example, all feature selections that are specific for a particular country (the famous 'wheel on left/right side' distinction) may be contained in a separate feature model. A car model that is destined for a particular country can then simply include the country specific feature model.

## 5.2 Class FMFeatureSelection

A FMFeatureSelection represents a single FMFeature . The FMFeatureSelection has three attributes, state , minimumSelectedBindingTime and maximumSelectedBindingTime . The attribute state defines whether the feature is actually selected or not, or whether this is not yet decided. The attributes minimumSelectedBindingTime and maximumSelectedBindingTime define at which binding time the selection is supposed to happen.

1 In our example, there are only variants for models of complete cars. This is of course an oversimplification; in the real world, variants are much more fine granular. For example, there could be country specific variants of Sports Edition or Family Edition .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000043_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table 5.2: FMFeatureSelection

| Class                        | FMFeatureSelection                                                                                  | FMFeatureSelection                                                                                  | FMFeatureSelection                                                                                  | FMFeatureSelection                                                                                                                                                                                                                                                            |
|------------------------------|-----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                          | M2::AUTOSARTemplates::FeatureModelTemplate                                                          | M2::AUTOSARTemplates::FeatureModelTemplate                                                          | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                                                                    |
| Note                         | A FMFeatureSelection represents the state of a particular FMFeature within a FMFeatureSelectionSet. | A FMFeatureSelection represents the state of a particular FMFeature within a FMFeatureSelectionSet. | A FMFeatureSelection represents the state of a particular FMFeature within a FMFeatureSelectionSet. | A FMFeatureSelection represents the state of a particular FMFeature within a FMFeatureSelectionSet.                                                                                                                                                                           |
| Base                         | ARObject,Identifiable,MultilanguageReferrable,Referrable                                            | ARObject,Identifiable,MultilanguageReferrable,Referrable                                            | ARObject,Identifiable,MultilanguageReferrable,Referrable                                            | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                                                                                                      |
| Attribute                    | Datatype                                                                                            | Mul.                                                                                                | Kind                                                                                                | Note                                                                                                                                                                                                                                                                          |
| attributeVa lue              | FMAttributeValu e                                                                                   | *                                                                                                   | aggr                                                                                                | This defines a value for the attribute that is referred to in the role definition. Note that a FMFeatureSelection cannot include two FMAttributeValues that refer to the same FMAttributeDef in the role definition. Tags: xml.sequenceOffset=50                              |
| feature                      | FMFeature                                                                                           | 1                                                                                                   | ref                                                                                                 | The FMFeature whose state is defined by this FMFeatureSelection.                                                                                                                                                                                                              |
| maximumS electedBin dingTime | BindingTimeEn um                                                                                    | 0..1                                                                                                | attr                                                                                                | Tags: xml.sequenceOffset=10 Defines an upper bound for the binding time of the variation points that are associated with the FMFeature, and refines its maximumIntendedBindingTime. This attribute is meant as a hint for the development process.                            |
| minimumS electedBin dingTime | BindingTimeEn um                                                                                    | 0..1                                                                                                | attr                                                                                                | Tags: xml.sequenceOffset=40 Defines a lower bound for the binding time of the variation points that are associated with the FMFeature, and refines its minimumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=30 |
| state                        | FMFeatureSele ctionState                                                                            | 1                                                                                                   | attr                                                                                                | Defines how the FMFeature that is described by this FMFeatureSelection contributes to the FMFeatureSelectionSet. A FMFeature may have the state selected, deselected or undecided. Tags: xml.sequenceOffset=20                                                                |

## 5.2.1 Reference feature

The reference feature points to the feature that is described by this FMFeatureSelection .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000044_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 5.2.2 Attribute state

FMFeatureSelection has an attribute state that defines how the feature referred to by feature contributes to the selection.

Table 5.3: FMFeatureSelectionState

| Enumeration   | FMFeatureSelectionState                                                                          |
|---------------|--------------------------------------------------------------------------------------------------|
| Package       | M2::AUTOSARTemplates::FeatureModelTemplate                                                       |
| Note          | Defines how a particular FMFeature contributes to a FMFSelectionSet.                             |
| Literal       | Description                                                                                      |
| deselected    | The feature is excluded from the selection.                                                      |
| selected      | The feature is included in the selection.                                                        |
| undecided     | It is not yet decided whether the feature shall be included into or excluded from the selection. |

The value undecided needs further explanation. In a FMFeatureSelectionSet F that is not included by another FMFeatureSelectionSet , the value undecided is not useful - in this case, a FMFeature should either have the state selected or deselected (or the FMFeatureSelection should be entirely missing).

However, if there is a FMFeatureSelectionSet F ′ that includes F , then it may be useful to set the value of state of a particular feature FMFeature f in F ′ , and not in F . This cannot be done if f already has a state in F that is it is either selected or deselected . Hence, there is the need for a third value for state that can be overridden: undecided . For a more detailed explanation, wee Section 5.4.

In example 5.1, ' + ' corresponds to the state selected , and ' -' corresponds to the state deselected . There are no undecided features because the example has deliberately been kept simple and does not use feature selections that include other feature selections.

## 5.2.3 FMAttributeValue

Each FMFeatureSelection aggregates a FMAttributeValue in the role attributeValue . This defines the value for a particular attribute of a feature in the context of this FMFeatureSelection .

Table 5.4: FMAttributeValue

| Class      | FMAttributeValue                           | FMAttributeValue                           | FMAttributeValue                           | FMAttributeValue                                 |
|------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------------|
| Package    | M2::AUTOSARTemplates::FeatureModelTemplate | M2::AUTOSARTemplates::FeatureModelTemplate | M2::AUTOSARTemplates::FeatureModelTemplate | M2::AUTOSARTemplates::FeatureModelTemplate       |
| Note       |                                            |                                            |                                            |                                                  |
| Base       | ARObject                                   | ARObject                                   | ARObject                                   | ARObject                                         |
| Attribute  | Datatype                                   | Mul.                                       | Kind                                       | Note                                             |
| definition | FMAttributeDef                             | 1                                          | ref                                        | This refers to the definition of this attribute. |
| value      | Numerical                                  | 1                                          | attr                                       | This represents the value of this attribute.     |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000045_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

[TPS\_FMDT\_00053] Semantics of FMAttributeValue glyph[ceilingleft] A FMAttributeValue defines a value for the FMAttributeDef that is referenced in the role definition . The particular value is stored in the attribute value . glyph[floorright] (RS\_FMDT\_00009)

[constr\_5027] Semantics of attributes max and min of FMAttributeDef in class FMAttributeValue glyph[ceilingleft] Let v be the attribute value of an FMAttributeValue V that refers to FMAttributeDef D in the role definition . Furthermore, let min and max be the values of the attributes min and max of D .

The following condition shall hold true:

<!-- formula-not-decoded -->

glyph[floorright] ()

Obviously, we do not want two FMAttributeValue s that refer to the same FMAttributeDef . Otherwise, it would not be clear which value to choose.

[constr\_5028] Only one FMAttributeValue per FMAttributeDef glyph[ceilingleft] Let S be a FMFeatureSelectionSet whose FMFeatureSelection s aggregate FMAttributeValue s { v 1 , v 2 , . . . , v n } in the role attributeValue . For each v i , let f i be the FMFeature to which v i refers to in the role attributeDef . Then the following condition shall hold:

glyph[negationslash]

glyph[negationslash]

<!-- formula-not-decoded -->

glyph[floorright] ()

## 5.2.3.1 Example

A feature may define an attribute named 'pc' that specifies the power consumption for this feature, and whose values need to lie between 0 and 1000 milliwatt. In this case, the feature defines an FMAttributeDef where attribute min has the value 0 , and max has the value 1000 .

Furthermore, assume that FMFeature f has child features f 1 , f 2 , f 3 , and f 4 that are all optional. All these features define an attribute named 'pc'. Then f could add a FMFeatureRestriction to make sure that the power consumption of its child features does not exceed the power consumption allocated for f :

<!-- formula-not-decoded -->

This can be useful if not every combination of f 1 , f 2 , f 3 , and f 4 adheres to the allocated power consumption for f .

Furthermore, assume that the allowed power consumption of f depends on the car type. In this case, the FMFeatureSelection that refers f in the role feature may define a FMAttributeValue that overrides the default value given in f 's FMAttributeDef .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000046_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 5.2.4 Selected Binding Time

[TPS\_FMDT\_00055] Semantics of minimumSelectedBindingTime and maximumSelectedBindingTime glyph[ceilingleft] These two attributes refine the attributes minimumIntendedBindingTime and minimumIntendedBindingTime that are defined at the FMFeature to which the FMFeatureSelection refers to in the role feature . glyph[floorright] (RS\_FMDT\_00002, RS\_FMDT\_00016)

[TPS\_FMDT\_00056] minimumSelectedBindingTime and maximumSelectedBindingTime are only hints glyph[ceilingleft] The attributes minimumSelectedBindingTime and maximumSelectedBindingTime are only meant as hints for the development process to guide the selection of correct variability implementation. glyph[floorright] (RS\_FMDT\_00002)

## 5.3 Class FMFeatureSelectionSet

A FMFeatureSelectionSet aggregates an arbitrary number of FMFeatureSelection elements in the role of selection . Each FMFeatureSelection corresponds to a particular feature in a feature model, and states whether this feature is included into the selection or not.

Table 5.5: FMFeatureSelectionSet

| Class         | FMFeatureSelectionSet                                                                                                                      | FMFeatureSelectionSet                                                                                                                      | FMFeatureSelectionSet                                                                                                                      | FMFeatureSelectionSet                                                                                                                                                              |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package       | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                 | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                 | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                 | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                         |
| Note          | A FMFeatureSelectionSet is a set of FMFeatures that describes a specific product. Tags: atp.recommendedPackage=FMFeatureModelSelectionSets | A FMFeatureSelectionSet is a set of FMFeatures that describes a specific product. Tags: atp.recommendedPackage=FMFeatureModelSelectionSets | A FMFeatureSelectionSet is a set of FMFeatures that describes a specific product. Tags: atp.recommendedPackage=FMFeatureModelSelectionSets | A FMFeatureSelectionSet is a set of FMFeatures that describes a specific product. Tags: atp.recommendedPackage=FMFeatureModelSelectionSets                                         |
| Base          | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                  | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                  | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                  | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                          |
| Attribute     | Datatype                                                                                                                                   | Mul.                                                                                                                                       | Kind                                                                                                                                       | Note                                                                                                                                                                               |
| featureMo del | FMFeatureMod el                                                                                                                            | *                                                                                                                                          | ref                                                                                                                                        | All FMFeatures in this FMFeatureSelectionSet shall be part of the referenced FMFeatureModel.                                                                                       |
| include       | FMFeatureSele ctionSet                                                                                                                     | *                                                                                                                                          | ref                                                                                                                                        | Each FMFeatureSelectionSet may include one or more FMFeatureSelectionSets. This establishes a hierarchy among FMFeatureSelectionSets. See constr_5003 and constr_5025 for details. |
| selection     | FMFeatureSele ction                                                                                                                        | *                                                                                                                                          | aggr                                                                                                                                       | The set of FMFeatureSelections of this FMFeatureSelectionSet.                                                                                                                      |

## 5.3.1 Terminology and constraints

FMFeatureSelectionSet aggregates its FMFeatureSelection s, so it is not possible that a particular FMFeatureSelection is contained twice in a FMFeatureSelectionSet . However, two or more FMFeatureSelection s could refer to the same FMFeature in the role feature , which could introduce ambiguities if the state of the FMFeatureSelection s is different. Hence, we do not allow this.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000047_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

[constr\_5018] FMFeatureSelectionSet shall not include the same feature twice glyph[ceilingleft] Let { s 1 , s 2 , . . . , s n } be the set of FMFeatureSelection elements that are aggregated by a FMFeatureSelectionSet in the role selection . Furthermore, for each s i , let f i be the FMFeature that is referred to in the role feature . Then the following condition shall hold true:

glyph[negationslash]

glyph[negationslash]

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

glyph[floorright] ()

Constraint [constr\_5018] makes sure that a FMFeatureSelectionSet assigns a unique state to each FMFeature in its associated FMFeatureModel .

[TPS\_FMDT\_00009] Definition of Feature Set of a FMFeatureSelectionSet glyph[ceilingleft] Let S be a FMFeatureSelectionSet and { s 1 , s 2 , . . . , s n } be the set of FMFeatureSelection s aggregated by S in the role selection .

Then the feature set of S is the set of FMFeature s { f 1 , f 2 , . . . , f n } where s i refers to f i in the role feature . glyph[floorright] (RS\_FMDT\_00003)

[constr\_5018] makes sure that if a FMFeatureSelectionSet aggregates n FMFeatureSelection s, then its feature set also has the size n . However, a FMFeatureSelectionSet does not need to enumerate all FMFeature s of the associated FMFeatureModel . Nevertheless, all FMFeature s need to come from the same FMFeatureModel , as outlined in [constr\_5023]:

[constr\_5023] FMFeatureSelectionSet may only refer to FMFeature s from the associated FMFeatureModel glyph[ceilingleft] Let S be a FMFeatureSelectionSet , and { f 1 , f 2 , . . . , f n } be its feature set ([TPS\_FMDT\_00009]). Furthermore, let { g 1 , g 2 , . . . , g m } be the combined feature sets of the FMFeatureModel s to which S refers to in the role featureModel .

Then the following condition shall hold: { f 1 , f 2 , . . . , f n } ⊆ { g 1 , g 2 , . . . , g m } . glyph[floorright] ()

Note that if a FMFeature f is missing from a FMFeatureSelectionSet S , its state is not automatically equivalent to deselected . This would only be the case if S does not include another FMFeatureSelectionSet and is not included in another FMFeatureSelectionSet (see also 5.4).

## 5.3.2 Relation include

A FMFeatureSelectionSet may refer to other FMFeatureSelectionSet s in the role include . If FMFeatureSelectionSet A includes FMFeatureSelectionSet B , then the total features selected by A is the sum of the features selected by A and the features selected by B .

[constr\_5024] FMFeatureSelectionSet shall not include itself glyph[ceilingleft] Let S be a FMFeatureSelectionSet and let S ′ be the FMFeatureSelectionSet to which S refers to in the role include .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000048_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

Then the following condition shall hold: S = S ′ . glyph[floorright] ()

glyph[negationslash]

Next, we define a graph structure that describes the include relations among FMFeatureSelectionSet s:

[TPS\_FMDT\_00032] Inclusion graph for FMFeatureSelectionSet s glyph[ceilingleft] Let { S 1 , S 2 , . . . , S n } be the set of all FMFeatureSelectionSet s in an AUTOSAR model. Then the inclusion graph for all FMFeatureSelectionSet s is a graph G = ( V, E ) where

<!-- formula-not-decoded -->

glyph[floorright] (RS\_FMDT\_00003)

Obviously, the inclusion graph for an AUTOSAR model is allowed to contain isolated nodes FMFeatureSelectionSet s that stand on their own and do not include other FMFeatureSelectionSet or are included elsewhere.

[constr\_5024] can also be described in terms of the inclusion graph : the inclusion graph does not allow self loops. With the next constraint, we generalize this constraint and disallow cycles in the include relations:

[constr\_5002] FMFeatureSelectionSet shall not have cycles in the include relation glyph[ceilingleft] Let S be a FMFeatureSelectionSet and let G be the inclusion graph for all FMFeatureSelectionSet s as defined in [TPS\_FMDT\_00032]. There shall be no cycles in the inclusion graph. glyph[floorright] ()

## 5.4 state and include

Consider the following situation. FMFeatureSelectionSet s S , S 1 and S 2 include FMFeatureSelection s that refer to the same FMFeature f . Let s , s 1 and s 2 be the value of the attribute state of the FMFeatureSelection that refers to f in S , S 1 and S 2 , respectively.

Two questions arise from that:

1. If S includes S 1 , which values may s assume?
2. If S includes S 1 and S 2 , which combination of values for s 1 and s 2 are allowed and which values may s assume?

In case 1, s should never override s 1 . That is, if s 1 is already selected , then s cannot be deselected , but it may be undecided . Vice versa, if s 1 is already deselected , then s cannot be selected , but it may be undecided . Finally, if s 1 is undecided , then s may assume any value.

[constr\_5003] FMFeatureSelectionSet shall not overwrite the state of included features glyph[ceilingleft] Let S be a FMFeatureSelectionSet that aggregates a FMFeatureSelection that has the state s and which refers to a FMFeature f in the role

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000049_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

feature . Furthermore, let S 1 be a FMFeatureSelectionSet that aggregates a FMFeatureSelection that has the state s 1 and refers to the same FMFeature f in the role feature . Finally assume that S refers to S 1 in the role include .

Then the following conditions shall hold:

1. If the value of the attribute state of s 1 is undecided , then the value of the attribute state of s may be one of selected , deselected , and undecided .
2. If the value of the attribute state of s 1 is selected or deselected , then the value of the attribute state of s shall be the same as the attribute state in s 1 , or undecided .
3. Any other constellation is considered an error.

Table 5.6: Summary: FMFeatureSelectionSet S includes S 1 .

|         | s (state in S )   | s 1 (state in S 1 )   |
|---------|-------------------|-----------------------|
| valid   | selected          | selected              |
| invalid | selected          | deselected            |
| valid   | selected          | undecided             |
| invalid | deselected        | selected              |
| valid   | deselected        | deselected            |
| valid   | deselected        | undecided             |
| valid   | undecided         | selected              |
| valid   | undecided         | deselected            |
| valid   | undecided         | undecided             |

The behavior is summarized in Table 5.6. Some combinations are labeled as invalid ; these are the cases where the state of a feature that is already selected or deselected would be overwritten with a different value.

In case 2, the difference is that there is not just a s 1 , but also a s 2 . So, we need to make sure that s 1 and s 2 do not make contradictory statements about f . That is, it should not happen that s 1 is selected and s 2 is deselected, or vice versa. Again, an undecided in s 1 or s 2 is uncritical.

[constr\_5025] FMFeatureSelectionSet shall not overwrite the state of included features glyph[ceilingleft] Let S be a FMFeatureSelectionSet that aggregates a FMFeatureSelection that has the state s and which refers to a FMFeature f in the role feature . Furthermore, let S 1 ( S 2 ) be a FMFeatureSelectionSet that aggregates a FMFeatureSelection that has the state s 1 ( s 2 ) and refers to the same FMFeature f in the role feature . Finally assume that S refers to S 1 and S 2 in the role include .

## Then the following conditions shall hold:

1. If the values of the attributes state of s 1 and s 2 are both undecided , then the value of the attribute state of s may be selected , deselected or undecided .

glyph[floorright] ()

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000050_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

2. If the value of the attribute state of s 1 is undecided and the value of the attribute state of s 2 is selected or deselected , then the value of the attribute state of s shall be the same as the attribute state in s 2 , or undecided .
3. If the value of the attribute state of s 2 is undecided and the value of the attribute state of s 1 is selected or deselected , then the value of the attribute state of s shall be the same as the attribute state in s 1 , or undecided .
4. If the values of the attributes state of s 1 and s 2 are both either selected or deselected , then the value of the attribute state of s shall be the same as in attribute s 1 , or undecided .
5. Any other constellation is considered an error.

glyph[floorright] ()

This behavior is summarized in Table 5.7.

Table 5.7: Summary: FMFeatureSelectionSet S includes S 1 and S 2 .

|         | s (state in S )   | s 1 (state in S 1 )   | s 2 (state in S 2 )   |
|---------|-------------------|-----------------------|-----------------------|
| valid   | selected          | selected              | selected              |
| invalid | selected          | selected              | deselected            |
| valid   | selected          | selected              | undecided             |
| invalid | selected          | deselected            | selected              |
| invalid | selected          | deselected            | deselected            |
| invalid | selected          | deselected            | undecided             |
| valid   | selected          | undecided             | selected              |
| invalid | selected          | undecided             | deselected            |
| valid   | selected          | undecided             | undecided             |
| invalid | deselected        | selected              | selected              |
| invalid | deselected        | selected              | deselected            |
| invalid | deselected        | selected              | undecided             |
| invalid | deselected        | deselected            | selected              |
| valid   | deselected        | deselected            | deselected            |
| valid   | deselected        | deselected            | undecided             |
| invalid | deselected        | undecided             | selected              |
| valid   | deselected        | undecided             | deselected            |
| valid   | deselected        | undecided             | undecided             |
| valid   | undecided         | selected              | selected              |
| invalid | undecided         | selected              | deselected            |
| valid   | undecided         | selected              | undecided             |
| invalid | undecided         | deselected            | selected              |
| valid   | undecided         | deselected            | deselected            |
| valid   | undecided         | deselected            | undecided             |
| valid   | undecided         | undecided             | selected              |
| valid   | undecided         | undecided             | deselected            |
| valid   | undecided         | undecided             | undecided             |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000051_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 5.5 Valid Feature Selection

[TPS\_FMDT\_00030] Definition of Valid Feature Selection glyph[ceilingleft] Let S be a FMFeatureSelectionSet and F be the feature set of S . S is a valid feature selection if all the following constraints are obeyed:

- [TPS\_FMDT\_00046] (Semantics of FMFeatureDecomposition )
- [TPS\_FMDT\_00045] (Semantics of FMFeatureRestriction )
- [TPS\_FMDT\_00044] (Semantics of FMFeatureRelation )

glyph[floorright] (RS\_FMDT\_00003, RS\_FMDT\_00005, RS\_FMDT\_00008)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000052_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 6 Feature Map

In AUTOSAR variant handling, variation points are controlled by system constants. Each variation point contains a boolean expression 1 which determines whether this variation point is 'on' or 'off'. The AUTOSAR formula language allows references to SwSystemconst s as operands (see [TPS\_GST\_00001]). This is the same type of expressions that are used to model restrictions for FMFeature s, except that those are based on references to other FMFeature s in place of references to SwSystemconst s.

So, in order to associate features with variation points, we need a data structure that assigns values to SwSystemconst s based on which features are selected. This is implemented by the class FMFeatureMap .

## 6.1 Example

In example 1.1, we introduced an optional feature 'Four Doors' which adds two more doors to the car model. Example 6.1 shows a small clipping of the XML representation for a car model which contains two SwComponentPrototype s named LeftDoorController and RightDoorController that are subject to variation.

```
<SW-COMPONENT-PROTOTYPE> <SHORT-NAME> LeftDoorController </SHORT-NAME> <TYPE-TREF DEST= "APPLICATION-SW-COMPONENT-TYPE" > DoorController </TYPE-TREF> <VARIATION-POINT> <SHORT-LABEL> Left </SHORT-LABEL> <SW-SYSCOND BINDING-TIME= "SYSTEM-DESIGN-TIME" > <SYSC-REF DEST= "SW-SYSTEMCONST" > HAS_LEFT_DOOR_CNTLR </SYSC-REF> == 1 </SW-SYSCOND> </VARIATION-POINT> </SW-COMPONENT-PROTOTYPE> <SW-COMPONENT-PROTOTYPE> <SHORT-NAME> RightDoorController </SHORT-NAME> <TYPE-TREF DEST= "APPLICATION-SW-COMPONENT-TYPE" > DoorController </TYPE-TREF> <VARIATION-POINT> <SHORT-LABEL> Right </SHORT-LABEL> <SW-SYSCOND BINDING-TIME= "SYSTEM-DESIGN-TIME" > <SYSC-REF DEST= "SW-SYSTEMCONST" > HAS_RIGHT_DOOR_CNTLR </SYSC-REF> == 1 </SW-SYSCOND> </VARIATION-POINT> </SW-COMPONENT-PROTOTYPE>
```

Listing 6.1: Sample variation points LeftDoorController and RightDoorController

1 We are simplifying here a bit; this is strictly true only for non-PostBuild variation points. PostBuild variation points do not use expressions, but compare the value of a system constant to a particular PostBuildVariantCondition .

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000053_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

The conditions for the variation points are in lines 9 and 21. In these conditions, we refer to system constants HAS\_LEFT\_DOOR\_CNTLR and HAS\_RIGHT\_DOOR\_CNTLR and check whether they have the value 1 .

Assume we have a FMFeatureSelectionSet which contains a FMFeatureSelection that refers to the feature named 'Four Doors' and has the state selected (see Section 5.2.2). Then we need to make sure that the value 1 gets assigned to both the system constants HAS\_LEFT\_DOOR\_CNTLR and HAS\_RIGHT\_DOOR\_CNTLR . In a pseudo programming language notion, this would look as follows:

```
if has_feature('Four Doors') == 1 then set_sysc('HAS_LEFT_DOOR_CNTLR', 1) set_sysc('HAS_RIGHT_DOOR_CNTLR', 1) end
```

This shows that a feature can affect more than one system constant.

To extend our example further, lets assume that there is a constraint that prevents the controllers in this example to be used in non-european countries. (This could also be added as a restriction to the feature model, but such technical constraints are sometimes handled as part of the mapping.) Instead, an alternate controller is used in these countries. We need to extend the above pseudo code accordingly:

```
if has_feature('Four Doors') == 1 && has_feature('EuropeanCountry') == 1 then set_sysc('HAS_LEFT_DOOR_CNTLR', 0) set_sysc('HAS_RIGHT_DOOR_CNTLR', 0) end if has_feature('Four Doors') == 1 && has_feature('EuropeanCountry') == 0 then set_sysc('HAS_ALTERNATE_LEFT_DOOR_CNTLR', 1) set_sysc('HAS_ALTERNATE_RIGHT_DOOR_CNTLR', 1) end
```

Now, we have two sets of assignments to system constants as well as complex conditions.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000054_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 6.2 Overview

Figure 6.1: Class FMFeatureMap

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000055_699348ba7da4eccffeb2acb8712eded924358dbff25169ea249ae360bb404c6a.png)

A FMFeatureMap aggregates a number of FMFeatureMapElement s:

- In the simplest case, a FMFeatureMapElement chooses a value for a system constant if a certain feature is selected or deselected.
- In the general case, a FMFeatureMapElement chooses values for a set of system constants and postbuild variant criteria if a certain combination of features is selected.

We use the term 'chooses' instead of 'assigns' in the previous paragraph because an assignment would imply that a system constant behaves like a variable in a typical programming language that can be declared, perhaps initialized and later assigned a value.

This is not the case here. First, AUTOSAR does not have a concept akin to 'assign a value later'. System constants can only be declared and initialized, but not changed afterwords. Second, feature models are optional, so all systems constants need to be declared and initialized in the non-optional part of the AUTOSAR model, which does not (and cannot) know about feature models.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000056_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 6.3 Class FMFeatureMap

A FMFeatureMap aggregates a number of FMFeatureMapElement s in the role mapping .

Table 6.1: FMFeatureMap

| Class     | FMFeatureMap                                                                                                                                                                                                                                                                                                               | FMFeatureMap                                                                                                                                                                                                                                                                                                               | FMFeatureMap                                                                                                                                                                                                                                                                                                               | FMFeatureMap                                                                                                                                                                                                                                                                                                               |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                                                                                                                 | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                                                                                                                 | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                                                                                                                 | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                                                                                                                                                 |
| Note      | A FMFeatureMap associates FMFeatures with variation points in the AUTOSAR model. To do this, it defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. Tags: atp.recommendedPackage=FMFeatureMaps | A FMFeatureMap associates FMFeatures with variation points in the AUTOSAR model. To do this, it defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. Tags: atp.recommendedPackage=FMFeatureMaps | A FMFeatureMap associates FMFeatures with variation points in the AUTOSAR model. To do this, it defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. Tags: atp.recommendedPackage=FMFeatureMaps | A FMFeatureMap associates FMFeatures with variation points in the AUTOSAR model. To do this, it defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. Tags: atp.recommendedPackage=FMFeatureMaps |
| Base      | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                  | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                  | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                  | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                  |
| Attribute | Datatype                                                                                                                                                                                                                                                                                                                   | Mul.                                                                                                                                                                                                                                                                                                                       | Kind                                                                                                                                                                                                                                                                                                                       | Note                                                                                                                                                                                                                                                                                                                       |
| mapping   | FMFeatureMap Element                                                                                                                                                                                                                                                                                                       | *                                                                                                                                                                                                                                                                                                                          | aggr                                                                                                                                                                                                                                                                                                                       | Set of mappings defined by this FMFeatureMap.                                                                                                                                                                                                                                                                              |

## 6.4 Class FMFeatureMapElement

Table 6.2: FMFeatureMapElement

| Class                                | FMFeatureMapElement                                                                                                                                                             | FMFeatureMapElement                                                                                                                                                             | FMFeatureMapElement                                                                                                                                                             | FMFeatureMapElement                                                                                                                                                             |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                      | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                      |
| Note                                 | Defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. | Defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. | Defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. | Defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered. |
| Base                                 | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                        | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                        |
| Attribute                            | Datatype                                                                                                                                                                        | Mul.                                                                                                                                                                            | Kind                                                                                                                                                                            | Note                                                                                                                                                                            |
| assertion                            | FMFeatureMap Assertion                                                                                                                                                          | *                                                                                                                                                                               | aggr                                                                                                                                                                            | Defines a boolean expression based on features and system constants which needs to evaluate to true for this mapping to become active.                                          |
| condition                            | FMFeatureMap Condition                                                                                                                                                          | *                                                                                                                                                                               | aggr                                                                                                                                                                            | Defines a condition which needs to be fulfilled for this mapping to become active.                                                                                              |
| postBuildV ariantCriter ionValueS et | PostBuildVarian tCriterionValueS et                                                                                                                                             | *                                                                                                                                                                               | ref                                                                                                                                                                             | Selects a set of values for postbuild variant criterions.                                                                                                                       |
| swSystem constantVa lueSet           | SwSystemconst antValueSet                                                                                                                                                       | *                                                                                                                                                                               | ref                                                                                                                                                                             | Selects a set of values for system constants.                                                                                                                                   |

Each FMFeatureMapElement contains two kinds of assertions:

- A number of FMFeatureMapCondition s in the role condition .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000057_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

A FMFeatureMapCondition aggregates a boolean expression of class FMFormulaByFeaturesAndAttributes in the role fmCond (see Section 7.2.1). This is the same kind of expression that is used by FMFeature to implement FMFeatureRestriction s. In fact, it serves a very similar purpose: the FMFeatureMapElement is only active if at least one of its FMFeatureMapCondition s evaluates to true .

- A number of FMFeatureMapAssertion s in the role assertion .

An FMFeatureMapAssertion aggregates a boolean expression FMConditionByFeaturesAndSwSystemconsts in the role fmSyscond (see Section 7.2.4). The FMFeatureMapElement is only active if all its FMFeatureMapAssertion s (more precisely, the formulas aggregated in the role fmSyscond ) evaluate to true .

Both FMFeatureMapCondition and FMFeatureMapAssertion are Identifiable s, which means that each of them has a shortName attribute that can be used to identify individual conditions and assertions, as well as desc and introduction for documentation purposes.

There are also two elements that choose values for system constants resp. values for postbuild variant criteria:

- A number of SwSystemconstantValueSet that are referenced in the role swSystemconstantValueSet .
- A number of PostBuildVariantCriterionValueSet s that are referenced in the role postBuildVariantCriterionValueSet .

The rationale for using choosing values for more than one system constant or postbuild variant criterion per feature is that features are a more high-level concept than variation points. For example, a feature that switches between two different software components (such as a 'basic' and a 'comfort' variant) actually triggers several variation points: not just the software components change, but also their ports and their connectors. Unless all variation points depend on the same system constant, this means that we need to choose values for several system constants.

## 6.5 Relationship with PredefinedVariant

The classes SwSystemconstantValueSet and PostBuildVariantCriterionValueSet are originally part of the PredefinedVariant structure from variant handling ([2]). A PredefinedVariant represents a particular variant as a given combination of settings of variant selectors represented by SwSystemconstValue respectively PostBuildVariantCriterionValue ([TPS\_GST\_00280]).

A PredefinedVariant can be seen as a list of SwSystemconstantValueSet s and PostBuildVariantCriterionValueSet s. This is very similar to a mapping that has no condition s and no assertion s.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000058_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Indeed, we could have used a reference to a PredefinedVariant instead of references to SwSystemconstantValueSet s and PostBuildVariantCriterionValueSet s. However, PredefinedVariant s usually have a much coarser granularity than what is needed in a FMFeatureMapElement . So, instead of requiring to adapt the granularity of PredefinedVariant s, we refer to individual SwSystemconstantValueSet s and PostBuildVariantCriterionValueSet s. Usually, these will be a subset of the same PredefinedVariant .

A typical way to construct a FMFeatureMapElement is to look at the corresponding PredefinedVariant and then select those SwSystemconstantValueSet s and PostBuildVariantCriterionValueSet s that are relevant for the given mapping.

## 6.6 So, how does it work?

[TPS\_FMDT\_00037] Semantics of FMFeatureMapElement glyph[ceilingleft] Let M be a FMFeatureMapElement . If the following expressions evaluate to true

1. At least one of the FMFeatureMapCondition elements that are referenced from M in the role condition
2. All FMFeatureMapAssertion s that are referenced from M in the role assertion

then a processor shall use the SwSystemconstantValueSet s which are referenced from M in the role swSystemconstantValueSet as well as the PostBuildVariantCriterionValueSet s which are referenced from M in the role postBuildVariantCriterionValueSet to choose values for the associated SwSystemconst s respectively PostBuildVariantCriterion s. glyph[floorright] (RS\_FMDT\_00010)

Table 6.3: FMFeatureMapCondition

| Class     | FMFeatureMapCondition                                                                                                                                                                         | FMFeatureMapCondition                                                                                                                                                                         | FMFeatureMapCondition                                                                                                                                                                         | FMFeatureMapCondition                                                                                                                                                                         |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                    | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                    | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                    | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                    |
| Note      | Defines a condition which needs to be fulfilled for this mapping to become active. The condition is implemented as formula that is based on features and attributes and is defined by fmCond. | Defines a condition which needs to be fulfilled for this mapping to become active. The condition is implemented as formula that is based on features and attributes and is defined by fmCond. | Defines a condition which needs to be fulfilled for this mapping to become active. The condition is implemented as formula that is based on features and attributes and is defined by fmCond. | Defines a condition which needs to be fulfilled for this mapping to become active. The condition is implemented as formula that is based on features and attributes and is defined by fmCond. |
| Base      | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                      | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                      | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                      | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                      |
| Attribute | Datatype                                                                                                                                                                                      | Mul.                                                                                                                                                                                          | Kind                                                                                                                                                                                          | Note                                                                                                                                                                                          |
| fmCond    | FMConditionBy FeaturesAndAttr ibutes                                                                                                                                                          | 1                                                                                                                                                                                             | aggr                                                                                                                                                                                          | The formula that implements the condition.                                                                                                                                                    |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000059_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

| Class     | FMFeatureMapAssertion                                                                                                                                                                                | FMFeatureMapAssertion                                                                                                                                                                                | FMFeatureMapAssertion                                                                                                                                                                                | FMFeatureMapAssertion                                                                                                                                                                                |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                           | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                           | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                           | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                                                           |
| Note      | Defines a boolean expression which must evaluate to true for this mapping to become active. The expression is a formula that is based on features and system constants, and is defined by fmSyscond. | Defines a boolean expression which must evaluate to true for this mapping to become active. The expression is a formula that is based on features and system constants, and is defined by fmSyscond. | Defines a boolean expression which must evaluate to true for this mapping to become active. The expression is a formula that is based on features and system constants, and is defined by fmSyscond. | Defines a boolean expression which must evaluate to true for this mapping to become active. The expression is a formula that is based on features and system constants, and is defined by fmSyscond. |
| Base      | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                             | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                             | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                             | ARObject,Identifiable,MultilanguageReferrable,Referrable                                                                                                                                             |
| Attribute | Datatype                                                                                                                                                                                             | Mul.                                                                                                                                                                                                 | Kind                                                                                                                                                                                                 | Note                                                                                                                                                                                                 |
| fmSyscond | FMConditionBy FeaturesAndSw Systemconsts                                                                                                                                                             | 1                                                                                                                                                                                                    | aggr                                                                                                                                                                                                 | The formula that implements the assertion.                                                                                                                                                           |

Table 6.4: FMFeatureMapAssertion

Table 6.5: SwSystemconstantValueSet

| Class                   | SwSystemconstantValueSet                                                                                                                  | SwSystemconstantValueSet                                                                                                                  | SwSystemconstantValueSet                                                                                                                  | SwSystemconstantValueSet                                                                                                                  |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Package                 | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                   | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                   | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                   | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                   |
| Note                    | This meta-class represents the ability to specify a set of system constant values. Tags: atp.recommendedPackage=SwSystemconstantValueSets | This meta-class represents the ability to specify a set of system constant values. Tags: atp.recommendedPackage=SwSystemconstantValueSets | This meta-class represents the ability to specify a set of system constant values. Tags: atp.recommendedPackage=SwSystemconstantValueSets | This meta-class represents the ability to specify a set of system constant values. Tags: atp.recommendedPackage=SwSystemconstantValueSets |
| Base                    | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                 | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                 | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                 | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                 |
| Attribute               | Datatype                                                                                                                                  | Mul.                                                                                                                                      | Kind                                                                                                                                      | Note                                                                                                                                      |
| swSystem constantVa lue | SwSystemconst Value                                                                                                                       | *                                                                                                                                         | aggr                                                                                                                                      | This is one particular value of a system constant.                                                                                        |

Table 6.6: PostBuildVariantCriterionValueSet

| Class                            | PostBuildVariantCriterionValueSet                                                                                                                            | PostBuildVariantCriterionValueSet                                                                                                                            | PostBuildVariantCriterionValueSet                                                                                                                            | PostBuildVariantCriterionValueSet                                                                                                                            |
|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                          | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                      |
| Note                             | This meta-class represents the ability to denote one set of postBuildVariantCriterionValues. Tags: atp.recommendedPackage=PostBuildVariantCriterionValueSets | This meta-class represents the ability to denote one set of postBuildVariantCriterionValues. Tags: atp.recommendedPackage=PostBuildVariantCriterionValueSets | This meta-class represents the ability to denote one set of postBuildVariantCriterionValues. Tags: atp.recommendedPackage=PostBuildVariantCriterionValueSets | This meta-class represents the ability to denote one set of postBuildVariantCriterionValues. Tags: atp.recommendedPackage=PostBuildVariantCriterionValueSets |
| Base                             | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                    | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                    | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                    | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                    |
| Attribute                        | Datatype                                                                                                                                                     | Mul.                                                                                                                                                         | Kind                                                                                                                                                         | Note                                                                                                                                                         |
| postBuildV ariantCriter ionValue | PostBuildVarian tCriterionValue                                                                                                                              | *                                                                                                                                                            | aggr                                                                                                                                                         | This is is one particular postbuild variant criterion/value pair being part of the PostBuildVariantSet.                                                      |

## 6.7 Which variation points are affected by a particular FMFeature ?

Because a FMFeatureMap does not directly refer to VariationPoint elements, it is not straightforward to see which variation points are affected by a particular feature.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000060_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

First, we need to look at SwSystemconstantValueSet and PostBuildVariantCriterionValueSet to see which SwSystemconst and PostBuildVariantCriterion elements are actually affected by these. Figures 6.2 and 6.3 illustrate this.

Figure 6.2: SwSystemconstantValueSet and SwSystemconstValue

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000061_9e1bb160dd0a46dd1604c279fc4a7c00837dd38c645cc058688411938f767e48.png)

Figure 6.3: PostBuildVariantCriterionValueSet and PostBuildVariantCriterionValue

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000062_22f1a2dbe7bf13ba34b6c04c41c2b1521c047623a106a9ff659c3224f5805160.png)

Next, we need to look at all variation points to see where those SwSystemconst and PostBuildVariantCriterion are referenced. Figure 6.4 shows the structure of a variation point. While the PostBuildVariantCriterion is directly visible in Figure 6.4, a SwSystemconst would be referenced from a ConditionByFormula .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000063_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Figure 6.4: Variation Point

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000064_89b039416774d990f9939da0f8282188c0e87a53b251ae928c8fd16dd98f1513.png)

The algorithm to find out which variation points are affected by a single FMFeatureMapElement is outlined in [TPS\_FMDT\_00025].

[TPS\_FMDT\_00025] Set of affected variation points for a FMFeatureMapElement glyph[ceilingleft]

1. Let e be a FMFeatureMapElement .
2. Let S = { s 1 , s 2 , . . . , s n } the set of SwSystemconstantValueSet elements aggregated by e in the role swSystemconstantValueSet .
3. Each SwSystemconstantValueSet s i aggregates a number of SwSystemconstValue elements in the role swSystemconstValue , which in turn refer to a single SwSystemconst element in the role swSystemconst . Let SC i be the set of these SwSystemconst elements for each s i .
4. Each SwSystemconst in SC i is used in the condition of one or more VariationPoint s. More precisely, the SwSystemconst s are referenced from the ConditionByFormula elements 2 that are aggregated by the VariationPoint in the role swSyscond . Let V i be the set of these variation points for all elements in SC i .
5. Let P = { p 1 , p 2 , . . . , p m } be the set of PostBuildVariantCriterionValueSet elements aggregated by e in the role postBuildVariantCriterionValueSet .

2 ConditionByFormula elements are expressions which use SwSystemconst elements as variables.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000065_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

6. Each PostBuildVariantCriterionValueSet p j aggregates a number of PostBuildVariantCriterionValue elements in the role postBuildVariantCriterionValue , which in turn refer to a PostBuildVariantCriterion in the role variantCriterion . Let PC j be the set of PostBuildVariantCriterion elements.
7. Each PostBuildVariantCriterion element is used in a variation point. More precisely, a VariationPoint aggregates a PostBuildVariantCondition which in turn references a PostBuildVariantCriterion . Let V ′ j be the set of these variation points for all elements in PC j .

The affected variation points for the FMFeatureMapElement e is now defined as follows:

<!-- formula-not-decoded -->

## glyph[floorright] (RS\_FMDT\_00010)

With [TPS\_FMDT\_00025] in place, we can now collect the affected variation points for a FMFeature .

[TPS\_FMDT\_00038] Definition of Affected Variation Points for a FMFeature glyph[ceilingleft]

1. Let f be a FMFeature .
2. Let C be the set of FMFeatureMapElement elements that aggregate a FMFeatureMapCondition in the role fmCond whose aggregated FMFormulaByFeaturesAndAttributes element refers to f .
3. Let A be the set of FMFeatureMapElement elements that aggregate a FMFeatureMapAssertion in the role fmSyscond whose aggregated FMConditionByFeaturesAndSwSystemconsts element refers to f .

affected variation points ( f ) = affected variation points ( C ) ∪ affected variation points ( A )

glyph[floorright] (RS\_FMDT\_00010)

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000066_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 7 Common Concepts

## 7.1 Special Data in Context of Feature Models

Usually, a feature model is maintained in an external system, and the AUTOSAR representation of a feature model is an export of that model. In order to maintain the relationship with the external model (or with other systems that might interact with the feature model), it is usually necessary to add application specific data, for example a custom identifier, to the feature model.

[TPS\_FMDT\_00033] Special data for feature models glyph[ceilingleft] Several of the major classes in the feature model concept are based on the abstract class ARElement :

- FMFeatureModel
- FMFeature
- FMFeatureSelectionSet
- FMFeatureMap

The following classes are based on the abstract class Identifiable :

- FMFeatureRestriction
- FMFeatureRelation
- FMAttributeDef
- FMFeatureMapCondition
- FMFeatureMapAssertion

These classes aggregate AdminData in the role adminData , which aggregates a Sdg (special data group) in the role sdg . Sdg is a container that is designed to hold proprietary, application specific data that may be used by the application that exports the feature model into the AUTOSAR model to add its own data. glyph[floorright] (RS\_FMDT\_00001, RS\_FMDT\_00012, RS\_FMDT\_00013)

Obviously, this also means that the data that is contained in the Sdg is not suited for exchange between arbitrary parties, but only between those who know how to interpret it.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000067_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## 7.2 Formulas that use Features

Figure 7.1: Formulas used in Feature Modeling

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000068_23b0cb06ce8b6fe24324477f03d9bff5232b9cd84472e5cfc4fc269a8d08b73e.png)

## 7.2.1 FMFormulaByFeaturesAndAttributes

Table 7.1: FMFormulaByFeaturesAndAttributes

| Class     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndAttributes (abstract)                                                                    | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndAttributes (abstract)                                                                    | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndAttributes (abstract)                                                                    | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndAttributes (abstract)                                                                    |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                       | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                       | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                       | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                       |
| Note      | An expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. | An expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. | An expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. | An expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. |
| Base      | ARObject,FormulaExpression                                                                                                                                       | ARObject,FormulaExpression                                                                                                                                       | ARObject,FormulaExpression                                                                                                                                       | ARObject,FormulaExpression                                                                                                                                       |
| Attribute | Datatype                                                                                                                                                         | Mul.                                                                                                                                                             | Kind                                                                                                                                                             | Note                                                                                                                                                             |
| attribute | FMAttributeDef                                                                                                                                                   | 1                                                                                                                                                                | ref                                                                                                                                                              | An expression of type FMFormulaByFeaturesAndAttributes may refer to attributes of FMFeatures.                                                                    |
| feature   | FMFeature                                                                                                                                                        | 1                                                                                                                                                                | ref                                                                                                                                                              | An expression of type FMFormulaByFeaturesAndAttributes may refer to FMFeatures.                                                                                  |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000069_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

The class FMFormulaByFeaturesAndAttributes defines expressions that employ the same structure as the standard AUTOSAR formula language (see [2]), but use features and feature attributes instead of system constants.

This is expressed by the abstract class FMFormulaByFeaturesAndAttributes , which is based on FormulaExpression but restricts formulas so that they can only refer to FMFeature s and FMAttributeDef s, but not to SwSystemconst s.

[constr\_5011] FMFormulaByFeaturesAndAttributes can refer to FMFeature s and FMAttributeDef s, but not to system constants glyph[ceilingleft] A formula of class FMFormulaByFeaturesAndAttributes is an expression that can use FMFeature s and FMAttributeDef s, but is not allowed to use SwSystemconst s. glyph[floorright] ()

System constants are not allowed in this class of formulas because system constants are considered part of the implementation, whereas features (and feature attributes) abstract from the implementation.

## 7.2.2 FMConditionByFeaturesAndAttributes

Table 7.2: FMConditionByFeaturesAndAttributes

| Class     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndAttributes                                                                                    | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndAttributes                                                                                    | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndAttributes                                                                                    | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndAttributes                                                                                    |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                                              |
| Note      | A boolean expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. | A boolean expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. | A boolean expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. | A boolean expression that has the syntax of the AUTOSAR formula language but uses only references to features or feature attributes (not system constants) as operands. |
| Base      | ARObject,FMFormulaByFeaturesAndAttributes,FormulaExpression                                                                                                             | ARObject,FMFormulaByFeaturesAndAttributes,FormulaExpression                                                                                                             | ARObject,FMFormulaByFeaturesAndAttributes,FormulaExpression                                                                                                             | ARObject,FMFormulaByFeaturesAndAttributes,FormulaExpression                                                                                                             |
| Attribute | Datatype                                                                                                                                                                | Mul.                                                                                                                                                                    | Kind                                                                                                                                                                    | Note                                                                                                                                                                    |
| -         | -                                                                                                                                                                       | -                                                                                                                                                                       | -                                                                                                                                                                       | -                                                                                                                                                                       |

[TPS\_FMDT\_00049] The result of FMConditionByFeaturesAndAttributes is interpreted as a boolean value. glyph[ceilingleft] The result of a formula of class FMConditionByFeaturesAndAttributes shall be interpreted as a boolean value where 0 shall be interpreted as false and any value different from 0 shall be interpreted as true . This is the same approach as used by ConditionByFormula . glyph[floorright] (RS\_FMDT\_00008, RS\_FMDT\_00010)

An element of class FMConditionByFeaturesAndAttributes is aggregated by class FMFeatureRestriction in the role restriction and by class FMFeatureMapCondition in the role fmCond .

## 7.2.3 FMFormulaByFeaturesAndSwSystemconsts

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000070_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table 7.3: FMFormulaByFeaturesAndSwSystemconsts

| Class     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndSwSystemconsts (abstract)                                     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndSwSystemconsts (abstract)                                     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndSwSystemconsts (abstract)                                     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMFormulaByFeaturesAndSwSystemconsts (abstract)                                     |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                            | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                            | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                            | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                            |
| Note      | An expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. | An expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. | An expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. | An expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. |
| Base      | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                              | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                              | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                              | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                              |
| Attribute | Datatype                                                                                                                              | Mul.                                                                                                                                  | Kind                                                                                                                                  | Note                                                                                                                                  |
| feature   | FMFeature                                                                                                                             | 1                                                                                                                                     | ref                                                                                                                                   | An expression of type FMFormulaByFeaturesAndSwSystemconsts may refer to FMFeatures.                                                   |

The class FMFormulaByFeaturesAndSwSystemconsts uses the standard AUTOSAR formula language but extends it with features. That is, unlike SwSystemconstDependentFormula , which only allows references to SwSystemconst s, FMFormulaByFeaturesAndSwSystemconsts allows references to SwSystemconst s and FMFeature s.

[TPS\_FMDT\_00048] FMFormulaByFeaturesAndSwSystemconsts can refer to features and system constants glyph[ceilingleft] A formula of class FMFormulaByFeaturesAndSwSystemconsts is an expression that can use both FMFeature s and SwSystemconst s. glyph[floorright] (RS\_FMDT\_00008, RS\_FMDT\_00010)

## 7.2.4 FMConditionByFeaturesAndSwSystemconsts

Table 7.4: FMConditionByFeaturesAndSwSystemconsts

| Class     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndSwSystemconsts                                                     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndSwSystemconsts                                                     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndSwSystemconsts                                                     | glyph[lessmuch] atpMixedString glyph[greatermuch] FMConditionByFeaturesAndSwSystemconsts                                                     |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                   | M2::AUTOSARTemplates::FeatureModelTemplate                                                                                                   |
| Note      | A boolean expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. | A boolean expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. | A boolean expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. | A boolean expression that has the syntax of the AUTOSAR formula language and may use references to features or system constants as operands. |
| Base      | ARObject,FMFormulaByFeaturesAndSwSystemconsts,FormulaExpression,Sw SystemconstDependentFormula                                               | ARObject,FMFormulaByFeaturesAndSwSystemconsts,FormulaExpression,Sw SystemconstDependentFormula                                               | ARObject,FMFormulaByFeaturesAndSwSystemconsts,FormulaExpression,Sw SystemconstDependentFormula                                               | ARObject,FMFormulaByFeaturesAndSwSystemconsts,FormulaExpression,Sw SystemconstDependentFormula                                               |
| Attribute | Datatype                                                                                                                                     | Mul.                                                                                                                                         | Kind                                                                                                                                         | Note                                                                                                                                         |
| -         | -                                                                                                                                            | -                                                                                                                                            | -                                                                                                                                            | -                                                                                                                                            |

[TPS\_FMDT\_00050] The result of FMConditionByFeaturesAndSwSystemconsts is interpreted as a boolean value. glyph[ceilingleft] The result of a formula of class FMConditionByFeaturesAndSwSystemconsts shall be interpreted as a boolean value where 0 shall be interpreted as false and any value different from 0 shall be interpreted as true . This is the same approach as used by ConditionByFormula . glyph[floorright] (RS\_FMDT\_00008, RS\_FMDT\_00010)

An element of class FMConditionByFeaturesAndSwSystemconsts is aggregated by FMFeatureMapAssertion in the role fmSyscond to define assertions for feature mappings.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000071_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## 7.2.5 Evaluating Expressions that use Features and Attributes

An expression that uses features or feature attributes can only be evaluated in the context of a FMFeatureSelectionSet . The reason is that in order to evaluate the expression, we need to substitute values for the references to features ( 1 if selected and 0 otherwise) and for the references to feature attributes (the default value or the one defined in the FMFeatureSelection ). This information is only available as part of a FMFeatureSelectionSet .

First, we need to extend the definition of the feature set of a FMFeatureSelectionSet to add all features in the include and FMFeatureSelectionSet s:

[TPS\_FMDT\_00059] Definition of recursive feature set of a FMFeatureSelectionSet glyph[ceilingleft] Let S be a FMFeatureSelectionSet that refers to FMFeatureSelectionSet s { S 1 , S 2 , . . . , S n } in the role include .

Then the recursive feature set of S is defined as

<!-- formula-not-decoded -->

## glyph[floorright] (RS\_FMDT\_00003)

Next, we define the state of a FMFeature in a FMFeatureSelectionSet . Again, this definition includes all include and FMFeatureSelectionSet s:

[TPS\_FMDT\_00058] Definition of state of a FMFeature in a FMFeatureSelectionSet glyph[ceilingleft] Let f be a FMFeature and S be a FMFeatureSelection where f is in the recursive feature set of S . Then the state of f in S is defined as follows:

1. If f is in the feature set of S , let s be the FMFeatureSelection that refers to f in the role feature .

Then the state of f in S is the value of the attribute state of s .

2. If f is not in the feature set of S , let { S 1 , S 2 , . . . , S n } be the FMFeatureSelectionSet s that S refers to in the role include . Because f is in the recursive feature set of S , there shall be at least one S i that defines the state of f .

Then the state of f in S is the state of f in S i .

## glyph[floorright] (RS\_FMDT\_00003)

Note that the second step in [TPS\_FMDT\_00058] retrieves a consistent result (i.e., no conflicting states such as selected and deselected ) because of constraint [con-str\_5003] and constraint [constr\_5025].

[TPS\_FMDT\_00057] Evaluating an Expression that uses Features and Attributes glyph[ceilingleft] Let S be a FMFeatureSelectionSet . To evaluate an expression that uses attributes, the following steps shall be performed.

1. Replace all reference to SwSystemconst s by their values.
2. For each reference to a FMFeature f , we distinguish between two cases.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000072_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

- (a) f is in the recursive feature set of S .
- i. If the state of f in S is selected , then the reference to f is replaced by the value 1 .
- ii. If the state of f in S is deselected , then the reference to f is replaced by the value 0 .
- iii. If the state of f in S is undecided , then this is considered an error .
- (b) f is not in the recursive feature set of S . This is considered an error .
3. For each reference to a FMAttributeDef ,
- (a) If S aggregates a FMFeatureSelection s in the role selection that aggregates an FMAttributeValue v which refers to a in the role definition , then the reference is replaced by the contents of the attribute value of v .
- (b) Otherwise, let { S 1 , S 2 , . . . , S n } be the FMFeatureSelectionSet s that S refers to in the role include . Repeat the previous step recursively for all S i elements.
- (c) Otherwise, if a has a defaultValue , then the reference is replaced by the contents of the attribute defaultValue of a .
- (d) It is considered an error if none of the above steps can find a value.

glyph[floorright] (RS\_FMDT\_00008, RS\_FMDT\_00010)

Note that when we look for the value of an attribute in [TPS\_FMDT\_00057], then do not look at the state of a FMFeatureSelection . That is, FMAttributeValue could also be taken from a FMFeatureSelection whose state is deselected . It is up to the party that creates the feature model, feature selection and feature mapping to decide if this is appropriate and eventually adapt the condition appropriately.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000073_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

## A Glossary

- Artifact This is a Work Product Definition that provides a description and definition for tangible work product types. Artifacts may be composed of other artifacts ([5]).

At a high level, an artifact is represented as a single conceptual file.

- AUTOSAR Tool This is a software tool which supports one or more tasks defined as AUTOSAR tasks in the methodology. Depending on the supported tasks, an AUTOSAR tool can act as an authoring tool, a converter tool, a processor tool or as a combination of those (see separate definitions).
- AUTOSAR Authoring Tool An AUTOSAR Tool used to create and modify AUTOSAR XML Descriptions. Example: System Description Editor.
- AUTOSAR Converter Tool An AUTOSAR Tool used to create AUTOSAR XML files by converting information from other AUTOSAR XML files. Example: ECU Flattener
- AUTOSAR Definition This is the definition of parameters which can have values. One could say that the parameter values are Instances of the definitions. But in the meta model hierarchy of AUTOSAR, definitions are also instances of the meta model and therefore considered as a description. Examples for AUTOSAR definitions are: EcucParameterDef , PostBuildVariantCriterion , SwSystemconst .
- AUTOSAR XML Description In AUTOSAR this means "filled Template". In fact an AUTOSAR XML description is the XML representation of an AUTOSAR model.

The AUTOSAR XML description can consist of several files. Each individual file represents an AUTOSAR partial model and shall validate successfully against the AUTOSAR XML schema.

- AUTOSAR Meta-Model This is an UML2.0 model that defines the language for describing AUTOSAR systems. The AUTOSAR meta-model is an UML representation of the AUTOSAR templates. UML2.0 class diagrams are used to describe the attributes and their interrelationships. Stereotypes, UML tags and OCL expressions (object constraint language) are used for defining specific semantics and constraints.
- AUTOSAR Model This is a representation of an AUTOSAR product. The AUTOSAR model represents aspects suitable to the intended use according to the AUTOSAR methodology.

Strictly speaking, this is an instance of the AUTOSAR meta-model. The information contained in the AUTOSAR model can be anything that is representable according to the AUTOSAR meta-model.

- AUTOSAR Partial Model In AUTOSAR, the possible partitioning of models is marked in the meta-model by glyph[lessmuch] atpSplitable glyph[greatermuch] . One partial model is represented in an AUTOSAR XML description by one file. The partial model does not need to fulfill all semantic constraints applicable to an AUTOSAR model.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000074_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

- AUTOSAR Processor Tool An AUTOSAR Tool used to create non-AUTOSAR files by processing information from AUTOSAR XML files. Example: RTE Generator
- AUTOSAR Template The term "Template" is used in AUTOSAR to describe the format different kinds of descriptions. The term template comes from the idea, that AUTOSAR defines a kind of form which shall be filled out in order to describe a model. The filled form is then called the description.

In fact the AUTOSAR templates are now defined as a meta model.

- AUTOSAR XML Schema This is a W3C XML schema that defines the language for exchanging AUTOSAR models. This Schema is derived from the AUTOSAR meta model. The AUTOSAR XML Schema defines the AUTOSAR data exchange format.
- Blueprint This is a model from which other models can be derived by copy and refinement. Note that in contrast to meta model resp. types, this process is not an instantiation.
- Instance Generally this is a particular exemplar of a model or of a type.
- Life Cycle Life Cycle is the course of development/evolutionary stages of a model element during its life time.
- Meta-Model This defines the building blocks of a model. In that sense, a Meta-Model represents the language for building models.
- Meta-Data This includes pertinent information about data, including information about the authorship, versioning, access-rights, timestamps etc.
- Model A Model is an simplified representation of reality. The model represents the aspects suitable for an intended purpose.
- Partial Model This is a part of a model which is intended to be persisted in one particular artifact.
- Pattern in GST : This is an approach to simplify the definition of the meta model by applying a model transformation. This transformation creates an enhanced model out of an annotated model.
- Property A property is a structural feature of an object. As an example a 'connector' has the properties 'receive port' and 'send port'

Properties are made variant by the glyph[lessmuch] atpVariation glyph[greatermuch] .

- Prototype This is the implementation of a role of a type within the definition of another type. In other words a type may contain Prototypes that in turn are typed by "Types". Each one of these prototypes becomes an instance when this type is instantiated.
- Type A type provides features that can appear in various roles of this type.

Value This is a particular value assigned to a 'Definition'.

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000075_3f4ce5ce5ea8ec23baec8d4dcc1350d3c01885de2d3a29fb3a176a3df02028cd.png)

- Variability Variability of a system is its quality to describe a set of variants. These variants are characterized by variant specific property settings and / or selections. As an example, such a system property selection manifests itself in a particular 'receive port' for a connection.

This is implemented using the glyph[lessmuch] atpVariation glyph[greatermuch] .

- Variant A system variant is a concrete realization of a system, so that all its properties have been set respectively selected. The software system has no variability anymore with respect to the binding time.

This is implemented using EvaluatedVariantSet .

- Variation Binding A variant is the result of a variation binding process that resolves the variability of the system by assigning particular values/selections to all the system's properties.

This is implemented by VariationPoint .

- Variation Binding Time The variation binding time determines the step in the methodology at which the variability given by a set of variable properties is resolved.

This is implemented by vh.LatestBindingtime at the related properties .

- Variation Definition Time The variation definition time determines the step in the methodology at which the variation points are defined.
- Variation Point A variation point indicates that a property is subject to variation. Furthermore, it is associated with a condition and a binding time which define the system context for the selection / setting of a concrete variant.

This is implemented by VariationPoint .

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000076_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## B Mentioned Class Tables

| Class     | ARElement (abstract)                                                                                                    | ARElement (abstract)                                                                                                    | ARElement (abstract)                                                                                                    | ARElement (abstract)                                                                                                    |
|-----------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ARPackage                                               | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ARPackage                                               | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ARPackage                                               | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::ARPackage                                               |
| Note      | An element that can be defined stand-alone, i.e. without being part of another element (except for packages of course). | An element that can be defined stand-alone, i.e. without being part of another element (except for packages of course). | An element that can be defined stand-alone, i.e. without being part of another element (except for packages of course). | An element that can be defined stand-alone, i.e. without being part of another element (except for packages of course). |
| Base      | ARObject,CollectableElement,Identifiable,MultilanguageReferrable,Packageable Element,Referrable                         | ARObject,CollectableElement,Identifiable,MultilanguageReferrable,Packageable Element,Referrable                         | ARObject,CollectableElement,Identifiable,MultilanguageReferrable,Packageable Element,Referrable                         | ARObject,CollectableElement,Identifiable,MultilanguageReferrable,Packageable Element,Referrable                         |
| Attribute | Datatype                                                                                                                | Mul.                                                                                                                    | Kind                                                                                                                    | Note                                                                                                                    |
| -         | -                                                                                                                       | -                                                                                                                       | -                                                                                                                       | -                                                                                                                       |

Table B.1: ARElement

| Class                  | AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                       | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                       | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                       | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::AdminData                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Note                   | AdminData represents the ability to express administrative information for an element. This administration information is to be treated as meta-data such as revision id or state of the file. There are basically four kinds of meta-data • The language and/or used languages. • Revision information covering e.g. revision number, state, release date, changes. Note that this information can be given in general as well as related to a particular company. • Document meta-data specific for a company | AdminData represents the ability to express administrative information for an element. This administration information is to be treated as meta-data such as revision id or state of the file. There are basically four kinds of meta-data • The language and/or used languages. • Revision information covering e.g. revision number, state, release date, changes. Note that this information can be given in general as well as related to a particular company. • Document meta-data specific for a company | AdminData represents the ability to express administrative information for an element. This administration information is to be treated as meta-data such as revision id or state of the file. There are basically four kinds of meta-data • The language and/or used languages. • Revision information covering e.g. revision number, state, release date, changes. Note that this information can be given in general as well as related to a particular company. • Document meta-data specific for a company | AdminData represents the ability to express administrative information for an element. This administration information is to be treated as meta-data such as revision id or state of the file. There are basically four kinds of meta-data • The language and/or used languages. • Revision information covering e.g. revision number, state, release date, changes. Note that this information can be given in general as well as related to a particular company. • Document meta-data specific for a company |
| Base                   | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| Attribute              | Datatype                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Mul.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Kind                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Note                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| docRevisio n (ordered) | DocRevision                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | *                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | aggr                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | This allows to denote information about the current revision of the object. Note that information about previous revisions can also be logged here. The entries shall be sorted descendant by date in order to reflect the history. Therefore the most recent entry representing the current version is denoted first. Tags: xml.roleElement=true; xml.roleWrapper Element=true; xml.sequenceOffset=50; xml.type Element=false; xml.typeWrapperElement=false                                                    |
| language               | LEnum                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | attr                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | This attribute specifies the master language of the document or the document fragment. The master language is the one in which the document is maintained and from which the other languages are derived from. In particular in case of inconsistencies, the information in the master language is priority. Tags: xml.sequenceOffset=20                                                                                                                                                                        |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000077_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

| Attribute      | Datatype                | Mul.   | Kind   | Note                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------------|-------------------------|--------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| sdg            | Sdg                     | *      | aggr   | This property allows to keep special data which is not represented by the standard model. It can be utilized to keep e.g. tool specific data. Tags: xml.roleElement=true; xml.roleWrapper Element=true; xml.sequenceOffset=60; xml.type Element=false; xml.typeWrapperElement=false                                                                                                                                |
| usedLangu ages | MultiLanguageP lainText | 0..1   | aggr   | This property specifies the languages which are provided in the document. Therefore it should only be specified in the top level admin data. For each language provided in the document there is one entry in MultilanguagePlainText. The content of each entry can be used for illustration of the language. The used language itself depends on the language attribute in the entry. Tags: xml.sequenceOffset=30 |

Table B.2: AdminData

| Class        | glyph[lessmuch] atpMixedString glyph[greatermuch] ConditionByFormula                                                                                                                                                                                                                                          | glyph[lessmuch] atpMixedString glyph[greatermuch] ConditionByFormula                                                                                                                                                                                                                                          | glyph[lessmuch] atpMixedString glyph[greatermuch] ConditionByFormula                                                                                                                                                                                                                                          | glyph[lessmuch] atpMixedString glyph[greatermuch] ConditionByFormula                                                                                                                                                                                                                                          |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                       | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                       | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                       | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                       |
| Note         | This class represents a condition which is computed based on system constants according to the specified expression. The expected result is considered as boolean value. The result of the expression is interpreted as a condition. • "0" represents "false"; • a value other than zero is considered "true" | This class represents a condition which is computed based on system constants according to the specified expression. The expected result is considered as boolean value. The result of the expression is interpreted as a condition. • "0" represents "false"; • a value other than zero is considered "true" | This class represents a condition which is computed based on system constants according to the specified expression. The expected result is considered as boolean value. The result of the expression is interpreted as a condition. • "0" represents "false"; • a value other than zero is considered "true" | This class represents a condition which is computed based on system constants according to the specified expression. The expected result is considered as boolean value. The result of the expression is interpreted as a condition. • "0" represents "false"; • a value other than zero is considered "true" |
| Base         | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                                                                                                                                                                                                      | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                                                                                                                                                                                                      | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                                                                                                                                                                                                      | ARObject,FormulaExpression,SwSystemconstDependentFormula                                                                                                                                                                                                                                                      |
| Attribute    | Datatype                                                                                                                                                                                                                                                                                                      | Mul.                                                                                                                                                                                                                                                                                                          | Kind                                                                                                                                                                                                                                                                                                          | Note                                                                                                                                                                                                                                                                                                          |
| bindingTim e | BindingTimeEn um                                                                                                                                                                                                                                                                                              | 1                                                                                                                                                                                                                                                                                                             | attr                                                                                                                                                                                                                                                                                                          | This attribute specifies the point in time when condition may be evaluated at earliest. At this point in time all referenced system constants shall have a value. Tags: xml.attribute=true                                                                                                                    |

Table B.3: ConditionByFormula

| Class     | glyph[lessmuch] atpMixedString glyph[greatermuch] FormulaExpression (abstract)                                                                                                                                                              | glyph[lessmuch] atpMixedString glyph[greatermuch] FormulaExpression (abstract)                                                                                                                                                              | glyph[lessmuch] atpMixedString glyph[greatermuch] FormulaExpression (abstract)                                                                                                                                                              | glyph[lessmuch] atpMixedString glyph[greatermuch] FormulaExpression (abstract)                                                                                                                                                              |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::GenericStructure::FormulaLanguage                                                                                                                                                                                     | M2::AUTOSARTemplates::GenericStructure::FormulaLanguage                                                                                                                                                                                     | M2::AUTOSARTemplates::GenericStructure::FormulaLanguage                                                                                                                                                                                     | M2::AUTOSARTemplates::GenericStructure::FormulaLanguage                                                                                                                                                                                     |
| Note      | This class represents the syntax of the formula language. The class is modeled as an abstract class in order to be specialized into particular use cases. For each use case the referable objects might be specified in the specialization. | This class represents the syntax of the formula language. The class is modeled as an abstract class in order to be specialized into particular use cases. For each use case the referable objects might be specified in the specialization. | This class represents the syntax of the formula language. The class is modeled as an abstract class in order to be specialized into particular use cases. For each use case the referable objects might be specified in the specialization. | This class represents the syntax of the formula language. The class is modeled as an abstract class in order to be specialized into particular use cases. For each use case the referable objects might be specified in the specialization. |
| Base      | ARObject                                                                                                                                                                                                                                    | ARObject                                                                                                                                                                                                                                    | ARObject                                                                                                                                                                                                                                    | ARObject                                                                                                                                                                                                                                    |
| Attribute | Datatype                                                                                                                                                                                                                                    | Mul.                                                                                                                                                                                                                                        | Kind                                                                                                                                                                                                                                        | Note                                                                                                                                                                                                                                        |
| -         | -                                                                                                                                                                                                                                           | -                                                                                                                                                                                                                                           | -                                                                                                                                                                                                                                           | -                                                                                                                                                                                                                                           |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000078_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

| Attribute   | Datatype   | Mul.   | Kind   | Note   |
|-------------|------------|--------|--------|--------|

## Table B.4: FormulaExpression

| Class         | Identifiable (abstract)                                                                                                                                                                                                                                                                    | Identifiable (abstract)                                                                                                                                                                                                                                                                    | Identifiable (abstract)                                                                                                                                                                                                                                                                    | Identifiable (abstract)                                                                                                                                                                                                                                                                                                                                                  |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package       | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                               | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                               | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                               | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                                                                                                             |
| Note          | Instances of this class can be referred to by their identifier (within the namespace borders). In addition to this, Identifiables are objects which contribute significantly to the overall structure of an AUTOSAR description. In particular, Identifiables might contain Identifiables. | Instances of this class can be referred to by their identifier (within the namespace borders). In addition to this, Identifiables are objects which contribute significantly to the overall structure of an AUTOSAR description. In particular, Identifiables might contain Identifiables. | Instances of this class can be referred to by their identifier (within the namespace borders). In addition to this, Identifiables are objects which contribute significantly to the overall structure of an AUTOSAR description. In particular, Identifiables might contain Identifiables. | Instances of this class can be referred to by their identifier (within the namespace borders). In addition to this, Identifiables are objects which contribute significantly to the overall structure of an AUTOSAR description. In particular, Identifiables might contain Identifiables.                                                                               |
| Base          | ARObject,MultilanguageReferrable,Referrable                                                                                                                                                                                                                                                | ARObject,MultilanguageReferrable,Referrable                                                                                                                                                                                                                                                | ARObject,MultilanguageReferrable,Referrable                                                                                                                                                                                                                                                | ARObject,MultilanguageReferrable,Referrable                                                                                                                                                                                                                                                                                                                              |
| Attribute     | Datatype                                                                                                                                                                                                                                                                                   | Mul.                                                                                                                                                                                                                                                                                       | Kind                                                                                                                                                                                                                                                                                       | Note                                                                                                                                                                                                                                                                                                                                                                     |
| desc          | MultiLanguage OverviewParagr aph                                                                                                                                                                                                                                                           | 0..1                                                                                                                                                                                                                                                                                       | aggr                                                                                                                                                                                                                                                                                       | This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction". |
| category      | CategoryString                                                                                                                                                                                                                                                                             | 0..1                                                                                                                                                                                                                                                                                       | attr                                                                                                                                                                                                                                                                                       | Tags: xml.sequenceOffset=-60 This element assigns a category to the parent element. The category is intended to specialize the usage and/or the content identifiable object. Such a specialization may also impose particular semantic constraints on the entire substructure (not only the identifiable itself).                                                        |
| adminData     | AdminData                                                                                                                                                                                                                                                                                  | 0..1                                                                                                                                                                                                                                                                                       | aggr                                                                                                                                                                                                                                                                                       | Tags: xml.sequenceOffset=-50 This represents the administrative data for the identifiable object. Tags: xml.sequenceOffset=-40                                                                                                                                                                                                                                           |
| annotation    | Annotation                                                                                                                                                                                                                                                                                 | *                                                                                                                                                                                                                                                                                          | aggr                                                                                                                                                                                                                                                                                       | Possibility to provide additional notes while defining a model element (e.g. the ECU Configuration Parameter Values). These are not intended as documentation but are mere design notes. Tags: xml.sequenceOffset=-25                                                                                                                                                    |
| introductio n | Documentation Block                                                                                                                                                                                                                                                                        | 0..1                                                                                                                                                                                                                                                                                       | aggr                                                                                                                                                                                                                                                                                       | This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock. Tags: xml.sequenceOffset=-30                                                                                                                                                                                                                |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000079_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

| Attribute   | Datatype   | Mul.   | Kind   | Note                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------------|------------|--------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| uuid        | String     | 0..1   | attr   | The purpose of this attribute is to provide a globally unique identifier for an instance of a meta-class. The values of this attribute should be globally unique strings prefixed by the type of identifier. For example, to include a DCE UUID as defined by The Open Group, the UUID would be preceded by "DCE:". The values of this attribute may be used to support merging of different AUTOSAR models. The form of the UUID (Universally Unique Identifier) is taken from a standard defined by the Open Group (was Open Software Foundation). This standard is widely used, including by Microsoft for COM (GUIDs) and by many companies for DCE, which is based on CORBA. The method for generating these 128-bit IDs is published in the standard and the effectiveness and uniqueness of the IDs is not in practice disputed. If the id namespace is omitted, DCE is assumed. An example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". Tags: xml.attribute=true |

Table B.5: Identifiable

| Primitive   | PositiveInteger                                                                                                                                                                                                                                                   |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package     | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Primitive Types                                                                                                                                                                                   |
| Note        | This is a positive integer which can be denoted in decimal, octal and hexadecimal. The value is between 0 and 4294967295. Tags: xml.xsd.customType=POSITIVE-INTEGER; xml.xsd.pattern=[1-9][0-9]*&#124;0x[0-9a-f]+&#124;0[0-7]*&#124;0b[0-1]+; xml.xsd.type=string |

Table B.6: PositiveInteger

| Class              | PostBuildVariantCondition                                                                                                                                                                                                                                                                                                          | PostBuildVariantCondition                                                                                                                                                                                                                                                                                                          | PostBuildVariantCondition                                                                                                                                                                                                                                                                                                          | PostBuildVariantCondition                                                                                                                                                                                                                                                                                                          |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package            | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                            | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                            | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                            | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                            |
| Note               | This class specifies the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they shall all match to bind the variation point. In other words binding can be represented by (criterion1 == value1) && (condition2 == value2) ... | This class specifies the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they shall all match to bind the variation point. In other words binding can be represented by (criterion1 == value1) && (condition2 == value2) ... | This class specifies the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they shall all match to bind the variation point. In other words binding can be represented by (criterion1 == value1) && (condition2 == value2) ... | This class specifies the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they shall all match to bind the variation point. In other words binding can be represented by (criterion1 == value1) && (condition2 == value2) ... |
| Base               | ARObject                                                                                                                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                                                                                                           | ARObject                                                                                                                                                                                                                                                                                                                           |
| Attribute          | Datatype                                                                                                                                                                                                                                                                                                                           | Mul.                                                                                                                                                                                                                                                                                                                               | Kind                                                                                                                                                                                                                                                                                                                               | Note                                                                                                                                                                                                                                                                                                                               |
| matchingC riterion | PostBuildVarian tCriterion                                                                                                                                                                                                                                                                                                         | 1                                                                                                                                                                                                                                                                                                                                  | ref                                                                                                                                                                                                                                                                                                                                | This is the criterion which needs to match the value in order to make the PostbuildVariantCondition to be true.                                                                                                                                                                                                                    |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000080_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

| Attribute   | Datatype   |   Mul. | Kind   | Note                                                                                                                                  |
|-------------|------------|--------|--------|---------------------------------------------------------------------------------------------------------------------------------------|
| value       | Integer    |      1 | attr   | This is the particular value of the post-build variant criterion. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime |

Table B.7: PostBuildVariantCondition

Table B.8: PostBuildVariantCriterion

| Class        | PostBuildVariantCriterion                                                                                               | PostBuildVariantCriterion                                                                                               | PostBuildVariantCriterion                                                                                               | PostBuildVariantCriterion                                                                                               |
|--------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Package      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                 | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                 | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                 | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                 |
| Note         | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions   | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions   | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions   | This class specifies one particular PostBuildVariantSelector. Tags: atp.recommendedPackage=PostBuildVariantCriterions   |
| Base         | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable |
| Attribute    | Datatype                                                                                                                | Mul.                                                                                                                    | Kind                                                                                                                    | Note                                                                                                                    |
| compuMet hod | CompuMethod                                                                                                             | 1                                                                                                                       | ref                                                                                                                     | The compuMethod specifies the possible values for the variant criterion serving as an enumerator.                       |

Table B.9: PostBuildVariantCriterionValue

| Class             | PostBuildVariantCriterionValue                                                                                                                                                                                                         | PostBuildVariantCriterionValue                                                                                                                                                                                                         | PostBuildVariantCriterionValue                                                                                                                                                                                                         | PostBuildVariantCriterionValue                                                                                                                                                                                                         |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package           | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                |
| Note              | This class specifies a the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they all must must match to bind the variation point. | This class specifies a the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they all must must match to bind the variation point. | This class specifies a the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they all must must match to bind the variation point. | This class specifies a the value which must be assigned to a particular variant criterion in order to bind the variation point. If multiple criterion/value pairs are specified, they all must must match to bind the variation point. |
| Base              | ARObject                                                                                                                                                                                                                               | ARObject                                                                                                                                                                                                                               | ARObject                                                                                                                                                                                                                               | ARObject                                                                                                                                                                                                                               |
| Attribute         | Datatype                                                                                                                                                                                                                               | Mul.                                                                                                                                                                                                                                   | Kind                                                                                                                                                                                                                                   | Note                                                                                                                                                                                                                                   |
| annotation        | Annotation                                                                                                                                                                                                                             | *                                                                                                                                                                                                                                      | aggr                                                                                                                                                                                                                                   | This provides the ability to add information why the value is set like it is. Tags: xml.sequenceOffset=30                                                                                                                              |
| value             | Integer                                                                                                                                                                                                                                | 1                                                                                                                                                                                                                                      | attr                                                                                                                                                                                                                                   | This is the particular value of the post-build variant criterion. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime xml.sequenceOffset=20                                                                            |
| variantCrit erion | PostBuildVarian tCriterion                                                                                                                                                                                                             | 1                                                                                                                                                                                                                                      | ref                                                                                                                                                                                                                                    | This association selects the variant criterion whose value is specified. Tags: xml.sequenceOffset=10                                                                                                                                   |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000081_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table B.10: PredefinedVariant

| Class                                | PredefinedVariant                                                                                                                                                                                                                                                                                                                                   | PredefinedVariant                                                                                                                                                                                                                                                                                                                                   | PredefinedVariant                                                                                                                                                                                                                                                                                                                                   | PredefinedVariant                                                                                                                                                                                                                                                                                                                                   |
|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                              | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                                             | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                                             | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                                             | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                                                                                                                             |
| Note                                 | This specifies one predefined variant. It is characterized by the union of all system constant values and post-build variant criterion values aggregated within all referenced system constant value sets and post build variant criterion value sets plus the value sets of the included variants. Tags: atp.recommendedPackage=PredefinedVariants | This specifies one predefined variant. It is characterized by the union of all system constant values and post-build variant criterion values aggregated within all referenced system constant value sets and post build variant criterion value sets plus the value sets of the included variants. Tags: atp.recommendedPackage=PredefinedVariants | This specifies one predefined variant. It is characterized by the union of all system constant values and post-build variant criterion values aggregated within all referenced system constant value sets and post build variant criterion value sets plus the value sets of the included variants. Tags: atp.recommendedPackage=PredefinedVariants | This specifies one predefined variant. It is characterized by the union of all system constant values and post-build variant criterion values aggregated within all referenced system constant value sets and post build variant criterion value sets plus the value sets of the included variants. Tags: atp.recommendedPackage=PredefinedVariants |
| Base                                 | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                           | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                           | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                           | ARElement,ARObject,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                           |
| Attribute                            | Datatype                                                                                                                                                                                                                                                                                                                                            | Mul.                                                                                                                                                                                                                                                                                                                                                | Kind                                                                                                                                                                                                                                                                                                                                                | Note                                                                                                                                                                                                                                                                                                                                                |
| includedVa riant                     | PredefinedVaria nt                                                                                                                                                                                                                                                                                                                                  | *                                                                                                                                                                                                                                                                                                                                                   | ref                                                                                                                                                                                                                                                                                                                                                 | The associated variants are considered part of this PredefinedVariant. This means the settings of the included variants are included in the settings of the referencing PredefinedVariant. Nevertheless the included variants might be included in several predefined variants.                                                                     |
| postBuildV ariantCriter ionValueS et | PostBuildVarian tCriterionValueS et                                                                                                                                                                                                                                                                                                                 | *                                                                                                                                                                                                                                                                                                                                                   | ref                                                                                                                                                                                                                                                                                                                                                 | This is the postBuildVariantCriterionValueSet contributing to the predefinded variant.                                                                                                                                                                                                                                                              |
| swSystem constantVa lueSet           | SwSystemconst antValueSet                                                                                                                                                                                                                                                                                                                           | *                                                                                                                                                                                                                                                                                                                                                   | ref                                                                                                                                                                                                                                                                                                                                                 | This ist the set of Systemconstant Values contributing to the predefined variant.                                                                                                                                                                                                                                                                   |

Table B.11: Referrable

| Class     | Referrable (abstract)                                                                                 | Referrable (abstract)                                                                                 | Referrable (abstract)                                                                                 | Referrable (abstract)                                                                                                                                                                                                             |
|-----------|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                      |
| Note      | Instances of this class can be referred to by their identifier (while adhering to namespace borders). | Instances of this class can be referred to by their identifier (while adhering to namespace borders). | Instances of this class can be referred to by their identifier (while adhering to namespace borders). | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                             |
| Base      | ARObject                                                                                              | ARObject                                                                                              | ARObject                                                                                              | ARObject                                                                                                                                                                                                                          |
| Attribute | Datatype                                                                                              | Mul.                                                                                                  | Kind                                                                                                  | Note                                                                                                                                                                                                                              |
| shortName | Identifier                                                                                            | 1                                                                                                     | ref                                                                                                   | This specifies an identifying shortName for the object. It needs to be unique within its context and is intended for humans but even more for technical reference. Tags: xml.enforceMinMultiplicity=true; xml.sequenceOffset=-100 |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000082_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

| Class            | Sdg                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Sdg                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Sdg                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Sdg                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::SpecialData                                                                                                                                                                                                                                                                                                                                                                                                                              | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::SpecialData                                                                                                                                                                                                                                                                                                                                                                                                                              | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::SpecialData                                                                                                                                                                                                                                                                                                                                                                                                                              | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::SpecialData                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Note             | Sdg (SpecialDataGroup) is a generic model which can be used to keep arbitrary information which is not explicitly modeled in the meta-model. Sdg can have various contents as defined by sdgContentsType. Special Data should only be used moderately since all elements should be defined in the meta-model. Thereby SDG should be considered as a temporary solution when no explicit model is available. If an sdgCaption is available, it is possible to establish a reference to the sdg structure. | Sdg (SpecialDataGroup) is a generic model which can be used to keep arbitrary information which is not explicitly modeled in the meta-model. Sdg can have various contents as defined by sdgContentsType. Special Data should only be used moderately since all elements should be defined in the meta-model. Thereby SDG should be considered as a temporary solution when no explicit model is available. If an sdgCaption is available, it is possible to establish a reference to the sdg structure. | Sdg (SpecialDataGroup) is a generic model which can be used to keep arbitrary information which is not explicitly modeled in the meta-model. Sdg can have various contents as defined by sdgContentsType. Special Data should only be used moderately since all elements should be defined in the meta-model. Thereby SDG should be considered as a temporary solution when no explicit model is available. If an sdgCaption is available, it is possible to establish a reference to the sdg structure. | Sdg (SpecialDataGroup) is a generic model which can be used to keep arbitrary information which is not explicitly modeled in the meta-model. Sdg can have various contents as defined by sdgContentsType. Special Data should only be used moderately since all elements should be defined in the meta-model. Thereby SDG should be considered as a temporary solution when no explicit model is available. If an sdgCaption is available, it is possible to establish a reference to the sdg structure. |
| Base             | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Attribute        | Datatype                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Mul.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Kind                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Note                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| gid              | NameToken                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | attr                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | This attributes specifies an identifier. Gid comes from the SGML/XML-Term "Generic Identifier" which is the element name in XML. The role of this attribute is the same as the name of an XML - element. Tags: xml.attribute=true                                                                                                                                                                                                                                                                        |
| sdgCaptio n      | SdgCaption                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | aggr                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | This aggregation allows to assign the properties of Identifiable to the sdg. By this, a shortName etc. can be assigned to the Sdg. Tags: xml.sequenceOffset=20                                                                                                                                                                                                                                                                                                                                           |
| sdgCaptio nRef   | SdgCaption                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | ref                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | This association allows to reuse an already existing caption. Tags: xml.name=SDG-CAPTION-REF; xml.sequenceOffset=25                                                                                                                                                                                                                                                                                                                                                                                      |
| sdgConten tsType | SdgContents                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | aggr                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | This is the content of the Sdg. Tags: xml.roleElement=false; xml.roleWrapper Element=false; xml.sequenceOffset=30; xml.type Element=false; xml.typeWrapperElement=false                                                                                                                                                                                                                                                                                                                                  |

Table B.12: Sdg

Table B.13: SwComponentPrototype

| Class     | SwComponentPrototype                                                             | SwComponentPrototype                                                             | SwComponentPrototype                                                             | SwComponentPrototype                                                             |
|-----------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Package   | M2::AUTOSARTemplates::SWComponentTemplate::Composition                           | M2::AUTOSARTemplates::SWComponentTemplate::Composition                           | M2::AUTOSARTemplates::SWComponentTemplate::Composition                           | M2::AUTOSARTemplates::SWComponentTemplate::Composition                           |
| Note      | Role of a software component within a composition.                               | Role of a software component within a composition.                               | Role of a software component within a composition.                               | Role of a software component within a composition.                               |
| Base      | ARObject,AtpFeature,AtpPrototype,Identifiable,MultilanguageReferrable,Referrable | ARObject,AtpFeature,AtpPrototype,Identifiable,MultilanguageReferrable,Referrable | ARObject,AtpFeature,AtpPrototype,Identifiable,MultilanguageReferrable,Referrable | ARObject,AtpFeature,AtpPrototype,Identifiable,MultilanguageReferrable,Referrable |
| Attribute | Datatype                                                                         | Mul.                                                                             | Kind                                                                             | Note                                                                             |
| type      | SwComponentT ype                                                                 | 1                                                                                | tref                                                                             | Type of the instance. Stereotypes: isOfType                                      |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000083_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

| Class           | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                | SwSystemconst                                                                                                                                                                                                                                                                                                                                                                |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package         | M2::AUTOSARTemplates::CommonStructure::SystemConstant                                                                                                                                                                                                                                                                                                                        | M2::AUTOSARTemplates::CommonStructure::SystemConstant                                                                                                                                                                                                                                                                                                                        | M2::AUTOSARTemplates::CommonStructure::SystemConstant                                                                                                                                                                                                                                                                                                                        | M2::AUTOSARTemplates::CommonStructure::SystemConstant                                                                                                                                                                                                                                                                                                                        |
| Note            | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts | This element defines a system constant which serves an input to select a particular variation point. In particular a system constant serves as an operand of the binding function (swSyscond) in a Variation point. Note that the binding process can only happen if a value was assigned to to the referenced system constants. Tags: atp.recommendedPackage=SwSystemconsts |
| Base            | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                                      | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                                      | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                                      | ARElement,ARObject,AtpDefinition,CollectableElement,Identifiable,Multilanguage Referrable,PackageableElement,Referrable                                                                                                                                                                                                                                                      |
| Attribute       | Datatype                                                                                                                                                                                                                                                                                                                                                                     | Mul.                                                                                                                                                                                                                                                                                                                                                                         | Kind                                                                                                                                                                                                                                                                                                                                                                         | Note                                                                                                                                                                                                                                                                                                                                                                         |
| swDataDef Props | SwDataDefProp s                                                                                                                                                                                                                                                                                                                                                              | 0..1                                                                                                                                                                                                                                                                                                                                                                         | aggr                                                                                                                                                                                                                                                                                                                                                                         | This denotes the data defintion properties of the system constant. In particular it is the limits and - in case the system constant is an enumeration - the compu method. Tags: xml.sequenceOffset=40                                                                                                                                                                        |

Table B.14: SwSystemconst

| Class      | glyph[lessmuch] atpMixedString glyph[greatermuch] SwSystemconstDependentFormula (abstract)   | glyph[lessmuch] atpMixedString glyph[greatermuch] SwSystemconstDependentFormula (abstract)   | glyph[lessmuch] atpMixedString glyph[greatermuch] SwSystemconstDependentFormula (abstract)   | glyph[lessmuch] atpMixedString glyph[greatermuch] SwSystemconstDependentFormula (abstract)                                     |
|------------|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Package    | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                      | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                        |
| Note       | This class represents an expression depending on system constants.                           | This class represents an expression depending on system constants.                           | This class represents an expression depending on system constants.                           | This class represents an expression depending on system constants.                                                             |
| Base       | ARObject,FormulaExpression                                                                   | ARObject,FormulaExpression                                                                   | ARObject,FormulaExpression                                                                   | ARObject,FormulaExpression                                                                                                     |
| Attribute  | Datatype                                                                                     | Mul.                                                                                         | Kind                                                                                         | Note                                                                                                                           |
| sysc       | SwSystemconst                                                                                | 1                                                                                            | ref                                                                                          | This refers to a system constant. The internal (coded) value of the system constant shall be used. Tags: xml.sequenceOffset=50 |
| syscString | SwSystemconst                                                                                | 1                                                                                            | ref                                                                                          | syscString indicates that the referenced system constant shall be evaluated as a string according to [TPS_SWCT_01431].         |

Table B.15: SwSystemconstDependentFormula

| Class      | SwSystemconstValue                                               | SwSystemconstValue                                               | SwSystemconstValue                                               | SwSystemconstValue                                                            |
|------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|-------------------------------------------------------------------------------|
| Package    | M2::AUTOSARTemplates::GenericStructure::VariantHandling          | M2::AUTOSARTemplates::GenericStructure::VariantHandling          | M2::AUTOSARTemplates::GenericStructure::VariantHandling          | M2::AUTOSARTemplates::GenericStructure::VariantHandling                       |
| Note       | This meta-class assigns a particular value to a system constant. | This meta-class assigns a particular value to a system constant. | This meta-class assigns a particular value to a system constant. | This meta-class assigns a particular value to a system constant.              |
| Base       | ARObject                                                         | ARObject                                                         | ARObject                                                         | ARObject                                                                      |
| Attribute  | Datatype                                                         | Mul.                                                             | Kind                                                             | Note                                                                          |
| annotation | Annotation                                                       | *                                                                | aggr                                                             | This provides the ability to add information why the value is set like it is. |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000084_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

| Attribute      | Datatype      |   Mul. | Kind   | Note                                                                                                                                                                                                                                                                                                                                                                |
|----------------|---------------|--------|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| swSystem const | SwSystemconst |      1 | ref    | This is the system constant to which the value applies. Tags: xml.sequenceOffset=10                                                                                                                                                                                                                                                                                 |
| value          | Numerical     |      1 | attr   | This is the particular value of a system constant. It is specified as Numerical. Further restrictions may apply by the definition of the system constant. The value attribute defines the internal value of the SwSystemconst as it is processed in the Formula Language. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime xml.sequenceOffset=20 |

Table B.16: SwSystemconstValue

| Class                       | VariationPoint                                                                                                                                                                                                                         | VariationPoint                                                                                                                                                                                                                         | VariationPoint                                                                                                                                                                                                                         | VariationPoint                                                                                                                                                                                                                         |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package                     | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                | M2::AUTOSARTemplates::GenericStructure::VariantHandling                                                                                                                                                                                |
| Note                        | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariantCriterion is fulfilled. | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariantCriterion is fulfilled. | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariantCriterion is fulfilled. | This meta-class represents the ability to express a "structural variation point". The container of the variation point is part of the selected variant if swSyscond evaluates to true and each postBuildVariantCriterion is fulfilled. |
| Base                        | ARObject                                                                                                                                                                                                                               | ARObject                                                                                                                                                                                                                               | ARObject                                                                                                                                                                                                                               | ARObject                                                                                                                                                                                                                               |
| Attribute                   | Datatype                                                                                                                                                                                                                               | Mul.                                                                                                                                                                                                                                   | Kind                                                                                                                                                                                                                                   | Note                                                                                                                                                                                                                                   |
| desc                        | MultiLanguage OverviewParagr aph                                                                                                                                                                                                       | 0..1                                                                                                                                                                                                                                   | aggr                                                                                                                                                                                                                                   | This allows to describe shortly the purpose of the variation point. Tags: xml.sequenceOffset=20                                                                                                                                        |
| blueprintC ondition         | Documentation Block                                                                                                                                                                                                                    | 0..1                                                                                                                                                                                                                                   | aggr                                                                                                                                                                                                                                   | This represents a description that documents how the variation point shall be resolved when deriving objects from the blueprint. Note that variationPoints are not allowed within a blueprintCondition. Tags: xml.sequenceOffset=28    |
| formalBlue printCondit ion  | BlueprintFormul a                                                                                                                                                                                                                      | 0..1                                                                                                                                                                                                                                   | aggr                                                                                                                                                                                                                                   | This denotes a formal blueprintCondition. This shall be not in contradiction with blueprintCondition. It is recommanded only to use one of the two. Tags: xml.sequenceOffset=29                                                        |
| postBuildV ariantCond ition | PostBuildVarian tCondition                                                                                                                                                                                                             | *                                                                                                                                                                                                                                      | aggr                                                                                                                                                                                                                                   | This is the set of post build variant conditions which all shall be fulfilled in order to (postbuild) bind the variation point. Tags: xml.sequenceOffset=40                                                                            |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000085_abb4f30c4fbc81fb5eac593d8794ce9db7fd52464e5380db103791bb97fd250f.png)

Table B.17: VariationPoint

| Attribute   | Datatype            | Mul.   | Kind   | Note                                                                                                                                                                                                                                                                                                                                            |
|-------------|---------------------|--------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| sdg         | Sdg                 | 0..1   | aggr   | An optional special data group is attached to every variation point. These data can be used by external software systems to attach application specific data. For example, a variant management system might add an identifier, an URL or a specific classifier. Tags: xml.sequenceOffset=50                                                    |
| shortLabel  | Identifier          | 0..1   | ref    | This provides a name to the particular variation point to support the RTE generator. It is necessary for supporting splitable aggregations and if binding time is later than codeGenerationTime, as well as some RTE conditions. It needs to be unique with in the enclosing Identifiables with the same ShortName. Tags: xml.sequenceOffset=10 |
| swSyscon d  | ConditionByFor mula | 0..1   | aggr   | This condition acts as Binding Function for the VariationPoint. Note that the mulitplicity is 0..1 in order to support pure postBuild variants. Tags: xml.sequenceOffset=30                                                                                                                                                                     |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000086_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## C Constraint History

## C.1 Change History for AUTOSAR R4.1.1

## C.1.1 Added Constraints R4.1.1

Table C.1: changed Constraints in 4.1.1

| Id            | Heading                                                                                                     |
|---------------|-------------------------------------------------------------------------------------------------------------|
| [constr_5001] | FMFeatureRelation shall not establish self-references                                                       |
| [constr_5002] | FMFeatureSelectionSet shall not have cycles in the include relation                                         |
| [constr_5003] | FMFeatureSelectionSet shall not overwrite the state of included features                                    |
| [constr_5005] | FMFeature shall not be referenced from more than one FMFeatureDecom- position                               |
| [constr_5007] | FMFeature shall only be referenced from one FMFeatureModel in the role feature                              |
| [constr_5008] | If present, the root feature shall be part of the feature model                                             |
| [constr_5009] | Root feature shall be present if and only if the feature model is not empty                                 |
| [constr_5010] | FMFeatureDecomposition may refer to a root feature of another feature model, but only once.                 |
| [constr_5011] | FMFormulaByFeaturesAndAttributes can refer to FMFeature s and FMAttributeDef s, but not to system constants |
| [constr_5013] | Attributes min and max of FMFeatureDecomposition reserved for cate- gory MULTIPLEFEATURE                    |
| [constr_5018] | FMFeatureSelectionSet shall not include the same feature twice                                              |
| [constr_5019] | FMFeatureModel shall not contain the same FMFeature twice                                                   |
| [constr_5020] | Every FMFeature shall be contained in a FMFeatureModel                                                      |
| [constr_5021] | The underlying graph of a feature model shall be a tree.                                                    |
| [constr_5022] | The root feature of a FMFeatureModel refers to the root of the underlying tree.                             |
| [constr_5023] | FMFeatureSelectionSet may only refer to FMFeature s from the associ- ated FMFeatureModel                    |
| [constr_5024] | FMFeatureSelectionSet shall not include itself                                                              |
| [constr_5025] | Multiple include in FMFeatureSelectionSet shall be consistent                                               |
| [constr_5026] | Semantics of attributes max and min in class FMAttributeDef                                                 |
| [constr_5027] | Semantics of attributes max and min of FMAttributeDef in class FMAt- tributeValue                           |
| [constr_5028] | Only one FMAttributeValue per FMAttributeDef                                                                |

## C.1.2 Changed Constraints R4.1.1

none

## C.1.3 Deleted Constraints R4.1.1

none

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000087_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

## C.1.4 Added Traceables R4.1.1

| Id                                | Heading                                                                                |
|-----------------------------------|----------------------------------------------------------------------------------------|
| [TPS_FMDT_00001]                  | Feature Models may be empty                                                            |
| [TPS_FMDT_00002]                  | Definition of Feature                                                                  |
| [TPS_FMDT_00003]                  | Definition of Feature Selection                                                        |
| [TPS_FMDT_00004]                  | Definition of Feature Model                                                            |
| [TPS_FMDT_00005]                  | Definition of Product Model                                                            |
| [TPS_FMDT_00006]                  | Definition of Product Line Model                                                       |
| [TPS_FMDT_00007]                  | Definition of Product                                                                  |
| [TPS_FMDT_00008]                  | Definition of Product Line                                                             |
| [TPS_FMDT_00009]                  | Definition of Feature Set of a FMFeatureSelectionSet                                   |
| [TPS_FMDT_00012]                  | Default values for attributes min and max                                              |
| [TPS_FMDT_00013]                  | Feature Models are optional                                                            |
| [TPS_FMDT_00014]                  | Definition of Parent Feature , Child Feature                                           |
| [TPS_FMDT_00015]                  | MANDATORYFEATURE                                                                       |
| [TPS_FMDT_00016]                  | OPTIONALFEATURE                                                                        |
| [TPS_FMDT_00017]                  | ALTERNATIVEFEATURE                                                                     |
| [TPS_FMDT_00018]                  | MULTIPLEFEATURE                                                                        |
| [TPS_FMDT_00019]                  | Predefined values for the category of FMFeatureRelation                                |
| [TPS_FMDT_00020]                  | Structure of FMFeatureRelation                                                         |
| [TPS_FMDT_00021]                  | category attribute of FMFeatureRelation                                                |
| [TPS_FMDT_00023]                  | Extensibility of category attribute of FMFeatureRelation                               |
| [TPS_FMDT_00024]                  | Attributes maximumIntendedBindingTime and minimumIntended- BindingTime are only a hint |
| [TPS_FMDT_00025]                  | Set of affected variation points for a FMFeatureMapElement                             |
| [TPS_FMDT_00030]                  | Definition of Valid Feature Selection                                                  |
| [TPS_FMDT_00032] [TPS_FMDT_00033] | Inclusion graph for FMFeatureSelectionSet s Special data for feature models            |
| [TPS_FMDT_00034]                  | Definition of Underlying Graph of a FMFeatureModel                                     |
| [TPS_FMDT_00035]                  | Definition of Features of a FMFeatureModel                                             |
| [TPS_FMDT_00036]                  | Definition of Root Feature of a FMFeatureModel                                         |
| [TPS_FMDT_00037]                  | Semantics of FMFeatureMapElement                                                       |
| [TPS_FMDT_00038]                  | Definition of Affected Variation Points for a FMFeature                                |
| [TPS_FMDT_00039]                  | Name of a FMFeature                                                                    |
| [TPS_FMDT_00040]                  | Description for a FMFeature                                                            |
| [TPS_FMDT_00041]                  | Purpose of FMFeatureDecomposition                                                      |
| [TPS_FMDT_00042]                  | Purpose of FMFeature                                                                   |
| [TPS_FMDT_00043]                  | Purpose of FMFeatureModel                                                              |
| [TPS_FMDT_00044]                  | Semantics of FMFeatureRelation                                                         |
|                                   | Semantics of FMFeatureRestriction                                                      |
| [TPS_FMDT_00045]                  |                                                                                        |
| [TPS_FMDT_00046] [TPS_FMDT_00047] | Semantics of FMFeatureDecomposition Feature models are splitable                       |
| [TPS_FMDT_00048]                  | FMFormulaByFeaturesAndSwSystemconsts can                                               |
|                                   | refer to features and system constants                                                 |
|                                   | The result of FMConditionByFeaturesAndSwSystemconsts is inter-                         |
| [TPS_FMDT_00050]                  | preted as a boolean value.                                                             |
| [TPS_FMDT_00051] [TPS_FMDT_00052] | Purpose of FMAttributeDef Identifying FMFeatureRelation s                              |
| [TPS_FMDT_00053]                  | Semantics of FMAttributeValue                                                          |
|                                   | of attributes                                                                          |
| [TPS_FMDT_00054]                  | Semantics minimumIntendedBindingTime and maximu- mIntendedBindingTime                  |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000088_d7af6fd694c76aad47eefdb85f537776e1e043e59b55ee8427517986f7d854b6.png)

Table C.2: changed Constraints in 4.1.1

| [TPS_FMDT_00055]   | Semantics of minimumSelectedBindingTime and maximumSelected- BindingTime   |
|--------------------|----------------------------------------------------------------------------|
| [TPS_FMDT_00056]   | minimumSelectedBindingTime and maximumSelectedBindingTime are only hints   |
| [TPS_FMDT_00057]   | Evaluating an Expression that uses Features and Attributes                 |
| [TPS_FMDT_00058]   | Definition of state of a FMFeature in a FMFeatureSelectionSet              |
| [TPS_FMDT_00059]   | Definition of recursive feature set of a FMFeatureSelectionSet             |
| [TPS_FMDT_00060]   | Purpose of FMFeatureSelectionSet                                           |
| [TPS_FMDT_00061]   | Documenting FMFeatureRelation s                                            |
| [TPS_FMDT_00062]   | Identifying FMFeatureRestriction s                                         |
| [TPS_FMDT_00063]   | Documenting FMFeatureRestriction s                                         |

- C.1.5 Changed Traceables R4.1.1

none

## C.1.6 Deleted Traceables R4.1.1

none

## C.2 Change History for AUTOSAR R4.2.1 against R4.1.3

## C.2.1 Added Constraints in 4.2.1

none

- C.2.2 Changed Constraints in 4.2.1

none

- C.2.3 Deleted Constraints in 4.2.1

none

## C.2.4 Added Traceables in 4.2.1

Table C.3: Added Traceables in 4.2.1

| Id               | Heading             |
|------------------|---------------------|
| [TPS_FMDT_00064] | Usage of Life Cycle |

![Image](AUTOSAR_TPS_FeatureModelExchangeFormat_artifacts/image_000089_ea760448010b020553401082520c0b97a66b2f1825320d4cffaae0e792adbafa.png)

## C.2.5 Changed Traceables in 4.2.1

none

## C.2.6 Deleted Traceables in 4.2.1

none

Document ID 606: AUTOSAR\_TPS\_FeatureModelExchangeFormat.pdf

-AUTOSAR CONFIDENTIAL -