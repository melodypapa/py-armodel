# This module contains AUTOSAR Diagnostic Extract Template classes for instance references
# It defines the PModeInSystemInstanceRef used by DiagnosticEnvSwcModeElement

from typing import List, Optional
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

__all__ = ["PModeInSystemInstanceRef", "DataPrototypeInSystemInstanceRef", "SwcServiceDependencyInCompositionInstanceRef"]


class PModeInSystemInstanceRef(AtpInstanceRef):
    """
    Instance reference to a mode declaration of a concrete System context, reached
    through an optional RootSwCompositionPrototype context composition, a chain of
    SwComponentPrototypes and an optional provided port.
    Aggregated by DiagnosticEnvSwcModeElement.mode.
    """

    # PModeInSystemInstanceRef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate (DiagnosticExtract::InstanceRefs), AUTOSAR_00052.xsd line 87429 (XSD-only; no own table in repo corpus)
    # XSD verified: AUTOSAR_00052.xsd
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                           [x] impl  [—] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBaseRef                         [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBaseRef                         [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextCompositionRef           [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextCompositionRef           [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextComponentRefs            [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextComponentRef             [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextPPortRef                 [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextPPortRef                 [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextModeDeclarationGroupRef  [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextModeDeclarationGroupRef  [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTargetModeRef                   [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetModeRef                   [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The System that is the base of this instance ref. Stereotypes: atpDerived (derived attribute, no XML element).
        self.baseRef: Optional[RefType] = None

        # This represents the context RootSwCompositionPrototype (xml.sequenceOffset=20).
        self.contextCompositionRef: Optional[RefType] = None

        # This represents the chain of context SwComponentPrototypes (xml.sequenceOffset=30, 0..*).
        self.contextComponentRefs: List[RefType] = []

        # This represents the context provided port prototype (xml.sequenceOffset=40).
        self.contextPPortRef: Optional[RefType] = None

        # This represents the context ModeDeclarationGroupPrototype (xml.sequenceOffset=50).
        self.contextModeDeclarationGroupRef: Optional[RefType] = None

        # This represents the target mode declaration (xml.sequenceOffset=60).
        self.targetModeRef: Optional[RefType] = None

    def getBaseRef(self) -> Optional[RefType]:
        return self.baseRef

    def setBaseRef(self, value: Optional[RefType]) -> "PModeInSystemInstanceRef":
        if value is not None:
            self.baseRef = value
        return self

    def getContextCompositionRef(self) -> Optional[RefType]:
        return self.contextCompositionRef

    def setContextCompositionRef(self, value: Optional[RefType]) -> "PModeInSystemInstanceRef":
        if value is not None:
            self.contextCompositionRef = value
        return self

    def getContextComponentRefs(self) -> List[RefType]:
        return self.contextComponentRefs

    def addContextComponentRef(self, value: Optional[RefType]) -> "PModeInSystemInstanceRef":
        if value is not None:
            self.contextComponentRefs.append(value)
        return self

    def getContextPPortRef(self) -> Optional[RefType]:
        return self.contextPPortRef

    def setContextPPortRef(self, value: Optional[RefType]) -> "PModeInSystemInstanceRef":
        if value is not None:
            self.contextPPortRef = value
        return self

    def getContextModeDeclarationGroupRef(self) -> Optional[RefType]:
        return self.contextModeDeclarationGroupRef

    def setContextModeDeclarationGroupRef(self, value: Optional[RefType]) -> "PModeInSystemInstanceRef":
        if value is not None:
            self.contextModeDeclarationGroupRef = value
        return self

    def getTargetModeRef(self) -> Optional[RefType]:
        return self.targetModeRef

    def setTargetModeRef(self, value: Optional[RefType]) -> "PModeInSystemInstanceRef":
        if value is not None:
            self.targetModeRef = value
        return self


class DataPrototypeInSystemInstanceRef(AtpInstanceRef):
    """
    Instance reference to a DataPrototype of a concrete System context, reached
    through an optional RootSwCompositionPrototype, a chain of SwComponentPrototypes,
    an optional port, an optional root DataPrototype and a chain of context DataPrototypes.
    Aggregated by DiagnosticEnvDataElementCondition.dataPrototypeIRef.
    """

    # DataPrototypeInSystemInstanceRef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate (DiagnosticExtract::InstanceRefs), AUTOSAR_00052.xsd line 27809 (XSD-only; no own table in repo corpus)
    # XSD verified: AUTOSAR_00052.xsd
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [—] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextRootCompositionRef   [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextRootCompositionRef   [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextComponentRefs        [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextComponentRef         [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextPortRef              [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextPortRef              [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRootDataPrototypeRef        [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRootDataPrototypeRef        [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextDataPrototypeRefs    [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextDataPrototypeRef     [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTargetDataPrototypeRef      [x] impl  [—] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetDataPrototypeRef      [x] impl  [—] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the context RootSwCompositionPrototype (xml.sequenceOffset=20).
        self.contextRootCompositionRef: Optional[RefType] = None

        # This represents the chain of context SwComponentPrototypes (xml.sequenceOffset=30, 0..*).
        self.contextComponentRefs: List[RefType] = []

        # This represents the PortPrototype that is contained in the InstanceRef (xml.sequenceOffset=40).
        self.contextPortRef: Optional[RefType] = None

        # This represents the root DataPrototype (xml.sequenceOffset=45).
        self.rootDataPrototypeRef: Optional[RefType] = None

        # This represents the chain of context DataPrototypes (xml.sequenceOffset=50, 0..*).
        self.contextDataPrototypeRefs: List[RefType] = []

        # This represents the target of the InstanceRef (xml.sequenceOffset=60).
        self.targetDataPrototypeRef: Optional[RefType] = None

    def getContextRootCompositionRef(self) -> Optional[RefType]:
        return self.contextRootCompositionRef

    def setContextRootCompositionRef(self, value: Optional[RefType]) -> "DataPrototypeInSystemInstanceRef":
        if value is not None:
            self.contextRootCompositionRef = value
        return self

    def getContextComponentRefs(self) -> List[RefType]:
        return self.contextComponentRefs

    def addContextComponentRef(self, value: Optional[RefType]) -> "DataPrototypeInSystemInstanceRef":
        if value is not None:
            self.contextComponentRefs.append(value)
        return self

    def getContextPortRef(self) -> Optional[RefType]:
        return self.contextPortRef

    def setContextPortRef(self, value: Optional[RefType]) -> "DataPrototypeInSystemInstanceRef":
        if value is not None:
            self.contextPortRef = value
        return self

    def getRootDataPrototypeRef(self) -> Optional[RefType]:
        return self.rootDataPrototypeRef

    def setRootDataPrototypeRef(self, value: Optional[RefType]) -> "DataPrototypeInSystemInstanceRef":
        if value is not None:
            self.rootDataPrototypeRef = value
        return self

    def getContextDataPrototypeRefs(self) -> List[RefType]:
        return self.contextDataPrototypeRefs

    def addContextDataPrototypeRef(self, value: Optional[RefType]) -> "DataPrototypeInSystemInstanceRef":
        if value is not None:
            self.contextDataPrototypeRefs.append(value)
        return self

    def getTargetDataPrototypeRef(self) -> Optional[RefType]:
        return self.targetDataPrototypeRef

    def setTargetDataPrototypeRef(self, value: Optional[RefType]) -> "DataPrototypeInSystemInstanceRef":
        if value is not None:
            self.targetDataPrototypeRef = value
        return self


class SwcServiceDependencyInCompositionInstanceRef(AtpInstanceRef):
    # SwcServiceDependencyInCompositionInstanceRef method parity checklist:
    # Spec: R4.2.1/AUTOSAR_TPS_DiagnosticExtractTemplate.pdf, Table D.2, p.206 (R4.2.1)
    # Spec verified: R4.2.1
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.2.1
    # [x] getBaseRef                           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.2.1
    # [x] setBaseRef                           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.2.1
    # [x] addContextSwComponentPrototypeRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.2.1
    # [x] getContextSwComponentPrototypeRefs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.2.1
    # [x] getRootContextRef                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.2.1
    # [x] setRootContextRef                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.2.1
    # [x] getTargetSwcServiceDependencyRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.2.1
    # [x] setTargetSwcServiceDependencyRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.2.1

    def __init__(self):
        super().__init__()

        # Tags: xml.sequenceOffset=10
        self.baseRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=30
        self.contextSwComponentPrototypeRefs: List[RefType] = []

        # This identifies the rootSoftwareComposition if the instanceRef is modelled in the System context. Tags: xml.sequenceOffset=20
        self.rootContextRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=40
        self.targetSwcServiceDependencyRef: Optional[RefType] = None

    def getBaseRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=10
        """
        return self.baseRef

    def setBaseRef(self, value: Optional[RefType]) -> "SwcServiceDependencyInCompositionInstanceRef":
        """
        Tags: xml.sequenceOffset=10

        A None value is a no-op and does not overwrite an existing baseRef.
        """
        if value is not None:
            self.baseRef = value
        return self

    def addContextSwComponentPrototypeRef(self, value: Optional[RefType]) -> "SwcServiceDependencyInCompositionInstanceRef":
        """
        Tags: xml.sequenceOffset=30

        A None value is a no-op and does not add to contextSwComponentPrototypeRefs.
        """
        if value is not None:
            self.contextSwComponentPrototypeRefs.append(value)
        return self

    def getContextSwComponentPrototypeRefs(self) -> List[RefType]:
        """
        Tags: xml.sequenceOffset=30
        """
        return self.contextSwComponentPrototypeRefs

    def getRootContextRef(self) -> Optional[RefType]:
        """
        This identifies the rootSoftwareComposition if the instanceRef is modelled in the System context. Tags: xml.sequenceOffset=20
        """
        return self.rootContextRef

    def setRootContextRef(self, value: Optional[RefType]) -> "SwcServiceDependencyInCompositionInstanceRef":
        """
        This identifies the rootSoftwareComposition if the instanceRef is modelled in the System context. Tags: xml.sequenceOffset=20

        A None value is a no-op and does not overwrite an existing rootContextRef.
        """
        if value is not None:
            self.rootContextRef = value
        return self

    def getTargetSwcServiceDependencyRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=40
        """
        return self.targetSwcServiceDependencyRef

    def setTargetSwcServiceDependencyRef(self, value: Optional[RefType]) -> "SwcServiceDependencyInCompositionInstanceRef":
        """
        Tags: xml.sequenceOffset=40

        A None value is a no-op and does not overwrite an existing targetSwcServiceDependencyRef.
        """
        if value is not None:
            self.targetSwcServiceDependencyRef = value
        return self
