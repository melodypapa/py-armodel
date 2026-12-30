from __future__ import annotations

from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import MultilanguageReferrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, RefType
from armodel.models.M2.MSR.Documentation.Chapters import PredefinedChapter


class StandardNameEnum(AREnum):
    """
    This enumeration lists all allowed standard abbreviations.
    """

    # StandardNameEnum method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.157, p.172
    # Spec verified: R26-11
    # Releases: R4.3.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on StructuredReq.appliesTo / AppliedStandard.appliesTo
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] validateEnumValue    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11

    # AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); R4.3.0-R26-11 XSD (active).
    # This values represents the Adaptive Platform. Tags: atp.EnumerationLiteralIndex=0
    AP = "AP"
    # AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); R4.3.0-R26-11 XSD (active).
    # This Value represents the Classic Platform. Tags: atp.EnumerationLiteralIndex=1
    CP = "CP"
    # AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); R4.3.0-R26-11 XSD (active).
    # This values represents the Foundation. Tags: atp.EnumerationLiteralIndex=2
    FO = "FO"
    # AUTOSAR releases: R22-11, R23-11 (active PDF literal); R4.3.0-R23-11 XSD (active), R24-11-R26-11 XSD (atp.Status=removed; compatibility path).
    # This Values represents the Testing of the Adaptive Platform. Tags: atp.EnumerationLiteralIndex=3
    TA = "TA"
    # AUTOSAR releases: R22-11, R23-11 (active PDF literal); R4.3.0-R23-11 XSD (active), R24-11-R26-11 XSD (atp.Status=removed; compatibility path).
    # This values represents the Testing of the Classic Platform. Tags: atp.EnumerationLiteralIndex=4
    TC = "TC"

    def __init__(self):
        super().__init__((StandardNameEnum.AP, StandardNameEnum.CP, StandardNameEnum.FO))

    def validateEnumValue(self, value: str) -> bool:
        """Accept active literals and removed R24-11-R26-11 XSD tokens for R23-11 round-trip compatibility."""
        return super().validateEnumValue(value) or value in (StandardNameEnum.TA, StandardNameEnum.TC)


class Documentation(ARElement):
    """
    This meta-class represents the ability to handle a so called standalone documentation. Standalone means, that such a documentation is not embedded in another ARElement or identifiable object. The standalone documentation is an entity of its own which denotes its context by reference to other objects and instances.
    """

    # Documentation method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.28, p.439
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer
    # [x] createContext                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer
    # [x] getContexts                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setDocumentationContent     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer
    # [x] getDocumentationContent     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This is the context of the particular documentation.
        self.contexts: List[DocumentationContext] = []

        # This is the content of the documentation related to the specified contexts.
        self.documentationContent: Optional[PredefinedChapter] = None

    def createContext(self, short_name: str) -> DocumentationContext:
        """
        This is the context of the particular documentation.

        Args:
            short_name: The short name of the DocumentationContext

        Returns:
            The created (or existing) DocumentationContext
        """
        for item in self.contexts:
            if item.getShortName() == short_name:
                return item
        item = DocumentationContext(self, short_name)
        self.contexts.append(item)
        return item

    def getContexts(self) -> List[DocumentationContext]:
        """
        This is the context of the particular documentation.

        Returns:
            The contexts of the particular documentation
        """
        return self.contexts

    def setDocumentationContent(self, value: Optional[PredefinedChapter]) -> Documentation:
        """
        This is the content of the documentation related to the specified contexts.

        A None value is a no-op and does not overwrite an existing documentationContent.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.documentationContent = value
        return self

    def getDocumentationContent(self) -> Optional[PredefinedChapter]:
        """
        This is the content of the documentation related to the specified contexts.

        Returns:
            The content of the documentation related to the specified contexts
        """
        return self.documentationContent


class DocumentationContext(MultilanguageReferrable):
    """
    This class represents the ability to denote a context of a so called standalone documentation. Note that this is an <<atpMixed>>. The contents needs to be considered as ordered.
    """

    # DocumentationContext method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.56, p.327
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setFeatureIRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFeatureIRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIdentifiableRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIdentifiableRef      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This refers to a particular feature (instance in the M0 model) to which is the context of the documentation. InstanceRef implemented by: AnyInstanceRef
        self.featureIRef: Optional[AnyInstanceRef] = None

        # This is an identifiable object which is part of the context of the documentation.
        self.identifiableRef: Optional[RefType] = None

    def setFeatureIRef(self, value: Optional[AnyInstanceRef]) -> DocumentationContext:
        """
        This refers to a particular feature (instance in the M0 model) to which is the context of the documentation. InstanceRef implemented by: AnyInstanceRef

        A None value is a no-op and does not overwrite an existing featureIRef.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.featureIRef = value
        return self

    def getFeatureIRef(self) -> Optional[AnyInstanceRef]:
        """
        This refers to a particular feature (instance in the M0 model) to which is the context of the documentation. InstanceRef implemented by: AnyInstanceRef

        Returns:
            The feature (instance in the M0 model) to which is the context of the documentation
        """
        return self.featureIRef

    def setIdentifiableRef(self, value: Optional[RefType]) -> DocumentationContext:
        """
        This is an identifiable object which is part of the context of the documentation.

        A None value is a no-op and does not overwrite an existing identifiableRef.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.identifiableRef = value
        return self

    def getIdentifiableRef(self) -> Optional[RefType]:
        """
        This is an identifiable object which is part of the context of the documentation.

        Returns:
            The identifiable object which is part of the context of the documentation
        """
        return self.identifiableRef
