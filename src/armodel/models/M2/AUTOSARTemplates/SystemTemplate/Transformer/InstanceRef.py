from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInPortInterfaceRef, DataPrototypeReference


class DataPrototypeInSenderReceiverInterfaceInstanceRef(AtpInstanceRef, DataPrototypeInPortInterfaceRef):

    # DataPrototypeInSenderReceiverInterfaceInstanceRef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.20, p.788
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [—] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBaseRef                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setBaseRef                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextDataPrototypeInSrRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextDataPrototypeInSrRefs [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRootDataPrototypeInSrRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRootDataPrototypeInSrRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTargetDataPrototypeInSrRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetDataPrototypeInSrRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Stereotypes: atpDerived
        self.baseRef: Optional[RefType] = None

        # This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        self.contextDataPrototypeInSrRefs: List[RefType] = []

        # Tags: xml.sequenceOffset=10
        self.rootDataPrototypeInSrRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=30
        self.targetDataPrototypeInSrRef: Optional[RefType] = None

    def getBaseRef(self) -> Optional[RefType]:
        """
        Stereotypes: atpDerived
        """
        return self.baseRef

    def setBaseRef(self, value: Optional[RefType]) -> "DataPrototypeInSenderReceiverInterfaceInstanceRef":
        """
        Stereotypes: atpDerived
        A None value is a no-op and does not overwrite an existing baseRef.
        """
        if value is not None:
            self.baseRef = value
        return self

    def getContextDataPrototypeInSrRefs(self) -> List[RefType]:
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        """
        return self.contextDataPrototypeInSrRefs

    def addContextDataPrototypeInSrRefs(self, value: Optional[RefType]) -> "DataPrototypeInSenderReceiverInterfaceInstanceRef":
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not add to contextDataPrototypeInSrRefs.
        """
        if value is not None:
            self.contextDataPrototypeInSrRefs.append(value)
        return self

    def getRootDataPrototypeInSrRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=10
        """
        return self.rootDataPrototypeInSrRef

    def setRootDataPrototypeInSrRef(self, value: Optional[RefType]) -> "DataPrototypeInSenderReceiverInterfaceInstanceRef":
        """
        Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing rootDataPrototypeInSrRef.
        """
        if value is not None:
            self.rootDataPrototypeInSrRef = value
        return self

    def getTargetDataPrototypeInSrRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=30
        """
        return self.targetDataPrototypeInSrRef

    def setTargetDataPrototypeInSrRef(self, value: Optional[RefType]) -> "DataPrototypeInSenderReceiverInterfaceInstanceRef":
        """
        Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing targetDataPrototypeInSrRef.
        """
        if value is not None:
            self.targetDataPrototypeInSrRef = value
        return self


class DataPrototypeInClientServerInterfaceInstanceRef(AtpInstanceRef, DataPrototypeInPortInterfaceRef):

    # DataPrototypeInClientServerInterfaceInstanceRef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.21, p.788
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [—] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBaseRef                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setBaseRef                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextDataPrototypeInCsRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextDataPrototypeInCsRefs [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRootDataPrototypeInCsRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRootDataPrototypeInCsRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTargetDataPrototypeInCsRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetDataPrototypeInCsRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Stereotypes: atpDerived
        self.baseRef: Optional[RefType] = None

        # This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        self.contextDataPrototypeInCsRefs: List[RefType] = []

        # Tags: xml.sequenceOffset=10
        self.rootDataPrototypeInCsRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=30
        self.targetDataPrototypeInCsRef: Optional[RefType] = None

    def getBaseRef(self) -> Optional[RefType]:
        """
        Stereotypes: atpDerived
        """
        return self.baseRef

    def setBaseRef(self, value: Optional[RefType]) -> "DataPrototypeInClientServerInterfaceInstanceRef":
        """
        Stereotypes: atpDerived
        A None value is a no-op and does not overwrite an existing baseRef.
        """
        if value is not None:
            self.baseRef = value
        return self

    def getContextDataPrototypeInCsRefs(self) -> List[RefType]:
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        """
        return self.contextDataPrototypeInCsRefs

    def addContextDataPrototypeInCsRefs(self, value: Optional[RefType]) -> "DataPrototypeInClientServerInterfaceInstanceRef":
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not add to contextDataPrototypeInCsRefs.
        """
        if value is not None:
            self.contextDataPrototypeInCsRefs.append(value)
        return self

    def getRootDataPrototypeInCsRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=10
        """
        return self.rootDataPrototypeInCsRef

    def setRootDataPrototypeInCsRef(self, value: Optional[RefType]) -> "DataPrototypeInClientServerInterfaceInstanceRef":
        """
        Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing rootDataPrototypeInCsRef.
        """
        if value is not None:
            self.rootDataPrototypeInCsRef = value
        return self

    def getTargetDataPrototypeInCsRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=30
        """
        return self.targetDataPrototypeInCsRef

    def setTargetDataPrototypeInCsRef(self, value: Optional[RefType]) -> "DataPrototypeInClientServerInterfaceInstanceRef":
        """
        Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing targetDataPrototypeInCsRef.
        """
        if value is not None:
            self.targetDataPrototypeInCsRef = value
        return self


class ImplementationDataTypeElementInPortInterfaceRef(DataPrototypeReference):
    """
    This meta-class represents the ability to refer to the internal structure of an AutosarDataPrototype which is typed by an ImplementationDatatype in the context of a PortInterface. In other words, this meta-class shall not be used to model a reference to the AutosarDataPrototype as a target itself, even if the AutosarDataPrototype is typed by an ImplementationDataType and even if that ImplementationDataType represents a composite data type.
    """

    # ImplementationDataTypeElementInPortInterfaceRef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.22, p.789
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextImplementationDataElementRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextImplementationDataElementRefs [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRootDataPrototypeRef               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRootDataPrototypeRef               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTargetImplementationDataTypeElementRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetImplementationDataTypeElementRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        self.contextImplementationDataElementRefs: List[RefType] = []

        # This refers to the AutosarDataPrototype which is typed by the ImplementationDatatype. The targetDataPrototype and all defined contextDataPrototypes can be found within this rootDataPrototype. Tags: xml.sequenceOffset=10
        self.rootDataPrototypeRef: Optional[RefType] = None

        # This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and the target is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=30
        self.targetImplementationDataTypeElementRef: Optional[RefType] = None

    def getContextImplementationDataElementRefs(self) -> List[RefType]:
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        """
        return self.contextImplementationDataElementRefs

    def addContextImplementationDataElementRefs(self, value: Optional[RefType]) -> "ImplementationDataTypeElementInPortInterfaceRef":
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not add to contextImplementationDataElementRefs.
        """
        if value is not None:
            self.contextImplementationDataElementRefs.append(value)
        return self

    def getRootDataPrototypeRef(self) -> Optional[RefType]:
        """
        This refers to the AutosarDataPrototype which is typed by the ImplementationDatatype. The targetDataPrototype and all defined contextDataPrototypes can be found within this rootDataPrototype. Tags: xml.sequenceOffset=10
        """
        return self.rootDataPrototypeRef

    def setRootDataPrototypeRef(self, value: Optional[RefType]) -> "ImplementationDataTypeElementInPortInterfaceRef":
        """
        This refers to the AutosarDataPrototype which is typed by the ImplementationDatatype. The targetDataPrototype and all defined contextDataPrototypes can be found within this rootDataPrototype. Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing rootDataPrototypeRef.
        """
        if value is not None:
            self.rootDataPrototypeRef = value
        return self

    def getTargetImplementationDataTypeElementRef(self) -> Optional[RefType]:
        """
        This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and the target is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=30
        """
        return self.targetImplementationDataTypeElementRef

    def setTargetImplementationDataTypeElementRef(self, value: Optional[RefType]) -> "ImplementationDataTypeElementInPortInterfaceRef":
        """
        This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and the target is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing targetImplementationDataTypeElementRef.
        """
        if value is not None:
            self.targetImplementationDataTypeElementRef = value
        return self


class ApplicationDataPrototypeInSystemInstanceRef(AtpInstanceRef):
    """
    If the referenced target DataPrototype is the root AutosarDataPrototype that is part of a PortInterface in a SwComponentPrototype then the contextComponent reference and the contextPort reference shall be provided.

    If the referenced DataPrototype is part of a root AutosarDataPrototype that is part of a PortInterface in a SwComponentPrototype then the contextComponent reference, the contextPort reference and the rootDataPrototype shall be provided. The referenced ApplicationCompositeElementDataPrototype can be arbitrarily nested within a DataPrototype . In such a case additional contextDataPrototype references shall be provided.
    """

    # ApplicationDataPrototypeInSystemInstanceRef method parity checklist:
    # Spec: R4.3.1/AUTOSAR_TPS_SystemTemplate.pdf, Table B.6, p.613 (R4.3.1)
    # Spec verified: R4.3.1
    # Releases: R4.3.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getBaseRef                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] setBaseRef                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getContextComponentRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] addContextComponentRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getContextCompositionRef      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] setContextCompositionRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getContextDataPrototypeRefs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] addContextDataPrototypeRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getContextPortRef             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] setContextPortRef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getRootDataPrototypeRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] setRootDataPrototypeRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getTargetDataPrototypeRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] setTargetDataPrototypeRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1

    def __init__(self):
        super().__init__()

        # Stereotypes: atpDerived Tags: xml.sequenceOffset=10
        self.baseRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=30
        self.contextComponentRefs: List[RefType] = []

        # Tags: xml.sequenceOffset=20
        self.contextCompositionRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=60
        self.contextDataPrototypeRefs: List[RefType] = []

        # Tags: xml.sequenceOffset=40
        self.contextPortRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=50
        self.rootDataPrototypeRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=70
        self.targetDataPrototypeRef: Optional[RefType] = None

    def getBaseRef(self) -> Optional[RefType]:
        """Stereotypes: atpDerived Tags: xml.sequenceOffset=10"""
        return self.baseRef

    def setBaseRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Stereotypes: atpDerived Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing baseRef."""
        if value is not None:
            self.baseRef = value
        return self

    def getContextComponentRefs(self) -> List[RefType]:
        """Tags: xml.sequenceOffset=30"""
        return self.contextComponentRefs

    def addContextComponentRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Tags: xml.sequenceOffset=30
        A None value is a no-op and does not append anything."""
        if value is not None:
            self.contextComponentRefs.append(value)
        return self

    def getContextCompositionRef(self) -> Optional[RefType]:
        """Tags: xml.sequenceOffset=20"""
        return self.contextCompositionRef

    def setContextCompositionRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing contextCompositionRef."""
        if value is not None:
            self.contextCompositionRef = value
        return self

    def getContextDataPrototypeRefs(self) -> List[RefType]:
        """Tags: xml.sequenceOffset=60"""
        return self.contextDataPrototypeRefs

    def addContextDataPrototypeRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Tags: xml.sequenceOffset=60
        A None value is a no-op and does not append anything."""
        if value is not None:
            self.contextDataPrototypeRefs.append(value)
        return self

    def getContextPortRef(self) -> Optional[RefType]:
        """Tags: xml.sequenceOffset=40"""
        return self.contextPortRef

    def setContextPortRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Tags: xml.sequenceOffset=40
        A None value is a no-op and does not overwrite an existing contextPortRef."""
        if value is not None:
            self.contextPortRef = value
        return self

    def getRootDataPrototypeRef(self) -> Optional[RefType]:
        """Tags: xml.sequenceOffset=50"""
        return self.rootDataPrototypeRef

    def setRootDataPrototypeRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Tags: xml.sequenceOffset=50
        A None value is a no-op and does not overwrite an existing rootDataPrototypeRef."""
        if value is not None:
            self.rootDataPrototypeRef = value
        return self

    def getTargetDataPrototypeRef(self) -> Optional[RefType]:
        """Tags: xml.sequenceOffset=70"""
        return self.targetDataPrototypeRef

    def setTargetDataPrototypeRef(self, value: Optional[RefType]) -> "ApplicationDataPrototypeInSystemInstanceRef":
        """Tags: xml.sequenceOffset=70
        A None value is a no-op and does not overwrite an existing targetDataPrototypeRef."""
        if value is not None:
            self.targetDataPrototypeRef = value
        return self
