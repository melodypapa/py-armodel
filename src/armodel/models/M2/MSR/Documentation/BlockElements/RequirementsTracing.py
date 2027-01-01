from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

from abc import ABC
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (
    Identifiable,
    MultilanguageReferrable,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.MSR.Documentation.BlockElements.OasisExchangeTable import Table
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import StandardNameEnum
    from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock


class Traceable(MultilanguageReferrable, ABC):
    """
    This meta class represents the ability to be subject to tracing within an AUTOSAR model. Note that it is expected that its subclasses inherit either from MultilanguageReferrable or from Identifiable. Nevertheless it also inherits from MultilanguageReferrable in order to provide a common reference target for all Traceables.
    """

    # Traceable method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.29, p.313
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getTraceRefs     [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] addTraceRef      [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11

    def __init__(self, parent, short_name: str):
        if type(self) is Traceable:
            raise TypeError("Traceable is an abstract class.")
        super().__init__(parent, short_name)

        # This association represents the ability to trace to upstream requirements / constraints. This supports for example the bottom up tracing ProjectObjectives <- MainRequirements <- Features <- RequirementSpecs <- BSW/AI Tags: xml.sequenceOffset=20
        self.traceRefs: List[RefType] = []

    def getTraceRefs(self) -> List[RefType]:
        """
        This association represents the ability to trace to upstream requirements / constraints. This supports for example the bottom up tracing ProjectObjectives <- MainRequirements <- Features <- RequirementSpecs <- BSW/AI Tags: xml.sequenceOffset=20

        Returns:
            The upstream requirements / constraints references
        """
        return self.traceRefs

    def addTraceRef(self, value: Optional[RefType]) -> Traceable:
        """
        This association represents the ability to trace to upstream requirements / constraints. This supports for example the bottom up tracing ProjectObjectives <- MainRequirements <- Features <- RequirementSpecs <- BSW/AI Tags: xml.sequenceOffset=20 A None value is a no-op and is not appended.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.traceRefs.append(value)
        return self


class TraceableText(Traceable, Identifiable, VariationPointCapable):
    """
    Represents a paragraph level text which can be referenced in order to establish tracing. It supports specific tracing of document items as specified in [TPS_STDT_00098]. The following approach applies: • shortName : represents the tag for tracing • longName : represents the headline • category : represents the kind of the tagged text
    """

    # TraceableText method parity checklist:
    # Spec: R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.30, p.334
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getText   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setText   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This represents the text to which the tag applies. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false
        self.text: Optional[DocumentationBlock] = None

    def getText(self) -> Optional[DocumentationBlock]:
        """
        This represents the text to which the tag applies. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.text

    def setText(self, value: Optional[DocumentationBlock]) -> TraceableText:
        """
        This represents the text to which the tag applies. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false A None value is a no-op and does not overwrite an existing text.
        """
        if value is not None:
            self.text = value
        return self


class StructuredReq(Traceable, Identifiable, VariationPointCapable):
    """
    This represents a structured requirement. This is intended for a case where specific requirements for features are collected. Note that this can be rendered as a labeled list.
    """

    # StructuredReq method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.156, p.172
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getAppliesTos          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addAppliesTo           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getConflicts           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setConflicts           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDate                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDate                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDependencies        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDependencies        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDescription         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDescription         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getImportance          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setImportance          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getIssuedBy            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setIssuedBy            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getRationale           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setRationale           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getRemark              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setRemark              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSupportingMaterial  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSupportingMaterial  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTestedItemRefs      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addTestedItemRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getType                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setType                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getUseCase             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setUseCase             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This attribute represents the platform the requirement is assigned to. Tags: xml.namePlural=APPLIES-TO-DEPENDENCIES xml.sequenceOffset=25
        self.appliesTos: List[StandardNameEnum] = []

        # This represents an informal specification of conflicts. Tags: atp.Splitkey=conflicts xml.sequenceOffset=40
        self.conflicts: Optional[DocumentationBlock] = None

        # This represents the date when the requirement was initiated.
        self.date: Optional[DateTime] = None

        # This represents an informal specification of dependencies. Note that upstream tracing should be formalized in the property trace provided by the superclass Traceable. Tags: atp.Splitkey=dependencies xml.sequenceOffset=30
        self.dependencies: Optional[DocumentationBlock] = None

        # This represents the general description of the requirement. Tags: atp.Splitkey=description xml.sequenceOffset=10
        self.description: Optional[DocumentationBlock] = None

        # This allows to represent the importance of the requirement. Tags: xml.sequenceOffset=8
        self.importance: Optional[String] = None

        # This represents the person, organization or authority which issued the requirement. Tags: xml.sequenceOffset=6
        self.issuedBy: Optional[String] = None

        # This represents the rationale of the requirement. Tags: atp.Splitkey=rationale xml.sequenceOffset=20
        self.rationale: Optional[DocumentationBlock] = None

        # This represents an informal remark. Note that this is not modeled as annotation, since these remark is still essential part of the requirement. Tags: atp.Splitkey=remark xml.sequenceOffset=60
        self.remark: Optional[DocumentationBlock] = None

        # This represents an informal specification of the supporting material. Tags: atp.Splitkey=supportingMaterial xml.sequenceOffset=50
        self.supportingMaterial: Optional[DocumentationBlock] = None

        # This association represents the ability to trace on the same specification level. This supports for example the of acceptance tests. Tags: atp.Splitkey=testedItem xml.sequenceOffset=70
        self.testedItemRefs: List[RefType] = []

        # This attribute allows to denote the type of requirement to denote for example is it an "enhancement", "new feature" etc. Tags: xml.sequenceOffset=7
        self.type: Optional[String] = None

        # This describes the relevant use cases. Note that formal references to use cases should be done in the trace relation. Tags: atp.Splitkey=useCase xml.sequenceOffset=35
        self.useCase: Optional[DocumentationBlock] = None

    def getAppliesTos(self) -> List[StandardNameEnum]:
        """
        This attribute represents the platform the requirement is assigned to. Tags: xml.namePlural=APPLIES-TO-DEPENDENCIES xml.sequenceOffset=25
        """
        return self.appliesTos

    def addAppliesTo(self, value: Optional[StandardNameEnum]) -> StructuredReq:
        """
        This attribute represents the platform the requirement is assigned to. Tags: xml.namePlural=APPLIES-TO-DEPENDENCIES xml.sequenceOffset=25 A None value is a no-op and is not appended.
        """
        if value is not None:
            self.appliesTos.append(value)
        return self

    def getConflicts(self) -> Optional[DocumentationBlock]:
        """
        This represents an informal specification of conflicts. Tags: atp.Splitkey=conflicts xml.sequenceOffset=40
        """
        return self.conflicts

    def setConflicts(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This represents an informal specification of conflicts. Tags: atp.Splitkey=conflicts xml.sequenceOffset=40 A None value is a no-op and does not overwrite an existing conflicts.
        """
        if value is not None:
            self.conflicts = value
        return self

    def getDate(self) -> Optional[DateTime]:
        """
        This represents the date when the requirement was initiated.
        """
        return self.date

    def setDate(self, value: Optional[DateTime]) -> StructuredReq:
        """
        This represents the date when the requirement was initiated. A None value is a no-op and does not overwrite an existing date.
        """
        if value is not None:
            self.date = value
        return self

    def getDependencies(self) -> Optional[DocumentationBlock]:
        """
        This represents an informal specification of dependencies. Note that upstream tracing should be formalized in the property trace provided by the superclass Traceable. Tags: atp.Splitkey=dependencies xml.sequenceOffset=30
        """
        return self.dependencies

    def setDependencies(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This represents an informal specification of dependencies. Note that upstream tracing should be formalized in the property trace provided by the superclass Traceable. Tags: atp.Splitkey=dependencies xml.sequenceOffset=30 A None value is a no-op and does not overwrite an existing dependencies.
        """
        if value is not None:
            self.dependencies = value
        return self

    def getDescription(self) -> Optional[DocumentationBlock]:
        """
        This represents the general description of the requirement. Tags: atp.Splitkey=description xml.sequenceOffset=10
        """
        return self.description

    def setDescription(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This represents the general description of the requirement. Tags: atp.Splitkey=description xml.sequenceOffset=10 A None value is a no-op and does not overwrite an existing description.
        """
        if value is not None:
            self.description = value
        return self

    def getImportance(self) -> Optional[String]:
        """
        This allows to represent the importance of the requirement. Tags: xml.sequenceOffset=8
        """
        return self.importance

    def setImportance(self, value: Optional[String]) -> StructuredReq:
        """
        This allows to represent the importance of the requirement. Tags: xml.sequenceOffset=8 A None value is a no-op and does not overwrite an existing importance.
        """
        if value is not None:
            self.importance = value
        return self

    def getIssuedBy(self) -> Optional[String]:
        """
        This represents the person, organization or authority which issued the requirement. Tags: xml.sequenceOffset=6
        """
        return self.issuedBy

    def setIssuedBy(self, value: Optional[String]) -> StructuredReq:
        """
        This represents the person, organization or authority which issued the requirement. Tags: xml.sequenceOffset=6 A None value is a no-op and does not overwrite an existing issuedBy.
        """
        if value is not None:
            self.issuedBy = value
        return self

    def getRationale(self) -> Optional[DocumentationBlock]:
        """
        This represents the rationale of the requirement. Tags: atp.Splitkey=rationale xml.sequenceOffset=20
        """
        return self.rationale

    def setRationale(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This represents the rationale of the requirement. Tags: atp.Splitkey=rationale xml.sequenceOffset=20 A None value is a no-op and does not overwrite an existing rationale.
        """
        if value is not None:
            self.rationale = value
        return self

    def getRemark(self) -> Optional[DocumentationBlock]:
        """
        This represents an informal remark. Note that this is not modeled as annotation, since these remark is still essential part of the requirement. Tags: atp.Splitkey=remark xml.sequenceOffset=60
        """
        return self.remark

    def setRemark(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This represents an informal remark. Note that this is not modeled as annotation, since these remark is still essential part of the requirement. Tags: atp.Splitkey=remark xml.sequenceOffset=60 A None value is a no-op and does not overwrite an existing remark.
        """
        if value is not None:
            self.remark = value
        return self

    def getSupportingMaterial(self) -> Optional[DocumentationBlock]:
        """
        This represents an informal specification of the supporting material. Tags: atp.Splitkey=supportingMaterial xml.sequenceOffset=50
        """
        return self.supportingMaterial

    def setSupportingMaterial(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This represents an informal specification of the supporting material. Tags: atp.Splitkey=supportingMaterial xml.sequenceOffset=50 A None value is a no-op and does not overwrite an existing supportingMaterial.
        """
        if value is not None:
            self.supportingMaterial = value
        return self

    def getTestedItemRefs(self) -> List[RefType]:
        """
        This association represents the ability to trace on the same specification level. This supports for example the of acceptance tests. Tags: atp.Splitkey=testedItem xml.sequenceOffset=70
        """
        return self.testedItemRefs

    def addTestedItemRef(self, value: Optional[RefType]) -> StructuredReq:
        """
        This association represents the ability to trace on the same specification level. This supports for example the of acceptance tests. Tags: atp.Splitkey=testedItem xml.sequenceOffset=70 A None value is a no-op and is not appended.
        """
        if value is not None:
            self.testedItemRefs.append(value)
        return self

    def getType(self) -> Optional[String]:
        """
        This attribute allows to denote the type of requirement to denote for example is it an "enhancement", "new feature" etc. Tags: xml.sequenceOffset=7
        """
        return self.type

    def setType(self, value: Optional[String]) -> StructuredReq:
        """
        This attribute allows to denote the type of requirement to denote for example is it an "enhancement", "new feature" etc. Tags: xml.sequenceOffset=7 A None value is a no-op and does not overwrite an existing type.
        """
        if value is not None:
            self.type = value
        return self

    def getUseCase(self) -> Optional[DocumentationBlock]:
        """
        This describes the relevant use cases. Note that formal references to use cases should be done in the trace relation. Tags: atp.Splitkey=useCase xml.sequenceOffset=35
        """
        return self.useCase

    def setUseCase(self, value: Optional[DocumentationBlock]) -> StructuredReq:
        """
        This describes the relevant use cases. Note that formal references to use cases should be done in the trace relation. Tags: atp.Splitkey=useCase xml.sequenceOffset=35 A None value is a no-op and does not overwrite an existing useCase.
        """
        if value is not None:
            self.useCase = value
        return self


class TraceableTable(Traceable, Identifiable, Paginateable):
    """
    This meta-class represents a table which can be referenced in order to establish requirements tracing. It supports specific kinds of tracing such as requirements / constraints. The following approach applies: • shortName : represents the tag for tracing • longName : represents the headline • category : represents the kind of the tagged table
    """

    # TraceableTable method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.31, p.334
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getTable     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTable     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # NOTE: getTraceRefs/addTraceRef are inherited from Traceable (XSD TRACEABLE group),
    # so they have no rows here; their reader/writer coverage lives in
    # readTraceableTable/setTraceableTable.

    def __init__(self, parent, short_name: str):
        # The Paginateable/DocumentViewSelectable members initialize via the cooperative
        # chain: they sit after Referrable in this class's MRO.
        super().__init__(parent, short_name)

        # This represents a table with a traceable table. Tags: atp.Splitkey=table
        self.table: Optional[Table] = None

    def getTable(self) -> Optional[Table]:
        """
        This represents a table with a traceable table. Tags: atp.Splitkey=table
        """
        return self.table

    def setTable(self, value: Optional[Table]) -> TraceableTable:
        """
        This represents a table with a traceable table. Tags: atp.Splitkey=table A None value is a no-op and does not overwrite an existing table.
        """
        if value is not None:
            self.table = value
        return self
