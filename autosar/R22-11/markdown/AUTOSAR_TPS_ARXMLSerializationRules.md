![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000000_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

| Document Title             | ARXML Serialization Rules   |
|----------------------------|-----------------------------|
| Document Owner             | AUTOSAR                     |
| Document Responsibility    | AUTOSAR                     |
| Document Identification No | 779                         |

| Document Status          | published   |
|--------------------------|-------------|
| Part of AUTOSAR Standard | Foundation  |
| Part of Standard Release | R22-11      |

| Document Change History   | Document Change History   | Document Change History    | Document Change History                                                |
|---------------------------|---------------------------|----------------------------|------------------------------------------------------------------------|
| Date                      | Release                   | Changed by                 | Description                                                            |
| 2022-11-24                | R22-11                    | AUTOSAR Release Management | • Minor clarifications                                                 |
| 2021-11-25                | R21-11                    | AUTOSAR Release Management | • no content changes                                                   |
| 2020-11-30                | R20-11                    | AUTOSAR Release Management | • no content changes                                                   |
| 2019-11-28                | R19-11                    | AUTOSAR Release Management | • no content changes • Changed Document Status from Final to published |
| 2018-10-31                | 4.4.0                     | AUTOSAR Release Management | • editorial changes                                                    |
| 2017-12-08                | 4.3.1                     | AUTOSAR Release Management | • update of pattern for AUTOSAR XML Schema location hint               |
| 2016-11-30                | 4.3.0                     | AUTOSAR Release Management | • Initial document structure                                           |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000001_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

## Disclaimer

This work (specification and/or software implementation) and the material contained in it, as released by AUTOSAR, is for the purpose of information only. AUTOSAR and the companies that have contributed to it shall not be liable for any use of the work.

The material contained in this work is protected by copyright and other types of intellectual property rights. The commercial exploitation of the material contained in this work requires a license to such intellectual property rights.

This work may be utilized or reproduced without any modification, in any form or by any means, for informational purposes only. For any other purpose, no part of the work may be utilized or reproduced, in any form or by any means, without permission in writing from the publisher.

The work has been developed for automotive applications only. It has neither been developed, nor tested for non-automotive applications.

The word AUTOSAR and the AUTOSAR logo are registered trademarks.

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000002_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## Contents

| 1 Introduction                                     | 1 Introduction                                         | 1 Introduction                                         | 6                       |
|----------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|-------------------------|
| 1.1 Document Conventions . . . . . . . . . . . . . | 1.1 Document Conventions . . . . . . . . . . . . .     | 1.1 Document Conventions . . . . . . . . . . . . .     | . . . . . . . . . 7     |
| 2 ARXML Serialization Rules                        | 2 ARXML Serialization Rules                            | 2 ARXML Serialization Rules                            | 9                       |
| 2.1                                                | Physical Level . .                                     | . . . . . . . . . . . . .                              | . . . . . . . . . 9     |
|                                                    | 2.1.1                                                  | File separation . . . . . . . . .                      | . . . . . . . . . 9     |
|                                                    | 2.1.2                                                  | File names . . . .                                     | . . . . . . . . . 9     |
| 2.2                                                | . . . . . . . Data Format . . . . . . . . . . . . .    | . . .                                                  | . . . . . . . . . 9     |
|                                                    | 2.2.1                                                  | XML Character Encoding . . .                           | . . . . . . . . . 9     |
|                                                    | 2.2.2                                                  | XML Version . . .                                      | . . . . . . . . . 10    |
|                                                    | 2.2.3                                                  | . . . . . . . XML Comments and Processing              | . . . . . . . . . 10    |
|                                                    | 2.2.4                                                  | XML Root Element . . . . . . .                         | . . . . . . . . . 11    |
|                                                    | 2.2.5                                                  | XML Formating / Indention . .                          | . . . . . . . . . 14    |
| 3                                                  | Glossary                                               | Glossary                                               | 19                      |
| A                                                  | Change History                                         | Change History                                         | 23                      |
| A.1                                                | Change History of R4.3.0 . .                           | . . . . . .                                            | . . . . . . . . . 23    |
|                                                    | A.1.1                                                  | Added Traceables . . . . . . .                         | . . . . . . . . . 23    |
|                                                    | A.1.2                                                  | Changed Traceables . . . . . .                         | . . . . . . . . . 24    |
|                                                    | A.1.3                                                  | Deleted Traceables .                                   | . . . . . . . . . 24    |
| A.2                                                | . . . . . . Change History of R4.3.1 . . . . . . . . . | . . . . . . Change History of R4.3.1 . . . . . . . . . | . . . . . . . . . 24    |
|                                                    | A.2.1                                                  | Added Traceables in R4.3.1 . .                         | . . . . . . . . . 24    |
|                                                    | A.2.2                                                  | Changed Traceables in R4.3.1                           | . . . . . . . . . 25    |
|                                                    | A.2.3                                                  | Deleted Traceables in R4.3.1 .                         | . . . . . . . . . 25    |
|                                                    | A.2.4                                                  | Added Constraints in R4.3.1 .                          | . . . . . . . . . 25    |
|                                                    | A.2.5                                                  | Changed Constraints in R4.3.1                          | . . . . . . . . . 25    |
|                                                    | A.2.6                                                  | Deleted Constraints in R4.3.1                          | . . . . . . . . . 25    |
| A.3                                                | . Change History of R4.4.0 . . . . . . . .             | . Change History of R4.4.0 . . . . . . . .             | . . . . . . . . . 25    |
|                                                    | A.3.1                                                  | Added Traceables in R4.4.0 . .                         | . . . . . . . . . 25    |
|                                                    | A.3.2                                                  | Changed Traceables in R4.4.0                           | . . . . . . . . . 25    |
|                                                    | A.3.3                                                  | Deleted Traceables in R4.4.0 .                         | . . . . . . . . . 25    |
|                                                    | A.3.4                                                  | Added Constraints in R4.4.0 .                          | . . . . . . . . . 26    |
|                                                    | A.3.5                                                  | Changed Constraints in R4.4.0                          | . . . . . . . . . 26    |
|                                                    | A.3.6                                                  | Deleted Constraints in R4.4.0 .                        | . . . . . . . . . 26    |
| A.4                                                | Change History of R19-11 . . . . . . .                 | .                                                      | . . . . . . . . . 26    |
|                                                    | A.4.1                                                  | Added Traceables in R19-11 .                           | . . . . . . . . . 26    |
|                                                    | A.4.2                                                  | Changed Traceables in R19-11                           | . . . . . . . . . 26    |
|                                                    | A.4.3                                                  | Deleted Traceables in R19-11                           | . . . . . . . . . 26    |
|                                                    | A.4.4                                                  | Added Constraints in R19-11 .                          | . . . . . . . . .       |
|                                                    | A.4.5                                                  | Changed Constraints in R19-11                          | 26 . . . . . . . . . 26 |
|                                                    | A.4.6                                                  | Deleted Constraints in R19-11                          | . . . . . . . . . 27    |
| A.5                                                | Change History of R20-11 . . . . . . .                 | .                                                      | . . . . . . . . . 27    |
|                                                    | A.5.1 Added                                            | Traceables in R20-11 .                                 | . . . . . . . . . 27    |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000003_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

| A.5.2 Changed Traceables in R20-11 . . . . . . . . . . . . . . A.5.3 Deleted Traceables in R20-11 . . . . . . . . . . . . . . A.5.4 Added Constraints in R20-11 . . . . . . . . . . . . . . . A.5.5 Changed Constraints in R20-11 . . . . . . . . . . . . . A.5.6 Deleted Constraints in R20-11 . . . . . . . . . . . . . . A.6 Change History of R21-11 . . . . . . . . . . . . . . . . . . . . . . A.6.1 Added Traceables in R21-11 . . . . . . . . . . . . . . .   |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000004_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## References

- [1] AUTOSAR XML Schema Production Rules AUTOSAR\_TPS\_XMLSchemaProductionRules
- [2] Software Component Template AUTOSAR\_TPS\_SoftwareComponentTemplate
- [3] System Template AUTOSAR\_TPS\_SystemTemplate
- [4] Specification of ECU Configuration AUTOSAR\_TPS\_ECUConfiguration
- [5] Meta Model AUTOSAR\_MMOD\_MetaModel
- [6] Meta Model-generated XML Schema AUTOSAR\_MMOD\_XMLSchema
- [7] Standardization Template AUTOSAR\_TPS\_StandardizationTemplate
- [8] Extensible Markup Language (XML), v1.0 http://www.w3.org/TR/REC-xml/
- [9] XML Schema 1.0 http://www.w3.org/TR/xmlschema-1
- [10] Generic Structure Template AUTOSAR\_TPS\_GenericStructureTemplate
- [11] Unified Modeling Language: Superstructure, Version 2.0, OMG Available Specification, ptc/05-07-04 http://www.omg.org/cgi-bin/apps/doc?formal/05-07-04
- [12] Software Process Engineering Meta-Model Specification http://www.omg.org/spec/SPEM/2.0/

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000005_a133f680da37250d377a87c827313d5692f2f7c37e6a7722b8a1c33e56ec63c5.png)

## 1 Introduction

This document specifies rules on how AUTOSAR models are serialized into AUTOSAR XML descriptions. The intention of this specification is to support the interoperability between AUTOSAR tools by specifying additional constraints on the AUTOSAR XML descriptions that go beyond the definition of the XML structure that is defined by the AUTOSAR XML schema. Benefits include:

- Comparison of AUTOSAR XML descriptions is simplified by defining a normalized representation that avoids meaningless differences such as indention, character encoding.
- Effort for tool implementation is reduced by restricting the amount of different flavors of XML. E.g. different namespace prefixes, character encoding, files names, etc.

AUTOSAR template specifications define the AUTOSAR Data Exchange Format. Figure 1.1 shows the relationship between the AUTOSAR ARXML Serialization Rules (this specification) and other template specifications:

- The AUTOSAR XML Schema Production Rules [1] and this document focus on the physical representation and the XML data format.
- The Software Component Template [2], System Template [3], ECU Configuration Template [4], etc. address the data structure and its semantics.

Figure 1.1: Overview Template Specifications

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000006_046ca7171189b43a3ad8f7b9f69799297fd438830ceb93968d7f639291142c6d.png)

AUTOSAR formalizes and maintains the data structure and semantics of the AUTOSAR Data Exchange Format in the AUTOSAR Meta Model [5]. The mapping between that meta model and the AUTOSAR XML Schema [6] is described in AUTOSAR XML Schema Production Rules [1] (see figure 1.2).

An AUTOSAR Tool that produces an AUTOSAR XML Description has to serialize the AUTOSAR model in a way that it validates successfully against the AUTOSAR XML

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000007_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

Schema. Additional constraints that go beyond XML Schema validation are described in this document.

Figure 1.2: Relationship between XML Schema Production Rules and ARXML Serialization Rules

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000008_7783b7bcf7830a03ba79ef24932148aea551c37e4e79a45f15c5b00fc470d0ca.png)

## 1.1 Document Conventions

Technical terms are typeset in mono spaced font, e.g. PortPrototype . As a general rule, plural forms of technical terms are created by adding "s" to the singular form, e.g. PortPrototype s. By this means the document resembles terminology used in the AUTOSAR XML Schema.

This document contains constraints in textual form that are distinguished from the rest of the text by a unique numerical constraint ID, a headline, and the actual constraint text starting after the glyph[ceilingleft] character and terminated by the glyph[floorright] character.

The purpose of these constraints is to literally constrain the interpretation of the AUTOSAR meta-model such that it is possible to detect violations of the standardized behavior implemented in an instance of the meta-model (i.e. on M1 level).

Makers of AUTOSAR tools are encouraged to add the numerical ID of a constraint that corresponds to an M1 modeling issue as part of the diagnostic message issued by the tool.

The attributes of the classes introduced in this document are listed in form of class tables. They have the form shown in the example of the top-level element AUTOSAR:

Please note that constraints are not supposed to be enforceable at any given time in an AUTOSAR workflow. During the development of a model, constraints may legitimately be violated because an incomplete model will obviously show inconsistencies.

However, at specific points in the workflow, constraints shall be enforced as a safeguard against misconfiguration.

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000009_e49eb8cc9db6e2e41a7db456c6e4c2464110bda67eba7a71da1745428d4a0293.png)

The points in the workflow where constraints shall be enforced, sometimes also known as the "binding time" of the constraint, are different for each model category, e.g. on the classic platform, the constraints defined for software-components are typically enforced prior to the generation of the RTE while the constraints against the definition of an Ecu extract shall be applied when the Ecu configuration for the Com stack is created.

For each document, possible binding times of constraints are defined and the binding times are typically mentioned in the constraint themselves to give a proper orientation for implementers of AUTOSAR authoring tools.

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

The verbal forms for the expression of obligation specified in [TPS\_STDT\_00053] shall be used to indicate requirements, see Standardization Template, chapter Support for Traceability ([7]).

The representation of requirements in AUTOSAR documents follows the table specified in [TPS\_STDT\_00078], see Standardization Template, chapter Support for Traceability ([7]).

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000010_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## 2 ARXML Serialization Rules

## 2.1 Physical Level

## 2.1.1 File separation

[TPS\_ASR\_00001] File separation glyph[ceilingleft] An AUTOSAR model may be shipped in several AUTOSAR XML description files. glyph[floorright] ()

## Example 2.1

Some files could contain data types others could contain interfaces, etc.

## 2.1.2 File names

[TPS\_ASR\_00002] File Name Extension: .arxml glyph[ceilingleft] AUTOSAR XML descriptions shall use the file extension ".arxml" (short for AUTOSAR XML). glyph[floorright] ()

[TPS\_ASR\_00003] File Name Length glyph[ceilingleft] The maximum length of the filename is restricted to 255 characters. glyph[floorright] ()

## 2.2 Data Format

In order to support a direct comparison of AUTOSAR XML descriptions with a text comparison tool it is essential that the XML is generated in a reliable and standardized manner.

## 2.2.1 XML Character Encoding

[TPS\_ASR\_00004] UTF-8 Character Encoding glyph[ceilingleft] The character encoding of AUTOSAR XML descriptions shall be UTF-8. No other encodings are allowed. glyph[floorright] ()

[TPS\_ASR\_00005] UTF-8 Encoding in XML Declaration glyph[ceilingleft] AUTOSAR XML descriptions shall start with an XML declaration that declares UTF-8 encoding. glyph[floorright] ()

## Example 2.2

```
<?xml .... encoding="UTF-8"?>
```

[TPS\_ASR\_00006] Avoid UTF BOM glyph[ceilingleft] AUTOSAR XML descriptions should NOT start with a "UTF Byte Order Mask" (BOM). glyph[floorright] ()

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000011_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

The byte order mask is a Unicode character that can be used at the start of a text stream in order to communicate information about:

- The fact that the stream is encoded in Unicode
- Which Unicode encoding is used (UTF-8, UTF-16, ...)
- The endianness of the Unicode encoding

According to [TPS\_ASR\_00004] and [TPS\_ASR\_00005] the character encoding of AUTOSAR XML descriptions shall be UTF-8 and this information shall be explicitly described in the XML declaration.

UTF-8 is agnostic of the endianness. Thus, using a BOM does not add additional information.

## 2.2.2 XML Version

[TPS\_ASR\_00007] XML Version 1.0 glyph[ceilingleft] AUTOSAR XML descriptions shall conform to XML version 1.0 [8]. No other XML version is allowed. glyph[floorright] ()

[TPS\_ASR\_00008] XML Version 1.0 in XML Declaration glyph[ceilingleft] AUTOSAR XML descriptions shall start with an XML declaration that declares XML version 1.0 [8]. glyph[floorright] ()

## Example 2.3

```
<?xml version="1.0" .... ?>
```

## 2.2.3 XML Comments and Processing Instructions

[TPS\_ASR\_00009] XML Comments glyph[ceilingleft] AUTOSAR XML descriptions may contain XML comments. glyph[floorright] ()

Note: XML comments do not contribute to the actual AUTOSAR model. AUTOSAR tools may silently ignore XML comments and do not need to serialize them again.

[TPS\_ASR\_00010] XML Processing Instructions glyph[ceilingleft] An AUTOSAR XML description may contain XML processing instructions. 1 glyph[floorright] ()

Note: AUTOSAR tools may silently ignore XML Processing instructions and do not need to serialize them again.

1 The only exception from this rule is the declaration of the XML version and the XML character encoding. These processing instructions shall be supported as required by [TPS\_ASR\_00005] and [TPS\_ASR\_00008]

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000012_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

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

The XML schema contains the latest releases of the AUTOSAR standards. This means that there is no dedicated AUTOSAR XML schema that contains only model elements of AUTOSAR classic or adaptive platform. See also figure 2.1.

[TPS\_ASR\_00011] AUTOSAR XML Namespace glyph[ceilingleft] The AUTOSAR XML namespace for all AUTOSAR XML elements and attributes is http://autosar.org/schema/r&lt;major&gt;.&lt;minor&gt;.

AP 17.03

AR 17-10

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000013_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

AUTOSAR\_4-3-0.xsd /N

The namespace is kept across multiple releases of the AUTOSAR XML Schema as long as backward compatibility is kept. &lt;major&gt; and &lt;minor&gt; are the major and minor version numbers of the AUTOSAR release that starts a sequence of backwards compatible AUTOSAR XML Schema. glyph[floorright] ()

CP 4.3.0

CP 4.3.1

Figure 2.1: Releases of AUTOSAR standards that are contained in the AUTOSAR XML Schema

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000014_99100e0b35e759c6d7d8d7b36f3d842a458a859fa0075be4c66f073355569747.png)

## Example 2.4

The XML namespace http://autosar.org/schema/r4.0 corresponds to the AUTOSAR XML Schema of AUTOSAR releases 4.0.1. The AUTOSAR XML Schema of the following releases (4.0.2, 4.0.3, 4.1.0, 4.1.1, 4.1.2, 4.1.3, 4,2.1, 4.2.2, 4.3.0, etc.) are intended to be backwards compatible to this release.

[TPS\_ASR\_00017] AUTOSAR XML Namespace Declaration glyph[ceilingleft] The AUTOSAR XML namespace is the default namespace. No namespace prefix shall be applied for AUTOSAR elements. glyph[floorright] ()

## Example 2.5

&lt;AUTOSAR xmlns="http://autosar.org/schema/r4.0" ... &gt; instead of

- &lt;AR:AUTOSAR xmlns:AR="http://autosar.org/schema/r4.0" ... &gt;

[TPS\_ASR\_00018] No Third-Party XML Namespaces glyph[ceilingleft] The only valid XML namespaces that are allowed in AUTOSAR XML descriptions are:

- the AUTOSAR XML namespace (http://autosar.org/schema/r&lt;major&gt;.&lt;minor&gt;) [TPS\_ASR\_00017] and
- the XML Schema Instance namespace (http://www.w3.org/2001/XMLSchemainstance)

No other Third-Party XML namespaces are allowed. glyph[floorright] ()

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000015_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

[TPS\_ASR\_00012] AUTOSAR Revision Declaration glyph[ceilingleft] The AUTOSAR XML description shall declare the AUTOSAR revision which was the basis for its creation via the schema location hint URI [TPS\_ASR\_00013] that is mapped to the AUTOSAR namespace [TPS\_ASR\_00011] in the xsi:schemaLocation attribute.

The attribute xsi:schemaLocation and the declaration of the AUTOSAR schema location hint for the AUTOSAR namespace is mandatory. glyph[floorright] ()

Note: According to the W3C XML Schema specification [9], chapter 4.3.2 "How schema definitions are located on the Web", the attribute xsi:schemalocation specifies pairs of URI references (one for the XML namespace, and one for a hint as to the location of a schema document defining names for that XML namespace).

It is expected that a tool that validates a AUTOSAR XML descriptions is able to identify an appropriate XML Schema document in its own resources.

This approach allows the validation of AUTOSAR XML descriptions against newer AUTOSAR XML Schema as long as the AUTOSAR XML Schema is backwards compatible.

Additionally, the tool can try to validate the AUTOSAR XML description against an older AUTOSAR XML Schema as long as the AUTOSAR XML description does not use newer features.

## Example 2.6

Example of a AUTOSAR revision declaration for AUTOSAR revision 4.3.0:

xsi:schemaLocation="http://autosar.org/schema/r4.0 AUTOSAR\_4-3-0.xsd&gt;

```
<AUTOSAR ... </AUTOSAR>
```

[TPS\_ASR\_00013] Pattern for AUTOSAR XML Schema location hint URI glyph[ceilingleft] The AUTOSAR XML Schema location hint URI in the AUTOSAR XML description shall be the file name of a XML Schema document provided by AUTOSAR. This file name follows the pattern:

```
AUTOSAR_{number}.xsd
```

{number} corresponds to the specific AUTOSAR release the given AUTOSAR XML Schema belongs to.

In particular no path shall be part of the AUTOSAR XML Schema location hint URI . glyph[floorright] ()

Example of AUTOSAR XML Root Element is provided in listing 2.1:

```
<?xml version= "1.0" encoding= "UTF-8" ?> <AUTOSAR xmlns:xsi=
```

"http://www.w3.org/2001/XMLSchema-instance"

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000016_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

xsi:schemaLocation= "{AUTOSAR XML Namespace} {Revision Hint URI}" xmlns= "{AUTOSAR XML Namespace}" &gt;

...

&lt;/AUTOSAR&gt;

Listing 2.1: AUTOSAR XML Root Element

## 2.2.5 XML Formating / Indention

The formating and indention that is specified in this section does not change the semantics of the AUTOSAR model.

The main purpose is the reduction of meaningless differences when comparing two AUTOSAR XML descriptions using textual diff tools.

[TPS\_ASR\_00019] Formating of AUTOSAR XML Descriptions glyph[ceilingleft] The XML description should be formatted as shown in Table 2.1 glyph[floorright] ()

| Applied to                                                                   | Strategy                                 | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|------------------------------------------------------------------------------|------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| default approach                                                             | NewLine : Element is a block of its own  | NewLine means in particular: • indentation should be 2 characters per level • the start tag of the element should be on a new line • the XML attributes should be sorted alphabetically. If more than one XML attribute, each one should be on its own line • the start should be indented according to the nesting level of XML tag • the end tag should be on a new line and indented like the start tag • the content should be indented one step more than the start tag |
| Primitives (either modeled as UML-attribute or as aggregation of a primitive | OneLine Element is displayed in one line | The element should start on a new line. The end tag should be in the same line as the start tag and the content of the element.                                                                                                                                                                                                                                                                                                                                              |
| Properties of glyph[lessmuch] atpMixedString glyph[greatermuch]              | InLine : Element is floating within text | Surrounding whitespace of the element should not be changed. No new line should be inserted before or after the tags. Whitespace within the element should not be changed. In the following example the element <E> is formatted according to the InLine approach. <L-1 L="EN">This is <E>bold</E> style </L-1>                                                                                                                                                              |
| VerbatimString elements with xml:space set to preserve                       | keepWhitespace                           | White space in the element should be kept as is.                                                                                                                                                                                                                                                                                                                                                                                                                             |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000017_2b055c84f43b0c07f8d8f1116d9335aeaea8f5b5e43a50d61216637562d0f242.png)

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000018_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

Table 2.1: Approaches for formating XML serialization

| elements with no xml:space or set to default   | normalizeWhitespace   | Normalize whitespace includes: • leading and trailing whitespace should be removed • consecutive white spaces should be replaced by a single blank • no wrapping should be performed • carriage returns should be replaced by blank • child(inline)-elements should be treated as one non whitespace character   |
|------------------------------------------------|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

The following example 2.2 illustrates these approaches:

```
<UNIT> <SHORT-NAME> Perc </SHORT-NAME> <! --OneLine --> <DESC> <! --NewLine --> <L-2 L= "EN" > a percentage... </L-2> <! --OneLine --> </DESC> <DISPLAY-NAME> % </DISPLAY-NAME> <! --OneLine --> </UNIT> <UNIT> <SHORT-NAME> PercPerSec </SHORT-NAME> <! --OneLine --> <DESC> <! --NewLine --> <L-2 L= "EN" > time-derivative of percent </L-2> <! --NewLine NormalizeWhitespace --> </DESC> <DISPLAY-NAME> %/s </DISPLAY-NAME> <! --OneLine --> </UNIT>
```

Listing 2.2: Serialization Example

[TPS\_ASR\_00015] Empty elements represented by start-end tag pairs glyph[ceilingleft] Empty elements should be serialized as start/end tag, not as 'emptytag'. glyph[floorright] ()

## Example 2.7

An empty VALUE tag should be serialized as &lt;VALUE&gt;&lt;/VALUE&gt; instead of the technically possible alternative &lt;VALUE/&gt;.

[TPS\_ASR\_00016] No empty wrappers glyph[ceilingleft] Some attributes and references in AUTOSAR models are mapped to a hierarchy of two or more XML elements.

The AUTOSAR XML description should not contain incomplete hierarchies. The semantics of those incomplete hierarchies is equivalent to 'the value is not set'.

These rules applies for attributes, aggregations and references for which the following XML Schema production rules apply [1]:

- [TPS\_XMLSPR\_00008] XML Schema production rule: composite property representation (1111)

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000019_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

- [TPS\_XMLSPR\_00009] XML Schema production rule: composite property representation (1101)
- [TPS\_XMLSPR\_00023] XML Schema production rule: composite property representation (1100)
- [TPS\_XMLSPR\_00022] XML Schema production rule: composite property representation (1011)
- [TPS\_XMLSPR\_00010] XML Schema production rule: composite property representation (1001)
- [TPS\_XMLSPR\_00011] XML Schema production rule: composite property representation (0111)
- [TPS\_XMLSPR\_00012] XML Schema production rule: composite property representation (0101)
- [TPS\_XMLSPR\_00014] XML Schema production rule: composite property representation (0011)
- [TPS\_XMLSPR\_00017] XML Schema production rule: reference property representation with role wrapper element

glyph[floorright] ()

Example of a valid AUTOSAR XML description according to [TPS\_ASR\_00016]:

```
<?xml version= "1.0" encoding= "UTF-8" ?> <AUTOSAR xmlns= "http://autosar.org/schema/r4.0" xmlns:xsi= "http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation= "http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd" > <! -- .... --> </AUTOSAR>
```

Listing 2.3: Valid example for hierarchy

Example of an invalid AUTOSAR XML description according to [TPS\_ASR\_00016]:

```
<?xml version= "1.0" encoding= "UTF-8" ?> <AUTOSAR xmlns= "http://autosar.org/schema/r4.0" xmlns:xsi= "http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation= "http://autosar.org/schema/r4.0 AUTOSAR_00044.xsd" > <AR-PACKAGES> </AR-PACKAGES> </AUTOSAR>
```

Listing 2.4: Invalid example for hierarchy

The AUTOSAR meta model explicitly defines if the order of elements that are owned by an attribute is relevant. The order of an attribute is relevant if

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000020_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

- the attribute is owned by a mixed content class (a class with stereotype «atpMixed» or «atpMixedString» as defined by [TPS\_GST\_00024], [TPS\_GST\_-00025], [TPS\_GST\_00032] in [10]) or
- the attribute with upper multiplicity &gt; 1 is flagged as {ordered} according to the UML specification [11].

Tools shall not change the order of elements whose order is semantically relevant. However, if the order of elements is not relevant, then a tool may serialize the elements in an arbitrary order.

This often results in meaningless differences when comparing AUTOSAR XML descriptions using textual diff tools. In order to reduce those meaningless differences the following rules should apply.

[TPS\_ASR\_00014] Sorting elements if their order is semantically meaningless glyph[ceilingleft] Attributes with upper multiplicity greater than 1 whose order of elements is semantically meaningless (i.e. the collection is not qualified as {ordered} and not owned by a class with stereotype glyph[lessmuch] atpMixed glyph[greatermuch] or glyph[lessmuch] atpMixedString glyph[greatermuch] ) should be serialized using the following heuristics:

1. If the AUTOSAR meta model decorates the aggregation or reference with stereotype glyph[lessmuch] atpSplitable glyph[greatermuch] , then the contained elements shall be sorted alphabetically in ascending order using a key that is calculated according to the expression mentioned in the generated atp.Splitkey.

If, for example, the tag atp.Splitkey is set to the value ' shortName,variationPoint.shortLabel ', then the elements shall be sorted by a sorting key that is calculated out of the concatenation of the values of the OCL expressions in the atp.Splitkey :

shortName + ',' + variationPoint.shortLabel .

2. If no decoration with glyph[lessmuch] atpSplitable glyph[greatermuch] exists, then the sorting key shall be constructed of all properties of the aggregated class stereotyped with glyph[lessmuch] atpIdentityContributor glyph[greatermuch] , for example:

shortName,shortLabel,variationPoint.shortLabel .

An element, where the value of a property that is decorated with the stereotype glyph[lessmuch] atpIdentityContributor glyph[greatermuch] exists, precedes in the sorting order another element where the value of this property does not exist.

If the attribute is of kind reference , then the following rule applies: The sorting key is either the specified absolute shortName path, see [TPS\_GST\_00169], or the combination of the base attribute with the relative path according to [TPS\_-GST\_00170].

In case of array elements, the index is also appended to the sorting key.

The strategy for calculation of the sort key might not be able to calculate unique keys for all sets of elements. This is a known limitation.

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000021_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

For those cases, the producing tool should define its own custom strategy in order to ensure deterministic serialization of elements for which the order is semantically meaningless. glyph[floorright] ()

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000022_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

## 3 Glossary

- Artifact This is a Work Product Definition that provides a description and definition for tangible work product types. Artifacts may be composed of other artifacts ([12]).

At a high level, an artifact is represented as a single conceptual file.

- AUTOSAR Tool This is a software tool which supports one or more tasks defined as AUTOSAR tasks in the methodology. Depending on the supported tasks, an AUTOSAR tool can act as an authoring tool, a converter tool, a processor tool or as a combination of those (see separate definitions).
- AUTOSAR Authoring Tool An AUTOSAR Tool used to create and modify AUTOSAR XML Descriptions. Example: System Description Editor.
- AUTOSAR Converter Tool An AUTOSAR Tool used to create AUTOSAR XML files by converting information from other AUTOSAR XML files. Example: ECU Flattener
- AUTOSAR Definition This is the definition of parameters which can have values. One could say that the parameter values are Instances of the definitions. But in the meta model hierarchy of AUTOSAR, definitions are also instances of the meta model and therefore considered as a description. Examples for AUTOSAR definitions are: EcucParameterDef , PostBuildVariantCriterion , SwSystemconst .
- AUTOSAR XML Description In AUTOSAR this means "filled Template". In fact an AUTOSAR XML description is the XML representation of an AUTOSAR model.

The AUTOSAR XML description can consist of several files. Each individual file represents an AUTOSAR partial model and shall validate successfully against the AUTOSAR XML schema.

- AUTOSAR Meta-Model This is an UML2.0 model that defines the language for describing AUTOSAR systems. The AUTOSAR meta-model is an UML representation of the AUTOSAR templates. UML2.0 class diagrams are used to describe the attributes and their interrelationships. Stereotypes, UML tags and OCL expressions (object constraint language) are used for defining specific semantics and constraints.
- AUTOSAR Meta-Model Tool The AUTOSAR Meta-Model Tool is the tool that generates different views (class tables, list of constraints, diagrams, XML Schema etc.) on the AUTOSAR meta-model.
- AUTOSAR Model This is a representation of an AUTOSAR product. The AUTOSAR model represents aspects suitable to the intended use according to the AUTOSAR methodology.

Strictly speaking, this is an instance of the AUTOSAR meta-model. The information contained in the AUTOSAR model can be anything that is representable according to the AUTOSAR meta-model.

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000023_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

- AUTOSAR Partial Model In AUTOSAR, the possible partitioning of models is marked in the meta-model by glyph[lessmuch] atpSplitable glyph[greatermuch] . One partial model is represented in an AUTOSAR XML description by one file. The partial model does not need to fulfill all semantic constraints applicable to an AUTOSAR model.
- AUTOSAR Processor Tool An AUTOSAR Tool used to create non-AUTOSAR files by processing information from AUTOSAR XML files. Example: RTE Generator
- AUTOSAR Specification Element An AUTOSAR Specification Element is a named element that is part of an AUTOSAR specification. Examples: requirement, constraint, specification item, class or attribute in the meta model, methodology, deliverable, methodology activity, model element, bsw module etc.
- AUTOSAR Template The term "Template" is used in AUTOSAR to describe the format different kinds of descriptions. The term template comes from the idea, that AUTOSAR defines a kind of form which shall be filled out in order to describe a model. The filled form is then called the description.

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
- Pattern in GST This is an approach to simplify the definition of the meta model by applying a model transformation. This transformation creates an enhanced model out of an annotated model.

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000024_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

- Profile Authoring Support Data Data that is used for efficient authoring of a profile. E.g. list of referable constraints, meta-classes, meta-attributes or other reusable model assets (blueprints)
- Profile Authoring Tool Aspecialized AUTOSAR Tool which focuses on the authoring of profiles for data exchange points. It e.g. provides support for the creation of profiles from scratch, modification of existing profiles or composition of existing profiles.
- Profile Compatibility Checker Tool A specialized AUTOSAR Tool which focuses on checking the compatibility of profiles for data exchange. Note that this compatibility check includes manual compatibility checks by engineers and automated assistance using more formal algorithms.
- Profile Consistency Checker Tool A specialized AUTOSAR Tool which focuses on checking the consistency of profiles.
- Property A property is a structural feature of an object. As an example a 'connector' has the properties 'receive port' and 'send port'

Properties are made variant by the glyph[lessmuch] atpVariation glyph[greatermuch] .

- Prototype This is the implementation of a role of a type within the definition of another type. In other words a type may contain Prototypes that in turn are typed by "Types". Each one of these prototypes becomes an instance when this type is instantiated.
- Type A type provides features that can appear in various roles of this type.

Value This is a particular value assigned to a 'Definition'.

- Variability Variability of a system is its quality to describe a set of variants. These variants are characterized by variant specific property settings and / or selections. As an example, such a system property selection manifests itself in a particular 'receive port' for a connection.

This is implemented using the glyph[lessmuch] atpVariation glyph[greatermuch] .

- Variant A system variant is a concrete realization of a system, so that all its properties have been set respectively selected. The software system has no variability anymore with respect to the binding time.

This is implemented using EvaluatedVariantSet .

- Variation Binding A variant is the result of a variation binding process that resolves the variability of the system by assigning particular values/selections to all the system's properties.

This is implemented by VariationPoint .

- Variation Binding Time The variation binding time determines the step in the methodology at which the variability given by a set of variable properties is resolved.

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000025_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

This is implemented by vh.LatestBindingtime at the related properties.

Variation Definition Time The variation definition time determines the step in the methodology at which the variation points are defined.

Variation Point A variation point indicates that a property is subject to variation. Furthermore, it is associated with a condition and a binding time which define the system context for the selection / setting of a concrete variant.

This is implemented by VariationPoint .

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000026_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## A Change History

## A.1 Change History of R4.3.0

## A.1.1 Added Traceables

| ID              | Heading                            | Origin in R4.2.2                                                                                              |
|-----------------|------------------------------------|---------------------------------------------------------------------------------------------------------------|
| [TPS_ASR_00001] | File separation                    | Extends: [TR_IOAT_00010] AUTOSAR tool SHALL support sets of files                                             |
| [TPS_ASR_00002] | File Name Extension: .arxml        | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
| [TPS_ASR_00003] | File Name Length                   | Subset of: [TR_IOAT_00069]                                                                                    |
| [TPS_ASR_00004] | UTF-8 Character Encoding           | Replaces: [TR_APRXML_00049] UTF-8 Character Encoding                                                          |
| [TPS_ASR_00005] | UTF-8 Encoding in XML Declaration  | Replaces: [TR_APRXML_00050] UTF-8 Encoding in XML Declaration                                                 |
| [TPS_ASR_00006] | Avoid UTF BOM                      | Replaces: [TR_APRXML_00051] Avoid UTF BOM                                                                     |
| [TPS_ASR_00007] | XML version 1.0                    | Subset of: [TR_IOAT_00012] AUTOSAR tool SHALL support AUTOSAR XML descriptions                                |
| [TPS_ASR_00008] | XML version 1.0 in XML Declaration | Subset of: [TR_IOAT_00012] AUTOSAR tool SHALL support AUTOSAR XML descriptions                                |
| [TPS_ASR_00009] | XML Comments                       | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
| [TPS_ASR_00010] | XML Processing Instructions        | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
| [TPS_ASR_00011] | AUTOSAR XML Namespace              | Supplements: [TR_APRXML_00035] XML schema version, Subset of: [TR_APRXML_00052] AUTOSAR namespace declaration |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000027_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

Table A.1: Changed Traceables in 4.3.0

| [TPS_ASR_00012]   | AUTOSAR Revision Declaration                      | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
|-------------------|---------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| [TPS_ASR_00013]   | Pattern for AUTOSAR Revision Hint URI             | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
| [TPS_ASR_00014]   | Order of Elements                                 | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
| [TPS_ASR_00015]   | Empty elements represented by start-end tag pairs | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |
| [TPS_ASR_00016]   | No empty wrappers                                 | Replaces: [TR_IOAT_00075] No empty wrappers                                                                   |
| [TPS_ASR_00017]   | No empty wrappers                                 | Replaces: [TR_IOAT_00075] No empty wrappers                                                                   |
| [TPS_ASR_00018]   | No Third-Party XML Namespaces                     | Subset of: [1] chapter 'XML description production'                                                           |
| [TPS_ASR_00019]   | Formating of AUTOSAR XML Descriptions             | Subset of: [TR_IOAT_00062] Authoring tool SHALL support well defined serialization (incl. explanatory text)   |

## A.1.2 Changed Traceables

none

## A.1.3 Deleted Traceables

none

## A.2 Change History of R4.3.1

## A.2.1 Added Traceables in R4.3.1

none

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000028_10a0af546921280a3b1285c89dfe6766bf9d736c1a396b319a16c4ddb8de4e6e.png)

| A.2.2   | Changed Traceables in R4.3.1   |
|---------|--------------------------------|
| none    |                                |
| A.2.3   | Deleted Traceables in R4.3.1   |
| none    |                                |
| A.2.4   | Added Constraints in R4.3.1    |
| none    |                                |
| A.2.5   | Changed Constraints in R4.3.1  |
| none    |                                |
| A.2.6   | Deleted Constraints in R4.3.1  |
| none    |                                |
| A.3     | Change History of R4.4.0       |
| A.3.1   | Added Traceables in R4.4.0     |
| none    |                                |
| A.3.2   | Changed Traceables in R4.4.0   |
| none    |                                |
| A.3.3   | Deleted Traceables in R4.4.0   |
| none    |                                |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000029_10a0af546921280a3b1285c89dfe6766bf9d736c1a396b319a16c4ddb8de4e6e.png)

## A.3.4 Added Constraints in R4.4.0

none

## A.3.5 Changed Constraints in R4.4.0

none

A.3.6 Deleted Constraints in R4.4.0

none

## A.4 Change History of R19-11

## A.4.1 Added Traceables in R19-11

none

## A.4.2 Changed Traceables in R19-11

none

## A.4.3 Deleted Traceables in R19-11

none

## A.4.4 Added Constraints in R19-11

none

## A.4.5 Changed Constraints in R19-11

none

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000030_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

## A.4.6 Deleted Constraints in R19-11

none

## A.5 Change History of R20-11

## A.5.1 Added Traceables in R20-11

none

- A.5.2 Changed Traceables in R20-11

none

A.5.3 Deleted Traceables in R20-11

none

## A.5.4 Added Constraints in R20-11

none

## A.5.5 Changed Constraints in R20-11

none

A.5.6 Deleted Constraints in R20-11

none

## A.6 Change History of R21-11

## A.6.1 Added Traceables in R21-11

none

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000031_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## A.6.2 Changed Traceables in R21-11

none

## A.6.3 Deleted Traceables in R21-11

none

- A.6.4 Added Constraints in R21-11

none

- A.6.5 Changed Constraints in R21-11

none

- A.6.6 Deleted Constraints in R21-11

none

## A.7 Change History of R22-11

## A.7.1 Added Traceables in R22-11

none

## A.7.2 Changed Traceables in R22-11

Table A.2: Changed Traceables in R22-11

| Number          | Heading                                                     |
|-----------------|-------------------------------------------------------------|
| [TPS_ASR_00014] | Sorting elements if their order is semantically meaningless |

## A.7.3 Deleted Traceables in R22-11

none

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000032_11a62d1dbb1d37416919859c81599815d425ad6f4c06fbfb9887dd7ca3b073c7.png)

## A.7.4 Added Constraints in R22-11

none

## A.7.5 Changed Constraints in R22-11

none

## A.7.6 Deleted Constraints in R22-11

none

29 of 32

ARXML Serialization Rules

AUTOSAR FO R22-11

Document ID 779: AUTOSAR\_TPS\_ARXMLSerializationRules

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000033_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## B Mentioned Class Tables

For the sake of completeness, this chapter contains a set of class tables representing meta-classes mentioned in the context of this document but which are not contained directly in the scope of describing specific meta-model semantics.

Table B.1: AUTOSAR

| Class            | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                    | AUTOSAR                                                                                                                                                                                                                                    |
|------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package          | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                             | M2::AUTOSARTemplates::AutosarTopLevelStructure                                                                                                                                                                                             |
| Note             | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true | Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true                                                                                                                 |
| Base             | ARObject                                                                                                                   | ARObject                                                                                                                   | ARObject                                                                                                                   | ARObject                                                                                                                                                                                                                                   |
| Attribute        | Type                                                                                                                       | Mult.                                                                                                                      | Kind                                                                                                                       | Note                                                                                                                                                                                                                                       |
| adminData        | AdminData                                                                                                                  | 0..1                                                                                                                       | aggr                                                                                                                       | This represents the administrative data of an Autosar file. Tags: xml.sequenceOffset=10                                                                                                                                                    |
| arPackage        | ARPackage                                                                                                                  | *                                                                                                                          | aggr                                                                                                                       | This is the top level package in an AUTOSAR model. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=arPackage.shortName, arPackage.variation Point.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=30 |
| fileInfo Comment | FileInfoComment                                                                                                            | 0..1                                                                                                                       | aggr                                                                                                                       | This represents a possibility to provide a structured comment in an AUTOSAR file. Stereotypes: atpStructuredComment Tags: xml.roleElement=true xml.sequenceOffset=-10 xml.typeElement=false                                                |
| introduction     | DocumentationBlock                                                                                                         | 0..1                                                                                                                       | aggr                                                                                                                       | This represents an introduction on the Autosar file. It is intended for example to represent disclaimers and legal notes. Tags: xml.sequenceOffset=20                                                                                      |

Table B.2: PortPrototype

| Class         | PortPrototype (abstract)                                                                                                                                           | PortPrototype (abstract)                                                                                                                                           | PortPrototype (abstract)                                                                                                                                           | PortPrototype (abstract)                                                                                                                                           |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package       | M2::AUTOSARTemplates::SWComponentTemplate::Components                                                                                                              | M2::AUTOSARTemplates::SWComponentTemplate::Components                                                                                                              | M2::AUTOSARTemplates::SWComponentTemplate::Components                                                                                                              | M2::AUTOSARTemplates::SWComponentTemplate::Components                                                                                                              |
| Note          | Base class for the ports of an AUTOSAR software component. The aggregation of PortPrototypes is subject to variability with the purpose to support the conditional | Base class for the ports of an AUTOSAR software component. The aggregation of PortPrototypes is subject to variability with the purpose to support the conditional | Base class for the ports of an AUTOSAR software component. The aggregation of PortPrototypes is subject to variability with the purpose to support the conditional | Base class for the ports of an AUTOSAR software component. The aggregation of PortPrototypes is subject to variability with the purpose to support the conditional |
| Base          | ARObject , AtpBlueprintable , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable                                                      | ARObject , AtpBlueprintable , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable                                                      | ARObject , AtpBlueprintable , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable                                                      | ARObject , AtpBlueprintable , AtpFeature , AtpPrototype , Identifiable , MultilanguageReferrable , Referrable                                                      |
| Subclasses    | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                                                                                                      | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                                                                                                      | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                                                                                                      | AbstractProvidedPortPrototype , AbstractRequiredPortPrototype                                                                                                      |
| Aggregated by | AtpClassifier .atpFeature, SwComponentType .port                                                                                                                   | AtpClassifier .atpFeature, SwComponentType .port                                                                                                                   | AtpClassifier .atpFeature, SwComponentType .port                                                                                                                   | AtpClassifier .atpFeature, SwComponentType .port                                                                                                                   |
| Attribute     | Type                                                                                                                                                               | Mult.                                                                                                                                                              | Kind                                                                                                                                                               | Note                                                                                                                                                               |
| -             | -                                                                                                                                                                  | -                                                                                                                                                                  | -                                                                                                                                                                  | -                                                                                                                                                                  |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000034_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Table B.3: Ref

| Primitive      | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ref                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package        | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                                                                                                                                                                                                                                                                                      | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                                                                                                                                                                                                                                                                                      | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                                                                                                                                                                                                                                                                                      | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                                                                                                                                                                                                                                                                                      |
| Note           | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string | This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references. Tags: xml.xsd.customType=REF xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})* xml.xsd.type=string |
| Attribute      | Type                                                                                                                                                                                                                                                                                                                                                                                                                                | Mult.                                                                                                                                                                                                                                                                                                                                                                                                                               | Kind                                                                                                                                                                                                                                                                                                                                                                                                                                | Note                                                                                                                                                                                                                                                                                                                                                                                                                                |
| base           | Identifier                                                                                                                                                                                                                                                                                                                                                                                                                          | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                | attr                                                                                                                                                                                                                                                                                                                                                                                                                                | This attribute reflects the base to be used for this reference. Tags: xml.attribute=true                                                                                                                                                                                                                                                                                                                                            |
| blueprintValue | String                                                                                                                                                                                                                                                                                                                                                                                                                              | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                | attr                                                                                                                                                                                                                                                                                                                                                                                                                                | This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true                                                                                                                                                                                                                                                                     |
| index          | PositiveInteger                                                                                                                                                                                                                                                                                                                                                                                                                     | 0..1                                                                                                                                                                                                                                                                                                                                                                                                                                | attr                                                                                                                                                                                                                                                                                                                                                                                                                                | This attribute supports the use case to point on specific elements in an array. This is in particular required if arrays are used to implement particular data objects. The counting of array indices starts with the value 0, i.e. the index of the first array element is 0. Tags: xml.attribute=true                                                                                                                             |

Table B.4: Referrable

| Class              | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Referrable (abstract)                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package            | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                                                                                                                                                                                                            | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                                                                                                                                                                                                            | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                                                                                                                                                                                                            | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::Identifiable                                                                                                                                                                                                                                                                                                                                                                                            |
| Note               | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                                                                                   | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                                                                                   | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                                                                                   | Instances of this class can be referred to by their identifier (while adhering to namespace borders).                                                                                                                                                                                                                                                                                                                                                                   |
| Base               | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                | ARObject                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Subclasses         | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Socket ConnectionBundle, TimeSyncServerConfiguration, TpConnectionIdent | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Socket ConnectionBundle, TimeSyncServerConfiguration, TpConnectionIdent | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Socket ConnectionBundle, TimeSyncServerConfiguration, TpConnectionIdent | AtpDefinition , BswDistinguishedPartition, BswModuleCallPoint , BswModuleClientServerEntry, Bsw VariableAccess, CouplingPortTrafficClassAssignment, DiagnosticEnvModeElement , EthernetPriority Regeneration, ExclusiveAreaNestingOrder, HwDescriptionEntity , ImplementationProps , ModeTransition, MultilanguageReferrable , PncMappingIdent, SingleLanguageReferrable , SoConIPduIdentifier, Socket ConnectionBundle, TimeSyncServerConfiguration, TpConnectionIdent |
| Attribute          | Type                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Mult.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Kind                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Note                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| shortName          | Identifier                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | attr                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | This specifies an identifying shortName for the object. It needs to be unique within its context and is intended for humans but even more for technical reference. Stereotypes: atpIdentityContributor Tags: xml.enforceMinMultiplicity=true xml.sequenceOffset=-100                                                                                                                                                                                                    |
| shortName Fragment | ShortNameFragment                                                                                                                                                                                                                                                                                                                                                                                                                                                       | *                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | aggr                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | This specifies how the Referrable.shortName is composed of several shortNameFragments. Tags: xml.sequenceOffset=-90                                                                                                                                                                                                                                                                                                                                                     |

![Image](AUTOSAR_TPS_ARXMLSerializationRules_artifacts/image_000035_a133f680da37250d377a87c827313d5692f2f7c37e6a7722b8a1c33e56ec63c5.png)

Table B.5: VerbatimString

| Primitive      | VerbatimString                                                                                                                                                          | VerbatimString                                                                                                                                                          | VerbatimString                                                                                                                                                          | VerbatimString                                                                                                                                                                                                                                               |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Package        | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                          | M2::AUTOSARTemplates::GenericStructure::GeneralTemplateClasses::PrimitiveTypes                                                                                                                                                                               |
| Note           | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve | This primitive represents a string in which white-space needs to be preserved. Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve                                                                                      |
| Attribute      | Type                                                                                                                                                                    | Mult.                                                                                                                                                                   | Kind                                                                                                                                                                    | Note                                                                                                                                                                                                                                                         |
| blueprintValue | String                                                                                                                                                                  | 0..1                                                                                                                                                                    | attr                                                                                                                                                                    | This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true                                                                                              |
| xmlSpace       | XmlSpaceEnum                                                                                                                                                            | 0..1                                                                                                                                                                    | attr                                                                                                                                                                    | This attribute is used to signal an intention that in that element, white space should be preserved by applications. It is defined according to xml:space as declared by W3C. Tags: xml.attribute=true xml.attributeRef=true xml.name=space xml.nsPrefix=xml |