"""
This module contains classes for representing AUTOSAR Basic Software (BSW) interfaces.
BSW interfaces define how BSW modules interact with other software components,
including dependencies, module entries, and client-server interfaces.
"""

from typing import List, Optional, cast
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintable
from armodel.models.M2.MSR.DataDictionary.ServiceProcessTask import SwServiceArg
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, Identifier, NameToken, RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, AREnum


class BswEntryKindEnum(AREnum):
    """
    Denotes the mechanism by which the entry into the Bsw module shall be called.
    """

    # BswEntryKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.2, p.34
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BswModuleEntry.bswEntryKind
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This BswModuleEntry specifies an abstract signature of C-functions. The signature needs to be implemented by concrete BswModuleEntrys Tags: atp.EnumerationLiteralIndex=0
    ABSTRACT = "ABSTRACT"

    # This BswModuleEntry specifies a concrete C-function with its signature. Tags: atp.EnumerationLiteralIndex=1
    CONCRETE = "CONCRETE"

    def __init__(self):
        super().__init__([BswEntryKindEnum.ABSTRACT, BswEntryKindEnum.CONCRETE])


class BswCallType(AREnum):
    """
    Denotes the mechanism by which the entry into the Bsw module shall be called.
    """

    # BswCallType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.4, p.36
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BswModuleEntry.callType
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Callback (i.e. the caller specifies the signature) Tags: atp.EnumerationLiteralIndex=0
    CALLBACK = "CALLBACK"

    # Callout - provide defined means to extend the functionality of an existing module. In this case caller specifies the signature. Tags: atp.EnumerationLiteralIndex=4
    CALLOUT = "CALLOUT"

    # Interrupt routine Tags: atp.EnumerationLiteralIndex=1
    INTERRUPT = "INTERRUPT"

    # Regular API call Tags: atp.EnumerationLiteralIndex=2
    REGULAR = "REGULAR"

    # Called by the scheduler Tags: atp.EnumerationLiteralIndex=3
    SCHEDULED = "SCHEDULED"

    def __init__(self):
        super().__init__([BswCallType.CALLBACK, BswCallType.CALLOUT, BswCallType.INTERRUPT, BswCallType.REGULAR, BswCallType.SCHEDULED])


class BswExecutionContext(AREnum):
    """
    Specifies the execution context required or guaranteed for the call associated with this service.
    """

    # BswExecutionContext method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.3, p.34
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BswModuleEntry.executionContext
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Context of an OS "hook" routine always Tags: atp.EnumerationLiteralIndex=0
    HOOK = "HOOK"

    # CAT1 interrupt context always Tags: atp.EnumerationLiteralIndex=1
    INTERRUPT_CAT_1 = "INTERRUPT-CAT-1"

    # CAT2 interrupt context always Tags: atp.EnumerationLiteralIndex=2
    INTERRUPT_CAT_2 = "INTERRUPT-CAT-2"

    # Task context always Tags: atp.EnumerationLiteralIndex=3
    TASK = "TASK"

    # The execution context is not specified by the API Tags: atp.EnumerationLiteralIndex=4
    UNSPECIFIED = "UNSPECIFIED"

    def __init__(self):
        super().__init__([BswExecutionContext.HOOK, BswExecutionContext.INTERRUPT_CAT_1, BswExecutionContext.INTERRUPT_CAT_2, BswExecutionContext.TASK, BswExecutionContext.UNSPECIFIED])


class SwServiceImplPolicyEnum(AREnum):
    """
    This specifies the legal values for the implementation policies for services (in AUTOSAR: BswModule Entry-s).
    """

    # SwServiceImplPolicyEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.5, p.36
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BswModuleEntry.swServiceImplPolicy
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # inline service definition. Tags: atp.EnumerationLiteralIndex=0
    INLINE = "INLINE"

    # The service (in AUTOSAR: BswModuleEntry) is implemented in a way that it either resolves to an inline function or to a standard function depending on conditions set at a later point in time. The following two values are standardized (to be used for code sections only and exclusively to each other): • INLINE - The code section is declared with the keyword "inline". • LOCAL_INLINE - The code section is declared with the keyword "static inline". In both cases (INLINE and LOCAL_INLINE) the inline expansion depends on the compiler. Depending on this, the code section either corresponds to an actual section in memory or is put into the section of the caller. Tags: atp.EnumerationLiteralIndex=1
    INLINE_CONDITIONAL = "INLINE-CONDITIONAL"

    # macro service definition. Tags: atp.EnumerationLiteralIndex=2
    MACRO = "MACRO"

    # Standard service and default value, if nothing is defined. Tags: atp.EnumerationLiteralIndex=3
    STANDARD = "STANDARD"

    def __init__(self):
        super().__init__([SwServiceImplPolicyEnum.INLINE, SwServiceImplPolicyEnum.INLINE_CONDITIONAL, SwServiceImplPolicyEnum.MACRO, SwServiceImplPolicyEnum.STANDARD])


class BswModuleDependency(Identifiable):
    """
    This class collects the dependencies of a BSW module or cluster on a certain other BSW module.
    """

    # BswModuleDependency method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.17, p.48
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getTargetModuleId   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetModuleId   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTargetModuleRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTargetModuleRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # AUTOSAR identifier of the target module of which the dependencies are defined. This information is optional, because the target module may also be identified by targetModuleRef. Tags: xml.sequenceOffset=5
        self.targetModuleId: Optional[PositiveInteger] = None

        # Reference to the target module. It is an <<atpUriDef>> because the reference shall be used to identify the target module without actually needing the description of that target module. Stereotypes: atpSplitable; atpUriDef; atpVariation Tags: atp.Splitkey=targetModuleRef.bswModuleDescription, targetModuleRef.variationPoint.shortLabel vh.latestBindingTime=preCompileTime xml.sequenceOffset=7
        self.targetModuleRef: Optional[RefType] = None

    def getTargetModuleId(self) -> Optional[PositiveInteger]:
        """
        AUTOSAR identifier of the target module of which the dependencies are defined. This information is optional, because the target module may also be identified by targetModuleRef.
        """
        return self.targetModuleId

    def setTargetModuleId(self, value: Optional[PositiveInteger]) -> "BswModuleDependency":
        """
        AUTOSAR identifier of the target module of which the dependencies are defined. This information is optional, because the target module may also be identified by targetModuleRef.
        A None value is a no-op and does not overwrite an existing targetModuleId.
        """
        if value is not None:
            self.targetModuleId = value
        return self

    def getTargetModuleRef(self) -> Optional[RefType]:
        """
        Reference to the target module. It is an <<atpUriDef>> because the reference shall be used to identify the target module without actually needing the description of that target module.
        """
        return self.targetModuleRef

    def setTargetModuleRef(self, value: Optional[RefType]) -> "BswModuleDependency":
        """
        Reference to the target module. It is an <<atpUriDef>> because the reference shall be used to identify the target module without actually needing the description of that target module.
        A None value is a no-op and does not overwrite an existing targetModuleRef.
        """
        if value is not None:
            self.targetModuleRef = value
        return self


class BswModuleEntry(AtpBlueprintable):
    """
    This class represents a single API entry (C-function prototype) into the BSW module or cluster. The name of the C-function is equal to the short name of this element with one exception: In case of multiple instances of a module on the same CPU, special rules for "infixes" apply, see description of class BswImplementation. Tags: atp.recommendedPackage=BswModuleEntrys
    """

    # BswModuleEntry method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.1, p.33
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArguments                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createArgument               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBswEntryKind              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswEntryKind              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCallType                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCallType                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getExecutionContext          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setExecutionContext          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFunctionPrototypeEmitter  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFunctionPrototypeEmitter  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsReentrant               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsReentrant               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsSynchronous             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsSynchronous             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReturnType                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createReturnType             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRole                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRole                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceId                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceId                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwServiceImplPolicy       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwServiceImplPolicy       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] __str__                      [x] impl  [—] docstring  [—] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # An argument belonging to this BswModuleEntry. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=argument.shortName, argument.variation Point.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=45
        self.arguments: List[SwServiceArg] = []

        # This describes whether the entry is concrete or abstract. If the attribute is missing the entry is considered as concrete. Tags: xml.sequenceOffset=40
        self.bswEntryKind: Optional[BswEntryKindEnum] = None

        # The type of call associated with this service. Tags: xml.sequenceOffset=25
        self.callType: Optional[BswCallType] = None

        # Specifies the execution context which is required (in case of entries into this module) or guaranteed (in case of entries called from this module) for this service. Tags: xml.sequenceOffset=30
        self.executionContext: Optional[BswExecutionContext] = None

        # This attribute is used to control the generation of function prototypes. If set to "RTE", the RTE generates the function prototypes in the Module Interlink Header File.
        self.functionPrototypeEmitter: Optional[NameToken] = None

        # Reentrancy from the viewpoint of function callers: • true: Enables the service to be invoked again, before the service has finished. • false: It is prohibited to invoke the service again before is has finished. Tags: xml.sequenceOffset=15
        self.isReentrant: Optional[Boolean] = None

        # Synchronicity from the viewpoint of function callers: • true: This calls a synchronous service, i.e. the service is completed when the call returns. • false: The service (on semantical level) may not be complete when the call returns. Tags: xml.sequenceOffset=20
        self.isSynchronous: Optional[Boolean] = None

        # The return type belonging to this bswModuleEntry. Tags: xml.sequenceOffset=40
        self.returnType: Optional[SwServiceArg] = None

        # Specifies the role of the entry in the given context. It shall be equal to the standardized name of the service call, especially in cases where no ServiceIdentifier is specified, e.g. for callbacks. Note that the ShortName is not always sufficient because it maybe vendor specific (e.g. for callbacks which can have more than one instance). Tags: xml.sequenceOffset=10
        self.role: Optional[Identifier] = None

        # Refers to the service identifier of the Standardized Interfaces of AUTOSAR basic software. For non-standardized interfaces, it can optionally be used for proprietary identification. Tags: xml.sequenceOffset=5
        self.serviceId: Optional[PositiveInteger] = None

        # Denotes the implementation policy as a standard function call, inline function or macro. This has to be specified on interface level because it determines the signature of the call. Tags: xml.sequenceOffset=35
        self.swServiceImplPolicy: Optional[SwServiceImplPolicyEnum] = None

    def getArguments(self) -> List[SwServiceArg]:
        """
        An argument belonging to this BswModuleEntry. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=argument.shortName, argument.variation Point.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=45
        """
        return self.arguments

    def createArgument(self, short_name: str) -> SwServiceArg:
        """
        An argument belonging to this BswModuleEntry. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=argument.shortName, argument.variation Point.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=45

        Args:
            short_name: The short name for the new argument

        Returns:
            The created SwServiceArg instance
        """
        if not self.IsReferrableElementExists(short_name, SwServiceArg):
            arg = SwServiceArg(self, short_name)
            self.addReferrableElement(arg)
            self.arguments.append(arg)
        return cast(SwServiceArg, self.getReferrableElement(short_name, SwServiceArg))

    def getBswEntryKind(self) -> Optional[BswEntryKindEnum]:
        """
        This describes whether the entry is concrete or abstract. If the attribute is missing the entry is considered as concrete. Tags: xml.sequenceOffset=40
        """
        return self.bswEntryKind

    def setBswEntryKind(self, value: Optional[BswEntryKindEnum]) -> "BswModuleEntry":
        """
        This describes whether the entry is concrete or abstract. If the attribute is missing the entry is considered as concrete. Tags: xml.sequenceOffset=40
        A None value is a no-op and does not overwrite an existing bswEntryKind.
        """
        if value is not None:
            self.bswEntryKind = value
        return self

    def getCallType(self) -> Optional[BswCallType]:
        """
        The type of call associated with this service. Tags: xml.sequenceOffset=25
        """
        return self.callType

    def setCallType(self, value: Optional[BswCallType]) -> "BswModuleEntry":
        """
        The type of call associated with this service. Tags: xml.sequenceOffset=25
        A None value is a no-op and does not overwrite an existing callType.
        """
        if value is not None:
            self.callType = value
        return self

    def getExecutionContext(self) -> Optional[BswExecutionContext]:
        """
        Specifies the execution context which is required (in case of entries into this module) or guaranteed (in case of entries called from this module) for this service. Tags: xml.sequenceOffset=30
        """
        return self.executionContext

    def setExecutionContext(self, value: Optional[BswExecutionContext]) -> "BswModuleEntry":
        """
        Specifies the execution context which is required (in case of entries into this module) or guaranteed (in case of entries called from this module) for this service. Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing executionContext.
        """
        if value is not None:
            self.executionContext = value
        return self

    def getFunctionPrototypeEmitter(self) -> Optional[NameToken]:
        """
        This attribute is used to control the generation of function prototypes. If set to "RTE", the RTE generates the function prototypes in the Module Interlink Header File.
        """
        return self.functionPrototypeEmitter

    def setFunctionPrototypeEmitter(self, value: Optional[NameToken]) -> "BswModuleEntry":
        """
        This attribute is used to control the generation of function prototypes. If set to "RTE", the RTE generates the function prototypes in the Module Interlink Header File.
        A None value is a no-op and does not overwrite an existing functionPrototypeEmitter.
        """
        if value is not None:
            self.functionPrototypeEmitter = value
        return self

    def getIsReentrant(self) -> Optional[Boolean]:
        """
        Reentrancy from the viewpoint of function callers: • true: Enables the service to be invoked again, before the service has finished. • false: It is prohibited to invoke the service again before is has finished. Tags: xml.sequenceOffset=15
        """
        return self.isReentrant

    def setIsReentrant(self, value: Optional[Boolean]) -> "BswModuleEntry":
        """
        Reentrancy from the viewpoint of function callers: • true: Enables the service to be invoked again, before the service has finished. • false: It is prohibited to invoke the service again before is has finished. Tags: xml.sequenceOffset=15
        A None value is a no-op and does not overwrite an existing isReentrant.
        """
        if value is not None:
            self.isReentrant = value
        return self

    def getIsSynchronous(self) -> Optional[Boolean]:
        """
        Synchronicity from the viewpoint of function callers: • true: This calls a synchronous service, i.e. the service is completed when the call returns. • false: The service (on semantical level) may not be complete when the call returns. Tags: xml.sequenceOffset=20
        """
        return self.isSynchronous

    def setIsSynchronous(self, value: Optional[Boolean]) -> "BswModuleEntry":
        """
        Synchronicity from the viewpoint of function callers: • true: This calls a synchronous service, i.e. the service is completed when the call returns. • false: The service (on semantical level) may not be complete when the call returns. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing isSynchronous.
        """
        if value is not None:
            self.isSynchronous = value
        return self

    def getReturnType(self) -> Optional[SwServiceArg]:
        """
        The return type belonging to this bswModuleEntry. Tags: xml.sequenceOffset=40
        """
        return self.returnType

    def createReturnType(self, short_name: str) -> SwServiceArg:
        """
        The return type belonging to this bswModuleEntry. Tags: xml.sequenceOffset=40

        Args:
            short_name: The short name for the new return type

        Returns:
            The created SwServiceArg instance
        """
        if not self.IsReferrableElementExists(short_name, SwServiceArg):
            arg = SwServiceArg(self, short_name)
            self.addReferrableElement(arg)
            self.returnType = arg
        return cast(SwServiceArg, self.getReferrableElement(short_name, SwServiceArg))

    def getRole(self) -> Optional[Identifier]:
        """
        Specifies the role of the entry in the given context. It shall be equal to the standardized name of the service call, especially in cases where no ServiceIdentifier is specified, e.g. for callbacks. Note that the ShortName is not always sufficient because it maybe vendor specific (e.g. for callbacks which can have more than one instance). Tags: xml.sequenceOffset=10
        """
        return self.role

    def setRole(self, value: Optional[Identifier]) -> "BswModuleEntry":
        """
        Specifies the role of the entry in the given context. It shall be equal to the standardized name of the service call, especially in cases where no ServiceIdentifier is specified, e.g. for callbacks. Note that the ShortName is not always sufficient because it maybe vendor specific (e.g. for callbacks which can have more than one instance). Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing role.
        """
        if value is not None:
            self.role = value
        return self

    def getServiceId(self) -> Optional[PositiveInteger]:
        """
        Refers to the service identifier of the Standardized Interfaces of AUTOSAR basic software. For non-standardized interfaces, it can optionally be used for proprietary identification. Tags: xml.sequenceOffset=5
        """
        return self.serviceId

    def setServiceId(self, value: Optional[PositiveInteger]) -> "BswModuleEntry":
        """
        Refers to the service identifier of the Standardized Interfaces of AUTOSAR basic software. For non-standardized interfaces, it can optionally be used for proprietary identification. Tags: xml.sequenceOffset=5
        A None value is a no-op and does not overwrite an existing serviceId.
        """
        if value is not None:
            self.serviceId = value
        return self

    def getSwServiceImplPolicy(self) -> Optional[SwServiceImplPolicyEnum]:
        """
        Denotes the implementation policy as a standard function call, inline function or macro. This has to be specified on interface level because it determines the signature of the call. Tags: xml.sequenceOffset=35
        """
        return self.swServiceImplPolicy

    def setSwServiceImplPolicy(self, value: Optional[SwServiceImplPolicyEnum]) -> "BswModuleEntry":
        """
        Denotes the implementation policy as a standard function call, inline function or macro. This has to be specified on interface level because it determines the signature of the call. Tags: xml.sequenceOffset=35
        A None value is a no-op and does not overwrite an existing swServiceImplPolicy.
        """
        if value is not None:
            self.swServiceImplPolicy = value
        return self

    def __str__(self) -> str:
        return "BswModuleEntry(%s)" % self.shortName


class BswModuleClientServerEntry(Referrable, VariationPointCapable):
    """
    This meta-class represents a single API entry into the BSW module or cluster that has the ability to be called in client-server fashion via the BSW Scheduler. In this regard it is more special than BswModuleEntry and can be seen as a wrapper around the BswModuleEntry to which it refers (property encapsulatedEntry). Tags: atp.recommendedPackage=BswModuleEntrys
    """

    # BswModuleClientServerEntry method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.21, p.54
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEncapsulatedEntryRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEncapsulatedEntryRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsReentrant           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsReentrant           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsSynchronous         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsSynchronous         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The underlying BswModuleEntry. Tags: xml.sequenceOffset=5
        self.encapsulatedEntryRef: Optional[RefType] = None

        # Reentrancy from the viewpoint of clients invoking the service via the BSW Scheduler: • true: Enables the service to be invoked again, before the service has finished. • false: It is prohibited to invoke the service again before is has finished. Tags: xml.sequenceOffset=10
        self.isReentrant: Optional[Boolean] = None

        # Synchronicity from the viewpoint of clients invoking the service via the BSW Scheduler: • true: This calls a synchronous service, i.e. the service is completed when the call returns. • false: The service (on semantical level) may not be complete when the call returns. Tags: xml.sequenceOffset=15
        self.isSynchronous: Optional[Boolean] = None

    def getEncapsulatedEntryRef(self) -> Optional[RefType]:
        """
        The underlying BswModuleEntry.
        """
        return self.encapsulatedEntryRef

    def setEncapsulatedEntryRef(self, value: Optional[RefType]) -> "BswModuleClientServerEntry":
        """
        The underlying BswModuleEntry.
        A None value is a no-op and does not overwrite an existing encapsulatedEntryRef.
        """
        if value is not None:
            self.encapsulatedEntryRef = value
        return self

    def getIsReentrant(self) -> Optional[Boolean]:
        """
        Reentrancy from the viewpoint of clients invoking the service via the BSW Scheduler: • true: Enables the service to be invoked again, before the service has finished. • false: It is prohibited to invoke the service again before is has finished.
        """
        return self.isReentrant

    def setIsReentrant(self, value: Optional[Boolean]) -> "BswModuleClientServerEntry":
        """
        Reentrancy from the viewpoint of clients invoking the service via the BSW Scheduler: • true: Enables the service to be invoked again, before the service has finished. • false: It is prohibited to invoke the service again before is has finished.
        A None value is a no-op and does not overwrite an existing isReentrant.
        """
        if value is not None:
            self.isReentrant = value
        return self

    def getIsSynchronous(self) -> Optional[Boolean]:
        """
        Synchronicity from the viewpoint of clients invoking the service via the BSW Scheduler: • true: This calls a synchronous service, i.e. the service is completed when the call returns. • false: The service (on semantical level) may not be complete when the call returns.
        """
        return self.isSynchronous

    def setIsSynchronous(self, value: Optional[Boolean]) -> "BswModuleClientServerEntry":
        """
        Synchronicity from the viewpoint of clients invoking the service via the BSW Scheduler: • true: This calls a synchronous service, i.e. the service is completed when the call returns. • false: The service (on semantical level) may not be complete when the call returns.
        A None value is a no-op and does not overwrite an existing isSynchronous.
        """
        if value is not None:
            self.isSynchronous = value
        return self


class BswEntryRelationshipEnum(AREnum):
    """
    Define the type of relationship between two BswModuleEntrys.
    """

    # BswEntryRelationshipEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.20, p.52
    # Spec verified: R23-11
    # (no methods)

    # Describes that the BswModuleEntry referenced as "to" needs to have the same signature as the "abstract" BswModuleEntry referenced as "from". Tags: atp.EnumerationLiteralIndex=0
    DERIVED_FROM = "DERIVED-FROM"

    def __init__(self):
        super().__init__(
            [
                BswEntryRelationshipEnum.DERIVED_FROM,
            ]
        )


class BswEntryRelationship(ARObject):
    """
    Describes a relationship between two BswModuleEntrys and the type of relationship.
    """

    # BswEntryRelationship method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.19, p.51
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswEntryRelationshipType  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswEntryRelationshipType  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFromRef                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFromRef                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getToRef                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setToRef                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Denotes the type of the relationship.
        self.bswEntryRelationshipType: Optional[BswEntryRelationshipEnum] = None

        # Type of relationship that refers to the abstract BswModuleEntry. Please notice that in this case the bswEntryRelationshipType shall be set to drivedFrom.
        self.fromRef: Optional[RefType] = None

        # Type of relationship that refers to the concrete BswModuleEntry
        self.toRef: Optional[RefType] = None

    def getBswEntryRelationshipType(self) -> Optional[BswEntryRelationshipEnum]:
        """
        Denotes the type of the relationship.
        """
        return self.bswEntryRelationshipType

    def setBswEntryRelationshipType(self, value: Optional[BswEntryRelationshipEnum]) -> "BswEntryRelationship":
        """
        Denotes the type of the relationship.
        A None value is a no-op and does not overwrite an existing bswEntryRelationshipType.
        """
        if value is not None:
            self.bswEntryRelationshipType = value
        return self

    def getFromRef(self) -> Optional[RefType]:
        """
        Type of relationship that refers to the abstract BswModuleEntry. Please notice that in this case the bswEntryRelationshipType shall be set to drivedFrom.
        """
        return self.fromRef

    def setFromRef(self, value: Optional[RefType]) -> "BswEntryRelationship":
        """
        Type of relationship that refers to the abstract BswModuleEntry. Please notice that in this case the bswEntryRelationshipType shall be set to drivedFrom.
        A None value is a no-op and does not overwrite an existing fromRef.
        """
        if value is not None:
            self.fromRef = value
        return self

    def getToRef(self) -> Optional[RefType]:
        """
        Type of relationship that refers to the concrete BswModuleEntry
        """
        return self.toRef

    def setToRef(self, value: Optional[RefType]) -> "BswEntryRelationship":
        """
        Type of relationship that refers to the concrete BswModuleEntry
        A None value is a no-op and does not overwrite an existing toRef.
        """
        if value is not None:
            self.toRef = value
        return self


class BswEntryRelationshipSet(ARElement):
    """
    Describes a set of relationships between two BswModuleEntrys. Tags: atp.recommendedPackage=BswEntryRelationshipSets
    """

    # BswEntryRelationshipSet method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.18, p.51
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswEntryRelationships     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addBswEntryRelationship      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Relationship between two BswModuleEntrys.
        self.bswEntryRelationships: List[BswEntryRelationship] = []

    def getBswEntryRelationships(self) -> List[BswEntryRelationship]:
        """
        Relationship between two BswModuleEntrys.
        """
        return self.bswEntryRelationships

    def addBswEntryRelationship(self, value: BswEntryRelationship) -> "BswEntryRelationshipSet":
        """
        Relationship between two BswModuleEntrys.
        A None value is a no-op and does not modify the existing bswEntryRelationships.
        """
        if value is not None:
            self.bswEntryRelationships.append(value)
        return self
