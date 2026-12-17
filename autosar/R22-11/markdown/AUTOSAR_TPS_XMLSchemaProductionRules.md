![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000000_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

| Document Title             | AUTOSAR XML Schema Production Rules   |
|----------------------------|---------------------------------------|
| Document Owner             | AUTOSAR                               |
| Document Responsibility    | AUTOSAR                               |
| Document Identification No | 122                                   |

| Document Status          | published   |
|--------------------------|-------------|
| Part of AUTOSAR Standard | Foundation  |
| Part of Standard Release | R22-11      |

| Document Change History   | Document Change History   | Document Change History    | Document Change History                                                                                                                    |
|---------------------------|---------------------------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| Date                      | Release                   | Changed by                 | Description                                                                                                                                |
| 2022-11-24                | R22-11                    | AUTOSAR Release Management | • clarified usage of the term 'properties' • clarified when to produce xsd:groups • minor corrections / clarifications / editorial changes |
| 2021-11-25                | R21-11                    | AUTOSAR Release Management | • minor corrections / clarifications / editorial changes                                                                                   |
| 2020-11-30                | R20-11                    | AUTOSAR Release Management | • allow additional property configuration, see section 3.1.2.3 • minor corrections / clarifications / editorial changes                    |
| 2019-11-28                | R19-11                    | AUTOSAR Release Management | • Editorial changes • Changed Document Status from Final to published                                                                      |
| 2018-10-31                | 4.4.0                     | AUTOSAR Release Management | • Editorial changes                                                                                                                        |
| 2017-12-08                | 4.3.1                     | AUTOSAR Release Management | • minor corrections / clarifications / editorial changes; For details please refer to the ChangeDocumentation                              |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000001_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

| 2016-11-30   | 4.3.0   | AUTOSAR Release Management   | • Renamed Document • Removed chapter "6 XML description production rules" • Removed section about XML description conformance from chapter 7                                                                            |
|--------------|---------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2015-07-31   | 4.2.2   | AUTOSAR Release Management   | • Minor corrections / clarifications / editorial changes; For details please refer to the ChangeDocumentation                                                                                                           |
| 2014-10-31   | 4.2.1   | AUTOSAR Release Management   | • Formal adaptations concerning traceability                                                                                                                                                                            |
| 2014-03-31   | 4.1.3   | AUTOSAR Release Management   | • Minor corrections concerning XML namespace                                                                                                                                                                            |
| 2013-10-31   | 4.1.2   | AUTOSAR Release Management   | • Added tabular overview of default configuration of schema generator (Table 3.5)                                                                                                                                       |
| 2013-03-15   | 4.1.1   | AUTOSAR Administration       | • Removed references to "Template UML Profile and Modeling Guide" • Changed chapter 3.2.4.1                                                                                                                             |
| 2011-12-22   | 4.0.3   | AUTOSAR Administration       | • Formal adaptations concerning traceability • Harmonized naming proposal for arxml files with AUTOSAR_TR_ InteroperabilityOfAutosarTools • Updated XML Persistence mechanism regarding primitive types with attributes |
| 2010-09-30   | 3.1.5   | AUTOSAR Administration       | • Added description of tag default configuration for association without stereotype (chapter 3.2.3.1) • Enhanced description of tag 'xml.xsd.customType'                                                                |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000002_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

| 2010-02-02   | 3.1.4   | AUTOSAR Administration   | • Modeling and handling of primitive types has been revised • Inheritance information is visible in schema now for all superclasses, also for empty abstract classes • Variant Handling is handled in Generic Structure Template • Legal disclaimer revised   |
|--------------|---------|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2008-08-13   | 3.1.1   | AUTOSAR Administration   | • Legal disclaimer revised                                                                                                                                                                                                                                    |
| 2007-12-21   | 3.0.1   | AUTOSAR Administration   | • Document meta information extended • Small layout adaptations made                                                                                                                                                                                          |
| 2007-01-24   | 2.1.15  | AUTOSAR Administration   | • "Advice for users" revised • "Revision Information" added                                                                                                                                                                                                   |
| 2006-11-28   | 2.1     | AUTOSAR Administration   | • Updated instanceRef references • Only absolute paths allowed • Naming of instanceRef • Destination type of references • Version info in namespace • Legal disclaimer revised                                                                                |
| 2006-05-16   | 2.0     | AUTOSAR Administration   | • Initial Release                                                                                                                                                                                                                                             |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000003_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

## Disclaimer

This work (specification and/or software implementation) and the material contained in it, as released by AUTOSAR, is for the purpose of information only. AUTOSAR and the companies that have contributed to it shall not be liable for any use of the work.

The material contained in this work is protected by copyright and other types of intellectual property rights. The commercial exploitation of the material contained in this work requires a license to such intellectual property rights.

This work may be utilized or reproduced without any modification, in any form or by any means, for informational purposes only. For any other purpose, no part of the work may be utilized or reproduced, in any form or by any means, without permission in writing from the publisher.

The work has been developed for automotive applications only. It has neither been developed, nor tested for non-automotive applications.

The word AUTOSAR and the AUTOSAR logo are registered trademarks.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000004_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## Contents

| 1    | Introduction                                                                      | Introduction                                                                                                                    | Introduction                                                                                                                                 | 8        |
|------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|----------|
|      | XML Schema design principles                                                      | XML Schema design principles                                                                                                    | XML Schema design principles                                                                                                                 | 10       |
|      | 2.1                                                                               | Notes on UML2.0 semantics of the AUTOSAR meta-model . . .                                                                       | . . . .                                                                                                                                      | 10       |
|      |                                                                                   | 2.1.1                                                                                                                           | Representation of association (aggregation = composite) . .                                                                                  | 10       |
|      |                                                                                   | 2.1.2                                                                                                                           | Representation of attribute (aggregation = composite) . . . .                                                                                | 11       |
|      |                                                                                   | 2.1.3                                                                                                                           | Representation of associations (aggregation = none) . . . .                                                                                  | 12       |
|      |                                                                                   | 2.1.4                                                                                                                           | Representation of attributes (aggregation . . . . .                                                                                          | 13       |
| 2.2  | = none) . Notes on use of W3C XML schema . . . . . . . . . . . . . . .            | = none) . Notes on use of W3C XML schema . . . . . . . . . . . . . . .                                                          | . . . . .                                                                                                                                    | 14       |
| 2.3  | Handling Inheritance . . . . . . . . . . . . . . . . . . . . . . . . . .          | Handling Inheritance . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | . .                                                                                                                                          | 15       |
| 2.4  | Generic Approach . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | Generic Approach . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | Generic Approach . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | 15       |
| 2.5  | XML element versus attribute . . . . . . . . . . . . . . . . . . . . . .          | XML element versus attribute . . . . . . . . . . . . . . . . . . . . . .                                                        | .                                                                                                                                            | 16       |
| 2.6  | XML names . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | XML names . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                       | .                                                                                                                                            | 16       |
| 2.7  | Order of XML-elements . . . . . . . . . . . . . . . . . . . . . . . . .           | Order of XML-elements . . . . . . . . . . . . . . . . . . . . . . . . .                                                         | .                                                                                                                                            | 17       |
|      |                                                                                   | 2.7.1 Order of xml elements . . .                                                                                               | . . . . . . . . . .                                                                                                                          | 17       |
|      |                                                                                   | . . . . . . . . . 2.7.2 Order of xml elements of derived uml:properties                                                         | . . . . . . .                                                                                                                                | 18       |
|      | 2.8 Linking . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 2.8 Linking . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                               | .                                                                                                                                            | 21       |
| 2.9  | . .                                                                               | . .                                                                                                                             | . . .                                                                                                                                        | 21       |
| 2.10 | Transmitting incomplete Data . . . . . . . . . . . . . . . . . . Identification   | of XML schema                                                                                                                   | version in XML descriptions . . . . . . .                                                                                                    | 21       |
| 3    | Configuration of XML schema production                                            | Configuration of XML schema production                                                                                          | Configuration of XML schema production                                                                                                       | 22       |
| 3.1  | . . . . . . . .                                                                   | . . . . . . . .                                                                                                                 | . . . . . . . . . . . . .                                                                                                                    | 22       |
|      |                                                                                   | Tailoring schema production . . . 3.1.1 Overview . . . . . . . .                                                                | . . . . . . . . . . . . . . . . . . . . .                                                                                                    | 22       |
|      |                                                                                   | 3.1.2                                                                                                                           | Constraints on tags . . . . . . . . . . . . . . . . . . . . . . .                                                                            | 27       |
|      |                                                                                   | 3.1.2.1 3.1.2.2                                                                                                                 | Constraints on tags applied to properties . . . . . . . Constraints on tags applied to classes . .                                           | 28 29    |
|      |                                                                                   |                                                                                                                                 | . . . . . .                                                                                                                                  |          |
|      |                                                                                   | 3.1.2.3                                                                                                                         | Constraints on values of xml.*Element tagged values                                                                                          | 29       |
| 3.2  | Default configuration of XML schema production . . . . . . . . . . .              | Default configuration of XML schema production . . . . . . . . . . .                                                            | .                                                                                                                                            | 31       |
|      |                                                                                   | 3.2.1 Configuration of                                                                                                          | multiplicities . . . . . . . . . . . . . . . . . .                                                                                           | 31       |
|      |                                                                                   | 3.2.2                                                                                                                           | Mapping configuration for properties . . . . . . . . . . . . . .                                                                             | 32       |
|      | 3.2.3                                                                             | Mapping configuration 3.2.3.1 References 3.2.3.2                                                                                | for references . . . . . . . . . . . . . without stereotypes . . . . . . . . . . . . Instance references . . . . . . . . . . . . . . . . . . | 35 36 36 |
|      |                                                                                   |                                                                                                                                 | References with glyph[lessmuch] glyph[greatermuch] . . . . .                                                                                 | 40       |
|      |                                                                                   | 3.2.3.3                                                                                                                         | stereotype isOfType                                                                                                                          |          |
|      | 3.2.4                                                                             | Stereotypes applied to classes 3.2.4.1                                                                                          | . . . . . . . . . . . . . . . . . Stereotype glyph[lessmuch] atpMixed glyph[greatermuch] . . . . . . . . . . . . . .                         | 40 40    |
|      |                                                                                   | 3.2.4.2                                                                                                                         | Stereotype glyph[lessmuch] atpMixedString glyph[greatermuch] . . . . . . . . . .                                                             | 41       |
| 4    | XML Schema production rules                                                       | XML Schema production rules                                                                                                     | XML Schema production rules                                                                                                                  | 42       |
|      | 4.1                                                                               | Create model representation . . . . . . . . . . . . . . . . . .                                                                 | . . . .                                                                                                                                      | 42       |
|      |                                                                                   | 4.1.1                                                                                                                           | . . . .                                                                                                                                      | 44       |
|      |                                                                                   | . . Create xsd:schema . . . . . . . . . . . . . . . . . . . Create class representation . . . . . . . . . . . . . . . . . . . . | . . . .                                                                                                                                      | 44       |
|      | 4.2                                                                               | 4.2.1 Create xsd:group . . . . . . . . . . . . . . . . .                                                                        | . . . . . . .                                                                                                                                | 46       |
|      |                                                                                   | 4.2.2 Create xsd:attributeGroup . . . . . . . . . . . .                                                                         | . . . . . . . .                                                                                                                              | 48       |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000005_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

|         | 4.2.3                                                                                                                                   | Create xsd:complexType .                                                                                                                |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 4.4     | 4.2.4 Create xsd:complexType with simple content . . . . . . . .                                                                        | . . . . . . . . . . . . . . . . . . . 49 . 50                                                                                           |
|         | 4.2.5                                                                                                                                   | Create global xsd:element . . . . . . . . . . . . . . . . . . . 51                                                                      |
|         | 4.2.6                                                                                                                                   | Create enumeration of subtypes . . . . . . . . . . . . . . . . 52                                                                       |
|         | 4.2.7                                                                                                                                   | Create reference to XML predefined data type . . . . . . . . 52                                                                         |
|         | 4.2.8                                                                                                                                   | Create a custom simple type . . . . . . . . . . . . . . . . . . 53                                                                      |
|         | 4.2.9                                                                                                                                   | Create xsd:simpleType for enumeration . . . . . . . . . . . . 55                                                                        |
| 4.3     | Create composite property representation (mapping to XML attributes)                                                                    | 56                                                                                                                                      |
|         | 4.3.1 . . . .                                                                                                                           | Create xsd:attribute . . . . . . . . . . . . . . . . . . . 56                                                                           |
|         | Create composite property representation (mapping to XML elements)                                                                      | 57                                                                                                                                      |
|         | 4.4.1                                                                                                                                   | Create composite property representation (1111) . . . . . . 59                                                                          |
|         | 4.4.2                                                                                                                                   | Create composite property representation (1101) . . . . . . 62                                                                          |
|         | 4.4.3                                                                                                                                   | Create composite property representation (1100) . . . . . . 65                                                                          |
|         | 4.4.4                                                                                                                                   | Create composite property representation (1011) . . . . . . 67                                                                          |
|         | 4.4.5                                                                                                                                   | Create composite property representation (1000) . . . . . . 69                                                                          |
|         | 4.4.6                                                                                                                                   | Create composite property representation (1001) . . . . . . 70                                                                          |
|         | 4.4.7                                                                                                                                   | Create composite property representation (0111) . . . . . . 72                                                                          |
|         | 4.4.8                                                                                                                                   | Create composite property representation (0101) . . . . . . 74                                                                          |
|         | 4.4.9                                                                                                                                   | Create composite property representation (0100) . . . . . . 75                                                                          |
|         | 4.4.10                                                                                                                                  | Create composite property representation (0011) . . . . . . 77                                                                          |
|         | 4.4.11                                                                                                                                  | Create composite property representation (0001) . . . . . . 78                                                                          |
|         | 4.4.12                                                                                                                                  | Create composite property representation (0000) . . . . . . 79                                                                          |
| 4.5     | Create                                                                                                                                  | reference representation . . . . . . . . . . . . . . . . . . . . 80                                                                     |
|         | . .                                                                                                                                     | . .                                                                                                                                     |
|         | 4.5.1 Create reference property representation (1) .                                                                                    | . . . . . . . . 82                                                                                                                      |
|         | 4.5.2                                                                                                                                   | Create reference property representation (0) . . . . . . . . . 84                                                                       |
|         | 4.5.3                                                                                                                                   | Create a reference to attributes in foreign namespaces . . . 85                                                                         |
|         | AUTOSAR XML schema compliance                                                                                                           | AUTOSAR XML schema compliance                                                                                                           |
| A       | Specification Item History                                                                                                              | 87                                                                                                                                      |
| A.1 A.2 | Specification Item Mapping: Document migration from TR to TPS . . . 87 Specification Item History of this Document according to AUTOSAR | Specification Item Mapping: Document migration from TR to TPS . . . 87 Specification Item History of this Document according to AUTOSAR |
|         | A.2.1                                                                                                                                   | Added Traceables in R21-11 . . . . . . . . . . . . . . . . . . 88                                                                       |
|         | A.2.2                                                                                                                                   | Changed Traceables in R21-11 . . . . . . . . . . . . . . . . . 88                                                                       |
|         | A.2.3                                                                                                                                   | Deleted Traceables in R21-11 . . . . . . . . . . . . . . . . . 88                                                                       |
| A.3     | Specification Item History of this Document according to AUTOSAR R22-11 . . . . . . . . . . . . . . . . .                               | . . . . . . . . . . . . . . . . . . . 89                                                                                                |
|         | A.3.1                                                                                                                                   | Added Traceables in R22-11 . . . . . . . . . . . . . . .                                                                                |
|         | A.3.2                                                                                                                                   | . . . 89 Changed Traceables in R22-11 . . . . . . . . . . . . . . . . . 89                                                              |
|         | A.3.3                                                                                                                                   | Deleted Traceables in R22-11 . . . . . . . . . . . . . . . . . 89                                                                       |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000006_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## References

- [1] XML Schema 1.0 http://www.w3.org/TR/xmlschema-1
- [2] Meta Model AUTOSAR\_MMOD\_MetaModel
- [3] XML Metadata Interchange (XMI) Specification version 2.1 http://www.omg.org/cgi-bin/apps/doc?formal/05-09-01.pdf
- [4] XML Metadata Interchange (XMI) Specification version 1.2 http://www.omg.org/cgi-bin/apps/doc?formal/02-01-01.pdf
- [5] Unified Modeling Language: Superstructure, Version 2.0, OMG Available Specification, ptc/05-07-04 http://www.omg.org/cgi-bin/apps/doc?formal/05-07-04
- [6] Unified Modeling Language OCL, Version 2.0, OMG Available Specification, ptc/05-06-06 http://www.omg.org/cgi-bin/apps/doc?ptc/05-06-06.pdf
- [7] ARXML Serialization Rules

AUTOSAR\_TPS\_ARXMLSerializationRules

- [8] MSR-SW http://www.msr-wg.de/medoc/download/msrsw/v230/msrsw\_v230-eadocen/msrsw\_v2\_3\_0.sl-eadoc.pdf
- [9] XHTML

http://www.w3.org/TR/xhtml11/

- [10] Generic Structure Template

AUTOSAR\_TPS\_GenericStructureTemplate

- [11] Meta-Object Facility MOF, Version 2.0, OMG Available Specification, ptc/04-10-15 http://www.omg.org/cgi-bin/apps/doc?ptc/04-10-15.pdf

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000007_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

## 1 Introduction

The AUTOSAR meta-model describes all information entities which can be used to describe an AUTOSAR system. XML is chosen as a basis for the exchange of formal descriptions of AUTOSAR systems. This document describes how a W3C XML schema specification [1] compliant XML schema can be compiled out of the AUTOSAR meta-model [2]. Using the production rules a new XML schema can be generated automatically whenever the meta-model is updated. The schema production rules defined in this document exceed the configuration possibilities of comparable approaches like XMI [3][4] and enables the generic reproduction of a wide range of existing XML schemas out of well-structured UML models. The numbers in brackets you can find in this specification identify specification items.

Figure 1.1 describes the XML schema production rules in the overall context. The meta-levels of the AUTOSAR modeling approach are described on the left side of the image:

- The syntax and semantics of the language UML2.0 is described on the metameta-level (M3). The AUTOSAR template profile [2] defines, which parts of UML2.0 are allowed to be used in the AUTOSAR meta-model.
- The AUTOSAR meta-model [2] is a UML2.0 [5] model that defines the language for describing AUTOSAR systems. The AUTOSAR meta-model is a graphical representation of a template. UML2.0 class diagrams are used to describe the attributes and their interrelationships. Stereotypes and OCL [6] (object constraint language) are used for defining specific semantics and constraints.
- An AUTOSAR model is an instance of the AUTOSAR meta-model. The information contained in the AUTOSAR model can be anything that is representable according to the AUTOSAR meta-model.

The meta-levels of the XML language are described on the right side of Figure 1.1:

- The W3C XML schema specification [1] defines how a W3C XML schema can be defined.
- The AUTOSAR XML schema is a W3C XML schema that defines the language for exchanging AUTOSAR models. This XML schema is derived from the AUTOSAR meta-model by means of the rules defined in this document. The AUTOSAR XML schema defines the AUTOSAR data exchange format.
- An AUTOSAR XML description describes the XML representation of an AUTOSAR model. The AUTOSAR XML description can consist of several fragments (e.g. files). Each individual fragment must validate successfully against the AUTOSAR XML schema.

This document describes how the AUTOSAR meta-model is mapped to the AUTOSAR XML schema by means of the XML schema production rules .

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000008_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

The mapping between AUTOSAR User Models and AUTOSAR XML Descriptions is described in the ARXML Serialization Rules [7].

Figure 1.1: Context of XML schema production rules

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000009_991f184e0c4debf9ffeba9c012173212b5872b29bd776e325484d2103f330136.png)

This document is structured as follows:

- Chapter 1 (this chapter) describes the model XML schema production rules in the overall context of the AUTOSAR meta-model and the XML language.
- Chapter 2 describes the XML schema design principles. Some notes on the UML2.0 semantics of associations, attributes, references and properties are given first, followed by a discussion on the basic principles including aspects such as names of XML elements, transmitting incomplete data, linking, etc.
- Chapter 3 describes how the XML schema production rules can be parameterized by means of tagged values. Additionally a default configuration for mapping the AUTOSAR meta-model to the AUTOSAR XML schema is given.
- Chapter 4 describes the XML schema production rules in more detail. The relationship between the rules is illustrated graphically.

Note: This document contains examples for illustration of the XML schema production rules. Some examples are taken out of the AUTOSAR meta-model and simplified for better readability. Therefore these examples might not be in sync with the latest version of the AUTOSAR meta-model.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000010_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

## 2 XML Schema design principles

This chapter first describes some notes on XML schema and on UML2.0 semantics of the AUTOSAR meta-model and then gives a brief description on some basic principles, which include a short description of XML names, order of XML elements and linking.

## 2.1 Notes on UML2.0 semantics of the AUTOSAR meta-model

In UML2.0 [5] attributes and navigable association ends are represented as properties. Since the AUTOSAR Template Profile only supports associations with two association ends, attributes and associations can be considered as equivalent for the XML schema production rules. Therefore the XML schema production rules can concentrate on classes and properties.

The following four sections give more information on the UML2.0 semantics of these concepts. Each chapter contains a diagram which shows the concept in the UML graphical notation (upper half of the diagram) and how it is represented as an instance of the UML2.0 meta-model (lower part of the diagram).

Please note that in UML2.0 compositions and references are both described by means of associations. The only difference is the value of the attribute "aggregation" of the association ends. For a more detailed description of the UML2.0 semantics please refer to the UML2.0 superstructure specification [5].

In the following sections the value of the attribute "aggregation" of the navigable association end is shown in brackets behind the association.

In the following sections the term "Property" will always mean a primitive attribute of a class or the target end of an association that is either a reference (aggregation = none) or a composition (aggregation = composite).

## 2.1.1 Representation of association (aggregation = composite)

Figure 2.1 depicts how a composite association is represented by means of instances of the UML2.0 meta-model. The association end 'theC' is navigable from class A and is represented as a property that is owned by class 'A'. The association end that is not navigable is owned by the association.

The information represented by the anonymous association and the not navigable property is not relevant for the XML schema production rules: From the point of view of production rules there is not difference between composite association and an attribute (see also next section).

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000011_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

Figure 2.1: Representation of association (aggregation = composite)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000012_e176667b3f0515cc618521b573a9d09cb30411e635f7c4c4f070ad0abebc2a58.png)

## 2.1.2 Representation of attribute (aggregation = composite)

Figure 2.2 depicts how an attribute is represented by means of instances of the UML2.0 meta-model. The attribute 'theC' is represented as a property that is owned by class 'A'.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000013_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 2.2: Representation of attribute (aggregation = composite)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000014_4f284d17d9bfa75ad1e6b3f3f8ecf4849735af40ac55cd94d5f9ccd3211fc5c9.png)

## 2.1.3 Representation of associations (aggregation = none)

Figure 2.3 depicts how a reference (association with aggregation = none) is represented by means of instances of the UML2.0 meta-model. The association end 'theB' is navigable from class D and is represented as a property that is owned by class 'D'.

The information represented by the anonymous association and the not navigable property is not relevant for the XML schema production rules. From the point of view of the production rules there is no difference between a reference and an attribute with aggregation=none (see also next section). However, the AUTOSAR meta-model allows stereotypes for references. The special semantics are handled separately as described in subsection 3.2.3.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000015_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 2.3: Representation of association (aggregation = none)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000016_f95a15bdc93b261b4f3838f9c5a46f75b2280b865facd44dc4c6681b7813e2e2.png)

## 2.1.4 Representation of attributes (aggregation = none)

Figure 2.4 depicts how an attribute with aggregation = none is represented by means of instances of the UML2.0 meta-model. The attribute 'theB' is represented as a property that is owned by class 'D'.

## Notes:

- A property with 'aggregation = none' is represented by a "*" in the UML2.0 graphical representation (attribute: theB: B*[0..*]).
- According to the AUTOSAR Template Profile only attributes with aggregation=composite are allowed. However, the XML schema production rules cover those attributes since they do not add complexity: For the XML schema production rules attributes with aggregation=none (described in this section) are equivalent to associations with aggregation=none (described in subsection 2.1.3).

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000017_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 2.4: Representation of attribute (aggregation = none)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000018_eb776e186a8e038b7a78d715d20d9d5766cc62c80c2818f496feaa23252d90fc.png)

## 2.2 Notes on use of W3C XML schema

A W3C XML schema provides means by which a validating XML parser can validate the syntax and some of the semantics of an XML description.

XML validation can determine e.g.

- whether required XML elements are available,
- whether additional XML attributes or XML elements that are not allowed are used,
- or whether some values fit to a given regular expression.

Although some checking can be done, it is impossible to rely solely on XML validation to verify that the represented model satisfies all of a model's semantic constraints.

[TPS\_XMLSPR\_00054] W3C XML Schema Version 1.0 glyph[ceilingleft] The AUTOSAR XML Schema conforms to the W3C XML Schema Version 1.0 (see [1]). glyph[floorright] ()

The production rules described in this document make sure that for each class, attribute and association represented in the AUTOSAR meta-model a representation in the AUTOSAR XML schema exists. Additionally, they make sure that the mapping between the AUTOSAR meta-model and the AUTOSAR schema is unambiguous.

In other words:

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000019_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

- An instance of the AUTOSAR meta-model maps unambiguously to an AUTOSAR XML description and
- An AUTOSAR XML description that is valid with respect to the AUTOSAR XML schema maps unambiguously to an instance of the AUTOSAR metamodel.

This also holds for incomplete XML descriptions.

E.g.: The XML element ATOMIC-SOFTWARE-COMPONENT-TYPE always represents content that is described by the class AtomicSoftwareComponentType.

## 2.3 Handling Inheritance

[TPS\_XMLSPR\_00029] Inheritance in the AUTOSAR XML Schema glyph[ceilingleft] Inheritance in the AUTOSAR meta-model is mapped to XML schema by the following mechanisms:

- For each class in the AUTOSAR meta-model groups are created which contain the XML-elements and XML-attributes that represent the properties that are directly defined by the class. Classes without properties with xml.attribute=false will result in empty groups.
- Additionally an xsd:complexType representing the full content of the concrete class is created. The structure of this xsd:complexType is defined by referencing the group that defines the properties of the class itself and the xsd:groups that define the properties of the super-classes. The group representing the most general class (root of inheritance tree) is referenced first. The group representing the class itself is referenced last.

glyph[floorright] ()

This concept allows for using polymorphism on XML level: The most general properties can always be found at the beginning of an XML-element. The more specific properties are appended at the end of a description.

Additionally properties that are directly defined by a class are grouped together. (See section 2.7 for more details on the order of XML-elements and groups).

## 2.4 Generic Approach

The AUTOSAR XML schema production rules exceed the configuration possibilities of comparable approaches like XMI. This enables the generic reproduction of a wide range of existing XML formats such as MSR-SW [8] and XHTML [9].

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000020_bee5fd45ff6b43ed2546918ebf642b39536523170336574880d222dd64cebb6e.png)

## 2.5 XML element versus attribute

In accordance to the MSR-TR-CAP the production rules map all content related information to XML elements. This default rule can be overwritten by assigning the tagged value 'xml.attribute=true' to the respective property. If 'xml.attribute=true' then the property is translated to an XML-attribute. (See 3.1.2.1 for more details on this tagged value).

## 2.6 XML names

[TPS\_XMLSPR\_00030]XML Names glyph[ceilingleft] All XML-elements, XML-attributes, XML-groups and XML-types used in the AUTOSAR XML schema are written in upper-case letters. In order to increase the readability of the XML names, hyphens are inserted in the XML names which separate parts of the names.

This document refers to a name that is translated as described in this section as a XML-name .

Non-alphanumeric characters SHALL not be used in UML names.

Formally, the following algorithm describes the translation of the UML names to XML names:

1. Remove all non-alphanumeric characters from the UML name. If such characters exist, raise an error.
2. Split up the UML name from left to right into tokens. A new token starts whenever an uppercase letter or digit is found.

TestECUClass12ADC -&gt; [Test, E, C, U, Class, 1, 2, A, D, C]

3. Iterate through the list, beginning from the last element and join adjacent single uppercase letters and join adjacent digits.

E.g.:

[Test, E, C, U, Class, 1, 2, A, D, C] -&gt;

[Test, E, C, U, Class, 1, 2, A, DC] -&gt;

[Test, E, C, U, Class, 1, 2, ADC] -&gt;

[Test, E, C, U, Class, 12, ADC] -&gt;

[Test, E, CU, Class, 12, ADC] -&gt;

[Test, ECU, Class, 12, ADC]

4. Convert all tokens to uppercase:
5. Concatenate the tokens using a hyphen:

E.g.: [TEST, ECU, CLASS, 12, ADC]

E.g.: TEST-ECU-CLASS-12-ADC

glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000021_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

If the default mapping is not suitable, the XML name can be explicitly defined by specifying the tagged value 'xml.name' for the corresponding UML model element. In this case, the value of xml.name SHALL NOT be empty, only alphanumeric characters and hyphens SHALL be used as the value of xml.name, and the first and the last character of the value SHALL be alphanumeric.

[TPS\_XMLSPR\_00031] XML Name Plurals glyph[ceilingleft] A plural XML-name is created by appending an "S" to the singular XML-name. glyph[floorright] ()

If this rule is not suitable, then the plural XML-name can be explicitly defined by specifying the tagged value 'xml.namePlural' for the corresponding UML model element.

## Examples: XML names of elements, types, groups and attributes

The following table shows some examples of translations from meta-model names to names used in the XML schema:

Table 2.1: Examples for mapping of AUTOSAR meta-model names to XML names

| Name in AUTOSAR meta-model   | XML name                   |
|------------------------------|----------------------------|
| SystemConstraintTemplate     | SYSTEM-CONSTRAINT-TEMPLATE |
| ECUResourceTemplate          | ECU-RESOURCE-TEMPLATE      |
| HardwarePowerMode            | HARDWARE-POWER-MODE        |
| Min                          | MIN                        |
| TestECUClass12ADC            | TEST-ECU-CLASS-12-ADC      |
| Uuid                         | UUID                       |
| testECU                      | TEST-ECU                   |
| MlData1                      | ML-DATA-1                  |

## 2.7 Order of XML-elements

In order to decrease the complexity and to improve the performance of tools that read AUTOSAR XML descriptions a predictable order of XML-elements is defined. Additionally the order of XML-elements improves the human readability of XML descriptions.

## 2.7.1 Order of xml elements

[TPS\_XMLSPR\_00032] Order of XML elements glyph[ceilingleft] Properties owned by classes in the AUTOSAR meta-model are mapped to XML-elements. By default, the AUTOSAR XML schema defines a certain sequence on XML elements which follows an alphabetical ordering 1 . glyph[floorright] ()

1 The alphabetical ordering applies to the XML-names.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000022_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

This default rule can be overwritten by using the tagged value 'xml.sequenceOffset'. The value can be all integers between -999 to 999. The default value of xml.sequenceOffset is 0.

If offsetA is the offset of elementA and offsetB is the offset of elementB then:

```
offsetA < offsetB ⇒ elementA is listed before elementB
```

Elements with the same offset are ordered alphabetically.

## 2.7.2 Order of xml elements of derived uml:properties

Chapter 2.7.1 described the order of the XML elements without considering inheritance. In case of inheritance not only the XML elements that are generated out of the properties that are directly defined by a class need to be considered. Additionally the XML-elements defined by the super-classes are relevant.

[TPS\_XMLSPR\_00033] Order of XML elements with Inheritance glyph[ceilingleft] The XML elements that represent XML elements directly owned by a class are grouped together and ordered as described in [TPS\_XMLSPR\_00032]. The groups of XML elements are ordered as described by the pseudo code below:

```
// global variables int index = 1; Hashtable sequenceIndexTable = new Hashtable(); // method setSequenceIndex is invoked recursively void setSequenceIndex(Class class) { List directBaseClasses = getDirectBaseClasses(class); // if class has baseclasses If ( !directBaseClasses.isEmpty() ) { // split up set of baseclasses into two groups List classesWithSupertypeIdentifiable = getClassesWithSupertypeIdentifiable(directBaseClasses); List classesWithoutSupertypeIdentifiable = getClassesWithoutSupertypeIdentifiable(directBaseClasses); // sort each group as defined above sort(classesWithSupertypeIdentifiable); sort(classesWithoutSupertypeIdentifiable); // for all classes with supertype identifiable do for (int i=0; i<classesWithSupertypeIdentifiable ; i++) { setSequenceIndex(classesWithSupertypeIdentifiable[i]); } // for all classes without supertype identifiable do for (int i=0; i<classesWithoutSupertypeIdentifiable ; i++) { setSequenceIndex(classesWithoutSupertypeIdentifiable[i]); } } // end if // if sequence index is not already set, assign a new one.
```

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000023_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

```
If (sequenceIndexTable.contains(class)) { // the sequence is already set. This can result from diamond // inheritance return; } else { // the sequence index is not yet set sequenceIndexTable.put(class, index); index++; } } glyph[floorright] ()
```

Figure 2.5 shows an example of the ordering of XML elements within the XML schema. The numbers next to class Identifiable indicate the sequenceOffset of directly owned properties. The comments indicate the sequence of the groups of XML elements.

Figure 2.5: Order of XML elements

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000024_acb3318059713dfebf266d70d8800ac871b1fd34e9b71035dc79836e40e888e2.png)

First the attributes from Identifiable are mapped to the XML schema. After that the properties from PropertyContainer , PropertyEvaluator , ARElement , ComponentType and AtomicSoftwareComponentType are mapped.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000025_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

An xsd:group is created for all classes. The XML elements in each xsd:group are ordered as defined in section 2.7.1 (in this example all properties are mapped to XML elements):

- xsd:group for Identifiable :

```
<xsd:group name= "IDENTIFIABLE" > <xsd:sequence> <xsd:element name= "SHORT-NAME" type= "AR:IDENTIFIER" /> <xsd:element name= "LONG-NAME" type= "xsd:string" minOccurs= "0" /> <xsd:element name= "CATEGORY" type= "xsd:string" minOccurs= "0" /> <xsd:element name= "CHECKSUM" type= "xsd:string" minOccurs= "0" /> <xsd:element name= "TIMESTAMP" type= "xsd:string" minOccurs= "0" /> <xsd:element name= "UUID" type= "xsd:string" minOccurs= "0" /> </xsd:sequence> </xsd:group>
```

SHORT-NAME is listed first because it has the smallest sequenceOffset (-120). It is followed by LONG-NAME (sequenceOffset=-100). All other properties have a sequenceOffset=0 and are sorted in alphabetical order.

- xsd:group for PropertyContainer :
- xsd:group for ComponentType

```
<xsd:group name= "PROPERTY-CONTAINER" > <xsd:sequence> <xsd:element name= "PROPERTIES" minOccurs= "0" maxOccurs= unbounded" > ... </xsd:element> </xsd:sequence> </xsd:group>
```

```
<xsd:group name= "COMPONENT-TYPE" > <xsd:sequence> <xsd:element name= "PORTS" minOccurs= "0" maxOccurs= "unbounded" ... </xsd:element> </xsd:sequence> </xsd:group>
```

```
" : >
```

According to the rules for order of elements in case of inheritance these xsd:groups are composed together in the following order:

```
<xsd:complexType name= "ATOMIC-SOFTWARE-COMPONENT-TYPE" abstract= "false" mixed= "false" > <xsd:sequence> <xsd:group ref= "AR:IDENTIFIABLE" /> <xsd:group ref= "AR:PROPERTY-CONTAINER" /> <xsd:group ref= "AR:PROPERTY-EVALUATOR" /> <xsd:group ref= "AR:AR-ELEMENT" /> <xsd:group ref= "AR:COMPONENT-TYPE" /> <xsd:group ref= "AR:ATOMIC-SOFTWARE-COMPONENT-TYPE" /> </xsd:sequence> </xsd:complexType>
```

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000026_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## 2.8 Linking

[TPS\_XMLSPR\_00034] XML Representation of meta-class references glyph[ceilingleft] References between meta-classes are represented by XML-elements suffixed with &lt;...-REF&gt; or &lt;...-TREF&gt;. glyph[floorright] ()

For more details about the representation of associations in XML descriptions, please refer to Generic Structure Template [10].

## 2.9 Transmitting incomplete Data

[TPS\_XMLSPR\_00028] Optional XML elements glyph[ceilingleft] In order to allow the exchange of incomplete AUTOSAR descriptions, by default all XML elements are optional. glyph[floorright] ()

This default rule can be overwritten by marking a meta-model element with the tagged value 'xml.enforceMinimumMultiplicity=true'. In this case the lower value of the multiplicity will be used as minimum occurrence of an XML element in the AUTOSAR XML schema.

## 2.10 Identification of XML schema version in XML descriptions

[TPS\_XMLSPR\_00035] XML schema version glyph[ceilingleft] The version of the AUTOSAR release is encoded into the namespace of the AUTOSAR XML schema. The format of the namespace is defined by http://autosar.org/schema/r&lt;major&gt;.&lt;minor&gt;. glyph[floorright] ()

This allows for parallel use of different versions of AUTOSAR XML schema and AUTOSAR XML descriptions. E.g. the namespace of the AUTOSAR XML schema published with AUTOSAR release 4.0 is http://autosar.org/schema/r4.0.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000027_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## 3 Configuration of XML schema production

In order to reduce the complexity of the mapping rules and to increase the transparency of the mapping between meta-model classes with their attributes and associations on the one side, and XML-elements on the other side, the mapping rules do not directly operate on the AUTOSAR meta-model. Instead it is translated in two steps:

- Step1: Configuration of XML schema production.

In a first step the AUTOSAR meta-model is translated to a simplified intermediate model 1 . Content relevant information of the AUTOSAR meta-model is mapped to classes, properties, enumerations, primitive data types and tagged values. If not otherwise mentioned missing tagged values are set to their default value as described in section 3.1.1ff. Some more complex mappings are described in chapter 3.2.

- •
- Step 2: Schema production.

The schema production rules use the intermediate model as input. The rules are parameterized by the tagged values defined in Step 1. See chapter 4 for more details on the schema production rules.

## 3.1 Tailoring schema production

## 3.1.1 Overview

[TPS\_XMLSPR\_00036] Tailoring XML schema production glyph[ceilingleft] The tagged values that can be used for tailoring the mapping rules are described in table 3.1. glyph[floorright] ()

| Tag Name         | Value Type   | Default Value   | Applica- ble to           | Description                                                                                                                                                            |
|------------------|--------------|-----------------|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| extension- Point | Boolean      | False           | Class                     | If set to true, then the class is mapped as it would have subclasses. This allows for later adding subclasses without loosing compatibility to older XML descriptions. |
| xml.attribute    | Boolean      | False           | Property: Attributes only | If true, serializes the property as an XML attribute. By default all properties are mapped to XML elements.                                                            |

glyph[triangleinv]

1 The intermediate model only uses concepts which are available in EMOF [11].

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000028_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

| Tag Name                      | Value Type   | Default Value   | Applica- ble to                   | Description                                                                                                                                                                                                                                                                                                                                                                                                |
|-------------------------------|--------------|-----------------|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| xml. attributeRef             | Boolean      | False           | Property                          | If true, serializes the property as an XML attribute reference (e.g. <xsd:attribute ref="xml:space" >). The namespace is taken from the value of xml.nsPrefix, the value of xml.name must be a valid name in that namespace.                                                                                                                                                                               |
| xml. enforceMax- Multiplicity | Boolean      | True            | Property                          | If true, enforce maximum multiplicity; otherwise, it is "unbounded". By default xml.enforceMaxMultiplicity is true.                                                                                                                                                                                                                                                                                        |
| xml.enforce Min Multiplicity  | Boolean      | False           | Property                          | If true, enforce minimum multiplicity; otherwise, it is "0". In order to allow for transmitting partial information, the minimum multiplicity is not enforced by default.                                                                                                                                                                                                                                  |
| xml.glob- alElement           | Boolean      | False           | Class                             | If true, a global xsd:element is created for the tagged class. This xsd:element can be used as the root element of an instance of the schema. This tag needs to be explicitly defined in the AUTOSAR meta-model. Usually only the meta-class AUTOSAR is represented by a globally defined XML element.                                                                                                     |
| xml.mds.type                  | String       | Empty           | Class with stereotype «primitive» | This tag identifies the xsd:simpleType or xsd:complexType which represents the primitive data type in the meta-model. In contrast to the 'xml.xsd.customType' tag, this tagged value indicates a schema fragment that is predefined within the schema generator. Therefore types tagged by 'xml.mds.type' are not generated into the schema based on the tagged class within the model. glyph[triangleinv] |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000029_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

| Tag Name        | Value Type   | Default Value                                   | Applica- ble to          | Description                                                                                                                                                                                                                                       |
|-----------------|--------------|-------------------------------------------------|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                 |              |                                                 |                          | glyph[triangle] Hence using this tag requires knowledge of the schema generation process it has to be ensured that only types created within the generation process are referenced by this tag.                                                   |
| xml.name        | String       | See column "Descrip- tion"                      | Property, Class          | Provides the name of a schema fragment (element, attribute, group, etc.) that represents the role or class. If not explicitly defined in the AUTOSAR meta-model, then this value is calculated as explained in [TPS_XMLSPR_00030].                |
| xml. namePlural | String       | See column "Descrip- tion"                      | Property, Class          | Provides the plural name of a schema fragment (element, attribute, group, etc.) that represents the role or class. If not explicitly defined in the AUTOSAR meta-model, then this value is calculated as explained in [TPS_XMLSPR_00031].         |
| xml.nsPrefix    | String       | AR                                              | Package, Class, Property | By default all XML-elements are assigned to the namespace prefix "AR". If this namespace prefix is applied to a package then it is implicitly applied to all owned classes and packages not defining their own namespace.                         |
| xml.nsURI       | String       | http://au- tosar.org/ schema/ r<major>. <minor> | Package, Class           | By default all XML-elements are assigned to the namespace http:// autosar.org/schema/r<major>. <minor> If the namespace is applied to a package then it is implicitly applied to all owned classes and packages not defining their own namespace. |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000030_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

| Tag Name                  | Value Type   | Default Value              | Applica- ble to   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------------------------|--------------|----------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| xml.ordered               | Boolean      | True                       | Class             | If true, the order of XML elements representing the properties of a class is defined in a fixed order. If false, the order of XML elements representing the properties of a class is defined in arbitrary order. Additionally all XML-elements may occur several times. Please note that the tagged value 'xml.ordered' applies to the full XML representation of the class: All XML-elements are ordered regardless if they are inherited or not. |
| xml. roleElement          | Boolean      | See column "Descrip- tion" | Property          | If set to true, the xml.name of the role shows up as an XML-element. If not explicitly defined in the AUTOSAR meta-model, then the default rules as described in [TPS_XMLSPR_00056] are applied.                                                                                                                                                                                                                                                   |
| xml. roleWrap- perElement | Boolean      | See column "Descrip- tion" | Property          | If set to true, the xml.namePlural of the role shows up as an XML-element. This XML element is usually used to group several role elements or type elements. If not explicitly defined in the AUTOSAR meta-model, then the default rules as described in [TPS_XMLSPR_00056] are applied.                                                                                                                                                           |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000031_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

| Tag Name                  | Value Type   | Default Value                          | Applica- ble to            | Description                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------------------|--------------|----------------------------------------|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| xml.se- quenceOffset      | Integer      | 0                                      | Property, General- ization | The sequenceOffset is used to define the order of XML elements representing owned and derived properties. The range of sequenceOffset varies from -999 to 999. The elements with the smallest sequenceOffset are created first. Elements which have the same sequenceOffset are ordered alphabetically. If not explicitly defined in the AUTOSAR meta-model, then the xml.sequenceOffset is set to 0. |
| xml.text                  | Boolean      | False                                  | Class                      | If true, text is allowed between the XML elements representing the properties. By default no text is allowed between the properties. Please note that the tagged value 'xml.text' applies to the full XML representation of the class: Text may be written between all XML-elements, regardless if they are inherited or not.                                                                         |
| xml. typeElement          | Boolean      | See column "Descrip- tion"             | Property                   | If set to true, the xml.name of the type shows up as an XML-element. If not explicitly defined in the AUTOSAR meta-model, then the default rules as described in [TPS_XMLSPR_00056] are applied.                                                                                                                                                                                                      |
| xml. typeWrap- perElement | Boolean      | false, see also column "Descrip- tion" | Property                   | If set to true, the xml.namePlural of the type shows up as an XML-element. The type wrapper wraps several occurrences of the same type. If not explicitly defined in the AUTOSAR, then the default rules as described in [TPS_XMLSPR_00056] are applied.                                                                                                                                              |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000032_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

glyph[triangle]

Table 3.1: Description of tagged values that can be used for tailoring the mapping rules

| Tag Name            | Value Type   | Default Value   | Applica- ble to                   | Description                                                                                                                                                                                                                                                                            |
|---------------------|--------------|-----------------|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| xml.xsd. customType | String       | Empty           | Class with stereotype «primitive» | This tag is applicable to a «primitive». It specifies the name of the xsd:simpleType which represents the primitive type.                                                                                                                                                              |
| xml.xsd. maxLength  | Integer      | Empty           | Class with stereotype «primitive» | Length restriction for defining a custom primitive type based on a string type. xml.xsd.type must be string.                                                                                                                                                                           |
| xml.xsd. pattern    | String       | Empty           | Class with stereotype «primitive» | Regular expression, used as restriction for defining a custom primitive type based on a string type. xml.xsd.type must be string.                                                                                                                                                      |
| xml.xsd.type        | String       | Empty           | Class with stereotype «primitive» | This tag identifies the xsd:simpleType which represents the primitive data type in the meta-model. The value refers to a W3C XML schema data type. The value of the tagged value shall not contain the namespace of the W3C schema. E.g.: Instead of 'xsd:string' please use 'string'. |
| xml.xsd. whitespace | String       | Empty           | Class with stereotype «primitive» | Flag, whether whitespace in the value of the primitive type needs to be preserved. Valid values are {preserve, default}.                                                                                                                                                               |

## 3.1.2 Constraints on tags

Some tags are not allowed to be used in combination with other tags. These constraints are listed in the next two subchapters.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000033_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 3.1.2.1 Constraints on tags applied to properties

Table 3.2: Constraints on tags applied to properties

| Constraints on tags applied to properties   | xml.name   | xml.namePlural   | xml.roleElement   | xml.roleWrapperElement   | xml.typeElement   | xml.typeWrapperElement   | xml.attribute   | xml.enforceMaxMultiplicity   | xml.enforceMinMultiplicity   | xml.sequenceOffset   |
|---------------------------------------------|------------|------------------|-------------------|--------------------------|-------------------|--------------------------|-----------------|------------------------------|------------------------------|----------------------|
| xml.name                                    | /          |                  |                   |                          |                   |                          |                 |                              |                              |                      |
| xml.namePlural                              |            | /                |                   |                          |                   |                          |                 |                              |                              |                      |
| xml.roleElement                             |            |                  | /                 |                          |                   |                          | o               |                              |                              |                      |
| xml.roleWrap- perElement                    |            |                  |                   | /                        |                   |                          | o               |                              |                              |                      |
| xml.typeElement                             |            |                  |                   |                          | /                 |                          | o               |                              |                              |                      |
| xml.typeWrap- perElement                    |            |                  |                   |                          |                   | /                        | o               |                              |                              |                      |
| xml.attribute                               |            |                  | o                 | o                        | o                 | o                        | /               | o                            |                              | o                    |
| xml.enforceMax- Multiplicity                |            |                  |                   |                          |                   |                          | o               | /                            |                              |                      |
| xml.enforceMin- Multiplicity                |            |                  |                   |                          |                   |                          |                 |                              | /                            |                      |
| xml. sequenceOffset                         |            |                  |                   |                          |                   |                          | o               |                              |                              | /                    |

If the tagged value 'xml.attribute' is set to true, then an XML attribute is created for the respective property. The name of the XML attribute is defined by the tagged value 'xml.name'. If the lower value of the multiplicity of the property is bigger than 0 and 'xml.enforceMinMultiplicity' is set to true, then the 'use' of the XML attribute is set to 'required'. The tagged values 'xml.roleElement', 'xml.roleWrapperElement', 'xml.typeElement', 'xml.typeWrapperElement', 'xml.enforceMaxMultiplicity' and 'xml.sequenceOffset' are ignored if the tagged value 'xml.attribute' is set to 'true'.

Please note, that the tagged value 'xml.attribute' is only allowed if the upper multiplicity of the property is 1 and the type of the property is an enumeration or a primitive data type.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000034_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## 3.1.2.2 Constraints on tags applied to classes

Table 3.3: Constraints on tags applied to classes

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000035_1ebd6d8c93bc31180fb055223ea529cfb2802ec3b6e13b07aafb0a9bae835292.png)

| Constraints on tags applied to classes   | xml.name   | xml.namePlural   | xml.ordered   | xml.text   | xml.globalElement   | xml.xsd.type   | xml.mds.type   |
|------------------------------------------|------------|------------------|---------------|------------|---------------------|----------------|----------------|
| xml.name                                 | /          |                  |               |            |                     | o              | o              |
| xml.namePlural                           |            | /                |               |            |                     | o              | o              |
| xml.ordered                              |            |                  | /             |            |                     | o              | o              |
| xml.text                                 |            |                  |               | /          |                     | o              | o              |
| xml.globalElement                        |            |                  |               |            | /                   | o              | o              |
| xml.xsd.type                             | o          | o                | o             | o          | o                   | /              | o              |
| xml.mds.type                             | o          | o                | o             | o          | o                   | o              | /              |

The tagged values 'xml.xsd.type' and 'xml.mds.type' are used to specify a predefined data type which is defined in the W3C XML schema specification or in the Generic Structure Template [10]. If these tagged values are applied, then all other tagged values are ignored.

## 3.1.2.3 Constraints on values of xml.*Element tagged values

The following table depicts which combinations of values of the xml.*Element tags are allowed. The column usage defines that a combination is either preferred, alternative, "handle with care" or not allowed. The first two categories always lead to consistent, unambiguous XML schema. The "handle with care" category describes mapping rules which might lead to invalid XML schema. Those mapping rules are allowed in order to be able to support some MSR-TR-CAP concepts.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000036_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

|   xml.roleWrapperElement |   xml.roleElement |   xml.typeWrapperElement |   xml.typeElement | description                                                                                                                                                                                                                                     | Usage (P=preferred, A=alternative, H=handle with care, N=not allowed)   | used in standard    |
|--------------------------|-------------------|--------------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|---------------------|
|                        0 |                 0 |                        0 |                 0 | Handle with care: The resulting pattern will result in ambiguous XML schema                                                                                                                                                                     | H                                                                       | MSR                 |
|                        0 |                 0 |                        0 |                 1 | Handle with care: Role Information is missing - might lead to ambiguous XML schema if two roles have the same type                                                                                                                              | H                                                                       | MSR                 |
|                        0 |                 0 |                        1 |                 0 | Not allowed: typeWrapperElement without typeElement                                                                                                                                                                                             | N                                                                       |                     |
|                        0 |                 0 |                        1 |                 1 | Handle with care: Role Information is missing - might lead to ambiguous descriptions if two roles have the same type                                                                                                                            | H                                                                       | MSR                 |
|                        0 |                 1 |                        0 |                 0 | Preferred for properties without inheritance and upper multiplicity = 1, Handle with care if used with inheritance                                                                                                                              | P                                                                       | XMI2.0, XMI2.1, MSR |
|                        0 |                 1 |                        0 |                 1 | Preferred for properties with inheritance and upper multiplicity = 1.                                                                                                                                                                           | P                                                                       | XMI1.2              |
|                        0 |                 1 |                        1 |                 0 | Not allowed: typeWrapperElement without typeElement                                                                                                                                                                                             | N                                                                       |                     |
|                        0 |                 1 |                        1 |                 1 | Alternative solution for 0101 if the typeElements need to be wrapped by a typeWrapperElements.                                                                                                                                                  | A                                                                       | MSR                 |
|                        1 |                 0 |                        0 |                 0 | Handle with care: Type Element and Role Information is missing - might lead to ambiguous descriptions if used with upper multiplicity > 1 and/or inheritance. It is a kind of shortchut for polymorphism and applies to very specific usecases. | H                                                                       |                     |
|                        1 |                 0 |                        0 |                 1 | Preferred for properties with upper multiplicity > 1                                                                                                                                                                                            | P                                                                       | MSR                 |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000037_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

Table 3.4: Constraints on values of xml.*Element tagged values

|   xml.roleWrapperElement |   xml.roleElement |   xml.typeWrapperElement |   xml.typeElement | description                                                                                                          | Usage (P=preferred, A=alternative, H=handle with care, N=not allowed)   | used in standard   |
|--------------------------|-------------------|--------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|--------------------|
|                        1 |                 0 |                        1 |                 0 | Not allowed: typeWrapperElement without typeElement                                                                  | N                                                                       |                    |
|                        1 |                 0 |                        1 |                 1 | Alternative mapping for (1001) if the typeElements need to be wrapped by a typeWrapperElements.                      | A                                                                       | MSR                |
|                        1 |                 1 |                        0 |                 0 | alternative for properties without inheritance and upper multiplicity > 1, handle with care if used with inheritance | A                                                                       | MSR                |
|                        1 |                 1 |                        0 |                 1 | Alternative solution for properties with inheritance and upper multiplicity > 1 (1001)                               | A                                                                       | MSR                |
|                        1 |                 1 |                        1 |                 0 | Not allowed: typeWrapperElement without typeElement                                                                  | N                                                                       |                    |
|                        1 |                 1 |                        1 |                 1 | Alternative solution for (1001)                                                                                      | A                                                                       | MSR                |

## 3.2 Default configuration of XML schema production

This chapter describes how the XML schema production rules are configured for mapping the AUTOSAR meta-model to the AUTOSAR XML schema. Tagged values that are already defined in the AUTOSAR meta-model are not overwritten: The configuration rules defined in this chapter add missing tagged values. If the resulting combination of tagged values is invalid, an error needs to be indicated. The fault needs to be resolved by editing the tagged values in the AUTOSAR meta-model.

## 3.2.1 Configuration of multiplicities

[TPS\_XMLSPR\_00037] XML Configuration of multiplicities glyph[ceilingleft] The tagged values 'xml.enforceMinMultiplicity' and 'xml.enforceMaxMultiplicity' are set to the default values (see [TPS\_XMLSPR\_00036]) if not explicitly defined otherwise in the AUTOSAR

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000038_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

metamodel. Additionally, the multiplicities of all properties are updated according to the following rules:

- If 'xml.enforceMinMultiplicity = false', then set 'lower multiplicity' of property to 0.
- If 'xml.enforceMinMultiplicity = true', then no changes on 'lower multiplicity' of property.
- If 'xml.enforceMaxMultiplicity = false', then set 'upper multiplicity' of property to unbounded.
- If 'xml.enforceMaxMultiplicity = true', then no changes on 'upper multiplicity' of property.

glyph[floorright] ()

## 3.2.2 Mapping configuration for properties

Figure 3.1: Example meta-model

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000039_f1f8565fe1c71754d4aeb23cc04614ba37dfd351c7e193f3c9d1b2d8d37b9a09.png)

Five cases are distinguished when configuring the mapping of properties in the AUTOSAR meta-model:

1. [TPS\_XMLSPR\_00038] XML Configuration of properties (upper multiplicity 1, no subclasses) glyph[ceilingleft] Upper multiplicity of property = 1 and type of property has no subclasses:
- xml.roleWrapperElement = false Note: upper multiplicity of property = 1, no need for a wrapper
- xml.roleElement = true
- xml.typeWrapperElement = false Note: upper multiplicity of property = 1, no need for a wrapper
- xml.typeElement = false Note: the type can uniquely be derived from meta-model

Note: If the tagged value 'extensionPoint' is used for a class and set to true, then the class is mapped as it would have subclasses. This allows for later adding

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000040_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

subclasses without loosing backwards compatibility to older XML descriptions. In this case the "*Element" tagged values are set according to case 3. glyph[floorright] ()

The property 'theC' in Figure 3.1 depicts this case.

2. [TPS\_XMLSPR\_00039] XML Configuration of properties (upper multiplicity greater than 1, no subclasses) glyph[ceilingleft] Upper multiplicity of property &gt; 1 and type of property has no subclasses:
- xml.roleWrapperElement = true Note: upper multiplicity of property &gt; 1, according to MSR-TR-CAP wrapper required
- xml.roleElement = false Note: property can be determined by the roleWrapperElement, no need for

an additional roleElement

- xml.typeWrapperElement = false Note: roleWrapperElement is true, no additional wrapper required
- xml.typeElement = true Note: the content model of each type which occurs more than once needs to be encapsulated in an XML-element. Either the roleElement or the typeElement can be chosen. We chose the typeElement since the resulting schema allows for adding subclasses to the type of the property. (see also case 4)

glyph[floorright] ()

3. [TPS\_XMLSPR\_00040] XML Configuration of properties (upper multiplicity 1, with subclasses) glyph[ceilingleft] Upper multiplicity of property = 1 and type of property has subclasses:
- xml.roleWrapperElement = false Note: upper multiplicity of property = 1, no need for a wrapper
- xml.roleElement = true
- xml.typeWrapperElement = false Note: upper multiplicity of property = 1, no need for a wrapper
5. •
6. xml.typeElement = true Note: If no type information is given, it is not always possible to uniquely map an element in an XML description to an instance of the meta-model.

glyph[floorright] ()

4. [TPS\_XMLSPR\_00041] XML Configuration of properties (upper multiplicity greater than 1, with subclasses) glyph[ceilingleft] Upper multiplicity of property &gt; 1 and type of property has subclasses:
- xml.roleWrapperElement = true

Note: upper multiplicity of property &gt; 1, according to MSR-TR-CAP wrapper required

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000041_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

- xml.roleElement = false Note: property can be determined by the roleWrapperElement, no need for an additional roleElement
- xml.typeWrapperElement = false Note: roleWrapperElement is true, no additional wrapper required
- xml.typeElement = true Note: If no type information is given, it is not always possible to uniquely map an element in an XML description to an instance of the meta-model. glyph[floorright] ()

The property 'theB' in Figure 3.1 depicts this case.

5. [TPS\_XMLSPR\_00042] XML Configuration of properties (upper multiplicity greater than 1, primitive type or enum or association) glyph[ceilingleft] Upper multiplicity of property &gt; 1 and type of property is primitive or enum or association:
- xml.roleWrapperElement = true Note: upper multiplicity of property &gt; 1, according to MSR-TR-CAP wrapper required
- xml.roleElement = true
- xml.typeWrapperElement = false Note: roleWrapperElement is true, no additional wrapper required
- xml.typeElement = false Note: the content model of each type which occurs more than once needs to be encapsulated in an XML-element. Either the roleElement or the typeElement can be chosen. For Primitives, we chose the roleElement since the MetaModel does not use subclassing for primitives.

glyph[floorright]

()

Tagged values 'xml.*Element' that are already defined in the AUTOSAR meta-model are not overwritten. Therefore the mapping to XML can individually be configured if the default mappings are not sufficient.

[TPS\_XMLSPR\_00056] Default settings for the XML Configuration of properties glyph[ceilingleft] The default settings for the XML Configuration of properties in production of the AUTOSAR XML schema are summarized in Table 3.5. glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000042_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Table 3.5: Overview of XML Schema Production Defaults

|                        | Case               | Case                     | Case             | Default configuration of Schema   | Default configuration of Schema   | Default configuration of Schema   | Default configuration of Schema   | Default configuration of Schema        | Default configuration of Schema   |                                                     |
|------------------------|--------------------|--------------------------|------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|----------------------------------------|-----------------------------------|-----------------------------------------------------|
| applicable for AUTOSAR | Upper Multiplicity | Target is Abstract Class | Kind of Property | xml.RoleWrapperElement            | xml.roleElement                   | xml.typeWrapperElement            | xml.typeElement                   | Wrapper name (usually xml. namePlural) | Inner name (usually xml.name)     | Comment                                             |
| yes                    | =1                 | no                       | Composi- tion    | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}                            |                                                     |
| yes                    | =1                 | no                       | Reference        | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}Ref                         |                                                     |
| yes                    | =1                 | no                       | InstanceRef      | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}Iref                        |                                                     |
| yes                    | =1                 | no                       | IsOfType         | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}Tref                        |                                                     |
| yes                    | =1                 | no                       | Attribute        | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}                            |                                                     |
| yes                    | =1                 | yes                      | Composi- tion    | 0                                 | 1                                 | 0                                 | 1                                 | {role}                                 | {type}                            |                                                     |
| yes                    | =1                 | yes                      | Reference        | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}Ref                         | Subclassing is repre- sented in dest                |
| yes                    | =1                 | yes                      | InstanceRef      | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}Iref                        | Subclassing is repre- sented in dest of atpTar- get |
| yes                    | =1                 | yes                      | IsOfType         | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}Tref                        | Subclassing is repre- sented in dest                |
| no                     | =1                 | yes                      | Attribute        | 0                                 | 1                                 | 0                                 | 0                                 |                                        | {role}                            |                                                     |
| yes                    | >1                 | no                       | Composi- tion    | 1                                 | 0                                 | 0                                 | 1                                 | {role}s                                | {type}                            |                                                     |
| yes                    | >1                 | no                       | Reference        | 1                                 | 1                                 | 0                                 | 0                                 | {role}Refs                             | {role}Ref                         |                                                     |
| yes                    | >1                 | no                       | InstanceRef      | 1                                 | 1                                 | 0                                 | 0                                 | {role}Irefs                            | {role}Iref                        |                                                     |
| no                     | >1                 | no                       | IsOfType         | 1                                 | 1                                 | 0                                 | 0                                 | {role}Trefs                            | {role}Tref                        |                                                     |
| yes                    | >1                 | no                       | Attribute        | 1                                 | 1                                 | 0                                 | 0                                 | {role}s                                | {role}                            |                                                     |
| yes                    | >1                 | yes                      | Composi- tion    | 1                                 | 0                                 | 0                                 | 1                                 | {role}s                                | {type}                            |                                                     |
| yes                    | >1                 | yes                      | Reference        | 1                                 | 1                                 | 0                                 | 0                                 | {role}Refs                             | {role}Ref                         | Subclassing is repre- sented in dest                |
| yes                    | >1                 | yes                      | InstanceRef      | 1                                 | 1                                 | 0                                 | 0                                 | {role}Irefs                            | {role}Iref                        | Subclassing is repre- sented in dest of atpTar- get |
| no                     | >1                 | yes                      | IsOfType         | 1                                 | 1                                 | 0                                 | 0                                 | {role}Trefs                            | {role}Tref                        | Subclassing is repre- sented in dest                |
| no                     | >1                 | yes                      | Attribute        | 1                                 | 1                                 | 0                                 | 0                                 | {role}s                                | {role}                            |                                                     |

## 3.2.3 Mapping configuration for references

In addition to the configuration defined in the previous section the following configuration is applied to references (association with aggregation = none).

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000043_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 3.2.3.1 References without stereotypes

[TPS\_XMLSPR\_00043] XML Configuration of references without stereotype glyph[ceilingleft] For references we basically distinguish the following two cases:

1. Upper multiplicity of reference = 1
- Xml.RoleWrapperElement = false
- xml.roleElememt = true
- xml.typeWrapperElement = false
- xml.typeElement = false
2. Upper Multiplicity of reference &gt; 1
- Xml.RoleWrapperElement = true
- xml.roleElememt = true
- xml.typeWrapperElement = false
- xml.typeElement = false

Furthermore 'xml.name' of properties representing the navigable association end of references is set to the default 'xml.name' appended by "-REF" (the default 'xml.name' is defined in [TPS\_XMLSPR\_00030]). The 'xml.namePlural' is set to the default 'xml.name' appended by "-REFS". glyph[floorright] ()

## 3.2.3.2 Instance references

The AUTOSAR Template UML Profile requires that all details of instance references are properly modeled in the AUTOSAR meta-model.

[TPS\_XMLSPR\_00044] XML Configuration of instance references glyph[ceilingleft] The following tagged values are applied:

- Composite reference between the source of the instance reference and the metaclass which contains the references to the context(s) and the target:
- -xml.name = xml-name suffixed by '-IREF'
- -xml.namePlural = xml-name suffixed by '-IREFS'
- -xml.roleElement = true
- -xml.typeWrapperElement = false
- -xml.typeElement = false
- instanceRef meta-class:

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000044_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

- -xml.name = xml-name suffixed by "-IREF". Additionally the "\_" is replaced by "--" in order to guarantee the uniqueness of the xml name.
- reference from instanceRef meta-class to the target (the reference to the target is mandatory):
- -xml.enforceMinMultiplicity = false (Consequently, this should be set to true as an InstanceRef shall always point to a target. However, not to break backward-compatibility this has to remain false.)
- -xml.enforceMaxMultiplicity = true
- -xml.sequenceOffset = 9999 (the target is the last element in the list of references)
- references from instanceRef meta-class to contexts. For each context reference:
- -xml.enforceMinMultiplicity = false (references to the contexts may be added later)
- -xml.enforceMaxMultiplicity = true
- -xml.roleWrapperElement = false
- -xml.roleElement = true
- -xml.typeElement = false
- -xml.typeWrapperElement = false

glyph[floorright] ()

## Example

Figure 3.2 shows an example of a detailed representation of an instance reference in the AUTOSAR meta-model.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000045_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 3.2: Example of an instanceRef association

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000046_08884c8da7430e289a5e553884bc260350158b0c348a5df081c79db777b70164.png)

The following XML snippet shows how this instance reference is represented in the XML schema:

```
<! -- complex type for class InstanceRefs::ComponentInCompositionInstanceRef --> <xsd:complexType name= "COMPONENT-IN-COMPOSITION-INSTANCE-REF" abstract= " false" mixed= "false" > <xsd:annotation> <xsd:documentation> The ComponentInCompositionInstanceRef points to a concrete SwComponentPrototype within a CompositionSwComponentType. </ xsd:documentation> <xsd:appinfo source= "tags" > mmt.qualifiedName=" ComponentInCompositionInstanceRef" </xsd:appinfo> <xsd:appinfo source= "stereotypes" > atpObject,instanceRef </xsd:appinfo> </xsd:annotation> <xsd:sequence> <xsd:group ref= "AR:AR-OBJECT" /> <xsd:group ref= "AR:ATP-INSTANCE-REF" /> <xsd:group ref= "AR:COMPONENT-IN-COMPOSITION-INSTANCE-REF" /> </xsd:sequence> <xsd:attributeGroup ref= "AR:AR-OBJECT" />
```

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000047_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

```
</xsd:complexType> <! -- element group for class InstanceRefs::ComponentInSystemInstanceRef --> <xsd:group name= "COMPONENT-IN-SYSTEM-INSTANCE-REF" > <xsd:annotation> <xsd:appinfo source= "tags" > mmt.qualifiedName=" ComponentInSystemInstanceRef" </xsd:appinfo> <xsd:appinfo source= "stereotypes" > atpObject,instanceRef </xsd:appinfo> </xsd:annotation> <xsd:sequence> <! -- Association <<atpDerived> >base skipped --> <xsd:element name= "CONTEXT-COMPOSITION-REF" minOccurs= "0" > <xsd:annotation> <xsd:appinfo source= "tags" > mmt.qualifiedName=" ComponentInSystemInstanceRef.contextComposition";pureMM. maxOccurs="1";pureMM.minOccurs="0";xml.sequenceOffset="20" </ xsd:appinfo> </xsd:annotation> <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "AR:ROOT-SW-COMPOSITIONPROTOTYPE--SUBTYPES-ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType> </xsd:element> <xsd:element name= "CONTEXT-COMPONENT-REF" minOccurs= "0" maxOccurs= " unbounded" > <xsd:annotation> <xsd:appinfo source= "tags" > mmt.qualifiedName=" ComponentInSystemInstanceRef.contextComponent";pureMM.maxOccurs= "-1";pureMM.minOccurs="0";xml.sequenceOffset="30" </xsd:appinfo> </xsd:annotation> <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "AR:SW-COMPONENT-PROTOTYPE-SUBTYPES-ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType> </xsd:element> <xsd:element name= "TARGET-COMPONENT-REF" minOccurs= "0" > <xsd:annotation> <xsd:appinfo source= "tags" > mmt.qualifiedName=" ComponentInSystemInstanceRef.targetComponent";pureMM.maxOccurs=" 1";pureMM.minOccurs="1";xml.sequenceOffset="40" </xsd:appinfo> </xsd:annotation> <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "AR:SW-COMPONENT-PROTOTYPE-SUBTYPES-ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType>
```

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000048_0f2308410d77ef8ad29e1751fb2435866b39aa4b00eb55e6f5781355206b1daf.png)

&lt;/xsd:element&gt; &lt;/xsd:sequence&gt; &lt;/xsd:group&gt; An example instanceRef looks like:

```
<...> <COMPONENT-IREFS> <COMPONENT-IREF> <CONTEXT-COMPOSITION-REF DEST= "ROOT-SW-COMPOSITION-PROTOTYPE" > / theSystem/aVehicle </CONTEXT-COMPOSITION-REF> <CONTEXT-COMPONENT-REF DEST= "SW-COMPONENT-PROTOTYPE" > /vendor/ theEngine </CONTEXT-COMPONENT-REF> <TARGET-COMPONENT-REF DEST= "SW-COMPONENT-PROTOTYPE" > /theEngineVendor/ engineSpeedDetermination </TARGET-COMPONENT-REF> </COMPONENT-IREF> </COMPONENT-IREFS> </...>
```

## 3.2.3.3 References with stereotype glyph[lessmuch] isOfType glyph[greatermuch]

[TPS\_XMLSPR\_00045] XML Configuration of type references glyph[ceilingleft] If the stereotype glyph[lessmuch] isOfType glyph[greatermuch] is applied to an association in the AUTOSAR meta-model then the tagged value 'xml.name' of the navigable association end is set to the default xml.name appended by "-TREF". According to the AUTOSAR Template Profile, the upper multiplicity of an association with stereotype glyph[lessmuch] isOfType glyph[greatermuch] is limited to 1. Therefore no multiplicity wrapper is required and no xml.namePlural needs to be defined. glyph[floorright] ()

## 3.2.4 Stereotypes applied to classes

## 3.2.4.1 Stereotype glyph[lessmuch] atpMixed glyph[greatermuch]

If the stereotype glyph[lessmuch] atpMixed glyph[greatermuch] is applied to a class in the AUTOSAR meta-model then the properties are represented by XML elements in arbitrary order and unbounded multiplicity. This only applies to properties that are not explicitly mapped to attributes by setting the 'xml.attribute' tag to 'true'.

[TPS\_XMLSPR\_00046] XML Configuration of classes with glyph[lessmuch] atpMixed glyph[greatermuch] glyph[ceilingleft] The following values are applied to classes with stereotype glyph[lessmuch] atpMixed glyph[greatermuch] (other values specified in the meta-model are ignored):

- Values of the stereotyped meta-class:
- -xml.ordered=false
- -xml.text=false
- Values of the properties of the stereotyped meta-class:
- -upper multiplicity = unbounded

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000049_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

- -lower multiplicity = 0
- -xml.roleWrapperElement = false
- -xml.roleElement = true
- -xml.typeWrapperElement = false
- -xml.typeElement = true (if the type of the property has concrete subclasses), false (otherwise)

glyph[floorright] ()

## 3.2.4.2 Stereotype glyph[lessmuch] atpMixedString glyph[greatermuch]

If the stereotype glyph[lessmuch] atpMixedString glyph[greatermuch] is applied to a class in the AUTOSAR metamodel then the properties may be represented by XML elements in arbitrary order and unbounded multiplicity. In this case the tagged value 'xml.ordered' is set to false and the tagged value 'xml.text' is set to true. See chapter 3.1.1 for more details on the scope of the tagged value 'xml.text'. No wrappers are created for the properties. Additionally, the XML elements may have text in-between.

[TPS\_XMLSPR\_00047] XML Configuration of classes with glyph[lessmuch] atpMixedString glyph[greatermuch] glyph[ceilingleft] The following values are applied to classes with stereotype glyph[lessmuch] atpMixedString glyph[greatermuch] (other values specified in the meta-model are ignored):

- Values of the stereotyped meta-class:
- -xml.ordered=false
- -xml.text=true
- Values of the properties of the stereotyped meta-class:
- -upper multiplicity = unbounded
- -lower multiplicity = 0
- -xml.roleWrapperElement = false
- -xml.roleElement = true
- -xml.typeWrapperElement = false
- -xml.typeElement = true (if the type of the property has concrete subclasses), false (otherwise)

glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000050_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 4 XML Schema production rules

The following sections describe the mapping rules for an automatic generation of the AUTOSAR XML schema out of the intermediate meta-model. Please note that in the intermediate meta-model all tagged values and multiplicities are set as defined in chapter 3.

Each rule is described by the following information:

- Applies to:

The meta-meta-model (UML2.0) element the rule applies to

- Precondition:

The rule can only be applied if the precondition evaluates to true

## · Target pattern:

The target pattern describes how the respective meta-model element is mapped to XML schema. Values that need to be read out of the AUTOSAR meta-model are denoted by script tags "&lt;%" and "%&gt;": e.g.: &lt;%=my variable %&gt;.

## · Description:

The description explains the target pattern and how it can be parameterized.

- UML example, XML schema example and XML instance example:

These examples illustrate the application of the rule.

## 4.1 Create model representation

Figure 4.1 depicts how a model is mapped to a XML schema. The header of the schema is created first, followed by XML representations for each class. After that the predefined data types and the footer of the schema are created.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000051_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

Figure 4.1: Model representation

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000052_736bf5e204c3610fc8e3ba5d2a755f73309badf0232eae76a39ab52abf5ed0fb.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000053_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 4.1.1 Create xsd:schema

## [TPS\_XMLSPR\_00000] XML Schema production rule: xsd:schema

glyph[ceilingleft]

| Applies to            | Package                                                                                                                                                                                                                                                                                                                                                                                                  |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition          | n/a                                                                                                                                                                                                                                                                                                                                                                                                      |
| Target pattern        | <xsd:schema xmlns:<%=xmlNsPrefix%> ="<%=xmlNsUri%>" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="<%=xmlNsUri%>" elementFormDefault="qualified" attributeFormDefault="unqualified"> <xsd:import namespace= "http://www.w3.org/XML/1998/ namespace" schemaLocation= "http://www.w3.org/2001/03/xml .xsd" /> <% for all classes { %> <% call class representation %> <% } %> </xsd:schema> |
| Description:          | This rule creates the header and footer of the XML schema. By default xmlNsPrefix is set to "AR" and the xmlNsUri is set to http://autosar.org/schema/r<realease_number>. The body of the XML schema is composed of a namespace import of the XML namespace and representations for each class (including their properties).                                                                             |
| XML schema example:   | <xsd:schema xmlns:AR= "http://autosar.org/schema/r4.0" xmlns:xsd= "http://www.w3.org/2001/XMLSchema" targetNamespace= "http://autosar.org/schema/r4.0" elementFormDefault= "qualified" attributeFormDefault= " unqualified" > ... </xsd:schema>                                                                                                                                                          |
| XML instance example: | <... xmlns= "http://autosar.org/schema/r4.0" xmlns:xsi= " http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation= "http://autosar.org/schema/r4.0 autosar.xsd" > ... </...>                                                                                                                                                                                                                       |

glyph[floorright] ()

## 4.2 Create class representation

## Figure 4.2 depicts XML schema fragments created for each class:

- If the stereotype glyph[lessmuch] enumeration glyph[greatermuch] is applied, then the class is mapped to an xsd:enumeration [TPS\_XMLSPR\_00007].

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000054_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

- If the stereotype glyph[lessmuch] primitive glyph[greatermuch] is applied, then the data type denoted by the tagged value 'xml.mds.type' or 'xml.xsd.type' are used to represent the class within the schema [TPS\_XMLSPR\_00006].
- Otherwise:
- -If the class owns properties with 'xml.attribute=true' then an xsd:attributeGroup is created [TPS\_XMLSPR\_00002].
- -Additionally if the class owns properties with 'xml.attribute=false' then an xsd:group is created [TPS\_XMLSPR\_00001].
- -Additionally if the class is not abstract then an xsd:complexType is created [TPS\_XMLSPR\_00003]. If the tagged value 'xml.globalElement' is set to true, then a global XML element declaration is created.
- -Additionally if the uml:class is referenced then an xsd:simpleType that represents the lists possible concrete instances of the uml:class [TPS\_XMLSPR\_00025].

Figure 4.2: Class representation

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000055_293b2cef3b5847b7469b762c3d554b2c74fdb5c7b196ef1f3a1da31e46e51e96.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000056_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## 4.2.1 Create xsd:group

## [TPS\_XMLSPR\_00001] XML Schema production rule: xsd:group glyph[ceilingleft]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000057_e2aabdecb0763f195b5d2f02ceedb8f2886a00ac651329dd41c811d6b16ace97.png)

| Applies to     | Class without stereotype glyph[lessmuch] enumeration glyph[greatermuch] or stereotype glyph[lessmuch] primitive glyph[greatermuch]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition   | NOT ( isAbstract=false AND number of (owned and derived) properties which are not mapped to an xml attribute = 1 AND type of property that is not mapped to xml attribute is glyph[lessmuch] primitive glyph[greatermuch] or glyph[lessmuch] enumeration glyph[greatermuch] AND upper multiplicity of property that is not mapped to xml attribute is 1 AND xml.*Element tagged values of property that is not mapped to xml attribute is false )                                                                                                                                                                              |
| Target pattern | <xsd:group name= "<%=xmlName%>" > <% if ( ordered ) { %> <xsd:sequence> <% } else { %> <xsd:choice> <xsd:choice maxOccurs= "unbounded" minOccurs= "0" > <% } // end if %> <% for all properties { <% call rule TPS_XMLSPR_00008 &#124; TPS_XMLSPR_00009 &#124; TPS_XMLSPR_00023 &#124; TPS_XMLSPR_00022 &#124; TPS_XMLSPR_00010 &#124; TPS_XMLSPR_00011 &#124; TPS_XMLSPR_00012 &#124; TPS_XMLSPR_00013 &#124; TPS_XMLSPR_00014 &#124; TPS_XMLSPR_00015 &#124; TPS_XMLSPR_00016 &#124; TPS_XMLSPR_00055 %> } // end for %> <% if ( ordered ) { %> </xsd:sequence> <% } else { %> </xsd:choice> </xsd:choice> <% } // end if %> |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000058_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

| Description:          | If the class is abstract or owns at least one property with ' xml.attribute=false ' the condition for an xsd:complexType with simple content is not met (see [TPS_XMLSPR_00024]), then a xsd:group is created. The name of the xsd:group maps to the XML-name of the class. The XML elements nested in the xsd:sequence are ordered as defined in [TPS_XMLSPR_00032]. If the tagged value ' xml.ordered=true ' is set then the contents are listed in an xsd:sequence. Otherwise they are listed within an xsd:choice. If there are no child elements of the class (i.e. all children have ' xml.attribute=false ' or are glyph[lessmuch] atpAbstract glyph[greatermuch] or glyph[lessmuch] atpDerived glyph[greatermuch] ), an empty xsd:sequence is generated. The XML-elements representing the properties are created by rules [TPS_XMLSPR_00008], [TPS_XMLSPR_00009], [TPS_XMLSPR_00023], [TPS_XMLSPR_00022], [TPS_XMLSPR_00010], [TPS_XMLSPR_00011], [TPS_XMLSPR_00012], [TPS_XMLSPR_00013], [TPS_XMLSPR_00014], [TPS_XMLSPR_00015], [TPS_XMLSPR_00016], [TPS_XMLSPR_00055]   |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML schema example:   | <xsd:group name= "IDENTIFIABLE" > <xsd:sequence> <! -- property representations created by rules TPS_XMLSPR_00008, TPS_XMLSPR_00009, TPS_XMLSPR_00023 , TPS_XMLSPR_00022, TPS_XMLSPR_00010, TPS_XMLSPR_00011, TPS_XMLSPR_00012, TPS_XMLSPR_00013 , TPS_XMLSPR_00014, TPS_XMLSPR_00015, TPS_XMLSPR_00016, TPS_XMLSPR_00055 -- > <xsd:element name= "SHORT-NAME" type= "AR:IDENTIFIER" minOccurs= "1" maxOccurs= "1" > <xsd:element name= "LONG-NAME" type= "xsd:string" minOccurs= "0" maxOccurs= "1" > <xsd:element name= "CATEGORY" type= "xsd:string" minOccurs= "0" maxOccurs= "1" > <! -- end property representations created by rules -- > </xsd:sequence> </xsd:group>                                                                                                                                                                                                                                                                                                                                                                                                       |
| XML instance example: | <...> <SHORT-NAME> theShortName </SHORT-NAME> <LONG-NAME> theLongtName </LONG-NAME> <CATEGORY> theCategory </ CATEGORY > </...>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

glyph[floorright] ()

Figure 4.3: UML example - Create xsd:group

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000059_92cc139acd47d57bd3c5cd7e7ef2cc7991f891f2c704cfe0855c6dedf47df2c8.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000060_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## 4.2.2 Create xsd:attributeGroup

## [TPS\_XMLSPR\_00002] XML Schema production rule: xsd:attributeGroup glyph[ceilingleft]

| Applies to            | Class without stereotype glyph[lessmuch] enumeration glyph[greatermuch]                                                                                                                                                |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition          | Exists properties with "xml.attribute=true"                                                                                                                                                                            |
| Target pattern        | <xsd:attributeGroup name= "<%=xmlName%>" > <% for all properties represented as XML attributes { <% call rule TPS_XMLSPR_00019 %> } %> </xsd:attributeGroup>                                                           |
| Description:          | If at least one property is marked by the tagged value 'xml.attribute=true', then a xsd:attributeGroup is created. The name of the xsd:attributeGroup is defined by the XML-name of the class which owns the property. |
| XML schema example:   | <xsd:attributeGroup name= "IDENTIFIABLE" > <! --attributes defined by rule TPS_XMLSPR_00019 -- > </xsd:attributeGroup>                                                                                                 |
| XML instance example: | n/a                                                                                                                                                                                                                    |

glyph[floorright] ()

Figure 4.4: UML example - Create xsd:attributeGroup

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000061_a2f7d0adb429983a52995dc68da24dcf0118f9a038e72fe624d03481fb61e53f.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000062_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## 4.2.3 Create xsd:complexType

## [TPS\_XMLSPR\_00003] XML Schema production rule: xsd:complexType glyph[ceilingleft]

| Applies to            | Class without stereotype glyph[lessmuch] enumeration glyph[greatermuch] or stereotype glyph[lessmuch] primitive glyph[greatermuch]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition          | isAbstract=false                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Target pattern        | <xsd:complexType name= "<%=xmlName%>" mixed= "<%=xmlText%>" > <% if ( ordered ) { %> <xsd:sequence> <% } else { %> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <% } <% for (myclass in {class and all baseclasses}) { %> <xsd:group ref= "<%=baseclassNsPrefix%>:<%= myclassXmlName%>" /> <% } %> <% if ( ordered ) { %> </xsd:sequence> <% } else { %> </xsd:choice> <% } %> <% for (class and all baseclasses) { %> <xsd:attributeGroup ref= "<%=baseclassNsPrefix%>:<%= baseclassXmlName%>" /> <% } // for (class and all baseclasses) %> </xsd:complexType>                                                                                                                                           |
| Description:          | If the class is not abstract then a xsd:complexType is created. The name of the xsd:complexType is defined by the XML-name of the class. The created xsd:complexType doesn't directly define XML representations of properties. Instead it refers to the xsd:groups and xsd:attributeGroups which have been created for the class and all super-classes (see rule [TPS_XMLSPR_00001] and [TPS_XMLSPR_00002] ). The groups are ordered as defined in [TPS_XMLSPR_00033]. If the tagged value ' xml.ordered=true ' is set then the xsd:groups are listed in a xsd:sequence. Otherwise they are listed within a xsd:choice. If ' xml.text=true ' then the attribute 'mixed' of the xsd:complexType is set to 'true'. |
| XML schema example:   | <xsd:complexType name= "AUTOSAR" > <xsd:sequence> <xsd:group ref= "AR:AUTOSAR" /> </xsd:sequence> <xsd:attributeGroup ref= "AR:AUTOSAR" /> </xsd:complexType>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| XML instance example: | n/a                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

glyph[floorright] ()

Figure 4.5: UML example - Create xsd:complexType

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000063_0df90c721334ebad1445a62e95afc85e468c7cf9d7adca0d600a66c13d85ac9a.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000064_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## 4.2.4 Create xsd:complexType with simple content

## [TPS\_XMLSPR\_00024]XML Schema production rule: xsd:complexType with simple content glyph[ceilingleft]

| Applies to            | Class without stereotype glyph[lessmuch] enumeration glyph[greatermuch] or stereotype glyph[lessmuch] primitive glyph[greatermuch]                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition          | isAbstract=false AND number of (owned and derived) properties which are not mapped to an xml attribute = 1 AND type of property that is not mapped to xml attribute is glyph[lessmuch] primitive glyph[greatermuch] or glyph[lessmuch] enumeration glyph[greatermuch] AND upper multiplicity of property that is not mapped to xml attribute is 1 AND xml.*Element tagged values of property that is not mapped to xml attribute is false                                                                                                                   |
| Target pattern        | <xsd:complexType name= "<%=xmlName%>" mixed= "<%=xmlText%>" > <xsd:simpleContent> <xsd:extension base= "<%=propertyTypeNsPrefix%>:<%= propertyTypeXmlName%>" > <% for (class and all baseclasses) { %> <xsd:attributeGroup ref= "<%=baseclassNsPrefix%>:<%= baseclassXmlName%>" /> <% } // for (class and all baseclasses) %> </xsd:extension> </xsd:simpleContent> </xsd:complexType>                                                                                                                                                                      |
| Description:          | If the class is not abstract and it contains exactly one (derived or owned) property that is not mapped to an xml.attribute and this property is not represented by any XML elements (tagged values xml.*Element=false) then a xsd:complexType with simpleContent is generated. The simpleContent contains the data of the property which is not mapped to an xml.attribute. If the type of the property that is represented as attribute has properties, then these properties cannot be mapped to simpleContent. In this case an error shall be reported. |
| XML schema example:   | <xsd:complexType name= "LIMIT" > <xsd:simpleContent> <xsd:extension base= "AR:INTEGER" > <xsd:attributeGroup ref= "AR:LIMIT" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType>                                                                                                                                                                                                                                                                                                                                                                    |
| XML instance example: | <... LIMIT-TYPE= "CLOSED" > 1000 </...>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000065_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 4.6: UML example - Create xsd:complexType with simple content

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000066_88ba3d0d5fdd2ef5269c0bd7bcdff12dda251cd6571b547d018d3cafbdafa5d5.png)

## 4.2.5 Create global xsd:element

## [TPS\_XMLSPR\_00005] XML Schema production rule: global xsd:element glyph[ceilingleft]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000067_8d5bdd5cc5afd688800b9206d9ce702e778bf8f5154a2ace9233983d496c11c9.png)

| Applies to            | Class                                                                                                                                                                                                                                                                                                                                     |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition          | xml.globalElement=true                                                                                                                                                                                                                                                                                                                    |
| Target pattern:       | <xsd:element name= "<%=typeXmlName%>" type= "<% typeXmlNsPrefix%>:<%=typeXmlName%>" />                                                                                                                                                                                                                                                    |
| Description:          | If the class is marked by the tagged value 'xml.globalElement=true' then a global xsd:element is created. The name of the xsd:element is defined by the XML-name of the class and the type is defined by the xsd:complexType which was defined by [TPS_XMLSPR_00003]. The namespace prefix is defined by the tagged value 'xml.nsPrefix'. |
| XML schema example:   | <xsd:element name= "AUTOSAR" type= "AR:AUTOSAR" />                                                                                                                                                                                                                                                                                        |
| XML instance example: | <AUTOSAR> ... </AUTOSAR>                                                                                                                                                                                                                                                                                                                  |

glyph[floorright] ()

Figure 4.7: UML example - Create global xsd:element

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000068_5a3780879bb81bb6100ba7eb699a908c054fa1abe7401a88d7ba16d59e803119.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000069_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## 4.2.6 Create enumeration of subtypes

## [TPS\_XMLSPR\_00025] XML Schema production rule: enumeration of subtypes

glyph[ceilingleft]

| Applies to            | Class without stereotype glyph[lessmuch] enumeration glyph[greatermuch] or stereotype glyph[lessmuch] primitive glyph[greatermuch]                                                                                                                   |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition          | Class is referenced                                                                                                                                                                                                                                  |
| Target pattern:       | <xsd:simpleType name= "<%=xmlName%>--SUBTYPES-ENUM" > <xsd:restriction base= "xsd:string" > <% for type and all subtypes { %> <xsd:enumeration value= "<%=typeXmlName%>" /> <%} // for type and all subtypes %> </xsd:restriction> </xsd:simpleType> |
| Description:          | Creates an enumeration which represents the XML names of the class and all its subtypes. This enumeration is required for describing potential destination types of references.                                                                      |
| XML schema example:   | <xsd:element name= "B--SUBTYPES-ENUM" > <xsd:restriction base= "xsd:string" > <xsd:enumeration value= "B-1" /> <xsd:enumeration value= "B-2" /> </restriction> </xsd:element>                                                                        |
| XML instance example: | <THE-B-REF DEST= "B-1" > /shortname </THE-B-REF>                                                                                                                                                                                                     |

glyph[floorright] ()

## 4.2.7 Create reference to XML predefined data type

## [TPS\_XMLSPR\_00006] XML Schema production rule: reference to XML predefined data type glyph[ceilingleft]

| Applies to          | class with stereotype glyph[lessmuch] primitive glyph[greatermuch]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition        | tagged value 'xml.xsd.type=...' or 'xml.mds.type=...' defined                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Target pattern:     | ... type="<%=typeXmlNsPrefix%>:<%=xmlXsdType%>" ...                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Description:        | Each class with the stereotype glyph[lessmuch] primitive glyph[greatermuch] is represented by the xsd:simpleType that is defined by the tagged value 'xml.xsd.type' or 'xml.mds.type', unless a custom xsd:simpleType is defined by the tagged value 'xml.xsd.customType'. In the latter case rule [TPS_XMLSPR_00026] is applied. If xml.xsd.type is used, then the type is defined in the W3C xml schema and the typeXmlNsPrefix corresponds to "xsd". If xml.mds.type is used, then the type is defined in the namespace of the generated XML schema ("AR"). |
| XML schema example: | The predefined W3C XML schema data type string is used to represent the primitive class String.                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000070_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

| XML instance example:   | <... type= "xsd:string" ...>   |
|-------------------------|--------------------------------|

glyph[floorright] ()

Figure 4.8: UML example - Create reference to XML predefined data type

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000071_20283534a9e4e19b6ada2f2133f4b57e54ab4c5f794441c517d2f1134455aedb.png)

## 4.2.8 Create a custom simple type

## [TPS\_XMLSPR\_00026] XML Schema production rule: custom simple type

glyph[ceilingleft]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000072_96c29bdcba0b090faa385ff50aaa3310c1d9852b990f7be6db0a561dd7387974.png)

| Applies to      | class with stereotype glyph[lessmuch] primitive glyph[greatermuch]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | tagged value 'xml.xsd.customType=...' defined                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Target pattern: | <xsd:simpleType name= "<%=xmlName%>--SIMPLE" > <xsd:restriction base= "<%=xmlXsdType%>" > <xsd:pattern value= "<%=xmlXsdPattern%>" /> </xsd:restriction> </xsd:simpleType> <xsd:complexType name= "<%=xmlName%>" > <xsd:simpleContent> <xsd:extension base= "AR:<%=xmlName%>--SIMPLE" > <xsd:attributeGroup ref= "AR:AR-OBJECT" /> <% if (class has attributes) { %> <xsd:attributeGroup ref= "<%=xmlName%>" /> <% } // end if (class has attributes) %> </xsd:extension> </xsd:simpleContent> </xsd:complexType>                                   |
| Description:    | Each class with stereotype glyph[lessmuch] primitive glyph[greatermuch] and tagged value xml.xsd.customType set is represented by two elements in the schema, a custom xsd:simpleType and a xsd:complexType with simple content. The name of the xsd:simpleType maps to the XML-name of the class suffixed by "--SIMPLE", the name of the xsd:complexType maps to XML-name of the class. The base for the simple type is the type defined in the tagged value xml.xsd.type. The restriction pattern is taken from the tagged value xml.xsd.pattern. |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000073_24078e90ba484493b364da10c06e29a8221db32994074f096a61d6e46174dce4.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000074_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000075_5fd1bfdebe398b0be01713d9f8e8800b6f3782e4964e1e68155f99bf6d61439b.png)

| XML schema example:   | <xsd:simpleType name= "POSITIVE-INTEGER--SIMPLE" > <xsd:restriction base= "xsd:string" > <xsd:pattern value= "[1-9][0-9]*&#124;0x[0-9a-f]*&#124;0[0-7]*&#124;0b [0-1]*" /> </xsd:restriction> </xsd:simpleType> <xsd:complexType name= "POSITIVE-INTEGER" > <xsd:simpleContent> <xsd:extension base= "AR:POSITIVE-INTEGER--SIMPLE" > <xsd:attributeGroup ref= "AR:AR-OBJECT" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType>   |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <... type= "AR:POSITIVE-INTEGER" ...>                                                                                                                                                                                                                                                                                                                                                                                                      |

glyph[floorright] ()

Figure 4.9: UML example - Create a custom simple type

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000076_3024ffc558bb827b40d5a4db5f424df493bfb74bd4fbdb121290c5e81e4c9789.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000077_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 4.2.9 Create xsd:simpleType for enumeration

## [TPS\_XMLSPR\_00007] XML Schema production rule: xsd:simpleType for enumeration glyph[ceilingleft]

| Applies to:           | class with stereotype glyph[lessmuch] enumeration glyph[greatermuch]                                                                                                                                                                                                                                                                                                                                                                                                    |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:         | n/a                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Target pattern:       | <xsd:simpleType name= "<%=xmlName%>--SIMPLE" > <xsd:restriction base= "xsd:string" > <% for all attributes { %> <xsd:enumeration value= "<%=attributeXmlName%>" /> <%} // end for all attributes %> </xsd:restriction> </xsd:simpleType> <xsd:complexType name= "<%=xmlName%>" > <xsd:simpleContent> <xsd:extension base= "AR:<%=xmlName%>--SIMPLE" > <xsd:attributeGroup ref= "AR:AR-OBJECT" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType>               |
| Description:          | Each class with stereotype glyph[lessmuch] enumeration glyph[greatermuch] is represented by two elements in the schema, a custom xsd:simpleType and an xsd:complexType with simple content. The name of the xsd:simpleType maps to the XML name of the class suffixed by "--SIMPLE", the name of the xsd:complexType maps to XML name of the class. The xsd:simpleType defines an enumeration. The enumeration literals are defined by the property names of the class. |
| XML schema example:   | <xsd:simpleType name= "ENUMERATION-INFO-TYPE--SIMPLE" > <xsd:restriction base= "xsd:string" > <xsd:enumeration value= "DATA" /> <xsd:enumeration value= "EVENT" /> </xsd:restriction> </xsd:simpleType> <xsd:complexType name= "ENUMERATION-INFO-TYPE" > <xsd:simpleContent> <xsd:extension base= "AR:ENUMERATION-INFO-TYPE--SIMPLE" > <xsd:attributeGroup ref= "AR:AR-OBJECT" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType>                              |
| XML instance example: | "data"                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

glyph[floorright] ()

Figure 4.10: UML example - Create xsd:simpleType for enumeration

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000078_36671fd2b9b5e668aa87b75579271a861a7b3a9794899c3f6cef7b68c4d09d9d.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000079_d9461527e24045b8441c6675e0f2d3fddff7ba9a1c731ed8448f37aa5cf05be6.png)

## 4.3 Create composite property representation (mapping to XML attributes)

As of [TPS\_XMLSPR\_00036] the rules in this section are only applicable to attributes as they are the only properties of a class that may be tagged with xml.attribute=true.

## 4.3.1 Create xsd:attribute

## [TPS\_XMLSPR\_00019] XML Schema production rule: xsd:attribute glyph[ceilingleft]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000080_8fded7700041ee742969a749cdb47f243f4fa15e57da4e2c8f42ae7f0084fc7f.png)

| Applies to:           | Property                                                                                                                                                                                                                                                                                                          |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:         | xml.attribute=true upper multiplicity of property = 1                                                                                                                                                                                                                                                             |
| Target pattern:       | <xsd:attribute name= "<%=xmlName%>" type= "<%=typeXmlNsPrefix %>:<%=typeXmlName%>" <% if lowerMultiplicity > 0 { %> use="required" <% } else { %> use="optional" <% } %> />                                                                                                                                       |
| Description:          | An xsd:attribute is created for each property with the tagged value ' xml.attribute=true '. The name of the xsd:attribute is defined by the XML name of the represented property. If the lower multiplicity of the property is bigger than 0 then the use of the attribute is required, otherwise it is optional. |
| XML schema example:   | <xsd:attribute name= "UUID" type= "xsd:string" use= "optional" />                                                                                                                                                                                                                                                 |
| XML instance example: | <... UUID= "12343-23342-12345-2333" />                                                                                                                                                                                                                                                                            |

glyph[floorright] ()

Figure 4.11: UML example - Create xsd:attribute

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000081_84ef41026199c6f15f9f0e1693ca94d50dbb8440f59b1659590f96e523fb035b.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000082_31a8ee066cb8dcd6e6733ddf182d6d3dcbaa7e4abef73f0208550d276d6047ea.png)

## 4.4 Create composite property representation (mapping to XML elements)

Composite properties are properties with 'aggregation=composite' (attributes and composition target ends). If the tagged value 'xml.attribute=false' (default), then those properties are mapped to XML-elements. Depending on the values of the tagged values 'xml.roleWrapperElement', 'xml.roleElement', 'xml.typeWrapperElement' and 'xml.typeElement' one of the following rules is chosen. All rules that map composite properties to XML elements are called 'Composite Property Representation' extended by a number denoting the settings of the aforementioned tagged values. The first digit reflects the value of 'xml.roleWrapperElement', the second digit reflects the value of 'xml.roleElement', the third digit reflects the value of 'xml.typeWrapperElement' and the last digit reflects the value of 'xml.typeElement'.

Figure 4.12 illustrates how the rules are chosen based on the tagged values.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000083_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 4.12: Property representation (aggregation = composite)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000084_b0c874be5582ddb81924391e4e5ff653bc5bef8874f36105eb1853b0dc92d45f.png)

Figure 4.13 shows an example meta-model that is used as an example for the following mapping rules. The class 'A' owns a property called 'theB' which is of type 'B'. The

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000085_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

multiplicity of this property is 0..*. Additionally the class 'A' owns a property called 'theC' which is of type 'C'. The upper multiplicity of 'theC' is 1 and the lower multiplicity is 1.

Figure 4.13: Example meta-model of composite property

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000086_faf6ae248744651622d9bf5784bbb3bfc40a922a70d423bf4f23fc71a7fe3f7b.png)

Figure 4.14 shows an example instance of the meta-model shown in Figure 4.13. This instance is used as a basis for the XML instance examples of the following rules.

Figure 4.14: Example instance of composite property

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000087_3ea3607940a4b2c3e37aafcb8fe99616ca1aa87d8b0c262bc540766df0f6c7b8.png)

## 4.4.1 Create composite property representation (1111)

## [TPS\_XMLSPR\_00008] XML Schema production rule: composite property representation (1111) glyph[ceilingleft]

| Applies to:   | Property                                                                                                               |
|---------------|------------------------------------------------------------------------------------------------------------------------|
| Precondition: | xml.roleWrapperElement == true && xml.roleElement == true && xml.typeWrapperElement == true && xml.typeElement == true |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000088_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000089_2dab088e7a9e32c321f286bdaa45fc664ac21ecfa7cbeedebd3652a8b93e2b51.png)

| Target pattern:   | <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<%if (lowerMultiplicity.equals(" 0 ") ) {%>0<%} else {%>1<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=roleXmlName%>" > <xsd:complexType> <xsd:all minOccurs= "<%if (lowerMultiplicity. equals(" 0 ")) {%>0<%} else {%>1<%}%>" > <% for all types { %> <xsd:element name= "<%=typeXmlNamePlural%>" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity %>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=typeXmlName%>" type = "<%=typeXmlNsPrefix%>:<%=typeXmlName %>" /> </xsd:choice> </xsd:complexType> </xsd:element> <% } // end for all types %> </xsd:all> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType>   |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Description:      | A set of XML elements is created that represent the property: • A role wrapper XML element with maxOccurs=1. The name of the XML element is defined by the xml.namePlural of the property. • Role XML elements are nested within the role wrapper element. The name of these XML-elements is defined by the xml.name of the property. The minimum occurrence of these elements is the lower multiplicity of the property; the maximum occurrence is the upper multiplicity. • For each type and subtype of the property a type wrapper XML element is created. The name of the XML element is defined by the xml.namePlural of the type of the property. • Nested in these type wrappers only elements representing the same types as the type wrapper are allowed.                                                                                                |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000090_8088867920fa94caaac68a493abf82eede247a0a30256227a79db06973e18de8.png)

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000091_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

```
XML schema example: <xsd:element name= "THE-BS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "THE-B" minOccurs= "0" maxOccurs= " unbounded" > <xsd:complexType> <xsd:all minOccurs= "0" > <xsd:element name= "B1S" minOccurs= "0" maxOccurs = "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= " unbounded" > <xsd:element name= "B1" type= "AR:B1" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "B2S" minOccurs= "0" maxOccurs = "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= " unbounded" > <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:all> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "THE-CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "THE-C" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:all minOccurs= "0" > <xsd:element name= "CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:all> </xsd:complexType> </xsd:element> glyph[triangleinv]
```

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000092_2e121416514ddcd6914373d422c2b4fa5725d5bb5d65bef98355aa634f1e6fa1.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000093_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000094_21d81d8108dbc687237038d04e7f802938ee58c8607a1afdebf1516f770b638f.png)

|                       | </xsd:choice> </xsd:complexType> </xsd:element>                                                                                                                                                                                                    |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <THE-BS> <THE-B> <B1S> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> </B1S> <B2S> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </B2S> </THE-B> </THE-BS> <THE-CS> <THE-C> <CS> <C> <ATT-C> someValueC </ATT-C> </C> </CS> </THE-C> </THE-CS> </...> |

glyph[floorright] ()

## 4.4.2 Create composite property representation (1101)

## [TPS\_XMLSPR\_00009] XML Schema production rule: composite property representation (1101) glyph[ceilingleft]

| Applies to:   | Property                                                                                                                |
|---------------|-------------------------------------------------------------------------------------------------------------------------|
| Precondition: | xml.roleWrapperElement == true && xml.roleElement == true && xml.typeWrapperElement == false && xml.typeElement == true |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000095_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000096_93647873f1d71861d7ddddde554495bca32681eed660fc9b6c65b861000d3bb6.png)

| Target pattern:   | <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<%if (lowerMultiplicity.equals(" 0 ") ) {%>0<%} else {%>1<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=roleXmlName%>" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <% for all types { %> <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> <% } // end for all types %> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element>   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Description:      | A set of XML elements is created that represent the property: • A role wrapper XML element with maxOccurs=1. The name of the XML element is defined by the xml.namePlural of the property. • Role XML elements are nested within the role wrapper element. The minimum occurrence of these elements is the lower multiplicity of the property; the maximum occurrence is the upper multiplicity. • Nested in role element at most one XML-element representing the type is allowed.                                                                                                                 |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000097_2e121416514ddcd6914373d422c2b4fa5725d5bb5d65bef98355aa634f1e6fa1.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000098_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000099_28cef145e09e55022e3aaefed5caf0b8c92d4b7e52fbfb5d5597e5769ebf70b5.png)

| XML schema example:   | <xsd:element name= "THE-BS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "THE-B" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "B1" type= "AR:B1" /> <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "THE-CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "THE-C" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType>   |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <THE-BS> <THE-B> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </THE-B> </THE-BS> <THE-CS> <THE-C> <C> <ATT-C> someValueC </ATT-C> </C> </THE-C> </THE-CS>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000100_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## 4.4.3 Create composite property representation (1100)

## [TPS\_XMLSPR\_00023] XML Schema production rule: composite property representation (1100) glyph[ceilingleft]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000101_bcc2a03c5a028a1a83f6cda61fa506cd2e36d638432e28c9b80f86beab4b3b47.png)

| Applies to:     | Property                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == true && xml.roleElement == true && xml.typeWrapperElement == false && xml.typeElement == false                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Target pattern: | <% if ( types.length > 1 ) { %> <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<% if (lowerMultiplicity>0) {%>1<% } else { %>0<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=roleXmlName%>" > <xsd:complexType> <xsd:choice minOccurs= "<% if (lowerMultiplicity >0) {%>1<% } else { %>0<%}%>" maxOccurs= "1" > <% for all types { %> <xsd:group ref= "<%=typeXmlNsPrefix%>:<%= typeXmlName%>" /> <% } // end for all types %> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element> <% } else { %> <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<% if (lowerMultiplicity>0) {%>1<% } else { %>0<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=roleXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> </xsd:choice> </xsd:complexType> </xsd:element> |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000102_57adcce6662720af0c0ecf7fe38237b0847435a4a908229d46356a7a83120bd6.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000103_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

| Description:          | A set of XML elements is created that represent the property: • A role wrapper XML element with maxOccurs=1. The name of the XML element is defined by the xml.namePlural of the property. • Role XML elements are nested within the role wrapper element. The minimum occurrence of these elements is the lower multiplicity of the property; the maximum occurrence is the upper multiplicity. The content model of the type directly shows up within the declaration of this element.                                                                                                                                                                                                                                                         |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML schema example:   | <xsd:element name= "THE-BS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "THE-B" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:group ref= "AR:B1" /> <xsd:group ref= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "THE-CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "THE-C" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:group ref= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> |
| XML instance example: | <...> <THE-BS> <THE-B> <ATT-B1> someValueB1 </ATT-B1> </THE-B> <THE-B> <ATT-B2> someValueB2 </ATT-B2> </THE-B> </THE-BS> <THE-CS> <THE-C> <ATT-C> someValueC </ATT-C> glyph[triangleinv]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000104_285076263048b75bf04d900b7d2cc19838dd8413d4aa8aee3951c4724944f69c.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000105_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

| </THE-C> </THE-CS> </...>   |
|-----------------------------|

glyph[floorright] ()

## 4.4.4 Create composite property representation (1011)

## [TPS\_XMLSPR\_00022] XML Schema production rule: composite property representation (1011) glyph[ceilingleft]

| Applies to:     | Property                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == true && xml.roleElement == false && xml.typeWrapperElement == true && xml.typeElement == true                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Target pattern: | <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<%if (lowerMultiplicity>0) {%>1<%} else {%>0<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:all minOccurs= "<%if (lowerMultiplicity>0) {%>1<%} else {%>0<%}%>" maxOccurs= "<%=types.length%>" > <% for all types { %> <xsd:element name= "<%=typeXmlNamePlural%>" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> </xsd:choice> </xsd:complexType> </xsd:element> <% } // end for all types %> </xsd:all> </xsd:complexType> </xsd:element> |
| Description:    | A set of XML elements is created that represent the property: • A role wrapper XML element with maxOccurs=1. The name of the XML element is defined by the xml.namePlural of the property. • For each type and subtype of the property a type wrapper XML element is created. • Nested in these type wrappers only elements representing the same types as the type wrapper are allowed.                                                                                                                                                                                                                                                                                           |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000106_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000107_a736170dbfff8b3c588f465501c2a972344b1fa50762e642af4333133d809bcb.png)

| XML schema example:   | <xsd:element name= "THE-BS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:all minOccurs= "0" maxOccurs= "2" > <xsd:element name= "B1S" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "B2S" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:all> </xsd:complexType> </xsd:element> <xsd:element name= "THE-CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:all minOccurs= "0" maxOccurs= "1" > <xsd:element name= "CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:all>   |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <THE-BS> <B1S> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> </B1S> <B2S> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </B2S> </THE-BS> <THE-CS> <CS> <C> glyph[triangleinv]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000108_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000109_d43c575145a7aab7d9b3ecbe39fbfb3b4acc11d27d23da2939a02423f6f31d6f.png)

glyph[floorright] ()

## 4.4.5 Create composite property representation (1000)

## [TPS\_XMLSPR\_00055] XML Schema production rule: composite property representation (1000) glyph[ceilingleft]

| Applies to:     | Property                                                                                                                                                                                                                                                                                                                                                                                             |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == true && xml.roleElement == false && xml.typeWrapperElement == false && xml.typeElement == false                                                                                                                                                                                                                                                                            |
| Target pattern: | <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<% if (lowerMultiplicity>0) {%>1<%} else {%>0<%}%>" maxOccurs = "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <% for all types { %> <xsd:group ref= "<%=typeXmlNsPrefix%>:<%=typeXmlName%> " /> <% } // end for all types %> </xsd:choice> </xsd:complexType> </xsd:element> |
| Description:    | An XML element is created that represents the property: A role wrapper XML element with maxOccurs=1. The name of the XML element is defined by the xml.namePlural of the property. The content model of the type directly shows up within the declaration of this element.                                                                                                                           |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000110_430e89a3ca24c1793e89a94203e2d85f8b9d2374a3f9468e3c6b2b3673b7ab7e.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000111_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

| XML schema example:   | <xsd:element name= "THE-BS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:group ref= "AR:B1" /> <xsd:group ref= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "THE-CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:group ref= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element>   |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <THE-BS> <ATT-B1> someValueB1 </ATT-B1> <ATT-B2> someValueB2 </ATT-B2> </THE-BS> <THE-CS> <ATT-C> someValueC </ATT-C> </THE-CS> </...>                                                                                                                                                                                                                                                                                                          |

glyph[floorright] ()

## 4.4.6 Create composite property representation (1001)

## [TPS\_XMLSPR\_00010] XML Schema production rule: composite property representation (1001) glyph[ceilingleft]

| Applies to:   | Property                                                                                                                 |
|---------------|--------------------------------------------------------------------------------------------------------------------------|
| Precondition: | xml.roleWrapperElement == true && xml.roleElement == false && xml.typeWrapperElement == false && xml.typeElement == true |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000112_4a86a92891216a47bc96d832639ee5893e302deb84f0aeab929b5fa439c6f81b.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000113_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000114_168afa108a346ff3a9b7eb06224fe44484c839c4ac2890336eedcf0318928219.png)

| Target pattern:       | <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<%if (lowerMultiplicity>0) {%>1<%} else {%>0<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <% for all types { %> <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> <% } // end for all types %> </xsd:choice> </xsd:complexType> </xsd:element>                                                       |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Description:          | A set of XML elements is created that represent the property: • A role wrapper XML element with maxOccurs=1. The name of the XML element is defined by the xml.namePlural of the property. • An XML-element representing the type or subtype of the property. The name of this element is defined by the xml.name of the type of the property.                                                                                                                                       |
| XML schema example:   | <xsd:element name= "THE-BS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B1" type= "AR:B1" /> <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "THE-CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element> |
| XML instance example: | <...> <THE-BS> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </THE-BS> <THE-CS> <C> <ATT-C> someValueC </ATT-C>                                                                                                                                                                                                                                                                                                                                |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000115_bf8f52b2770f2aa8954ab4046831f74dcf3e88755458a25f0567d5b186de3788.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000116_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

| </C> </THE-CS> </...>   |
|-------------------------|

glyph[floorright] ()

## 4.4.7 Create composite property representation (0111)

## [TPS\_XMLSPR\_00011] XML Schema production rule: composite property representation (0111) glyph[ceilingleft]

| Applies to:     | Property                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == false && xml.roleElement == true && xml.typeWrapperElement == true && xml.typeElement == true                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Target pattern: | <xsd:element name= "<%=roleXmlName%>" minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:complexType> <xsd:all minOccurs= "<%if (lowerMultiplicity.equals(" 0 ") ) {%>0<%} else {%>1<%}%>" > <% for all types { %> <xsd:element name= "<%=typeXmlNamePlural%>" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> </xsd:choice> </xsd:complexType> </xsd:element> <% } // end for all types %> </xsd:all> </xsd:complexType> </xsd:element> |
| Description:    | A set of XML elements is created that represent the property: • XML elements representing the property name. The name of these XML-elements is defined by the xml.name of the property. The minimum occurrence of these elements is the lower multiplicity of the property; the maximum occurrence is the upper multiplicity. • For each type and subtype of the property a type wrapper XML element is created. The name of the XML element is defined by the xml.namePlural of the type of the property. • Nested in these type wrappers only elements representing the same types as the type wrapper are allowed.                                |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000117_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000118_90d56cf43c5cad1a69f057a9daa712c6bb28289d2ef080cb51fabb1830f41412.png)

| XML schema example:   | <xsd:element name= "THE-B" minOccurs= "0" maxOccurs= " unbounded" > <xsd:complexType> <xsd:all minOccurs= "0" > <xsd:element name= "B1S" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B1" type= "AR:B1" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "B2S" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:all> </xsd:complexType> </xsd:element> <xsd:element name= "THE-C" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:all minOccurs= "0" > <xsd:element name= "CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element> </xsd:all>   |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <THE-B> <B1S> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> </B1S> <B2S> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </B2S> </THE-B> <THE-C> <CS>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000119_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000120_df2b523524d263acb475d7b766a7aa482365a25894f19036c46f7a3e4c4b5417.png)

glyph[floorright] ()

## 4.4.8 Create composite property representation (0101)

## [TPS\_XMLSPR\_00012] XML Schema production rule: composite property representation (0101) glyph[ceilingleft]

| Applies to:     | Property                                                                                                                                                                                                                                                                                                                                                                                                             |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == false && xml.roleElement == true && xml.typeWrapperElement == false && xml.typeElement == true                                                                                                                                                                                                                                                                                             |
| Target pattern: | <xsd:element name= "<%=roleXmlName%>" minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "1" > <% for all types { %> <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> <% } // end for all types %> </xsd:choice> </xsd:complexType> </xsd:element>                        |
| Description:    | A set of XML elements is created that represent the property: • XML elements representing the property name. The name of these XML-elements is defined by the xml.name of the property. The minimum occurrence of these elements is the lower multiplicity of the property; the maximum occurrence is the upper multiplicity. • Nested in role XML element at most one XML-element representing the type is allowed. |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000121_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000122_5289e8547afae5b6a341a1f3febc8b8e34a483dccc0d338a256e7e12074a3122.png)

| XML schema example:   | <xsd:element name= "THE-B" minOccurs= "0" maxOccurs= " unbounded" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "B1" type= "AR:B1" /> <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "THE-C" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice> </xsd:complexType> </xsd:element>   |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <THE-B> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> </THE-B> <THE-B> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </THE-B> <THE-C> <C> <ATT-C> someValueC </ATT-C> </C> </THE-C> </...>                                                                                                                                                                                                                                                                                              |

glyph[floorright] ()

## 4.4.9 Create composite property representation (0100)

## [TPS\_XMLSPR\_00013] XML Schema production rule: composite property representation (0100) glyph[ceilingleft]

| Applies to:   | Property                                                                                                                  |
|---------------|---------------------------------------------------------------------------------------------------------------------------|
| Precondition: | xml.roleWrapperElement == false && xml.roleElement == true && xml.typeWrapperElement == false && xml.typeElement == false |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000123_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000124_deb529f861ba87bc27cb417bcaa809c9f0fae0f0e4aaca5c10924977997205b4.png)

glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000125_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 4.4.10 Create composite property representation (0011)

## [TPS\_XMLSPR\_00014] XML Schema production rule: composite property representation (0011) glyph[ceilingleft]

| Applies to:         | Property                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:       | xml.roleWrapperElement == false && xml.roleElement == false && xml.typeWrapperElement == true && xml.typeElement == true                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Target pattern:     | <% for all types { %> <xsd:element name= "<%=typeXmlNamePlural%>" minOccurs= "<%if (lowerMultiplicity>0) {%>1<%} else {%>0<%}%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> </xsd:choice> </xsd:complexType> </xsd:element>                                                                                                                                                                                                            |
| Description:        | A set of XML elements is created that represent the property: • For each type and subtype of the property a type wrapper XML element is created. The name of the XML element is defined by the xml.namePlural of the type of the property. • Nested in these type wrappers only elements representing the same types as the type wrapper are allowed.                                                                                                                                                                                                                                                        |
| XML schema example: | <xsd:element name= "B1S" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B1" type= "AR:B1" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "B2S" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> </xsd:complexType> </xsd:element> <xsd:element name= "CS" minOccurs= "0" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000126_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

glyph[triangle]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000127_ed06e178cb90f0a01f723dccfac2fe89ccbd869a65aec2b02f333423f8863a1f.png)

|                       | </xsd:choice> </xsd:complexType> </xsd:element>                                                                                                                            |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <B1S> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> </B1S> <B2S> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> </B2S> <CS> <C> <ATT-C> someValueC </ATT-C> </C> </CS> </...> |

glyph[floorright] ()

## 4.4.11 Create composite property representation (0001)

## [TPS\_XMLSPR\_00015] XML Schema production rule: composite property representation (0001) glyph[ceilingleft]

| Applies to:     | Property                                                                                                                                                                                                                                                                                                                                                                |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == false && xml.roleElement == false && xml.typeWrapperElement == false && xml.typeElement == true                                                                                                                                                                                                                                               |
| Target pattern: | <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= " <%=upperMultiplicity%>" > <% for all types { %> <xsd:element name= "<%=typeXmlName%>" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>" /> <% } // end for all types %> </xsd:choice>                                                                                                                         |
| Description:    | An XML element is created that represents the property: The name of the XML element is defined by the xml.name of the type of the property. The minimum occurrence of this element is the lower multiplicity of the property; the maximum occurrence is the upper multiplicity. The content model of the type directly shows up within the declaration of this element. |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000128_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

| XML schema example:   | <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "B1" type= "AR:B1" /> <xsd:element name= "B2" type= "AR:B2" /> </xsd:choice> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:element name= "C" type= "AR:C" /> </xsd:choice>   |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <B1> <ATT-B1> someValueB1 </ATT-B1> </B1> <B2> <ATT-B2> someValueB2 </ATT-B2> </B2> <C> <ATT-C> someValueC </ATT-C> </C> </...>                                                                                                                  |

glyph[floorright] ()

## 4.4.12 Create composite property representation (0000)

## [TPS\_XMLSPR\_00016] XML Schema production rule: composite property representation (0000) glyph[ceilingleft]

| Applies to:     | Property                                                                                                                                                                                                           |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition:   | xml.roleWrapperElement == false && xml.roleElement == false && xml.typeWrapperElement == false && xml.typeElement == false                                                                                         |
| Target pattern: | <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= " <%=upperMultiplicity%>" > <% for all types { %> <xsd:group ref= "<%=typeXmlNsPrefix%>:<%=typeXmlName%>" /> <% } // end for all types %> </xsd:choice> |
| Description:    | No XML element is defined for the property. The content model of the type and all subtypes of the property is inserted directly in the xsd:group that represents the class that owns the property.                 |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000129_96d4836a60b5119ba224c779874cb461a96d0dfdc80d5cac48f9da8c21551e7b.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000130_cad1600a39debbf87a6df1214c3149952b35d5506e4d414399653d64ac4eb0a4.png)

## glyph[triangle]

| XML schema example:   | <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:group ref= "AR:B1" /> <xsd:group ref= "AR:B2" /> </xsd:choice> <xsd:choice minOccurs= "0" maxOccurs= "1" > <xsd:group ref= "AR:C" /> </xsd:choice>   |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML instance example: | <...> <ATT-B1> someValueB1 </ATT-B1> <ATT-B2> someValueB2 </ATT-B2> <ATT-C> someValueC </ATT-C> </...>                                                                                                        |

glyph[floorright] ()

## 4.5 Create reference representation

Figure 4.15 shows an overview on mapping rules for references (properties with aggregation=none). References are always mapped to XML-elements. If the tagged value xml.propertyWrapperElement=true is applied to the property, then a wrapper element is created for the reference.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000131_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 4.15: Property representation (aggregation = none)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000132_06717f51ef6e2a46ba257004fcbd222965baa13082a9a6ce0baafbb7c23cdf90.png)

Figure 4.16 shows an example meta-model that uses a reference. This example is used to illustrate the following two mapping rules.

Figure 4.16: Example meta-model using a reference

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000133_70313bf8cfcfd5989589ce873c4fd0382d6acd8a1019d8abe57ddaf79ea666be.png)

Figure 4.17 shows an example instance of a reference. This example is used to illustrate the following two mapping rules.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000134_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

Figure 4.17: Example instance of reference

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000135_aa6a93d3f6dc169278cd72fc4651fc89eb63167af5cd296f075f5a2c30aa4852.png)

## 4.5.1 Create reference property representation (1)

## [TPS\_XMLSPR\_00017] XML Schema production rule: reference property representation with role wrapper element glyph[ceilingleft]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000136_23f403590c31f30113b867429aa3fc5497ec3fe3aa792fdfcfc8a7d2ade097e0.png)

| Applies to     | Property                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition   | xml.roleWrapperElement=true                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Target pattern | <xsd:element name= "<%=roleXmlNamePlural%>" minOccurs= "<%= lowerMultiplicity%>" maxOccurs= "1" > <xsd:complexType> <xsd:choice minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%=upperMultiplicity%>" > <xsd:element name= "<%=roleXmlName%>" > <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "<%= typeXmlNsPrefix%>:<%=typeXmlName%>-- SUBTYPE-ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element> |

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000137_2f8f8579da08f2bb3353ad7581b61eb0bd60ed0f41f032612565c8445463c0b0.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000138_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## glyph[triangle]

| Description          | The following XML elements represent a property (if aggregation=none): • An XML element that wraps several XML elements of the same XML name. The name of the wrapper is defined by the xml.namePlural of the property. Please note the default xml.namePlural is defined by the default singular XML name appended by "-REFS", "-TREFS" (see [TPS_XMLSPR_00043] and [TPS_XMLSPR_00045]). • An XML element that represents the reference itself. The name of this element is defined by the xml.name of the property. Please note the default xml.name is defined by the default singular XML name appended by by "-REF", "-TREF" (see [TPS_XMLSPR_00043] and [TPS_XMLSPR_00045]).   |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| XML schema example   | <xsd:element name= "THE-B-REFS" > <xsd:complexType> <xsd:choice minOccurs= "0" maxOccurs= "unbounded" > <xsd:element name= "THE-B-REF" > <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "B--SUBTYPES- ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType> </xsd:element> </xsd:choice> </xsd:complexType> </xsd:element>                                                                                                                                                                                                                                                                      |
| XML instance example | <...> <THE-B-REFS> <THE-B-REF DEST= "B-1" > instance1 </THE-B-REF> <THE-B-REF DEST= "B-2" > instance2 </THE-B-REF> </THE-B-REFS> </...>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

glyph[floorright] ()

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000139_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 4.5.2 Create reference property representation (0)

## [TPS\_XMLSPR\_00018] XML Schema production rule: reference property representation without role wrapper element glyph[ceilingleft]

| Applies to           | Property                                                                                                                                                                                                                                                                                                                                                                    |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition         | xml.roleWrapperElement=false                                                                                                                                                                                                                                                                                                                                                |
| Target pattern       | <xsd:element name= "<%=roleXmlName%>" minOccurs= "<%=lowerMultiplicity%>" maxOccurs= "<%= upperMultiplicity%>" > <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "<%=typeXmlNsPrefix%>:<%=typeXmlName%>--SUBTYPES -ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType> </xsd:element> |
| Description          | An XML element represents the reference. The name of this element is defined by the xml.name of the property. Please note the default xml.name is defined by the default singular XML name appended by "-REF", "-TREF" (see [TPS_XMLSPR_00043] and [TPS_XMLSPR_00045]).                                                                                                     |
| XML schema example   | <xsd:element name= "THE-B-REF" type= "AR:REF" minOccurs= "0" maxOccurs= "unbounded" > <xsd:complexType> <xsd:simpleContent> <xsd:extension base= "AR:REF" > <xsd:attribute name= "DEST" type= "B--SUBTYPES-ENUM" use= "required" /> </xsd:extension> </xsd:simpleContent> </xsd:complexType> </xsd:element>                                                                 |
| XML instance example | <...> <THE-B-REF DEST= "B-1" > instance1 </THE-B-REF> <THE-B-REF DEST= "B-2" > instance2 </THE-B-REF> </...>                                                                                                                                                                                                                                                                |

glyph[floorright] ()

Remark: If the transformations specified in [TPS\_GST\_00351] are applied, this pattern will not occur.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000140_8c27c74a897a1243bc6c734ab433d5c4ed5255032e018eb7687c4c534845badc.png)

## 4.5.3 Create a reference to attributes in foreign namespaces

## [TPS\_XMLSPR\_00027] XML Schema production rule: reference to attributes in foreign namespaces glyph[ceilingleft]

| Applies to           | Property                                                                                                                                                                                                                                                                                                                                                                                              |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Precondition         | xml.attributeRef=true                                                                                                                                                                                                                                                                                                                                                                                 |
| Target pattern       | <xsd:attribute ref= "<%=nsPrefix%>:<%=xmlName%>" />                                                                                                                                                                                                                                                                                                                                                   |
| Description          | An XML attribute that references attributes from foreign namespaces, e.g. the XML namespace. The name of the reference is defined by the xml.name of the property concatenated after the namespace prefix. Currently, only the XML namespace (nsPrefix=xml) is allowed.                                                                                                                               |
| XML schema example   | <xsd:attributeGroup name= "WHITESPACE-CONTROLLED" > <xsd:attribute ref= "xml:space" use= "required" > <xsd:annotation> <xsd:documentation> This attrbute is used to signal an intention that in that element, white space should be preserved by applications. It is defined according to xml:space as declared by W3C. </xsd:documentation> </xsd:annotation> </xsd:attribute> </xsd:attributeGroup> |
| XML instance example | <ADMIN-DATA> <LANGUAGE> EN </LANGUAGE> <USED-LANGUAGES> <L-10 L= "EN" xml:space= "default" > English </L-10> </USED-LANGUAGES> </ADMIN-DATA>                                                                                                                                                                                                                                                          |

glyph[floorright] ()

Figure 4.18: UML example - Create a reference to attributes in foreign namespaces

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000141_37031d0b008ea98b348daa4ba289fa373b380d7fa44dabd7597ad8e643bded27.png)

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000142_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## 5 AUTOSAR XML schema compliance

AUTOSAR XML Schemas must be equivalent to those generated by the AUTOSAR XML Schema production rules specified in this document. Equivalence means that:

- XML documents that are valid under the AUTOSAR XML Schema would be valid in a conforming XML Schema
- and that those XML documents that are not valid under the AUTOSAR XML Schema are not valid in a conforming XML Schema.

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000143_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

## A Specification Item History

## A.1 Specification Item Mapping: Document migration from TR to TPS

In the course of the migration of this document from a Technical Report (TR) to a Template Specification (TPS) the specification item IDs were changed from TR\_APRXML\_XXXXX to TPS\_XMLSPR\_XXXXX. The exact mapping of specification item IDs is shown in table below.

| Previous ID     | Effective ID     |
|-----------------|------------------|
| TR_APRXML_00000 | TPS_XMLSPR_00000 |
| TR_APRXML_00001 | TPS_XMLSPR_00001 |
| TR_APRXML_00002 | TPS_XMLSPR_00002 |
| TR_APRXML_00003 | TPS_XMLSPR_00003 |
| TR_APRXML_00005 | TPS_XMLSPR_00005 |
| TR_APRXML_00006 | TPS_XMLSPR_00006 |
| TR_APRXML_00007 | TPS_XMLSPR_00007 |
| TR_APRXML_00008 | TPS_XMLSPR_00008 |
| TR_APRXML_00009 | TPS_XMLSPR_00009 |
| TR_APRXML_00010 | TPS_XMLSPR_00010 |
| TR_APRXML_00011 | TPS_XMLSPR_00011 |
| TR_APRXML_00012 | TPS_XMLSPR_00012 |
| TR_APRXML_00013 | TPS_XMLSPR_00013 |
| TR_APRXML_00014 | TPS_XMLSPR_00014 |
| TR_APRXML_00015 | TPS_XMLSPR_00015 |
| TR_APRXML_00016 | TPS_XMLSPR_00016 |
| TR_APRXML_00017 | TPS_XMLSPR_00017 |
| TR_APRXML_00018 | TPS_XMLSPR_00018 |
| TR_APRXML_00019 | TPS_XMLSPR_00019 |
| TR_APRXML_00022 | TPS_XMLSPR_00022 |
| TR_APRXML_00023 | TPS_XMLSPR_00023 |
| TR_APRXML_00024 | TPS_XMLSPR_00024 |
| TR_APRXML_00025 | TPS_XMLSPR_00025 |
| TR_APRXML_00026 | TPS_XMLSPR_00026 |
| TR_APRXML_00027 | TPS_XMLSPR_00027 |
| TR_APRXML_00028 | TPS_XMLSPR_00028 |
| TR_APRXML_00029 | TPS_XMLSPR_00029 |
| TR_APRXML_00030 | TPS_XMLSPR_00030 |
| TR_APRXML_00031 | TPS_XMLSPR_00031 |
| TR_APRXML_00032 | TPS_XMLSPR_00032 |

glyph[triangleinv]

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000144_f5f4bf49a8cfba29e2ca69f72674b402298183c4a7df89a1eaa86869fec92f66.png)

glyph[triangle]

Table A.1: Specification Item Mapping: Document migration from TR to TPS

| Previous ID     | Effective ID     |
|-----------------|------------------|
| TR_APRXML_00033 | TPS_XMLSPR_00033 |
| TR_APRXML_00034 | TPS_XMLSPR_00034 |
| TR_APRXML_00035 | TPS_XMLSPR_00035 |
| TR_APRXML_00036 | TPS_XMLSPR_00036 |
| TR_APRXML_00037 | TPS_XMLSPR_00037 |
| TR_APRXML_00038 | TPS_XMLSPR_00038 |
| TR_APRXML_00039 | TPS_XMLSPR_00039 |
| TR_APRXML_00040 | TPS_XMLSPR_00040 |
| TR_APRXML_00041 | TPS_XMLSPR_00041 |
| TR_APRXML_00042 | TPS_XMLSPR_00042 |
| TR_APRXML_00043 | TPS_XMLSPR_00043 |
| TR_APRXML_00044 | TPS_XMLSPR_00044 |
| TR_APRXML_00045 | TPS_XMLSPR_00045 |
| TR_APRXML_00046 | TPS_XMLSPR_00046 |
| TR_APRXML_00047 | TPS_XMLSPR_00047 |
| TR_APRXML_00054 | TPS_XMLSPR_00054 |

## A.2 Specification Item History of this Document according to AUTOSAR R21-11

## A.2.1 Added Traceables in R21-11

none

## A.2.2 Changed Traceables in R21-11

Table A.2: Changed Traceables in R21-11

| Number             | Heading                                        |
|--------------------|------------------------------------------------|
| [TPS_XMLSPR_00026] | XML Schema production rule: custom simple type |
| [TPS_XMLSPR_00028] | Optional XML elements                          |
| [TPS_XMLSPR_00044] | XML Configuration of instance references       |

## A.2.3 Deleted Traceables in R21-11

none

![Image](AUTOSAR_TPS_XMLSchemaProductionRules_artifacts/image_000145_d9461527e24045b8441c6675e0f2d3fddff7ba9a1c731ed8448f37aa5cf05be6.png)

## A.3 Specification Item History of this Document according to AUTOSAR R22-11

## A.3.1 Added Traceables in R22-11

none

## A.3.2 Changed Traceables in R22-11

Table A.3: Changed Traceables in R22-11

| Number             | Heading                                                         |
|--------------------|-----------------------------------------------------------------|
| [TPS_XMLSPR_00001] | XML Schema production rule: xsd:group                           |
| [TPS_XMLSPR_00002] | XML Schema production rule: xsd:attributeGroup                  |
| [TPS_XMLSPR_00003] | XML Schema production rule: xsd:complexType                     |
| [TPS_XMLSPR_00024] | XML Schema production rule: xsd:complexType with simple content |
| [TPS_XMLSPR_00025] | XML Schema production rule: enumeration of subtypes             |

## A.3.3 Deleted Traceables in R22-11

none