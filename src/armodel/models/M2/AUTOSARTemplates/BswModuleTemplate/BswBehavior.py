"""
This module contains classes for representing AUTOSAR Basic Software (BSW) module behavior.
BSW behavior describes how BSW modules execute, including their entities, events, and execution policies.

These classes are used to model:
- BSW module entities and their call points
- Different types of events that trigger execution
- Variable access patterns and data policies
- Internal behavior of BSW modules
"""

from __future__ import annotations
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from abc import ABC
from typing import List, Optional, TYPE_CHECKING, cast

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import ModeInBswModuleDescriptionInstanceRef

from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwImplPolicyEnum
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Implementation import ImplementationProps
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import AbstractEvent, ApiPrincipleEnum, ExecutableEntity, InternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import RoleBasedDataAssignment, ServiceDependency, ServiceNeeds
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, Boolean
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, String, TimeValue, Identifier
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Referrable
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import ParameterDataPrototype, VariableDataPrototype
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticMapping.ServiceMapping import BswServiceDependencyIdent
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.IncludedDataTypes import IncludedDataTypeSet
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import IncludedModeDeclarationGroupSet
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.VariantHandling import VariationPointProxy
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeActivationKind


class BswModuleCallPoint(Referrable, VariationPointCapable, ABC):
    """
    Represents a point at which a BswModuleEntity handles a procedure call into a BswModuleEntry, either directly or via the BSW Scheduler.
    """

    # BswModuleCallPoint method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.10, p.77
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addContextLimitationRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextLimitationRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BswModuleCallPoint:
            raise TypeError("BswModuleCallPoint is an abstract class.")
        super().__init__(parent, short_name)

        # The existence of this reference indicates that the call point is used only in the context of the referred BswDistinguishedPartitions.
        self.contextLimitationRefs: List[RefType] = []

    def addContextLimitationRef(self, value: Optional[RefType]) -> BswModuleCallPoint:
        """
        The existence of this reference indicates that the call point is used only in the context of the referred BswDistinguishedPartitions.
        A None value is a no-op and does not append to the existing contextLimitationRefs.
        """
        if value is not None:
            self.contextLimitationRefs.append(value)
        return self

    def getContextLimitationRefs(self) -> List[RefType]:
        """
        The existence of this reference indicates that the call point is used only in the context of the referred BswDistinguishedPartitions.
        """
        return self.contextLimitationRefs


class BswAsynchronousServerCallPoint(BswModuleCallPoint):
    """
    Represents an asynchronous procedure call point via the BSW Scheduler.
    """

    # BswAsynchronousServerCallPoint method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.13, p.80
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCalledEntryRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCalledEntryRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The entry to be called.
        self.calledEntryRef: Optional[RefType] = None

    def getCalledEntryRef(self) -> Optional[RefType]:
        """
        The entry to be called.
        """
        return self.calledEntryRef

    def setCalledEntryRef(self, value: Optional[RefType]) -> BswAsynchronousServerCallPoint:
        """
        The entry to be called.
        A None value is a no-op and does not overwrite an existing calledEntryRef.
        """
        if value is not None:
            self.calledEntryRef = value
        return self


class BswDirectCallPoint(BswModuleCallPoint):
    """
    Represents a concrete point in the code from where a BswModuleEntry is called directly, i.e. not via the BSW Scheduler. This information can be used to analyze call tree and resource locking scenarios. It is not needed to configure the BSW Scheduler.
    """

    # BswDirectCallPoint method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.11, p.78
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCalledEntryRef                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCalledEntryRef                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCalledFromWithinExclusiveAreaRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCalledFromWithinExclusiveAreaRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The BswModuleEntry called at this point.
        self.calledEntryRef: Optional[RefType] = None

        # This indicates that the call point is located at the deepest level inside one or more ExclusiveAreas that are nested in the given order.
        self.calledFromWithinExclusiveAreaRef: Optional[RefType] = None

    def getCalledEntryRef(self) -> Optional[RefType]:
        """
        The BswModuleEntry called at this point.
        """
        return self.calledEntryRef

    def setCalledEntryRef(self, value: Optional[RefType]) -> BswDirectCallPoint:
        """
        The BswModuleEntry called at this point.
        A None value is a no-op and does not overwrite an existing calledEntryRef.
        """
        if value is not None:
            self.calledEntryRef = value
        return self

    def getCalledFromWithinExclusiveAreaRef(self) -> Optional[RefType]:
        """
        This indicates that the call point is located at the deepest level inside one or more ExclusiveAreas that are nested in the given order.
        """
        return self.calledFromWithinExclusiveAreaRef

    def setCalledFromWithinExclusiveAreaRef(self, value: Optional[RefType]) -> BswDirectCallPoint:
        """
        This indicates that the call point is located at the deepest level inside one or more ExclusiveAreas that are nested in the given order.
        A None value is a no-op and does not overwrite an existing calledFromWithinExclusiveAreaRef.
        """
        if value is not None:
            self.calledFromWithinExclusiveAreaRef = value
        return self


class BswSynchronousServerCallPoint(BswModuleCallPoint):
    """
    Represents a synchronous procedure call point via the BSW Scheduler.
    """

    # BswSynchronousServerCallPoint method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.12, p.79
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCalledEntryRef                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCalledEntryRef                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCalledFromWithinExclusiveAreaRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCalledFromWithinExclusiveAreaRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The entry to be called.
        self.calledEntryRef: Optional[RefType] = None

        # This indicates that the call point is located at the deepest level inside one or more ExclusiveAreas that are nested in the given order.
        self.calledFromWithinExclusiveAreaRef: Optional[RefType] = None

    def getCalledEntryRef(self) -> Optional[RefType]:
        """
        The entry to be called.
        """
        return self.calledEntryRef

    def setCalledEntryRef(self, value: Optional[RefType]) -> BswSynchronousServerCallPoint:
        """
        The entry to be called.
        A None value is a no-op and does not overwrite an existing calledEntryRef.
        """
        if value is not None:
            self.calledEntryRef = value
        return self

    def getCalledFromWithinExclusiveAreaRef(self) -> Optional[RefType]:
        """
        This indicates that the call point is located at the deepest level inside one or more ExclusiveAreas that are nested in the given order.
        """
        return self.calledFromWithinExclusiveAreaRef

    def setCalledFromWithinExclusiveAreaRef(self, value: Optional[RefType]) -> BswSynchronousServerCallPoint:
        """
        This indicates that the call point is located at the deepest level inside one or more ExclusiveAreas that are nested in the given order.
        A None value is a no-op and does not overwrite an existing calledFromWithinExclusiveAreaRef.
        """
        if value is not None:
            self.calledFromWithinExclusiveAreaRef = value
        return self


class BswAsynchronousServerCallResultPoint(BswModuleCallPoint):
    """
    The callback point for an BswAsynchronousServerCallPoint i.e. the point at
    which the result can be retrieved from the BSW Scheduler.
    """

    # BswAsynchronousServerCallResultPoint method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.14, p.80
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAsynchronousServerCallPointRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAsynchronousServerCallPointRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The call point invoking the call to which the result belongs.
        self.asynchronousServerCallPointRef: Optional[RefType] = None

    def getAsynchronousServerCallPointRef(self) -> Optional[RefType]:
        """
        The call point invoking the call to which the result belongs.
        """
        return self.asynchronousServerCallPointRef

    def setAsynchronousServerCallPointRef(self, value: Optional[RefType]) -> BswAsynchronousServerCallResultPoint:
        """
        The call point invoking the call to which the result belongs.
        A None value is a no-op and does not overwrite an existing asynchronousServerCallPointRef.
        """
        if value is not None:
            self.asynchronousServerCallPointRef = value
        return self


class BswSchedulerNamePrefix(ImplementationProps, VariationPointCapable):
    """
    A prefix to be used in names of generated code artifacts which make up the
    interface of a BSW module to the BswScheduler.
    """

    # BswSchedulerNamePrefix method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.20, p.86
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswVariableAccess(Referrable, VariationPointCapable):
    """
    The presence of a BswVariableAccess implies that a BswModuleEntity needs access to a VariableData Prototype via the BSW Scheduler. The kind of access is specified by the role in which the class is used.
    """

    # BswVariableAccess method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.15, p.81
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getAccessedVariableRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAccessedVariableRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContextLimitationRefs  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextLimitationRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The data accessed via the BSW Scheduler.
        self.accessedVariableRef: Optional[RefType] = None

        # The existence of this reference indicates that the variable is received resp. sent only in the context of the referred BswDistinguishedPartitions.
        self.contextLimitationRefs: List[RefType] = []

    def getAccessedVariableRef(self) -> Optional[RefType]:
        """
        The data accessed via the BSW Scheduler.
        """
        return self.accessedVariableRef

    def setAccessedVariableRef(self, value: Optional[RefType]) -> BswVariableAccess:
        """
        The data accessed via the BSW Scheduler.
        A None value is a no-op and does not overwrite an existing accessedVariableRef.
        """
        if value is not None:
            self.accessedVariableRef = value
        return self

    def getContextLimitationRefs(self) -> List[RefType]:
        """
        The existence of this reference indicates that the variable is received resp. sent only in the context of the referred BswDistinguishedPartitions.
        """
        return self.contextLimitationRefs

    def addContextLimitationRef(self, value: Optional[RefType]) -> BswVariableAccess:
        """
        The existence of this reference indicates that the variable is received resp. sent only in the context of the referred BswDistinguishedPartitions.
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.contextLimitationRefs.append(value)
        return self


class BswDistinguishedPartition(Referrable, VariationPointCapable):
    """
    Each instance of this meta-class represents an abstract partition in which context
    the code of the enclosing BswModuleBehavior can be executed. The intended use case
    is to distinguish between several partitions in order to implement different behavior
    per partition, for example to behave either as a master or satellite in a multicore
    ECU with shared BSW code.
    """

    # BswDistinguishedPartition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.50, p.118
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswModuleEntity(ExecutableEntity, VariationPointCapable, ABC):
    """
    Specifies the smallest code fragment which can be described for a BSW module or cluster within AUTOSAR.
    """

    # BswModuleEntity method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.4, p.72
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAccessedModeGroupRefs                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addAccessedModeGroupRef                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getActivationPointRefs                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addActivationPointRef                       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCallPoints                               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createBswAsynchronousServerCallPoint        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createBswAsynchronousServerCallResultPoint  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createBswSynchronousServerCallPoint         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createBswDirectCallPoint                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataReceivePoints                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createDataReceivePoint                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataSendPoints                           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createDataSendPoint                         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getImplementedEntryRef                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setImplementedEntryRef                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIssuedTriggerRefs                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addIssuedTriggerRef                         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getManagedModeGroupRefs                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addManagedModeGroupRef                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSchedulerNamePrefixRef                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSchedulerNamePrefixRef                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BswModuleEntity:
            raise TypeError("BswModuleEntity is an abstract class.")
        super().__init__(parent, short_name)

        # A mode group which is accessed via API call by this entity. It shall be a ModeDeclarationGroupPrototype required by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=accessedModeGroup.modeDeclaration GroupPrototype, accessedModeGroup.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        self.accessedModeGroupRefs: List[RefType] = []

        # Activation point used by the module entity to activate one or more internal triggers. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=activationPoint.bswInternalTriggeringPoint, activationPoint.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.activationPointRefs: List[RefType] = []

        # A call point used in the code of this entity. The variability of this association is especially targeted at debug scenarios: It is possible to have one variant calling into the AUTOSAR debug module and another one which doesn't. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=callPoint.shortName, callPoint.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        self.callPoints: List[BswModuleCallPoint] = []

        # The data is received via the BSW Scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataReceivePoint.shortName, dataReceive Point.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.dataReceivePoints: List[BswVariableAccess] = []

        # The data is sent via the BSW Scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataSendPoint.shortName, dataSend Point.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.dataSendPoints: List[BswVariableAccess] = []

        # The entry which is implemented by this module entity.
        self.implementedEntryRef: Optional[RefType] = None

        # A trigger issued by this entity via BSW Scheduler API call. It shall be a BswTrigger released (i.e. owned) by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=issuedTrigger.trigger, issuedTrigger.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        self.issuedTriggerRefs: List[RefType] = []

        # A mode group which is managed by this entity. It shall be a ModeDeclarationGroupPrototype provided by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=managedModeGroup.modeDeclaration GroupPrototype, managedModeGroup.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        self.managedModeGroupRefs: List[RefType] = []

        # A prefix to be used in generated names for the Bsw ModuleScheduler in the context of this BswModuleEntity, for example entry point prototypes, macros for dealing with exclusive areas, header file names. Details are defined in the SWS RTE. The prefix supersedes default rules for the prefix of those names.
        self.schedulerNamePrefixRef: Optional[RefType] = None

    def getAccessedModeGroupRefs(self) -> List[RefType]:
        """
        A mode group which is accessed via API call by this entity. It shall be a ModeDeclarationGroupPrototype required by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=accessedModeGroup.modeDeclaration GroupPrototype, accessedModeGroup.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.accessedModeGroupRefs

    def addAccessedModeGroupRef(self, value: RefType) -> BswModuleEntity:
        """
        A mode group which is accessed via API call by this entity. It shall be a ModeDeclarationGroupPrototype required by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=accessedModeGroup.modeDeclaration GroupPrototype, accessedModeGroup.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.accessedModeGroupRefs.append(value)
        return self

    def getActivationPointRefs(self) -> List[RefType]:
        """
        Activation point used by the module entity to activate one or more internal triggers. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=activationPoint.bswInternalTriggeringPoint, activationPoint.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.activationPointRefs

    def addActivationPointRef(self, value: RefType) -> BswModuleEntity:
        """
        Activation point used by the module entity to activate one or more internal triggers. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=activationPoint.bswInternalTriggeringPoint, activationPoint.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.activationPointRefs.append(value)
        return self

    def getCallPoints(self) -> List[BswModuleCallPoint]:
        """
        A call point used in the code of this entity. The variability of this association is especially targeted at debug scenarios: It is possible to have one variant calling into the AUTOSAR debug module and another one which doesn't. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=callPoint.shortName, callPoint.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.callPoints

    def createBswAsynchronousServerCallPoint(self, short_name: str) -> BswAsynchronousServerCallPoint:
        """
        A call point used in the code of this entity. The variability of this association is especially targeted at debug scenarios: It is possible to have one variant calling into the AUTOSAR debug module and another one which doesn't. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=callPoint.shortName, callPoint.variation Point.shortLabel vh.latestBindingTime=preCompileTime

        Args:
            short_name: The short name for the new call point

        Returns:
            The created BswAsynchronousServerCallPoint instance
        """
        if not self.IsReferrableElementExists(short_name, BswAsynchronousServerCallPoint):
            access = BswAsynchronousServerCallPoint(self, short_name)
            self.addReferrableElement(access)
            self.callPoints.append(access)
        return cast(BswAsynchronousServerCallPoint, self.getReferrableElement(short_name, BswAsynchronousServerCallPoint))

    def createBswAsynchronousServerCallResultPoint(self, short_name: str) -> BswAsynchronousServerCallResultPoint:
        """
        A call point used in the code of this entity. The variability of this association is especially targeted at debug scenarios: It is possible to have one variant calling into the AUTOSAR debug module and another one which doesn't. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=callPoint.shortName, callPoint.variation Point.shortLabel vh.latestBindingTime=preCompileTime

        Args:
            short_name: The short name for the new result point

        Returns:
            The created BswAsynchronousServerCallResultPoint instance
        """
        if not self.IsReferrableElementExists(short_name, BswAsynchronousServerCallResultPoint):
            access = BswAsynchronousServerCallResultPoint(self, short_name)
            self.addReferrableElement(access)
            self.callPoints.append(access)
        return cast(BswAsynchronousServerCallResultPoint, self.getReferrableElement(short_name, BswAsynchronousServerCallResultPoint))

    def createBswSynchronousServerCallPoint(self, short_name: str) -> BswSynchronousServerCallPoint:
        """
        A call point used in the code of this entity. The variability of this association is especially targeted at debug scenarios: It is possible to have one variant calling into the AUTOSAR debug module and another one which doesn't. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=callPoint.shortName, callPoint.variation Point.shortLabel vh.latestBindingTime=preCompileTime

        Args:
            short_name: The short name for the new call point

        Returns:
            The created BswSynchronousServerCallPoint instance
        """
        if not self.IsReferrableElementExists(short_name, BswSynchronousServerCallPoint):
            access = BswSynchronousServerCallPoint(self, short_name)
            self.addReferrableElement(access)
            self.callPoints.append(access)
        return cast(BswSynchronousServerCallPoint, self.getReferrableElement(short_name, BswSynchronousServerCallPoint))

    def createBswDirectCallPoint(self, short_name: str) -> BswDirectCallPoint:
        """
        A call point used in the code of this entity. The variability of this association is especially targeted at debug scenarios: It is possible to have one variant calling into the AUTOSAR debug module and another one which doesn't. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=callPoint.shortName, callPoint.variation Point.shortLabel vh.latestBindingTime=preCompileTime

        Args:
            short_name: The short name for the new call point

        Returns:
            The created BswDirectCallPoint instance
        """
        if not self.IsReferrableElementExists(short_name, BswDirectCallPoint):
            access = BswDirectCallPoint(self, short_name)
            self.addReferrableElement(access)
            self.callPoints.append(access)
        return cast(BswDirectCallPoint, self.getReferrableElement(short_name, BswDirectCallPoint))

    def getDataReceivePoints(self) -> List[BswVariableAccess]:
        """
        The data is received via the BSW Scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataReceivePoint.shortName, dataReceive Point.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.dataReceivePoints

    def createDataReceivePoint(self, short_name: str) -> BswVariableAccess:
        """
        The data is received via the BSW Scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataReceivePoint.shortName, dataReceive Point.variationPoint.shortLabel vh.latestBindingTime=preCompileTime

        Args:
            short_name: The short name for the new data receive point

        Returns:
            The created BswVariableAccess instance
        """
        if not self.IsReferrableElementExists(short_name, BswVariableAccess):
            access = BswVariableAccess(self, short_name)
            self.addReferrableElement(access)
            self.dataReceivePoints.append(access)
        return cast(BswVariableAccess, self.getReferrableElement(short_name, BswVariableAccess))

    def getDataSendPoints(self) -> List[BswVariableAccess]:
        """
        The data is sent via the BSW Scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataSendPoint.shortName, dataSend Point.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.dataSendPoints

    def createDataSendPoint(self, short_name: str) -> BswVariableAccess:
        """
        The data is sent via the BSW Scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataSendPoint.shortName, dataSend Point.variationPoint.shortLabel vh.latestBindingTime=preCompileTime

        Args:
            short_name: The short name for the new data send point

        Returns:
            The created BswVariableAccess instance
        """
        if not self.IsReferrableElementExists(short_name, BswVariableAccess):
            access = BswVariableAccess(self, short_name)
            self.addReferrableElement(access)
            self.dataSendPoints.append(access)
        return cast(BswVariableAccess, self.getReferrableElement(short_name, BswVariableAccess))

    def getImplementedEntryRef(self) -> Optional[RefType]:
        """
        The entry which is implemented by this module entity.
        """
        return self.implementedEntryRef

    def setImplementedEntryRef(self, value: Optional[RefType]) -> BswModuleEntity:
        """
        The entry which is implemented by this module entity.
        A None value is a no-op and does not overwrite an existing implementedEntryRef.
        """
        if value is not None:
            self.implementedEntryRef = value
        return self

    def getIssuedTriggerRefs(self) -> List[RefType]:
        """
        A trigger issued by this entity via BSW Scheduler API call. It shall be a BswTrigger released (i.e. owned) by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=issuedTrigger.trigger, issuedTrigger.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.issuedTriggerRefs

    def addIssuedTriggerRef(self, value: RefType) -> BswModuleEntity:
        """
        A trigger issued by this entity via BSW Scheduler API call. It shall be a BswTrigger released (i.e. owned) by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=issuedTrigger.trigger, issuedTrigger.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.issuedTriggerRefs.append(value)
        return self

    def getManagedModeGroupRefs(self) -> List[RefType]:
        """
        A mode group which is managed by this entity. It shall be a ModeDeclarationGroupPrototype provided by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=managedModeGroup.modeDeclaration GroupPrototype, managedModeGroup.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.managedModeGroupRefs

    def addManagedModeGroupRef(self, value: RefType) -> BswModuleEntity:
        """
        A mode group which is managed by this entity. It shall be a ModeDeclarationGroupPrototype provided by this module or cluster. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=managedModeGroup.modeDeclaration GroupPrototype, managedModeGroup.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.managedModeGroupRefs.append(value)
        return self

    def getSchedulerNamePrefixRef(self) -> Optional[RefType]:
        """
        A prefix to be used in generated names for the Bsw ModuleScheduler in the context of this BswModuleEntity, for example entry point prototypes, macros for dealing with exclusive areas, header file names. Details are defined in the SWS RTE. The prefix supersedes default rules for the prefix of those names.
        """
        return self.schedulerNamePrefixRef

    def setSchedulerNamePrefixRef(self, value: Optional[RefType]) -> BswModuleEntity:
        """
        A prefix to be used in generated names for the Bsw ModuleScheduler in the context of this BswModuleEntity, for example entry point prototypes, macros for dealing with exclusive areas, header file names. Details are defined in the SWS RTE. The prefix supersedes default rules for the prefix of those names.
        A None value is a no-op and does not overwrite an existing schedulerNamePrefixRef.
        """
        if value is not None:
            self.schedulerNamePrefixRef = value
        return self


class BswCalledEntity(BswModuleEntity):
    """
    BSW module entity which is designed to be called from another BSW module
    or cluster.
    """

    # BswCalledEntity method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.6, p.74
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswSchedulableEntity(BswModuleEntity):
    """
    BSW module entity, which is designed for control by the BSW Scheduler. It
    may for example implement a so-called "main" function.
    """

    # BswSchedulableEntity method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.7, p.75
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswInterruptCategory(AREnum):
    """
    Category of the interrupt service
    """

    # BswInterruptCategory method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.9, p.76
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BswInterruptEntity.interruptCategory
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Cat1 interrupt routines are not controlled by the OS and are only allowed to make a very limited selection of OS calls to enable and disable all interrupts. The BswInterruptEntity is implemented by the interrupt service routine, which is directly called from the interrupt vector (not via the OS). Tags: atp.EnumerationLiteralIndex=0
    CAT1 = "CAT-1"
    # Cat2 interrupt routines are controlled by the OS and they are allowed to make OS calls. The Bsw InterruptEntity is implemented by the interrupt handler, which is called from the OS. Tags: atp.EnumerationLiteralIndex=1
    CAT2 = "CAT-2"

    def __init__(self):
        super().__init__(
            (
                BswInterruptCategory.CAT1,
                BswInterruptCategory.CAT2,
            )
        )


class BswInterruptEntity(BswModuleEntity):
    """
    BSW module entity, which is designed to be triggered by an interrupt.
    """

    # BswInterruptEntity method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.8, p.75
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getInterruptCategory  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInterruptCategory  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInterruptSource    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInterruptSource    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Category of the interrupt
        self.interruptCategory: Optional[BswInterruptCategory] = None

        # Allows a textual documentation of the intended interrupt source.
        self.interruptSource: Optional[String] = None

    def getInterruptCategory(self) -> Optional[BswInterruptCategory]:
        """
        Category of the interrupt
        """
        return self.interruptCategory

    def setInterruptCategory(self, value: Optional[BswInterruptCategory]) -> BswInterruptEntity:
        """
        Category of the interrupt
        A None value is a no-op and does not overwrite an existing interruptCategory.
        """
        if value is not None:
            self.interruptCategory = value
        return self

    def getInterruptSource(self) -> Optional[String]:
        """
        Allows a textual documentation of the intended interrupt source.
        """
        return self.interruptSource

    def setInterruptSource(self, value: Optional[String]) -> BswInterruptEntity:
        """
        Allows a textual documentation of the intended interrupt source.
        A None value is a no-op and does not overwrite an existing interruptSource.
        """
        if value is not None:
            self.interruptSource = value
        return self


class BswEvent(AbstractEvent, VariationPointCapable, ABC):
    """
    Base class of various kinds of events which are used to trigger a BswModuleEntity of this BSW module or cluster. The event is local to the BSW module or cluster. The short name of the meta-class instance is intended as an input to configure the required API of the BSW Scheduler.
    """

    # BswEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.22, p.87
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextLimitationRefs     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addContextLimitationRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDisabledInModeIRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addDisabledInModeIRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getStartsOnEventRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setStartsOnEventRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BswEvent:
            raise TypeError("BswEvent is an abstract class.")

        super().__init__(parent, short_name)

        # The existence of this reference indicates that the usage of the event is limited to the context of the referred Bsw DistinguishedPartitions.
        self.contextLimitationRefs: List[RefType] = []

        # The modes, in which this event is disabled. Stereotypes: atpSplitable Tags: atp.Splitkey=disabledInMode.contextMode DeclarationGroup, disabledInMode.targetMode InstanceRef implemented by: ModeInBswModule DescriptionInstanceRef
        self.disabledInModeIRefs: List[ModeInBswModuleDescriptionInstanceRef] = []

        # The entity which is started by the event.
        self.startsOnEventRef: Optional[RefType] = None

    def getContextLimitationRefs(self) -> List[RefType]:
        """
        The existence of this reference indicates that the usage of the event is limited to the context of the referred Bsw DistinguishedPartitions.

        Returns:
            The list of context limitation references
        """
        return self.contextLimitationRefs

    def addContextLimitationRef(self, value: RefType) -> BswEvent:
        """
        The existence of this reference indicates that the usage of the event is limited to the context of the referred Bsw DistinguishedPartitions.
        Only adds the value if it is not None.

        Args:
            value: The context limitation reference to add

        Returns:
            self for method chaining
        """
        if value is not None:
            self.contextLimitationRefs.append(value)
        return self

    def getDisabledInModeIRefs(self) -> List[ModeInBswModuleDescriptionInstanceRef]:
        """
        The modes, in which this event is disabled. Stereotypes: atpSplitable Tags: atp.Splitkey=disabledInMode.contextMode DeclarationGroup, disabledInMode.targetMode InstanceRef implemented by: ModeInBswModule DescriptionInstanceRef

        Returns:
            The list of disabled-in-mode instance references
        """
        return self.disabledInModeIRefs

    def addDisabledInModeIRef(self, value: ModeInBswModuleDescriptionInstanceRef) -> BswEvent:
        """
        The modes, in which this event is disabled. Stereotypes: atpSplitable Tags: atp.Splitkey=disabledInMode.contextMode DeclarationGroup, disabledInMode.targetMode InstanceRef implemented by: ModeInBswModule DescriptionInstanceRef
        Only adds the value if it is not None.

        Args:
            value: The disabled-in-mode instance reference to add

        Returns:
            self for method chaining
        """
        if value is not None:
            self.disabledInModeIRefs.append(value)
        return self

    def getStartsOnEventRef(self) -> Optional[RefType]:
        """
        The entity which is started by the event.

        Returns:
            The start-on-event reference
        """
        return self.startsOnEventRef

    def setStartsOnEventRef(self, value: Optional[RefType]) -> BswEvent:
        """
        The entity which is started by the event.
        Only sets the value if it is not None.

        Args:
            value: The start-on-event reference to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.startsOnEventRef = value
        return self


class BswInterruptEvent(BswEvent):
    """
    This meta-class represents an event triggered by an interrupt.
    """

    # BswInterruptEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.24, p.88
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswOperationInvokedEvent(BswEvent):
    """
    This event is thrown on operation invocation in Client-Server-Communication via the BSW Scheduler. Its "entry" reference provides the BswClientServerEntry that is called subsequently. Note this event is not needed in case of direct function calls.
    """

    # BswOperationInvokedEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.35, p.97
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEntryRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEntryRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The providedClientServerEntry invoked by this event.
        self.entryRef: Optional[RefType] = None

    def getEntryRef(self) -> Optional[RefType]:
        """
        The providedClientServerEntry invoked by this event.
        """
        return self.entryRef

    def setEntryRef(self, value: Optional[RefType]) -> BswOperationInvokedEvent:
        """
        The providedClientServerEntry invoked by this event.
        A None value is a no-op and does not overwrite an existing entryRef.
        """
        if value is not None:
            self.entryRef = value
        return self


class BswScheduleEvent(BswEvent, ABC):
    """
    BswEvent that is able to start a BswSchedulabeEntity.
    """

    # BswScheduleEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.23, p.88
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BswScheduleEvent:
            raise TypeError("BswScheduleEvent is an abstract class.")
        super().__init__(parent, short_name)


class BswAsynchronousServerCallReturnsEvent(BswScheduleEvent):
    """
    This is the "callback" event for asynchronous Client-Server-Communication
    via the BSW Scheduler which is thrown after completion of the asynchronous
    Client-Server call. Its eventSource specifies the call point to be used
    for retrieving the result.
    """

    # BswAsynchronousServerCallReturnsEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.36, p.98
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEventSourceRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEventSourceRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The call point to be used for retrieving the result. For each BswAsynchronousServerCallReturnsEvent, the reference in the role eventSource shall exist at the time when the configuration of the BSW module is finished (constr_10288).
        self.eventSourceRef: Optional[RefType] = None

    def getEventSourceRef(self) -> Optional[RefType]:
        """
        The call point to be used for retrieving the result.
        """
        return self.eventSourceRef

    def setEventSourceRef(self, value: Optional[RefType]) -> BswAsynchronousServerCallReturnsEvent:
        """
        The call point to be used for retrieving the result.
        A None value is a no-op and does not overwrite an existing eventSourceRef.
        """
        if value is not None:
            self.eventSourceRef = value
        return self


class BswModeSwitchEvent(BswScheduleEvent):
    """
    A BswEvent resulting from a mode switch.
    """

    # BswModeSwitchEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.31, p.95
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getActivation                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setActivation                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeIRefs                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addModeIRef                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Kind of activation w.r.t. to the referred mode.
        self.activation: Optional[ModeActivationKind] = None

        # Reference to one or two Modes that initiate the Mode Switch Event. InstanceRef implemented by: ModeInBswModule DescriptionInstanceRef
        self.modeIRefs: List[ModeInBswModuleDescriptionInstanceRef] = []

    def getActivation(self) -> Optional[ModeActivationKind]:
        """
        Kind of activation w.r.t. to the referred mode.

        Returns:
            The activation information
        """
        return self.activation

    def setActivation(self, value: ModeActivationKind) -> BswModeSwitchEvent:
        """
        Kind of activation w.r.t. to the referred mode.
        Only sets the value if it is not None.

        Args:
            value: The activation information to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.activation = value
        return self

    def getModeIRefs(self) -> List[ModeInBswModuleDescriptionInstanceRef]:
        """
        Reference to one or two Modes that initiate the Mode Switch Event. InstanceRef implemented by: ModeInBswModule DescriptionInstanceRef

        Returns:
            The list of mode instance references
        """
        return self.modeIRefs

    def addModeIRef(self, value: ModeInBswModuleDescriptionInstanceRef) -> BswModeSwitchEvent:
        """
        Reference to one or two Modes that initiate the Mode Switch Event. InstanceRef implemented by: ModeInBswModule DescriptionInstanceRef
        Only adds the value if it is not None.

        Args:
            value: The mode instance reference to add

        Returns:
            self for method chaining
        """
        if value is not None:
            self.modeIRefs.append(value)
        return self


class BswModeSwitchedAckEvent(BswScheduleEvent):
    """
    The event is raised after a switch of the referenced mode group has been acknowledged or an error occurs. The referenced mode group shall be provided by this module.
    """

    # BswModeSwitchedAckEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.32, p.95
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getModeGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeGroupRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # A mode group provided by this module. The acknowledgement of a switch of this group raises this event. For each BswModeSwitchedAckEvent, the reference in the role modeGroup shall exist at the time when the configuration of the BSW module is finished (constr_10285).
        self.modeGroupRef: Optional[RefType] = None

    def getModeGroupRef(self) -> Optional[RefType]:
        """
        A mode group provided by this module. The acknowledgement of a switch of this group raises this event.
        """
        return self.modeGroupRef

    def setModeGroupRef(self, value: Optional[RefType]) -> BswModeSwitchedAckEvent:
        """
        A mode group provided by this module. The acknowledgement of a switch of this group raises this event.
        A None value is a no-op and does not overwrite an existing modeGroupRef.
        """
        if value is not None:
            self.modeGroupRef = value
        return self


class BswModeManagerErrorEvent(BswScheduleEvent):
    """
    This represents the ability to react on errors occurring during mode handling.
    """

    # BswModeManagerErrorEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.33, p.95
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getModeGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeGroupRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the ModeDeclarationGroupPrototype for which the error behavior of the mode manager applies. For each BswModeManagerErrorEvent, the reference in the role modeGroup shall exist at the time when the configuration of the BSW module is finished (constr_10286).
        self.modeGroupRef: Optional[RefType] = None

    def getModeGroupRef(self) -> Optional[RefType]:
        """
        This represents the ModeDeclarationGroupPrototype for which the error behavior of the mode manager applies.
        """
        return self.modeGroupRef

    def setModeGroupRef(self, value: Optional[RefType]) -> BswModeManagerErrorEvent:
        """
        This represents the ModeDeclarationGroupPrototype for which the error behavior of the mode manager applies.
        A None value is a no-op and does not overwrite an existing modeGroupRef.
        """
        if value is not None:
            self.modeGroupRef = value
        return self


class BswTimingEvent(BswScheduleEvent):
    """
    A recurring BswEvent driven by a time period.
    """

    # BswTimingEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.25, p.89
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getPeriod   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPeriod   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] periodMs    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11  (convenience, no spec row)

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Requirement for the time period (in seconds) by which this event is triggered. For each BswTimingEvent, the attribute period shall exist at the time when the configuration of the BSW module is finished (constr_10281). BswTimingEvent.period shall be greater than 0 (constr_4043).
        self.period: Optional[TimeValue] = None

    def getPeriod(self) -> Optional[TimeValue]:
        """
        Requirement for the time period (in seconds) by which this event is triggered.
        """
        return self.period

    def setPeriod(self, value: Optional[TimeValue]) -> BswTimingEvent:
        """
        Requirement for the time period (in seconds) by which this event is triggered.
        A None value is a no-op and does not overwrite an existing period.
        """
        if value is not None:
            self.period = value
        return self

    @property
    def periodMs(self) -> Optional[int]:
        """
        Gets the period of this timing event in milliseconds.

        Returns:
            The period in milliseconds, or None if the period is not set
        """
        if self.period is not None:
            value = self.period.value
            if value is not None:
                return int(value * 1000)
        return None


class BswDataReceivedEvent(BswScheduleEvent):
    """
    This event is thrown on reception of the referenced data via Sender-Receiver-Communication over the BSW Scheduler.
    """

    # BswDataReceivedEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.37, p.99
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The received data. For each BswDataReceivedEvent, the reference in the role data shall exist at the time when the configuration of the BSW module is finished (constr_10289).
        self.dataRef: Optional[RefType] = None

    def getDataRef(self) -> Optional[RefType]:
        """
        The received data.
        """
        return self.dataRef

    def setDataRef(self, value: Optional[RefType]) -> BswDataReceivedEvent:
        """
        The received data.
        A None value is a no-op and does not overwrite an existing dataRef.
        """
        if value is not None:
            self.dataRef = value
        return self


class BswInternalTriggerOccurredEvent(BswScheduleEvent):
    """
    A BswEvent, which can happen sporadically. The event is activated by explicit calls from the module to the BSW Scheduler. The main purpose for such an event is to cause a context switch, e.g. from an ISR context into a task context. Activation and switching are handled within the same module or cluster only.
    """

    # BswInternalTriggerOccurredEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.29, p.91
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEventSourceRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEventSourceRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The activation point is the source of this event. For each BswInternalTriggerOccurredEvent, the reference in the role eventSource shall exist at the time when the configuration of the BSW module is finished (constr_10282).
        self.eventSourceRef: Optional[RefType] = None

    def getEventSourceRef(self) -> Optional[RefType]:
        """
        The activation point is the source of this event.
        """
        return self.eventSourceRef

    def setEventSourceRef(self, value: Optional[RefType]) -> BswInternalTriggerOccurredEvent:
        """
        The activation point is the source of this event.
        A None value is a no-op and does not overwrite an existing eventSourceRef.
        """
        if value is not None:
            self.eventSourceRef = value
        return self


class BswModeSwitchAckRequest(ARObject):
    """
    Requests acknowledgements that a mode switch has been processed successfully
    """

    # BswModeSwitchAckRequest method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.40, p.103
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getTimeout  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTimeout  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Number of seconds before an error is reported. The attribute timeout shall exist at the time when the configuration of the BSW module is finished (constr_10293).
        self.timeout: Optional[TimeValue] = None

    def getTimeout(self) -> Optional[TimeValue]:
        """
        Number of seconds before an error is reported.
        """
        return self.timeout

    def setTimeout(self, value: Optional[TimeValue]) -> BswModeSwitchAckRequest:
        """
        Number of seconds before an error is reported.
        A None value is a no-op and does not overwrite an existing timeout.
        """
        if value is not None:
            self.timeout = value
        return self


class BswModeSenderPolicy(ARObject, VariationPointCapable):
    """
    Specifies the details for the sending of a mode switch for the referred mode group.
    """

    # BswModeSenderPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.39, p.103
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAckRequest             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAckRequest             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEnhancedModeApi        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEnhancedModeApi        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getProvidedModeGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProvidedModeGroupRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getQueueLength            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setQueueLength            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Request for acknowledgement
        self.ackRequest: Optional[BswModeSwitchAckRequest] = None

        # This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to TRUE the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.
        self.enhancedModeApi: Optional[Boolean] = None

        # The provided mode group for which the policy is specified.
        self.providedModeGroupRef: Optional[RefType] = None

        # Length of call queue on the sender side. The queue is implemented by the RTE resp.BswScheduler. The value shall be greater or equal to 0. Setting the value of queue Length to 0 implies non-queued communication.
        self.queueLength: Optional[PositiveInteger] = None

    def getAckRequest(self) -> Optional[BswModeSwitchAckRequest]:
        """
        Request for acknowledgement
        """
        return self.ackRequest

    def setAckRequest(self, value: Optional[BswModeSwitchAckRequest]) -> BswModeSenderPolicy:
        """
        Request for acknowledgement
        A None value is a no-op and does not overwrite an existing ackRequest.
        """
        if value is not None:
            self.ackRequest = value
        return self

    def getEnhancedModeApi(self) -> Optional[Boolean]:
        """
        This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to TRUE the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.
        """
        return self.enhancedModeApi

    def setEnhancedModeApi(self, value: Optional[Boolean]) -> BswModeSenderPolicy:
        """
        This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to TRUE the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.
        A None value is a no-op and does not overwrite an existing enhancedModeApi.
        """
        if value is not None:
            self.enhancedModeApi = value
        return self

    def getProvidedModeGroupRef(self) -> Optional[RefType]:
        """
        The provided mode group for which the policy is specified.
        """
        return self.providedModeGroupRef

    def setProvidedModeGroupRef(self, value: Optional[RefType]) -> BswModeSenderPolicy:
        """
        The provided mode group for which the policy is specified.
        A None value is a no-op and does not overwrite an existing providedModeGroupRef.
        """
        if value is not None:
            self.providedModeGroupRef = value
        return self

    def getQueueLength(self) -> Optional[PositiveInteger]:
        """
        Length of call queue on the sender side. The queue is implemented by the RTE resp.BswScheduler. The value shall be greater or equal to 0. Setting the value of queue Length to 0 implies non-queued communication.
        """
        return self.queueLength

    def setQueueLength(self, value: Optional[PositiveInteger]) -> BswModeSenderPolicy:
        """
        Length of call queue on the sender side. The queue is implemented by the RTE resp.BswScheduler. The value shall be greater or equal to 0. Setting the value of queue Length to 0 implies non-queued communication.
        A None value is a no-op and does not overwrite an existing queueLength.
        """
        if value is not None:
            self.queueLength = value
        return self


class BswModeReceiverPolicy(ARObject, VariationPointCapable):
    """
    Specifies the details for the reception of a mode switch for the referred mode group.
    """

    # BswModeReceiverPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.41, p.103
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEnhancedModeApi                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEnhancedModeApi                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequiredModeGroupRef             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRequiredModeGroupRef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSupportsAsynchronousModeSwitch   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSupportsAsynchronousModeSwitch   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to TRUE the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.
        self.enhancedModeApi: Optional[Boolean] = None

        # The required mode group for which the policy is specified.
        self.requiredModeGroupRef: Optional[RefType] = None

        # Specifies whether the module can handle the reception of an asynchronous mode switch (true) or not (false).
        self.supportsAsynchronousModeSwitch: Optional[Boolean] = None

    def getEnhancedModeApi(self) -> Optional[Boolean]:
        """
        This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to TRUE the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.
        """
        return self.enhancedModeApi

    def setEnhancedModeApi(self, value: Optional[Boolean]) -> BswModeReceiverPolicy:
        """
        This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to TRUE the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.
        A None value is a no-op and does not overwrite an existing enhancedModeApi.
        """
        if value is not None:
            self.enhancedModeApi = value
        return self

    def getRequiredModeGroupRef(self) -> Optional[RefType]:
        """
        The required mode group for which the policy is specified.
        """
        return self.requiredModeGroupRef

    def setRequiredModeGroupRef(self, value: Optional[RefType]) -> BswModeReceiverPolicy:
        """
        The required mode group for which the policy is specified.
        A None value is a no-op and does not overwrite an existing requiredModeGroupRef.
        """
        if value is not None:
            self.requiredModeGroupRef = value
        return self

    def getSupportsAsynchronousModeSwitch(self) -> Optional[Boolean]:
        """
        Specifies whether the module can handle the reception of an asynchronous mode switch (true) or not (false).
        """
        return self.supportsAsynchronousModeSwitch

    def setSupportsAsynchronousModeSwitch(self, value: Optional[Boolean]) -> BswModeReceiverPolicy:
        """
        Specifies whether the module can handle the reception of an asynchronous mode switch (true) or not (false).
        A None value is a no-op and does not overwrite an existing supportsAsynchronousModeSwitch.
        """
        if value is not None:
            self.supportsAsynchronousModeSwitch = value
        return self


class BswBackgroundEvent(BswScheduleEvent):
    """
    A recurring BswEvent which is used to perform background activities. It is
    similar to a BswTimingEvent but has no fixed time period and is activated
    only with low priority.
    """

    # BswBackgroundEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.26, p.89
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswOsTaskExecutionEvent(BswScheduleEvent):
    """
    This BswEvent is supposed to execute BswSchedulableEntitys which have to
    react on the execution of specific OsTasks. Therefore, this event is
    unconditionally raised whenever the OsTask on which it is mapped is
    executed. The main use case for this event is scheduling of Runnables of
    Complex Drivers which have to react on task executions.
    Tags: atp.Status=draft
    """

    # BswOsTaskExecutionEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.27, p.89
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class BswExternalTriggerOccurredEvent(BswScheduleEvent):
    """
    A BswEvent resulting from a trigger released by another module or cluster.
    """

    # BswExternalTriggerOccurredEvent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.30, p.91
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getTriggerRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTriggerRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The trigger associated with this event. The trigger is external to this module.
        self.triggerRef: Optional[RefType] = None

    def getTriggerRef(self) -> Optional[RefType]:
        """
        The trigger associated with this event. The trigger is external to this module.
        """
        return self.triggerRef

    def setTriggerRef(self, value: Optional[RefType]) -> BswExternalTriggerOccurredEvent:
        """
        The trigger associated with this event. The trigger is external to this module.
        A None value is a no-op and does not overwrite an existing triggerRef.
        """
        if value is not None:
            self.triggerRef = value
        return self


class BswApiOptions(ARObject, ABC):
    """
    This meta-class represents the ability to define options for the definition of the signature of function prototypes.
    """

    # BswApiOptions method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate (BSW behavior policies), class BswApiOptions, AUTOSAR_00052.xsd line 9379 (XSD-only; no own table in repo corpus)
    # XSD verified: AUTOSAR_00052.xsd
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEnableTakeAddress         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEnableTakeAddress         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is BswApiOptions:
            raise TypeError("BswApiOptions is an abstract class.")

        super().__init__()

        # If set to true, the BSW Module is able to use the API reference for deriving a pointer to an object
        self.enableTakeAddress: Optional[Boolean] = None

    def getEnableTakeAddress(self) -> Optional[Boolean]:
        """
        If set to true, the BSW Module is able to use the API reference for deriving a pointer to an object
        """
        return self.enableTakeAddress

    def setEnableTakeAddress(self, value: Optional[Boolean]) -> BswApiOptions:
        """
        If set to true, the BSW Module is able to use the API reference for deriving a pointer to an object

        A None value is a no-op and does not overwrite an existing enableTakeAddress.
        """
        if value is not None:
            self.enableTakeAddress = value
        return self


class BswExclusiveAreaPolicy(BswApiOptions, VariationPointCapable):
    """
    The ExclusiveArea for which the BSW Scheduler using this policy.
    """

    # BswExclusiveAreaPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.17, p.83
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getApiPrinciple       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setApiPrinciple       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getExclusiveAreaRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setExclusiveAreaRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Specifies for this ExclusiveArea if either one common set of Enter and Exit APIs for the whole BSW module is requested from the SchM or if the set of Enter and Exit APIs is expected per BswModuleEntity. The default value is "common".
        self.apiPrinciple: Optional[ApiPrincipleEnum] = None

        # The ExclusiveArea for which the BSW Scheduler using this policy.
        self.exclusiveAreaRef: Optional[RefType] = None

    def getApiPrinciple(self) -> Optional[ApiPrincipleEnum]:
        """
        Specifies for this ExclusiveArea if either one common set of Enter and Exit APIs for the whole BSW module is requested from the SchM or if the set of Enter and Exit APIs is expected per BswModuleEntity. The default value is "common".
        """
        return self.apiPrinciple

    def setApiPrinciple(self, value: Optional[ApiPrincipleEnum]) -> BswExclusiveAreaPolicy:
        """
        Specifies for this ExclusiveArea if either one common set of Enter and Exit APIs for the whole BSW module is requested from the SchM or if the set of Enter and Exit APIs is expected per BswModuleEntity. The default value is "common".
        A None value is a no-op and does not overwrite an existing apiPrinciple.
        """
        if value is not None:
            self.apiPrinciple = value
        return self

    def getExclusiveAreaRef(self) -> Optional[RefType]:
        """
        The ExclusiveArea for which the BSW Scheduler using this policy.
        """
        return self.exclusiveAreaRef

    def setExclusiveAreaRef(self, value: Optional[RefType]) -> BswExclusiveAreaPolicy:
        """
        The ExclusiveArea for which the BSW Scheduler using this policy.
        A None value is a no-op and does not overwrite an existing exclusiveAreaRef.
        """
        if value is not None:
            self.exclusiveAreaRef = value
        return self


class BswPerInstanceMemoryPolicy(BswApiOptions, VariationPointCapable):
    """
    The per-instance memory for which the BSW Scheduler using this policy.
    """

    # BswPerInstanceMemoryPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.7, p.70
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getArTypedPerInstanceMemoryRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setArTypedPerInstanceMemoryRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # The arTypedPerInstanceMemory for which the BSW Scheduler using this policy Tags: atp.Splitkey=arTypedPerInstanceMemory
        self.arTypedPerInstanceMemoryRef: Optional[RefType] = None

    def getArTypedPerInstanceMemoryRef(self) -> Optional[RefType]:
        """
        The arTypedPerInstanceMemory for which the BSW Scheduler using this policy Tags: atp.Splitkey=arTypedPerInstanceMemory
        """
        return self.arTypedPerInstanceMemoryRef

    def setArTypedPerInstanceMemoryRef(self, value: Optional[RefType]) -> BswPerInstanceMemoryPolicy:
        """
        The arTypedPerInstanceMemory for which the BSW Scheduler using this policy Tags: atp.Splitkey=arTypedPerInstanceMemory
        A None value is a no-op and does not overwrite an existing arTypedPerInstanceMemoryRef.
        """
        if value is not None:
            self.arTypedPerInstanceMemoryRef = value
        return self


class BswClientPolicy(BswApiOptions, VariationPointCapable):
    """
    The requiredClientServerEntry for which the BSW Scheduler using this policy.
    """

    # BswClientPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.3, p.69
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getRequiredClientServerEntryRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setRequiredClientServerEntryRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # The requiredClientServerEntry for which the BSW Scheduler using this policy. Tags: atp.Splitkey=requiredClientServerEntry
        self.requiredClientServerEntryRef: Optional[RefType] = None

    def getRequiredClientServerEntryRef(self) -> Optional[RefType]:
        """
        The requiredClientServerEntry for which the BSW Scheduler using this policy. Tags: atp.Splitkey=requiredClientServerEntry
        """
        return self.requiredClientServerEntryRef

    def setRequiredClientServerEntryRef(self, value: Optional[RefType]) -> BswClientPolicy:
        """
        The requiredClientServerEntry for which the BSW Scheduler using this policy. Tags: atp.Splitkey=requiredClientServerEntry
        A None value is a no-op and does not overwrite an existing requiredClientServerEntryRef.
        """
        if value is not None:
            self.requiredClientServerEntryRef = value
        return self


class BswInternalTriggeringPointPolicy(BswApiOptions, VariationPointCapable):
    """
    The internal triggering point for which the BSW Scheduler using this policy.
    """

    # BswInternalTriggeringPointPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.5, p.69
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getBswInternalTriggeringPointRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setBswInternalTriggeringPointRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # The BswInternalTriggeringPoint for which the BSW Scheduler using this policy. Tags: atp.Splitkey=bswInternalTriggeringPoint This Attribute is only used by the AUTOSAR Classic Platform.
        self.bswInternalTriggeringPointRef: Optional[RefType] = None

    def getBswInternalTriggeringPointRef(self) -> Optional[RefType]:
        """
        The BswInternalTriggeringPoint for which the BSW Scheduler using this policy. Tags: atp.Splitkey=bswInternalTriggeringPoint This Attribute is only used by the AUTOSAR Classic Platform.
        """
        return self.bswInternalTriggeringPointRef

    def setBswInternalTriggeringPointRef(self, value: Optional[RefType]) -> BswInternalTriggeringPointPolicy:
        """
        The BswInternalTriggeringPoint for which the BSW Scheduler using this policy. Tags: atp.Splitkey=bswInternalTriggeringPoint This Attribute is only used by the AUTOSAR Classic Platform.
        A None value is a no-op and does not overwrite an existing bswInternalTriggeringPointRef.
        """
        if value is not None:
            self.bswInternalTriggeringPointRef = value
        return self


class BswParameterPolicy(BswApiOptions, VariationPointCapable):
    """
    The perInstanceParameter for which the BSW Scheduler using this policy.
    """

    # BswParameterPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.6, p.69
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getPerInstanceParameterRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setPerInstanceParameterRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # The perInstanceParameter for which the BSW Scheduler using this policy. Tags: atp.Splitkey=perInstanceParameter
        self.perInstanceParameterRef: Optional[RefType] = None

    def getPerInstanceParameterRef(self) -> Optional[RefType]:
        """
        The perInstanceParameter for which the BSW Scheduler using this policy. Tags: atp.Splitkey=perInstanceParameter
        """
        return self.perInstanceParameterRef

    def setPerInstanceParameterRef(self, value: Optional[RefType]) -> BswParameterPolicy:
        """
        The perInstanceParameter for which the BSW Scheduler using this policy. Tags: atp.Splitkey=perInstanceParameter
        A None value is a no-op and does not overwrite an existing perInstanceParameterRef.
        """
        if value is not None:
            self.perInstanceParameterRef = value
        return self


class BswReleasedTriggerPolicy(BswApiOptions, VariationPointCapable):
    """
    The Trigger for which the BSW Scheduler using this policy.
    """

    # BswReleasedTriggerPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.8, p.70
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getReleasedTriggerRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setReleasedTriggerRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # The Trigger for which the BSW Scheduler using this policy. Tags: atp.Splitkey=releasedTrigger
        self.releasedTriggerRef: Optional[RefType] = None

    def getReleasedTriggerRef(self) -> Optional[RefType]:
        """
        The Trigger for which the BSW Scheduler using this policy. Tags: atp.Splitkey=releasedTrigger
        """
        return self.releasedTriggerRef

    def setReleasedTriggerRef(self, value: Optional[RefType]) -> BswReleasedTriggerPolicy:
        """
        The Trigger for which the BSW Scheduler using this policy. Tags: atp.Splitkey=releasedTrigger
        A None value is a no-op and does not overwrite an existing releasedTriggerRef.
        """
        if value is not None:
            self.releasedTriggerRef = value
        return self


class BswDataSendPolicy(BswApiOptions, VariationPointCapable):
    """
    The data sent over the BSW Scheduler using this policy.
    """

    # BswDataSendPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.4, p.69
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getProvidedDataRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setProvidedDataRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getProviedeDataRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setProviedeDataRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # note: getProviedeDataRef/setProviedeDataRef model the legacy misspelled PROVIEDE-DATA-REF
    #       (atp.Status="obsolete" in R23-11, "removed" in R26-11) — accepted legacy member, see the deviation tracker.

    def __init__(self):
        super().__init__()

        # The data sent over the BSW Scheduler using this policy. Tags: atp.Splitkey=providedData
        self.providedDataRef: Optional[RefType] = None

        # The data sent over the BSW Scheduler using this policy. (obsolete in R23-11, removed in R26-11, PROVIEDE-DATA-REF)
        self.proviedeDataRef: Optional[RefType] = None

    def getProvidedDataRef(self) -> Optional[RefType]:
        """
        The data sent over the BSW Scheduler using this policy. Tags: atp.Splitkey=providedData
        """
        return self.providedDataRef

    def setProvidedDataRef(self, value: Optional[RefType]) -> BswDataSendPolicy:
        """
        The data sent over the BSW Scheduler using this policy. Tags: atp.Splitkey=providedData
        A None value is a no-op and does not overwrite an existing providedDataRef.
        """
        if value is not None:
            self.providedDataRef = value
        return self

    def getProviedeDataRef(self) -> Optional[RefType]:
        """
        The data sent over the BSW Scheduler using this policy.
        """
        return self.proviedeDataRef

    def setProviedeDataRef(self, value: Optional[RefType]) -> BswDataSendPolicy:
        """
        The data sent over the BSW Scheduler using this policy.

        A None value is a no-op and does not overwrite an existing proviedeDataRef.
        """
        if value is not None:
            self.proviedeDataRef = value
        return self


class BswDataReceptionPolicy(BswApiOptions, VariationPointCapable, ABC):
    """
    Specifies the reception policy for the referred data in sender-receiver communication over the BSW Scheduler. To be used for inter-partition and/or inter-core communication.
    """

    # BswDataReceptionPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.42, p.105
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getReceivedDataRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setReceivedDataRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is BswDataReceptionPolicy:
            raise TypeError("BswDataReceptionPolicy is an abstract class.")

        super().__init__()

        # The data received over the BSW Scheduler using this policy.
        self.receivedDataRef: Optional[RefType] = None

    def getReceivedDataRef(self) -> Optional[RefType]:
        """
        The data received over the BSW Scheduler using this policy.
        """
        return self.receivedDataRef

    def setReceivedDataRef(self, value: Optional[RefType]) -> BswDataReceptionPolicy:
        """
        The data received over the BSW Scheduler using this policy.

        A None value is a no-op and does not overwrite an existing receivedDataRef.
        """
        if value is not None:
            self.receivedDataRef = value
        return self


class BswQueuedDataReceptionPolicy(BswDataReceptionPolicy):
    """
    Reception policy attributes specific for queued receiving.
    """

    # BswQueuedDataReceptionPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.43, p.105
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getQueueLength  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setQueueLength  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Length of queue for received events. The attribute queueLength shall exist at the time when the configuration of the BSW module is finished (constr_10297).
        self.queueLength: Optional[PositiveInteger] = None

    def getQueueLength(self) -> Optional[PositiveInteger]:
        """
        Length of queue for received events.
        """
        return self.queueLength

    def setQueueLength(self, value: Optional[PositiveInteger]) -> BswQueuedDataReceptionPolicy:
        """
        Length of queue for received events.
        A None value is a no-op and does not overwrite an existing queueLength.
        """
        if value is not None:
            self.queueLength = value
        return self


class BswInternalTriggeringPoint(Identifiable, VariationPointCapable):
    """
    Represents the activation point for one or more BswInternalTriggerOccurredEvents.
    """

    # BswInternalTriggeringPoint method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.28, p.91
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSwImplPolicy   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwImplPolicy   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute, when set to value queued, specifies a queued processing of the internal trigger event.
        self.swImplPolicy: Optional[SwImplPolicyEnum] = None

    def getSwImplPolicy(self) -> Optional[SwImplPolicyEnum]:
        """
        This attribute, when set to value queued, specifies a queued processing of the internal trigger event.
        """
        return self.swImplPolicy

    def setSwImplPolicy(self, value: Optional[SwImplPolicyEnum]) -> BswInternalTriggeringPoint:
        """
        This attribute, when set to value queued, specifies a queued processing of the internal trigger event.
        A None value is a no-op and does not overwrite an existing swImplPolicy.
        """
        if value is not None:
            self.swImplPolicy = value
        return self


class RoleBasedBswModuleEntryAssignment(ARObject, VariationPointCapable):
    """
    This class specifies an assignment of a role to a particular BswModuleEntry (usually a configurable callback). With this assignment, the role of the callback is mapped to a specific ServiceNeeds element, so that a tool is able to create appropriate configuration values for the module that implements the AUTOSAR Service.
    """

    # RoleBasedBswModuleEntryAssignment method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 12.3, p.226
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAssignedEntryRef         [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setAssignedEntryRef         [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getRole                     [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setRole                     [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # The assigned entry. It should be an implementedEntry or expectedEntry of the module or cluster that requires the ServiceNeeds.
        self.assignedEntryRef: Optional[RefType] = None

        # This is the role of the assigned BswModuleEntry in the given context. The attribute is required (for example) because different kind of callbacks may be associated with the same ServiceNeeds (e.g. end-notification vs. error-notification). The value shall be the role name of a configurable function call (usually a callback) as standardized in the Software Specification of the related AUTOSAR Service.
        self.role: Optional[Identifier] = None

    def getAssignedEntryRef(self) -> Optional[RefType]:
        """
        The assigned entry. It should be an implementedEntry or expectedEntry of the module or cluster that requires the ServiceNeeds.
        """
        return self.assignedEntryRef

    def setAssignedEntryRef(self, value: Optional[RefType]) -> RoleBasedBswModuleEntryAssignment:
        """
        The assigned entry. It should be an implementedEntry or expectedEntry of the module or cluster that requires the ServiceNeeds.
        A None value is a no-op and does not overwrite an existing assignedEntryRef.
        """
        if value is not None:
            self.assignedEntryRef = value
        return self

    def getRole(self) -> Optional[Identifier]:
        """
        This is the role of the assigned BswModuleEntry in the given context. The attribute is required (for example) because different kind of callbacks may be associated with the same ServiceNeeds (e.g. end-notification vs. error-notification). The value shall be the role name of a configurable function call (usually a callback) as standardized in the Software Specification of the related AUTOSAR Service.
        """
        return self.role

    def setRole(self, value: Optional[Identifier]) -> RoleBasedBswModuleEntryAssignment:
        """
        This is the role of the assigned BswModuleEntry in the given context. The attribute is required (for example) because different kind of callbacks may be associated with the same ServiceNeeds (e.g. end-notification vs. error-notification). The value shall be the role name of a configurable function call (usually a callback) as standardized in the Software Specification of the related AUTOSAR Service.
        A None value is a no-op and does not overwrite an existing role.
        """
        if value is not None:
            self.role = value
        return self


class BswServiceDependency(ServiceDependency, VariationPointCapable):
    """
    Specialization of ServiceDependency in the context of an BswInternalBehavior. It allows to associate BswModuleEntries and data defined for a BSW module or cluster to a given ServiceNeeds element.
    """

    # BswServiceDependency method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 12.2, p.225
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAssignedData             [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] addAssignedData             [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getAssignedEntryRoles       [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] addAssignedEntryRole        [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getIdent                    [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] createIdent                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceNeeds             [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setServiceNeeds             [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # Defines the role of an associated data object (owned by this module or cluster) in the context of the ServiceNeeds element. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=assignedData, assignedData.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        self.assignedData: List[RoleBasedDataAssignment] = []

        # Defines the role of an associated BswModuleEntry in the context of the ServiceNeeds element. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=assignedEntryRole, assignedEntry Role.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.assignedEntryRoles: List[RoleBasedBswModuleEntryAssignment] = []

        # This adds the ability to become referrable to BswService Dependency. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=-100
        self.ident: Optional[BswServiceDependencyIdent] = None

        # The associated ServiceNeeds.
        self.serviceNeeds: Optional[ServiceNeeds] = None

    def getAssignedData(self) -> List[RoleBasedDataAssignment]:
        """
        Defines the role of an associated data object (owned by this module or cluster) in the context of the ServiceNeeds element. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=assignedData, assignedData.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.assignedData

    def addAssignedData(self, value: Optional[RoleBasedDataAssignment]) -> BswServiceDependency:
        """
        Defines the role of an associated data object (owned by this module or cluster) in the context of the ServiceNeeds element. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=assignedData, assignedData.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append to assignedData.
        """
        if value is not None:
            self.assignedData.append(value)
        return self

    def getAssignedEntryRoles(self) -> List[RoleBasedBswModuleEntryAssignment]:
        """
        Defines the role of an associated BswModuleEntry in the context of the ServiceNeeds element. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=assignedEntryRole, assignedEntry Role.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.assignedEntryRoles

    def addAssignedEntryRole(self, value: Optional[RoleBasedBswModuleEntryAssignment]) -> BswServiceDependency:
        """
        Defines the role of an associated BswModuleEntry in the context of the ServiceNeeds element. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=assignedEntryRole, assignedEntry Role.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append to assignedEntryRoles.
        """
        if value is not None:
            self.assignedEntryRoles.append(value)
        return self

    def getIdent(self) -> Optional[BswServiceDependencyIdent]:
        """
        This adds the ability to become referrable to BswService Dependency. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=-100
        """
        return self.ident

    def createIdent(self, short_name: str) -> BswServiceDependencyIdent:
        """
        This adds the ability to become referrable to BswService Dependency. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=-100

        Args:
            short_name: The short name of the BswServiceDependencyIdent

        Returns:
            The created (or existing) BswServiceDependencyIdent
        """
        if self.ident is not None and self.ident.getShortName() == short_name:
            return self.ident
        self.ident = BswServiceDependencyIdent(self, short_name)
        return self.ident

    def getServiceNeeds(self) -> Optional[ServiceNeeds]:
        """
        The associated ServiceNeeds.
        """
        return self.serviceNeeds

    def setServiceNeeds(self, value: Optional[ServiceNeeds]) -> BswServiceDependency:
        """
        The associated ServiceNeeds.
        A None value is a no-op and does not overwrite an existing serviceNeeds.
        """
        if value is not None:
            self.serviceNeeds = value
        return self


class BswInternalBehavior(InternalBehavior):
    """
    Specifies the behavior of a BSW module or a BSW cluster w.r.t. the code entities visible by the BSW Scheduler. It is possible to have several different BswInternalBehaviors referring to the same BswModuleDescription.
    """

    # BswInternalBehavior method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.2, p.68 (page-split pp.67-68)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArTypedPerInstanceMemories          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setArTypedPerInstanceMemories          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createArTypedPerInstanceMemory              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswPerInstanceMemoryPolicies        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswPerInstanceMemoryPolicies        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addBswPerInstanceMemoryPolicy          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addClientPolicy                        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getClientPolicies                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setClientPolicies                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDistinguishedPartitions             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createDistinguishedPartition           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] setDistinguishedPartitions             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getExclusiveAreaPolicies               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setExclusiveAreaPolicies               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addExclusiveAreaPolicy                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInternalTriggeringPoints            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createBswInternalTriggeringPoint       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInternalTriggeringPointPolicies     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInternalTriggeringPointPolicies     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addInternalTriggeringPointPolicy       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeReceiverPolicies                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeReceiverPolicies                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addModeReceiverPolicy                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] setModeSenderPolicies                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getParameterPolicies                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setParameterPolicies                   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addParameterPolicy                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPerInstanceParameters               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPerInstanceParameters               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createPerInstanceParameter                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReceptionPolicies                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addReceptionPolicy                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReleasedTriggerPolicies             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setReleasedTriggerPolicies             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addReleasedTriggerPolicy               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSchedulerNamePrefixes               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createSchedulerNamePrefix              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] setSchedulerNamePrefixes               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSendPolicies                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSendPolicies                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addSendPolicy                          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceDependencies                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceDependencies                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addServiceDependency                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTriggerDirectImplementations        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTriggerDirectImplementations        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addTriggerDirectImplementation         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVariationPointProxies               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVariationPointProxies               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createVariationPointProxy                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addModeSenderPolicy                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeSenderPolicies                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createBswCalledEntity                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswCalledEntities                   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswSchedulableEntity             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswSchedulableEntities              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswInterruptEntity               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswInterruptEntities                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswModuleEntities                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createBswModeSwitchEvent               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswModeSwitchEvents                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswTimingEvent                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswTimingEvents                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswDataReceivedEvent             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswDataReceivedEvents               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswInternalTriggerOccurredEvent  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswInternalTriggerOccurredEvents    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswExternalTriggerOccurredEvent  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswOperationInvokedEvents           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswOperationInvokedEvent         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswExternalTriggerOccurredEvents    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswBackgroundEvent               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createBswInterruptEvent                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createBswOsTaskExecutionEvent          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswBackgroundEvents                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswModeManagerErrorEvent         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswModeManagerErrorEvents           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswModeSwitchedAckEvent          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswModeSwitchedAckEvents            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBswAsynchronousServerCallReturnsEvent [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswAsynchronousServerCallReturnsEvents [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswEvents                           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addIncludedModeDeclarationGroupSet     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIncludedModeDeclarationGroupSets    [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] addIncludedDataTypeSet                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIncludedDataTypeSets                [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Defines an AUTOSAR typed memory-block that needs to be available for each instance of the Basic Software Module. The aggregation of arTypedPerInstanceMemory is subject to variability with the purpose to support variability in the Basic Software Module's implementations. Typically different algorithms in the implementation are requiring different number of memory objects.
        self.arTypedPerInstanceMemories: List[VariableDataPrototype] = []

        # Policy for a arTypedPerInstanceMemory The policy selects the options of the Schedule Manager API generation.
        self.bswPerInstanceMemoryPolicies: List[BswPerInstanceMemoryPolicy] = []

        # Policy for a requiredClientServerEntry. The policy selects the options of the Schedule Manager API generation.
        self.clientPolicies: List[BswClientPolicy] = []

        # Indicates an abstract partition context in which the enclosing BswModuleEntity can be executed.
        self.distinguishedPartitions: List[BswDistinguishedPartition] = []

        # A code entity for which the behavior is described
        self.entities: List[BswModuleEntity] = []

        # An event required by this module behavior.
        self.events: List[BswEvent] = []

        # Policy for an ExclusiveArea in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.
        self.exclusiveAreaPolicies: List[BswExclusiveAreaPolicy] = []

        # The includedDataTypeSet is used by a basic software module for its implementation.
        self.includedDataTypeSets: List[IncludedDataTypeSet] = []

        # This aggregation represents the included ModeDeclarationGroups
        self.includedModeDeclarationGroupSets: List[IncludedModeDeclarationGroupSet] = []

        # An internal triggering point.
        self.internalTriggeringPoints: List[BswInternalTriggeringPoint] = []

        # Policy for an internalTriggeringPoint in this BswInternalBehavior.. The policy selects the options of the Schedule Manager API generation.
        self.internalTriggeringPointPolicies: List[BswInternalTriggeringPointPolicy] = []

        # Implementation policy for the reception of mode switches.
        self.modeReceiverPolicies: List[BswModeReceiverPolicy] = []

        # Implementation policy for providing a mode group.
        self.modeSenderPolicies: List[BswModeSenderPolicy] = []

        # Policy for a perInstanceParameter in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.
        self.parameterPolicies: List[BswParameterPolicy] = []

        # Describes a read only memory object containing characteristic value(s) needed by this BswInternalBehavior. The role name perInstanceParameter is chosen in analogy to the similar role in the context of SwcInternalBehavior. In contrast to constantMemory, this object is not allocated locally by the module's code, but by the BSW Scheduler and it is accessed from the BSW module via the BSW Scheduler API. The main use case is the support of software emulation of calibration data. The aggregation is subject to variability with the purpose to support implementation variants.
        self.perInstanceParameters: List[ParameterDataPrototype] = []

        # Data reception policy for inter-partition and/or inter-core communication.
        self.receptionPolicies: List[BswDataReceptionPolicy] = []

        # Policy for a releasedTrigger. The policy selects the options of the Schedule Manager API generation.
        self.releasedTriggerPolicies: List[BswReleasedTriggerPolicy] = []

        # Optional definition of one or more prefixes to be used for the BswScheduler.
        self.schedulerNamePrefixes: List[BswSchedulerNamePrefix] = []

        # Policy for a providedData. The policy selects the options of the Schedule Manager API generation.
        self.sendPolicies: List[BswDataSendPolicy] = []

        # Defines the requirements on AUTOSAR Services for a particular item. The aggregation is subject to variability with the purpose to support the conditional existence of ServiceNeeds. The aggregation is splitable in order to support that ServiceNeeds might be provided in later development steps.
        self.serviceDependencies: List[BswServiceDependency] = []

        # Specifies a trigger to be directly implemented via OS calls.
        self.triggerDirectImplementations: List[BswTriggerDirectImplementation] = []

        # Proxy of a variation points in the C/C++ implementation.
        self.variationPointProxies: List[VariationPointProxy] = []

    def getArTypedPerInstanceMemories(self):
        """
        Defines an AUTOSAR typed memory-block that needs to be available for each instance of the Basic Software Module. The aggregation of arTypedPerInstanceMemory is subject to variability with the purpose to support variability in the Basic Software Module's implementations. Typically different algorithms in the implementation are requiring different number of memory objects.
        """
        return self.arTypedPerInstanceMemories

    def setArTypedPerInstanceMemories(self, value):
        """
        Defines an AUTOSAR typed memory-block that needs to be available for each instance of the Basic Software Module. The aggregation of arTypedPerInstanceMemory is subject to variability with the purpose to support variability in the Basic Software Module's implementations. Typically different algorithms in the implementation are requiring different number of memory objects.

        A None value is a no-op and does not overwrite an existing arTypedPerInstanceMemories.
        """
        if value is not None:
            self.arTypedPerInstanceMemories = value
        return self

    def createArTypedPerInstanceMemory(self, short_name: str) -> VariableDataPrototype:
        """
        Defines an AUTOSAR typed memory-block that needs to be available for each instance of the Basic Software Module. The aggregation of arTypedPerInstanceMemory is subject to variability with the purpose to support variability in the Basic Software Module's implementations. Typically different algorithms in the implementation are requiring different number of memory objects.


        Returns:
        self for method chaining

        Args:
            short_name: The short name of the VariableDataPrototype

        Returns:
            The created (or existing) VariableDataPrototype
        """
        for item in self.arTypedPerInstanceMemories:
            if item.getShortName() == short_name:
                return item
        item = VariableDataPrototype(self, short_name)
        self.arTypedPerInstanceMemories.append(item)
        return item

    def getBswPerInstanceMemoryPolicies(self):
        """
        Policy for a arTypedPerInstanceMemory The policy selects the options of the Schedule Manager API generation.
        """
        return self.bswPerInstanceMemoryPolicies

    def setBswPerInstanceMemoryPolicies(self, value):
        """
        Policy for a arTypedPerInstanceMemory The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing bswPerInstanceMemoryPolicies.
        """
        if value is not None:
            self.bswPerInstanceMemoryPolicies = value
        return self

    def addBswPerInstanceMemoryPolicy(self, value: Optional[BswPerInstanceMemoryPolicy]) -> BswInternalBehavior:
        """
        Policy for a arTypedPerInstanceMemory The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing bswPerInstanceMemoryPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.bswPerInstanceMemoryPolicies.append(value)
        return self

    def addClientPolicy(self, value: Optional[BswClientPolicy]) -> BswInternalBehavior:
        """
        Policy for a requiredClientServerEntry. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing clientPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.clientPolicies.append(value)
        return self

    def getClientPolicies(self):
        """
        Policy for a requiredClientServerEntry. The policy selects the options of the Schedule Manager API generation.
        """
        return self.clientPolicies

    def setClientPolicies(self, value):
        """
        Policy for a requiredClientServerEntry. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing clientPolicies.
        """
        if value is not None:
            self.clientPolicies = value
        return self

    def getDistinguishedPartitions(self):
        """
        Indicates an abstract partition context in which the enclosing BswModuleEntity can be executed.
        """
        return self.distinguishedPartitions

    def createDistinguishedPartition(self, short_name: str) -> BswDistinguishedPartition:
        """
        Indicates an abstract partition context in which the enclosing BswModuleEntity can be executed.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswDistinguishedPartition):
            partition = BswDistinguishedPartition(self, short_name)
            self.addReferrableElement(partition)
            self.distinguishedPartitions.append(partition)
        return cast(BswDistinguishedPartition, self.getReferrableElement(short_name, BswDistinguishedPartition))

    def setDistinguishedPartitions(self, value):
        """
        Indicates an abstract partition context in which the enclosing BswModuleEntity can be executed.

        A None value is a no-op and does not overwrite an existing distinguishedPartitions.
        """
        if value is not None:
            self.distinguishedPartitions = value
        return self

    def getExclusiveAreaPolicies(self):
        """
        Policy for an ExclusiveArea in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.
        """
        return self.exclusiveAreaPolicies

    def setExclusiveAreaPolicies(self, value):
        """
        Policy for an ExclusiveArea in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing exclusiveAreaPolicies.
        """
        if value is not None:
            self.exclusiveAreaPolicies = value
        return self

    def addExclusiveAreaPolicy(self, value: Optional[BswExclusiveAreaPolicy]) -> BswInternalBehavior:
        """
        Policy for an ExclusiveArea in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing exclusiveAreaPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.exclusiveAreaPolicies.append(value)
        return self

    def getInternalTriggeringPoints(self):
        """
        An internal triggering point.
        """
        return self.internalTriggeringPoints

    def createBswInternalTriggeringPoint(self, short_name: str) -> BswInternalTriggeringPoint:
        """
        An internal triggering point.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswInternalTriggeringPoint):
            entity = BswInternalTriggeringPoint(self, short_name)
            self.addReferrableElement(entity)
            self.internalTriggeringPoints.append(entity)
        return cast(BswInternalTriggeringPoint, self.getReferrableElement(short_name, BswInternalTriggeringPoint))

    def getInternalTriggeringPointPolicies(self):
        """
        Policy for an internalTriggeringPoint in this BswInternalBehavior.. The policy selects the options of the Schedule Manager API generation.
        """
        return self.internalTriggeringPointPolicies

    def setInternalTriggeringPointPolicies(self, value):
        """
        Policy for an internalTriggeringPoint in this BswInternalBehavior.. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing internalTriggeringPointPolicies.
        """
        if value is not None:
            self.internalTriggeringPointPolicies = value
        return self

    def addInternalTriggeringPointPolicy(self, value: Optional[BswInternalTriggeringPointPolicy]) -> BswInternalBehavior:
        """
        Policy for an internalTriggeringPoint in this BswInternalBehavior.. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing internalTriggeringPointPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.internalTriggeringPointPolicies.append(value)
        return self

    def getModeReceiverPolicies(self):
        """
        Implementation policy for the reception of mode switches.
        """
        return self.modeReceiverPolicies

    def setModeReceiverPolicies(self, value):
        """
        Implementation policy for the reception of mode switches.

        A None value is a no-op and does not overwrite an existing modeReceiverPolicies.
        """
        if value is not None:
            self.modeReceiverPolicies = value
        return self

    def addModeReceiverPolicy(self, value: Optional[BswModeReceiverPolicy]) -> BswInternalBehavior:
        """
        Implementation policy for the reception of mode switches.

        A None value is a no-op and does not append to the existing modeReceiverPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.modeReceiverPolicies.append(value)
        return self

    def setModeSenderPolicies(self, value):
        """
        Implementation policy for providing a mode group.

        A None value is a no-op and does not overwrite an existing modeSenderPolicies.
        """
        if value is not None:
            self.modeSenderPolicies = value
        return self

    def getParameterPolicies(self):
        """
        Policy for a perInstanceParameter in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.
        """
        return self.parameterPolicies

    def setParameterPolicies(self, value):
        """
        Policy for a perInstanceParameter in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing parameterPolicies.
        """
        if value is not None:
            self.parameterPolicies = value
        return self

    def addParameterPolicy(self, value: Optional[BswParameterPolicy]) -> BswInternalBehavior:
        """
        Policy for a perInstanceParameter in this BswInternalBehavior. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing parameterPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.parameterPolicies.append(value)
        return self

    def getPerInstanceParameters(self):
        """
        Describes a read only memory object containing characteristic value(s) needed by this BswInternalBehavior. The role name perInstanceParameter is chosen in analogy to the similar role in the context of SwcInternalBehavior. In contrast to constantMemory, this object is not allocated locally by the module's code, but by the BSW Scheduler and it is accessed from the BSW module via the BSW Scheduler API. The main use case is the support of software emulation of calibration data. The aggregation is subject to variability with the purpose to support implementation variants.
        """
        return self.perInstanceParameters

    def setPerInstanceParameters(self, value):
        """
        Describes a read only memory object containing characteristic value(s) needed by this BswInternalBehavior. The role name perInstanceParameter is chosen in analogy to the similar role in the context of SwcInternalBehavior. In contrast to constantMemory, this object is not allocated locally by the module's code, but by the BSW Scheduler and it is accessed from the BSW module via the BSW Scheduler API. The main use case is the support of software emulation of calibration data. The aggregation is subject to variability with the purpose to support implementation variants.

        A None value is a no-op and does not overwrite an existing perInstanceParameters.
        """
        if value is not None:
            self.perInstanceParameters = value
        return self

    def createPerInstanceParameter(self, short_name: str) -> ParameterDataPrototype:
        """
        Describes a read only memory object containing characteristic value(s) needed by this BswInternalBehavior. The role name perInstanceParameter is chosen in analogy to the similar role in the context of SwcInternalBehavior. In contrast to constantMemory, this object is not allocated locally by the module's code, but by the BSW Scheduler and it is accessed from the BSW module via the BSW Scheduler API. The main use case is the support of software emulation of calibration data. The aggregation is subject to variability with the purpose to support implementation variants.


        Returns:
        self for method chaining

        Args:
            short_name: The short name of the ParameterDataPrototype

        Returns:
            The created (or existing) ParameterDataPrototype
        """
        for item in self.perInstanceParameters:
            if item.getShortName() == short_name:
                return item
        item = ParameterDataPrototype(self, short_name)
        self.perInstanceParameters.append(item)
        return item

    def getReceptionPolicies(self):
        """
        Data reception policy for inter-partition and/or inter-core communication.
        """
        return self.receptionPolicies

    def addReceptionPolicy(self, value):
        """
        Data reception policy for inter-partition and/or inter-core communication.

        A None value is a no-op and does not append to the existing receptionPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.receptionPolicies.append(value)
        return self

    def getReleasedTriggerPolicies(self):
        """
        Policy for a releasedTrigger. The policy selects the options of the Schedule Manager API generation.
        """
        return self.releasedTriggerPolicies

    def setReleasedTriggerPolicies(self, value):
        """
        Policy for a releasedTrigger. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing releasedTriggerPolicies.
        """
        if value is not None:
            self.releasedTriggerPolicies = value
        return self

    def addReleasedTriggerPolicy(self, value: Optional[BswReleasedTriggerPolicy]) -> BswInternalBehavior:
        """
        Policy for a releasedTrigger. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing releasedTriggerPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.releasedTriggerPolicies.append(value)
        return self

    def getSchedulerNamePrefixes(self) -> List[BswSchedulerNamePrefix]:
        """
        Optional definition of one or more prefixes to be used for the BswScheduler.
        """
        return self.schedulerNamePrefixes

    def createSchedulerNamePrefix(self, short_name: str) -> BswSchedulerNamePrefix:
        """
        Optional definition of one or more prefixes to be used for the BswScheduler.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswSchedulerNamePrefix):
            prefix = BswSchedulerNamePrefix(self, short_name)
            self.addReferrableElement(prefix)
            self.schedulerNamePrefixes.append(prefix)
        return cast(BswSchedulerNamePrefix, self.getReferrableElement(short_name, BswSchedulerNamePrefix))

    def setSchedulerNamePrefixes(self, value):
        """
        Optional definition of one or more prefixes to be used for the BswScheduler.

        A None value is a no-op and does not overwrite an existing schedulerNamePrefixes.
        """
        if value is not None:
            self.schedulerNamePrefixes = value
        return self

    def getSendPolicies(self):
        """
        Policy for a providedData. The policy selects the options of the Schedule Manager API generation.
        """
        return self.sendPolicies

    def setSendPolicies(self, value):
        """
        Policy for a providedData. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not overwrite an existing sendPolicies.
        """
        if value is not None:
            self.sendPolicies = value
        return self

    def addSendPolicy(self, value: Optional[BswDataSendPolicy]) -> BswInternalBehavior:
        """
        Policy for a providedData. The policy selects the options of the Schedule Manager API generation.

        A None value is a no-op and does not append to the existing sendPolicies.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.sendPolicies.append(value)
        return self

    def getServiceDependencies(self):
        """
        Defines the requirements on AUTOSAR Services for a particular item. The aggregation is subject to variability with the purpose to support the conditional existence of ServiceNeeds. The aggregation is splitable in order to support that ServiceNeeds might be provided in later development steps.
        """
        return self.serviceDependencies

    def setServiceDependencies(self, value):
        """
        Defines the requirements on AUTOSAR Services for a particular item. The aggregation is subject to variability with the purpose to support the conditional existence of ServiceNeeds. The aggregation is splitable in order to support that ServiceNeeds might be provided in later development steps.

        A None value is a no-op and does not overwrite an existing serviceDependencies.
        """
        if value is not None:
            self.serviceDependencies = value
        return self

    def addServiceDependency(self, dependency: BswServiceDependency):
        """
        Defines the requirements on AUTOSAR Services for a particular item. The aggregation is subject to variability with the purpose to support the conditional existence of ServiceNeeds. The aggregation is splitable in order to support that ServiceNeeds might be provided in later development steps.

        A None value is a no-op and does not append to the existing serviceDependencies.

        Returns:
            self for method chaining
        """
        self.serviceDependencies.append(dependency)
        return self

    def getTriggerDirectImplementations(self):
        """
        Specifies a trigger to be directly implemented via OS calls.
        """
        return self.triggerDirectImplementations

    def setTriggerDirectImplementations(self, value):
        """
        Specifies a trigger to be directly implemented via OS calls.

        A None value is a no-op and does not overwrite an existing triggerDirectImplementations.
        """
        if value is not None:
            self.triggerDirectImplementations = value
        return self

    def addTriggerDirectImplementation(self, value: Optional[BswTriggerDirectImplementation]) -> BswInternalBehavior:
        """
        Specifies a trigger to be directly implemented via OS calls.

        A None value is a no-op and does not append to the existing triggerDirectImplementations.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.triggerDirectImplementations.append(value)
        return self

    def getVariationPointProxies(self):
        """
        Proxy of a variation points in the C/C++ implementation.
        """
        return self.variationPointProxies

    def setVariationPointProxies(self, value):
        """
        Proxy of a variation points in the C/C++ implementation.

        A None value is a no-op and does not overwrite an existing variationPointProxies.
        """
        if value is not None:
            self.variationPointProxies = value
        return self

    def createVariationPointProxy(self, short_name: str) -> VariationPointProxy:
        """
        Proxy of a variation points in the C/C++ implementation.


        Returns:
        self for method chaining

        Args:
            short_name: The short name of the VariationPointProxy

        Returns:
            The created (or existing) VariationPointProxy
        """
        for item in self.variationPointProxies:
            if item.getShortName() == short_name:
                return item
        item = VariationPointProxy(self, short_name)
        self.variationPointProxies.append(item)
        return item

    def addModeSenderPolicy(self, policy: BswModeSenderPolicy):
        """
        Implementation policy for providing a mode group.

        A None value is a no-op and does not append to the existing modeSenderPolicies.

        Returns:
            self for method chaining
        """
        self.modeSenderPolicies.append(policy)

    def getModeSenderPolicies(self) -> List[BswModeSenderPolicy]:
        """
        Implementation policy for providing a mode group.
        """
        return self.modeSenderPolicies

    def createBswCalledEntity(self, short_name: str) -> BswCalledEntity:
        """
        A code entity for which the behavior is described

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswCalledEntity):
            entity = BswCalledEntity(self, short_name)
            self.addReferrableElement(entity)
            self.entities.append(entity)
        return cast(BswCalledEntity, self.getReferrableElement(short_name, BswCalledEntity))

    def getBswCalledEntities(self) -> List[BswCalledEntity]:
        """
        A code entity for which the behavior is described
        """
        return [a for a in self.entities if isinstance(a, BswCalledEntity)]

    def createBswSchedulableEntity(self, short_name: str) -> BswSchedulableEntity:
        """
        A code entity for which the behavior is described

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswSchedulableEntity):
            entity = BswSchedulableEntity(self, short_name)
            self.addReferrableElement(entity)
            self.entities.append(entity)
        return cast(BswSchedulableEntity, self.getReferrableElement(short_name, BswSchedulableEntity))

    def getBswSchedulableEntities(self) -> List[BswSchedulableEntity]:
        """
        A code entity for which the behavior is described
        """
        return [a for a in self.entities if isinstance(a, BswSchedulableEntity)]

    def createBswInterruptEntity(self, short_name: str) -> BswInterruptEntity:
        """
        A code entity for which the behavior is described

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswInterruptEntity):
            entity = BswInterruptEntity(self, short_name)
            self.addReferrableElement(entity)
            self.entities.append(entity)
        return cast(BswInterruptEntity, self.getReferrableElement(short_name, BswInterruptEntity))

    def getBswInterruptEntities(self) -> List[BswInterruptEntity]:
        """
        A code entity for which the behavior is described
        """
        return [a for a in self.entities if isinstance(a, BswInterruptEntity)]

    def getBswModuleEntities(self) -> List[BswModuleEntity]:
        """
        A code entity for which the behavior is described
        """
        return list(filter(lambda a: isinstance(a, BswModuleEntity), self.entities))

    def createBswModeSwitchEvent(self, short_name: str) -> BswModeSwitchEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswModeSwitchEvent):
            event = BswModeSwitchEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswModeSwitchEvent, self.getReferrableElement(short_name, BswModeSwitchEvent))

    def getBswModeSwitchEvents(self) -> List[BswModeSwitchEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswModeSwitchEvent)]

    def createBswTimingEvent(self, short_name: str) -> BswTimingEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswTimingEvent):
            event = BswTimingEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswTimingEvent, self.getReferrableElement(short_name, BswTimingEvent))

    def getBswTimingEvents(self) -> List[BswTimingEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswTimingEvent)]

    def createBswDataReceivedEvent(self, short_name: str) -> BswDataReceivedEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswDataReceivedEvent):
            event = BswDataReceivedEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswDataReceivedEvent, self.getReferrableElement(short_name, BswDataReceivedEvent))

    def getBswDataReceivedEvents(self) -> List[BswDataReceivedEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswDataReceivedEvent)]

    def createBswInternalTriggerOccurredEvent(self, short_name: str) -> BswInternalTriggerOccurredEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswInternalTriggerOccurredEvent):
            event = BswInternalTriggerOccurredEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswInternalTriggerOccurredEvent, self.getReferrableElement(short_name, BswInternalTriggerOccurredEvent))

    def getBswInternalTriggerOccurredEvents(self) -> List[BswInternalTriggerOccurredEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswInternalTriggerOccurredEvent)]

    def createBswExternalTriggerOccurredEvent(self, short_name: str) -> BswExternalTriggerOccurredEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswExternalTriggerOccurredEvent):
            event = BswExternalTriggerOccurredEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswExternalTriggerOccurredEvent, self.getReferrableElement(short_name, BswExternalTriggerOccurredEvent))

    def getBswOperationInvokedEvents(self) -> List[BswOperationInvokedEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswOperationInvokedEvent)]

    def createBswOperationInvokedEvent(self, short_name: str) -> BswOperationInvokedEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswOperationInvokedEvent):
            event = BswOperationInvokedEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswOperationInvokedEvent, self.getReferrableElement(short_name, BswOperationInvokedEvent))

    def getBswExternalTriggerOccurredEvents(self) -> List[BswExternalTriggerOccurredEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswExternalTriggerOccurredEvent)]

    def createBswBackgroundEvent(self, short_name: str) -> BswBackgroundEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswBackgroundEvent):
            event = BswBackgroundEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswBackgroundEvent, self.getReferrableElement(short_name, BswBackgroundEvent))

    def createBswInterruptEvent(self, short_name: str) -> BswEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """

        if not self.IsReferrableElementExists(short_name, BswInterruptEvent):
            event = BswInterruptEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswInterruptEvent, self.getReferrableElement(short_name, BswInterruptEvent))

    def createBswOsTaskExecutionEvent(self, short_name: str) -> BswOsTaskExecutionEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswOsTaskExecutionEvent):
            event = BswOsTaskExecutionEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswOsTaskExecutionEvent, self.getReferrableElement(short_name, BswOsTaskExecutionEvent))

    def getBswBackgroundEvents(self) -> List[BswBackgroundEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswBackgroundEvent)]

    def createBswModeManagerErrorEvent(self, short_name: str) -> BswModeManagerErrorEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswModeManagerErrorEvent):
            event = BswModeManagerErrorEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswModeManagerErrorEvent, self.getReferrableElement(short_name, BswModeManagerErrorEvent))

    def getBswModeManagerErrorEvents(self) -> List[BswModeManagerErrorEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswModeManagerErrorEvent)]

    def createBswModeSwitchedAckEvent(self, short_name: str) -> BswModeSwitchedAckEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswModeSwitchedAckEvent):
            event = BswModeSwitchedAckEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswModeSwitchedAckEvent, self.getReferrableElement(short_name, BswModeSwitchedAckEvent))

    def getBswModeSwitchedAckEvents(self) -> List[BswModeSwitchedAckEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswModeSwitchedAckEvent)]

    def createBswAsynchronousServerCallReturnsEvent(self, short_name: str) -> BswAsynchronousServerCallReturnsEvent:
        """
        An event required by this module behavior.

        Args:
            short_name: The short name of the created element

        Returns:
            The created element
        """
        if not self.IsReferrableElementExists(short_name, BswAsynchronousServerCallReturnsEvent):
            event = BswAsynchronousServerCallReturnsEvent(self, short_name)
            self.addReferrableElement(event)
            self.events.append(event)
        return cast(BswAsynchronousServerCallReturnsEvent, self.getReferrableElement(short_name, BswAsynchronousServerCallReturnsEvent))

    def getBswAsynchronousServerCallReturnsEvents(self) -> List[BswAsynchronousServerCallReturnsEvent]:
        """
        An event required by this module behavior.
        """
        return [a for a in self.events if isinstance(a, BswAsynchronousServerCallReturnsEvent)]

    def getBswEvents(self) -> List[BswEvent]:
        """
        An event required by this module behavior.
        """
        return list(filter(lambda a: isinstance(a, BswEvent), self.events))

    def addIncludedModeDeclarationGroupSet(self, group_set: IncludedModeDeclarationGroupSet):
        """
        This aggregation represents the included ModeDeclarationGroups

        A None value is a no-op and does not append to the existing includedModeDeclarationGroupSets.

        Returns:
            self for method chaining
        """
        self.includedModeDeclarationGroupSets.append(group_set)

    def getIncludedModeDeclarationGroupSets(self) -> List[IncludedModeDeclarationGroupSet]:
        """
        This aggregation represents the included ModeDeclarationGroups
        """
        return self.includedModeDeclarationGroupSets

    def addIncludedDataTypeSet(self, type_set: IncludedDataTypeSet):
        """
        The includedDataTypeSet is used by a basic software module for its implementation.

        A None value is a no-op and does not append to the existing includedDataTypeSets.

        Returns:
            self for method chaining
        """
        self.includedDataTypeSets.append(type_set)

    def getIncludedDataTypeSets(self) -> List[IncludedDataTypeSet]:
        """
        The includedDataTypeSet is used by a basic software module for its implementation.
        """
        return self.includedDataTypeSets


class BswTriggerDirectImplementation(ARObject, VariationPointCapable):
    """
    Specifies a released trigger to be directly implemented via OS calls, for example in a Complex Driver module.
    """

    # BswTriggerDirectImplementation method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.38, p.102
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCat2Isr              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCat2Isr              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMasteredTriggerRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMasteredTriggerRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTask                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTask                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The name of the OS category 2 ISR, which is controlled by the referred trigger. This means, that the module manages the category 2 ISR (e.g. according hardware initialization and enabling of ISR). Instead of calling an RTE / SchM API to raise the appropriate events in components or modules receiving the trigger, this ISR directly schedules the triggered ExecutableEntitys. The ISR name is required by the integrator to map the Bsw Events and RTEEvents to this ISR.
        self.cat2Isr: Optional[Identifier] = None

        # The trigger which is directly mastered by this module. There may be several different BswTriggerDirect Implementations mastering the same Trigger. This may be required e.g. due to memory partitioning.
        self.masteredTriggerRef: Optional[RefType] = None

        # The name of the OS task, which is controlled by the referred trigger. This means, that the module uses the trigger condition to directly activate an OS task instead of calling an API of the BswScheduler. The task name is required by the RTE generator resp. BswScheduler to raise the appropriate events in components or modules receiving the trigger.
        self.task: Optional[Identifier] = None

    def getCat2Isr(self) -> Optional[Identifier]:
        """
        The name of the OS category 2 ISR, which is controlled by the referred trigger. This means, that the module manages the category 2 ISR (e.g. according hardware initialization and enabling of ISR). Instead of calling an RTE / SchM API to raise the appropriate events in components or modules receiving the trigger, this ISR directly schedules the triggered ExecutableEntitys. The ISR name is required by the integrator to map the Bsw Events and RTEEvents to this ISR.
        """
        return self.cat2Isr

    def setCat2Isr(self, value: Optional[Identifier]) -> BswTriggerDirectImplementation:
        """
        The name of the OS category 2 ISR, which is controlled by the referred trigger. This means, that the module manages the category 2 ISR (e.g. according hardware initialization and enabling of ISR). Instead of calling an RTE / SchM API to raise the appropriate events in components or modules receiving the trigger, this ISR directly schedules the triggered ExecutableEntitys. The ISR name is required by the integrator to map the Bsw Events and RTEEvents to this ISR.
        A None value is a no-op and does not overwrite an existing cat2Isr.
        """
        if value is not None:
            self.cat2Isr = value
        return self

    def getMasteredTriggerRef(self) -> Optional[RefType]:
        """
        The trigger which is directly mastered by this module. There may be several different BswTriggerDirect Implementations mastering the same Trigger. This may be required e.g. due to memory partitioning.
        """
        return self.masteredTriggerRef

    def setMasteredTriggerRef(self, value: Optional[RefType]) -> BswTriggerDirectImplementation:
        """
        The trigger which is directly mastered by this module. There may be several different BswTriggerDirect Implementations mastering the same Trigger. This may be required e.g. due to memory partitioning.
        A None value is a no-op and does not overwrite an existing masteredTriggerRef.
        """
        if value is not None:
            self.masteredTriggerRef = value
        return self

    def getTask(self) -> Optional[Identifier]:
        """
        The name of the OS task, which is controlled by the referred trigger. This means, that the module uses the trigger condition to directly activate an OS task instead of calling an API of the BswScheduler. The task name is required by the RTE generator resp. BswScheduler to raise the appropriate events in components or modules receiving the trigger.
        """
        return self.task

    def setTask(self, value: Optional[Identifier]) -> BswTriggerDirectImplementation:
        """
        The name of the OS task, which is controlled by the referred trigger. This means, that the module uses the trigger condition to directly activate an OS task instead of calling an API of the BswScheduler. The task name is required by the RTE generator resp. BswScheduler to raise the appropriate events in components or modules receiving the trigger.
        A None value is a no-op and does not overwrite an existing task.
        """
        if value is not None:
            self.task = value
        return self
