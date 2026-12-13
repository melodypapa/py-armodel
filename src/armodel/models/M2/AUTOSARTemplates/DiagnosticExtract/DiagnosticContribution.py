from __future__ import annotations
from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    NameToken,
    PositiveInteger,
    RefType,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticCommonElement
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticCommonProps import DiagnosticCommonProps

__all__ = [
    "DiagnosticContributionSet",
    "DiagnosticProtocol",
    "DiagnosticServiceTable",
]


class DiagnosticServiceTable(DiagnosticCommonElement):
    """This meta-class represents a model of a diagnostic service table, i.e. the UDS services applicable for a given ECU. Tags: atp.recommendedPackage=DiagnosticServiceTables"""

    # DiagnosticServiceTable method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.16, p.59
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDiagnosticConnectionRefs     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addDiagnosticConnectionRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcuInstanceRef               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcuInstanceRef               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getProtocolKind                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProtocolKind                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceInstanceRefs          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addServiceInstanceRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the DiagnosticConnection that is taken for handling the data transmission for the enclosing DiagnosticServiceTable. It is possible to refer to more than one diagnostic Connections in order to support more than one diagnostic tester. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=diagnosticConnection.diagnosticConnection, diagnosticConnection.variationPoint.shortLabel vh.latestBindingTime=postBuild
        self.diagnosticConnectionRefs: List[RefType] = []

        # This represents the applicable EcuInstance for this DiagnosticServiceTable. Stereotypes: atpSplitable Tags: atp.Splitkey=ecuInstance
        self.ecuInstanceRef: Optional[RefType] = None

        # This identifies the applicable protocol.
        self.protocolKind: Optional[NameToken] = None

        # This represents the collection of DiagnosticService Instances to be considered in the scope of this Diagnostic ServiceTable, Stereotypes: atpSplitable Tags: atp.Splitkey=serviceInstance
        self.serviceInstanceRefs: List[RefType] = []

    def getDiagnosticConnectionRefs(self) -> List[RefType]:
        """
        This represents the DiagnosticConnection that is taken for handling the data transmission for the enclosing DiagnosticServiceTable. It is possible to refer to more than one diagnostic Connections in order to support more than one diagnostic tester. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=diagnosticConnection.diagnosticConnection, diagnosticConnection.variationPoint.shortLabel vh.latestBindingTime=postBuild
        """
        return self.diagnosticConnectionRefs

    def addDiagnosticConnectionRef(self, value: Optional[RefType]):
        """
        This represents the DiagnosticConnection that is taken for handling the data transmission for the enclosing DiagnosticServiceTable. It is possible to refer to more than one diagnostic Connections in order to support more than one diagnostic tester. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=diagnosticConnection.diagnosticConnection, diagnosticConnection.variationPoint.shortLabel vh.latestBindingTime=postBuild

        A None value does not extend the diagnosticConnectionRefs list.
        """
        if value is not None:
            self.diagnosticConnectionRefs.append(value)
        return self

    def getEcuInstanceRef(self) -> Optional[RefType]:
        """
        This represents the applicable EcuInstance for this DiagnosticServiceTable. Stereotypes: atpSplitable Tags: atp.Splitkey=ecuInstance
        """
        return self.ecuInstanceRef

    def setEcuInstanceRef(self, value: Optional[RefType]):
        """
        This represents the applicable EcuInstance for this DiagnosticServiceTable. Stereotypes: atpSplitable Tags: atp.Splitkey=ecuInstance

        A None value is a no-op and does not overwrite an existing ecuInstanceRef.
        """
        if value is not None:
            self.ecuInstanceRef = value
        return self

    def getProtocolKind(self) -> Optional[NameToken]:
        """
        This identifies the applicable protocol.
        """
        return self.protocolKind

    def setProtocolKind(self, value: Optional[NameToken]):
        """
        This identifies the applicable protocol.

        A None value is a no-op and does not overwrite an existing protocolKind.
        """
        if value is not None:
            self.protocolKind = value
        return self

    def getServiceInstanceRefs(self) -> List[RefType]:
        """
        This represents the collection of DiagnosticService Instances to be considered in the scope of this Diagnostic ServiceTable, Stereotypes: atpSplitable Tags: atp.Splitkey=serviceInstance
        """
        return self.serviceInstanceRefs

    def addServiceInstanceRef(self, value: Optional[RefType]):
        """
        This represents the collection of DiagnosticService Instances to be considered in the scope of this Diagnostic ServiceTable, Stereotypes: atpSplitable Tags: atp.Splitkey=serviceInstance

        A None value does not extend the serviceInstanceRefs list.
        """
        if value is not None:
            self.serviceInstanceRefs.append(value)
        return self


class DiagnosticContributionSet(ARElement):
    """
    This meta-class represents a root node of a diagnostic extract. It bundles a given set of diagnostic model elements. The granularity of the DiagonsticContributionSet is arbitrary in order to support the aspect of decentralized configuration, i.e. different contributors can come up with an own DiagnosticContribution Set.
    """

    # DiagnosticContributionSet method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.14, p.57
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCommonProperties  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommonProperties  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addElementRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getElementRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addServiceTableRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceTableRefs  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute represents a collection of diagnostic properties that are shared among the entire DiagnosticContributionSet.
        self.commonProperties: Optional[DiagnosticCommonProps] = None

        # This represents a DiagnosticCommonElement considered in the context of the DiagnosticContributionSet
        self.elementRefs: List[RefType] = []

        # This represents the collection of DiagnosticServiceTables to be considered in the scope of this DiagnosticContributionSet.
        self.serviceTableRefs: List[RefType] = []

    def getCommonProperties(self) -> Optional[DiagnosticCommonProps]:
        """
        This attribute represents a collection of diagnostic properties that are shared among the entire DiagnosticContributionSet.
        """
        return self.commonProperties

    def setCommonProperties(self, value: Optional[DiagnosticCommonProps]) -> DiagnosticContributionSet:
        """
        This attribute represents a collection of diagnostic properties that are shared among the entire DiagnosticContributionSet.
        A None value is a no-op and does not overwrite an existing commonProperties.
        """
        if value is not None:
            self.commonProperties = value
        return self

    def addElementRef(self, value: Optional[RefType]) -> DiagnosticContributionSet:
        """
        This represents a DiagnosticCommonElement considered in the context of the DiagnosticContributionSet
        A None value is a no-op and does not append an elementRef.
        """
        if value is not None:
            self.elementRefs.append(value)
        return self

    def getElementRefs(self) -> List[RefType]:
        """
        This represents a DiagnosticCommonElement considered in the context of the DiagnosticContributionSet
        """
        return self.elementRefs

    def addServiceTableRef(self, value: Optional[RefType]) -> DiagnosticContributionSet:
        """
        This represents the collection of DiagnosticServiceTables to be considered in the scope of this DiagnosticContributionSet.
        A None value is a no-op and does not append a serviceTableRef.
        """
        if value is not None:
            self.serviceTableRefs.append(value)
        return self

    def getServiceTableRefs(self) -> List[RefType]:
        """
        This represents the collection of DiagnosticServiceTables to be considered in the scope of this DiagnosticContributionSet.
        """
        return self.serviceTableRefs


class DiagnosticProtocol(DiagnosticCommonElement):
    """
    This meta-class represents the ability to define a diagnostic protocol.

    [constr_1794] Existence of attribute DiagnosticProtocol.priority: For each DiagnosticProtocol, attribute priority shall exist at the time when the DEXT is complete.
    [constr_1795] Existence of attribute DiagnosticProtocol.protocolKind: For each DiagnosticProtocol, attribute protocolKind shall exist at the time when the DEXT is complete.
    """

    # DiagnosticProtocol method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.15, p.58
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addDiagnosticConnectionRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDiagnosticConnectionRefs     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getPriority                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPriority                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getProtocolKind                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProtocolKind                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSendRespPendOnTransToBoot    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSendRespPendOnTransToBoot    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceTableRef              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceTableRef              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the collection of applicable Diagnostic Connections for this DiagnosticProtocol.
        self.diagnosticConnectionRefs: List[RefType] = []

        # This represents the priority of the diagnostic protocol in comparison to other diagnostic protocols. Lower numeric values represent higher protocol priority: • 0 - Highest protocol priority • 255 - Lowest protocol priority
        self.priority: Optional[PositiveInteger] = None

        # This identifies the applicable protocol.
        self.protocolKind: Optional[NameToken] = None

        # The purpose of this attribute is to define whether or not the ECU should send a NRC 0x78 (response pending) before transitioning to the bootloader (in this case the attribute shall be set to "true") or if the transition shall be initiated without sending NRC 0x78 (in this case the attribute shall be set to "false").
        self.sendRespPendOnTransToBoot: Optional[Boolean] = None

        # This represents the service table applicable for the given diagnostic protocol.
        self.serviceTableRef: Optional[RefType] = None

    def addDiagnosticConnectionRef(self, value: Optional[RefType]) -> DiagnosticProtocol:
        """
        This represents the collection of applicable Diagnostic Connections for this DiagnosticProtocol.
        A None value is a no-op and does not append a diagnosticConnectionRef.
        """
        if value is not None:
            self.diagnosticConnectionRefs.append(value)
        return self

    def getDiagnosticConnectionRefs(self) -> List[RefType]:
        """
        This represents the collection of applicable Diagnostic Connections for this DiagnosticProtocol.
        """
        return self.diagnosticConnectionRefs

    def getPriority(self) -> Optional[PositiveInteger]:
        """
        This represents the priority of the diagnostic protocol in comparison to other diagnostic protocols. Lower numeric values represent higher protocol priority: • 0 - Highest protocol priority • 255 - Lowest protocol priority
        """
        return self.priority

    def setPriority(self, value: Optional[PositiveInteger]) -> DiagnosticProtocol:
        """
        This represents the priority of the diagnostic protocol in comparison to other diagnostic protocols. Lower numeric values represent higher protocol priority: • 0 - Highest protocol priority • 255 - Lowest protocol priority
        A None value is a no-op and does not overwrite an existing priority.
        """
        if value is not None:
            self.priority = value
        return self

    def getProtocolKind(self) -> Optional[NameToken]:
        """
        This identifies the applicable protocol.
        """
        return self.protocolKind

    def setProtocolKind(self, value: Optional[NameToken]) -> DiagnosticProtocol:
        """
        This identifies the applicable protocol.
        A None value is a no-op and does not overwrite an existing protocolKind.
        """
        if value is not None:
            self.protocolKind = value
        return self

    def getSendRespPendOnTransToBoot(self) -> Optional[Boolean]:
        """
        The purpose of this attribute is to define whether or not the ECU should send a NRC 0x78 (response pending) before transitioning to the bootloader (in this case the attribute shall be set to "true") or if the transition shall be initiated without sending NRC 0x78 (in this case the attribute shall be set to "false").
        """
        return self.sendRespPendOnTransToBoot

    def setSendRespPendOnTransToBoot(self, value: Optional[Boolean]) -> DiagnosticProtocol:
        """
        The purpose of this attribute is to define whether or not the ECU should send a NRC 0x78 (response pending) before transitioning to the bootloader (in this case the attribute shall be set to "true") or if the transition shall be initiated without sending NRC 0x78 (in this case the attribute shall be set to "false").
        A None value is a no-op and does not overwrite an existing sendRespPendOnTransToBoot.
        """
        if value is not None:
            self.sendRespPendOnTransToBoot = value
        return self

    def getServiceTableRef(self) -> Optional[RefType]:
        """
        This represents the service table applicable for the given diagnostic protocol.
        """
        return self.serviceTableRef

    def setServiceTableRef(self, value: Optional[RefType]) -> DiagnosticProtocol:
        """
        This represents the service table applicable for the given diagnostic protocol.
        A None value is a no-op and does not overwrite an existing serviceTableRef.
        """
        if value is not None:
            self.serviceTableRef = value
        return self
