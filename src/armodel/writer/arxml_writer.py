import xml.etree.cElementTree as ET
from typing import Any, List, Optional, Union, cast

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR, FileInfoComment
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SoftwareDistribution import SoftwareClusterDoipDiagnosticAddress
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import SignalBasedMethodToISignalTriggeringMapping
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.CryptoDeployment import (
    CryptoKeySlot,
    CryptoKeySlotAllowedModification,
    CryptoKeySlotContentAllowedUsage,
)
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import (
    DataLinkLayerRule,
    DoIpRule,
    FirewallRule,
    FirewallRuleProps,
    IcmpRule,
    Ipv4Rule,
    Ipv6Rule,
    PayloadBytePatternRule,
    PayloadBytePatternRulePart,
    SomeipProtocolRule,
    SomeipSdRule,
    StateDependentFirewall,
    TcpRule,
    TransportLayerRule,
    UdpRule,
)
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.AdaptiveModuleImplementation import (
    PlatformModuleEthernetEndpointConfiguration,
)
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.IntrusionDetectionSystem import (
    IdsPlatformInstantiation,
    IdsmModuleInstantiation,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.LifeCycles import LifeCycleState
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import (
    PortInterfaceBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import (
    PortPrototypeBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintMapping import (
    BlueprintMapping,
    BlueprintMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswApiOptions,
    BswAsynchronousServerCallPoint,
    BswAsynchronousServerCallResultPoint,
    BswAsynchronousServerCallReturnsEvent,
    BswBackgroundEvent,
    BswCalledEntity,
    BswClientPolicy,
    BswDataReceivedEvent,
    BswDataReceptionPolicy,
    BswDataSendPolicy,
    BswDirectCallPoint,
    BswDistinguishedPartition,
    BswOsTaskExecutionEvent,
    BswSchedulerNamePrefix,
    BswEvent,
    BswExclusiveAreaPolicy,
    BswExternalTriggerOccurredEvent,
    BswInternalBehavior,
    BswInternalTriggeringPoint,
    BswInternalTriggeringPointPolicy,
    BswInternalTriggerOccurredEvent,
    BswInterruptEntity,
    BswInterruptEvent,
    BswModeManagerErrorEvent,
    BswModeReceiverPolicy,
    BswModeSenderPolicy,
    BswModeSwitchAckRequest,
    BswModeSwitchedAckEvent,
    BswModeSwitchEvent,
    BswModuleCallPoint,
    BswModuleEntity,
    BswOperationInvokedEvent,
    BswParameterPolicy,
    BswPerInstanceMemoryPolicy,
    BswQueuedDataReceptionPolicy,
    BswReleasedTriggerPolicy,
    BswSchedulableEntity,
    BswScheduleEvent,
    BswServiceDependency,
    BswSynchronousServerCallPoint,
    BswTimingEvent,
    BswTriggerDirectImplementation,
    BswVariableAccess,
    RoleBasedBswModuleEntryAssignment,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticMapping.ServiceMapping import BswServiceDependencyIdent
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswDebugInfo, BswImplementation
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswInterfaces import BswEntryRelationship, BswEntryRelationshipSet, BswModuleClientServerEntry, BswModuleDependency, BswModuleEntry
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview import BswModuleDescription
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import ModeInBswModuleDescriptionInstanceRef
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import DataPrototypeInSystemInstanceRef, PModeInSystemInstanceRef, SwcServiceDependencyInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.CommonStructure import (
    ApplicationRuleBasedValueSpecification,
    ApplicationValueSpecification,
    ArrayValueSpecification,
    CompositeRuleBasedValueSpecification,
    ConstantReference,
    ConstantSpecification,
    NumericalValueSpecification,
    RecordValueSpecification,
    ReferenceValueSpecification,
    RuleArguments,
    RuleBasedAxisCont,
    RuleBasedValueCont,
    RuleBasedValueSpecification,
    TextValueSpecification,
    ValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import (
    ConstantSpecificationMapping,
    ConstantSpecificationMappingSet,
    NotAvailableValueSpecification,
    NumericalOrText,
    NumericalRuleBasedValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Filter import DataFilter
from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import AliasNameAssignment, AliasNameSet, FlatInstanceDescriptor, FlatMap, RtePluginProps
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Implementation import Code, Compiler, DependencyOnArtifact, Implementation, ImplementationProps, Linker
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import AbstractImplementationDataTypeElement, ImplementationDataType, ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import AbstractEvent, ExecutableEntity, ExecutableEntityActivationReason, InternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.McGroups import McGroup, McGroupDataRefSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.MeasurementCalibrationSupport import (
    McDataAccessDetails,
    McDataInstance,
    McFunction,
    McParameterElementGroup,
    McSupportData,
    McSwEmulationMethodSupport,
    RoleBasedMcDataAssignment,
    RteEventInEcuInstanceRef,
    VariableAccessInEcuInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.MeasurementCalibrationSupport.RptSupport import (
    McFunctionDataRefSet,
    RptComponent,
    RptExecutableEntity,
    RptExecutableEntityEvent,
    RptServicePoint,
    RptSupportData,
    RptSwPrototypingAccess,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeDeclaration, ModeDeclarationGroup, ModeDeclarationGroupPrototype, ModeErrorBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption import ResourceConsumption
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.ExecutionTime import AnalyzedExecutionTime, MeasuredExecutionTime, RoughEstimateOfExecutionTime, SimulatedExecutionTime
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.HeapUsage import MeasuredHeapUsage, RoughEstimateHeapUsage, WorstCaseHeapUsage
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.MemorySectionUsage import MemorySection, SectionNamePrefix
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.StackUsage import MeasuredStackUsage, RoughEstimateStackUsage, StackUsage, WorstCaseStackUsage
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    BswMgrNeeds,
    ComMgrUserNeeds,
    CryptoKeyManagementNeeds,
    CryptoServiceJobNeeds,
    CryptoServiceNeeds,
    DevelopmentError,
    DiagnosticControlNeeds,
    DiagEventDebounceCounterBased,
    DiagEventDebounceMonitorInternal,
    DiagEventDebounceTimeBased,
    DiagnosticCapabilityElement,
    DiagnosticCommunicationManagerNeeds,
    DiagnosticComponentNeeds,
    DiagnosticEnableConditionNeeds,
    DiagnosticEventManagerNeeds,
    DiagnosticEventInfoNeeds,
    DiagnosticEventNeeds,
    DiagnosticIoControlNeeds,
    DiagnosticOperationCycleNeeds,
    DiagnosticRequestFileTransferNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticStorageConditionNeeds,
    DiagnosticUploadDownloadNeeds,
    DiagnosticValueNeeds,
    DiagnosticsCommunicationSecurityNeeds,
    DltUserNeeds,
    DoIpActivationLineNeeds,
    DoIpGidNeeds,
    DoIpGidSynchronizationNeeds,
    DoIpPowerModeStatusNeeds,
    DoIpRoutingActivationAuthenticationNeeds,
    DoIpRoutingActivationConfirmationNeeds,
    DtcStatusChangeNotificationNeeds,
    EcuStateMgrUserNeeds,
    ErrorTracerNeeds,
    FunctionInhibitionAvailabilityNeeds,
    FunctionInhibitionNeeds,
    FurtherActionByteNeeds,
    GlobalSupervisionNeeds,
    HardwareTestNeeds,
    IdsMgrCustomTimestampNeeds,
    IdsMgrNeeds,
    IndicatorStatusNeeds,
    J1939DcmDm19Support,
    J1939RmIncomingRequestServiceNeeds,
    J1939RmOutgoingRequestServiceNeeds,
    NvBlockNeeds,
    ObdControlServiceNeeds,
    ObdInfoServiceNeeds,
    ObdMonitorServiceNeeds,
    ObdPidServiceNeeds,
    ObdRatioDenominatorNeeds,
    ObdRatioServiceNeeds,
    PossibleErrorReaction,
    RoleBasedDataAssignment,
    RuntimeError,
    SecureOnBoardCommunicationNeeds,
    ServiceDependency,
    ServiceNeeds,
    SupervisedEntityCheckpointNeeds,
    SupervisedEntityNeeds,
    SyncTimeBaseMgrUserNeeds,
    TracedFailure,
    TransientFault,
    V2xDataManagerNeeds,
    V2xFacUserNeeds,
    V2xMUserNeeds,
    VendorSpecificServiceNeeds,
    WarningIndicatorRequestedBitNeeds,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import (
    SignalServiceTranslationElementProps,
    SignalServiceTranslationEventProps,
    SignalServiceTranslationProps,
    SignalServiceTranslationPropsSet,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import PortPrototypeBlueprint, PortPrototypeBlueprintInitValue
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintFormula import BlueprintFormula
from armodel.models.M2.AUTOSARTemplates.FeatureModelTemplate import (
    FMConditionByFeaturesAndAttributes,
    FMConditionByFeaturesAndSwSystemconsts,
    FMFormulaByFeaturesAndAttributes,
    FMFormulaByFeaturesAndSwSystemconsts,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintGenerator import BlueprintGenerator
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.Keyword import Keyword, KeywordSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SwcBswMapping import SwcBswMapping, SwcBswRunnableMapping, SwcBswSynchronizedModeGroupPrototype, SwcBswSynchronizedTrigger
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingClock import TDLETZoneClock, TimingClock, TimingClockSyncAccuracy
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import (
    TimingDescriptionEvent,
    TimingDescriptionEventChain,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDEventCom,
    TDEventCycleStart,
    TDEventFrClusterCycleStart,
    TDEventTTCanCycleStart,
    TDEventISignal,
    TDEventIPdu,
    TDEventFrame,
    TDEventFrameEthernet,
    TDHeaderIdRange,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.AgeConstraint import AgeConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import (
    EOCEventRef,
    EOCExecutableEntityRefAbstract,
    EOCExecutableEntityRef,
    EOCExecutableEntityRefGroup,
    ExecutionOrderConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionTimeConstraint import (
    ExecutionTimeConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.LatencyTimingConstraint import LatencyTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.OffsetConstraint import OffsetTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationPointConstraint import SynchronizationPointConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationTimingConstraint import SynchronizationTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint import TimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import BswCompositionTiming, BswModuleTiming, EcuTiming, SwcTiming, SystemTiming, TimingExtension, VfbTiming
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingCpSoftwareCluster import TDCpSoftwareClusterMapping, TDCpSoftwareClusterMappingSet, TDCpSoftwareClusterResourceMapping
from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import Trigger, TriggerMapping
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonService import (
    DiagnosticAuthenticationClass,
    DiagnosticClearDiagnosticInformationClass,
    DiagnosticClearResetEmissionRelatedInfoClass,
    DiagnosticComControlClass,
    DiagnosticControlDTCSettingClass,
    DiagnosticDynamicallyDefineDataIdentifierClass,
    DiagnosticEcuResetClass,
    DiagnosticIoControlClass,
    DiagnosticReadDataByIdentifierClass,
    DiagnosticReadDataByPeriodicIDClass,
    DiagnosticReadDTCInformationClass,
    DiagnosticDataTransferClass,
    DiagnosticRequestControlOfOnBoardDeviceClass,
    DiagnosticRequestCurrentPowertrainDataClass,
    DiagnosticRequestDownloadClass,
    DiagnosticRequestEmissionRelatedDTCClass,
    DiagnosticRequestEmissionRelatedDTCPermanentStatusClass,
    DiagnosticRequestFileTransferClass,
    DiagnosticRequestOnBoardMonitoringTestResultsClass,
    DiagnosticRequestPowertrainFreezeFrameDataClass,
    DiagnosticRequestUploadClass,
    DiagnosticRequestVehicleInfoClass,
    DiagnosticReadMemoryByAddressClass,
    DiagnosticTransferExitClass,
    DiagnosticReadScalingDataByIdentifierClass,
    DiagnosticResponseOnEventClass,
    DiagnosticRoutineControlClass,
    DiagnosticSecurityAccessClass,
    DiagnosticServiceInstance,
    DiagnosticSessionControlClass,
    DiagnosticWriteDataByIdentifierClass,
    DiagnosticWriteMemoryByAddressClass,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.CommonService import DiagnosticCustomServiceClass
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.SessionControl import DiagnosticSessionControl
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm import DiagnosticAccessPermission, DiagnosticAuthRole, DiagnosticAuthRoleProxy, DiagnosticSecurityLevel, DiagnosticSession
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticCommonProps import DiagnosticCommonProps
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import (
    DiagnosticEnvBswModeElement,
    DiagnosticEnvDataCondition,
    DiagnosticEnvDataElementCondition,
    DiagnosticEnvModeCondition,
    DiagnosticEnvSwcModeElement,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticContribution import DiagnosticContributionSet, DiagnosticProtocol, DiagnosticServiceTable
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import (
    DiagnosticEnvCompareCondition,
    DiagnosticEnvConditionFormula,
    DiagnosticEnvironmentalCondition,
)
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    EcucIndexableValue,
    BooleanValue,
    ConfigReferenceValue,
    Container,
    EcucAbstractReferenceValue,
    ReferenceValue,
    EcucAddInfoParamValue,
    EcucContainerValue,
    EcucInstanceReferenceValue,
    EcucModuleConfigurationValues,
    EcucNumericalParamValue,
    EcucParameterValue,
    EcucReferenceValue,
    EcucTextualParamValue,
    EcucValueCollection,
    EnumerationValue,
    FloatValue,
    FunctionNameValue,
    InstanceReferenceValue,
    IntegerValue,
    LinkerSymbolValue,
    ModuleConfiguration,
    ParameterValue,
    StringValue,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAbstractConfigurationClass,
    EcucAbstractExternalReferenceDef,
    EcucAbstractInternalReferenceDef,
    EcucAbstractReferenceDef,
    EcucAbstractStringParamDef,
    EcucAddInfoParamDef,
    EcucBooleanParamDef,
    EcucChoiceContainerDef,
    EcucChoiceReferenceDef,
    EcucCommonAttributes,
    EcucConditionFormula,
    EcucConditionSpecification,
    EcucConfigurationClassAffection,
    EcucContainerDef,
    EcucDefinitionCollection,
    EcucDefinitionElement,
    EcucDerivationSpecification,
    EcucDestinationUriDef,
    EcucDestinationUriDefRefType,
    EcucDestinationUriDefSet,
    EcucDestinationUriPolicy,
    EcucEnumerationLiteralDef,
    EcucEnumerationParamDef,
    EcucFloatParamDef,
    EcucForeignReferenceDef,
    EcucFunctionNameDef,
    EcucImplementationConfigurationClass,
    EcucLinkerSymbolDef,
    EcucInstanceReferenceDef,
    EcucIntegerParamDef,
    EcucModuleDef,
    EcucMultilineStringParamDef,
    EcucMultiplicityConfigurationClass,
    EcucParamConfContainerDef,
    EcucParameterDef,
    EcucParameterDerivationFormula,
    EcucQuery,
    EcucReferenceDef,
    EcucUriReferenceDef,
    EcucStringParamDef,
    EcucSymbolicNameReferenceDef,
    EcucValidationCondition,
    EcucValueConfigurationClass,
)
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwDescriptionEntity, HwElement, HwElementConnector, HwPin, HwPinConnector, HwPinGroup, HwPinGroupContent, HwPinGroupConnector
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeValue
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeDef, HwCategory, HwType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import Documentation, DocumentationContext
from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import (
    BuildAction,
    BuildActionEntity,
    BuildActionEnvironment,
    BuildActionManifest,
    BuildActionIoElement,
    BuildActionInvocator,
    BuildEngineeringObject,
    GenericModelReference,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import AtpMixedString
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.SpecialDataDef import (
    SdgAggregationWithVariation,
    SdgClass,
    SdgDef,
    SdgForeignReference,
    SdgForeignReferenceWithVariation,
    SdgPrimitiveAttribute,
    SdgPrimitiveAttributeWithVariation,
    SdgReference,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ModelRestrictionTypes import (
    AbstractValueRestriction,
    AbstractVariationRestriction,
    ValueRestrictionWithSeverity,
    VariationRestrictionWithSeverity,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import (
    EvaluatedVariantSet,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    ARPackage,
    DataExchangePoint,
    SecurityEventContextMapping,
    SecurityEventFilterChain,
    SecurityEventDefinition,
    SecurityEventContextMappingFunctionalCluster,
    SecurityEventContextMappingCommConnector,
    SecurityEventContextMappingBswModule,
    SecurityEventContextMappingApplication,
    IdsmInstance,
    IdsDesign,
    LogAndTraceMessageCollectionSet,
    PostBuildVariantCriterionValueSet,
    IdsmProperties,
    FMFeature,
    FMFeatureMap,
    FMFeatureModel,
    FMFeatureSelectionSet,
    ReferenceBase,
    TransformationPropsSet,
    GlobalTimeDomain,
    CpSoftwareClusterResourcePool,
    CpSoftwareClusterBinaryManifestDescriptor,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.RolesAndRights import AclObjectSet, AclOperation, AclPermission, AclRole
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import (
    DiagnosticAbstractDataIdentifier,
    DiagnosticAbstractParameter,
    DiagnosticDataElement,
    DiagnosticDataIdentifier,
    DiagnosticDynamicDataIdentifier,
    DiagnosticParameter,
    DiagnosticParameterElement,
    DiagnosticParameterIdent,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.CustomServiceInstance import DiagnosticCustomServiceInstance
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import DiagnosticMapping
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    DiagnosticAging,
    DiagnosticAuthentication,
    DiagnosticAuthenticationConfiguration,
    DiagnosticAuthTransmitCertificate,
    DiagnosticClearDiagnosticInformation,
    DiagnosticClearResetEmissionRelatedInfo,
    DiagnosticComControl,
    DiagnosticCondition,
    DiagnosticConditionGroup,
    DiagnosticControlDTCSetting,
    DiagnosticDataByIdentifier,
    DiagnosticDataIdentifierSet,
    DiagnosticDataTransfer,
    DiagnosticDeAuthentication,
    DiagnosticDynamicallyDefineDataIdentifier,
    DiagnosticEnableCondition,
    DiagnosticEnableConditionGroup,
    DiagnosticEvent,
    DiagnosticExtendedDataRecord,
    DiagnosticFreezeFrame,
    DiagnosticFunctionIdentifier,
    DiagnosticIndicator,
    DiagnosticJ1939ExpandedFreezeFrame,
    DiagnosticEcuInstanceProps,
    DiagnosticEcuReset,
    DiagnosticIOControl,
    DiagnosticInfoType,
    DiagnosticMemoryAddressableRangeAccess,
    DiagnosticMemoryDestinationPrimary,
    DiagnosticMemoryIdentifier,
    DiagnosticOperationCycle,
    DiagnosticProofOfOwnership,
    DiagnosticReadDataByIdentifier,
    DiagnosticReadDataByPeriodicID,
    DiagnosticReadDTCInformation,
    DiagnosticReadMemoryByAddress,
    DiagnosticTransferExit,
    DiagnosticReadScalingDataByIdentifier,
    DiagnosticRequestControlOfOnBoardDevice,
    DiagnosticRequestCurrentPowertrainData,
    DiagnosticRequestDownload,
    DiagnosticRequestEmissionRelatedDTC,
    DiagnosticRequestEmissionRelatedDTCPermanentStatus,
    DiagnosticRequestFileTransfer,
    DiagnosticRequestOnBoardMonitoringTestResults,
    DiagnosticRequestPowertrainFreezeFrameData,
    DiagnosticRequestUpload,
    DiagnosticRequestVehicleInfo,
    DiagnosticResponseOnEvent,
    DiagnosticRoutine,
    DiagnosticRoutineControl,
    DiagnosticSecurityAccess,
    DiagnosticTestResult,
    DiagnosticTestRoutineIdentifier,
    DiagnosticTroubleCodeGroup,
    DiagnosticTroubleCodeJ1939,
    DiagnosticWriteMemoryByAddress,
    DiagnosticParameterElementAccess,
    DiagnosticParameterIdentifier,
    DiagnosticPowertrainFreezeFrame,
    DiagnosticServiceDataMapping,
    DiagnosticServiceSwMapping,
    DiagnosticEventPortMapping,
    DiagnosticOperationCyclePortMapping,
    DiagnosticEnableConditionPortMapping,
    DiagnosticStorageConditionPortMapping,
    DiagnosticAuthTransmitCertificateMapping,
    DiagnosticSecurityEventReportingModeMapping,
    DiagnosticDemProvidedDataMapping,
    DiagnosticMasterToSlaveEventMapping,
    DiagnosticEventToSecurityEventMapping,
    DiagnosticInhibitSourceEventMapping,
    DiagnosticFimAliasEvent,
    DiagnosticFimAliasEventMapping,
    DiagnosticFimAliasEventGroup,
    DiagnosticFimAliasEventGroupMapping,
    DiagnosticEventToTroubleCodeJ1939Mapping,
    DiagnosticTroubleCodeUdsToTroubleCodeObdMapping,
    CpSwClusterToDiagEventMapping,
    CpSwClusterResourceToDiagDataElemMapping,
    CpSwClusterToDiagRoutineSubfunctionMapping,
    CpSwClusterResourceToDiagFunctionIdMapping,
    DiagnosticIumpr,
    DiagnosticIumprDenominatorGroup,
    DiagnosticIumprGroup,
    DiagnosticIumprToFunctionIdentifierMapping,
    DiagnosticJ1939SpnMapping,
    DiagnosticJ1939Node,
    DiagnosticJ1939SwMapping,
    DiagnosticMeasurementIdentifier,
    DiagnosticFimFunctionMapping,
    DiagnosticEventToDebounceAlgorithmMapping,
    DiagnosticEventToEnableConditionGroupMapping,
    DiagnosticEventToOperationCycleMapping,
    DiagnosticEventToStorageConditionGroupMapping,
    DiagnosticEventToTroubleCodeUdsMapping,
    DiagnosticStorageCondition,
    DiagnosticStorageConditionGroup,
    DiagnosticVerifyCertificateBidirectional,
    DiagnosticVerifyCertificateUnidirectional,
    DiagnosticWriteDataByIdentifier,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Fim import DiagnosticFimEventGroup
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.J1939 import DiagnosticJ1939FreezeFrame, DiagnosticJ1939Spn
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import (
    AggregationCondition,
    Baseline,
    ClassTailoring,
    DataFormatTailoring,
    InvertCondition,
    MultiplicityRestrictionWithSeverity,
    PrimitiveAttributeCondition,
    ReferenceCondition,
    SpecificationScope,
    TextualCondition,
    FMAttributeValue,
    IdsmSignatureSupportAp,
    IdsmSignatureSupportCp,
    SecurityEventContextData,
    FMFeatureDecomposition,
    AbstractGlobalTimeDomainProps,
    BinaryManifestItemNumericalValue,
    BinaryManifestItemPointerValue,
    BinaryManifestItemValue,
    CanGlobalTimeDomainProps,
    CalibrationParameterValue,
    ClientServerOperationComProps,
    CpSoftwareClusterCommunicationResourceProps,
    DataComProps,
    EthGlobalTimeDomainProps,
    EthGlobalTimeManagedCouplingPort,
    EthTSynCrcFlags,
    EthTSynSubTlvConfig,
    FrGlobalTimeDomainProps,
    RoleBasedResourceDependency,
    DiagnosticComControlSpecificChannel,
    DiagnosticComControlSubNodeChannel,
    DiagnosticControlEnableMaskBit,
    DiagnosticEventWindow,
    DiagnosticIumprGroupIdentifier,
    DiagnosticMemoryDestination,
    DiagnosticParameterSupportInfo,
    DiagnosticPeriodicRate,
    DiagnosticSupportInfoByte,
    DiagnosticTestIdentifier,
    DdsCpProvidedServiceInstance,
    DdsCpServiceInstanceEvent,
    DdsCpServiceInstanceOperation,
    DdsDeadline,
    DdsDestinationOrder,
    DdsDurability,
    DdsDurabilityService,
    DdsHistory,
    DdsLatencyBudget,
    DdsLifespan,
    DdsLiveliness,
    DdsOwnership,
    DdsOwnershipStrength,
    DdsReliability,
    DdsResourceLimits,
    DdsTopicData,
    DdsTransportPriority,
    GlobalTimeCorrectionProps,
    NetworkSegmentIdentification,
    PhysicalDimensionMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import LifeCycleStateDefinitionGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.ViewMapSet import ViewMap, ViewMapSet
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject, EngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (
    DiagnosticConnectedIndicator,
    BinaryManifestAddressableObject,
    BinaryManifestItem,
    BinaryManifestItemDefinition,
    FMAttributeDef,
    AggregationTailoring,
    ClassContentConditional,
    AbstractClassTailoring,
    ConcreteClassTailoring,
    DocumentElementScope,
    PrimitiveAttributeTailoring,
    ReferenceTailoring,
    SpecificationDocumentScope,
    SecurityEventAggregationFilter,
    SecurityEventContextProps,
    SecurityEventOneEveryNFilter,
    SecurityEventStateFilter,
    SecurityEventThresholdFilter,
    IdsmRateLimitation,
    IdsmTrafficLimitation,
    FMFeatureMapAssertion,
    FMFeatureMapCondition,
    FMFeatureMapElement,
    FMFeatureRelation,
    FMFeatureRestriction,
    FMFeatureSelection,
    BinaryManifestMetaDataField,
    BinaryManifestProvideResource,
    BinaryManifestRequireResource,
    BinaryManifestResource,
    BinaryManifestResourceDefinition,
    CpSoftwareClusterCommunicationResource,
    CpSoftwareClusterResource,
    CpSoftwareClusterServiceResource,
    CpSoftwareClusterToResourceMapping,
    DdsCpConsumedServiceInstance,
    DdsCpDomain,
    DdsCpPartition,
    DdsCpQosProfile,
    DdsCpServiceInstance,
    DdsCpTopic,
    PortElementToCommunicationResourceMapping,
    Describable,
    DiagnosticAuthTransmitCertificateEvaluation,
    DiagnosticDebounceAlgorithmProps,
    DiagnosticRequestRoutineResults,
    DiagnosticRoutineSubfunction,
    DiagnosticStartRoutine,
    DiagnosticStopRoutine,
    GlobalTimeCanMaster,
    GlobalTimeCanSlave,
    GlobalTimeEthMaster,
    GlobalTimeEthSlave,
    GlobalTimeFrMaster,
    GlobalTimeFrSlave,
    GlobalTimeGateway,
    GlobalTimeMaster,
    GlobalTimeSlave,
    Identifiable,
    MultilanguageReferrable,
    Referrable,
    ShortNameFragment,
    SingleLanguageReferrable,
    UserDefinedGlobalTimeMaster,
    UserDefinedGlobalTimeSlave,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    ARElement,
    CalibrationParameterValueSet,
    CryptoServiceKey,
    CryptoServiceQueue,
    GeneralPurposeConnection,
    PhysicalDimensionMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.TagWithOptionalValue import TagWithOptionalValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    ARLiteral,
    Boolean,
    Identifier,
    Numerical,
    Limit,
    RefType,
    Integer,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.LifeCycles import LifeCycleInfo, LifeCycleInfoSet, LifeCyclePeriod
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import (
    ConditionByFormula,
    SwSystemconstDependentFormula,
    PostBuildVariantCondition,
    PostBuildVariantCriterion,
    PostBuildVariantCriterionValue,
    PredefinedVariant,
    SwSystemconstantValueSet,
    SwSystemconstValue,
    VariationPoint,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling.AttributeValueVariationPoints import (
    AbstractEnumerationValueVariationPoint,
    AttributeValueVariationPoint,
    BooleanValueVariationPoint,
    FloatValueVariationPoint,
    IntegerValueVariationPoint,
    LimitValueVariationPoint,
    NameTokenValueVariationPoint,
    NumericalValueVariationPoint,
    PositiveIntegerValueVariationPoint,
    TimeValueValueVariationPoint,
    UnlimitedIntegerValueVariationPoint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingCondition import TimingConditionFormula
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingCondition import ModeInBswInstanceRef, ModeInSwcInstanceRef, TimingCondition
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingCondition import (
    TimingExtensionResource,
    TimingModeInstance,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import ComponentInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventOccurrenceExpression import (
    AutosarOperationArgumentInstance,
    AutosarVariableInstance,
    OperationArgumentInComponentInstanceRef,
    TDEventOccurrenceExpression,
    TDEventOccurrenceExpressionFormula,
    VariableInComponentInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventVfb import (
    TDEventModeDeclaration,
    TDEventOperation,
    TDEventTrigger,
    TDEventVariableDataPrototype,
    TDEventVfb,
    TDEventVfbPort,
    TDEventVfbReference,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSwcInternalBehavior import (
    TDEventSwc,
    TDEventSwcInternalBehavior,
    TDEventSwcInternalBehaviorReference,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBswInternalBehavior import (
    TDEventBswInternalBehavior,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBsw import (
    TDEventBsw,
    TDEventBswModule,
    TDEventBswModeDeclaration,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventComplex import (
    TDEventComplex,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSLLET import (
    TDEventSLLET,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSLLET import (
    TDEventSLLETPort,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.EventTriggeringConstraint import (
    ArbitraryEventTriggering,
    BurstPatternEventTriggering,
    ConcretePatternEventTriggering,
    ConfidenceInterval,
    EventTriggeringConstraint,
    PeriodicEventTriggering,
    SporadicEventTriggering,
)

VALUE_ACCESS_CLASS_TO_TAG = {
    LimitValueVariationPoint: "LIMIT",
    NumericalValueVariationPoint: "NUMERICAL-VALUE-VARIATION-POINT",
    BooleanValueVariationPoint: "BOOLEAN-VALUE-VARIATION-POINT",
    FloatValueVariationPoint: "FLOAT-VALUE-VARIATION-POINT",
    IntegerValueVariationPoint: "INTEGER-VALUE-VARIATION-POINT",
    PositiveIntegerValueVariationPoint: "POSITIVE-INTEGER-VALUE-VARIATION-POINT",
    TimeValueValueVariationPoint: "TIME-VALUE-VARIATION-POINT",
    UnlimitedIntegerValueVariationPoint: "UNLIMITED-INTEGER-VALUE-VARIATION-POINT",
}
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    ClientServerAnnotation,
    DelegatedPortAnnotation,
    IoHwAbstractionServerAnnotation,
    ModePortAnnotation,
    NvDataPortAnnotation,
    ParameterPortAnnotation,
    ReceiverAnnotation,
    SenderReceiverAnnotation,
    TriggerPortAnnotation,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import (
    ClientComSpec,
    CompositeNetworkRepresentation,
    ModeSwitchedAckRequest,
    ModeSwitchReceiverComSpec,
    ModeSwitchSenderComSpec,
    NonqueuedReceiverComSpec,
    NonqueuedSenderComSpec,
    NvProvideComSpec,
    NvRequireComSpec,
    ParameterProvideComSpec,
    ParameterRequireComSpec,
    PPortComSpec,
    QueuedReceiverComSpec,
    QueuedSenderComSpec,
    ReceiverComSpec,
    ReceptionComSpecProps,
    RPortComSpec,
    SenderComSpec,
    ServerComSpec,
    TransformationComSpecProps,
    TransmissionAcknowledgementRequest,
    TransmissionComSpecProps,
    UserDefinedTransformationComSpecProps,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import (
    AbstractProvidedPortPrototype,
    AbstractRequiredPortPrototype,
    ApplicationSwComponentType,
    AtomicSwComponentType,
    ComplexDeviceDriverSwComponentType,
    EcuAbstractionSwComponentType,
    NvBlockSwComponentType,
    ParameterSwComponentType,
    PortGroup,
    PortPrototype,
    PPortPrototype,
    PRPortPrototype,
    RPortPrototype,
    SensorActuatorSwComponentType,
    ServiceProxySwComponentType,
    ServiceSwComponentType,
    SwComponentType,
    SymbolProps,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (
    InnerPortGroupInCompositionInstanceRef,
    ModeGroupInAtomicSwcInstanceRef,
    PModeGroupInAtomicSwcInstanceRef,
    PTriggerInAtomicSwcTypeInstanceRef,
    RModeGroupInAtomicSWCInstanceRef,
    RModeInAtomicSwcInstanceRef,
    RTriggerInAtomicSwcInstanceRef,
    RVariableInAtomicSwcInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import (
    AssemblySwConnector,
    CompositionSwComponentType,
    DelegationSwConnector,
    InstantiationTimingEventProps,
    PassThroughSwConnector,
    SwComponentPrototype,
    SwConnector,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import (
    InstanceEventInCompositionInstanceRef,
    PPortInCompositionInstanceRef,
    RPortInCompositionInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (
    POperationInAtomicSwcInstanceRef,
    ROperationInAtomicSwcInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import (
    ApplicationArrayElement,
    ApplicationCompositeElementDataPrototype,
    ApplicationRecordElement,
    AutosarDataPrototype,
    DataPrototype,
    ParameterDataPrototype,
    VariableDataPrototype,
)
from armodel.models.M2.AUTOSARTemplates.AbstractPlatform import ApplicationDeferredDataType, ApplicationInterface
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.PortInterface import Field
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import (
    ApplicationArrayDataType,
    ApplicationCompositeDataType,
    ApplicationDataType,
    ApplicationPrimitiveDataType,
    ApplicationRecordDataType,
    AutosarDataType,
    DataTypeMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.EndToEndProtection import (
    EndToEndDescription,
    EndToEndProtection,
    EndToEndProtectionSet,
    EndToEndProtectionVariablePrototype,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.EndToEndProtection import EndToEndProtectionISignalIPdu
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ImplicitCommunicationBehavior import (
    ConsistencyNeeds,
    DataPrototypeGroup,
    RunnableEntityGroup,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ImplicitCommunicationBehavior.InstanceRef import (
    InnerDataPrototypeGroupInCompositionInstanceRef,
    InnerRunnableEntityGroupInCompositionInstanceRef,
    RunnableEntityInCompositionInstanceRef,
    VariableDataPrototypeInCompositionInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.NvBlockComponent import BulkNvDataDescriptor, ModeSwitchEventTriggeredActivity, NvBlockDataMapping, NvBlockDescriptor
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    ApplicationError,
    ArgumentDataPrototype,
    ClientServerApplicationErrorMapping,
    ClientServerInterface,
    ClientServerInterfaceMapping,
    ClientServerOperation,
    ClientServerOperationMapping,
    DataInterface,
    DataPrototypeMapping,
    ImplementationDataTypeSubElementRef,
    MetaDataItem,
    MetaDataItemSet,
    ModeDeclarationMapping,
    ModeDeclarationMappingSet,
    ModeInterfaceMapping,
    ModeSwitchInterface,
    NvDataInterface,
    ParameterInterface,
    PortInterface,
    PortInterfaceMappingSet,
    TriggerInterfaceMapping,
    SenderReceiverInterface,
    SubElementMapping,
    ApplicationCompositeDataTypeSubElementRef,
    SubElementRef,
    TextTableMapping,
    TextTableValuePair,
    TriggerInterface,
    VariableAndParameterInterfaceMapping,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface.InstanceRefs import ApplicationCompositeElementInPortInterfaceInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import (
    ModeAccessPointIdent,
    RapidPrototypingScenario,
    RptContainer,
    RptExecutableEntityProperties,
    RptHook,
    RptImplPolicy,
    RptProfile,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcImplementation import PerInstanceMemorySize, SwcImplementation
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import (
    AsynchronousServerCallPoint,
    InternalTriggeringPoint,
    RunnableEntity,
    RunnableEntityArgument,
    SwcExclusiveAreaPolicy,
    SwcInternalBehavior,
    SynchronousServerCallPoint,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import ArParameterInImplementationDataInstanceRef, AutosarVariableRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import ParameterAccess, VariableAccess
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.AccessCount import AbstractAccessPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.IncludedDataTypes import IncludedDataTypeSet
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import AutosarParameterRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements.InstanceRefsUsage import ParameterInAtomicSWCTypeInstanceRef, VariableInAtomicSWCTypeInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.InstantiationDataDefProps import InstantiationDataDefProps
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import IncludedModeDeclarationGroupSet, ModeAccessPoint, ModeSwitchPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.PortAPIOptions import (
    PortDefinedArgumentValue,
    CommunicationBufferLocking,
    SwcSupportedFeature,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import (
    AsynchronousServerCallReturnsEvent,
    BackgroundEvent,
    DataReceiveErrorEvent,
    DataReceivedEvent,
    DataSendCompletedEvent,
    DataWriteCompletedEvent,
    ExternalTriggerOccurredEvent,
    InitEvent,
    InternalTriggerOccurredEvent,
    ModeSwitchedAckEvent,
    OperationInvokedEvent,
    OsTaskExecutionEvent,
    RTEEvent,
    SwcModeManagerErrorEvent,
    SwcModeSwitchEvent,
    TimingEvent,
    TransformerHardErrorEvent,
    WaitPoint,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServerCall import ServerCallPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServiceMapping import RoleBasedDataTypeAssignment, RoleBasedPortAssignment, SwcServiceDependency
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.VariantHandling import VariationPointProxy
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.MeasurementAndCalibration.InterpolationRoutineMappingSet import (
    InterpolationRoutine,
    InterpolationRoutineMapping,
    InterpolationRoutineMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import (
    ClientIdDefinition,
    ClientIdDefinitionSet,
    ComManagementMapping,
    CpSoftwareCluster,
    J1939SharedAddressCluster,
    SwComponentPrototypeAssignment,
    SwcToEcuMapping,
    System,
    SystemMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import CpSoftwareClusterToEcuInstanceMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import CpSoftwareClusterResourceToApplicationPartitionMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import CpSoftwareClusterToApplicationPartitionMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import CpSoftwareClusterMappingSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import SystemSignalToCommunicationResourceMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import SystemSignalGroupToCommunicationResourceMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    ApplicationErrorMapping,
    ClientIdMapping,
    ClientServerArrayElementMapping,
    ClientServerArrayTypeMapping,
    ClientServerCompositeTypeMapping,
    ClientServerPrimitiveTypeMapping,
    ClientServerRecordElementMapping,
    ClientServerRecordTypeMapping,
    ClientServerToSignalGroupMapping,
    ClientServerToSignalMapping,
    DataMapping,
    EmptySignalMapping,
    IndexedArrayElement,
    SequenceCounterMapping,
    SenderRecArrayElementMapping,
    SenderRecArrayTypeMapping,
    SerializationTechnology,
    SenderRecCompositeTypeMapping,
    SenderReceiverCompositeElementToSignalMapping,
    SenderReceiverToSignalGroupMapping,
    SenderReceiverToSignalMapping,
    SenderRecRecordElementMapping,
    SenderRecRecordTypeMapping,
    TriggerToSignalMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SignalPaths import (
    CommonSignalPath,
    ForbiddenSignalPath,
    PermissibleSignalPath,
    SeparateSignalPath,
    SignalPathConstraint,
    SwcToSwcOperationArguments,
    SwcToSwcSignal,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DiagnosticConnection import DiagnosticConnection, TpConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DoIP import DoIpConfig, DoIpInterface, DoIpLogicTargetAddressProps, DoIpLogicTesterAddressProps, DoIpRoutingActivation
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.ECUResourceMapping import CommunicationControllerMapping, ECUMapping, HwPortMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.RteEventToOsTaskMapping import (
    AppOsTaskProxyToEcuTaskProxyMapping,
    OsTaskProxy,
    RteEventInCompositionSeparation,
    RteEventInCompositionToOsTaskProxyMapping,
    RteEventInSystemSeparation,
    RteEventInSystemToOsTaskProxyMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import (
    CanFrame,
    CanFrameTriggering,
    CanXlFrameTriggeringProps,
    RxIdentifierRange,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ttcan.TtcanCommunication import TtcanAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
    AbstractCanCommunicationController,
    AbstractCanCommunicationControllerAttributes,
    CanCommunicationConnector,
    CanCommunicationController,
    CanControllerConfigurationRequirements,
    CanControllerFdConfiguration,
    CanControllerFdConfigurationRequirements,
    CanControllerXlConfiguration,
    CanControllerXlConfigurationRequirements,
    TtcanCommunicationConnector,
    TtcanCommunicationController,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetCommunication import (
    SocketConnectionBundle,
    SocketConnectionIpduIdentifier,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.TcpOptionFilterSet import (
    TcpOptionFilterList,
    TcpOptionFilterSet,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.IPv6HeaderFilterList import (
    IPv6ExtHeaderFilterList,
    IPv6ExtHeaderFilterSet,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.Dds import DdsCpConfig
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import (
    SoAdRoutingGroup,
    SocketConnection,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetFrame import EthernetFrameTriggering, GenericEthernetFrame, Ieee1722TpEthernetFrame, UserDefinedEthernetFrame
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    CouplingElement,
    CouplingElementAbstractDetails,
    CouplingElementSwitchDetails,
    EthIpProps,
    EthTcpIpIcmpProps,
    EthTcpIpProps,
    CouplingPort,
    CouplingPortAsynchronousTrafficShaper,
    CouplingPortConnection,
    CouplingPortCreditBasedShaper,
    CouplingPortDetails,
    CouplingPortFifo,
    CouplingPortRatePolicy,
    CouplingPortScheduler,
    CouplingPortShaper,
    CouplingPortStructuralElement,
    CouplingPortTrafficClassAssignment,
    EthernetCluster,
    GlobalTimeCouplingPortProps,
    Dhcpv6Props,
    PlcaProps,
    EthernetCommunicationConnector,
    EthernetCommunicationController,
    EthernetPriorityRegeneration,
    EthernetWakeupSleepOnDatalineConfig,
    EthernetWakeupSleepOnDatalineConfigSet,
    DhcpServerConfiguration,
    Ipv4ArpProps,
    Ipv4AutoIpProps,
    Ipv4DhcpServerConfiguration,
    Ipv4FragmentationProps,
    Ipv4Props,
    Ipv6DhcpServerConfiguration,
    Ipv6FragmentationProps,
    Ipv6NdpProps,
    Ipv6Props,
    MacMulticastGroup,
    SdClientConfig,
    SdServerConfig,
    StreamFilterIEEE1722Tp,
    StreamFilterIpv4Address,
    StreamFilterIpv6Address,
    StreamFilterMACAddress,
    StreamFilterPortRange,
    StreamFilterRuleDataLinkLayer,
    StreamFilterRuleIpTp,
    SwitchAsynchronousTrafficShaperGroupEntry,
    SwitchFlowMeteringEntry,
    SwitchStreamFilterActionDestPortModification,
    SwitchStreamFilterEntry,
    SwitchStreamFilterRule,
    SwitchStreamGateEntry,
    SwitchStreamIdentification,
    VlanMembership,
    TcpProps,
    UdpProps,
    TcpIpIcmpv4Props,
    TcpIpIcmpv6Props,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import RequestResponseDelay
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SecureCommunication import (
    CryptoEllipticCurveProps,
    CryptoServiceCertificate,
    CryptoServicePrimitive,
    CryptoSignatureScheme,
    IPSecConfig,
    IPSecConfigProps,
    IPSecRule,
    MacSecCipherSuiteConfig,
    MacSecCryptoAlgoConfig,
    MacSecGlobalKayProps,
    MacSecKayParticipant,
    MacSecLocalKayProps,
    MacSecParticipantSet,
    MacSecProps,
    SecOcCryptoServiceMapping,
    TlsCryptoCipherSuite,
    TlsCryptoCipherSuiteProps,
    TlsCryptoServiceMapping,
    TlsPskIdentity,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import CanControllerConfiguration, CanXlProps
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    ApplicationEndpoint,
    DoIpEntity,
    InfrastructureServices,
    Ipv4Configuration,
    Ipv6Configuration,
    MacMulticastConfiguration,
    NetworkEndpoint,
    NetworkEndpointAddress,
    RemotingTechnology,
    TimeSyncClientConfiguration,
    TimeSynchronization,
    GenericTp,
    HttpTp,
    Ieee1722Tp,
    RtpTp,
    TcpTp,
    TpPort,
    TransportProtocolConfiguration,
    UdpTp,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import (
    AbstractServiceInstance,
    ConsumedEventGroup,
    ConsumedProvidedServiceInstanceGroup,
    ConsumedServiceInstance,
    EventHandler,
    InitialSdDelayConfig,
    PduActivationRoutingGroup,
    ProvidedServiceInstance,
    ServiceInstanceCollectionSet,
    SoAdConfig,
    SoConIPduIdentifier,
    StaticSocketConnection,
    SocketAddress,
    SomeipSdClientEventGroupTimingConfig,
    SomeipSdClientServiceInstanceConfig,
    SomeipSdServerEventGroupTimingConfig,
    SomeipSdServerServiceInstanceConfig,
    SocketConnectionIpduIdentifierSet,
    SomeipServiceVersion,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayCommunication import FlexrayAbsolutelyScheduledTiming, FlexrayFrame, FlexrayFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import (
    FlexrayCluster,
    FlexrayCommunicationConnector,
    FlexrayCommunicationController,
    FlexrayFifoConfiguration,
    FlexrayFifoRange,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import (
    ApplicationEntry,
    AssignFrameId,
    AssignFrameIdRange,
    AssignNad,
    ConditionalChangeNad,
    DataDumpEntry,
    FreeFormat,
    LinConfigurationEntry,
    LinErrorResponse,
    LinEventTriggeredFrame,
    LinFrameTriggering,
    LinScheduleTable,
    LinSporadicFrame,
    LinUnconditionalFrame,
    SaveConfigurationEntry,
    ScheduleTableEntry,
    UnassignFrameId,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import (
    LinCluster,
    LinCommunicationConnector,
    LinCommunicationController,
    LinConfigurableFrame,
    LinMaster,
    LinOrderedConfigurableFrame,
    LinSlave,
    LinSlaveConfig,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Multiplatform import DefaultValueElement, FrameMapping, Gateway, IPduMapping, ISignalMapping, TargetIPduRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.Dds import DdsCpISignalToDdsTopicMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    CommConnectorPort,
    ContainedIPduProps,
    ContainerIPdu,
    DcmIPdu,
    DynamicPart,
    DynamicPartAlternative,
    Frame,
    FramePort,
    FrameTriggering,
    GeneralPurposeIPdu,
    GeneralPurposePdu,
    IPdu,
    IPduPort,
    IPduTiming,
    ISignal,
    ISignalGroup,
    ISignalIPdu,
    ISignalIPduGroup,
    ISignalPort,
    ISignalToIPduMapping,
    ISignalTriggering,
    J1939DcmIPdu,
    MultiplexedIPdu,
    MultiplexedPart,
    NmPdu,
    NPdu,
    Pdu,
    PduTriggering,
    PdurIPduGroup,
    SecureCommunicationAuthenticationProps,
    SecureCommunicationFreshnessProps,
    SecureCommunicationProps,
    SecureCommunicationPropsSet,
    SecuredIPdu,
    SegmentPosition,
    SignalIPduCounter,
    SignalIPduReplication,
    StaticPart,
    SystemSignal,
    SystemSignalGroup,
    UserDefinedIPdu,
    UserDefinedPdu,
    XcpPdu,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (  # noqa: F401
    AbstractCanPhysicalChannel,
    CanPhysicalChannel,
    TtcanPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import CanClusterBusOffRecovery, J1939Cluster
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.BusMirror import (
    BusMirrorChannel,
    BusMirrorChannelMapping,
    BusMirrorChannelMappingCan,
    BusMirrorChannelMappingFlexray,
    BusMirrorChannelMappingIp,
    BusMirrorChannelMappingUserDefined,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import BusMirrorCanIdRangeMapping, BusMirrorCanIdToCanIdMapping, BusMirrorLinPidToCanIdMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import (
    AbstractCanCluster,
    CanCluster,
    ClientIdRange,
    CommunicationCluster,
    CommunicationConnector,
    CommunicationController,
    CommunicationCycle,
    CycleCounter,
    CycleRepetition,
    PhysicalChannel,
    TtcanCluster,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import LinPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import EthernetPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import FlexrayPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.CddSupport import UserDefinedCluster, UserDefinedCommunicationConnector, UserDefinedCommunicationController, UserDefinedPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import EcuInstance
from armodel.models.M2.AUTOSARTemplates.LogAndTraceExtract import DltApplication, DltArgument, DltContext, DltEcu, DltMessage, PrivacyLevel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Dlt import DltConfig, DltLogChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import EcuPartition
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import (
    CyclicTiming,
    EventControlledTiming,
    ModeDrivenTransmissionModeCondition,
    AbsoluteTolerance,
    RelativeTolerance,
    TimeRangeType,
    TransmissionModeCondition,
    TransmissionModeDeclaration,
    TransmissionModeTiming,
    TriggerIPduSendCondition,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import (
    ComponentInSystemInstanceRef,
    RteEventInCompositionInstanceRef,
    RteEventInSystemInstanceRef,
    OperationInSystemInstanceRef,
    PortGroupInSystemInstanceRef,
    VariableDataPrototypeInSystemInstanceRef,
    TriggerInSystemInstanceRef,
    ModeDeclarationGroupPrototypeInSystemInstanceRef,
    ParameterDataPrototypeInSystemInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import (
    CanNmCluster,
    CanNmEcu,
    CanNmClusterCoupling,
    CanNmNode,
    CanNmRangeConfig,
    FlexrayNmCluster,
    FlexrayNmClusterCoupling,
    FlexrayNmEcu,
    FlexrayNmNode,
    J1939NmCluster,
    J1939NmEcu,
    J1939NmNode,
    J1939NodeName,
    NmCluster,
    NmConfig,
    NmCoordinator,
    NmEcu,
    NmNode,
    UdpNmCluster,
    UdpNmClusterCoupling,
    UdpNmEcu,
    UdpNmNode,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import (
    ApplicationPartition,
    ApplicationPartitionToEcuPartitionMapping,
    ComponentClustering,
    ComponentSeparation,
    EcuResourceEstimation,
    J1939ControllerApplication,
    J1939ControllerApplicationToJ1939NmNodeMapping,
    MappingConstraint,
    SwcToApplicationPartitionMapping,
    SwcToEcuMappingConstraint,
    SwcToImplMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.PncMapping import PncMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import (
    BufferProperties,
    DataPrototypeInPortInterfaceRef,
    DataPrototypeInClientServerInterfaceInstanceRef,
    DataPrototypeInSenderReceiverInterfaceInstanceRef,
    DataPrototypeReference,
    DataPrototypeTransformationProps,
    DataTransformation,
    DataTransformationSet,
    ImplementationDataTypeElementInPortInterfaceRef,
    E2EProfileCompatibilityProps,
    EndToEndTransformationComSpecProps,
    EndToEndTransformationDescription,
    EndToEndTransformationISignalProps,
    SOMEIPTransformationDescription,
    SOMEIPTransformationISignalProps,
    SOMEIPTransformationProps,
    TlvDataIdDefinition,
    TlvDataIdDefinitionSet,
    TransformationDescription,
    TransformationISignalProps,
    TransformationProps,
    TransformationTechnology,
    UserDefinedTransformationDescription,
    UserDefinedTransformationISignalProps,
    UserDefinedTransformationProps,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import (
    CanTpAddress,
    CanTpChannel,
    CanTpConfig,
    CanTpConnection,
    CanTpEcu,
    CanTpNode,
    DoIpLogicAddress,
    DoIpTpConfig,
    DoIpTpConnection,
    EthTpConfig,
    EthTpConnection,
    FlexrayArTpChannel,
    FlexrayArTpConfig,
    FlexrayArTpConnection,
    FlexrayArTpNode,
    FlexrayTpConfig,
    FlexrayTpConnection,
    FlexrayTpConnectionControl,
    FlexrayTpEcu,
    FlexrayTpNode,
    FlexrayTpPduPool,
    IEEE1722TpConfig,
    IEEE1722TpConnection,
    IEEE1722TpAcfBus,
    IEEE1722TpAcfConnection,
    IEEE1722TpAvConnection,
    IEEE1722TpAafConnection,
    IEEE1722TpCrfConnection,
    IEEE1722TpIidcConnection,
    IEEE1722TpRvfConnection,
    J1939TpConfig,
    J1939TpConnection,
    J1939TpNode,
    J1939TpPg,
    LinTpConfig,
    LinTpConnection,
    LinTpNode,
    SomeipTpChannel,
    SomeipTpConfig,
    SomeipTpConnection,
    TpAddress,
    TpConfig,
)

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols.IEEE1722Tp.IEEE1722TpAcf import (
    IEEE1722TpAcfBusPart,
    IEEE1722TpAcfCan,
    IEEE1722TpAcfCanPart,
    IEEE1722TpAcfLin,
    IEEE1722TpAcfLinPart,
)
from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData, DocRevision, Modification
from armodel.models.M2.MSR.AsamHdo.BaseTypes import BaseTypeDirectDefinition, SwBaseType
from armodel.models.M2.MSR.AsamHdo.ComputationMethod import (
    Compu,
    CompuConst,
    CompuConstContent,
    CompuConstFormulaContent,
    CompuConstNumericContent,
    CompuConstTextContent,
    CompuMethod,
    CompuNominatorDenominator,
    CompuScale,
    CompuScaleConstantContents,
    CompuScaleRationalFormula,
    CompuScales,
)
from armodel.models.M2.MSR.AsamHdo.Constraints.GlobalConstraints import DataConstr, InternalConstrs, PhysConstrs, ScaleConstr
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sd, Sdg, SdgContents
from armodel.models.M2.MSR.AsamHdo.Units import PhysicalDimension, SingleLanguageUnitNames, Unit, UnitGroup
from armodel.models.M2.MSR.CalibrationData.CalibrationValue import SwAxisCont, SwValueCont, SwValues, ValueGroup
from armodel.models.M2.MSR.DataDictionary.AuxillaryObjects import SwAddrMethod
from armodel.models.M2.MSR.DataDictionary.Axis import SwAxisGeneric, SwAxisGrouped, SwAxisIndividual, SwAxisType, SwGenericAxisParam, SwGenericAxisParamType
from armodel.models.M2.MSR.DataDictionary.CalibrationParameter import SwCalprmAxis, SwCalprmAxisSet, SwCalprmAxisTypeProps
from armodel.models.M2.MSR.DataDictionary.DatadictionaryProxies import SwCalprmRefProxy, SwVariableRefProxy
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import (
    SwBitRepresentation,
    SwDataDefProps,
    SwDataDependency,
    SwPointerTargetProps,
    SwTextProps,
    ValueList,
)
from armodel.models.M2.MSR.DataDictionary.RecordLayout import SwRecordLayout, SwRecordLayoutGroup, SwRecordLayoutV
from armodel.models.M2.MSR.DataDictionary.ServiceProcessTask import SwServiceArg
from armodel.models.M2.MSR.DataDictionary.SystemConstant import SwSystemconst
from armodel.models.M2.MSR.Documentation.Annotation import Annotation
from armodel.models.M2.MSR.Documentation.BlockElements import Caption, Url
from armodel.models.M2.MSR.Documentation.BlockElements.GerneralParameters import (
    GeneralParameter,
    PrmChar,
    Prms,
)
from armodel.models.M2.MSR.Documentation.BlockElements.Figure import Area, Graphic, LGraphic, Map, MlFigure
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula
from armodel.models.M2.MSR.Documentation.Chapters import (
    Chapter,
    ChapterContent,
    ChapterModel,
    ChapterOrMsrQuery,
    PredefinedChapter,
    Topic1,
    TopicContent,
    TopicContentOrMsrQuery,
    TopicOrMsrQuery,
)
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryChapter, MsrQueryResultChapter, MsrQueryResultTopic1, MsrQueryTopic1
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import ARList, DefItem, DefList, IndentSample, Item, LabeledItem, LabeledList, ListEnum
from armodel.models.M2.MSR.Documentation.BlockElements.Note import Note
from armodel.models.M2.MSR.Documentation.BlockElements import Colspec, Entry, Row, Table, Tbody, Tgroup
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import DocumentViewSelectable, Paginateable
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import (
    StructuredReq,
    Traceable,
    TraceableTable,
    TraceableText,
)
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Br, EmphasisText, IndexEntry, Std, Superscript, Tt, Xdoc, Xfile, Xref, XrefTarget
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import (
    LanguageSpecific,
    LLongName,
    LOverviewParagraph,
    LPlainText,
    LVerbatim,
    MixedContentForLongName,
    MixedContentForOverviewParagraph,
    MixedContentForParagraph,
    SlParagraph,
    MixedContentForUnitNames,
    MixedContentForVerbatim,
    WhitespaceControlled,
)
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryArg, MsrQueryP1, MsrQueryP2, MsrQueryProps
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageOverviewParagraph, MultiLanguageParagraph, MultiLanguagePlainText, MultiLanguageVerbatim
from armodel.models.M2.MSR.Documentation.TextModel.SingleLanguageData import SingleLanguageLongName, SlOverviewParagraph
from armodel.writer.abstract_arxml_writer import AbstractARXMLWriter
from armodel.release import DEFAULT_RELEASE, schema_location_for_release
from armodel.validation import ARXMLValidator


class ARXMLWriter(AbstractARXMLWriter):
    def __init__(self, options=None) -> None:
        if type(self) is ARXMLWriter:
            raise TypeError("ARXMLWriter is an abstract class.")
        super().__init__(options)

    def setJ1939NodeName(self, element: ET.Element, key: str, node_name: Optional[J1939NodeName]):
        if node_name is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, node_name)
            self.setChildElementOptionalBooleanValue(child_element, "ARBITRARY-ADDRESS-CAPABLE", node_name.getArbitraryAddressCapable())
            self.setChildElementOptionalIntegerValue(child_element, "ECU-INSTANCE", node_name.getEcuInstance())
            self.setChildElementOptionalIntegerValue(child_element, "FUNCTION", node_name.getFunction())
            self.setChildElementOptionalIntegerValue(child_element, "FUNCTION-INSTANCE", node_name.getFunctionInstance())
            self.setChildElementOptionalIntegerValue(child_element, "IDENTITIY-NUMBER", node_name.getIdentitiyNumber())
            self.setChildElementOptionalIntegerValue(child_element, "INDUSTRY-GROUP", node_name.getIndustryGroup())
            self.setChildElementOptionalIntegerValue(child_element, "MANUFACTURER-CODE", node_name.getManufacturerCode())
            self.setChildElementOptionalIntegerValue(child_element, "VEHICLE-SYSTEM", node_name.getVehicleSystem())
            self.setChildElementOptionalIntegerValue(child_element, "VEHICLE-SYSTEM-INSTANCE", node_name.getVehicleSystemInstance())

    def writeSdfs(self, parent: ET.Element, contents: SdgContents):
        for sdf in contents.getSdfs():
            sdf_tag = ET.SubElement(parent, "SDF")
            self.writeARObject(sdf_tag, sdf)
            gid = sdf.getGID()
            if gid is not None:
                sdf_tag.attrib["GID"] = gid.getValue()
            value = sdf.getValue()
            if value is not None:
                sdf_tag.text = cast(str, value.getValue())

    def writeSdgSdxfRefs(self, element: ET.Element, contents: SdgContents):
        for ref in contents.getSdxfRefs():
            self.setChildElementOptionalRefType(element, "SDXF", ref)

    def writeBlueprintGenerator(self, element: ET.Element, generator: Optional[BlueprintGenerator]):
        if generator is not None:
            child_element = ET.SubElement(element, "FORMAL-BLUEPRINT-GENERATOR")
            self.writeARObject(child_element, generator)
            # XSD sequence: INTRODUCTION (offset 10) before EXPRESSION (offset 20).
            self.writeDocumentationBlock(child_element, "INTRODUCTION", generator.getIntroduction())
            expression = generator.getExpression()
            if expression is not None:
                expression_element = ET.SubElement(child_element, "EXPRESSION")
                expression_element.text = expression.getValue()

    def writeBlueprintFormula(self, element: ET.Element, formula: BlueprintFormula):
        if formula is not None:
            child_element = ET.SubElement(element, "BLUEPRINT-FORMULA")
            self.writeARObject(child_element, formula)
            text = formula.getMixedString()
            if text is not None:
                child_element.text = text
            self.setChildElementOptionalRefType(child_element, "ECUC-REF", formula.getEcucRef())
            self.setMultiLanguageVerbatim(child_element, "VERBATIM", formula.getVerbatim())
            if isinstance(formula, SwSystemconstDependentFormula):
                self.writeSwSystemconstDependentFormula(child_element, formula)

    def writeFMFormulaByFeaturesAndAttributes(self, element: ET.Element, formula: FMFormulaByFeaturesAndAttributes):
        self.setChildElementOptionalRefType(element, "ATTRIBUTE-REF", formula.getAttributeRef())
        self.setChildElementOptionalRefType(element, "FEATURE-REF", formula.getFeatureRef())

    def writeFMFormulaByFeaturesAndSwSystemconsts(self, element: ET.Element, formula: FMFormulaByFeaturesAndSwSystemconsts):
        self.setChildElementOptionalRefType(element, "FEATURE-REF", formula.getFeatureRef())

    def writeFMConditionByFeaturesAndSwSystemconsts(self, element: ET.Element, formula: FMConditionByFeaturesAndSwSystemconsts, key: str = "FM-SYSCOND"):
        if formula is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, formula)
            text = formula.getMixedString()
            if text is not None:
                child_element.text = text
            if isinstance(formula, FMFormulaByFeaturesAndSwSystemconsts):
                self.writeFMFormulaByFeaturesAndSwSystemconsts(child_element, formula)
            if isinstance(formula, SwSystemconstDependentFormula):
                self.writeSwSystemconstDependentFormula(child_element, formula)

    def writeFMConditionByFeaturesAndAttributes(self, element: ET.Element, formula: FMConditionByFeaturesAndAttributes, key: str = "FM-COND"):
        if formula is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, formula)
            text = formula.getMixedString()
            if text is not None:
                child_element.text = text
            if isinstance(formula, FMFormulaByFeaturesAndAttributes):
                self.writeFMFormulaByFeaturesAndAttributes(child_element, formula)

    def writeFMAttributeValue(self, element: ET.Element, value: FMAttributeValue):
        if value is not None:
            child_element = ET.SubElement(element, "FM-ATTRIBUTE-VALUE")
            self.writeARObject(child_element, value)
            self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", value.getDefinitionRef())
            self.setChildElementOptionalNumericalValue(child_element, "VALUE", value.getValue())

    def writeFMFeatureDecomposition(self, element: ET.Element, decomposition: FMFeatureDecomposition):
        if decomposition is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-DECOMPOSITION")
            self.writeARObject(child_element, decomposition)
            self.setChildElementOptionalCategoryString(child_element, "CATEGORY", decomposition.getCategory())
            refs = decomposition.getFeatureRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "FEATURE-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "FEATURE-REF", ref)
            self.setChildElementOptionalPositiveInteger(child_element, "MAX", decomposition.getMax())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN", decomposition.getMin())

    def writeFMAttributeDef(self, element: ET.Element, attribute_def: FMAttributeDef):
        if attribute_def is not None:
            child_element = ET.SubElement(element, "FM-ATTRIBUTE-DEF")
            self.writeIdentifiable(child_element, attribute_def)
            self.setChildElementOptionalNumericalValue(child_element, "DEFAULT-VALUE", attribute_def.getDefaultValue())
            self.setChildLimitElement(child_element, "MAX", attribute_def.getMax())
            self.setChildLimitElement(child_element, "MIN", attribute_def.getMin())

    def writeFMFeatureRestriction(self, element: ET.Element, restriction: FMFeatureRestriction):
        if restriction is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-RESTRICTION")
            self.writeIdentifiable(child_element, restriction)
            restriction_condition = restriction.getRestriction()
            if restriction_condition is not None:
                self.writeFMConditionByFeaturesAndAttributes(child_element, restriction_condition, key="RESTRICTION")

    def writeFMFeatureRelation(self, element: ET.Element, relation: FMFeatureRelation):
        if relation is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-RELATION")
            self.writeIdentifiable(child_element, relation)
            refs = relation.getFeatureRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "FEATURE-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "FEATURE-REF", ref)
            relation_restriction = relation.getRestriction()
            if relation_restriction is not None:
                self.writeFMConditionByFeaturesAndAttributes(child_element, relation_restriction, key="RESTRICTION")

    def writeFMFeatureSelection(self, element: ET.Element, selection: FMFeatureSelection):
        if selection is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-SELECTION")
            self.writeIdentifiable(child_element, selection)
            self.setChildElementOptionalRefType(child_element, "FEATURE-REF", selection.getFeatureRef())
            self.setChildElementOptionalLiteral(child_element, "STATE", selection.getState())
            self.setChildElementOptionalLiteral(child_element, "MINIMUM-SELECTED-BINDING-TIME", selection.getMinimumSelectedBindingTime())
            self.setChildElementOptionalLiteral(child_element, "MAXIMUM-SELECTED-BINDING-TIME", selection.getMaximumSelectedBindingTime())
            attribute_values = selection.getAttributeValues()
            if len(attribute_values) > 0:
                values_tag = ET.SubElement(child_element, "ATTRIBUTE-VALUES")
                for value in attribute_values:
                    self.writeFMAttributeValue(values_tag, value)

    def writeLogAndTraceMessageCollectionSet(self, element: ET.Element, collection_set: LogAndTraceMessageCollectionSet):
        if collection_set is not None:
            child_element = ET.SubElement(element, "LOG-AND-TRACE-MESSAGE-COLLECTION-SET")
            self.writeIdentifiable(child_element, collection_set)
            messages = collection_set.getDltMessages()
            if len(messages) > 0:
                messages_tag = ET.SubElement(child_element, "DLT-MESSAGES")
                for message in messages:
                    self.writeDltMessage(messages_tag, message)

    def writeSecurityEventStateFilter(self, element: ET.Element, state_filter: SecurityEventStateFilter, key: str = "SECURITY-EVENT-STATE-FILTER"):
        if state_filter is not None:
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, state_filter)
            irefs = state_filter.getBlockIfStateActiveApIrefs()
            if len(irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "BLOCK-IF-STATE-ACTIVE-AP-IREFS")
                for iref in irefs:
                    iref_element = ET.SubElement(irefs_tag, "BLOCK-IF-STATE-ACTIVE-AP-IREF")
                    self.setChildElementOptionalRefType(iref_element, "CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF", iref.getContextModeDeclarationGroupPrototypeRef())
                    self.setChildElementOptionalRefType(iref_element, "TARGET-MODE-DECLARATION-REF", iref.getTargetModeDeclarationRef())
            refs = state_filter.getBlockIfStateActiveCpRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "BLOCK-IF-STATE-ACTIVE-CP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "BLOCK-IF-STATE-ACTIVE-CP-REF", ref)

    def writeSecurityEventOneEveryNFilter(self, element: ET.Element, one_every_n_filter: SecurityEventOneEveryNFilter, key: str = "SECURITY-EVENT-ONE-EVERY-N-FILTER"):
        if one_every_n_filter is not None:
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, one_every_n_filter)
            self.setChildElementOptionalPositiveInteger(child_element, "N", one_every_n_filter.getN())

    def writeSecurityEventAggregationFilter(self, element: ET.Element, aggregation_filter: SecurityEventAggregationFilter, key: str = "SECURITY-EVENT-AGGREGATION-FILTER"):
        if aggregation_filter is not None:
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, aggregation_filter)
            self.setChildElementOptionalLiteral(child_element, "CONTEXT-DATA-SOURCE", aggregation_filter.getContextDataSource())
            self.setChildElementOptionalTimeValue(child_element, "MINIMUM-INTERVAL-LENGTH", aggregation_filter.getMinimumIntervalLength())

    def writeSecurityEventThresholdFilter(self, element: ET.Element, threshold_filter: SecurityEventThresholdFilter, key: str = "SECURITY-EVENT-THRESHOLD-FILTER"):
        if threshold_filter is not None:
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, threshold_filter)
            self.setChildElementOptionalTimeValue(child_element, "INTERVAL-LENGTH", threshold_filter.getIntervalLength())
            self.setChildElementOptionalPositiveInteger(child_element, "THRESHOLD-NUMBER", threshold_filter.getThresholdNumber())

    def writeSecurityEventContextProps(self, element: ET.Element, props: SecurityEventContextProps):
        if props is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-CONTEXT-PROPS")
            self.writeIdentifiable(child_element, props)
            context_data = props.getContextData()
            if context_data is not None:
                datas_tag = ET.SubElement(child_element, "CONTEXT-DATAS")
                self.writeSecurityEventContextData(datas_tag, context_data)
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-REPORTING-MODE", props.getDefaultReportingMode())
            self.setChildElementOptionalBooleanValue(child_element, "PERSISTENT-STORAGE", props.getPersistentStorage())
            security_event_ref = props.getSecurityEventRef()
            if security_event_ref is not None:
                events_tag = ET.SubElement(child_element, "SECURITY-EVENTS")
                conditional = ET.SubElement(events_tag, "SECURITY-EVENT-DEFINITION-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional, "SECURITY-EVENT-DEFINITION-REF", security_event_ref)
            self.setChildElementOptionalPositiveInteger(child_element, "SENSOR-INSTANCE-ID", props.getSensorInstanceId())
            self.setChildElementOptionalPositiveInteger(child_element, "SEVERITY", props.getSeverity())
            self.writeVariationPointCapable(child_element, props)

    def writeSecurityEventContextMappingContents(self, element: ET.Element, mapping: SecurityEventContextMapping):
        filter_chain_ref = mapping.getFilterChainRef()
        if filter_chain_ref is not None:
            chains_tag = ET.SubElement(element, "FILTER-CHAINS")
            conditional = ET.SubElement(chains_tag, "SECURITY-EVENT-FILTER-CHAIN-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional, "SECURITY-EVENT-FILTER-CHAIN-REF", filter_chain_ref)
        idsm_instance_ref = mapping.getIdsmInstanceRef()
        if idsm_instance_ref is not None:
            instances_tag = ET.SubElement(element, "IDSM-INSTANCES")
            conditional = ET.SubElement(instances_tag, "IDSM-INSTANCE-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional, "IDSM-INSTANCE-REF", idsm_instance_ref)
        mapped_security_events = mapping.getMappedSecurityEvents()
        if len(mapped_security_events) > 0:
            events_tag = ET.SubElement(element, "MAPPED-SECURITY-EVENTS")
            for props in mapped_security_events:
                self.writeSecurityEventContextProps(events_tag, props)

    def writeSecurityEventContextMappingBswModule(self, element: ET.Element, mapping: SecurityEventContextMappingBswModule):
        if mapping is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-CONTEXT-MAPPING-BSW-MODULE")
            self.writeIdentifiable(child_element, mapping)
            self.writeSecurityEventContextMappingContents(child_element, mapping)
            affected_bsw_module = mapping.getAffectedBswModule()
            self.setChildElementOptionalStringValue(child_element, "AFFECTED-BSW-MODULE", affected_bsw_module.getValue() if affected_bsw_module is not None else None)

    def writeSecurityEventContextMappingFunctionalCluster(self, element: ET.Element, mapping: SecurityEventContextMappingFunctionalCluster):
        if mapping is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-CONTEXT-MAPPING-FUNCTIONAL-CLUSTER")
            self.writeIdentifiable(child_element, mapping)
            self.writeSecurityEventContextMappingContents(child_element, mapping)
            affected_functional_cluster = mapping.getAffectedFunctionalCluster()
            self.setChildElementOptionalStringValue(child_element, "AFFECTED-FUNCTIONAL-CLUSTER", affected_functional_cluster.getValue() if affected_functional_cluster is not None else None)

    def writeSecurityEventContextMappingCommConnector(self, element: ET.Element, mapping: SecurityEventContextMappingCommConnector):
        if mapping is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-CONTEXT-MAPPING-COMM-CONNECTOR")
            self.writeIdentifiable(child_element, mapping)
            self.writeSecurityEventContextMappingContents(child_element, mapping)
            communication_connector_ref = mapping.getCommunicationConnectorRef()
            if communication_connector_ref is not None:
                connectors_tag = ET.SubElement(child_element, "COMM-CONNECTORS")
                conditional = ET.SubElement(connectors_tag, "COMMUNICATION-CONNECTOR-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional, "COMMUNICATION-CONNECTOR-REF", communication_connector_ref)

    def writeSecurityEventContextMappingApplication(self, element: ET.Element, mapping: SecurityEventContextMappingApplication):
        if mapping is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-CONTEXT-MAPPING-APPLICATION")
            self.writeIdentifiable(child_element, mapping)
            self.writeSecurityEventContextMappingContents(child_element, mapping)
            affected_application = mapping.getAffectedApplication()
            self.setChildElementOptionalStringValue(child_element, "AFFECTED-APPLICATION", affected_application.getValue() if affected_application is not None else None)

    def writeSecurityEventDefinition(self, element: ET.Element, definition: SecurityEventDefinition):
        if definition is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-DEFINITION")
            self.writeIdentifiable(child_element, definition)
            event_symbol_name = definition.getEventSymbolName()
            if event_symbol_name is not None:
                symbol_element = ET.SubElement(child_element, "EVENT-SYMBOL-NAME")
                self.writeSymbolProps(symbol_element, event_symbol_name)
            self.setChildElementOptionalPositiveInteger(child_element, "ID", definition.getId())

    def writeSecurityEventFilterChain(self, element: ET.Element, filter_chain: SecurityEventFilterChain):
        if filter_chain is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-FILTER-CHAIN")
            self.writeIdentifiable(child_element, filter_chain)
            aggregation = filter_chain.getAggregation()
            if aggregation is not None:
                self.writeSecurityEventAggregationFilter(child_element, aggregation, key="AGGREGATION")
            one_every_n = filter_chain.getOneEveryN()
            if one_every_n is not None:
                self.writeSecurityEventOneEveryNFilter(child_element, one_every_n, key="ONE-EVERY-N")
            state = filter_chain.getState()
            if state is not None:
                self.writeSecurityEventStateFilter(child_element, state, key="STATE")
            threshold = filter_chain.getThreshold()
            if threshold is not None:
                self.writeSecurityEventThresholdFilter(child_element, threshold, key="THRESHOLD")

    def writeIdsDesign(self, element: ET.Element, ids_design: IdsDesign):
        if ids_design is not None:
            child_element = ET.SubElement(element, "IDS-DESIGN")
            self.writeIdentifiable(child_element, ids_design)
            refs = ids_design.getElementRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "ELEMENTS")
                for ref in refs:
                    conditional = ET.SubElement(refs_tag, "IDS-COMMON-ELEMENT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(conditional, "IDS-COMMON-ELEMENT-REF", ref)

    def writeIdsmInstance(self, element: ET.Element, idsm_instance: IdsmInstance):
        if idsm_instance is not None:
            child_element = ET.SubElement(element, "IDSM-INSTANCE")
            self.writeIdentifiable(child_element, idsm_instance)
            block_states = idsm_instance.getBlockStates()
            if len(block_states) > 0:
                states_tag = ET.SubElement(child_element, "BLOCK-STATES")
                for block_state in block_states:
                    state_element = ET.SubElement(states_tag, "BLOCK-STATE")
                    self.writeIdentifiable(state_element, block_state)
            ecu_instance_ref = idsm_instance.getEcuInstanceRef()
            if ecu_instance_ref is not None:
                instances_tag = ET.SubElement(child_element, "ECU-INSTANCES")
                conditional = ET.SubElement(instances_tag, "ECU-INSTANCE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional, "ECU-INSTANCE-REF", ecu_instance_ref)
            self.setChildElementOptionalPositiveInteger(child_element, "IDSM-INSTANCE-ID", idsm_instance.getIdsmInstanceId())
            self.setChildElementOptionalRefType(child_element, "IDSM-MODULE-INSTANTIATION-REF", idsm_instance.getIdsmModuleInstantiationRef())
            rate_limitation_filter_refs = idsm_instance.getRateLimitationFilterRefs()
            if len(rate_limitation_filter_refs) > 0:
                filters_tag = ET.SubElement(child_element, "RATE-LIMITATION-FILTERS")
                for ref in rate_limitation_filter_refs:
                    conditional = ET.SubElement(filters_tag, "IDSM-RATE-LIMITATION-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(conditional, "IDSM-RATE-LIMITATION-REF", ref)
            self.writeIdsmSignatureSupportAp(child_element, idsm_instance.getSignatureSupportAp(), key="SIGNATURE-SUPPORT-AP")
            self.writeIdsmSignatureSupportCp(child_element, idsm_instance.getSignatureSupportCp(), key="SIGNATURE-SUPPORT-CP")
            timestamp_format = idsm_instance.getTimestampFormat()
            self.setChildElementOptionalStringValue(child_element, "TIMESTAMP-FORMAT", timestamp_format.getValue() if timestamp_format is not None else None)
            traffic_limitation_filter_refs = idsm_instance.getTrafficLimitationFilterRefs()
            if len(traffic_limitation_filter_refs) > 0:
                filters_tag = ET.SubElement(child_element, "TRAFFIC-LIMITATION-FILTERS")
                for ref in traffic_limitation_filter_refs:
                    conditional = ET.SubElement(filters_tag, "IDSM-TRAFFIC-LIMITATION-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(conditional, "IDSM-TRAFFIC-LIMITATION-REF", ref)

    def writeAggregationCondition(self, element: ET.Element, condition: AggregationCondition):
        if condition is not None:
            child_element = ET.SubElement(element, "AGGREGATION-CONDITION")
            self.writeARObject(child_element, condition)
            self.setChildElementOptionalRefType(child_element, "AGGREGATION-REF", condition.getAggregationRef())

    def writeInvertCondition(self, element: ET.Element, condition: InvertCondition):
        if condition is not None:
            child_element = ET.SubElement(element, "INVERT-CONDITION")
            self.writeARObject(child_element, condition)
            inner_condition = condition.getCondition()
            if inner_condition is not None:
                conditions_tag = ET.SubElement(child_element, "CONDITIONS")
                self.writeConditionByType(conditions_tag, inner_condition)

    def writePrimitiveAttributeCondition(self, element: ET.Element, condition: PrimitiveAttributeCondition):
        if condition is not None:
            child_element = ET.SubElement(element, "PRIMITIVE-ATTRIBUTE-CONDITION")
            self.writeARObject(child_element, condition)
            self.setChildElementOptionalRefType(child_element, "ATTRIBUTE-REF", condition.getAttributeRef())

    def writeReferenceCondition(self, element: ET.Element, condition: ReferenceCondition):
        if condition is not None:
            child_element = ET.SubElement(element, "REFERENCE-CONDITION")
            self.writeARObject(child_element, condition)
            self.setChildElementOptionalRefType(child_element, "REFERENCE-REF", condition.getReferenceRef())

    def writeTextualCondition(self, element: ET.Element, condition: TextualCondition):
        if condition is not None:
            child_element = ET.SubElement(element, "TEXTUAL-CONDITION")
            self.writeARObject(child_element, condition)

    def writeBaseline(self, element: ET.Element, baseline: Optional[Baseline]):
        if baseline is not None:
            child_element = ET.SubElement(element, "REFERENCED-BASELINE")
            self.writeARObject(child_element, baseline)
            revisions = baseline.getStandardRevisions()
            if len(revisions) > 0:
                revisions_tag = ET.SubElement(child_element, "STANDARD-REVISIONS")
                for revision in revisions:
                    revision_element = ET.SubElement(revisions_tag, "STANDARD-REVISION")
                    if revision is not None:
                        revision_element.text = revision.getValue()
            refs = baseline.getCustomSpecificationRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "CUSTOM-SPECIFICATION-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "CUSTOM-SPECIFICATION-REF", ref)
            refs = baseline.getCustomSdgDefRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "CUSTOM-SDG-DEF-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "CUSTOM-SDG-DEF-REF", ref)

    def writeSpecificationScope(self, element: ET.Element, specification_scope: Optional[SpecificationScope], key: str = "SPECIFICATION-SCOPE"):
        if specification_scope is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, specification_scope)
            scopes = specification_scope.getSpecificationDocumentScopes()
            if len(scopes) > 0:
                scopes_tag = ET.SubElement(child_element, "SPECIFICATION-DOCUMENT-SCOPES")
                for scope in scopes:
                    self.writeSpecificationDocumentScope(scopes_tag, scope)

    def writeSpecificationDocumentScope(self, element: ET.Element, scope: SpecificationDocumentScope):
        if scope is not None:
            child_element = ET.SubElement(element, "SPECIFICATION-DOCUMENT-SCOPE")
            self.writeIdentifiable(child_element, scope)
            self.setChildElementOptionalRefType(child_element, "CUSTOM-DOCUMENTATION-REF", scope.getCustomDocumentationRef())
            element_scopes = scope.getDocumentElementScopes()
            if len(element_scopes) > 0:
                scopes_tag = ET.SubElement(child_element, "DOCUMENT-ELEMENT-SCOPES")
                for element_scope in element_scopes:
                    self.writeDocumentElementScope(scopes_tag, element_scope)

    def writeDocumentElementScope(self, element: ET.Element, scope: DocumentElementScope):
        if scope is not None:
            child_element = ET.SubElement(element, "DOCUMENT-ELEMENT-SCOPE")
            self.writeIdentifiable(child_element, scope)
            self.setChildElementOptionalRefType(child_element, "CUSTOM-DOCUMENT-ELEMENT-REF", scope.getCustomDocumentElementRef())
            refs = scope.getTailoringRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "TAILORING-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "TAILORING-REF", ref)

    def writeClassTailoringContents(self, element: ET.Element, class_tailoring: ClassTailoring):
        self.writeMultiplicityRestrictionWithSeverity(element, class_tailoring.getMultiplicityRestriction(), key="MULTIPLICITY-RESTRICTION")
        variation_restriction = class_tailoring.getVariationRestriction()
        if variation_restriction is not None:
            self.writeVariationRestrictionWithSeverity(element, variation_restriction, key="VARIATION-RESTRICTION")
        class_contents = class_tailoring.getClassContents()
        if len(class_contents) > 0:
            contents_tag = ET.SubElement(element, "CLASS-CONTENTS")
            for content in class_contents:
                content_element = ET.SubElement(contents_tag, "CLASS-CONTENT-CONDITIONAL")
                self.writeClassContentConditional(content_element, content)

    def writeMultiplicityRestrictionWithSeverity(self, element: ET.Element, restriction: Optional[MultiplicityRestrictionWithSeverity], key: str = "MULTIPLICITY-RESTRICTION-WITH-SEVERITY"):
        if restriction is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, restriction)

    def writeVariationRestrictionWithSeverity(self, element: ET.Element, restriction: Optional[VariationRestrictionWithSeverity], key: str = "VARIATION-RESTRICTION-WITH-SEVERITY"):
        if restriction is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, restriction)
            valid_binding_times = restriction.getValidBindingTimes()
            if valid_binding_times:
                self.setChildElementOptionalLiteral(child_element, "VALID-BINDING-TIME", valid_binding_times[0])

    def writeClassContentConditional(self, element: ET.Element, content: ClassContentConditional):
        if content is not None:
            child_element = ET.SubElement(element, "CLASS-CONTENT-CONDITIONAL")
            self.writeIdentifiable(child_element, content)
            condition = content.getCondition()
            if condition is not None:
                conditions_tag = ET.SubElement(child_element, "CONDITIONS")
                self.writeConditionByType(conditions_tag, condition)
            attribute_tailorings = content.getAttributeTailorings()
            if len(attribute_tailorings) > 0:
                tailorings_tag = ET.SubElement(child_element, "ATTRIBUTE-TAILORINGS")
                for attribute_tailoring_item in attribute_tailorings:
                    if isinstance(attribute_tailoring_item, PrimitiveAttributeTailoring):
                        self.writePrimitiveAttributeTailoring(tailorings_tag, attribute_tailoring_item)
                    elif isinstance(attribute_tailoring_item, AggregationTailoring):
                        self.writeAggregationTailoring(tailorings_tag, attribute_tailoring_item)
                    elif isinstance(attribute_tailoring_item, ReferenceTailoring):
                        self.writeReferenceTailoring(tailorings_tag, attribute_tailoring_item)
            constraint_tailorings = content.getConstraintTailorings()
            if len(constraint_tailorings) > 0:
                tailorings_tag = ET.SubElement(child_element, "CONSTRAINT-TAILORINGS")
                for constraint_tailoring_item in constraint_tailorings:
                    tailoring_element = ET.SubElement(tailorings_tag, "CONSTRAINT-TAILORING")
                    self.writeIdentifiable(tailoring_element, constraint_tailoring_item)
            sdg_tailorings = content.getSdgTailorings()
            if len(sdg_tailorings) > 0:
                tailorings_tag = ET.SubElement(child_element, "SDG-TAILORINGS")
                for sdg_tailoring_item in sdg_tailorings:
                    tailoring_element = ET.SubElement(tailorings_tag, "SDG-TAILORING")
                    self.writeIdentifiable(tailoring_element, sdg_tailoring_item)

    def writePrimitiveAttributeTailoring(self, element: ET.Element, tailoring: PrimitiveAttributeTailoring):
        if tailoring is not None:
            child_element = ET.SubElement(element, "PRIMITIVE-ATTRIBUTE-TAILORING")
            self.writeIdentifiable(child_element, tailoring)
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-VALUE-HANDLING", tailoring.getDefaultValueHandling())
            sub_tailorings = tailoring.getSubAttributeTailorings()
            if len(sub_tailorings) > 0:
                subs_tag = ET.SubElement(child_element, "SUB-ATTRIBUTE-TAILORINGS")
                for sub_tailoring in sub_tailorings:
                    self.writePrimitiveAttributeTailoring(subs_tag, sub_tailoring)
            value_restriction = tailoring.getValueRestriction()
            if value_restriction is not None:
                self.writeValueRestrictionWithSeverity(child_element, value_restriction, key="VALUE-RESTRICTION")

    def writeValueRestrictionWithSeverity(self, element: ET.Element, restriction: ValueRestrictionWithSeverity, key: str = "VALUE-RESTRICTION-WITH-SEVERITY"):
        if restriction is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, restriction)

    def writeConditionByType(self, parent_element: ET.Element, condition: Any) -> None:
        if isinstance(condition, AggregationCondition):
            self.writeAggregationCondition(parent_element, condition)
        elif isinstance(condition, InvertCondition):
            self.writeInvertCondition(parent_element, condition)
        elif isinstance(condition, PrimitiveAttributeCondition):
            self.writePrimitiveAttributeCondition(parent_element, condition)
        elif isinstance(condition, ReferenceCondition):
            self.writeReferenceCondition(parent_element, condition)
        elif isinstance(condition, TextualCondition):
            self.writeTextualCondition(parent_element, condition)

    def writeClassTailoringByType(self, parent_element: ET.Element, class_tailoring: Any) -> None:
        if isinstance(class_tailoring, AbstractClassTailoring):
            child_element = ET.SubElement(parent_element, "ABSTRACT-CLASS-TAILORING")
        elif isinstance(class_tailoring, ConcreteClassTailoring):
            child_element = ET.SubElement(parent_element, "CONCRETE-CLASS-TAILORING")
        else:
            return
        self.writeIdentifiable(child_element, class_tailoring)
        self.writeClassTailoringContents(child_element, class_tailoring)

    def writeAggregationTailoring(self, element: ET.Element, tailoring: AggregationTailoring):
        if tailoring is not None:
            child_element = ET.SubElement(element, "AGGREGATION-TAILORING")
            self.writeIdentifiable(child_element, tailoring)
            type_tailorings = tailoring.getTypeTailorings()
            if len(type_tailorings) > 0:
                types_tag = ET.SubElement(child_element, "TYPE-TAILORINGS")
                for class_tailoring in type_tailorings:
                    self.writeClassTailoringByType(types_tag, class_tailoring)

    def writeReferenceTailoring(self, element: ET.Element, tailoring: ReferenceTailoring):
        if tailoring is not None:
            child_element = ET.SubElement(element, "REFERENCE-TAILORING")
            self.writeIdentifiable(child_element, tailoring)
            type_tailorings = tailoring.getTypeTailorings()
            if len(type_tailorings) > 0:
                types_tag = ET.SubElement(child_element, "TYPE-TAILORINGS")
                for class_tailoring in type_tailorings:
                    self.writeClassTailoringByType(types_tag, class_tailoring)

    def writeDataFormatTailoring(self, element: ET.Element, tailoring: Optional[DataFormatTailoring], key: str = "DATA-FORMAT-TAILORING"):
        if tailoring is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, tailoring)
            class_tailorings = tailoring.getClassTailorings()
            if len(class_tailorings) > 0:
                tailorings_tag = ET.SubElement(child_element, "CLASS-TAILORINGS")
                for class_tailoring in class_tailorings:
                    self.writeClassTailoringByType(tailorings_tag, class_tailoring)
            constraint_tailorings = tailoring.getConstraintTailorings()
            if len(constraint_tailorings) > 0:
                tailorings_tag = ET.SubElement(child_element, "CONSTRAINT-TAILORINGS")
                for constraint_tailoring in constraint_tailorings:
                    tailoring_element = ET.SubElement(tailorings_tag, "CONSTRAINT-TAILORING")
                    self.writeIdentifiable(tailoring_element, constraint_tailoring)

    def writeDataExchangePoint(self, element: ET.Element, data_exchange_point: DataExchangePoint):
        if data_exchange_point is not None:
            child_element = ET.SubElement(element, "DATA-EXCHANGE-POINT")
            self.writeIdentifiable(child_element, data_exchange_point)
            self.setChildElementOptionalLiteral(child_element, "KIND", data_exchange_point.getKind())
            self.writeBaseline(child_element, data_exchange_point.getReferencedBaseline())
            self.writeSpecificationScope(child_element, data_exchange_point.getSpecificationScope(), key="SPECIFICATION-SCOPE")
            self.writeDataFormatTailoring(child_element, data_exchange_point.getDataFormatTailoring(), key="DATA-FORMAT-TAILORING")

    def writeIdsmSignatureSupportAp(self, element: ET.Element, signature_support: Optional[IdsmSignatureSupportAp], key: str = "SIGNATURE-SUPPORT-AP"):
        if signature_support is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, signature_support)
            self.setChildElementOptionalString(child_element, "CRYPTO-PRIMITIVE", signature_support.getCryptoPrimitive())
            self.setChildElementOptionalRefType(child_element, "KEY-SLOT-REF", signature_support.getKeySlotRef())

    def writeIdsmSignatureSupportCp(self, element: ET.Element, signature_support: Optional[IdsmSignatureSupportCp], key: str = "SIGNATURE-SUPPORT-CP"):
        if signature_support is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, signature_support)
            self.setChildElementOptionalRefType(child_element, "AUTHENTICATION-REF", signature_support.getAuthenticationRef())
            self.setChildElementOptionalRefType(child_element, "CRYPTO-SERVICE-KEY-REF", signature_support.getCryptoServiceKeyRef())

    def writeSecurityEventContextData(self, element: ET.Element, context_data: SecurityEventContextData):
        if context_data is not None:
            child_element = ET.SubElement(element, "SECURITY-EVENT-CONTEXT-DATA")
            self.writeARObject(child_element, context_data)
            self.writeVariationPointCapable(child_element, context_data)

    def writeIdsmProperties(self, element: ET.Element, idsm_properties: IdsmProperties):
        if idsm_properties is not None:
            child_element = ET.SubElement(element, "IDSM-PROPERTIES")
            self.writeIdentifiable(child_element, idsm_properties)
            rate_limitations = idsm_properties.getRateLimitationFilters()
            if len(rate_limitations) > 0:
                rate_tag = ET.SubElement(child_element, "RATE-LIMITATION-FILTERS")
                for limitation in rate_limitations:
                    self.writeIdsmRateLimitation(rate_tag, limitation)
            traffic_limitations = idsm_properties.getTrafficLimitationFilters()
            if len(traffic_limitations) > 0:
                traffic_tag = ET.SubElement(child_element, "TRAFFIC-LIMITATION-FILTERS")
                for traffic_limitation in traffic_limitations:
                    self.writeIdsmTrafficLimitation(traffic_tag, traffic_limitation)

    def writeIdsmRateLimitation(self, element: ET.Element, limitation: IdsmRateLimitation):
        if limitation is not None:
            child_element = ET.SubElement(element, "IDSM-RATE-LIMITATION")
            self.writeIdentifiable(child_element, limitation)
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-EVENTS-IN-INTERVAL", limitation.getMaxEventsInInterval())
            self.setChildElementOptionalFloatValue(child_element, "TIME-INTERVAL", limitation.getTimeInterval())

    def writeIdsmTrafficLimitation(self, element: ET.Element, limitation: IdsmTrafficLimitation):
        if limitation is not None:
            child_element = ET.SubElement(element, "IDSM-TRAFFIC-LIMITATION")
            self.writeIdentifiable(child_element, limitation)
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-BYTES-IN-INTERVAL", limitation.getMaxBytesInInterval())
            self.setChildElementOptionalFloatValue(child_element, "TIME-INTERVAL", limitation.getTimeInterval())

    def writeFMFeatureMapCondition(self, element: ET.Element, condition: FMFeatureMapCondition):
        if condition is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-MAP-CONDITION")
            self.writeIdentifiable(child_element, condition)
            fm_cond = condition.getFmCond()
            if fm_cond is not None:
                self.writeFMConditionByFeaturesAndAttributes(child_element, fm_cond, key="FM-COND")

    def writeFMFeatureMapAssertion(self, element: ET.Element, assertion: FMFeatureMapAssertion):
        if assertion is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-MAP-ASSERTION")
            self.writeIdentifiable(child_element, assertion)
            fm_syscond = assertion.getFmSyscond()
            if fm_syscond is not None:
                self.writeFMConditionByFeaturesAndSwSystemconsts(child_element, fm_syscond, key="FM-SYSCOND")

    def writeFMFeatureMapElement(self, element: ET.Element, map_element: FMFeatureMapElement):
        if map_element is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-MAP-ELEMENT")
            self.writeIdentifiable(child_element, map_element)
            assertions = map_element.getAssertions()
            if len(assertions) > 0:
                assertions_tag = ET.SubElement(child_element, "ASSERTIONS")
                for assertion in assertions:
                    self.writeFMFeatureMapAssertion(assertions_tag, assertion)
            conditions = map_element.getConditions()
            if len(conditions) > 0:
                conditions_tag = ET.SubElement(child_element, "CONDITIONS")
                for condition in conditions:
                    self.writeFMFeatureMapCondition(conditions_tag, condition)
            refs = map_element.getPostBuildVariantCriterionValueSetRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF", ref)
            refs = map_element.getSwSystemconstantValueSetRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "SW-SYSTEMCONSTANT-VALUE-SET-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "SW-SYSTEMCONSTANT-VALUE-SET-REF", ref)

    def writeFMFeature(self, element: ET.Element, feature: FMFeature):
        if feature is not None:
            child_element = ET.SubElement(element, "FM-FEATURE")
            self.writeIdentifiable(child_element, feature)
            attribute_defs = feature.getAttributeDefs()
            if len(attribute_defs) > 0:
                defs_tag = ET.SubElement(child_element, "ATTRIBUTE-DEFS")
                for attribute_def in attribute_defs:
                    self.writeFMAttributeDef(defs_tag, attribute_def)
            decompositions = feature.getDecompositions()
            if len(decompositions) > 0:
                decompositions_tag = ET.SubElement(child_element, "DECOMPOSITIONS")
                for decomposition in decompositions:
                    self.writeFMFeatureDecomposition(decompositions_tag, decomposition)
            self.setChildElementOptionalLiteral(child_element, "MAXIMUM-INTENDED-BINDING-TIME", feature.getMaximumIntendedBindingTime())
            self.setChildElementOptionalLiteral(child_element, "MINIMUM-INTENDED-BINDING-TIME", feature.getMinimumIntendedBindingTime())
            relations = feature.getRelations()
            if len(relations) > 0:
                relations_tag = ET.SubElement(child_element, "RELATIONS")
                for relation in relations:
                    self.writeFMFeatureRelation(relations_tag, relation)
            restrictions = feature.getRestrictions()
            if len(restrictions) > 0:
                restrictions_tag = ET.SubElement(child_element, "RESTRICTIONS")
                for restriction in restrictions:
                    self.writeFMFeatureRestriction(restrictions_tag, restriction)

    def writeFMFeatureModel(self, element: ET.Element, feature_model: FMFeatureModel):
        if feature_model is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-MODEL")
            self.writeIdentifiable(child_element, feature_model)
            refs = feature_model.getFeatureRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "FEATURE-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "FEATURE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "ROOT-REF", feature_model.getRootRef())

    def writeFMFeatureSelectionSet(self, element: ET.Element, selection_set: FMFeatureSelectionSet):
        if selection_set is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-SELECTION-SET")
            self.writeIdentifiable(child_element, selection_set)
            refs = selection_set.getFeatureModelRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "FEATURE-MODEL-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "FEATURE-MODEL-REF", ref)
            refs = selection_set.getIncludeRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "INCLUDE-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "INCLUDE-REF", ref)
            selections = selection_set.getSelections()
            if len(selections) > 0:
                selections_tag = ET.SubElement(child_element, "SELECTIONS")
                for selection in selections:
                    self.writeFMFeatureSelection(selections_tag, selection)

    def writeFMFeatureMap(self, element: ET.Element, feature_map: FMFeatureMap):
        if feature_map is not None:
            child_element = ET.SubElement(element, "FM-FEATURE-MAP")
            self.writeIdentifiable(child_element, feature_map)
            mappings = feature_map.getMappings()
            if len(mappings) > 0:
                mappings_tag = ET.SubElement(child_element, "MAPPINGS")
                for map_element in mappings:
                    self.writeFMFeatureMapElement(mappings_tag, map_element)

    def setShortNameFragment(self, element: ET.Element, fragment: ShortNameFragment):
        if fragment is not None:
            child_element = ET.SubElement(element, "SHORT-NAME-FRAGMENT")
            self.writeARObject(child_element, fragment)
            self.setChildElementOptionalString(child_element, "ROLE", fragment.getRole())
            self.setChildElementOptionalIdentifier(child_element, "FRAGMENT", fragment.getFragment())

    def setShortNameFragments(self, element: ET.Element, fragments: List[ShortNameFragment]):
        if fragments is not None and len(fragments) > 0:
            child_element = ET.SubElement(element, "SHORT-NAME-FRAGMENTS")
            for fragment in fragments:
                self.setShortNameFragment(child_element, fragment)

    def writeSlParagraph(self, parent: ET.Element, paragraph: SlParagraph):
        element = ET.SubElement(parent, "SL-PARAGRAPH")
        self.writeSlParagraphContent(element, paragraph)

    def setFileInfoComment(self, element: ET.Element, file_info_comment: Optional[FileInfoComment]):
        if file_info_comment is not None:
            child_element = ET.SubElement(element, "FILE-INFO-COMMENT")
            self.writeARObject(child_element, file_info_comment)
            sdgs = file_info_comment.getSdgs()
            if len(sdgs) > 0:
                sdgs_tag = ET.SubElement(child_element, "SDGS")
                for sdg in sdgs:
                    self.setSdg(sdgs_tag, sdg)

    def writeTransmissionComSpecProps(self, element: ET.Element, props: Optional[TransmissionComSpecProps]):
        if props is not None:
            child_element = ET.SubElement(element, "TRANSMISSION-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalTimeValue(child_element, "DATA-UPDATE-PERIOD", props.getDataUpdatePeriod())
            self.setChildElementOptionalTimeValue(child_element, "MINIMUM-SEND-INTERVAL", props.getMinimumSendInterval())
            self.setChildElementOptionalEnumValue(child_element, "TRANSMISSION-MODE", props.getTransmissionMode())

    def writeTransformationComSpecProps(self, element: ET.Element, prop: TransformationComSpecProps):
        if prop is not None:
            self.writeDescribable(element, prop)

    def writeUserDefinedTransformationComSpecProps(self, element: ET.Element, prop: UserDefinedTransformationComSpecProps):
        if prop is not None:
            child_element = ET.SubElement(element, "USER-DEFINED-TRANSFORMATION-COM-SPEC-PROPS")
            self.writeTransformationComSpecProps(child_element, prop)

    def writeEndToEndTransformationComSpecProps(self, element: ET.Element, prop: EndToEndTransformationComSpecProps):
        if prop is not None:
            child_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-COM-SPEC-PROPS")
            self.writeTransformationComSpecProps(child_element, prop)
            self.setChildElementOptionalBooleanValue(child_element, "CLEAR-FROM-VALID-TO-INVALID", prop.getClearFromValidToInvalid())
            self.setChildElementOptionalBooleanValue(child_element, "DISABLE-END-TO-END-CHECK", prop.getDisableEndToEndCheck())
            self.setChildElementOptionalBooleanValue(child_element, "DISABLE-END-TO-END-STATE-MACHINE", prop.getDisableEndToEndStateMachine())
            self.setChildElementOptionalRefType(child_element, "E-2-E-PROFILE-COMPATIBILITY-PROPS-REF", prop.getE2eProfileCompatibilityPropsRef())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DELTA-COUNTER", prop.getMaxDeltaCounter())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INIT", prop.getMaxErrorStateInit())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INVALID", prop.getMaxErrorStateInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-VALID", prop.getMaxErrorStateValid())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NO-NEW-OR-REPEATED-DATA", prop.getMaxNoNewOrRepeatedData())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INIT", prop.getMinOkStateInit())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INVALID", prop.getMinOkStateInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-VALID", prop.getMinOkStateValid())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-COUNTER-INIT", prop.getSyncCounterInit())
            self.setChildElementOptionalPositiveInteger(child_element, "WINDOW-SIZE-INIT", prop.getWindowSizeInit())
            self.setChildElementOptionalPositiveInteger(child_element, "WINDOW-SIZE-INVALID", prop.getWindowSizeInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "WINDOW-SIZE-VALID", prop.getWindowSizeValid())

    def writeCompositeNetworkRepresentation(self, element: ET.Element, representation: CompositeNetworkRepresentation):
        if representation is not None:
            self.logger.debug("setCompositeNetworkRepresentation")
            child_element = ET.SubElement(element, "COMPOSITE-NETWORK-REPRESENTATION")
            self.writeARObject(child_element, representation)
            self.setApplicationCompositeElementInPortInterfaceInstanceRef(child_element, "LEAF-ELEMENT-IREF", representation.getLeafElementIRef())
            self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION", representation.getNetworkRepresentation())

    def writeNotAvailableValueSpecification(self, element: ET.Element, value_spec: NotAvailableValueSpecification):
        if value_spec is not None:
            value_spec_tag = ET.SubElement(element, "NOT-AVAILABLE-VALUE-SPECIFICATION")
            self.writeValueSpecification(value_spec_tag, value_spec)
            self.setChildElementOptionalPositiveInteger(value_spec_tag, "DEFAULT-PATTERN", cast(Integer, value_spec.getDefaultPattern()))

    def writeNumericalRuleBasedValueSpecification(self, element: ET.Element, value_spec: NumericalRuleBasedValueSpecification):
        if value_spec is not None:
            value_spec_tag = ET.SubElement(element, "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION")
            self.writeValueSpecification(value_spec_tag, value_spec)
            self.writeRuleBasedValueSpecification(value_spec_tag, "RULE-BASED-VALUES", value_spec.getRuleBasedValues())

    def writeTransformationComSpecPropss(self, element: ET.Element, props):
        if len(props) > 0:
            child_element = ET.SubElement(element, "TRANSFORMATION-COM-SPEC-PROPSS")
            for prop in props:
                if isinstance(prop, UserDefinedTransformationComSpecProps):
                    self.writeUserDefinedTransformationComSpecProps(child_element, prop)
                elif isinstance(prop, EndToEndTransformationComSpecProps):
                    self.writeEndToEndTransformationComSpecProps(child_element, prop)
                else:
                    self.notImplemented("Unsupported TransformationComSpecProps %s" % type(prop))

    def writePRPortPrototype(self, ports_tag: ET.Element, prototype: PRPortPrototype):
        self.logger.debug("write PRPortPrototype %s" % prototype.getShortName())
        prototype_tag = ET.SubElement(ports_tag, "PR-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.setAbstractProvidedPortPrototype(prototype_tag, prototype)
        self.setAbstractRequiredPortPrototype(prototype_tag, prototype)
        self.setChildElementOptionalRefType(prototype_tag, "PROVIDED-REQUIRED-INTERFACE-TREF", prototype.getProvidedRequiredInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def writeSwComponentTypeSwcMappingConstraints(self, element: ET.Element, parent: SwComponentType):
        refs = parent.getSwcMappingConstraintsRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "SWC-MAPPING-CONSTRAINT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "SWC-MAPPING-CONSTRAINT-REF", ref)

    def writeSwComponentTypeUnitGroups(self, element: ET.Element, parent: SwComponentType):
        refs = parent.getUnitGroupRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "UNIT-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "UNIT-GROUP-REF", ref)

    def writeSwComponentTypeConsistencyNeeds(self, element: ET.Element, parent: SwComponentType):
        consistency_needs_list = parent.getConsistencyNeeds()
        if len(consistency_needs_list) > 0:
            child_element = ET.SubElement(element, "CONSISTENCY-NEEDSS")
            for consistency_needs in consistency_needs_list:
                self.writeConsistencyNeeds(child_element, consistency_needs)

    def writePassThroughSwConnector(self, element: ET.Element, sw_connector: PassThroughSwConnector):
        connector_tag = ET.SubElement(element, "PASS-THROUGH-SW-CONNECTOR")
        self.writeSwConnector(connector_tag, sw_connector)
        self.setChildElementOptionalRefType(connector_tag, "PROVIDED-OUTER-PORT-REF", sw_connector.getProvidedOuterPortRef())
        self.setChildElementOptionalRefType(connector_tag, "REQUIRED-OUTER-PORT-REF", sw_connector.getRequiredOuterPortRef())

    def writeInstanceEventInCompositionInstanceRef(self, element: ET.Element, instance_ref: InstanceEventInCompositionInstanceRef):
        for ref in instance_ref.getContextComponentPrototypeRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-PROTOTYPE-REF", ref)
        self.setChildElementOptionalRefType(element, "TARGET-EVENT-REF", instance_ref.getTargetEventRef())

    def writeInstantiationRTEEventProps(self, element: ET.Element, props: InstantiationTimingEventProps):
        props_tag = ET.SubElement(element, "INSTANTIATION-TIMING-EVENT-PROPS")
        self.writeARObject(props_tag, props)
        refined_event = props.getRefinedEventIRef()
        if refined_event is not None:
            refined_event_tag = ET.SubElement(props_tag, "REFINED-EVENT-IREF")
            self.writeARObject(refined_event_tag, refined_event)
            self.writeInstanceEventInCompositionInstanceRef(refined_event_tag, refined_event)
        self.setChildElementOptionalLiteral(props_tag, "SHORT-LABEL", props.getShortLabel())
        self.setChildElementOptionalTimeValue(props_tag, "PERIOD", props.getPeriod())

    def writeCompositionSwComponentTypeInstantiationRTEEventProps(self, element: ET.Element, parent: CompositionSwComponentType):
        props_list = parent.getInstantiationRTEEventProps()
        if len(props_list) > 0:
            child_element = ET.SubElement(element, "INSTANTIATION-RTE-EVENT-PROPSS")
            for props in props_list:
                if isinstance(props, InstantiationTimingEventProps):
                    self.writeInstantiationRTEEventProps(child_element, props)
                else:
                    self.notImplemented("Unsupported InstantiationRTEEventProps %s" % type(props))

    def writeCompositionSwComponentTypePhysicalDimensionMapping(self, element: ET.Element, parent: CompositionSwComponentType):
        self.setChildElementOptionalRefType(element, "PHYSICAL-DIMENSION-MAPPING-REF", parent.getPhysicalDimensionMappingRef())

    def writeCompositionSwComponentTypes(self, element: ET.Element, ar_package: ARPackage):
        for sw_component in ar_package.getCompositionSwComponentTypes():
            self.writeCompositionSwComponentType(element, sw_component)

    def setMsrQueryP2(self, element: ET.Element, msr_query_p2: Optional[MsrQueryP2]):
        if msr_query_p2 is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-P-2")
            self.writeARObject(child_element, msr_query_p2)
            msrQueryProps_value = msr_query_p2.getMsrQueryProps()
            if msrQueryProps_value is not None:
                self.setMsrQueryProps(child_element, msrQueryProps_value)
            self.writeDocumentationBlock(child_element, "MSR-QUERY-RESULT-P-2", msr_query_p2.getMsrQueryResultP2())

    def setSwValueBlockSizeMults(self, element: ET.Element, mults: List[Numerical]):
        if len(mults) > 0:
            mults_element = ET.SubElement(element, "SW-VALUE-BLOCK-SIZE-MULTS")
            for mult in mults:
                value_element = ET.SubElement(mults_element, "NUMERICAL-VALUE-VARIATION-POINT")
                if mult is not None:
                    self.writeARType(value_element, mult)
                    if mult._text is not None:
                        value_element.text = mult._text

    def writeApplicationDeferredDataType(self, element: ET.Element, data_type: ApplicationDeferredDataType):
        self.logger.debug("writeApplicationDeferredDataType %s" % data_type.getShortName())
        data_type_tag = ET.SubElement(element, "APPLICATION-DEFERRED-DATA-TYPE")
        self.setApplicationDataType(data_type_tag, data_type)

    def writeApplicationDataTypes(self, parent: ET.Element, ar_package: ARPackage):
        for data_type in ar_package.getApplicationDataType():
            if isinstance(data_type, ApplicationDeferredDataType):
                self.writeApplicationDeferredDataType(parent, data_type)
            elif isinstance(data_type, ApplicationPrimitiveDataType):
                self.writeApplicationPrimitiveDataType(parent, data_type)
            elif isinstance(data_type, ApplicationRecordDataType):
                self.writeApplicationRecordDataType(parent, data_type)
            else:
                self.notImplemented("Unsupported ApplicationDataType <%s>" % type(data_type))

    def writeRuleArguments(self, element: ET.Element, arguments: RuleArguments):
        if arguments is not None:
            child_element = ET.SubElement(element, "RULE-ARGUMENTS")
            self.writeARObject(child_element, arguments)
            self.setChildElementOptionalNumericalValue(child_element, "V", arguments.getV())
            self.setChildElementOptionalNumericalValue(child_element, "VF", arguments.getVf())
            self.setChildElementOptionalVerbatimString(child_element, "VT", arguments.getVt())
            self.writeNumericalOrText(child_element, "VTF", arguments.getVtf())
            self.writeVariationPointCapable(child_element, arguments)

    def writeRuleBasedValueSpecification(self, element: ET.Element, key: str, value_spec: Optional[RuleBasedValueSpecification]):
        if value_spec is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, value_spec)
            self.setChildElementOptionalIdentifier(child_element, "RULE", value_spec.getRule())
            arguments = value_spec.getArguments()
            if len(arguments) > 0:
                arguments_tag = ET.SubElement(child_element, "ARGUMENTSS")
                for argument in arguments:
                    self.writeRuleArguments(arguments_tag, argument)
            self.setChildElementOptionalIntegerValue(child_element, "MAX-SIZE-TO-FILL", value_spec.getMaxSizeToFill())

    def writeRuleBasedAxisCont(self, element: ET.Element, cont: RuleBasedAxisCont):
        if cont is not None:
            child_element = ET.SubElement(element, "RULE-BASED-AXIS-CONT")
            self.writeARObject(child_element, cont)
            self.setChildElementOptionalEnumValue(child_element, "CATEGORY", cont.getCategory())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", cont.getUnitRef())
            self.setValueList(child_element, "SW-ARRAYSIZE", cont.getSwArraysize())
            self.setChildElementOptionalAxisIndexType(child_element, "SW-AXIS-INDEX", cont.getSwAxisIndex())
            self.writeRuleBasedValueSpecification(child_element, "RULE-BASED-VALUES", cont.getRuleBasedValues())

    def writeRuleBasedValueCont(self, element: ET.Element, cont: Optional[RuleBasedValueCont]):
        if cont is not None:
            child_element = ET.SubElement(element, "SW-VALUE-CONT")
            self.writeARObject(child_element, cont)
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", cont.getUnitRef())
            self.setValueList(child_element, "SW-ARRAYSIZE", cont.getSwArraysize())
            self.writeRuleBasedValueSpecification(child_element, "RULE-BASED-VALUES", cont.getRuleBasedValues())

    def writeApplicationRuleBasedValueSpecification(self, element: ET.Element, value_spec: ApplicationRuleBasedValueSpecification):
        if value_spec is not None:
            child_element = ET.SubElement(element, "APPLICATION-RULE-BASED-VALUE-SPECIFICATION")
            self.writeValueSpecification(child_element, value_spec)
            self.setChildElementOptionalIdentifier(child_element, "CATEGORY", value_spec.getCategory())
            axis_conts = value_spec.getSwAxisConts()
            if len(axis_conts) > 0:
                axis_conts_tag = ET.SubElement(child_element, "SW-AXIS-CONTS")
                for axis_cont in axis_conts:
                    self.writeRuleBasedAxisCont(axis_conts_tag, axis_cont)
            self.writeRuleBasedValueCont(child_element, value_spec.getSwValueCont())

    def writeCompositeRuleBasedValueSpecification(self, element: ET.Element, value_spec: CompositeRuleBasedValueSpecification):
        if value_spec is not None:
            child_element = ET.SubElement(element, "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION")
            self.writeValueSpecification(child_element, value_spec)
            self.setChildElementOptionalIdentifier(child_element, "RULE", value_spec.getRule())
            arguments = value_spec.getArguments()
            if len(arguments) > 0:
                arguments_tag = ET.SubElement(child_element, "ARGUMENTS")
                for argument in arguments:
                    if isinstance(argument, CompositeRuleBasedValueSpecification):
                        self.writeCompositeRuleBasedValueSpecification(arguments_tag, argument)
                    elif isinstance(argument, ArrayValueSpecification):
                        self.writeArrayValueSpecification(arguments_tag, argument)
                    elif isinstance(argument, RecordValueSpecification):
                        self.writeRecordValueSpecification(arguments_tag, argument)
                    elif isinstance(argument, ConstantReference):
                        self.setConstantReference(arguments_tag, argument)
                    else:
                        self.notImplemented("Unsupported argument type of <%s> of CompositeRuleBasedValueSpecification" % type(argument))
            compound_arguments = value_spec.getCompoundPrimitiveArguments()
            if len(compound_arguments) > 0:
                compound_tag = ET.SubElement(child_element, "COMPOUND-PRIMITIVE-ARGUMENTS")
                for compound_argument in compound_arguments:
                    if isinstance(compound_argument, ApplicationRuleBasedValueSpecification):
                        self.writeApplicationRuleBasedValueSpecification(compound_tag, compound_argument)
                    elif isinstance(compound_argument, CompositeRuleBasedValueSpecification):
                        self.writeCompositeRuleBasedValueSpecification(compound_tag, compound_argument)
                    elif isinstance(compound_argument, ArrayValueSpecification):
                        self.writeArrayValueSpecification(compound_tag, compound_argument)
                    elif isinstance(compound_argument, RecordValueSpecification):
                        self.writeRecordValueSpecification(compound_tag, compound_argument)
                    elif isinstance(compound_argument, ConstantReference):
                        self.setConstantReference(compound_tag, compound_argument)
                    else:
                        self.notImplemented("Unsupported compound primitive argument type of <%s> of CompositeRuleBasedValueSpecification" % type(compound_argument))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-SIZE-TO-FILL", value_spec.getMaxSizeToFill())

    def writePhysicalDimensionMapping(self, element: ET.Element, mapping: PhysicalDimensionMapping):
        self.logger.debug("writePhysicalDimensionMapping")
        child_element = ET.SubElement(element, "PHYSICAL-DIMENSION-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "FIRST-PHYSICAL-DIMENSION-REF", mapping.getFirstPhysicalDimensionRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-PHYSICAL-DIMENSION-REF", mapping.getSecondPhysicalDimensionRef())

    def writePhysicalDimensionMappingSet(self, element: ET.Element, mapping_set: PhysicalDimensionMappingSet):
        self.logger.debug("writePhysicalDimensionMappingSet %s" % mapping_set.getShortName())
        child_element = ET.SubElement(element, "PHYSICAL-DIMENSION-MAPPING-SET")
        self.writeIdentifiable(child_element, mapping_set)
        mappings = mapping_set.getPhysicalDimensionMappings()
        if len(mappings) > 0:
            mappings_element = ET.SubElement(child_element, "PHYSICAL-DIMENSION-MAPPINGS")
            for mapping in mappings:
                self.writePhysicalDimensionMapping(mappings_element, mapping)

    def setPModeInSystemInstanceRef(self, element: ET.Element, key: str, iref: PModeInSystemInstanceRef):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", iref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", iref.getContextCompositionRef())
            for ref in iref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", iref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-MODE-DECLARATION-GROUP-REF", iref.getContextModeDeclarationGroupRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-REF", iref.getTargetModeRef())

    def writeDataPrototypeInSystemInstanceRef(self, element: ET.Element, key: str, iref: DataPrototypeInSystemInstanceRef):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-ROOT-COMPOSITION-REF", iref.getContextRootCompositionRef())
            for ref in iref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", iref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
            for ref in iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def writeSwcServiceDependencyInCompositionInstanceRef(self, element: ET.Element, key: str, iref: SwcServiceDependencyInCompositionInstanceRef):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", iref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "ROOT-CONTEXT-REF", iref.getRootContextRef())
            for ref in iref.getContextSwComponentPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-SWC-SERVICE-DEPENDENCY-REF", iref.getTargetSwcServiceDependencyRef())

    def writeApplicationDataPrototypeInSystemInstanceRef(self, element: ET.Element, key: str, iref: ApplicationDataPrototypeInSystemInstanceRef):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", iref.getContextCompositionRef())
            for ref in iref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", iref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
            for ref in iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def writeAbstractEvent(self, element: ET.Element, event: AbstractEvent):
        self.writeIdentifiable(element, event)
        self.setChildElementOptionalRefType(element, "ACTIVATION-REASON-REPRESENTATION-REF", event.getActivationReasonRepresentationRef())

    def writeSwcModeManagerErrorEvent(self, element: ET.Element, event: SwcModeManagerErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "SWC-MODE-MANAGER-ERROR-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setPModeGroupInAtomicSwcInstanceRef(child_element, "MODE-GROUP-IREF", event.getModeGroupIRef())

    def writeInitEvent(self, element: ET.Element, event: InitEvent):
        if event is not None:
            child_element = ET.SubElement(element, "INIT-EVENT")
            self.writeRTEEvent(child_element, event)

    def writeTransformerHardErrorEvent(self, element: ET.Element, event: TransformerHardErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TRANSFORMER-HARD-ERROR-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setPOperationInAtomicSwcInstanceRef(child_element, "OPERATION-IREF", event.getOperationIRef())
            required_trigger_iref = event.getRequiredTriggerIRef()
            if required_trigger_iref is not None:
                iref_element = ET.SubElement(child_element, "REQUIRED-TRIGGER-IREF")
                self.writeARObject(iref_element, required_trigger_iref)
                self.setChildElementOptionalRefType(iref_element, "CONTEXT-R-PORT-REF", required_trigger_iref.getContextRPortRef())
                self.setChildElementOptionalRefType(iref_element, "TARGET-TRIGGER-REF", required_trigger_iref.getTargetTriggerRef())

    def writeOsTaskExecutionEvent(self, element: ET.Element, event: OsTaskExecutionEvent):
        if event is not None:
            child_element = ET.SubElement(element, "OS-TASK-EXECUTION-EVENT")
            self.writeRTEEvent(child_element, event)

    def writeExclusiveAreaNestingOrders(self, element: ET.Element, behavior: InternalBehavior):
        nesting_orders = behavior.getExclusiveAreaNestingOrders()
        if len(nesting_orders) > 0:
            orders_tag = ET.SubElement(element, "EXCLUSIVE-AREA-NESTING-ORDERS")
            for nesting_order in nesting_orders:
                child_element = ET.SubElement(orders_tag, "EXCLUSIVE-AREA-NESTING-ORDER")
                self.writeReferrable(child_element, nesting_order)
                refs = nesting_order.getExclusiveAreaRefs()
                if len(refs) > 0:
                    refs_tag = ET.SubElement(child_element, "EXCLUSIVE-AREA-REFS")
                    for ref in refs:
                        self.setChildElementOptionalRefType(refs_tag, "EXCLUSIVE-AREA-REF", ref)

    def writeArParameterInImplementationDataInstanceRef(self, element: ET.Element, instance_ref: ArParameterInImplementationDataInstanceRef):
        self.writeARObject(element, instance_ref)
        context_refs = instance_ref.getContextDataPrototypeRefs()
        if len(context_refs) > 0:
            wrapper_element = ET.SubElement(element, "CONTEXT-DATA-PROTOTYPE-REFS")
            for context_ref in context_refs:
                self.setChildElementOptionalRefType(wrapper_element, "CONTEXT-DATA-PROTOTYPE-REF", context_ref)
        self.setChildElementOptionalRefType(element, "PORT-PROTOTYPE-REF", instance_ref.getPortPrototypeRef())
        self.setChildElementOptionalRefType(element, "ROOT-PARAMETER-DATA-PROTOTYPE-REF", instance_ref.getRootParameterDataPrototypeRef())
        self.setChildElementOptionalRefType(element, "TARGET-DATA-PROTOTYPE-REF", instance_ref.getTargetDataPrototypeRef())

    def writeBulkNvDataDescriptor(self, element: ET.Element, descriptor: BulkNvDataDescriptor):
        child_element = ET.SubElement(element, "BULK-NV-DATA-DESCRIPTOR")
        self.writeIdentifiable(child_element, descriptor)
        block = descriptor.getBulkNvBlock()
        if block is not None:
            block_element = ET.SubElement(child_element, "BULK-NV-BLOCK")
            self.writeAutosarDataPrototype(block_element, block)
            self.setChildValueSpecification(block_element, "INIT-VALUE", block.getInitValue())
        mappings = descriptor.getNvBlockDataMappings()
        if len(mappings) > 0:
            mappings_element = ET.SubElement(child_element, "NV-BLOCK-DATA-MAPPINGS")
            for mapping in mappings:
                self.writeNvBlockDataMapping(mappings_element, mapping)

    def writeModeSwitchEventTriggeredActivity(self, element: ET.Element, activity: ModeSwitchEventTriggeredActivity):
        child_element = ET.SubElement(element, "MODE-SWITCH-EVENT-TRIGGERED-ACTIVITY")
        self.writeARObject(child_element, activity)
        self.setChildElementOptionalIdentifier(child_element, "ROLE", activity.getRole())
        self.setChildElementOptionalRefType(child_element, "SWC-MODE-SWITCH-EVENT-REF", activity.getSwcModeSwitchEventRef())
        self.writeVariationPointCapable(child_element, activity)

    def setRteEventInCompositionInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[RteEventInCompositionInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            for component_ref in ref.getContextSwComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-RTE-EVENT-REF", ref.getTargetRteEventRef())

    def setRteEventInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[RteEventInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-ROOT-COMPOSITION-REF", ref.getContextRootCompositionRef())
            for component_ref in ref.getContextSwComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-RTE-EVENT-REF", ref.getTargetRteEventRef())

    def setTriggerInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[TriggerInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", ref.getContextCompositionRef())
            for component_ref in ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", ref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-TRIGGER-REF", ref.getTargetTriggerRef())

    def setModeDeclarationGroupPrototypeInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[ModeDeclarationGroupPrototypeInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", ref.getContextCompositionRef())
            for component_ref in ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", ref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-DECLARATION-GROUP-PROTOTYPE-REF", ref.getTargetModeDeclarationGroupPrototypeRef())

    def setParameterDataPrototypeInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[ParameterDataPrototypeInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", ref.getContextCompositionRef())
            for component_ref in ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", ref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-PARAMETER-DATA-PROTOTYPE-REF", ref.getTargetParameterDataPrototypeRef())

    def writeAbstractAccessPoint(self, element: ET.Element, obj: AbstractAccessPoint):
        self.writeIdentifiable(element, obj)
        self.setChildElementOptionalEnumValue(element, "RETURN-VALUE-PROVISION", obj.getReturnValueProvision())

    def writeInnerDataPrototypeGroupInCompositionInstanceRef(self, element: ET.Element, key: str, instance_ref: InnerDataPrototypeGroupInCompositionInstanceRef):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            for ref in instance_ref.getContextSwComponentPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-GROUP-REF", instance_ref.getTargetDataPrototypeGroupRef())

    def writeInnerRunnableEntityGroupInCompositionInstanceRef(self, element: ET.Element, key: str, instance_ref: InnerRunnableEntityGroupInCompositionInstanceRef):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            for ref in instance_ref.getContextSwComponentPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-RUNNABLE-ENTITY-GROUP-REF", instance_ref.getTargetRunnableEntityGroupRef())

    def writeRunnableEntityInCompositionInstanceRef(self, element: ET.Element, key: str, instance_ref: RunnableEntityInCompositionInstanceRef):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            for ref in instance_ref.getContextSwComponentPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-RUNNABLE-ENTITY-REF", instance_ref.getTargetRunnableEntityRef())

    def writeVariableDataPrototypeInCompositionInstanceRef(self, element: ET.Element, key: str, instance_ref: VariableDataPrototypeInCompositionInstanceRef):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            for ref in instance_ref.getContextSwComponentPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-SW-COMPONENT-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-PROTOTYPE-REF", instance_ref.getContextPortPrototypeRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-VARIABLE-DATA-PROTOTYPE-REF", instance_ref.getTargetVariableDataPrototypeRef())

    def writeDataPrototypeGroupDataPrototypeGroupIRefs(self, element: ET.Element, data_group: DataPrototypeGroup):
        irefs = data_group.getDataPrototypeGroupIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "DATA-PROTOTYPE-GROUP-IREFS")
            for iref in irefs:
                self.writeInnerDataPrototypeGroupInCompositionInstanceRef(child_element, "DATA-PROTOTYPE-GROUP-IREF", iref)

    def writeDataPrototypeGroupImplicitDataAccessIRefs(self, element: ET.Element, data_group: DataPrototypeGroup):
        irefs = data_group.getImplicitDataAccessIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "IMPLICIT-DATA-ACCESS-IREFS")
            for iref in irefs:
                self.writeVariableDataPrototypeInCompositionInstanceRef(child_element, "IMPLICIT-DATA-ACCESS-IREF", iref)

    def writeDataPrototypeGroup(self, element: ET.Element, data_group: DataPrototypeGroup):
        self.logger.debug("writeDataPrototypeGroup %s" % data_group.getShortName())
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-GROUP")
        self.writeIdentifiable(child_element, data_group, write_variation_point=False)
        self.writeDataPrototypeGroupDataPrototypeGroupIRefs(child_element, data_group)
        self.writeDataPrototypeGroupImplicitDataAccessIRefs(child_element, data_group)
        self.writeVariationPointCapable(child_element, data_group)

    def writeRunnableEntityGroupRunnableEntityGroupIRefs(self, element: ET.Element, runnable_group: RunnableEntityGroup):
        irefs = runnable_group.getRunnableEntityGroupIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "RUNNABLE-ENTITY-GROUP-IREFS")
            for iref in irefs:
                self.writeInnerRunnableEntityGroupInCompositionInstanceRef(child_element, "RUNNABLE-ENTITY-GROUP-IREF", iref)

    def writeRunnableEntityGroupRunnableEntityIRefs(self, element: ET.Element, runnable_group: RunnableEntityGroup):
        irefs = runnable_group.getRunnableEntityIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "RUNNABLE-ENTITY-IREFS")
            for iref in irefs:
                self.writeRunnableEntityInCompositionInstanceRef(child_element, "RUNNABLE-ENTITY-IREF", iref)

    def writeRunnableEntityGroup(self, element: ET.Element, runnable_group: RunnableEntityGroup):
        self.logger.debug("writeRunnableEntityGroup %s" % runnable_group.getShortName())
        child_element = ET.SubElement(element, "RUNNABLE-ENTITY-GROUP")
        self.writeIdentifiable(child_element, runnable_group, write_variation_point=False)
        self.writeRunnableEntityGroupRunnableEntityGroupIRefs(child_element, runnable_group)
        self.writeRunnableEntityGroupRunnableEntityIRefs(child_element, runnable_group)
        self.writeVariationPointCapable(child_element, runnable_group)

    def writeConsistencyNeedsDpgDoesNotRequireCoherencys(self, element: ET.Element, consistency_needs: ConsistencyNeeds):
        if len(consistency_needs.getDpgDoesNotRequireCoherencys()) > 0:
            child_element = ET.SubElement(element, "DPG-DOES-NOT-REQUIRE-COHERENCYS")
            for data_group in consistency_needs.getDpgDoesNotRequireCoherencys():
                self.writeDataPrototypeGroup(child_element, data_group)

    def writeConsistencyNeedsDpgRequiresCoherencys(self, element: ET.Element, consistency_needs: ConsistencyNeeds):
        if len(consistency_needs.getDpgRequiresCoherencys()) > 0:
            child_element = ET.SubElement(element, "DPG-REQUIRES-COHERENCYS")
            for data_group in consistency_needs.getDpgRequiresCoherencys():
                self.writeDataPrototypeGroup(child_element, data_group)

    def writeConsistencyNeedsRegDoesNotRequireStabilitys(self, element: ET.Element, consistency_needs: ConsistencyNeeds):
        if len(consistency_needs.getRegDoesNotRequireStabilitys()) > 0:
            child_element = ET.SubElement(element, "REG-DOES-NOT-REQUIRE-STABILITYS")
            for runnable_group in consistency_needs.getRegDoesNotRequireStabilitys():
                self.writeRunnableEntityGroup(child_element, runnable_group)

    def writeConsistencyNeedsRegRequiresStabilitys(self, element: ET.Element, consistency_needs: ConsistencyNeeds):
        if len(consistency_needs.getRegRequiresStabilitys()) > 0:
            child_element = ET.SubElement(element, "REG-REQUIRES-STABILITYS")
            for runnable_group in consistency_needs.getRegRequiresStabilitys():
                self.writeRunnableEntityGroup(child_element, runnable_group)

    def writeConsistencyNeeds(self, element: ET.Element, consistency_needs: ConsistencyNeeds):
        self.logger.debug("writeConsistencyNeeds %s" % consistency_needs.getShortName())
        child_element = ET.SubElement(element, "CONSISTENCY-NEEDS")
        self.writeIdentifiable(child_element, consistency_needs, write_variation_point=False)
        self.setChildElementOptionalString(child_element, "SHORT-NAME-PATTERN", consistency_needs.getShortNamePattern())
        self.writeConsistencyNeedsDpgDoesNotRequireCoherencys(child_element, consistency_needs)
        self.writeConsistencyNeedsDpgRequiresCoherencys(child_element, consistency_needs)
        self.writeConsistencyNeedsRegDoesNotRequireStabilitys(child_element, consistency_needs)
        self.writeConsistencyNeedsRegRequiresStabilitys(child_element, consistency_needs)
        self.writeVariationPointCapable(child_element, consistency_needs)

    def writeModeAccessPointIdent(self, element: ET.Element, ident: Optional[ModeAccessPointIdent]):
        if ident is not None:
            ident_element = ET.SubElement(element, "IDENT")
            self.writeIdentifiable(ident_element, ident)

    def writeNameTokenValueVariationPoint(self, element: ET.Element, obj: NameTokenValueVariationPoint, tag: str = "NAME-TOKEN-VALUE-VARIATION-POINT"):
        child_element = ET.SubElement(element, tag)
        self.writeAttributeValueVariationPoint(child_element, obj)

    def writeAbstractEnumerationValueVariationPoint(self, element: ET.Element, obj: AbstractEnumerationValueVariationPoint):
        self.writeARObject(element, obj)
        base = obj.getBase()
        if base is not None:
            element.attrib["BASE"] = base.getValue()
        enum_table = obj.getEnumTable()
        if enum_table is not None:
            element.attrib["ENUM-TABLE"] = enum_table.getValue()

    def writeTDHeaderIdRange(self, element: ET.Element, header_id_range: "TDHeaderIdRange"):
        self.writeARObject(element, header_id_range)
        self.setChildElementOptionalIntegerValue(element, "MAX-HEADER-ID", header_id_range.getMaxHeaderId())
        self.setChildElementOptionalIntegerValue(element, "MIN-HEADER-ID", header_id_range.getMinHeaderId())

    def writeTDEventVfbReference(self, element: ET.Element, event: TDEventVfbReference):
        self.writeTDEventVfb(element, event)
        self.setChildElementOptionalRefType(element, "REFERENCED-TD-EVENT-VFB-REF", event.getReferencedTDEventVfbRef())

    def writeTDEventSwcInternalBehaviorReference(self, element: ET.Element, event: TDEventSwcInternalBehaviorReference):
        self.writeTDEventSwc(element, event)
        self.setChildElementOptionalRefType(element, "REFERENCED-TD-EVENT-SWC-REF", event.getReferencedTDEventSwcRef())

    def writeTimingConditionFormula(self, element: ET.Element, tcf: TimingConditionFormula):
        self.writeARObject(element, tcf)
        self.setChildElementOptionalRefType(element, "TIMING-ARGUMENT-REF", tcf.getTimingArgumentRef())
        self.setChildElementOptionalRefType(element, "TIMING-CONDITION-REF", tcf.getTimingConditionRef())
        self.setChildElementOptionalRefType(element, "TIMING-EVENT-REF", tcf.getTimingEventRef())
        self.setChildElementOptionalRefType(element, "TIMING-MODE-REF", tcf.getTimingModeRef())
        self.setChildElementOptionalRefType(element, "TIMING-VARIABLE-REF", tcf.getTimingVariableRef())
        text = tcf.getMixedString()
        if text is not None:
            element.text = text

    def writeTimingCondition(self, element: ET.Element, condition: TimingCondition):
        self.writeIdentifiable(element, condition)
        formula = condition.getTimingConditionFormula()
        if formula is not None:
            self.writeTimingConditionFormula(ET.SubElement(element, "TIMING-CONDITION-FORMULA"), formula)

    def writeModeInBswInstanceRef(self, element: ET.Element, iref: ModeInBswInstanceRef):
        self.writeARObject(element, iref)
        self.setChildElementOptionalRefType(element, "CONTEXT-BSW-IMPLEMENTATION-REF", iref.getContextBswImplementationRef())
        self.setChildElementOptionalRefType(element, "CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF", iref.getContextModeDeclarationGroupPrototypeRef())
        self.setChildElementOptionalRefType(element, "TARGET-MODE-DECLARATION-REF", iref.getTargetModeDeclarationRef())

    def writeModeInSwcInstanceRef(self, element: ET.Element, iref: ModeInSwcInstanceRef):
        self.writeARObject(element, iref)
        for component_ref in iref.getContextComponentRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", component_ref)
        self.setChildElementOptionalRefType(element, "CONTEXT-PORT-REF", iref.getContextPortRef())
        self.setChildElementOptionalRefType(element, "CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF", iref.getContextModeDeclarationGroupPrototypeRef())
        self.setChildElementOptionalRefType(element, "TARGET-MODE-DECLARATION-REF", iref.getTargetModeDeclarationRef())

    def writeTimingModeInstance(self, element: ET.Element, instance: TimingModeInstance):
        self.writeIdentifiable(element, instance)
        mode_instance = instance.getModeInstance()
        if mode_instance is not None:
            mode_instance_tag = ET.SubElement(element, "MODE-INSTANCE")
            if isinstance(mode_instance, ModeInBswInstanceRef):
                self.writeModeInBswInstanceRef(ET.SubElement(mode_instance_tag, "MODE-IN-BSW-INSTANCE-REF"), mode_instance)
            elif isinstance(mode_instance, ModeInSwcInstanceRef):
                self.writeModeInSwcInstanceRef(ET.SubElement(mode_instance_tag, "MODE-IN-SWC-INSTANCE-REF"), mode_instance)
            else:
                self.notImplemented("Unsupported TimingModeInstance.modeInstance <%s>" % type(mode_instance).__name__)

    def writeTimingExtensionResource(self, element: ET.Element, resource: TimingExtensionResource):
        self.writeIdentifiable(element, resource)
        arguments = resource.getTimingArguments()
        if len(arguments) > 0:
            arguments_tag = ET.SubElement(element, "TIMING-ARGUMENTS")
            for argument in arguments:
                argument_tag = ET.SubElement(arguments_tag, "AUTOSAR-OPERATION-ARGUMENT-INSTANCE")
                self.writeAutosarOperationArgumentInstance(argument_tag, argument)
        modes = resource.getTimingModes()
        if len(modes) > 0:
            modes_tag = ET.SubElement(element, "TIMING-MODES")
            for mode in modes:
                mode_tag = ET.SubElement(modes_tag, "TIMING-MODE-INSTANCE")
                self.writeTimingModeInstance(mode_tag, mode)
        variables = resource.getTimingVariables()
        if len(variables) > 0:
            variables_tag = ET.SubElement(element, "TIMING-VARIABLES")
            for variable in variables:
                variable_tag = ET.SubElement(variables_tag, "AUTOSAR-VARIABLE-INSTANCE")
                self.writeAutosarVariableInstance(variable_tag, variable)

    def writeSynchronizationPointConstraint(self, element: ET.Element, constraint: SynchronizationPointConstraint):
        self.logger.debug("writeSynchronizationPointConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        source_eec_refs = constraint.getSourceEecRefs()
        if len(source_eec_refs) > 0:
            refs_tag = ET.SubElement(element, "SOURCE-EEC-REFS")
            for source_eec_ref in source_eec_refs:
                self.setChildElementOptionalRefType(refs_tag, "SOURCE-EEC-REF", source_eec_ref)
        source_event_refs = constraint.getSourceEventRefs()
        if len(source_event_refs) > 0:
            refs_tag = ET.SubElement(element, "SOURCE-EVENT-REFS")
            for source_event_ref in source_event_refs:
                self.setChildElementOptionalRefType(refs_tag, "SOURCE-EVENT-REF", source_event_ref)
        target_eec_refs = constraint.getTargetEecRefs()
        if len(target_eec_refs) > 0:
            refs_tag = ET.SubElement(element, "TARGET-EEC-REFS")
            for target_eec_ref in target_eec_refs:
                self.setChildElementOptionalRefType(refs_tag, "TARGET-EEC-REF", target_eec_ref)
        target_event_refs = constraint.getTargetEventRefs()
        if len(target_event_refs) > 0:
            refs_tag = ET.SubElement(element, "TARGET-EVENT-REFS")
            for target_event_ref in target_event_refs:
                self.setChildElementOptionalRefType(refs_tag, "TARGET-EVENT-REF", target_event_ref)

    def writeTimingClock(self, element: ET.Element, clock: TimingClock):
        self.writeIdentifiable(element, clock)
        platform_time_base_ref = clock.getPlatformTimeBaseRef()
        if platform_time_base_ref is not None:
            time_bases_tag = ET.SubElement(element, "PLATFORM-TIME-BASES")
            conditional_tag = ET.SubElement(time_bases_tag, "GLOBAL-TIME-DOMAIN-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_tag, "GLOBAL-TIME-DOMAIN-REF", platform_time_base_ref)

    def writeTDLETZoneClock(self, element: ET.Element, clock: TDLETZoneClock):
        self.writeTimingClock(element, clock)
        self.setMultidimensionalTime(element, "ACCURACY-EXT", clock.getAccuracyExt())
        self.setMultidimensionalTime(element, "ACCURACY-INT", clock.getAccuracyInt())

    def writeTimingClockSyncAccuracy(self, element: ET.Element, sync_accuracy: TimingClockSyncAccuracy):
        self.writeIdentifiable(element, sync_accuracy)
        self.setMultidimensionalTime(element, "ACCURACY", sync_accuracy.getAccuracy())
        self.setChildElementOptionalRefType(element, "LOWER-REF", sync_accuracy.getLowerRef())
        self.setChildElementOptionalRefType(element, "UPPER-REF", sync_accuracy.getUpperRef())

    def writeEOCExecutableEntityRefAbstract(self, element: ET.Element, obj: EOCExecutableEntityRefAbstract):
        self.writeIdentifiable(element, obj)
        direct_successor_refs = obj.getDirectSuccessorRefs()
        if len(direct_successor_refs) > 0:
            refs_tag = ET.SubElement(element, "DIRECT-SUCCESSOR-REFS")
            for direct_successor_ref in direct_successor_refs:
                self.setChildElementOptionalRefType(refs_tag, "DIRECT-SUCCESSOR-REF", direct_successor_ref)

    def writeEOCEventRef(self, element: ET.Element, event_ref: EOCEventRef):
        child_element = ET.SubElement(element, "EOC-EVENT-REF")
        self.writeEOCExecutableEntityRefAbstract(child_element, event_ref)
        self.setChildElementOptionalRefType(child_element, "BSW-MODULE-INSTANCE-REF", event_ref.getBswModuleInstanceRef())
        self.writeEOCComponentIRef(child_element, event_ref.getComponentIRef())
        self.setChildElementOptionalRefType(child_element, "EVENT-REF", event_ref.getEventRef())
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, event_ref.getSuccessorRefs())

    def writeEOCExecutableEntityRefGroup(self, element: ET.Element, group: EOCExecutableEntityRefGroup):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF-GROUP")
        self.writeEOCExecutableEntityRefAbstract(child_element, group)
        self.setChildElementOptionalLiteral(child_element, "LET-DATA-EXCHANGE-PARADIGM", group.getLetDataExchangeParadigm())
        let_interval_refs = group.getLetIntervalRefs()
        if len(let_interval_refs) > 0:
            refs_tag = ET.SubElement(child_element, "LET-INTERVAL-REFS")
            for let_interval_ref in let_interval_refs:
                self.setChildElementOptionalRefType(refs_tag, "LET-INTERVAL-REF", let_interval_ref)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-CYCLE-REPETITIONS", cast(Integer, group.getMaxCycleRepetitions()))
        self.setChildElementOptionalIntegerValue(child_element, "MAX-CYCLES", group.getMaxCycles())
        self.setChildElementOptionalIntegerValue(child_element, "MAX-SLOTS", group.getMaxSlots())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-SLOTS-PER-CYCLE", cast(Integer, group.getMaxSlotsPerCycle()))
        nested_element_refs = group.getNestedElementRefs()
        if len(nested_element_refs) > 0:
            refs_tag = ET.SubElement(child_element, "NESTED-ELEMENT-REFS")
            for nested_element_ref in nested_element_refs:
                self.setChildElementOptionalRefType(refs_tag, "NESTED-ELEMENT-REF", nested_element_ref)
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, group.getSuccessorRefs())
        self.setChildElementOptionalRefType(child_element, "TRIGGERING-EVENT-REF", group.getTriggeringEventRef())

    def writeCommunicationBufferLockings(self, element: ET.Element, features: List[SwcSupportedFeature]):
        if len(features) > 0:
            features_tag = ET.SubElement(element, "SUPPORTED-FEATURES")
            for feature in features:
                if isinstance(feature, CommunicationBufferLocking):
                    child_element = ET.SubElement(features_tag, "COMMUNICATION-BUFFER-LOCKING")
                    self.writeARObject(child_element, feature)
                    self.setChildElementOptionalLiteral(child_element, "SUPPORT-BUFFER-LOCKING", feature.getSupportBufferLocking())

    def writeRoleBasedDataTypeAssignment(self, element: ET.Element, assignment: RoleBasedDataTypeAssignment):
        child_element = ET.SubElement(element, "ROLE-BASED-DATA-TYPE-ASSIGNMENT")
        self.setChildElementOptionalLiteral(child_element, "ROLE", assignment.getRole())
        self.setChildElementOptionalRefType(child_element, "USED-IMPLEMENTATION-DATA-TYPE-REF", assignment.getUsedImplementationDataTypeRef())

    def writeServiceDependencyAssignedDataType(self, element: ET.Element, dependency: ServiceDependency):
        assigned_data = dependency.getAssignedDataType()
        if assigned_data is not None:
            child_element = ET.SubElement(element, "ASSIGNED-DATA-TYPES")
            if isinstance(assigned_data, RoleBasedDataTypeAssignment):
                self.writeRoleBasedDataTypeAssignment(child_element, assigned_data)
            else:
                self.notImplemented("Unsupported Assigned Data <%s>" % type(assigned_data))

    def writeSymbolicNameProps(self, element: ET.Element, dependency: ServiceDependency):
        props = dependency.getSymbolicNameProps()
        if props is None:
            return
        child_element = ET.SubElement(element, "SYMBOLIC-NAME-PROPS")
        self.writeImplementationProps(child_element, props)

    def writeBswServiceDependencyIdent(self, element: ET.Element, ident: BswServiceDependencyIdent):
        child_element = ET.SubElement(element, "IDENT")
        self.writeIdentifiable(child_element, ident)

    def writeCryptoKeyManagementNeeds(self, element: ET.Element, needs: CryptoKeyManagementNeeds):
        child_element = ET.SubElement(element, "CRYPTO-KEY-MANAGEMENT-NEEDS")
        self.logger.debug("write CryptoKeyManagementNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeCryptoServiceJobNeeds(self, element: ET.Element, needs: CryptoServiceJobNeeds):
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-JOB-NEEDS")
        self.logger.debug("write CryptoServiceJobNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeDiagnosticComponentNeeds(self, element: ET.Element, needs: DiagnosticComponentNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-COMPONENT-NEEDS")
        self.logger.debug("write DiagnosticComponentNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeDiagnosticControlNeeds(self, element: ET.Element, needs: DiagnosticControlNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-CONTROL-NEEDS")
        self.logger.debug("write DiagnosticControlNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeDiagnosticUploadDownloadNeeds(self, element: ET.Element, needs: DiagnosticUploadDownloadNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-UPLOAD-DOWNLOAD-NEEDS")
        self.logger.debug("write DiagnosticUploadDownloadNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeDiagnosticsCommunicationSecurityNeeds(self, element: ET.Element, needs: DiagnosticsCommunicationSecurityNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTICS-COMMUNICATION-SECURITY-NEEDS")
        self.logger.debug("write DiagnosticsCommunicationSecurityNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeObdRatioDenominatorNeeds(self, element: ET.Element, needs: ObdRatioDenominatorNeeds):
        child_element = ET.SubElement(element, "OBD-RATIO-DENOMINATOR-NEEDS")
        self.logger.debug("write ObdRatioDenominatorNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "DENOMINATOR-CONDITION", needs.getDenominatorCondition())

    def writeDoIpActivationLineNeeds(self, element: ET.Element, needs: DoIpActivationLineNeeds):
        child_element = ET.SubElement(element, "DO-IP-ACTIVATION-LINE-NEEDS")
        self.logger.debug("write DoIpActivationLineNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeDoIpGidNeeds(self, element: ET.Element, needs: DoIpGidNeeds):
        child_element = ET.SubElement(element, "DO-IP-GID-NEEDS")
        self.logger.debug("write DoIpGidNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeDoIpGidSynchronizationNeeds(self, element: ET.Element, needs: DoIpGidSynchronizationNeeds):
        child_element = ET.SubElement(element, "DO-IP-GID-SYNCHRONIZATION-NEEDS")
        self.logger.debug("write DoIpGidSynchronizationNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeDoIpPowerModeStatusNeeds(self, element: ET.Element, needs: DoIpPowerModeStatusNeeds):
        child_element = ET.SubElement(element, "DO-IP-POWER-MODE-STATUS-NEEDS")
        self.logger.debug("write DoIpPowerModeStatusNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeDoIpRoutingActivationAuthenticationNeeds(self, element: ET.Element, needs: DoIpRoutingActivationAuthenticationNeeds):
        child_element = ET.SubElement(element, "DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS")
        self.logger.debug("write DoIpRoutingActivationAuthenticationNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH-REQUEST", cast(Integer, needs.getDataLengthRequest()))
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH-RESPONSE", cast(Integer, needs.getDataLengthResponse()))
        self.setChildElementOptionalNameToken(child_element, "ROUTING-ACTIVATION-TYPE", needs.getRoutingActivationType())

    def writeDoIpRoutingActivationConfirmationNeeds(self, element: ET.Element, needs: DoIpRoutingActivationConfirmationNeeds):
        child_element = ET.SubElement(element, "DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS")
        self.logger.debug("write DoIpRoutingActivationConfirmationNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH-REQUEST", cast(Integer, needs.getDataLengthRequest()))
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH-RESPONSE", cast(Integer, needs.getDataLengthResponse()))
        self.setChildElementOptionalNameToken(child_element, "ROUTING-ACTIVATION-TYPE", needs.getRoutingActivationType())

    def writeSecureOnBoardCommunicationNeeds(self, element: ET.Element, needs: SecureOnBoardCommunicationNeeds):
        child_element = ET.SubElement(element, "SECURE-ON-BOARD-COMMUNICATION-NEEDS")
        self.logger.debug("write SecureOnBoardCommunicationNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "VERIFICATION-STATUS-INDICATION-MODE", needs.getVerificationStatusIndicationMode())

    def writeIdsMgrCustomTimestampNeeds(self, element: ET.Element, needs: IdsMgrCustomTimestampNeeds):
        child_element = ET.SubElement(element, "IDS-MGR-CUSTOM-TIMESTAMP-NEEDS")
        self.logger.debug("write IdsMgrCustomTimestampNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeIdsMgrNeeds(self, element: ET.Element, needs: IdsMgrNeeds):
        child_element = ET.SubElement(element, "IDS-MGR-NEEDS")
        self.logger.debug("write IdsMgrNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "USE-SMART-SENSOR-API", needs.getUseSmartSensorApi())

    def writeDiagnosticEventInfoNeeds(self, element: ET.Element, needs: DiagnosticEventInfoNeeds):
        # self.logger.debug("Write DiagnosticEventNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-INFO-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "DTC-KIND", needs.getDtcKind())
        self.setChildElementOptionalPositiveInteger(child_element, "OBD-DTC-NUMBER", cast(Integer, needs.getObdDtcNumber()))
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))

    def writeDiagnosticEnableConditionNeeds(self, element: ET.Element, needs: DiagnosticEnableConditionNeeds):
        # self.logger.debug("Write DiagnosticEnableConditionNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENABLE-CONDITION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "INITIAL-STATUS", needs.getInitialStatus())

    def writeDiagnosticOperationCycleNeeds(self, element: ET.Element, needs: DiagnosticOperationCycleNeeds):
        # self.logger.debug("Write DiagnosticOperationCycleNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-OPERATION-CYCLE-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "OPERATION-CYCLE", needs.getOperationCycle())

    def writeDiagnosticRequestFileTransferNeeds(self, element: ET.Element, needs: DiagnosticRequestFileTransferNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-FILE-TRANSFER-NEEDS")
        self.logger.debug("write DiagnosticRequestFileTransferNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeDiagnosticStorageConditionNeeds(self, element: ET.Element, needs: DiagnosticStorageConditionNeeds):
        # self.logger.debug("Write DiagnosticStorageConditionNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-STORAGE-CONDITION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "INITIAL-STATUS", needs.getInitialStatus())

    def writeIndicatorStatusNeeds(self, element: ET.Element, needs: IndicatorStatusNeeds):
        # self.logger.debug("Write IndicatorStatusNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "INDICATOR-STATUS-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "TYPE", needs.getType())

    def writeJ1939DcmDm19Support(self, element: ET.Element, needs: J1939DcmDm19Support):
        child_element = ET.SubElement(element, "J-1939-DCM-DM-19-SUPPORT")
        self.logger.debug("write J1939DcmDm19Support %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeJ1939RmIncomingRequestServiceNeeds(self, element: ET.Element, needs: J1939RmIncomingRequestServiceNeeds):
        child_element = ET.SubElement(element, "J-1939-RM-INCOMING-REQUEST-SERVICE-NEEDS")
        self.logger.debug("write J1939RmIncomingRequestServiceNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeJ1939RmOutgoingRequestServiceNeeds(self, element: ET.Element, needs: J1939RmOutgoingRequestServiceNeeds):
        child_element = ET.SubElement(element, "J-1939-RM-OUTGOING-REQUEST-SERVICE-NEEDS")
        self.logger.debug("write J1939RmOutgoingRequestServiceNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeFunctionInhibitionAvailabilityNeeds(self, element: ET.Element, needs: FunctionInhibitionAvailabilityNeeds):
        # self.logger.debug("Write FunctionInhibitionAvailabilityNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "FUNCTION-INHIBITION-AVAILABILITY-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalRefType(child_element, "CONTROLLED-FID-REF", needs.getControlledFidRef())

    def writeFurtherActionByteNeeds(self, element: ET.Element, needs: FurtherActionByteNeeds):
        child_element = ET.SubElement(element, "FURTHER-ACTION-BYTE-NEEDS")
        self.logger.debug("write FurtherActionByteNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeGlobalSupervisionNeeds(self, element: ET.Element, needs: GlobalSupervisionNeeds):
        child_element = ET.SubElement(element, "GLOBAL-SUPERVISION-NEEDS")
        self.logger.debug("write GlobalSupervisionNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeHardwareTestNeeds(self, element: ET.Element, needs: HardwareTestNeeds):
        child_element = ET.SubElement(element, "HARDWARE-TEST-NEEDS")
        self.logger.debug("write HardwareTestNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeDtcStatusChangeNotificationNeeds(self, element: ET.Element, needs: DtcStatusChangeNotificationNeeds):
        # self.logger.debug("Write DtcStatusChangeNotificationNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "DTC-FORMAT-TYPE", needs.getDtcFormatType())
        self.setChildElementOptionalEnumValue(child_element, "NOTIFICATION-TIME", needs.getNotificationTime())

    def writeSupervisedEntityCheckpointNeeds(self, element: ET.Element, needs: SupervisedEntityCheckpointNeeds):
        child_element = ET.SubElement(element, "SUPERVISED-ENTITY-CHECKPOINT-NEEDS")
        self.logger.debug("write SupervisedEntityCheckpointNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeV2xDataManagerNeeds(self, element: ET.Element, needs: V2xDataManagerNeeds):
        child_element = ET.SubElement(element, "V-2-X-DATA-MANAGER-NEEDS")
        self.logger.debug("write V2xDataManagerNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeV2xFacUserNeeds(self, element: ET.Element, needs: V2xFacUserNeeds):
        child_element = ET.SubElement(element, "V-2-X-FAC-USER-NEEDS")
        self.logger.debug("write V2xFacUserNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeV2xMUserNeeds(self, element: ET.Element, needs: V2xMUserNeeds):
        child_element = ET.SubElement(element, "V-2-X-M-USER-NEEDS")
        self.logger.debug("write V2xMUserNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeVendorSpecificServiceNeeds(self, element: ET.Element, needs: VendorSpecificServiceNeeds):
        child_element = ET.SubElement(element, "VENDOR-SPECIFIC-SERVICE-NEEDS")
        self.logger.debug("write VendorSpecificServiceNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeWarningIndicatorRequestedBitNeeds(self, element: ET.Element, needs: WarningIndicatorRequestedBitNeeds):
        child_element = ET.SubElement(element, "WARNING-INDICATOR-REQUESTED-BIT-NEEDS")
        self.logger.debug("write WarningIndicatorRequestedBitNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeTracedFailure(self, element: ET.Element, failure: TracedFailure):
        self.writeIdentifiable(element, failure)
        self.setChildElementOptionalPositiveInteger(element, "ID", cast(Integer, failure.getId()))

    def setDevelopmentError(self, element: ET.Element, failure: DevelopmentError):
        child_element = ET.SubElement(element, "DEVELOPMENT-ERROR")
        self.writeTracedFailure(child_element, failure)

    def setRuntimeError(self, element: ET.Element, failure: RuntimeError):
        child_element = ET.SubElement(element, "RUNTIME-ERROR")
        self.writeTracedFailure(child_element, failure)

    def setPossibleErrorReaction(self, element: ET.Element, reaction: PossibleErrorReaction):
        child_element = ET.SubElement(element, "POSSIBLE-ERROR-REACTION")
        self.writeIdentifiable(child_element, reaction)
        self.setChildElementOptionalPositiveInteger(child_element, "REACTION-CODE", cast(Integer, reaction.getReactionCode()))

    def setTransientFault(self, element: ET.Element, failure: TransientFault):
        child_element = ET.SubElement(element, "TRANSIENT-FAULT")
        self.writeTracedFailure(child_element, failure)
        reactions = failure.getPossibleErrorReactions()
        if len(reactions) > 0:
            wrapper = ET.SubElement(child_element, "POSSIBLE-ERROR-REACTIONS")
            for reaction in reactions:
                self.setPossibleErrorReaction(wrapper, reaction)

    def writeErrorTracerNeeds(self, element: ET.Element, needs: ErrorTracerNeeds):
        # self.logger.debug("Write ErrorTracerNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "ERROR-TRACER-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        failures = needs.getTracedFailures()
        if len(failures) > 0:
            wrapper = ET.SubElement(child_element, "TRACED-FAILURES")
            for failure in failures:
                if isinstance(failure, DevelopmentError):
                    self.setDevelopmentError(wrapper, failure)
                elif isinstance(failure, RuntimeError):
                    self.setRuntimeError(wrapper, failure)
                elif isinstance(failure, TransientFault):
                    self.setTransientFault(wrapper, failure)
                else:
                    self.notImplemented("Unsupported traced failure <%s>" % type(failure))

    def writeSwcInternalBehaviorExclusiveAreaPolicies(self, element: ET.Element, behavior: SwcInternalBehavior):
        policies = behavior.getExclusiveAreaPolicies()
        if len(policies) > 0:
            policies_tag = ET.SubElement(element, "EXCLUSIVE-AREA-POLICYS")
            for policy in policies:
                if isinstance(policy, SwcExclusiveAreaPolicy):
                    policy_element = ET.SubElement(policies_tag, "SWC-EXCLUSIVE-AREA-POLICY")
                    self.writeARObject(policy_element, policy)
                    self.setChildElementOptionalLiteral(policy_element, "API-PRINCIPLE", policy.getApiPrinciple())
                    self.setChildElementOptionalRefType(policy_element, "EXCLUSIVE-AREA-REF", policy.getExclusiveAreaRef())

    def writeArtifactDescriptors(self, element: ET.Element, code_desc: Code):
        artifact_descriptors = code_desc.getArtifactDescriptors()
        if len(artifact_descriptors) > 0:
            artifact_descs_tag = ET.SubElement(element, "ARTIFACT-DESCRIPTORS")
            for artifact_desc in artifact_descriptors:
                artifact_desc_tag = ET.SubElement(artifact_descs_tag, "AUTOSAR-ENGINEERING-OBJECT")
                self.logger.debug("writeArtifactDescriptor %s", artifact_desc.getShortLabel())
                self.writeARObject(artifact_desc_tag, artifact_desc)
                self.setChildElementOptionalLiteral(artifact_desc_tag, "SHORT-LABEL", artifact_desc.getShortLabel())
                self.setChildElementOptionalLiteral(artifact_desc_tag, "CATEGORY", artifact_desc.getCategory())

    def writeCodeCallbackHeaderRefs(self, element: ET.Element, code_desc: Code):
        refs = code_desc.getCallbackHeaderRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "CALLBACK-HEADER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "CALLBACK-HEADER-REF", ref)

    def writeAccessCountSets(self, element: ET.Element, access_count_sets: List):
        if len(access_count_sets) > 0:
            child_element = ET.SubElement(element, "ACCESS-COUNT-SETS")
            for access_count_set in access_count_sets:
                access_count_set_element = ET.SubElement(child_element, "ACCESS-COUNT-SET")
                access_counts = access_count_set.getAccessCounts()
                if len(access_counts) > 0:
                    counts_element = ET.SubElement(access_count_set_element, "ACCESS-COUNTS")
                    for count in access_counts:
                        count_element = ET.SubElement(counts_element, "ACCESS-COUNT")
                        self.setChildElementOptionalRefType(count_element, "ACCESS-POINT-REF", count.getAccessPointRef())
                        self.setChildElementOptionalPositiveInteger(count_element, "VALUE", count.getValue())
                self.setChildElementOptionalLiteral(access_count_set_element, "COUNT-PROFILE", access_count_set.getCountProfile())

    def writeRteEventInEcuInstanceRef(self, element: ET.Element, iref: RteEventInEcuInstanceRef):
        self.setChildElementOptionalRefType(element, "CONTEXT-ROOT-COMPOSITION-REF", iref.getContextRootCompositionRef())
        self.setChildElementOptionalRefType(element, "CONTEXT-ATOMIC-COMPONENT-REF", iref.getContextAtomicComponentRef())
        self.setChildElementOptionalRefType(element, "TARGET-RTE-EVENT-REF", iref.getTargetRteEventRef())

    def writeVariableAccessInEcuInstanceRef(self, element: ET.Element, iref: VariableAccessInEcuInstanceRef):
        self.setChildElementOptionalRefType(element, "CONTEXT-ROOT-COMPOSITION-REF", iref.getContextRootCompositionRef())
        self.setChildElementOptionalRefType(element, "CONTEXT-ATOMIC-COMPONENT-REF", iref.getContextAtomicComponentRef())
        self.setChildElementOptionalRefType(element, "TARGET-VARIABLE-ACCESS-REF", iref.getTargetVariableAccessRef())

    def writeMcDataAccessDetails(self, element: ET.Element, details: Optional[McDataAccessDetails]):
        if details is not None:
            rte_event_irefs = details.getRteEventIRefs()
            if len(rte_event_irefs) > 0:
                rte_event_irefs_element = ET.SubElement(element, "RTE-EVENT-IREFS")
                for iref in rte_event_irefs:
                    self.writeRteEventInEcuInstanceRef(ET.SubElement(rte_event_irefs_element, "RTE-EVENT-IREF"), iref)
            variable_access_irefs = details.getVariableAccessIRefs()
            if len(variable_access_irefs) > 0:
                variable_access_irefs_element = ET.SubElement(element, "VARIABLE-ACCESS-IREFS")
                for variable_access_iref in variable_access_irefs:
                    self.writeVariableAccessInEcuInstanceRef(ET.SubElement(variable_access_irefs_element, "VARIABLE-ACCESS-IREF"), variable_access_iref)

    def writeRptSwPrototypingAccess(self, element: ET.Element, access: Optional[RptSwPrototypingAccess]):
        if access is not None:
            self.setChildElementOptionalLiteral(element, "RPT-HOOK-ACCESS", access.getRptHookAccess())
            self.setChildElementOptionalLiteral(element, "RPT-READ-ACCESS", access.getRptReadAccess())
            self.setChildElementOptionalLiteral(element, "RPT-WRITE-ACCESS", access.getRptWriteAccess())

    def writeRptImplPolicy(self, element: ET.Element, policy: Optional[RptImplPolicy]):
        if policy is not None:
            self.setChildElementOptionalLiteral(element, "RPT-ENABLER-IMPL-TYPE", policy.getRptEnablerImplType())
            self.setChildElementOptionalLiteral(element, "RPT-PREPARATION-LEVEL", policy.getRptPreparationLevel())

    def writeRptExecutableEntityProperties(self, element: ET.Element, properties: Optional[RptExecutableEntityProperties]):
        if properties is not None:
            self.setChildElementOptionalPositiveInteger(element, "MAX-RPT-EVENT-ID", properties.getMaxRptEventId())
            self.setChildElementOptionalPositiveInteger(element, "MIN-RPT-EVENT-ID", properties.getMinRptEventId())
            self.setChildElementOptionalLiteral(element, "RPT-EXECUTION-CONTROL", properties.getRptExecutionControl())
            self.setChildElementOptionalLiteral(element, "RPT-SERVICE-POINT", properties.getRptServicePoint())

    def writeRptContainer(self, element: ET.Element, container: Optional[RptContainer]):
        if container is not None:
            child_element = ET.SubElement(element, "RPT-CONTAINER")
            self.writeIdentifiable(child_element, container, write_variation_point=False)
            irefs = container.getByPassPointIRefs()
            if len(irefs) > 0:
                irefs_element = ET.SubElement(child_element, "BY-PASS-POINT-IREFS")
                for iref in irefs:
                    self.setAnyInstanceRef(irefs_element, "BY-PASS-POINT-IREF", iref)
            refs = container.getExplicitRptProfileSelectionRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "EXPLICIT-RPT-PROFILE-SELECTION-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "EXPLICIT-RPT-PROFILE-SELECTION-REF", ref)
            sub_containers = container.getRptContainers()
            if len(sub_containers) > 0:
                containers_element = ET.SubElement(child_element, "RPT-CONTAINERS")
                for sub_container in sub_containers:
                    self.writeRptContainer(containers_element, sub_container)
            properties = container.getRptExecutableEntityProperties()
            if properties is not None:
                self.writeRptExecutableEntityProperties(ET.SubElement(child_element, "RPT-EXECUTABLE-ENTITY-PROPERTIES"), properties)
            hook = container.getRptHook()
            if hook is not None:
                self.writeRptHook(ET.SubElement(child_element, "RPT-HOOKS"), hook)
            policy = container.getRptImplPolicy()
            if policy is not None:
                self.writeRptImplPolicy(ET.SubElement(child_element, "RPT-IMPL-POLICY"), policy)
            access = container.getRptSwPrototypingAccess()
            if access is not None:
                self.writeRptSwPrototypingAccess(ET.SubElement(child_element, "RPT-SW-PROTOTYPING-ACCESS"), access)
            self.writeVariationPointCapable(child_element, container)

    def writeRptHook(self, element: ET.Element, hook: Optional[RptHook]):
        if hook is not None:
            child_element = ET.SubElement(element, "RPT-HOOK")
            self.writeARObject(child_element, hook)
            self.setChildElementOptionalCIdentifier(child_element, "CODE-LABEL", hook.getCodeLabel())
            self.setChildElementOptionalNameToken(child_element, "MCD-IDENTIFIER", hook.getMcdIdentifier())
            self.setAnyInstanceRef(child_element, "RPT-AR-HOOK-IREF", hook.getRptArHookIRef())
            sdgs = hook.getSdgs()
            if len(sdgs) > 0:
                sdgs_element = ET.SubElement(child_element, "SDGS")
                for sdg in sdgs:
                    self.setSdg(sdgs_element, sdg)
            self.writeVariationPointCapable(child_element, hook)

    def writeRptProfile(self, element: ET.Element, profile: Optional[RptProfile]):
        if profile is not None:
            child_element = ET.SubElement(element, "RPT-PROFILE")
            self.writeIdentifiable(child_element, profile)
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-SERVICE-POINT-ID", cast(Integer, profile.getMaxServicePointId()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-SERVICE-POINT-ID", cast(Integer, profile.getMinServicePointId()))
            self.setChildElementOptionalCIdentifier(child_element, "SERVICE-POINT-SYMBOL-POST", profile.getServicePointSymbolPost())
            self.setChildElementOptionalCIdentifier(child_element, "SERVICE-POINT-SYMBOL-PRE", profile.getServicePointSymbolPre())
            self.setChildElementOptionalLiteral(child_element, "STIM-ENABLER", profile.getStimEnabler())

    def writeRapidPrototypingScenario(self, element: ET.Element, scenario: Optional[RapidPrototypingScenario]):
        if scenario is not None:
            self.logger.debug("Write RapidPrototypingScenario <%s>" % scenario.getShortName())
            child_element = ET.SubElement(element, "RAPID-PROTOTYPING-SCENARIO")
            self.writeIdentifiable(child_element, scenario)
            self.setChildElementOptionalRefType(child_element, "HOST-SYSTEM-REF", scenario.getHostSystemRef())
            containers = scenario.getRptContainers()
            if len(containers) > 0:
                containers_element = ET.SubElement(child_element, "RPT-CONTAINERS")
                for container in containers:
                    self.writeRptContainer(containers_element, container)
            profiles = scenario.getRptProfiles()
            if len(profiles) > 0:
                profiles_element = ET.SubElement(child_element, "RPT-PROFILES")
                for profile in profiles:
                    self.writeRptProfile(profiles_element, profile)
            self.setChildElementOptionalRefType(child_element, "RPT-SYSTEM-REF", scenario.getRptSystemRef())

    def writeRptServicePoint(self, element: ET.Element, service_point: RptServicePoint):
        self.writeIdentifiable(element, service_point)
        self.setChildElementOptionalPositiveInteger(element, "SERVICE-ID", cast(Integer, service_point.getServiceId()))
        self.setChildElementOptionalLiteral(element, "SYMBOL", service_point.getSymbol())

    def writeRptExecutableEntityEvent(self, element: ET.Element, event: RptExecutableEntityEvent):
        self.writeIdentifiable(element, event)
        execution_context_refs = event.getExecutionContextRefs()
        if len(execution_context_refs) > 0:
            refs_element = ET.SubElement(element, "EXECUTION-CONTEXT-REFS")
            for ref in execution_context_refs:
                self.setChildElementOptionalRefType(refs_element, "EXECUTION-CONTEXT-REF", ref)
        mc_data_assignments = event.getMcDataAssignments()
        if len(mc_data_assignments) > 0:
            assignments_element = ET.SubElement(element, "MC-DATA-ASSIGNMENTS")
            for assignment in mc_data_assignments:
                self.writeRoleBasedMcDataAssignment(ET.SubElement(assignments_element, "ROLE-BASED-MC-DATA-ASSIGNMENT"), assignment)
        self.setChildElementOptionalPositiveInteger(element, "RPT-EVENT-ID", event.getRptEventId())
        rptExecutableEntityProperties_value = event.getRptExecutableEntityProperties()
        if rptExecutableEntityProperties_value is not None:
            self.writeRptExecutableEntityProperties(ET.SubElement(element, "RPT-EXECUTABLE-ENTITY-PROPERTIES"), rptExecutableEntityProperties_value)
        rptImplPolicy_value = event.getRptImplPolicy()
        if rptImplPolicy_value is not None:
            self.writeRptImplPolicy(ET.SubElement(element, "RPT-IMPL-POLICY"), rptImplPolicy_value)
        rpt_service_point_post_refs = event.getRptServicePointPostRefs()
        if len(rpt_service_point_post_refs) > 0:
            refs_element = ET.SubElement(element, "RPT-SERVICE-POINT-POST-REFS")
            for ref in rpt_service_point_post_refs:
                self.setChildElementOptionalRefType(refs_element, "RPT-SERVICE-POINT-POST-REF", ref)
        rpt_service_point_pre_refs = event.getRptServicePointPreRefs()
        if len(rpt_service_point_pre_refs) > 0:
            refs_element = ET.SubElement(element, "RPT-SERVICE-POINT-PRE-REFS")
            for ref in rpt_service_point_pre_refs:
                self.setChildElementOptionalRefType(refs_element, "RPT-SERVICE-POINT-PRE-REF", ref)

    def writeRptExecutableEntity(self, element: ET.Element, entity: RptExecutableEntity):
        self.writeIdentifiable(element, entity)
        rpt_executable_entity_events = entity.getRptExecutableEntityEvents()
        if len(rpt_executable_entity_events) > 0:
            events_element = ET.SubElement(element, "RPT-EXECUTABLE-ENTITY-EVENTS")
            for event in rpt_executable_entity_events:
                self.writeRptExecutableEntityEvent(ET.SubElement(events_element, "RPT-EXECUTABLE-ENTITY-EVENT"), event)
        rpt_reads = entity.getRptReads()
        if len(rpt_reads) > 0:
            reads_element = ET.SubElement(element, "RPT-READS")
            for assignment in rpt_reads:
                self.writeRoleBasedMcDataAssignment(ET.SubElement(reads_element, "ROLE-BASED-MC-DATA-ASSIGNMENT"), assignment)
        rpt_writes = entity.getRptWrites()
        if len(rpt_writes) > 0:
            writes_element = ET.SubElement(element, "RPT-WRITES")
            for assignment in rpt_writes:
                self.writeRoleBasedMcDataAssignment(ET.SubElement(writes_element, "ROLE-BASED-MC-DATA-ASSIGNMENT"), assignment)
        self.setChildElementOptionalLiteral(element, "SYMBOL", entity.getSymbol())

    def writeRptComponent(self, element: ET.Element, component: RptComponent):
        self.writeIdentifiable(element, component)
        mc_data_assignments = component.getMcDataAssignments()
        if len(mc_data_assignments) > 0:
            assignments_element = ET.SubElement(element, "MC-DATA-ASSIGNMENTS")
            for assignment in mc_data_assignments:
                self.writeRoleBasedMcDataAssignment(ET.SubElement(assignments_element, "ROLE-BASED-MC-DATA-ASSIGNMENT"), assignment)
        rpImplPolicy_value = component.getRpImplPolicy()
        if rpImplPolicy_value is not None:
            self.writeRptImplPolicy(ET.SubElement(element, "RP-IMPL-POLICY"), rpImplPolicy_value)
        rpt_executable_entities = component.getRptExecutableEntities()
        if len(rpt_executable_entities) > 0:
            entities_element = ET.SubElement(element, "RPT-EXECUTABLE-ENTITYS")
            for entity in rpt_executable_entities:
                self.writeRptExecutableEntity(ET.SubElement(entities_element, "RPT-EXECUTABLE-ENTITY"), entity)

    def writeRptSupportData(self, element: ET.Element, rpt_support_data: RptSupportData):
        child_element = ET.SubElement(element, "RPT-SUPPORT-DATA")
        execution_contexts = rpt_support_data.getExecutionContexts()
        if len(execution_contexts) > 0:
            contexts_element = ET.SubElement(child_element, "EXECUTION-CONTEXTS")
            for context in execution_contexts:
                self.writeIdentifiable(ET.SubElement(contexts_element, "RPT-EXECUTION-CONTEXT"), context)
        rpt_components = rpt_support_data.getRptComponents()
        if len(rpt_components) > 0:
            components_element = ET.SubElement(child_element, "RPT-COMPONENTS")
            for component in rpt_components:
                self.writeRptComponent(ET.SubElement(components_element, "RPT-COMPONENT"), component)
        rpt_service_points = rpt_support_data.getRptServicePoints()
        if len(rpt_service_points) > 0:
            service_points_element = ET.SubElement(child_element, "RPT-SERVICE-POINTS")
            for service_point in rpt_service_points:
                self.writeRptServicePoint(ET.SubElement(service_points_element, "RPT-SERVICE-POINT"), service_point)

    def writeImplementationBuildActionManifests(self, element: ET.Element, impl: Implementation):
        ref = impl.getBuildActionManifestRef()
        if ref is not None:
            child_element = ET.SubElement(element, "BUILD-ACTION-MANIFESTS")
            ref_cond = ET.SubElement(child_element, "BUILD-ACTION-MANIFEST-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(ref_cond, "BUILD-ACTION-MANIFEST-REF", ref)

    def writeBuildActionInvocator(self, element: ET.Element, invocator: BuildActionInvocator):
        self.setChildElementOptionalLiteral(element, "COMMAND", invocator.getCommand())
        sdgs = invocator.getSdgs()
        if sdgs:
            sdgs_element = ET.SubElement(element, "SDGS")
            for sdg in sdgs:
                self.setSdg(sdgs_element, sdg)

    def writeGenericModelReference(self, element: ET.Element, model_reference: GenericModelReference):
        self.writeARObject(element, model_reference)
        base = model_reference.getBase()
        if base is not None:
            element.attrib["BASE"] = base.getValue()
        dest = model_reference.getDest()
        if dest is not None:
            element.attrib["DEST"] = dest.getValue()
        ref = model_reference.getRef()
        if ref is not None:
            ref_element = ET.SubElement(element, "REF")
            ref_element.text = ref.getValue()

    def writeBuildEngineeringObject(self, element: ET.Element, engineering_object: BuildEngineeringObject):
        self.setChildElementOptionalLiteral(element, "FILE-TYPE", engineering_object.getFileType())
        self.setChildElementOptionalUriString(element, "INTENDED-FILENAME", engineering_object.getIntendedFilename())
        self.setChildElementOptionalLiteral(element, "PARENT-CATEGORY", engineering_object.getParentCategory())
        self.setChildElementOptionalLiteral(element, "PARENT-SHORT-LABEL", engineering_object.getParentShortLabel())
        self.setChildElementOptionalLiteral(element, "SHORT-LABEL-PATTERN", engineering_object.getShortLabelPattern())
        self.setChildElementOptionalLiteral(element, "FILE-TYPE-PATTERN", engineering_object.getFileTypePattern())

    def writeBuildActionIoElement(self, element: ET.Element, io_element: BuildActionIoElement):
        self.writeARObject(element, io_element)
        self.setChildElementOptionalNameToken(element, "CATEGORY", io_element.getCategory())
        sdgs = io_element.getSdgs()
        if sdgs:
            sdgs_element = ET.SubElement(element, "SDGS")
            for sdg in sdgs:
                self.setSdg(sdgs_element, sdg)
        self.setChildElementOptionalRefType(element, "ECUC-DEFINITION-REF", io_element.getEcucDefinitionRef())
        engineering_object = io_element.getEngineeringObject()
        if engineering_object is not None:
            engineering_object_element = ET.SubElement(element, "ENGINEERING-OBJECT")
            self.writeBuildEngineeringObject(engineering_object_element, engineering_object)
        model_reference = io_element.getModelObjectReference()
        if model_reference is not None:
            model_reference_element = ET.SubElement(element, "MODEL-OBJECT-REFERENCE")
            self.writeGenericModelReference(model_reference_element, model_reference)
        self.setChildElementOptionalIdentifier(element, "ROLE", io_element.getRole())

    def writeBuildActionEnvironment(self, element: ET.Element, environment: BuildActionEnvironment):
        # VARIATION-POINT is held back here and emitted last: XSD group
        # BUILD-ACTION-ENVIRONMENT (AUTOSAR_00052.xsd L13117) declares SDGS first
        # and VARIATION-POINT at sequenceOffset=10000. Emitting it inside the
        # Identifiable level makes the following SDGS fail schema validation.
        self.writeIdentifiable(element, environment, write_variation_point=False)
        sdgs = environment.getSdgs()
        if sdgs:
            sdgs_element = ET.SubElement(element, "SDGS")
            for sdg in sdgs:
                self.setSdg(sdgs_element, sdg)
        self.writeVariationPoint(element, environment.getVariationPoint())

    def writeBuildAction(self, element: ET.Element, action: BuildAction):
        self.writeBuildActionEntity(element, action)
        predecessors = action.getPredecessorActionRefs()
        if predecessors:
            predecessors_element = ET.SubElement(element, "PREDECESSOR-ACTION-REFS")
            for ref in predecessors:
                self.setChildElementOptionalRefType(predecessors_element, "PREDECESSOR-ACTION-REF", ref)
        follow_ups = action.getFollowUpActionRefs()
        if follow_ups:
            follow_ups_element = ET.SubElement(element, "FOLLOW-UP-ACTION-REFS")
            for ref in follow_ups:
                self.setChildElementOptionalRefType(follow_ups_element, "FOLLOW-UP-ACTION-REF", ref)
        created_datas = action.getCreatedData()
        if created_datas:
            created_datas_element = ET.SubElement(element, "CREATED-DATAS")
            for data in created_datas:
                self.writeBuildActionIoElement(ET.SubElement(created_datas_element, "BUILD-ACTION-IO-ELEMENT"), data)
        input_datas = action.getInputData()
        if input_datas:
            input_datas_element = ET.SubElement(element, "INPUT-DATAS")
            for data in input_datas:
                self.writeBuildActionIoElement(ET.SubElement(input_datas_element, "BUILD-ACTION-IO-ELEMENT"), data)
        modified_datas = action.getModifiedData()
        if modified_datas:
            modified_datas_element = ET.SubElement(element, "MODIFIED-DATAS")
            for data in modified_datas:
                self.writeBuildActionIoElement(ET.SubElement(modified_datas_element, "BUILD-ACTION-IO-ELEMENT"), data)
        required_environment = action.getRequiredEnvironmentRef()
        if required_environment is not None:
            self.setChildElementOptionalRefType(element, "REQUIRED-ENVIRONMENT-REF", required_environment)

    def writeBuildActionManifest(self, element: ET.Element, manifest: BuildActionManifest):
        child_element = ET.SubElement(element, "BUILD-ACTION-MANIFEST")
        self.writeIdentifiable(child_element, manifest)
        start_refs = manifest.getStartActionRefs()
        if start_refs:
            wrapper = ET.SubElement(child_element, "START-ACTION-REFS")
            for ref in start_refs:
                self.setChildElementOptionalRefType(wrapper, "START-ACTION-REF", ref)
        tear_down_refs = manifest.getTearDownActionRefs()
        if tear_down_refs:
            wrapper = ET.SubElement(child_element, "TEAR-DOWN-ACTION-REFS")
            for ref in tear_down_refs:
                self.setChildElementOptionalRefType(wrapper, "TEAR-DOWN-ACTION-REF", ref)
        if manifest.getBuildActions():
            wrapper = ET.SubElement(child_element, "BUILD-ACTIONS")
            for action in manifest.getBuildActions():
                self.writeBuildAction(ET.SubElement(wrapper, "BUILD-ACTION"), action)
        if manifest.getBuildActionEnvironments():
            wrapper = ET.SubElement(child_element, "BUILD-ACTION-ENVIRONMENTS")
            for environment in manifest.getBuildActionEnvironments():
                self.writeBuildActionEnvironment(ET.SubElement(wrapper, "BUILD-ACTION-ENVIRONMENT"), environment)
        dynamic_refs = manifest.getDynamicActionRefs()
        if dynamic_refs:
            wrapper = ET.SubElement(child_element, "DYNAMIC-ACTION-REFS")
            for ref in dynamic_refs:
                self.setChildElementOptionalRefType(wrapper, "DYNAMIC-ACTION-REF", ref)

    def writeBuildActionEntity(self, element: ET.Element, entity: BuildActionEntity):
        self.writeIdentifiable(element, entity)
        delivery_artifacts = entity.getDeliveryArtifacts()
        if delivery_artifacts:
            wrapper = ET.SubElement(element, "DELIVERY-ARTIFACTS")
            for artifact in delivery_artifacts:
                self.writeAutosarEngineeringObject(wrapper, artifact)
        invocation = entity.getInvocation()
        if invocation is not None:
            invocation_element = ET.SubElement(element, "INVOCATION")
            self.writeBuildActionInvocator(invocation_element, invocation)

    def writeSenderReceiverInterfaceMetaDataItemSets(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        mapping_sets = sr_interface.getMetaDataItemSets()
        if len(mapping_sets) > 0:
            sets_tag = ET.SubElement(element, "META-DATA-ITEM-SETS")
            for mapping_set in mapping_sets:
                self.writeMetaDataItemSet(sets_tag, mapping_set)

    def writeMetaDataItemSet(self, element: ET.Element, mapping_set: MetaDataItemSet):
        child_element = ET.SubElement(element, "META-DATA-ITEM-SET")
        refs = mapping_set.getDataElementRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "DATA-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "DATA-ELEMENT-REF", ref)
        items = mapping_set.getMetaDataItems()
        if len(items) > 0:
            items_tag = ET.SubElement(child_element, "META-DATA-ITEMS")
            for item in items:
                self.writeMetaDataItem(items_tag, item)

    def writeMetaDataItem(self, element: ET.Element, item: MetaDataItem):
        child_element = ET.SubElement(element, "META-DATA-ITEM")
        self.setChildElementOptionalPositiveInteger(child_element, "LENGTH", cast(Integer, item.getLength()))
        value_spec = item.getMetaDataItemType()
        if value_spec is not None:
            type_element = ET.SubElement(child_element, "META-DATA-ITEM-TYPE")
            self.writeValueSpecification(type_element, value_spec)
            self.setChildElementOptionalLiteral(type_element, "VALUE", value_spec.getValue())

    def writeActivationReasons(self, element: ET.Element, entity: ExecutableEntity):
        reasons = entity.getActivationReasons()
        if len(reasons) > 0:
            reasons_tag = ET.SubElement(element, "ACTIVATION-REASONS")
            for reason in reasons:
                if isinstance(reason, ExecutableEntityActivationReason):
                    self.writeExecutableEntityActivationReason(ET.SubElement(reasons_tag, "EXECUTABLE-ENTITY-ACTIVATION-REASON"), reason)
                else:
                    self.notImplemented("Unsupported ExecutableEntityActivationReason <%s>" % type(reason))

    def writeExecutableEntityActivationReason(self, element: ET.Element, reason: ExecutableEntityActivationReason):
        self.writeImplementationProps(element, reason)
        self.setChildElementOptionalPositiveInteger(element, "BIT-POSITION", cast(Integer, reason.getBitPosition()))

    def writeExclusiveAreaNestingOrderRefs(self, element: ET.Element, entity: ExecutableEntity):
        refs = entity.getExclusiveAreaNestingOrderRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "EXCLUSIVE-AREA-NESTING-ORDER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "EXCLUSIVE-AREA-NESTING-ORDER-REF", ref)

    def writeBswVariableAccess(self, element: ET.Element, access: BswVariableAccess):
        if access is not None:
            child_element = ET.SubElement(element, "BSW-VARIABLE-ACCESS")
            self.writeReferrable(child_element, access)
            self.setChildElementOptionalRefType(child_element, "ACCESSED-VARIABLE-REF", access.getAccessedVariableRef())
            context_limitations = access.getContextLimitationRefs()
            if len(context_limitations) > 0:
                refs_element = ET.SubElement(child_element, "CONTEXT-LIMITATION-REFS")
                for ref in context_limitations:
                    self.setChildElementOptionalRefType(refs_element, "CONTEXT-LIMITATION-REF", ref)
            if isinstance(access, VariationPointCapable):
                self.writeVariationPoint(child_element, access.getVariationPoint())

    def writeBswModuleEntityDataReceivePoints(self, element: ET.Element, entity: BswModuleEntity):
        points = entity.getDataReceivePoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "DATA-RECEIVE-POINTS")
            for point in points:
                if isinstance(point, BswVariableAccess):
                    self.writeBswVariableAccess(child_element, point)
                else:
                    self.notImplemented("Unsupported Data Receive Point <%s>" % type(point))

    def writeBswModuleCallPoint(self, element: ET.Element, point: BswModuleCallPoint):
        self.writeReferrable(element, point)
        refs = point.getContextLimitationRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "CONTEXT-LIMITATION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTEXT-LIMITATION-REF", ref)
        if isinstance(point, VariationPointCapable):
            self.writeVariationPoint(element, point.getVariationPoint())

    def writeBswAsynchronousServerCallPoint(self, element: ET.Element, point: BswAsynchronousServerCallPoint):
        child_element = ET.SubElement(element, "BSW-ASYNCHRONOUS-SERVER-CALL-POINT")
        self.writeBswModuleCallPoint(child_element, point)
        self.setChildElementOptionalRefType(child_element, "CALLED-ENTRY-REF", point.getCalledEntryRef())

    def writeBswAsynchronousServerCallResultPoint(self, element: ET.Element, point: BswAsynchronousServerCallResultPoint):
        child_element = ET.SubElement(element, "BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT")
        self.writeBswModuleCallPoint(child_element, point)
        self.setChildElementOptionalRefType(child_element, "ASYNCHRONOUS-SERVER-CALL-POINT-REF", point.getAsynchronousServerCallPointRef())

    def writeBswSynchronousServerCallPoint(self, element: ET.Element, point: BswSynchronousServerCallPoint):
        child_element = ET.SubElement(element, "BSW-SYNCHRONOUS-SERVER-CALL-POINT")
        self.writeBswModuleCallPoint(child_element, point)
        self.setChildElementOptionalRefType(child_element, "CALLED-ENTRY-REF", point.getCalledEntryRef())
        self.setChildElementOptionalRefType(child_element, "CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF", point.getCalledFromWithinExclusiveAreaRef())

    def writeBswDirectCallPoint(self, element: ET.Element, point: BswDirectCallPoint):
        child_element = ET.SubElement(element, "BSW-DIRECT-CALL-POINT")
        self.writeBswModuleCallPoint(child_element, point)
        self.setChildElementOptionalRefType(child_element, "CALLED-ENTRY-REF", point.getCalledEntryRef())
        self.setChildElementOptionalRefType(child_element, "CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF", point.getCalledFromWithinExclusiveAreaRef())

    def writeBswModuleEntityCallPoints(self, element: ET.Element, entity: BswModuleEntity):
        points = entity.getCallPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "CALL-POINTS")
            for point in points:
                if isinstance(point, BswAsynchronousServerCallResultPoint):
                    self.writeBswAsynchronousServerCallResultPoint(child_element, point)
                elif isinstance(point, BswAsynchronousServerCallPoint):
                    self.writeBswAsynchronousServerCallPoint(child_element, point)
                elif isinstance(point, BswSynchronousServerCallPoint):
                    self.writeBswSynchronousServerCallPoint(child_element, point)
                elif isinstance(point, BswDirectCallPoint):
                    self.writeBswDirectCallPoint(child_element, point)
                else:
                    self.notImplemented("Unsupported Call Point <%s>" % type(point))

    def writeBswInterruptEvent(self, element: ET.Element, event):
        self.logger.debug("Write BswInterruptEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-INTERRUPT-EVENT")
        self.writeBswEvent(child_element, event)

    def writeBswOsTaskExecutionEvent(self, element: ET.Element, event: BswOsTaskExecutionEvent):
        self.logger.debug("Write BswOsTaskExecutionEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-OS-TASK-EXECUTION-EVENT")
        self.writeBswScheduleEvent(child_element, event)

    def writeBswDataReceivedEvent(self, element: ET.Element, event: BswDataReceivedEvent):
        self.logger.debug("Write BswDataReceivedEvent <%s>" % event.getShortName())
        # Read the Inherit BswScheduleEvent
        child_element = ET.SubElement(element, "BSW-DATA-RECEIVED-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "DATA-REF", event.getDataRef())

    def writeBswOperationInvokedEvent(self, element: ET.Element, event: BswOperationInvokedEvent):
        self.logger.debug("Write BswOperationInvokedEvent <%s>" % event.getShortName())
        # Read the Inherit BswScheduleEvent
        child_element = ET.SubElement(element, "BSW-OPERATION-INVOKED-EVENT")
        self.writeBswEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "ENTRY-REF", event.getEntryRef())

    def writeBswModeManagerErrorEvent(self, element: ET.Element, event: BswModeManagerErrorEvent):
        self.logger.debug("Write BswModeManagerErrorEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-MODE-MANAGER-ERROR-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", event.getModeGroupRef())

    def writeBswAsynchronousServerCallReturnsEvent(self, element: ET.Element, event: BswAsynchronousServerCallReturnsEvent):
        self.logger.debug("Write BswAsynchronousServerCallReturnsEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeBswApiOptions(self, element: ET.Element, options: BswApiOptions):
        self.writeARObject(element, options)
        self.setChildElementOptionalBooleanValue(element, "ENABLE-TAKE-ADDRESS", options.getEnableTakeAddress())

    def writeBswDataReceptionPolicy(self, element: ET.Element, policy: BswDataReceptionPolicy):
        self.writeBswApiOptions(element, policy)
        self.setChildElementOptionalRefType(element, "RECEIVED-DATA-REF", policy.getReceivedDataRef())
        self.writeVariationPoint(element, policy.getVariationPoint())

    def writeBswQueuedDataReceptionPolicy(self, element: ET.Element, policy: BswQueuedDataReceptionPolicy):
        child_element = ET.SubElement(element, "BSW-QUEUED-DATA-RECEPTION-POLICY")
        self.writeBswDataReceptionPolicy(child_element, policy)
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, policy.getQueueLength()))

    def writeBswPerInstanceMemoryPolicy(self, element: ET.Element, policy: BswPerInstanceMemoryPolicy):
        child_element = ET.SubElement(element, "BSW-PER-INSTANCE-MEMORY-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "AR-TYPED-PER-INSTANCE-MEMORY-REF", policy.getArTypedPerInstanceMemoryRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehaviorBswPerInstanceMemoryPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getBswPerInstanceMemoryPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "BSW-PER-INSTANCE-MEMORY-POLICYS")
            for policy in policies:
                if isinstance(policy, BswPerInstanceMemoryPolicy):
                    self.writeBswPerInstanceMemoryPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Per Instance Memory Policies <%s>" % type(policy))

    def writeBswClientPolicy(self, element: ET.Element, policy: BswClientPolicy):
        child_element = ET.SubElement(element, "BSW-CLIENT-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "REQUIRED-CLIENT-SERVER-ENTRY-REF", policy.getRequiredClientServerEntryRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehaviorClientPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getClientPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "CLIENT-POLICYS")
            for policy in policies:
                if isinstance(policy, BswClientPolicy):
                    self.writeBswClientPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Client Policies <%s>" % type(policy))

    def writeBswInternalTriggeringPointPolicy(self, element: ET.Element, policy: BswInternalTriggeringPointPolicy):
        child_element = ET.SubElement(element, "BSW-INTERNAL-TRIGGERING-POINT-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "BSW-INTERNAL-TRIGGERING-POINT-REF", policy.getBswInternalTriggeringPointRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehaviorInternalTriggeringPointPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getInternalTriggeringPointPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGERING-POINT-POLICYS")
            for policy in policies:
                if isinstance(policy, BswInternalTriggeringPointPolicy):
                    self.writeBswInternalTriggeringPointPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Internal Triggering Point Policies <%s>" % type(policy))

    def writeBswParameterPolicy(self, element: ET.Element, policy: BswParameterPolicy):
        child_element = ET.SubElement(element, "BSW-PARAMETER-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "PER-INSTANCE-PARAMETER-REF", policy.getPerInstanceParameterRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehaviorParameterPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getParameterPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "PARAMETER-POLICYS")
            for policy in policies:
                if isinstance(policy, BswParameterPolicy):
                    self.writeBswParameterPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Parameter Policies <%s>" % type(policy))

    def writeBswReleasedTriggerPolicy(self, element: ET.Element, policy: BswReleasedTriggerPolicy):
        child_element = ET.SubElement(element, "BSW-RELEASED-TRIGGER-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "RELEASED-TRIGGER-REF", policy.getReleasedTriggerRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehaviorReleasedTriggerPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getReleasedTriggerPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "RELEASED-TRIGGER-POLICYS")
            for policy in policies:
                if isinstance(policy, BswReleasedTriggerPolicy):
                    self.writeBswReleasedTriggerPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Released Trigger Policies <%s>" % type(policy))

    def writeBswDataSendPolicy(self, element: ET.Element, policy: BswDataSendPolicy):
        child_element = ET.SubElement(element, "BSW-DATA-SEND-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalRefType(child_element, "PROVIDED-DATA-REF", policy.getProvidedDataRef())
        self.setChildElementOptionalRefType(child_element, "PROVIEDE-DATA-REF", policy.getProviedeDataRef())
        self.writeVariationPoint(child_element, policy.getVariationPoint())

    def writeBswInternalBehaviorDataSendPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getSendPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "SEND-POLICYS")
            for policy in policies:
                if isinstance(policy, BswDataSendPolicy):
                    self.writeBswDataSendPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Data Send Policies <%s>" % type(policy))

    def writeBswInternalBehaviorReceptionPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getReceptionPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "RECEPTION-POLICYS")
            for policy in policies:
                if isinstance(policy, BswQueuedDataReceptionPolicy):
                    self.writeBswQueuedDataReceptionPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported Reception Policies <%s>" % type(policy))

    def setBswExclusiveAreaPolicy(self, element: ET.Element, policy: BswExclusiveAreaPolicy):
        child_element = ET.SubElement(element, "BSW-EXCLUSIVE-AREA-POLICY")
        self.writeBswApiOptions(child_element, policy)
        self.setChildElementOptionalLiteral(child_element, "API-PRINCIPLE", policy.getApiPrinciple())
        self.setChildElementOptionalRefType(child_element, "EXCLUSIVE-AREA-REF", policy.getExclusiveAreaRef())
        self.writeVariationPointCapable(child_element, policy)

    def writeBswInternalBehaviorExclusiveAreaPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getExclusiveAreaPolicies()
        if len(policies) > 0:
            policies_tag = ET.SubElement(element, "EXCLUSIVE-AREA-POLICYS")
            for policy in policies:
                if isinstance(policy, BswExclusiveAreaPolicy):
                    self.setBswExclusiveAreaPolicy(policies_tag, policy)
                else:
                    self.notImplemented("Unsupported ExclusiveAreaPolicy <%s>" % type(policy))

    def writeBswInternalBehaviorDistinguishedPartitions(self, element: ET.Element, behavior: BswInternalBehavior):
        partitions = behavior.getDistinguishedPartitions()
        if len(partitions) > 0:
            partitions_tag = ET.SubElement(element, "DISTINGUISHED-PARTITIONS")
            for partition in partitions:
                if isinstance(partition, BswDistinguishedPartition):
                    child = ET.SubElement(partitions_tag, "BSW-DISTINGUISHED-PARTITION")
                    self.writeBswDistinguishedPartition(child, partition)
                else:
                    self.notImplemented("Unsupported Distinguished Partition <%s>" % type(partition))

    def writeBswDistinguishedPartition(self, element: ET.Element, partition: BswDistinguishedPartition):
        self.writeReferrable(element, partition)
        self.writeVariationPointCapable(element, partition)

    def writeBswModuleDescriptionProvidedDatas(self, element: ET.Element, desc: BswModuleDescription):
        datas = desc.getProvidedDatas()
        if len(datas) > 0:
            child_element = ET.SubElement(element, "PROVIDED-DATAS")
            for data in datas:
                if isinstance(data, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, data)
                else:
                    self.notImplemented("Unsupported Provided Data <%s>" % type(data))

    def writeBswModuleDescriptionRequiredDatas(self, element: ET.Element, desc: BswModuleDescription):
        datas = desc.getRequiredDatas()
        if len(datas) > 0:
            child_element = ET.SubElement(element, "REQUIRED-DATAS")
            for data in datas:
                if isinstance(data, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, data)
                else:
                    self.notImplemented("Unsupported Required Data <%s>" % type(data))

    def writeBswEntryRelationshipSet(self, element: ET.Element, entry_set: BswEntryRelationshipSet):
        child_element = ET.SubElement(element, "BSW-ENTRY-RELATIONSHIP-SET")
        self.writeIdentifiable(child_element, entry_set)
        relationships = entry_set.getBswEntryRelationships()
        if len(relationships) > 0:
            relationships_tag = ET.SubElement(child_element, "BSW-ENTRY-RELATIONSHIPS")
            for relationship in relationships:
                relationship_element = ET.SubElement(relationships_tag, "BSW-ENTRY-RELATIONSHIP")
                self.writeBswEntryRelationship(relationship_element, relationship)

    def writeBswEntryRelationship(self, element: ET.Element, relationship: BswEntryRelationship):
        self.setChildElementOptionalRefType(element, "FROM-REF", relationship.getFromRef())
        self.setChildElementOptionalRefType(element, "TO-REF", relationship.getToRef())
        relationship_type = relationship.getBswEntryRelationshipType()
        if relationship_type is not None:
            type_element = ET.SubElement(element, "BSW-ENTRY-RELATIONSHIP-TYPE")
            type_element.text = relationship_type.getValue()

    def writeBswModuleClientServerEntry(self, element: ET.Element, entry: BswModuleClientServerEntry):
        if entry is not None:
            child_element = ET.SubElement(element, "BSW-MODULE-CLIENT-SERVER-ENTRY")
            self.writeReferrable(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "ENCAPSULATED-ENTRY-REF", entry.getEncapsulatedEntryRef())
            self.setChildElementOptionalBooleanValue(child_element, "IS-REENTRANT", entry.getIsReentrant())
            self.setChildElementOptionalBooleanValue(child_element, "IS-SYNCHRONOUS", entry.getIsSynchronous())
            self.writeVariationPoint(child_element, entry.getVariationPoint())

    def writeBswModuleDescriptionProvidedClientServerEntries(self, element: ET.Element, desc: BswModuleDescription):
        entries = desc.getProvidedClientServerEntries()
        if len(entries) > 0:
            child_element = ET.SubElement(element, "PROVIDED-CLIENT-SERVER-ENTRYS")
            for entry in entries:
                if isinstance(entry, BswModuleClientServerEntry):
                    self.writeBswModuleClientServerEntry(child_element, entry)
                else:
                    self.notImplemented("Unsupported Provided Client Server Entry <%s>" % type(entry))

    def writeBswModuleDescriptionRequiredClientServerEntries(self, element: ET.Element, desc: BswModuleDescription):
        entries = desc.getRequiredClientServerEntries()
        if len(entries) > 0:
            child_element = ET.SubElement(element, "REQUIRED-CLIENT-SERVER-ENTRYS")
            for entry in entries:
                if isinstance(entry, BswModuleClientServerEntry):
                    self.writeBswModuleClientServerEntry(child_element, entry)
                else:
                    self.notImplemented("Unsupported Provided Client Server Entry <%s>" % type(entry))

    def writeBswModuleDescriptionExpectedEntryRefs(self, element: ET.Element, desc: BswModuleDescription):
        refs = desc.getExpectedEntryRefs()
        if len(refs) > 0:
            entries_tag = ET.SubElement(element, "EXPECTED-ENTRYS")
            for ref in refs:
                entry_tag = ET.SubElement(entries_tag, "BSW-MODULE-ENTRY-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(entry_tag, "BSW-MODULE-ENTRY-REF", ref)

    def writeModeDeclarationGroupModeTransition(self, element: ET.Element, parent: ModeDeclarationGroup):
        mode_transitions = parent.getModeTransitions()
        if len(mode_transitions) > 0:
            child_element = ET.SubElement(element, "MODE-TRANSITIONS")
            for mode_transition in mode_transitions:
                transition_el = ET.SubElement(child_element, "MODE-TRANSITION")
                self.writeIdentifiable(transition_el, mode_transition)
                self.setChildElementOptionalRefType(transition_el, "ENTERED-MODE-REF", mode_transition.getEnteredModeRef())
                self.setChildElementOptionalRefType(transition_el, "EXITED-MODE-REF", mode_transition.getExitedModeRef())

    def writeTimingClockItem(self, parent_element: ET.Element, clock):
        if isinstance(clock, TDLETZoneClock):
            child_element = ET.SubElement(parent_element, "TDLET-ZONE-CLOCK")
            self.writeTDLETZoneClock(child_element, clock)
            return
        self.notImplemented("Unsupported timing clock <%s>" % type(clock).__name__)

    def setBusMirrorChannel(self, parent: ET.Element, key: str, channel: Optional[BusMirrorChannel]):
        if channel is not None:
            child_element = ET.SubElement(parent, key)
            self.writeARObject(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "BUS-MIRROR-NETWORK-ID", channel.getBusMirrorNetworkId())
            ref = channel.getChannelRef()
            if ref is not None:
                channels_tag = ET.SubElement(child_element, "CHANNELS")
                conditional_tag = ET.SubElement(channels_tag, "PHYSICAL-CHANNEL-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "PHYSICAL-CHANNEL-REF", ref)

    def writeBusMirrorCanIdRangeMapping(self, element: ET.Element, mapping: BusMirrorCanIdRangeMapping):
        child_element = ET.SubElement(element, "BUS-MIRROR-CAN-ID-RANGE-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setChildElementOptionalPositiveInteger(child_element, "DESTINATION-BASE-ID", mapping.getDestinationBaseId())
        self.setChildElementOptionalPositiveInteger(child_element, "SOURCE-CAN-ID-CODE", mapping.getSourceCanIdCode())
        self.setChildElementOptionalPositiveInteger(child_element, "SOURCE-CAN-ID-MASK", mapping.getSourceCanIdMask())

    def writeBusMirrorCanIdToCanIdMapping(self, element: ET.Element, mapping: BusMirrorCanIdToCanIdMapping):
        child_element = ET.SubElement(element, "BUS-MIRROR-CAN-ID-TO-CAN-ID-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setChildElementOptionalPositiveInteger(child_element, "REMAPPED-CAN-ID", mapping.getRemappedCanId())
        self.setChildElementOptionalRefType(child_element, "SOUCE-CAN-ID-REF", mapping.getSouceCanIdRef())

    def writeBusMirrorLinPidToCanIdMapping(self, element: ET.Element, mapping: BusMirrorLinPidToCanIdMapping):
        child_element = ET.SubElement(element, "BUS-MIRROR-LIN-PID-TO-CAN-ID-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setChildElementOptionalPositiveInteger(child_element, "REMAPPED-CAN-ID", mapping.getRemappedCanId())
        self.setChildElementOptionalRefType(child_element, "SOURCE-LIN-PID-REF", mapping.getSourceLinPidRef())

    def writeBusMirrorChannelMapping(self, element: ET.Element, mapping: BusMirrorChannelMapping):
        self.logger.debug("Write BusMirrorChannelMapping %s" % mapping.getShortName())
        self.writeIdentifiable(element, mapping)
        self.setChildElementOptionalLiteral(element, "MIRRORING-PROTOCOL", mapping.getMirroringProtocol())
        self.setBusMirrorChannel(element, "SOURCE-CHANNEL", mapping.getSourceChannel())
        self.setBusMirrorChannel(element, "TARGET-CHANNEL", mapping.getTargetChannel())
        refs = mapping.getTargetPduTriggeringRefs()
        if len(refs) > 0:
            triggerings_tag = ET.SubElement(element, "TARGET-PDU-TRIGGERINGS")
            for ref in refs:
                child_element = ET.SubElement(triggerings_tag, "PDU-TRIGGERING-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "PDU-TRIGGERING-REF", ref)

    def writeBusMirrorChannelMappingCan(self, element: ET.Element, mapping: BusMirrorChannelMappingCan):
        self.logger.debug("Write BusMirrorChannelMappingCan %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "BUS-MIRROR-CHANNEL-MAPPING-CAN")
        self.writeBusMirrorChannelMapping(child_element, mapping)
        range_mappings = mapping.getCanIdRangeMappings()
        if len(range_mappings) > 0:
            ranges_tag = ET.SubElement(child_element, "CAN-ID-RANGE-MAPPINGS")
            for range_mapping in range_mappings:
                self.writeBusMirrorCanIdRangeMapping(ranges_tag, range_mapping)
        id_mappings = mapping.getCanIdToCanIdMappings()
        if len(id_mappings) > 0:
            ids_tag = ET.SubElement(child_element, "CAN-ID-TO-CAN-ID-MAPPINGS")
            for id_mapping in id_mappings:
                self.writeBusMirrorCanIdToCanIdMapping(ids_tag, id_mapping)
        lin_mappings = mapping.getLinPidToCanIdMappings()
        if len(lin_mappings) > 0:
            lins_tag = ET.SubElement(child_element, "LIN-PID-TO-CAN-ID-MAPPINGS")
            for lin_mapping in lin_mappings:
                self.writeBusMirrorLinPidToCanIdMapping(lins_tag, lin_mapping)
        self.setChildElementOptionalPositiveInteger(child_element, "MIRROR-SOURCE-LIN-TO-CAN-RANGE-BASE-ID", mapping.getMirrorSourceLinToCanRangeBaseId())
        self.setChildElementOptionalPositiveInteger(child_element, "MIRROR-STATUS-CAN-ID", mapping.getMirrorStatusCanId())

    def writeBusMirrorChannelMappingFlexray(self, element: ET.Element, mapping: BusMirrorChannelMappingFlexray):
        self.logger.debug("Write BusMirrorChannelMappingFlexray %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "BUS-MIRROR-CHANNEL-MAPPING-FLEXRAY")
        self.writeBusMirrorChannelMapping(child_element, mapping)
        self.setChildElementOptionalTimeValue(child_element, "TRANSMISSION-DEADLINE", mapping.getTransmissionDeadline())

    def writeBusMirrorChannelMappingIp(self, element: ET.Element, mapping: BusMirrorChannelMappingIp):
        self.logger.debug("Write BusMirrorChannelMappingIp %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "BUS-MIRROR-CHANNEL-MAPPING-IP")
        self.writeBusMirrorChannelMapping(child_element, mapping)
        self.setChildElementOptionalTimeValue(child_element, "TRANSMISSION-DEADLINE", mapping.getTransmissionDeadline())

    def writeBusMirrorChannelMappingUserDefined(self, element: ET.Element, mapping: BusMirrorChannelMappingUserDefined):
        self.logger.debug("Write BusMirrorChannelMappingUserDefined %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "BUS-MIRROR-CHANNEL-MAPPING-USER-DEFINED")
        self.writeBusMirrorChannelMapping(child_element, mapping)
        self.setChildElementOptionalTimeValue(child_element, "TRANSMISSION-DEADLINE", mapping.getTransmissionDeadline())

    def writeTDCpSoftwareClusterMapping(self, element: ET.Element, mapping: TDCpSoftwareClusterMapping):
        child_element = ET.SubElement(element, "TD-CP-SOFTWARE-CLUSTER-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "PROVIDER-REF", mapping.getProviderRef())
        refs = mapping.getRequestorRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "REQUESTOR-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "REQUESTOR-REF", ref)
        self.setChildElementOptionalRefType(child_element, "TIMING-DESCRIPTION-REF", mapping.getTimingDescriptionRef())
        self.writeVariationPointCapable(child_element, mapping)

    def writeTDCpSoftwareClusterResourceMapping(self, element: ET.Element, mapping: TDCpSoftwareClusterResourceMapping):
        child_element = ET.SubElement(element, "TD-CP-SOFTWARE-CLUSTER-RESOURCE-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "RESOURCE-REF", mapping.getResourceRef())
        self.setChildElementOptionalRefType(child_element, "TIMING-DESCRIPTION-REF", mapping.getTimingDescriptionRef())
        self.writeVariationPointCapable(child_element, mapping)

    def writeTDCpSoftwareClusterMappingSet(self, element: ET.Element, mapping_set: TDCpSoftwareClusterMappingSet):
        child_element = ET.SubElement(element, "TD-CP-SOFTWARE-CLUSTER-MAPPING-SET")
        self.writeIdentifiable(child_element, mapping_set)
        resource_mappings = mapping_set.getTdCpSoftwareClusterResourceToTdMappings()
        if len(resource_mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "TD-CP-SOFTWARE-CLUSTER-RESOURCE-TO-TD-MAPPINGS")
            for resource_mapping in resource_mappings:
                self.writeTDCpSoftwareClusterResourceMapping(mappings_tag, resource_mapping)
        cluster_mappings = mapping_set.getTdCpSoftwareClusterToTdMappings()
        if len(cluster_mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "TD-CP-SOFTWARE-CLUSTER-TO-TD-MAPPINGS")
            for cluster_mapping in cluster_mappings:
                self.writeTDCpSoftwareClusterMapping(mappings_tag, cluster_mapping)

    def writeBswCompositionTiming(self, element: ET.Element, timing: BswCompositionTiming):
        self.logger.debug("writeBswCompositionTiming %s" % timing.getShortName())
        child_element = ET.SubElement(element, "BSW-COMPOSITION-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        refs = timing.getImplementationRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "IMPLEMENTATION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "IMPLEMENTATION-REF", ref)

    def writeJ1939NmNode(self, element: ET.Element, nm_node: J1939NmNode):
        self.logger.debug("write J1939NmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalLiteral(child_element, "ADDRESS-CONFIGURATION-CAPABILITY", nm_node.getAddressConfigurationCapability())
        self.setJ1939NodeName(child_element, "NODE-NAME", nm_node.getNodeName())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeJ1939NmCluster(self, element: ET.Element, cluster: J1939NmCluster):
        self.logger.debug("Write J1939NmCluster <%s>" % cluster.getShortName())
        child_element = ET.SubElement(element, "J-1939-NM-CLUSTER")
        self.writeNmCluster(child_element, cluster)
        self.setChildElementOptionalBooleanValue(child_element, "ADDRESS-CLAIM-ENABLED", cluster.getAddressClaimEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "USES-DYNAMIC-ADDRESSING", cluster.getUsesDynamicAddressing())
        self.writeVariationPointCapable(child_element, cluster)

    def writeUdpNmEcu(self, element: ET.Element, ecu: UdpNmEcu):
        if ecu is not None:
            child_element = ET.SubElement(element, "UDP-NM-ECU")
            self.setChildElementOptionalBooleanValue(child_element, "NM-SYNCHRONIZATION-POINT-ENABLED", ecu.getNmSynchronizationPointEnabled())

    def writeFlexrayNmEcu(self, element: ET.Element, ecu: FlexrayNmEcu):
        if ecu is not None:
            child_element = ET.SubElement(element, "FLEXRAY-NM-ECU")
            self.setChildElementOptionalBooleanValue(child_element, "NM-HW-VOTE-ENABLED", ecu.getNmHwVoteEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "NM-MAIN-FUNCTION-ACROSS-FR-CYCLE", ecu.getNmMainFunctionAcrossFrCycle())

    def writeCanNmEcu(self, element: ET.Element, ecu: CanNmEcu):
        if ecu is not None:
            child_element = ET.SubElement(element, "CAN-NM-ECU")
            self.writeARObject(child_element, ecu)

    def writeJ1939NmEcu(self, element: ET.Element, ecu: J1939NmEcu):
        if ecu is not None:
            ET.SubElement(element, "J-1939-NM-ECU")

    def writeBusDependentNmEcus(self, element: ET.Element, nm_ecu: NmEcu):
        dependent_nm_ecus = nm_ecu.getBusDependentNmEcus()
        if len(dependent_nm_ecus) > 0:
            child_element = ET.SubElement(element, "BUS-DEPENDENT-NM-ECUS")
            for dependent_nm_ecu in dependent_nm_ecus:
                if isinstance(dependent_nm_ecu, UdpNmEcu):
                    self.writeUdpNmEcu(child_element, dependent_nm_ecu)
                elif isinstance(dependent_nm_ecu, CanNmEcu):
                    self.writeCanNmEcu(child_element, dependent_nm_ecu)
                elif isinstance(dependent_nm_ecu, FlexrayNmEcu):
                    self.writeFlexrayNmEcu(child_element, dependent_nm_ecu)
                elif isinstance(dependent_nm_ecu, J1939NmEcu):
                    self.writeJ1939NmEcu(child_element, dependent_nm_ecu)
                else:
                    self.notImplemented("Unsupported BusDependentNmEcu <%s>" % type(dependent_nm_ecu))

    def writeSoftwareClusterDoipDiagnosticAddress(self, element: ET.Element, address: SoftwareClusterDoipDiagnosticAddress):
        child_element = ET.SubElement(element, "SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS")
        self.writeARObject(child_element, address)
        self.setChildElementOptionalPositiveInteger(child_element, "DIAGNOSTIC-ADDRESS", address.getDiagnosticAddress())

    def writeSignalBasedMethodToISignalTriggeringMapping(self, element: ET.Element, mapping: SignalBasedMethodToISignalTriggeringMapping):
        self.logger.debug("Write SignalBasedMethodToISignalTriggeringMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CALL-SIGNAL-TRIGGERING-REF", mapping.getCallSignalTriggeringRef())
        self.setChildElementOptionalRefType(child_element, "METHOD-REF", mapping.getMethodRef())
        self.setChildElementOptionalRefType(child_element, "RETURN-SIGNAL-TRIGGERING-REF", mapping.getReturnSignalTriggeringRef())

    def writeSerializationTechnology(self, element: ET.Element, tech: SerializationTechnology):
        self.logger.debug("Write SerializationTechnology <%s>" % tech.getShortName())
        child_element = ET.SubElement(element, "SERIALIZATION-TECHNOLOGY")
        self.writeARElement(child_element, tech)
        self.setChildElementOptionalString(child_element, "PROTOCOL", tech.getProtocol())
        self.setChildElementOptionalString(child_element, "VERSION", tech.getVersion())

    def writeJ1939DcmIPdu(self, element: ET.Element, pdu: J1939DcmIPdu):
        self.logger.debug("Write J1939DcmIPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "J-1939-DCM-I-PDU")
        self.writeIPdu(child_element, pdu)
        self.setChildElementOptionalPositiveInteger(child_element, "DIAGNOSTIC-MESSAGE-TYPE", cast(Integer, pdu.getDiagnosticMessageType()))

    def setSecureCommunicationProps(self, element: ET.Element, key: str, props: Optional[SecureCommunicationProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            self.setChildElementOptionalPositiveInteger(child_element, "AUTH-DATA-FRESHNESS-LENGTH", cast(Integer, props.getAuthDataFreshnessLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "AUTH-DATA-FRESHNESS-START-POSITION", cast(Integer, props.getAuthDataFreshnessStartPosition()))  # noqa E501
            self.setChildElementOptionalPositiveInteger(child_element, "AUTHENTICATION-BUILD-ATTEMPTS", cast(Integer, props.getAuthenticationBuildAttempts()))
            self.setChildElementOptionalPositiveInteger(child_element, "AUTHENTICATION-RETRIES", cast(Integer, props.getAuthenticationRetries()))
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID", cast(Integer, props.getDataId()))
            self.setChildElementOptionalPositiveInteger(child_element, "FRESHNESS-VALUE-ID", cast(Integer, props.getFreshnessValueId()))
            self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-LINK-LENGTH", cast(Integer, props.getMessageLinkLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-LINK-POSITION", cast(Integer, props.getMessageLinkPosition()))
            self.setChildElementOptionalPositiveInteger(child_element, "SECONDARY-FRESHNESS-VALUE-ID", cast(Integer, props.getSecondaryFreshnessValueId()))
            self.setChildElementOptionalPositiveInteger(child_element, "SECURED-AREA-LENGTH", cast(Integer, props.getSecuredAreaLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "SECURED-AREA-OFFSET", cast(Integer, props.getSecuredAreaOffset()))

    def writeSecuredIPdu(self, element: ET.Element, i_pdu: SecuredIPdu):
        self.logger.debug("Write SecuredIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "SECURED-I-PDU")
        self.writeIPdu(child_element, i_pdu)
        self.setChildElementOptionalRefType(child_element, "AUTHENTICATION-PROPS-REF", i_pdu.getAuthenticationPropsRef())
        self.setChildElementOptionalBooleanValue(child_element, "DYNAMIC-RUNTIME-LENGTH-HANDLING", i_pdu.getDynamicRuntimeLengthHandling())
        self.setChildElementOptionalRefType(child_element, "FRESHNESS-PROPS-REF", i_pdu.getFreshnessPropsRef())
        self.setChildElementOptionalRefType(child_element, "PAYLOAD-REF", i_pdu.getPayloadRef())
        self.setSecureCommunicationProps(child_element, "SECURE-COMMUNICATION-PROPS", i_pdu.getSecureCommunicationProps())
        self.setChildElementOptionalBooleanValue(child_element, "USE-AS-CRYPTOGRAPHIC-I-PDU", i_pdu.getUseAsCryptographicIPdu())
        self.setChildElementOptionalLiteral(child_element, "USE-SECURED-PDU-HEADER", i_pdu.getUseSecuredPduHeader())

    def writeContainerIPdu(self, element: ET.Element, i_pdu: ContainerIPdu):
        self.logger.debug("Write ContainerIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "CONTAINER-I-PDU")
        self.writeIPdu(child_element, i_pdu)
        props = i_pdu.getContainedIPduTriggeringProps()
        if len(props) > 0:
            props_tag = ET.SubElement(child_element, "CONTAINED-I-PDU-TRIGGERING-PROPSS")
            for contained_props in props:
                if isinstance(contained_props, ContainedIPduProps):
                    self.writeContainedIPduProps(props_tag, contained_props)
                else:
                    self.notImplemented("Unsupported ContainedIPduProps <%s>" % type(contained_props))
        refs = i_pdu.getContainedPduTriggeringRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "CONTAINED-PDU-TRIGGERING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTAINED-PDU-TRIGGERING-REF", ref)
        self.setChildElementOptionalTimeValue(child_element, "CONTAINER-TIMEOUT", i_pdu.getContainerTimeout())
        self.setChildElementOptionalLiteral(child_element, "CONTAINER-TRIGGER", i_pdu.getContainerTrigger())
        self.setChildElementOptionalLiteral(child_element, "HEADER-TYPE", i_pdu.getHeaderType())
        self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-RX-CONTAINER-QUEUE-SIZE", cast(Integer, i_pdu.getMinimumRxContainerQueueSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-TX-CONTAINER-QUEUE-SIZE", cast(Integer, i_pdu.getMinimumTxContainerQueueSize()))
        self.setChildElementOptionalLiteral(child_element, "RX-ACCEPT-CONTAINED-I-PDU", i_pdu.getRxAcceptContainedIPdu())
        self.setChildElementOptionalPositiveInteger(child_element, "THRESHOLD-SIZE", cast(Integer, i_pdu.getThresholdSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "UNUSED-BIT-PATTERN", cast(Integer, i_pdu.getUnusedBitPattern()))

    def writeTpConnection(self, element: ET.Element, connection: TpConnection):
        self.writeARObject(element, connection)
        ident = connection.getIdent()
        if ident is not None:
            child_element = ET.SubElement(element, "IDENT")
            self.writeReferrable(child_element, ident)

    def writeJ1939TpConnectionTpPgs(self, element: ET.Element, connection: J1939TpConnection):
        tp_pgs = connection.getTpPgs()
        if len(tp_pgs) > 0:
            child_element = ET.SubElement(element, "TP-PGS")
            for tp_pg in tp_pgs:
                if isinstance(tp_pg, J1939TpPg):
                    self.writeJ1939TpPg(child_element, tp_pg)
                else:
                    self.notImplemented("Unsupported TpPg <%s>" % type(tp_pg))

    def writeJ1939TpPg(self, element: ET.Element, tp_pg: J1939TpPg):
        if tp_pg is not None:
            child_element = ET.SubElement(element, "J-1939-TP-PG")
            self.writeARObject(child_element, tp_pg)
            self.setChildElementOptionalRefType(child_element, "DIRECT-PDU-REF", tp_pg.getDirectPduRef())
            self.setChildElementOptionalIntegerValue(child_element, "PGN", tp_pg.getPgn())
            self.setChildElementOptionalBooleanValue(child_element, "REQUESTABLE", tp_pg.getRequestable())
            sdu_refs = tp_pg.getSduRefs()
            if len(sdu_refs) > 0:
                sdu_refs_element = ET.SubElement(child_element, "SDU-REFS")
                for ref in sdu_refs:
                    self.setChildElementOptionalRefType(sdu_refs_element, "SDU-REF", ref)

    def writeEthTpConnection(self, element: ET.Element, connection: EthTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "ETH-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            tp_sdu_refs = connection.getTpSduRefs()
            if len(tp_sdu_refs) > 0:
                sdus_element = ET.SubElement(child_element, "TP-SDU-REFS")
                for ref in tp_sdu_refs:
                    self.setChildElementOptionalRefType(sdus_element, "TP-SDU-REF", ref)

    def writeEthTpConfigTpConnections(self, element: ET.Element, config: EthTpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, EthTpConnection):
                    self.writeEthTpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeEthTpConfig(self, element: ET.Element, config: EthTpConfig):
        self.logger.debug("Write EthTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "ETH-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeEthTpConfigTpConnections(child_element, config)

    def writeSomeipTpChannel(self, element: ET.Element, channel: SomeipTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "SOMEIP-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "BURST-SIZE", cast(Integer, channel.getBurstSize()))
            self.setChildElementOptionalTimeValue(child_element, "RX-TIMEOUT-TIME", channel.getRxTimeoutTime())
            self.setChildElementOptionalTimeValue(child_element, "SEPARATION-TIME", channel.getSeparationTime())

    def writeSomeipTpConfigTpChannels(self, element: ET.Element, config: SomeipTpConfig):
        channels = config.getTpChannels()
        if len(channels) > 0:
            child_element = ET.SubElement(element, "TP-CHANNELS")
            for channel in channels:
                if isinstance(channel, SomeipTpChannel):
                    self.writeSomeipTpChannel(child_element, channel)
                else:
                    self.notImplemented("Unsupported TpChannel <%s>" % type(channel))

    def writeSomeipTpConnection(self, element: ET.Element, connection: SomeipTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "SOMEIP-TP-CONNECTION")
            self.writeARObject(child_element, connection)
            self.setChildElementOptionalRefType(child_element, "TP-CHANNEL-REF", connection.getTpChannelRef())
            self.setChildElementOptionalRefType(child_element, "TP-SDU-REF", connection.getTpSduRef())
            self.setChildElementOptionalRefType(child_element, "TRANSPORT-PDU-REF", connection.getTransportPduRef())

    def writeSomeipTpConfigTpConnections(self, element: ET.Element, config: SomeipTpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, SomeipTpConnection):
                    self.writeSomeipTpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeSomeipTpConfig(self, element: ET.Element, config: SomeipTpConfig):
        self.logger.debug("Write SomeipTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeSomeipTpConfigTpChannels(child_element, config)
        self.writeSomeipTpConfigTpConnections(child_element, config)

    def writeIEEE1722TpConfigTpConnectionRefs(self, element: ET.Element, config: IEEE1722TpConfig):
        refs = config.getTpConnectionRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for ref in refs:
                conditional_element = ET.SubElement(child_element, "IEEE-1722-TP-CONNECTION-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "IEEE-1722-TP-CONNECTION-REF", ref)

    def writeIEEE1722TpConfig(self, element: ET.Element, config: IEEE1722TpConfig):
        self.logger.debug("Write IEEE1722TpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeIEEE1722TpConfigTpConnectionRefs(child_element, config)

    def writeIEEE1722TpConnection(self, element: ET.Element, connection: IEEE1722TpConnection):
        self.writeIdentifiable(element, connection)
        self.setChildElementOptionalMacAddressString(element, "DESTINATION-MAC-ADDRESS", connection.getDestinationMacAddress())
        self.setChildElementOptionalMacAddressString(element, "MAC-ADDRESS-STREAM-ID", connection.getMacAddressStreamId())
        self.setChildElementOptionalRefType(element, "PDU-REF", connection.getPduRef())
        self.setChildElementOptionalPositiveInteger(element, "UNIQUE-STREAM-ID", cast(Integer, connection.getUniqueStreamId()))
        self.setChildElementOptionalPositiveInteger(element, "VERSION", cast(Integer, connection.getVersion()))
        self.setChildElementOptionalPositiveInteger(element, "VLAN-PRIORITY", cast(Integer, connection.getVlanPriority()))

    def writeIEEE1722TpAvConnection(self, element: ET.Element, connection: IEEE1722TpAvConnection):
        self.writeIEEE1722TpConnection(element, connection)
        self.setChildElementOptionalTimeValue(element, "MAX-TRANSIT-TIME", connection.getMaxTransitTime())
        refs = connection.getSduRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "SDU-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "SDU-REF", ref)

    def writeIEEE1722TpCrfConnection(self, element: ET.Element, connection: IEEE1722TpCrfConnection):
        self.logger.debug("Write IEEE1722TpCrfConnection <%s>" % connection.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-CRF-CONNECTION")
        self.writeIEEE1722TpAvConnection(child_element, connection)
        self.setChildElementOptionalPositiveInteger(child_element, "BASE-FREQUENCY", cast(Integer, connection.getBaseFrequency()))
        crf_pull = connection.getCrfPull()
        if crf_pull is not None:
            crf_pull_element = ET.SubElement(child_element, "CRF-PULL")
            crf_pull_element.text = crf_pull.getValue()
        crf_type = connection.getCrfType()
        if crf_type is not None:
            crf_type_element = ET.SubElement(child_element, "CRF-TYPE")
            crf_type_element.text = crf_type.getValue()
        self.setChildElementOptionalBooleanValue(child_element, "FRAME-SYNC-ENABLED", connection.getFrameSyncEnabled())
        self.setChildElementOptionalPositiveInteger(child_element, "TIMESTAMP-INTERVAL", cast(Integer, connection.getTimestampInterval()))

    def writeIEEE1722TpAafConnection(self, element: ET.Element, connection: IEEE1722TpAafConnection):
        self.logger.debug("Write IEEE1722TpAafConnection <%s>" % connection.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-AAF-CONNECTION")
        self.writeIEEE1722TpAvConnection(child_element, connection)
        aes3_data_type = connection.getAafAes3DataType()
        if aes3_data_type is not None:
            aes3_data_type_element = ET.SubElement(child_element, "AAF-AES-3-DATA-TYPE")
            aes3_data_type_element.text = aes3_data_type.getValue()
        aaf_format = connection.getAafFormat()
        if aaf_format is not None:
            aaf_format_element = ET.SubElement(child_element, "AAF-FORMAT")
            aaf_format_element.text = aaf_format.getValue()
        aaf_nominal_rate = connection.getAafNominalRate()
        if aaf_nominal_rate is not None:
            aaf_nominal_rate_element = ET.SubElement(child_element, "AAF-NOMINAL-RATE")
            aaf_nominal_rate_element.text = aaf_nominal_rate.getValue()
        self.setChildElementOptionalPositiveInteger(child_element, "AES-3-DATA-TYPE-H", cast(Integer, connection.getAes3DataTypeH()))
        self.setChildElementOptionalPositiveInteger(child_element, "AES-3-DATA-TYPE-L", cast(Integer, connection.getAes3DataTypeL()))
        self.setChildElementOptionalPositiveInteger(child_element, "CHANNELS-PER-FRAME", cast(Integer, connection.getChannelsPerFrame()))
        self.setChildElementOptionalPositiveInteger(child_element, "EVENT-DEFAULT-VALUE", cast(Integer, connection.getEventDefaultValue()))
        self.setChildElementOptionalPositiveInteger(child_element, "PCM-BIT-DEPTH", cast(Integer, connection.getPcmBitDepth()))
        self.setChildElementOptionalBooleanValue(child_element, "SPARSE-TIMESTAMP-ENABLED", connection.getSparseTimestampEnabled())
        self.setChildElementOptionalPositiveInteger(child_element, "STREAMS-PER-FRAME", cast(Integer, connection.getStreamsPerFrame()))

    def writeIEEE1722TpIidcConnection(self, element: ET.Element, connection: IEEE1722TpIidcConnection):
        self.logger.debug("Write IEEE1722TpIidcConnection <%s>" % connection.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-IIDC-CONNECTION")
        self.writeIEEE1722TpAvConnection(child_element, connection)
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-CHANNEL", cast(Integer, connection.getIidcChannel()))
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-DATA-BLOCK-SIZE", cast(Integer, connection.getIidcDataBlockSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-FRACTION-NUMBER", cast(Integer, connection.getIidcFractionNumber()))
        self.setChildElementOptionalBooleanValue(child_element, "IIDC-SOURCE-PACKET-HEADER", connection.getIidcSourcePacketHeader())
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-STREAM-FORMAT", cast(Integer, connection.getIidcStreamFormat()))
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-SY", cast(Integer, connection.getIidcSy()))
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-T-CODE", cast(Integer, connection.getIidcTCode()))
        self.setChildElementOptionalPositiveInteger(child_element, "IIDC-TAG", cast(Integer, connection.getIidcTag()))

    def writeIEEE1722TpRvfConnection(self, element: ET.Element, connection: IEEE1722TpRvfConnection):
        self.logger.debug("Write IEEE1722TpRvfConnection <%s>" % connection.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-RVF-CONNECTION")
        self.writeIEEE1722TpAvConnection(child_element, connection)
        self.setChildElementOptionalPositiveInteger(child_element, "RVF-ACTIVE-PIXELS", cast(Integer, connection.getRvfActivePixels()))
        rvf_color_space = connection.getRvfColorSpace()
        if rvf_color_space is not None:
            rvf_color_space_element = ET.SubElement(child_element, "RVF-COLOR-SPACE")
            rvf_color_space_element.text = rvf_color_space.getValue()
        self.setChildElementOptionalPositiveInteger(child_element, "RVF-EVENT-DEFAULT", cast(Integer, connection.getRvfEventDefault()))
        rvf_frame_rate = connection.getRvfFrameRate()
        if rvf_frame_rate is not None:
            rvf_frame_rate_element = ET.SubElement(child_element, "RVF-FRAME-RATE")
            rvf_frame_rate_element.text = rvf_frame_rate.getValue()
        self.setChildElementOptionalBooleanValue(child_element, "RVF-INTERLACED", connection.getRvfInterlaced())
        rvf_pixel_depth = connection.getRvfPixelDepth()
        if rvf_pixel_depth is not None:
            rvf_pixel_depth_element = ET.SubElement(child_element, "RVF-PIXEL-DEPTH")
            rvf_pixel_depth_element.text = rvf_pixel_depth.getValue()
        rvf_pixel_format = connection.getRvfPixelFormat()
        if rvf_pixel_format is not None:
            rvf_pixel_format_element = ET.SubElement(child_element, "RVF-PIXEL-FORMAT")
            rvf_pixel_format_element.text = rvf_pixel_format.getValue()
        self.setChildElementOptionalPositiveInteger(child_element, "RVF-TOTAL-LINES", cast(Integer, connection.getRvfTotalLines()))

    def writeIEEE1722TpAcfBus(self, element: ET.Element, bus: IEEE1722TpAcfBus):
        self.writeIdentifiable(element, bus, write_variation_point=False)
        parts = bus.getAcfParts()
        if len(parts) > 0:
            parts_element = ET.SubElement(element, "ACF-PARTS")
            for part in parts:
                if isinstance(part, IEEE1722TpAcfCanPart):
                    self.writeIEEE1722TpAcfCanPart(parts_element, part)
                elif isinstance(part, IEEE1722TpAcfLinPart):
                    self.writeIEEE1722TpAcfLinPart(parts_element, part)
                else:
                    self.notImplemented("Unsupported ACF Bus Part <%s>" % type(part))
        self.setChildElementOptionalPositiveInteger(element, "BUS-ID", cast(Integer, bus.getBusId()))
        self.writeVariationPointCapable(element, bus)

    def writeIEEE1722TpAcfBusPart(self, element: ET.Element, part: IEEE1722TpAcfBusPart):
        self.writeIdentifiable(element, part, write_variation_point=False)
        collection_trigger = part.getCollectionTrigger()
        if collection_trigger is not None:
            collection_trigger_element = ET.SubElement(element, "COLLECTION-TRIGGER")
            collection_trigger_element.text = collection_trigger.getValue()
        self.writeVariationPointCapable(element, part)

    def writeIEEE1722TpAcfCanPart(self, element: ET.Element, part: IEEE1722TpAcfCanPart):
        child_element = ET.SubElement(element, "IEEE-1722-TP-ACF-CAN-PART")
        self.writeIEEE1722TpAcfBusPart(child_element, part)
        can_addressing_mode = part.getCanAddressingMode()
        if can_addressing_mode is not None:
            can_addressing_mode_element = ET.SubElement(child_element, "CAN-ADDRESSING-MODE")
            can_addressing_mode_element.text = can_addressing_mode.getValue()
        self.setChildElementOptionalBooleanValue(child_element, "CAN-BIT-RATE-SWITCH", part.getCanBitRateSwitch())
        can_frame_tx_behavior = part.getCanFrameTxBehavior()
        if can_frame_tx_behavior is not None:
            can_frame_tx_behavior_element = ET.SubElement(child_element, "CAN-FRAME-TX-BEHAVIOR")
            can_frame_tx_behavior_element.text = can_frame_tx_behavior.getValue()
        self.setChildElementOptionalPositiveInteger(child_element, "CAN-IDENTIFIER", cast(Integer, part.getCanIdentifier()))
        self.setChildElementOptionalPositiveInteger(child_element, "CAN-IDENTIFIER-MASK", cast(Integer, part.getCanIdentifierMask()))
        self.setRxIdentifierRange(child_element, "CAN-IDENTIFIER-RANGE", part.getCanIdentifierRange())
        self.setChildElementOptionalRefType(child_element, "SDU-REF", part.getSduRef())

    def writeIEEE1722TpAcfLinPart(self, element: ET.Element, part: IEEE1722TpAcfLinPart):
        child_element = ET.SubElement(element, "IEEE-1722-TP-ACF-LIN-PART")
        self.writeIEEE1722TpAcfBusPart(child_element, part)
        self.setChildElementOptionalPositiveInteger(child_element, "LIN-IDENTIFIER", cast(Integer, part.getLinIdentifier()))
        self.setChildElementOptionalRefType(child_element, "SDU-REF", part.getSduRef())

    def writeIEEE1722TpAcfCan(self, element: ET.Element, bus: IEEE1722TpAcfCan):
        child_element = ET.SubElement(element, "IEEE-1722-TP-ACF-CAN")
        self.writeIEEE1722TpAcfBus(child_element, bus)
        message_type = bus.getMessageType()
        if message_type is not None:
            message_type_element = ET.SubElement(child_element, "MESSAGE-TYPE")
            message_type_element.text = message_type.getValue()

    def writeIEEE1722TpAcfLin(self, element: ET.Element, bus: IEEE1722TpAcfLin):
        child_element = ET.SubElement(element, "IEEE-1722-TP-ACF-LIN")
        self.writeIEEE1722TpAcfBus(child_element, bus)
        self.setChildElementOptionalPositiveInteger(child_element, "BASE-FREQUENCY", cast(Integer, bus.getBaseFrequency()))
        self.setChildElementOptionalBooleanValue(child_element, "FRAME-SYNC-ENABLED", bus.getFrameSyncEnabled())
        self.setChildElementOptionalPositiveInteger(child_element, "TIMESTAMP-INTERVAL", cast(Integer, bus.getTimestampInterval()))

    def writeIEEE1722TpAcfConnection(self, element: ET.Element, connection: IEEE1722TpAcfConnection):
        self.logger.debug("Write IEEE1722TpAcfConnection <%s>" % connection.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-ACF-CONNECTION")
        self.writeIEEE1722TpConnection(child_element, connection)
        buses = connection.getAcfTransportedBuses()
        if len(buses) > 0:
            buses_element = ET.SubElement(child_element, "ACF-TRANSPORTED-BUSS")
            for bus in buses:
                if isinstance(bus, IEEE1722TpAcfCan):
                    self.writeIEEE1722TpAcfCan(buses_element, bus)
                elif isinstance(bus, IEEE1722TpAcfLin):
                    self.writeIEEE1722TpAcfLin(buses_element, bus)
                else:
                    self.notImplemented("Unsupported ACF Transported Bus <%s>" % type(bus))
        self.setChildElementOptionalPositiveInteger(child_element, "COLLECTION-THRESHOLD", cast(Integer, connection.getCollectionThreshold()))
        self.setChildElementOptionalTimeValue(child_element, "COLLECTION-TIMEOUT", connection.getCollectionTimeout())
        self.setChildElementOptionalBooleanValue(child_element, "MIXED-BUS-TYPE-COLLECTION", connection.getMixedBusTypeCollection())

    def writeTriggerIPduSendCondition(self, element: ET.Element, condition: TriggerIPduSendCondition):
        child_element = ET.SubElement(element, "TRIGGER-I-PDU-SEND-CONDITION")
        self.writeARObject(child_element, condition)
        refs = condition.getModeDeclarationRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "MODE-DECLARATION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "MODE-DECLARATION-REF", ref)

    def writePhysicalChannelManagedPhysicalChannelRefs(self, element, channel):
        refs = channel.getManagedPhysicalChannelRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "MANAGED-PHYSICAL-CHANNEL-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "MANAGED-PHYSICAL-CHANNEL-REF", ref)

    def setIpv4Configuration(self, element: ET.Element, configuration: Ipv4Configuration):
        if configuration is not None:
            child_element = ET.SubElement(element, "IPV-4-CONFIGURATION")
            self.setChildElementOptionalPositiveInteger(child_element, "ASSIGNMENT-PRIORITY", cast(Integer, configuration.getAssignmentPriority()))
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-GATEWAY", configuration.getDefaultGateway())
            addresses = configuration.getDnsServerAddresses()
            if len(addresses) > 0:
                dns_element = ET.SubElement(child_element, "DNS-SERVER-ADDRESSES")
                for address in addresses:
                    self.setChildElementOptionalLiteral(dns_element, "DNS-SERVER-ADDRESS", address)
            self.setChildElementOptionalLiteral(child_element, "IP-ADDRESS-KEEP-BEHAVIOR", configuration.getIpAddressKeepBehavior())
            self.setChildElementOptionalLiteral(child_element, "IPV-4-ADDRESS", configuration.getIpv4Address())
            self.setChildElementOptionalLiteral(child_element, "IPV-4-ADDRESS-SOURCE", configuration.getIpv4AddressSource())
            self.setChildElementOptionalLiteral(child_element, "NETWORK-MASK", configuration.getNetworkMask())
            self.setChildElementOptionalPositiveInteger(child_element, "TTL", cast(Integer, configuration.getTtl()))

    def setIpv6Configuration(self, element: ET.Element, configuration: Ipv6Configuration):
        if configuration is not None:
            child_element = ET.SubElement(element, "IPV-6-CONFIGURATION")
            self.writeARObject(child_element, configuration)
            self.setChildElementOptionalPositiveInteger(child_element, "ASSIGNMENT-PRIORITY", cast(Integer, configuration.getAssignmentPriority()))
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-ROUTER", configuration.getDefaultRouter())
            addresses = configuration.getDnsServerAddresses()
            if len(addresses) > 0:
                dns_element = ET.SubElement(child_element, "DNS-SERVER-ADDRESSES")
                for address in addresses:
                    self.setChildElementOptionalLiteral(dns_element, "DNS-SERVER-ADDRESS", address)
            self.setChildElementOptionalBooleanValue(child_element, "ENABLE-ANYCAST", configuration.getEnableAnycast())
            self.setChildElementOptionalPositiveInteger(child_element, "HOP-COUNT", cast(Integer, configuration.getHopCount()))
            self.setChildElementOptionalLiteral(child_element, "IP-ADDRESS-KEEP-BEHAVIOR", configuration.getIpAddressKeepBehavior())
            self.setChildElementOptionalPositiveInteger(child_element, "IP-ADDRESS-PREFIX-LENGTH", cast(Integer, configuration.getIpAddressPrefixLength()))
            self.setChildElementOptionalLiteral(child_element, "IPV-6-ADDRESS", configuration.getIpv6Address())
            self.setChildElementOptionalLiteral(child_element, "IPV-6-ADDRESS-SOURCE", configuration.getIpv6AddressSource())

    def writeNetworkEndPointNetworkEndPointAddresses(self, element: ET.Element, addresses: List[NetworkEndpointAddress]):
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "NETWORK-ENDPOINT-ADDRESSES")
            for address in addresses:
                if isinstance(address, Ipv4Configuration):
                    self.setIpv4Configuration(child_element, address)
                elif isinstance(address, Ipv6Configuration):
                    self.setIpv6Configuration(child_element, address)
                elif isinstance(address, MacMulticastConfiguration):
                    config_element = ET.SubElement(child_element, "MAC-MULTICAST-CONFIGURATION")
                    self.writeARObject(config_element, address)
                    self.setChildElementOptionalRefType(config_element, "MAC-MULTICAST-GROUP-REF", address.getMacMulticastGroupRef())
                else:
                    self.notImplemented("Unsupported Network EndPoint Address <%s>" % type(address))

    def setDoIpEntity(self, element: ET.Element, key: str, entity: Optional[DoIpEntity]):
        if entity is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, entity)
            self.setChildElementOptionalLiteral(child_element, "DO-IP-ENTITY-ROLE", entity.getDoIpEntityRole())

    def setTimeSynchronization(self, element: ET.Element, key: str, sync: Optional[TimeSynchronization]):
        if sync is not None:
            child_element = ET.SubElement(element, key)
            client = sync.getTimeSyncClient()
            if client is not None:
                client_element = ET.SubElement(child_element, "TIME-SYNC-CLIENT")
                self.writeTimeSyncClientConfigurationOrderedMasters(client_element, client)
                self.setChildElementOptionalLiteral(client_element, "TIME-SYNC-TECHNOLOGY", client.getTimeSyncTechnology())
            server = sync.getTimeSyncServer()
            if server is not None:
                server_element = ET.SubElement(child_element, "TIME-SYNC-SERVER")
                self.writeReferrable(server_element, server)
                self.setChildElementOptionalPositiveInteger(server_element, "PRIORITY", cast(Integer, server.getPriority()))
                self.setChildElementOptionalTimeValue(server_element, "SYNC-INTERVAL", server.getSyncInterval())
                self.setChildElementOptionalString(server_element, "TIME-SYNC-SERVER-IDENTIFIER", server.getTimeSyncServerIdentifier())
                self.setChildElementOptionalLiteral(server_element, "TIME-SYNC-TECHNOLOGY", server.getTimeSyncTechnology())

    def writeTimeSyncClientConfigurationOrderedMasters(self, element: ET.Element, client: TimeSyncClientConfiguration):
        masters = client.getOrderedMasters()
        if len(masters) > 0:
            list_element = ET.SubElement(element, "ORDERED-MASTER-LIST")
            for master in masters:
                if master is not None:
                    master_element = ET.SubElement(list_element, "ORDERED-MASTER")
                    self.writeARObject(master_element, master)
                    self.setChildElementOptionalPositiveInteger(master_element, "INDEX", cast(Integer, master.getIndex()))
                    self.setChildElementOptionalRefType(master_element, "TIME-SYNC-SERVER-REF", master.getTimeSyncServerRef())

    def setInfrastructureServices(self, element: ET.Element, key: str, services: Optional[InfrastructureServices]):
        if services is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, services)
            self.setDoIpEntity(child_element, "DO-IP-ENTITY", services.getDoIpEntity())
            self.setTimeSynchronization(child_element, "TIME-SYNCHRONIZATION", services.getTimeSynchronization())

    def writeNetworkEndPoint(self, element: ET.Element, end_point: NetworkEndpoint):
        self.logger.debug("Set NetworkEndpoint %s" % end_point.getShortName())
        child_element = ET.SubElement(element, "NETWORK-ENDPOINT")
        self.writeIdentifiable(child_element, end_point)
        self.setChildElementOptionalString(child_element, "FULLY-QUALIFIED-DOMAIN-NAME", end_point.getFullyQualifiedDomainName())
        self.setInfrastructureServices(child_element, "INFRASTRUCTURE-SERVICES", end_point.getInfrastructureServices())
        ip_sec_config = end_point.getIpSecConfig()
        if ip_sec_config is not None and (ip_sec_config.getIpSecConfigPropsRef() is not None or len(ip_sec_config.getIPSecRules()) > 0):
            self.writeIPSecConfig(child_element, ip_sec_config)
        self.writeNetworkEndPointNetworkEndPointAddresses(child_element, end_point.getNetworkEndpointAddresses())
        self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, end_point.getPriority()))

    def writeEthernetPhysicalChannelNetworkEndPoints(self, element: ET.Element, end_points: List[NetworkEndpoint]):
        if len(end_points) > 0:
            child_element = ET.SubElement(element, "NETWORK-ENDPOINTS")
            for end_point in end_points:
                self.writeNetworkEndPoint(child_element, end_point)

    def writeSocketConnectionBundleConnections(self, element: ET.Element, bundle: SocketConnectionBundle):
        connections = bundle.getBundledConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "BUNDLED-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, SocketConnection):
                    self.setSocketConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported Bundled Connection <%s>" % type(connection))

    def writeSocketConnectionBundle(self, element: ET.Element, bundle: SocketConnectionBundle):
        if bundle is not None:
            child_element = ET.SubElement(element, "SOCKET-CONNECTION-BUNDLE")
            self.writeReferrable(child_element, bundle)
            self.writeSocketConnectionBundleConnections(child_element, bundle)
            self.setChildElementOptionalPositiveInteger(child_element, "DIFFERENTIATED-SERVICE-FIELD", cast(Integer, bundle.getDifferentiatedServiceField()))
            self.setChildElementOptionalPositiveInteger(child_element, "FLOW-LABEL", cast(Integer, bundle.getFlowLabel()))
            self.setChildElementOptionalBooleanValue(child_element, "PATH-MTU-DISCOVERY-ENABLED", bundle.getPathMtuDiscoveryEnabled())
            self.setSocketConnectionPdus(child_element, "PDUS", bundle.getPdus())
            self.setChildElementOptionalRefType(child_element, "SERVER-PORT-REF", bundle.getServerPortRef())
            self.setChildElementOptionalLiteral(child_element, "UDP-CHECKSUM-HANDLING", bundle.getUdpChecksumHandling())
            self.writeVariationPointCapable(child_element, bundle)

    def writeTcpOptionFilterSet(self, element: ET.Element, tcp_option_filter_set: TcpOptionFilterSet):
        self.logger.debug("Write TcpOptionFilterSet <%s>" % tcp_option_filter_set.getShortName())
        child_element = ET.SubElement(element, "TCP-OPTION-FILTER-SET")
        self.writeIdentifiable(child_element, tcp_option_filter_set)
        tcp_filter_lists = tcp_option_filter_set.getTcpOptionFilterLists()
        if len(tcp_filter_lists) > 0:
            lists_element = ET.SubElement(child_element, "TCP-OPTION-FILTER-LISTS")
            for tcp_filter_list in tcp_filter_lists:
                if isinstance(tcp_filter_list, TcpOptionFilterList):
                    self.writeTcpOptionFilterList(lists_element, tcp_filter_list)
                else:
                    self.notImplemented("Unsupported TcpOptionFilterList <%s>" % type(tcp_filter_list))

    def writeTcpOptionFilterList(self, element: ET.Element, tcp_filter_list: TcpOptionFilterList):
        child_element = ET.SubElement(element, "TCP-OPTION-FILTER-LIST")
        self.writeIdentifiable(child_element, tcp_filter_list)
        allowed_tcp_options = tcp_filter_list.getAllowedTcpOptions()
        if len(allowed_tcp_options) > 0:
            options_element = ET.SubElement(child_element, "ALLOWED-TCP-OPTIONS")
            for option in allowed_tcp_options:
                self.setChildElementOptionalPositiveInteger(options_element, "ALLOWED-TCP-OPTION", cast(Integer, option))

    def writeIPv6ExtHeaderFilterSet(self, element: ET.Element, ipv6_ext_header_filter_set: IPv6ExtHeaderFilterSet):
        self.logger.debug("Write IPv6ExtHeaderFilterSet <%s>" % ipv6_ext_header_filter_set.getShortName())
        child_element = ET.SubElement(element, "I-PV-6-EXT-HEADER-FILTER-SET")
        self.writeIdentifiable(child_element, ipv6_ext_header_filter_set)
        filter_lists = ipv6_ext_header_filter_set.getExtHeaderFilterLists()
        if len(filter_lists) > 0:
            lists_element = ET.SubElement(child_element, "EXT-HEADER-FILTER-LISTS")
            for filter_list in filter_lists:
                if isinstance(filter_list, IPv6ExtHeaderFilterList):
                    self.writeIPv6ExtHeaderFilterList(lists_element, filter_list)
                else:
                    self.notImplemented("Unsupported IPv6ExtHeaderFilterList <%s>" % type(filter_list))

    def writeIPv6ExtHeaderFilterList(self, element: ET.Element, ipv6_ext_header_filter_list: IPv6ExtHeaderFilterList):
        child_element = ET.SubElement(element, "I-PV-6-EXT-HEADER-FILTER-LIST")
        self.writeIdentifiable(child_element, ipv6_ext_header_filter_list)
        allowed_ipv6_ext_headers = ipv6_ext_header_filter_list.getAllowedIPv6ExtHeaders()
        if len(allowed_ipv6_ext_headers) > 0:
            headers_element = ET.SubElement(child_element, "ALLOWED-I-PV-6-EXT-HEADERS")
            for value in allowed_ipv6_ext_headers:
                self.setChildElementOptionalPositiveInteger(headers_element, "ALLOWED-I-PV-6-EXT-HEADER", cast(Integer, value))

    def writeSoAdConfigConnectionBundles(self, element: ET.Element, config: SoAdConfig):
        bundles = config.getConnectionBundles()
        if len(bundles) > 0:
            child_element = ET.SubElement(element, "CONNECTION-BUNDLES")
            for bundle in bundles:
                if isinstance(bundle, SocketConnectionBundle):
                    self.writeSocketConnectionBundle(child_element, bundle)
                else:
                    self.notImplemented("Unsupported Connection Bundle <%s>" % type(bundle))

    def setTpPort(self, element: ET.Element, key: str, port: Optional[TpPort]):
        if port is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, port)
            self.setChildElementOptionalBooleanValue(child_element, "DYNAMICALLY-ASSIGNED", port.getDynamicallyAssigned())
            self.setChildElementOptionalPositiveInteger(child_element, "PORT-NUMBER", cast(Integer, port.getPortNumber()))

    def writeUdpTp(self, element: ET.Element, tp: UdpTp):
        child_element = ET.SubElement(element, "UDP-TP")
        self.writeARObject(child_element, tp)
        self.setTpPort(child_element, "UDP-TP-PORT", tp.getUdpTpPort())

    def writeTcpTpContent(self, element: ET.Element, tp: TcpTp):
        self.writeARObject(element, tp)
        self.setChildElementOptionalTimeValue(element, "KEEP-ALIVE-INTERVAL", tp.getKeepAliveInterval())
        self.setChildElementOptionalPositiveInteger(element, "KEEP-ALIVE-PROBES-MAX", cast(Integer, tp.getKeepAliveProbesMax()))
        self.setChildElementOptionalTimeValue(element, "KEEP-ALIVE-TIME", tp.getKeepAliveTime())
        self.setChildElementOptionalBooleanValue(element, "KEEP-ALIVES", tp.getKeepAlives())
        self.setChildElementOptionalLiteral(element, "NAGLES-ALGORITHM", cast(ARLiteral, tp.getNaglesAlgorithm()))
        self.setChildElementOptionalPositiveInteger(element, "RECEIVE-WINDOW-MIN", cast(Integer, tp.getReceiveWindowMin()))
        self.setChildElementOptionalTimeValue(element, "TCP-RETRANSMISSION-TIMEOUT", tp.getTcpRetransmissionTimeout())
        self.setTpPort(element, "TCP-TP-PORT", tp.getTcpTpPort())

    def writeTcpTp(self, element: ET.Element, tp: TcpTp):
        child_element = ET.SubElement(element, "TCP-TP")
        self.writeTcpTpContent(child_element, tp)

    def writeGenericTp(self, element: ET.Element, tp: GenericTp):
        child_element = ET.SubElement(element, "GENERIC-TP")
        self.writeARObject(child_element, tp)
        self.setChildElementOptionalLiteral(child_element, "TP-ADDRESS", tp.getTpAddress())
        self.setChildElementOptionalLiteral(child_element, "TP-TECHNOLOGY", tp.getTpTechnology())

    def writeRtpTp(self, element: ET.Element, tp: RtpTp):
        child_element = ET.SubElement(element, "RTP-TP")
        self.writeARObject(child_element, tp)
        self.setChildElementOptionalPositiveInteger(child_element, "SSRC", cast(Integer, tp.getSsrc()))
        config = tp.getTcpUdpConfig()
        if config is not None:
            config_element = ET.SubElement(child_element, "TCP-UDP-CONFIG")
            if isinstance(config, UdpTp):
                self.writeUdpTp(config_element, config)
            elif isinstance(config, TcpTp):
                self.writeTcpTp(config_element, config)
            else:
                self.notImplemented("Unsupported RtpTp tcpUdpConfig <%s>" % type(config))

    def writeIeee1722Tp(self, element: ET.Element, tp: Ieee1722Tp):
        child_element = ET.SubElement(element, "IEEE-1722-TP")
        self.writeARObject(child_element, tp)
        self.setChildElementOptionalTimeValue(child_element, "RELATIVE-REPRESENTATION-TIME", tp.getRelativeRepresentationTime())
        self.setChildElementOptionalPositiveInteger(child_element, "STREAM-IDENTIFIER", cast(Integer, tp.getStreamIdentifier()))
        self.setChildElementOptionalPositiveInteger(child_element, "SUB-TYPE", cast(Integer, tp.getSubType()))
        self.setChildElementOptionalPositiveInteger(child_element, "VERSION", cast(Integer, tp.getVersion()))

    def writeHttpTp(self, element: ET.Element, tp: HttpTp):
        child_element = ET.SubElement(element, "HTTP-TP")
        self.writeARObject(child_element, tp)
        self.setChildElementOptionalLiteral(child_element, "CONTENT-TYPE", tp.getContentType())
        self.setChildElementOptionalLiteral(child_element, "PROTOCOL-VERSION", tp.getProtocolVersion())
        self.setChildElementOptionalLiteral(child_element, "REQUEST-METHOD", tp.getRequestMethod())
        config = tp.getTcpTpConfig()
        if config is not None:
            config_element = ET.SubElement(child_element, "TCP-TP-CONFIG")
            self.writeTcpTpContent(config_element, config)
        self.setChildElementOptionalUriString(child_element, "URI", tp.getUri())

    def writeTransportProtocolConfiguration(self, element: ET.Element, configuration: Optional[TransportProtocolConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, "TP-CONFIGURATION")
            if isinstance(configuration, UdpTp):
                self.writeUdpTp(child_element, configuration)
            elif isinstance(configuration, TcpTp):
                self.writeTcpTp(child_element, configuration)
            elif isinstance(configuration, GenericTp):
                self.writeGenericTp(child_element, configuration)
            elif isinstance(configuration, RtpTp):
                self.writeRtpTp(child_element, configuration)
            elif isinstance(configuration, Ieee1722Tp):
                self.writeIeee1722Tp(child_element, configuration)
            elif isinstance(configuration, HttpTp):
                self.writeHttpTp(child_element, configuration)
            else:
                self.notImplemented("Unsupported TransportProtocolConfiguration <%s>" % type(configuration))

        return configuration

    def writeConsumedEventGroupRoutingGroupRefs(self, element: ET.Element, group: ConsumedEventGroup):
        refs = group.getRoutingGroupRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ROUTING-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "ROUTING-GROUP-REF", ref)

    def setRequestResponseDelay(self, element: ET.Element, key: str, delay: Optional[RequestResponseDelay]):
        if delay is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, delay)
            self.setChildElementOptionalTimeValue(child_element, "MAX-VALUE", delay.getMaxValue())
            self.setChildElementOptionalTimeValue(child_element, "MIN-VALUE", delay.getMinValue())

    def setSdClientConfig(self, element: ET.Element, key: str, config: Optional[SdClientConfig]):
        if config is not None:
            child_element = ET.SubElement(element, key)

            self.setTagWithOptionalValues(child_element, "CAPABILITY-RECORDS", config.getCapabilityRecords())
            self.setChildElementOptionalPositiveInteger(child_element, "CLIENT-SERVICE-MAJOR-VERSION", cast(Integer, config.getClientServiceMajorVersion()))
            self.setChildElementOptionalPositiveInteger(child_element, "CLIENT-SERVICE-MINOR-VERSION", cast(Integer, config.getClientServiceMinorVersion()))
            self.setInitialSdDelayConfig(child_element, "INITIAL-FIND-BEHAVIOR", config.getInitialFindBehavior())
            self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())
            self.setChildElementOptionalPositiveInteger(child_element, "TTL", cast(Integer, config.getTtl()))

    def writeConsumedEventGroup(self, element: ET.Element, group: ConsumedEventGroup):
        if group is not None:
            child_element = ET.SubElement(element, "CONSUMED-EVENT-GROUP")
            self.writeIdentifiable(child_element, group)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-ENDPOINT-REF", group.getApplicationEndpointRef())
            self.setChildElementOptionalBooleanValue(child_element, "AUTO-REQUIRE", group.getAutoRequire())
            self.setChildElementOptionalPositiveInteger(child_element, "EVENT-GROUP-IDENTIFIER", cast(Integer, group.getEventGroupIdentifier()))
            refs = group.getEventMulticastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "EVENT-MULTICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            groups = group.getPduActivationRoutingGroups()
            if len(groups) > 0:
                wrapper = ET.SubElement(child_element, "PDU-ACTIVATION-ROUTING-GROUPS")
                for activation_group in groups:
                    self.setPduActivationRoutingGroup(wrapper, activation_group)
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, group.getPriority()))
            self.writeConsumedEventGroupRoutingGroupRefs(child_element, group)
            self.setSdClientConfig(child_element, "SD-CLIENT-CONFIG", group.getSdClientConfig())
            sd_client_timer_config_ref = group.getSdClientTimerConfigRef()
            if sd_client_timer_config_ref is not None:
                wrapper = ET.SubElement(child_element, "SD-CLIENT-TIMER-CONFIGS")
                cond_tag = ET.SubElement(wrapper, "SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG-REF", sd_client_timer_config_ref)

    def writeConsumedServiceInstanceConsumedEventGroups(self, element: ET.Element, instance: ConsumedServiceInstance):
        groups = instance.getConsumedEventGroups()
        if len(groups) > 0:
            child_element = ET.SubElement(element, "CONSUMED-EVENT-GROUPS")
            for group in groups:
                if isinstance(group, ConsumedEventGroup):
                    self.writeConsumedEventGroup(child_element, group)
                else:
                    self.notImplemented("Unsupported ConsumedEventGroups <%s>" % type(group))

    def setSomeipServiceVersions(self, element: ET.Element, key: str, versions: List[SomeipServiceVersion]):
        if versions:
            wrapper = ET.SubElement(element, key)
            for version in versions:
                child_element = ET.SubElement(wrapper, "SOMEIP-SERVICE-VERSION")
                self.setChildElementOptionalPositiveInteger(child_element, "MAJOR-VERSION", cast(Integer, version.getMajorVersion()))
                self.setChildElementOptionalPositiveInteger(child_element, "MINOR-VERSION", cast(Integer, version.getMinorVersion()))

    def writeAbstractServiceInstance(self, element: ET.Element, instance: AbstractServiceInstance):
        if instance is not None:
            self.writeIdentifiable(element, instance)
            self.setTagWithOptionalValues(element, "CAPABILITY-RECORDS", instance.getCapabilityRecords())
            self.setChildElementOptionalPositiveInteger(element, "MAJOR-VERSION", cast(Integer, instance.getMajorVersion()))
            self.writeAbstractServiceInstanceMethodActivationRoutingGroups(element, instance)
            refs = instance.getRoutingGroupRefs()
            if len(refs) > 0:
                routing_groups_element = ET.SubElement(element, "ROUTING-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(routing_groups_element, "ROUTING-GROUP-REF", ref)

    def writeAbstractServiceInstanceMethodActivationRoutingGroups(self, element: ET.Element, instance: AbstractServiceInstance):
        group = instance.getMethodActivationRoutingGroup()
        if group is not None:
            wrapper = ET.SubElement(element, "METHOD-ACTIVATION-ROUTING-GROUPS")
            self.setPduActivationRoutingGroup(wrapper, group)

    def writeConsumedProvidedServiceInstanceGroup(self, element: ET.Element, group: ConsumedProvidedServiceInstanceGroup):
        if group is not None:
            child_element = ET.SubElement(element, "CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP")
            self.writeIdentifiable(child_element, group)
            refs = group.getConsumedServiceInstanceRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "CONSUMED-SERVICE-INSTANCES")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "CONSUMED-SERVICE-INSTANCE-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "CONSUMED-SERVICE-INSTANCE-REF", ref)
            refs = group.getProvidedServiceInstanceRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "PROVIDED-SERVICE-INSTANCES")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "PROVIDED-SERVICE-INSTANCE-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "PROVIDED-SERVICE-INSTANCE-REF", ref)

    def writeConsumedServiceInstance(self, element: ET.Element, instance: ConsumedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "CONSUMED-SERVICE-INSTANCE")
            self.writeAbstractServiceInstance(child_element, instance)
            refs = instance.getAllowedServiceProviderRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "ALLOWED-SERVICE-PROVIDERS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "NETWORK-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "NETWORK-ENDPOINT-REF", ref)
            self.setChildElementOptionalBooleanValue(child_element, "AUTO-REQUIRE", instance.getAutoRequire())
            self.setSomeipServiceVersions(child_element, "BLOCKLISTED-VERSIONS", instance.getBlocklistedVersions())
            self.writeConsumedServiceInstanceConsumedEventGroups(child_element, instance)
            event_multicast_subscription_address_ref = instance.getEventMulticastSubscriptionAddressRef()
            if event_multicast_subscription_address_ref is not None:
                wrapper = ET.SubElement(child_element, "EVENT-MULTICAST-SUBSCRIPTION-ADDRESSS")
                cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", event_multicast_subscription_address_ref)
            self.setChildElementOptionalLiteral(child_element, "INSTANCE-IDENTIFIER", instance.getInstanceIdentifier())
            refs = instance.getLocalUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "LOCAL-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.setChildElementOptionalLiteral(child_element, "MINOR-VERSION", instance.getMinorVersion())
            self.setChildElementOptionalRefType(child_element, "PROVIDED-SERVICE-INSTANCE-REF", instance.getProvidedServiceInstanceRef())
            refs = instance.getRemoteUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "REMOTE-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.setSdClientConfig(child_element, "SD-CLIENT-CONFIG", instance.getSdClientConfig())
            sd_client_timer_config_ref = instance.getSdClientTimerConfigRef()
            if sd_client_timer_config_ref is not None:
                wrapper = ET.SubElement(child_element, "SD-CLIENT-TIMER-CONFIGS")
                cond_tag = ET.SubElement(wrapper, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG-REF", sd_client_timer_config_ref)
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-IDENTIFIER", instance.getServiceIdentifier())
            self.setChildElementOptionalLiteral(child_element, "VERSION-DRIVEN-FIND-BEHAVIOR", instance.getVersionDrivenFindBehavior())

    def writeSocketAddressApplicationEndpointConsumedServiceInstances(self, element: ET.Element, end_point: ApplicationEndpoint):
        instances = end_point.getConsumedServiceInstances()
        if len(instances) > 0:
            child_element = ET.SubElement(element, "CONSUMED-SERVICE-INSTANCES")
            for instance in instances:
                if isinstance(instance, ConsumedServiceInstance):
                    self.writeConsumedServiceInstance(child_element, instance)
                else:
                    self.notImplemented("Unsupported ConsumedServiceInstances <%s>" % type(instance))

    def setInitialSdDelayConfig(self, element: ET.Element, key: str, config: Optional[InitialSdDelayConfig]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.setChildElementOptionalTimeValue(child_element, "INITIAL-DELAY-MAX-VALUE", config.getInitialDelayMaxValue())
            self.setChildElementOptionalTimeValue(child_element, "INITIAL-DELAY-MIN-VALUE", config.getInitialDelayMinValue())
            self.setChildElementOptionalTimeValue(child_element, "INITIAL-REPETITIONS-BASE-DELAY", config.getInitialRepetitionsBaseDelay())
            self.setChildElementOptionalPositiveInteger(child_element, "INITIAL-REPETITIONS-MAX", cast(Integer, config.getInitialRepetitionsMax()))

    def setSdServerConfig(self, element: ET.Element, key: str, config: Optional[SdServerConfig]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.setTagWithOptionalValues(child_element, "CAPABILITY-RECORDS", config.getCapabilityRecords())
            self.setInitialSdDelayConfig(child_element, "INITIAL-OFFER-BEHAVIOR", config.getInitialOfferBehavior())
            self.setChildElementOptionalTimeValue(child_element, "OFFER-CYCLIC-DELAY", config.getOfferCyclicDelay())
            self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())
            self.setChildElementOptionalPositiveInteger(child_element, "SERVER-SERVICE-MAJOR-VERSION", cast(Integer, config.getServerServiceMajorVersion()))
            self.setChildElementOptionalPositiveInteger(child_element, "SERVER-SERVICE-MINOR-VERSION", cast(Integer, config.getServerServiceMinorVersion()))
            self.setChildElementOptionalPositiveInteger(child_element, "TTL", cast(Integer, config.getTtl()))

    def setTagWithOptionalValue(self, element: ET.Element, key: str, tag: TagWithOptionalValue):
        if tag is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, tag)
            self.setChildElementOptionalString(child_element, "KEY", tag.getKey())
            self.setChildElementOptionalIntegerValue(child_element, "SEQUENCE-OFFSET", tag.getSequenceOffset())
            self.setChildElementOptionalString(child_element, "VALUE", tag.getValue())

    def setTagWithOptionalValues(self, element: ET.Element, key: str, tags: List[TagWithOptionalValue]):
        if len(tags) > 0:
            wrapper = ET.SubElement(element, key)
            for tag in tags:
                self.setTagWithOptionalValue(wrapper, "TAG-WITH-OPTIONAL-VALUE", tag)

    def writeSomeipSdClientServiceInstanceConfig(self, element: ET.Element, config: SomeipSdClientServiceInstanceConfig):
        self.logger.debug("Write SomeipSdClientServiceInstanceConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setInitialSdDelayConfig(child_element, "INITIAL-FIND-BEHAVIOR", config.getInitialFindBehavior())
        self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, config.getPriority()))
        self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-FIND-TIME-TO-LIVE", cast(Integer, config.getServiceFindTimeToLive()))

    def writeSomeipSdClientEventGroupTimingConfig(self, element: ET.Element, config: SomeipSdClientEventGroupTimingConfig):
        self.logger.debug("Write SomeipSdClientEventGroupTimingConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())
        self.setChildElementOptionalTimeValue(child_element, "SUBSCRIBE-EVENTGROUP-RETRY-DELAY", config.getSubscribeEventgroupRetryDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "SUBSCRIBE-EVENTGROUP-RETRY-MAX", cast(Integer, config.getSubscribeEventgroupRetryMax()))
        self.setChildElementOptionalPositiveInteger(child_element, "TIME-TO-LIVE", cast(Integer, config.getTimeToLive()))

    def writeSomeipSdServerEventGroupTimingConfig(self, element: ET.Element, config: SomeipSdServerEventGroupTimingConfig):
        self.logger.debug("Write SomeipSdServerEventGroupTimingConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-SERVER-EVENT-GROUP-TIMING-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())

    def writeSomeipSdServerServiceInstanceConfig(self, element: ET.Element, config: SomeipSdServerServiceInstanceConfig):
        self.logger.debug("Write SomeipSdServerServiceInstanceConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.setInitialSdDelayConfig(child_element, "INITIAL-OFFER-BEHAVIOR", config.getInitialOfferBehavior())
        self.setChildElementOptionalTimeValue(child_element, "OFFER-CYCLIC-DELAY", config.getOfferCyclicDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, config.getPriority()))
        self.setRequestResponseDelay(child_element, "REQUEST-RESPONSE-DELAY", config.getRequestResponseDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-OFFER-TIME-TO-LIVE", cast(Integer, config.getServiceOfferTimeToLive()))

    def writeEventHandler(self, element: ET.Element, handler: EventHandler):
        if handler is not None:
            child_element = ET.SubElement(element, "EVENT-HANDLER")
            self.writeIdentifiable(child_element, handler)

            refs = handler.getConsumedEventGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "CONSUMED-EVENT-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "CONSUMED-EVENT-GROUP-REF", ref)

            self.setChildElementOptionalPositiveInteger(child_element, "EVENT-GROUP-IDENTIFIER", cast(Integer, handler.getEventGroupIdentifier()))

            event_multicast_address_ref = handler.getEventMulticastAddressRef()
            if event_multicast_address_ref is not None:
                wrapper = ET.SubElement(child_element, "EVENT-MULTICAST-ADDRESSS")
                cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", event_multicast_address_ref)

            self.setChildElementOptionalPositiveInteger(child_element, "MULTICAST-THRESHOLD", cast(Integer, handler.getMulticastThreshold()))

            groups = handler.getPduActivationRoutingGroups()
            if len(groups) > 0:
                groups_tag = ET.SubElement(child_element, "PDU-ACTIVATION-ROUTING-GROUPS")
                for group in groups:
                    self.setPduActivationRoutingGroup(groups_tag, group)

            refs = handler.getRoutingGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "ROUTING-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "ROUTING-GROUP-REF", ref)
            self.setSdServerConfig(child_element, "SD-SERVER-CONFIG", handler.getSdServerConfig())

            sd_server_eg_timing_config_ref = handler.getSdServerEgTimingConfigRef()
            if sd_server_eg_timing_config_ref is not None:
                wrapper = ET.SubElement(child_element, "SD-SERVER-EG-TIMING-CONFIGS")
                cond_tag = ET.SubElement(wrapper, "SOMEIP-SD-SERVER-EVENT-GROUP-TIMING-CONFIG-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SOMEIP-SD-SERVER-EVENT-GROUP-TIMING-CONFIG-REF", sd_server_eg_timing_config_ref)

    def writeProvidedServiceInstanceEventHandlers(self, element: ET.Element, instance: ProvidedServiceInstance):
        handlers = instance.getEventHandlers()
        if len(handlers) > 0:
            child_element = ET.SubElement(element, "EVENT-HANDLERS")
            for handler in handlers:
                if isinstance(handler, EventHandler):
                    self.writeEventHandler(child_element, handler)
                else:
                    self.notImplemented("Unsupported Event Handler <%s>" % type(handler))

    def writeProvidedServiceInstance(self, element: ET.Element, instance: ProvidedServiceInstance):
        if instance is not None:
            child_element = ET.SubElement(element, "PROVIDED-SERVICE-INSTANCE")
            self.writeAbstractServiceInstance(child_element, instance)
            self.writeProvidedServiceInstanceEventHandlers(child_element, instance)
            self.setChildElementOptionalPositiveInteger(child_element, "INSTANCE-IDENTIFIER", instance.getInstanceIdentifier())
            self.setChildElementOptionalPositiveInteger(child_element, "LOAD-BALANCING-PRIORITY", instance.getLoadBalancingPriority())
            self.setChildElementOptionalPositiveInteger(child_element, "LOAD-BALANCING-WEIGHT", instance.getLoadBalancingWeight())
            refs = instance.getLocalUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "LOCAL-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.setChildElementOptionalPositiveInteger(child_element, "MINOR-VERSION", instance.getMinorVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", instance.getPriority())
            refs = instance.getRemoteMulticastSubscriptionAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "REMOTE-MULTICAST-SUBSCRIPTION-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            refs = instance.getRemoteUnicastAddressRefs()
            if len(refs) > 0:
                wrapper = ET.SubElement(child_element, "REMOTE-UNICAST-ADDRESSS")
                for ref in refs:
                    cond_tag = ET.SubElement(wrapper, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(cond_tag, "APPLICATION-ENDPOINT-REF", ref)
            self.setSdServerConfig(child_element, "SD-SERVER-CONFIG", instance.getSdServerConfig())
            timer_config_ref = instance.getSdServerTimerConfigRef()
            if timer_config_ref is not None:
                wrapper = ET.SubElement(child_element, "SD-SERVER-TIMER-CONFIGS")
                cond_tag = ET.SubElement(wrapper, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG-REF", timer_config_ref)
            self.setChildElementOptionalPositiveInteger(child_element, "SERVICE-IDENTIFIER", instance.getServiceIdentifier())

    def writeSocketAddressApplicationEndpointProvidedServiceInstance(self, element: ET.Element, end_point: ApplicationEndpoint):
        instances = end_point.getProvidedServiceInstances()
        if len(instances) > 0:
            child_element = ET.SubElement(element, "PROVIDED-SERVICE-INSTANCES")
            for instance in instances:
                if isinstance(instance, ProvidedServiceInstance):
                    self.writeProvidedServiceInstance(child_element, instance)
                else:
                    self.notImplemented("Unsupported ConsumedServiceInstances <%s>" % type(instance))

    def writeRemotingTechnology(self, element: ET.Element, technology: Optional[RemotingTechnology]):
        if technology is not None:
            child_element = ET.SubElement(element, "REMOTING-TECHNOLOGY")
            self.writeARObject(child_element, technology)
            self.setChildElementOptionalEnumValue(child_element, "NAME", technology.getName())
            self.setChildElementOptionalString(child_element, "VERSION", technology.getVersion())

    def writeSocketAddressApplicationEndpoint(self, element: ET.Element, address: SocketAddress):
        end_point = address.getApplicationEndpoint()
        if end_point is not None:
            child_element = ET.SubElement(element, "APPLICATION-ENDPOINT")
            self.writeIdentifiable(child_element, end_point)
            self.writeSocketAddressApplicationEndpointConsumedServiceInstances(child_element, end_point)
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUMBER-OF-CONNECTIONS", cast(Integer, end_point.getMaxNumberOfConnections()))
            self.setChildElementOptionalRefType(child_element, "NETWORK-ENDPOINT-REF", end_point.getNetworkEndpointRef())
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, end_point.getPriority()))
            self.writeSocketAddressApplicationEndpointProvidedServiceInstance(child_element, end_point)
            self.writeRemotingTechnology(child_element, end_point.getRemotingTechnology())
            self.setChildElementOptionalRefType(child_element, "TLS-CRYPTO-MAPPING-REF", end_point.getTlsCryptoMappingRef())
            self.writeTransportProtocolConfiguration(child_element, end_point.getTpConfiguration())

    def writeSocketAddressMulticastConnectorRefs(self, element: ET.Element, address: SocketAddress):
        refs = address.getMulticastConnectorRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "MULTICAST-CONNECTOR-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "MULTICAST-CONNECTOR-REF", ref)

    def writeEthernetPhysicalChannelVlan(self, element: ET.Element, channel: EthernetPhysicalChannel):
        vlan = channel.getVlan()
        if vlan is not None:
            child_element = ET.SubElement(element, "VLAN")
            self.writeIdentifiable(child_element, vlan)
            self.setChildElementOptionalPositiveInteger(child_element, "VLAN-IDENTIFIER", cast(Integer, vlan.getVlanIdentifier()))

    def writeUserDefinedPhysicalChannel(self, element: ET.Element, channel: UserDefinedPhysicalChannel):
        if channel is not None:
            self.logger.debug("UserDefinedPhysicalChannel %s" % channel.getShortName())
            child_element = ET.SubElement(element, "USER-DEFINED-PHYSICAL-CHANNEL")
            self.writePhysicalChannel(child_element, channel)

    def writeUserDefinedCluster(self, element: ET.Element, cluster: UserDefinedCluster):
        if cluster is not None:
            self.logger.debug("UserDefinedCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "USER-DEFINED-CLUSTER")
            self.writeIdentifiable(child_element, cluster)

            child_element = ET.SubElement(child_element, "USER-DEFINED-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "USER-DEFINED-CLUSTER-CONDITIONAL")
            self.writeCommunicationCluster(child_element, cluster)

    def writeJ1939Cluster(self, element: ET.Element, cluster: J1939Cluster):
        if cluster is not None:
            self.logger.debug("J1939Cluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "J-1939-CLUSTER")
            self.writeIdentifiable(child_element, cluster)

            child_element = ET.SubElement(child_element, "J-1939-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "J-1939-CLUSTER-CONDITIONAL")
            self.writeAbstractCanCluster(child_element, cluster)
            self.setChildElementOptionalPositiveInteger(child_element, "NETWORK-ID", cast(Integer, cluster.getNetworkId()))
            self.setChildElementOptionalBooleanValue(child_element, "REQUEST-2-SUPPORT", cluster.getRequest2Support())
            self.setChildElementOptionalBooleanValue(child_element, "USES-ADDRESS-ARBITRATION", cluster.getUsesAddressArbitration())

    def writeJ1939ControllerApplication(self, element: ET.Element, controller_application: J1939ControllerApplication):
        if controller_application is not None:
            child_element = ET.SubElement(element, "J-1939-CONTROLLER-APPLICATION")
            self.writeIdentifiable(child_element, controller_application)
            self.setChildElementOptionalPositiveInteger(child_element, "FUNCTION-ID", controller_application.getFunctionId())
            self.setComponentInSystemInstanceRef(child_element, "SW-COMPONENT-PROTOTYPE-IREF", controller_application.getSwComponentPrototypeIRef())

    def writeUdpProps(self, element: ET.Element, props: Optional[UdpProps]):
        """Write an R23-11 <UDP-PROPS> element (Table 3.110, p.154): single optional UDP-TTL."""
        if props is not None:
            child_element = ET.SubElement(element, "UDP-PROPS")
            self.setChildElementOptionalPositiveInteger(child_element, "UDP-TTL", cast(Integer, props.getUdpTtl()))

    def writeEthIpProps(self, element: ET.Element, props: EthIpProps):
        """Write an R23-11 <ETH-IP-PROPS> element (Table 3.100, p.146): SHORT-NAME, IPV-4-PROPS, IPV-6-PROPS."""
        if props is not None:
            child_element = ET.SubElement(element, "ETH-IP-PROPS")
            self.writeIdentifiable(child_element, props)
            ipv4Props_value = props.getIpv4Props()
            if ipv4Props_value is not None:
                self.writeIpv4Props(child_element, ipv4Props_value)
            ipv6Props_value = props.getIpv6Props()
            if ipv6Props_value is not None:
                self.writeIpv6Props(child_element, ipv6Props_value)

    def writeIpv4Props(self, element: ET.Element, props: Optional[Ipv4Props]):
        """Write an R23-11 <IPV-4-PROPS> element (Table 3.101, p.146): ARP-PROPS, AUTO-IP-PROPS, FRAGMENTATION-PROPS."""
        if props is not None:
            child_element = ET.SubElement(element, "IPV-4-PROPS")
            self.writeARObject(child_element, props)
            arpProps_value = props.getArpProps()
            if arpProps_value is not None:
                self.writeIpv4ArpProps(child_element, arpProps_value)
            autoIpProps_value = props.getAutoIpProps()
            if autoIpProps_value is not None:
                self.writeIpv4AutoIpProps(child_element, autoIpProps_value)
            fragmentationProps_value = props.getFragmentationProps()
            if fragmentationProps_value is not None:
                self.writeIpv4FragmentationProps(child_element, fragmentationProps_value)

    def writeIpv6Props(self, element: ET.Element, props: Optional[Ipv6Props]):
        """Write an R23-11 <IPV-6-PROPS> element (Table 3.105, p.148): DHCP-PROPS, FRAGMENTATION-PROPS, NDP-PROPS."""
        if props is not None:
            child_element = ET.SubElement(element, "IPV-6-PROPS")
            self.writeARObject(child_element, props)
            dhcpProps_value = props.getDhcpProps()
            if dhcpProps_value is not None:
                self.writeDhcpv6Props(child_element, dhcpProps_value)
            fragmentationProps_value = props.getFragmentationProps()
            if fragmentationProps_value is not None:
                self.writeIpv6FragmentationProps(child_element, fragmentationProps_value)
            ndpProps_value = props.getNdpProps()
            if ndpProps_value is not None:
                self.writeIpv6NdpProps(child_element, ndpProps_value)

    def writeIpv6NdpProps(self, element: ET.Element, props: Optional[Ipv6NdpProps]):
        """Write an R23-11 <NDP-PROPS> element (Table 3.108, p.151): 26 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "NDP-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-NDP-DEFAULT-REACHABLE-TIME", props.getTcpIpNdpDefaultReachableTime())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-NDP-DEFAULT-RETRANS-TIMER", props.getTcpIpNdpDefaultRetransTimer())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-DEFAULT-ROUTER-LIST-SIZE", props.getTcpIpNdpDefaultRouterListSize())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-DEFENSIVE-PROCESSING", props.getTcpIpNdpDefensiveProcessing())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-NDP-DELAY-FIRST-PROBE-TIME-VALUE", props.getTcpIpNdpDelayFirstProbeTimeValue())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-DESTINATION-CACHE-SIZE", props.getTcpIpNdpDestinationCacheSize())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-DYNAMIC-HOP-LIMIT-ENABLED", props.getTcpIpNdpDynamicHopLimitEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-DYNAMIC-MTU-ENABLED", props.getTcpIpNdpDynamicMtuEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-DYNAMIC-REACHABLE-TIME-ENABLED", props.getTcpIpNdpDynamicReachableTimeEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-DYNAMIC-RETRANS-TIME-ENABLED", props.getTcpIpNdpDynamicRetransTimeEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-MAX-RANDOM-FACTOR", props.getTcpIpNdpMaxRandomFactor())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-NDP-MAX-RTR-SOLICITATION-DELAY", props.getTcpIpNdpMaxRtrSolicitationDelay())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-MAX-RTR-SOLICITATIONS", props.getTcpIpNdpMaxRtrSolicitations())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-MIN-RANDOM-FACTOR", props.getTcpIpNdpMinRandomFactor())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-NEIGHBOR-UNREACHABILITY-DETECTION-ENABLED", props.getTcpIpNdpNeighborUnreachabilityDetectionEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-NUM-MULTICAST-SOLICITATIONS", props.getTcpIpNdpNumMulticastSolicitations())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-NUM-UNICAST-SOLICITATIONS", props.getTcpIpNdpNumUnicastSolicitations())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-PACKET-QUEUE-ENABLED", props.getTcpIpNdpPacketQueueEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-PREFIX-LIST-SIZE", props.getTcpIpNdpPrefixListSize())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-RANDOM-REACHABLE-TIME-ENABLED", props.getTcpIpNdpRandomReachableTimeEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-RND-RTR-SOLICITATION-DELAY-ENABLED", props.getTcpIpNdpRndRtrSolicitationDelayEnabled())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-NDP-RTR-SOLICITATION-INTERVAL", props.getTcpIpNdpRtrSolicitationInterval())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-NDP-SLAAC-DAD-NUMBER-OF-TRANSMISSIONS", props.getTcpIpNdpSlaacDadNumberOfTransmissions())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-NDP-SLAAC-DAD-RETRANSMISSION-DELAY", props.getTcpIpNdpSlaacDadRetransmissionDelay())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-SLAAC-DELAY-ENABLED", props.getTcpIpNdpSlaacDelayEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-NDP-SLAAC-OPTIMISTIC-DAD-ENABLED", props.getTcpIpNdpSlaacOptimisticDadEnabled())

    def writeDhcpv6Props(self, element: ET.Element, props: Optional[Dhcpv6Props]):
        """Write an R23-11 <DHCP-PROPS> element (Table 3.107, p.149): 6 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "DHCP-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-DHCP-V-6-CNF-DELAY-MAX", props.getTcpIpDhcpV6CnfDelayMax())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-DHCP-V-6-CNF-DELAY-MIN", props.getTcpIpDhcpV6CnfDelayMin())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-DHCP-V-6-INF-DELAY-MAX", props.getTcpIpDhcpV6InfDelayMax())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-DHCP-V-6-INF-DELAY-MIN", props.getTcpIpDhcpV6InfDelayMin())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-DHCP-V-6-SOL-DELAY-MAX", props.getTcpIpDhcpV6SolDelayMax())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-DHCP-V-6-SOL-DELAY-MIN", props.getTcpIpDhcpV6SolDelayMin())

    def writeIpv6FragmentationProps(self, element: ET.Element, props: Optional[Ipv6FragmentationProps]):
        """Write an R23-11 <FRAGMENTATION-PROPS> element (Table 3.106, p.148): 6 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "FRAGMENTATION-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-REASSEMBLY-BUFFER-COUNT", props.getTcpIpIpReassemblyBufferCount())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-REASSEMBLY-BUFFER-SIZE", props.getTcpIpIpReassemblyBufferSize())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-REASSEMBLY-SEGMENT-COUNT", props.getTcpIpIpReassemblySegmentCount())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-IP-REASSEMBLY-TIMEOUT", props.getTcpIpIpReassemblyTimeout())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-TX-FRAGMENT-BUFFER-COUNT", props.getTcpIpIpTxFragmentBufferCount())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-TX-FRAGMENT-BUFFER-SIZE", props.getTcpIpIpTxFragmentBufferSize())

    def writeIpv4ArpProps(self, element: ET.Element, props: Optional[Ipv4ArpProps]):
        """Write an R23-11 <ARP-PROPS> element (Table 3.102, p.146): 4 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "ARP-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-ARP-NUM-GRATUITOUS-ARP-ON-STARTUP", cast(Integer, props.getTcpIpArpNumGratuitousArpOnStartup()))
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-ARP-PACKET-QUEUE-ENABLED", props.getTcpIpArpPacketQueueEnabled())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-ARP-REQUEST-TIMEOUT", props.getTcpIpArpRequestTimeout())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-ARP-TABLE-ENTRY-TIMEOUT", props.getTcpIpArpTableEntryTimeout())

    def writeIpv4AutoIpProps(self, element: ET.Element, props: Optional[Ipv4AutoIpProps]):
        """Write an R23-11 <AUTO-IP-PROPS> element (Table 3.103, p.147): 1 optional attribute in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "AUTO-IP-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-AUTO-IP-INIT-TIMEOUT", props.getTcpIpAutoIpInitTimeout())

    def writeIpv4FragmentationProps(self, element: ET.Element, props: Optional[Ipv4FragmentationProps]):
        """Write an R23-11 <FRAGMENTATION-PROPS> element (Table 3.104, p.147): 4 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "FRAGMENTATION-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-IP-FRAGMENTATION-RX-ENABLED", props.getTcpIpIpFragmentationRxEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-NUM-FRAGMENTS", props.getTcpIpIpNumFragments())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-IP-NUM-REASS-DGRAMS", props.getTcpIpIpNumReassDgrams())
            self.setChildElementOptionalTimeValue(child_element, "TCP-IP-IP-REASS-TIMEOUT", props.getTcpIpIpReassTimeout())

    def writeEthTcpIpProps(self, element: ET.Element, props: EthTcpIpProps):
        """Write an R23-11 <ETH-TCP-IP-PROPS> element (Table 3.109, p.153): SHORT-NAME, TCP-PROPS, UDP-PROPS."""
        if props is not None:
            child_element = ET.SubElement(element, "ETH-TCP-IP-PROPS")
            self.writeIdentifiable(child_element, props)
            tcpProps_value = props.getTcpProps()
            if tcpProps_value is not None:
                self.writeTcpProps(child_element, tcpProps_value)
            udpProps_value = props.getUdpProps()
            if udpProps_value is not None:
                self.writeUdpProps(child_element, udpProps_value)

    def writeTcpProps(self, element: ET.Element, props: Optional[TcpProps]):
        """Write an R23-11 <TCP-PROPS> element (Table 3.111, p.155): 18 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "TCP-PROPS")
            self.setChildElementOptionalBooleanValue(child_element, "TCP-CONGESTION-AVOIDANCE-ENABLED", props.getTcpCongestionAvoidanceEnabled())
            self.setChildElementOptionalTimeValue(child_element, "TCP-DELAYED-ACK-TIMEOUT", props.getTcpDelayedAckTimeout())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-FAST-RECOVERY-ENABLED", props.getTcpFastRecoveryEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-FAST-RETRANSMIT-ENABLED", props.getTcpFastRetransmitEnabled())
            self.setChildElementOptionalTimeValue(child_element, "TCP-FIN-WAIT2TIMEOUT", props.getTcpFinWait2Timeout())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-KEEP-ALIVE-ENABLED", props.getTcpKeepAliveEnabled())
            self.setChildElementOptionalTimeValue(child_element, "TCP-KEEP-ALIVE-INTERVAL", props.getTcpKeepAliveInterval())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-KEEP-ALIVE-PROBES-MAX", cast(Integer, props.getTcpKeepAliveProbesMax()))
            self.setChildElementOptionalTimeValue(child_element, "TCP-KEEP-ALIVE-TIME", props.getTcpKeepAliveTime())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-MAX-RTX", cast(Integer, props.getTcpMaxRtx()))
            self.setChildElementOptionalTimeValue(child_element, "TCP-MSL", props.getTcpMsl())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-NAGLE-ENABLED", props.getTcpNagleEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-RECEIVE-WINDOW-MAX", cast(Integer, props.getTcpReceiveWindowMax()))
            self.setChildElementOptionalTimeValue(child_element, "TCP-RETRANSMISSION-TIMEOUT", props.getTcpRetransmissionTimeout())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-SLOW-START-ENABLED", props.getTcpSlowStartEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-SYN-MAX-RTX", cast(Integer, props.getTcpSynMaxRtx()))
            self.setChildElementOptionalTimeValue(child_element, "TCP-SYN-RECEIVED-TIMEOUT", props.getTcpSynReceivedTimeout())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-TTL", cast(Integer, props.getTcpTtl()))

    def writeTcpIpIcmpv4Props(self, element: ET.Element, props: Optional[TcpIpIcmpv4Props]):
        """Write an R23-11 <ICMP-V-4-PROPS> element (Table 3.113, p.156): 2 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "ICMP-V-4-PROPS")
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-ICMP-V-4-ECHO-REPLY-ENABLED", props.getTcpIpIcmpV4EchoReplyEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-ICMP-V-4-TTL", cast(Integer, props.getTcpIpIcmpV4Ttl()))

    def writeTcpIpIcmpv6Props(self, element: ET.Element, props: Optional[TcpIpIcmpv6Props]):
        """Write an R23-11 <ICMP-V-6-PROPS> element (Table 3.114, p.157): 5 optional attributes in XSD order."""
        if props is not None:
            child_element = ET.SubElement(element, "ICMP-V-6-PROPS")
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-ICMP-V-6-ECHO-REPLY-AVOID-FRAGMENTATION", props.getTcpIpIcmpV6EchoReplyAvoidFragmentation())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-ICMP-V-6-ECHO-REPLY-ENABLED", props.getTcpIpIcmpV6EchoReplyEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "TCP-IP-ICMP-V-6-HOP-LIMIT", cast(Integer, props.getTcpIpIcmpV6HopLimit()))
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-ICMP-V-6-MSG-DESTINATION-UNREACHABLE-ENABLED", props.getTcpIpIcmpV6MsgDestinationUnreachableEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "TCP-IP-ICMP-V-6-MSG-PARAMETER-PROBLEM-ENABLED", props.getTcpIpIcmpV6MsgParameterProblemEnabled())

    def writeEthernetWakeupSleepOnDatalineConfig(self, element: ET.Element, config: Optional[EthernetWakeupSleepOnDatalineConfig]):
        if config is not None:
            self.writeIdentifiable(element, config)
            self.setChildElementOptionalTimeValue(element, "SLEEP-MODE-EXECUTION-DELAY", config.getSleepModeExecutionDelay())
            self.setChildElementOptionalTimeValue(element, "SLEEP-REPETITION-DELAY-OF-SLEEP-REQUEST", config.getSleepRepetitionDelayOfSleepRequest())
            self.setChildElementOptionalPositiveInteger(element, "SLEEP-REPETITIONS-OF-SLEEP-REQUEST", config.getSleepRepetitionsOfSleepRequest())
            self.setChildElementOptionalBooleanValue(element, "WAKEUP-FORWARD-LOCAL-ENABLED", config.getWakeupForwardLocalEnabled())
            self.setChildElementOptionalBooleanValue(element, "WAKEUP-FORWARD-REMOTE-ENABLED", config.getWakeupForwardRemoteEnabled())
            self.setChildElementOptionalTimeValue(element, "WAKEUP-LOCAL-DETECTION-TIME", config.getWakeupLocalDetectionTime())
            self.setChildElementOptionalTimeValue(element, "WAKEUP-LOCAL-DURATION-TIME", config.getWakeupLocalDurationTime())
            self.setChildElementOptionalBooleanValue(element, "WAKEUP-LOCAL-ENABLED", config.getWakeupLocalEnabled())
            self.setChildElementOptionalBooleanValue(element, "WAKEUP-REMOTE-ENABLED", config.getWakeupRemoteEnabled())
            self.setChildElementOptionalTimeValue(element, "WAKEUP-REPETITION-DELAY-OF-WAKEUP-REQUEST", config.getWakeupRepetitionDelayOfWakeupRequest())
            self.setChildElementOptionalPositiveInteger(element, "WAKEUP-REPETITIONS-OF-WAKEUP-REQUEST", config.getWakeupRepetitionsOfWakeupRequest())

    def writeEthernetWakeupSleepOnDatalineConfigSet(self, element: ET.Element, config_set: EthernetWakeupSleepOnDatalineConfigSet):
        if config_set is not None:
            child_element = ET.SubElement(element, "ETHERNET-WAKEUP-SLEEP-ON-DATALINE-CONFIG-SET")
            self.writeIdentifiable(child_element, config_set)
            configs = config_set.getEthernetWakeupSleepOnDatalineConfigs()
            if len(configs) > 0:
                configs_element = ET.SubElement(child_element, "ETHERNET-WAKEUP-SLEEP-ON-DATALINE-CONFIGS")
                for config in configs:
                    config_element = ET.SubElement(configs_element, "ETHERNET-WAKEUP-SLEEP-ON-DATALINE-CONFIG")
                    self.writeEthernetWakeupSleepOnDatalineConfig(config_element, config)

    def writeEthTcpIpIcmpProps(self, element: ET.Element, props: EthTcpIpIcmpProps):
        """Write an R23-11 <ETH-TCP-IP-ICMP-PROPS> element (Table 3.112, p.156): SHORT-NAME, ICMP-V-4-PROPS, ICMP-V-6-PROPS."""
        if props is not None:
            child_element = ET.SubElement(element, "ETH-TCP-IP-ICMP-PROPS")
            self.writeIdentifiable(child_element, props)
            icmpV4Props_value = props.getIcmpV4Props()
            if icmpV4Props_value is not None:
                self.writeTcpIpIcmpv4Props(child_element, icmpV4Props_value)
            icmpV6Props_value = props.getIcmpV6Props()
            if icmpV6Props_value is not None:
                self.writeTcpIpIcmpv6Props(child_element, icmpV6Props_value)

    def writeOsTaskProxy(self, element: ET.Element, proxy: OsTaskProxy):
        """Write an R23-11 <OS-TASK-PROXY> element (Table 5.15, p.208): SHORT-NAME, PERIOD, PREEMPTABILITY, PRIORITY."""
        if proxy is not None:
            child_element = ET.SubElement(element, "OS-TASK-PROXY")
            self.writeIdentifiable(child_element, proxy)
            self.setChildElementOptionalTimeValue(child_element, "PERIOD", proxy.getPeriod())
            preemptability_value = proxy.getPreemptability()
            if preemptability_value is not None:
                self.setChildElementOptionalLiteral(child_element, "PREEMPTABILITY", preemptability_value)
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", proxy.getPriority())

    def writeModeDeclarationMappingFirstModeRefs(self, element: ET.Element, mapping: ModeDeclarationMapping):
        ref_links = mapping.getFirstModeRefs()
        if len(ref_links) > 0:
            child_element = ET.SubElement(element, "FIRST-MODE-REFS")
            for ref_link in ref_links:
                self.setChildElementOptionalRefType(child_element, "FIRST-MODE-REF", ref_link)

    def writeModeDeclarationMapping(self, element: ET.Element, mapping: ModeDeclarationMapping):
        # self.logger.debug("Read ModeDeclarationMapping <%s>" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "MODE-DECLARATION-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeModeDeclarationMappingFirstModeRefs(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SECOND-MODE-REF", mapping.getSecondModeRef())

    def writeModeDeclarationMappingSetModeDeclarationMappings(self, element: ET.Element, mapping_set: ModeDeclarationMappingSet):
        mappings = mapping_set.getModeDeclarationMappings()
        if len(mappings) > 0:
            child_element = ET.SubElement(element, "MODE-DECLARATION-MAPPINGS")
            for mapping in mappings:
                if isinstance(mapping, ModeDeclarationMapping):
                    self.writeModeDeclarationMapping(child_element, mapping)
                else:
                    self.notImplemented("Unsupported ModeDeclarationMapping <%s>" % type(mapping))

    def writeModeDeclarationMappingSet(self, element: ET.Element, mapping_set: ModeDeclarationMappingSet):
        if mapping_set is not None:
            self.logger.debug("Write ModeDeclarationMappingSet <%s>" % mapping_set.getShortName())
            child_element = ET.SubElement(element, "MODE-DECLARATION-MAPPING-SET")
            self.writeARElement(child_element, cast(ARElement, mapping_set))
            self.writeModeDeclarationMappingSetModeDeclarationMappings(child_element, mapping_set)

    def writeEcucAbstractConfigurationClass(self, element: ET.Element, cfg_class: EcucAbstractConfigurationClass):
        self.writeARObject(element, cfg_class)
        self.setChildElementOptionalEnumValue(element, "CONFIG-CLASS", cfg_class.getConfigClass())
        self.setChildElementOptionalEnumValue(element, "CONFIG-VARIANT", cfg_class.getConfigVariant())

    def writeEcucMultiplicityConfigurationClass(self, element: ET.Element, cfg_class: EcucMultiplicityConfigurationClass):
        if cfg_class is not None:
            child_element = ET.SubElement(element, "ECUC-MULTIPLICITY-CONFIGURATION-CLASS")
            self.writeEcucAbstractConfigurationClass(child_element, cfg_class)

    def setEcucMultiplicityConfigClasses(self, element: ET.Element, cfg_classes: List[EcucMultiplicityConfigurationClass]):
        if len(cfg_classes) > 0:
            child_element = ET.SubElement(element, "MULTIPLICITY-CONFIG-CLASSES")
            for cfg_class in cfg_classes:
                if isinstance(cfg_class, EcucMultiplicityConfigurationClass):
                    self.writeEcucMultiplicityConfigurationClass(child_element, cfg_class)
                else:
                    self.notImplemented("Unsupported MultiplicityConfigClass <%s>" % type(cfg_class))

    def writeEcucValueConfigurationClass(self, element: ET.Element, cfg_class: EcucValueConfigurationClass):
        if cfg_class is not None:
            child_element = ET.SubElement(element, "ECUC-VALUE-CONFIGURATION-CLASS")
            self.writeEcucAbstractConfigurationClass(child_element, cfg_class)

    def setEcuValueConfigurationClasses(self, element: ET.Element, cfg_classes: List[EcucValueConfigurationClass]):
        if len(cfg_classes) > 0:
            child_element = ET.SubElement(element, "VALUE-CONFIG-CLASSES")
            for cfg_class in cfg_classes:
                if isinstance(cfg_class, EcucValueConfigurationClass):
                    self.writeEcucValueConfigurationClass(child_element, cfg_class)
                else:
                    self.notImplemented("Unsupported ValueConfigClass <%s>" % type(cfg_class))

    def writeEcucValidationCondition(self, element: ET.Element, vc: Optional[EcucValidationCondition]):
        if vc is None:
            return
        self.writeIdentifiable(element, vc)
        queries = vc.getEcucQueries()
        if len(queries) > 0:
            queries_element = ET.SubElement(element, "ECUC-QUERYS")
            for query in queries:
                query_element = ET.SubElement(queries_element, "ECUC-QUERY")
                self.writeEcucQuery(query_element, query)
        self.writeEcucConditionFormula(element, "VALIDATION-FORMULA", vc.getValidationFormula())

    def writeEcucValidationConditions(self, element: ET.Element, conds: List[EcucValidationCondition]):
        if len(conds) > 0:
            child_element = ET.SubElement(element, "ECUC-VALIDATION-CONDS")
            for vc in conds:
                vc_element = ET.SubElement(child_element, "ECUC-VALIDATION-CONDITION")
                self.writeEcucValidationCondition(vc_element, vc)

    def setEcucDestinationUriRefs(self, element: ET.Element, uri_refs: List[RefType]):
        if len(uri_refs) > 0:
            child_element = ET.SubElement(element, "DESTINATION-URI-REFS")
            for uri_ref in uri_refs:
                if isinstance(uri_ref, EcucDestinationUriDefRefType):
                    ref_element = ET.SubElement(child_element, "DESTINATION-URI-REF")
                    self.writeARObject(ref_element, uri_ref)
                    base = uri_ref.getBase()
                    if base is not None:
                        ref_element.attrib["BASE"] = base
                    dest = uri_ref.getDest()
                    if dest is not None:
                        ref_element.attrib["DEST"] = dest
                    if uri_ref.value is not None:
                        ref_element.text = uri_ref.value
                else:
                    self.notImplemented("Unsupported DestinationUriRef <%s>" % type(uri_ref))

    def writeEcucAbstractInternalReferenceDef(self, element: ET.Element, reference: EcucAbstractInternalReferenceDef):
        self.writeEcucAbstractReferenceDef(element, reference)
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-SYMBOLIC-NAME-VALUE", reference.getRequiresSymbolicNameValue())

    def writeEcucUriReferenceDef(self, element: ET.Element, reference: EcucUriReferenceDef):
        if reference is not None:
            child_element = ET.SubElement(element, "ECUC-URI-REFERENCE-DEF")
            self.writeEcucAbstractInternalReferenceDef(child_element, reference)
            self.setChildElementOptionalRefType(child_element, "DESTINATION-URI-REF", reference.getDestinationUriRef())

    def writeEcucDestinationUriDefSet(self, element: ET.Element, uri_def_set: EcucDestinationUriDefSet):
        if uri_def_set is not None:
            self.logger.debug("Write EcucDestinationUriDefSet <%s>" % uri_def_set.getShortName())
            child_element = ET.SubElement(element, "ECUC-DESTINATION-URI-DEF-SET")
            self.writeARElement(child_element, cast(ARElement, uri_def_set))
            uri_defs = uri_def_set.getDestinationUriDefs()
            if len(uri_defs) > 0:
                defs_element = ET.SubElement(child_element, "DESTINATION-URI-DEFS")
                for uri_def in uri_defs:
                    self.writeEcucDestinationUriDef(defs_element, uri_def)

    def writeEcucDestinationUriDef(self, element: ET.Element, uri_def: EcucDestinationUriDef):
        if uri_def is not None:
            self.logger.debug("Write EcucDestinationUriDef <%s>" % uri_def.getShortName())
            child_element = ET.SubElement(element, "ECUC-DESTINATION-URI-DEF")
            self.writeIdentifiable(child_element, uri_def)
            self.writeEcucDestinationUriPolicy(child_element, uri_def.getDestinationUriPolicy())

    def writeEcucDestinationUriPolicy(self, element: ET.Element, policy: Optional[EcucDestinationUriPolicy]):
        if policy is None:
            return
        self.logger.debug("Write EcucDestinationUriPolicy")
        child_element = ET.SubElement(element, "DESTINATION-URI-POLICY")
        self.writeARObject(child_element, policy)
        containers = policy.getContainers()
        if len(containers) > 0:
            containers_element = ET.SubElement(child_element, "CONTAINERS")
            for container in containers:
                if isinstance(container, EcucParamConfContainerDef):
                    self.writeEcucParamConfContainerDef(containers_element, container)
                elif isinstance(container, EcucChoiceContainerDef):
                    self.writeEcucChoiceContainerDef(containers_element, container)
                else:
                    self.notImplemented("Unsupported DestinationUriPolicy Container <%s>" % type(container))
        nesting_contract = policy.getDestinationUriNestingContract()
        if nesting_contract is not None:
            contract_element = ET.SubElement(child_element, "DESTINATION-URI-NESTING-CONTRACT")
            contract_element.text = nesting_contract.getValue()
        self.writeEcucDestinationUriPolicyParameters(child_element, policy)
        self.writeEcucDestinationUriPolicyReferences(child_element, policy)

    def writeEcucDestinationUriPolicyParameters(self, element: ET.Element, policy: EcucDestinationUriPolicy):
        parameters = policy.getParameters()
        if len(parameters) > 0:
            parameters_element = ET.SubElement(element, "PARAMETERS")
            for parameter in parameters:
                if isinstance(parameter, EcucBooleanParamDef):
                    self.writeEcucBooleanParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucAddInfoParamDef):
                    self.writeEcucAddInfoParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucStringParamDef):
                    self.writeEcucStringParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucIntegerParamDef):
                    self.writeEcucIntegerParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucFloatParamDef):
                    self.writeEcucFloatParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucEnumerationParamDef):
                    self.writeEcucEnumerationParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucFunctionNameDef):
                    self.writeEcucFunctionNameDef(parameters_element, parameter)
                elif isinstance(parameter, EcucMultilineStringParamDef):
                    self.writeEcucMultilineStringParamDef(parameters_element, parameter)
                elif isinstance(parameter, EcucLinkerSymbolDef):
                    self.writeEcucLinkerSymbolDef(parameters_element, parameter)
                else:
                    self.notImplemented("Unsupported DestinationUriPolicy Parameter <%s>" % type(parameter))

    def writeEcucDestinationUriPolicyReferences(self, element: ET.Element, policy: EcucDestinationUriPolicy):
        references = policy.getReferences()
        if len(references) > 0:
            references_element = ET.SubElement(element, "REFERENCES")
            for reference in references:
                if isinstance(reference, EcucSymbolicNameReferenceDef):
                    self.writeEcucSymbolicNameReferenceDef(references_element, reference)
                elif isinstance(reference, EcucReferenceDef):
                    self.writeEcucReferenceDef(references_element, reference)
                elif isinstance(reference, EcucUriReferenceDef):
                    self.writeEcucUriReferenceDef(references_element, reference)
                elif isinstance(reference, EcucChoiceReferenceDef):
                    self.writeEcucChoiceReferenceDef(references_element, reference)
                elif isinstance(reference, EcucInstanceReferenceDef):
                    self.writeEcucInstanceReferenceDef(references_element, reference)
                elif isinstance(reference, EcucForeignReferenceDef):
                    self.writeEcucForeignReferenceDef(references_element, reference)
                else:
                    self.notImplemented("Unsupported DestinationUriPolicy Reference <%s>" % type(reference))

    def writeCouplingElementAbstractDetails(self, element: ET.Element, details: CouplingElementAbstractDetails):
        self.writeIdentifiable(element, details)

    def writeSwitchStreamIdentification(self, element: ET.Element, stream_identification: SwitchStreamIdentification):
        child_element = ET.SubElement(element, "SWITCH-STREAM-IDENTIFICATION")
        self.writeIdentifiable(child_element, stream_identification)
        egress_port_refs = stream_identification.getEgressPortRefs()
        if len(egress_port_refs) > 0:
            egress_port_refs_element = ET.SubElement(child_element, "EGRESS-PORT-REFS")
            for ref in egress_port_refs:
                self.setChildElementOptionalRefType(egress_port_refs_element, "EGRESS-PORT-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "FILTER-ACTION-BLOCK-SOURCE", stream_identification.getFilterActionBlockSource())
        modification = stream_identification.getFilterActionDestPortModification()
        if modification is not None:
            modification_element = ET.SubElement(child_element, "FILTER-ACTION-DEST-PORT-MODIFICATION")
            self.writeSwitchStreamFilterActionDestPortModification(modification_element, modification)
        self.setChildElementOptionalBooleanValue(child_element, "FILTER-ACTION-DROP-FRAME", stream_identification.getFilterActionDropFrame())
        self.setChildElementOptionalPositiveInteger(child_element, "FILTER-ACTION-VLAN-MODIFICATION", stream_identification.getFilterActionVlanModification())
        ingress_port_refs = stream_identification.getIngressPortRefs()
        if len(ingress_port_refs) > 0:
            ingress_port_refs_element = ET.SubElement(child_element, "INGRESS-PORT-REFS")
            for ref in ingress_port_refs:
                self.setChildElementOptionalRefType(ingress_port_refs_element, "INGRESS-PORT-REF", ref)
        stream_filter_rule = stream_identification.getStreamFilterRule()
        if stream_filter_rule is not None:
            stream_filter_rule_element = ET.SubElement(child_element, "STREAM-FILTER-RULE")
            self.writeSwitchStreamFilterRule(stream_filter_rule_element, stream_filter_rule)

    def writeSwitchStreamFilterActionDestPortModification(self, element: ET.Element, modification: Optional[SwitchStreamFilterActionDestPortModification]):
        if modification is not None:
            self.writeIdentifiable(element, modification)
            egress_port_refs = modification.getEgressPortRefs()
            if len(egress_port_refs) > 0:
                egress_port_refs_element = ET.SubElement(element, "EGRESS-PORT-REFS")
                for ref in egress_port_refs:
                    self.setChildElementOptionalRefType(egress_port_refs_element, "EGRESS-PORT-REF", ref)
            self.setChildElementOptionalLiteral(element, "MODIFICATION", modification.getModification())

    def writeSwitchStreamFilterEntry(self, element: ET.Element, stream_filter: Optional[SwitchStreamFilterEntry]):
        if stream_filter is not None:
            self.writeIdentifiable(element, stream_filter)
            self.setChildElementOptionalRefType(element, "ASYNCHRONOUS-TRAFFIC-SHAPER-REF", stream_filter.getAsynchronousTrafficShaperRef())
            self.setChildElementOptionalPositiveInteger(element, "FILTER-PRIORITY", stream_filter.getFilterPriority())
            self.setChildElementOptionalRefType(element, "FLOW-METERING-REF", stream_filter.getFlowMeteringRef())
            self.setChildElementOptionalPositiveInteger(element, "MAX-SDU-SIZE", stream_filter.getMaxSduSize())
            self.setChildElementOptionalRefType(element, "STREAM-GATE-REF", stream_filter.getStreamGateRef())
            stream_identification_handle_refs = stream_filter.getStreamIdentificationHandleRefs()
            if len(stream_identification_handle_refs) > 0:
                stream_identification_handle_refs_element = ET.SubElement(element, "STREAM-IDENTIFICATION-HANDLE-REFS")
                for ref in stream_identification_handle_refs:
                    self.setChildElementOptionalRefType(stream_identification_handle_refs_element, "STREAM-IDENTIFICATION-HANDLE-REF", ref)
            self.setChildElementOptionalBooleanValue(element, "STREAM-IDENTIFICATION-WILDCARD", stream_filter.getStreamIdentificationWildcard())

    def writeSwitchAsynchronousTrafficShaperGroupEntry(self, element: ET.Element, traffic_shaper_group: Optional[SwitchAsynchronousTrafficShaperGroupEntry]):
        if traffic_shaper_group is not None:
            self.writeIdentifiable(element, traffic_shaper_group)
            self.setChildElementOptionalPositiveInteger(element, "MAXIMUM-RESIDENCE-TIME", traffic_shaper_group.getMaximumResidenceTime())

    def writeSwitchFlowMeteringEntry(self, element: ET.Element, flow_metering: Optional[SwitchFlowMeteringEntry]):
        if flow_metering is not None:
            self.writeIdentifiable(element, flow_metering)
            self.setChildElementOptionalLiteral(element, "COLOR-MODE", flow_metering.getColorMode())
            self.setChildElementOptionalPositiveInteger(element, "COMMITTED-BURST-SIZE", flow_metering.getCommittedBurstSize())
            self.setChildElementOptionalPositiveInteger(element, "COMMITTED-INFORMATION-RATE", flow_metering.getCommittedInformationRate())
            self.setChildElementOptionalBooleanValue(element, "COUPLING-FLAG", flow_metering.getCouplingFlag())
            self.setChildElementOptionalPositiveInteger(element, "EXCESS-BURST-SIZE", flow_metering.getExcessBurstSize())
            self.setChildElementOptionalPositiveInteger(element, "EXCESS-INFORMATION-RATE", flow_metering.getExcessInformationRate())

    def writeSwitchStreamGateEntry(self, element: ET.Element, stream_gate: Optional[SwitchStreamGateEntry]):
        if stream_gate is not None:
            self.writeIdentifiable(element, stream_gate)
            self.setChildElementOptionalPositiveInteger(element, "INTERNAL-PRIORITY-VALUE", stream_gate.getInternalPriorityValue())

    def writeStreamFilterMACAddress(self, element: ET.Element, mac_address: Optional[StreamFilterMACAddress]):
        if mac_address is not None:
            self.writeARObject(element, mac_address)
            self.setChildElementOptionalMacAddressString(element, "MAC-ADDRESS", mac_address.getMacAddress())
            self.setChildElementOptionalMacAddressString(element, "MAC-ADDRESS-MASK", mac_address.getMacAddressMask())

    def writeStreamFilterRuleDataLinkLayer(self, element: ET.Element, rule: Optional[StreamFilterRuleDataLinkLayer]):
        if rule is not None:
            self.writeARObject(element, rule)
            destination_mac_address = rule.getDestinationMacAddress()
            if destination_mac_address is not None:
                destination_mac_address_element = ET.SubElement(element, "DESTINATION-MAC-ADDRESS")
                self.writeStreamFilterMACAddress(destination_mac_address_element, destination_mac_address)
            self.setChildElementOptionalPositiveInteger(element, "ETHER-TYPE", rule.getEtherType())
            source_mac_address = rule.getSourceMacAddress()
            if source_mac_address is not None:
                source_mac_address_element = ET.SubElement(element, "SOURCE-MAC-ADDRESS")
                self.writeStreamFilterMACAddress(source_mac_address_element, source_mac_address)
            self.setChildElementOptionalPositiveInteger(element, "VLAN-ID", rule.getVlanId())
            self.setChildElementOptionalPositiveInteger(element, "VLAN-PRIORITY", rule.getVlanPriority())

    def writeStreamFilterRuleIpTp(self, element: ET.Element, rule: Optional[StreamFilterRuleIpTp]):
        if rule is not None:
            self.writeARObject(element, rule)
            destination_ipv4_address = rule.getDestinationIpv4Address()
            if destination_ipv4_address is not None:
                destination_ipv4_address_element = ET.SubElement(element, "DESTINATION-IPV-4-ADDRESS")
                self.writeStreamFilterIpv4Address(destination_ipv4_address_element, destination_ipv4_address)
            destination_ipv6_address = rule.getDestinationIpv6Address()
            if destination_ipv6_address is not None:
                destination_ipv6_address_element = ET.SubElement(element, "DESTINATION-IPV-6-ADDRESS")
                self.writeStreamFilterIpv6Address(destination_ipv6_address_element, destination_ipv6_address)
            destination_ports = rule.getDestinationPorts()
            if len(destination_ports) > 0:
                destination_ports_element = ET.SubElement(element, "DESTINATION-PORTS")
                for port_range in destination_ports:
                    port_range_element = ET.SubElement(destination_ports_element, "STREAM-FILTER-PORT-RANGE")
                    self.writeStreamFilterPortRange(port_range_element, port_range)
            source_ipv4_address = rule.getSourceIpv4Address()
            if source_ipv4_address is not None:
                source_ipv4_address_element = ET.SubElement(element, "SOURCE-IPV-4-ADDRESS")
                self.writeStreamFilterIpv4Address(source_ipv4_address_element, source_ipv4_address)
            source_ipv6_address = rule.getSourceIpv6Address()
            if source_ipv6_address is not None:
                source_ipv6_address_element = ET.SubElement(element, "SOURCE-IPV-6-ADDRESS")
                self.writeStreamFilterIpv6Address(source_ipv6_address_element, source_ipv6_address)
            source_ports = rule.getSourcePorts()
            if len(source_ports) > 0:
                source_ports_element = ET.SubElement(element, "SOURCE-PORTS")
                for port_range in source_ports:
                    port_range_element = ET.SubElement(source_ports_element, "STREAM-FILTER-PORT-RANGE")
                    self.writeStreamFilterPortRange(port_range_element, port_range)

    def writeStreamFilterPortRange(self, element: ET.Element, port_range: Optional[StreamFilterPortRange]):
        if port_range is not None:
            self.writeARObject(element, port_range)
            self.setChildElementOptionalPositiveInteger(element, "MAX", port_range.getMax())
            self.setChildElementOptionalPositiveInteger(element, "MIN", port_range.getMin())

    def writeStreamFilterIpv4Address(self, element: ET.Element, ipv4_address: Optional[StreamFilterIpv4Address]):
        if ipv4_address is not None:
            self.writeARObject(element, ipv4_address)
            self.setChildElementOptionalLiteral(element, "IPV-4-ADDRESS", ipv4_address.getIpv4Address())
            self.setChildElementOptionalLiteral(element, "IPV-4-ADDRESS-MASK", ipv4_address.getIpv4AddressMask())

    def writeStreamFilterIpv6Address(self, element: ET.Element, ipv6_address: Optional[StreamFilterIpv6Address]):
        if ipv6_address is not None:
            self.writeARObject(element, ipv6_address)
            self.setChildElementOptionalLiteral(element, "IPV-6-ADDRESS", ipv6_address.getIpv6Address())
            self.setChildElementOptionalLiteral(element, "IPV-6-ADDRESS-MASK", ipv6_address.getIpv6AddressMask())

    def writeStreamFilterIEEE1722Tp(self, element: ET.Element, tp_rule: Optional[StreamFilterIEEE1722Tp]):
        if tp_rule is not None:
            self.writeARObject(element, tp_rule)
            self.setChildElementOptionalPositiveUnlimitedInteger(element, "STREAM-ID", tp_rule.getStreamId())

    def writeSwitchStreamFilterRule(self, element: ET.Element, stream_filter_rule: Optional[SwitchStreamFilterRule]):
        if stream_filter_rule is not None:
            self.writeIdentifiable(element, stream_filter_rule)
            data_link_layer_rule = stream_filter_rule.getDataLinkLayerRule()
            if data_link_layer_rule is not None:
                data_link_layer_rule_element = ET.SubElement(element, "DATA-LINK-LAYER-RULE")
                self.writeStreamFilterRuleDataLinkLayer(data_link_layer_rule_element, data_link_layer_rule)
            ieee_1722_tp_rule = stream_filter_rule.getIeee1722TpRule()
            if ieee_1722_tp_rule is not None:
                ieee_1722_tp_rule_element = ET.SubElement(element, "IEEE-1722-TP-RULE")
                self.writeStreamFilterIEEE1722Tp(ieee_1722_tp_rule_element, ieee_1722_tp_rule)
            ip_tp_rule = stream_filter_rule.getIpTpRule()
            if ip_tp_rule is not None:
                ip_tp_rule_element = ET.SubElement(element, "IP-TP-RULE")
                self.writeStreamFilterRuleIpTp(ip_tp_rule_element, ip_tp_rule)

    def writeCouplingElementSwitchDetails(self, element: ET.Element, details: CouplingElementSwitchDetails):
        self.writeCouplingElementAbstractDetails(element, details)
        flow_meterings = details.getFlowMeterings()
        if len(flow_meterings) > 0:
            flow_meterings_element = ET.SubElement(element, "FLOW-METERINGS")
            for flow_metering in flow_meterings:
                flow_metering_element = ET.SubElement(flow_meterings_element, "SWITCH-FLOW-METERING-ENTRY")
                self.writeSwitchFlowMeteringEntry(flow_metering_element, flow_metering)
        stream_filters = details.getStreamFilters()
        if len(stream_filters) > 0:
            stream_filters_element = ET.SubElement(element, "STREAM-FILTERS")
            for stream_filter in stream_filters:
                stream_filter_element = ET.SubElement(stream_filters_element, "SWITCH-STREAM-FILTER-ENTRY")
                self.writeSwitchStreamFilterEntry(stream_filter_element, stream_filter)
        stream_gates = details.getStreamGates()
        if len(stream_gates) > 0:
            stream_gates_element = ET.SubElement(element, "STREAM-GATES")
            for stream_gate in stream_gates:
                stream_gate_element = ET.SubElement(stream_gates_element, "SWITCH-STREAM-GATE-ENTRY")
                self.writeSwitchStreamGateEntry(stream_gate_element, stream_gate)
        switch_stream_identifications = details.getSwitchStreamIdentifications()
        if len(switch_stream_identifications) > 0:
            switch_stream_identifications_element = ET.SubElement(element, "SWITCH-STREAM-IDENTIFICATIONS")
            for switch_stream_identification in switch_stream_identifications:
                if isinstance(switch_stream_identification, SwitchStreamIdentification):
                    self.writeSwitchStreamIdentification(switch_stream_identifications_element, switch_stream_identification)
                else:
                    self.notImplemented("Unsupported SwitchStreamIdentification <%s>" % type(switch_stream_identification))
        traffic_shaper_groups = details.getTrafficShaperGroups()
        if len(traffic_shaper_groups) > 0:
            traffic_shaper_groups_element = ET.SubElement(element, "TRAFFIC-SHAPER-GROUPS")
            for traffic_shaper_group in traffic_shaper_groups:
                traffic_shaper_group_element = ET.SubElement(traffic_shaper_groups_element, "SWITCH-ASYNCHRONOUS-TRAFFIC-SHAPER-GROUP-ENTRY")
                self.writeSwitchAsynchronousTrafficShaperGroupEntry(traffic_shaper_group_element, traffic_shaper_group)

    def writeCouplingElement(self, element: ET.Element, coupling_element: CouplingElement):
        self.logger.debug("Set CouplingElement %s" % coupling_element.getShortName())
        child_element = ET.SubElement(element, "COUPLING-ELEMENT")
        self.writeIdentifiable(child_element, coupling_element)
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CLUSTER-REF", coupling_element.getCommunicationClusterRef())
        details = coupling_element.getCouplingElementDetails()
        if details is not None:
            details_element = ET.SubElement(child_element, "COUPLING-ELEMENT-DETAILS")
            if isinstance(details, CouplingElementSwitchDetails):
                switch_details_element = ET.SubElement(details_element, "COUPLING-ELEMENT-SWITCH-DETAILS")
                self.writeCouplingElementSwitchDetails(switch_details_element, details)
            else:
                self.notImplemented("Unsupported CouplingElementDetails <%s>" % type(details))
        ports = coupling_element.getCouplingPorts()
        if len(ports) > 0:
            ports_element = ET.SubElement(child_element, "COUPLING-PORTS")
            for port in ports:
                if isinstance(port, CouplingPort):
                    self.writeCouplingPort(ports_element, port)
                else:
                    self.notImplemented("Unsupported CouplingPort <%s>" % type(port))
        self.setChildElementOptionalLiteral(child_element, "COUPLING-TYPE", coupling_element.getCouplingType())
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", coupling_element.getEcuInstanceRef())
        firewall_rule_refs = coupling_element.getFirewallRuleRefs()
        if len(firewall_rule_refs) > 0:
            firewall_rule_refs_element = ET.SubElement(child_element, "FIREWALL-RULE-REFS")
            for ref in firewall_rule_refs:
                self.setChildElementOptionalRefType(firewall_rule_refs_element, "FIREWALL-RULE-REF", ref)

    def writeMacMulticastGroup(self, element: ET.Element, group: MacMulticastGroup):
        if group is not None:
            child_element = ET.SubElement(element, "MAC-MULTICAST-GROUP")
            self.writeIdentifiable(child_element, group)
            self.setChildElementOptionalMacAddressString(child_element, "MAC-MULTICAST-ADDRESS", group.getMacMulticastAddress())

    def writeEthernetClusterMacMulticastGroups(self, element: ET.Element, cluster: EthernetCluster):
        groups = cluster.getMacMulticastGroups()
        if len(groups) > 0:
            child_element = ET.SubElement(element, "MAC-MULTICAST-GROUPS")
            for group in groups:
                if isinstance(group, MacMulticastGroup):
                    self.writeMacMulticastGroup(child_element, group)
                else:
                    self.notImplemented("Unsupported assigned data type <%s>" % type(group))

    def writeCouplingPortConnection(self, element: ET.Element, connection: CouplingPortConnection):
        child_element = ET.SubElement(element, "COUPLING-PORT-CONNECTION")
        self.writeARObject(child_element, connection)
        self.setChildElementOptionalRefType(child_element, "FIRST-PORT-REF", connection.getFirstPortRef())
        node_ports = connection.getNodePortRefs()
        if len(node_ports) > 0:
            node_ports_element = ET.SubElement(child_element, "NODE-PORTS")
            for ref in node_ports:
                conditional_element = ET.SubElement(node_ports_element, "COUPLING-PORT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "COUPLING-PORT-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "PLCA-LOCAL-NODE-COUNT", cast(Integer, connection.getPlcaLocalNodeCount()))
        self.setChildElementOptionalPositiveInteger(child_element, "PLCA-TRANSMIT-OPPORTUNITY-TIMER", cast(Integer, connection.getPlcaTransmitOpportunityTimer()))
        self.setChildElementOptionalRefType(child_element, "SECOND-PORT-REF", connection.getSecondPortRef())

    def writeEthernetClusterCouplingPortConnections(self, element: ET.Element, cluster: EthernetCluster):
        connections = cluster.getCouplingPortConnections()
        if len(connections) > 0:
            connections_element = ET.SubElement(element, "COUPLING-PORT-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, CouplingPortConnection):
                    self.writeCouplingPortConnection(connections_element, connection)
                else:
                    self.notImplemented("Unsupported CouplingPortConnection <%s>" % type(connection))

    def writeUserDefinedCommunicationController(self, element: ET.Element, controller: UserDefinedCommunicationController):
        if controller is not None:
            self.logger.debug("Write UserDefinedCommunicationController %s" % controller.getShortName())
            child_element = ET.SubElement(element, "USER-DEFINED-COMMUNICATION-CONTROLLER")
            self.writeIdentifiable(child_element, controller)

            child_element = ET.SubElement(child_element, "USER-DEFINED-COMMUNICATION-CONTROLLER-VARIANTS")
            child_element = ET.SubElement(child_element, "USER-DEFINED-COMMUNICATION-CONTROLLER-CONDITIONAL")
            self.writeCommunicationController(child_element, controller)

    def writeCouplingPortSchedulerCouplingPortStructuralElement(self, element: ET.Element, item: CouplingPortStructuralElement):
        self.writeIdentifiable(element, item)

    def writeCouplingPortFifo(self, element: ET.Element, fifo: CouplingPortFifo):
        if fifo is not None:
            child_element = ET.SubElement(element, "COUPLING-PORT-FIFO")
            self.writeIdentifiable(child_element, fifo)
            classes = fifo.getAssignedTrafficClasses()
            if len(classes) > 0:
                classes_element = ET.SubElement(child_element, "ASSIGNED-TRAFFIC-CLASSS")
                for value in classes:
                    self.setChildElementOptionalPositiveInteger(classes_element, "ASSIGNED-TRAFFIC-CLASS", cast(Integer, value))
            self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-FIFO-LENGTH", cast(Integer, fifo.getMinimumFifoLength()))
            self.writeCouplingPortFifoShaper(child_element, fifo)

    def writeCouplingPortFifoShaper(self, element: ET.Element, fifo: CouplingPortFifo):
        shaper = fifo.getShaper()
        if shaper is not None:
            if isinstance(shaper, CouplingPortAsynchronousTrafficShaper):
                tag = "COUPLING-PORT-ASYNCHRONOUS-TRAFFIC-SHAPER"
            elif isinstance(shaper, CouplingPortCreditBasedShaper):
                tag = "COUPLING-PORT-CREDIT-BASED-SHAPER"
            else:
                self.notImplemented("Unsupported CouplingPort shaper <%s>" % type(shaper).__name__)
                return
            shaper_element = ET.SubElement(element, "SHAPER")
            child = ET.SubElement(shaper_element, tag)
            self.writeIdentifiable(child, shaper)
            if isinstance(shaper, CouplingPortAsynchronousTrafficShaper):
                self.writeCouplingPortAsynchronousTrafficShaper(child, shaper)
            elif isinstance(shaper, CouplingPortCreditBasedShaper):
                self.writeCouplingPortCreditBasedShaper(child, shaper)

    def writeCouplingPortAsynchronousTrafficShaper(self, element: ET.Element, shaper: CouplingPortAsynchronousTrafficShaper):
        self.setChildElementOptionalPositiveInteger(element, "COMMITTED-BURST-SIZE", cast(Integer, shaper.getCommittedBurstSize()))
        self.setChildElementOptionalPositiveInteger(element, "COMMITTED-INFORMATION-RATE", cast(Integer, shaper.getCommittedInformationRate()))
        self.setChildElementOptionalRefType(element, "TRAFFIC-SHAPER-GROUP-REF", shaper.getTrafficShaperGroupRef())

    def writeCouplingPortCreditBasedShaper(self, element: ET.Element, shaper: CouplingPortCreditBasedShaper):
        self.setChildElementOptionalPositiveInteger(element, "IDLE-SLOPE", cast(Integer, shaper.getIdleSlope()))
        self.setChildElementOptionalPositiveInteger(element, "LOWER-BOUNDARY", cast(Integer, shaper.getLowerBoundary()))
        self.setChildElementOptionalPositiveInteger(element, "UPPER-BOUNDARY", cast(Integer, shaper.getUpperBoundary()))

    def writeCouplingPortScheduler(self, element: ET.Element, scheduler: CouplingPortScheduler):
        if scheduler is not None:
            child_element = ET.SubElement(element, "COUPLING-PORT-SCHEDULER")
            self.writeCouplingPortSchedulerCouplingPortStructuralElement(child_element, scheduler)
            self.setChildElementOptionalLiteral(child_element, "PORT-SCHEDULER", scheduler.getPortScheduler())
            refs = scheduler.getPredecessorRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "PREDECESSOR-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "PREDECESSOR-REF", ref)

    def writeCouplingPortShaper(self, element: ET.Element, shaper: CouplingPortShaper):
        if shaper is not None:
            child_element = ET.SubElement(element, "COUPLING-PORT-SHAPER")
            self.writeIdentifiable(child_element, shaper)
            self.setChildElementOptionalPositiveInteger(child_element, "IDLE-SLOPE", cast(Integer, shaper.getIdleSlope()))
            self.setChildElementOptionalRefType(child_element, "PREDECESSOR-FIFO-REF", shaper.getPredecessorFifoRef())

    def writeCouplingPortDetailsCouplingPortStructuralElements(self, element: ET.Element, details: CouplingPortDetails):
        items = details.getCouplingPortStructuralElements()
        if len(items) > 0:
            child_element = ET.SubElement(element, "COUPLING-PORT-STRUCTURAL-ELEMENTS")
            for item in items:
                if isinstance(item, CouplingPortFifo):
                    self.writeCouplingPortFifo(child_element, item)
                elif isinstance(item, CouplingPortScheduler):
                    self.writeCouplingPortScheduler(child_element, item)
                elif isinstance(item, CouplingPortShaper):
                    self.writeCouplingPortShaper(child_element, item)
                else:
                    self.notImplemented("Unsupported CouplingPortStructuralElement <%s>" % type(item))

    def writeEthernetPriorityRegeneration(self, element: ET.Element, regeneration: EthernetPriorityRegeneration):
        if regeneration is not None:
            child_element = ET.SubElement(element, "ETHERNET-PRIORITY-REGENERATION")
            self.writeReferrable(child_element, regeneration)
            self.setChildElementOptionalPositiveInteger(child_element, "INGRESS-PRIORITY", cast(Integer, regeneration.getIngressPriority()))
            self.setChildElementOptionalPositiveInteger(child_element, "REGENERATED-PRIORITY", cast(Integer, regeneration.getRegeneratedPriority()))

    def writeCouplingPortDetailsEthernetPriorityRegenerations(self, element: ET.Element, details: CouplingPortDetails):
        regenerations = details.getEthernetPriorityRegenerations()
        if len(regenerations) > 0:
            child_element = ET.SubElement(element, "ETHERNET-PRIORITY-REGENERATIONS")
            for regeneration in regenerations:
                if isinstance(regeneration, EthernetPriorityRegeneration):
                    self.writeEthernetPriorityRegeneration(child_element, regeneration)
                else:
                    self.notImplemented("Unsupported EthernetPriorityRegeneration <%s>" % type(regeneration))

    def writeCouplingPortTrafficClassAssignment(self, element: ET.Element, assignment: CouplingPortTrafficClassAssignment):
        child_element = ET.SubElement(element, "COUPLING-PORT-TRAFFIC-CLASS-ASSIGNMENT")
        self.writeReferrable(child_element, assignment)
        priorities = assignment.getPriorities()
        if len(priorities) > 0:
            priorities_element = ET.SubElement(child_element, "PRIORITYS")
            for priority in priorities:
                self.setChildElementOptionalPositiveInteger(priorities_element, "PRIORITY", cast(Integer, priority))
        self.setChildElementOptionalPositiveInteger(child_element, "TRAFFIC-CLASS", cast(Integer, assignment.getTrafficClass()))

    def writeCouplingPortDetailsEthernetTrafficClassAssignments(self, element: ET.Element, details: CouplingPortDetails):
        assignments = details.getEthernetTrafficClassAssignments()
        if len(assignments) > 0:
            child_element = ET.SubElement(element, "ETHERNET-TRAFFIC-CLASS-ASSIGNMENTS")
            for assignment in assignments:
                if isinstance(assignment, CouplingPortTrafficClassAssignment):
                    self.writeCouplingPortTrafficClassAssignment(child_element, assignment)
                else:
                    self.notImplemented("Unsupported CouplingPortTrafficClassAssignment <%s>" % type(assignment))

    def writeCouplingPortDetailsRatePolicys(self, element: ET.Element, details: CouplingPortDetails):
        rate_policies = details.getRatePolicies()
        if len(rate_policies) > 0:
            child_element = ET.SubElement(element, "RATE-POLICYS")
            for rate_policy in rate_policies:
                if isinstance(rate_policy, CouplingPortRatePolicy):
                    self.writeCouplingPortRatePolicy(child_element, rate_policy)
                else:
                    self.notImplemented("Unsupported CouplingPortRatePolicy <%s>" % type(rate_policy))

    def writeCouplingPortRatePolicy(self, element: ET.Element, policy: CouplingPortRatePolicy):
        child_element = ET.SubElement(element, "COUPLING-PORT-RATE-POLICY")
        self.writeARObject(child_element, policy)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, policy.getDataLength()))
        self.setChildElementOptionalLiteral(child_element, "POLICY-ACTION", policy.getPolicyAction())
        self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, policy.getPriority()))
        self.setChildElementOptionalTimeValue(child_element, "TIME-INTERVAL", policy.getTimeInterval())
        vlan_refs = policy.getVlanRefs()
        if len(vlan_refs) > 0:
            wrapper = ET.SubElement(child_element, "V-LAN-REFS")
            for vlan_ref in vlan_refs:
                self.setChildElementOptionalRefType(wrapper, "V-LAN-REF", vlan_ref)

    def setPlcaProps(self, element: ET.Element, key: str, props: Optional[PlcaProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writePlcaProps(child_element, props)

    def writePlcaProps(self, element: ET.Element, props: Optional[PlcaProps]):
        if props is not None:
            self.writeARObject(element, props)
            self.setChildElementOptionalPositiveInteger(element, "PLCA-LOCAL-NODE-ID", cast(Integer, props.getPlcaLocalNodeId()))
            self.setChildElementOptionalPositiveInteger(element, "PLCA-MAX-BURST-COUNT", cast(Integer, props.getPlcaMaxBurstCount()))
            self.setChildElementOptionalPositiveInteger(element, "PLCA-MAX-BURST-TIMER", cast(Integer, props.getPlcaMaxBurstTimer()))

    def writeAbstractGlobalTimeDomainProps(self, element: ET.Element, props: AbstractGlobalTimeDomainProps):
        # Populates the concrete subclass element (CAN/ETH/FR-GLOBAL-TIME-DOMAIN-PROPS) created by
        # the caller; VARIATION-POINT is the only element of the XSD ABSTRACT-GLOBAL-TIME-DOMAIN-PROPS
        # group (AUTOSAR_00052.xsd l.379) and precedes the concrete subclass' own elements.
        self.writeARObject(element, props)
        self.writeVariationPointCapable(element, props)

    def writeCanGlobalTimeDomainProps(self, element: ET.Element, props: CanGlobalTimeDomainProps):
        # Populates the CAN-GLOBAL-TIME-DOMAIN-PROPS element created by the caller; the XSD
        # CAN-GLOBAL-TIME-DOMAIN-PROPS group (AUTOSAR_00052.xsd l.15163) follows the
        # ABSTRACT-GLOBAL-TIME-DOMAIN-PROPS group and wraps each ordered DataIDList attribute in a
        # <...-DATA-ID-LISTS> element emitted only when non-empty.
        self.writeAbstractGlobalTimeDomainProps(element, props)
        for wrapper_key, item_key, data_id_lists in [
            ("FUP-DATA-ID-LISTS", "FUP-DATA-ID-LIST", props.getFupDataIDLists()),
            ("OFNS-DATA-ID-LISTS", "OFNS-DATA-ID-LIST", props.getOfnsDataIDLists()),
            ("OFS-DATA-ID-LISTS", "OFS-DATA-ID-LIST", props.getOfsDataIDLists()),
            ("SYNC-DATA-ID-LISTS", "SYNC-DATA-ID-LIST", props.getSyncDataIDLists()),
        ]:
            if len(data_id_lists) > 0:
                wrapper = ET.SubElement(element, wrapper_key)
                for value in data_id_lists:
                    self.setChildElementOptionalPositiveInteger(wrapper, item_key, cast(Integer, value))

    def writeNetworkSegmentIdentification(self, element: ET.Element, props: NetworkSegmentIdentification):
        child_element = ET.SubElement(element, "NETWORK-SEGMENT-ID")
        self.writeARObject(child_element, props)
        self.setChildElementOptionalPositiveInteger(child_element, "NETWORK-SEGMENT-ID", cast(Integer, props.getNetworkSegmentId()))

    def writeGlobalTimeCorrectionProps(self, element: ET.Element, props: GlobalTimeCorrectionProps):
        child_element = ET.SubElement(element, "GLOBAL-TIME-CORRECTION-PROPS")
        self.writeARObject(child_element, props)
        self.setChildElementOptionalTimeValue(child_element, "OFFSET-CORRECTION-ADAPTION-INTERVAL", props.getOffsetCorrectionAdaptionInterval())
        self.setChildElementOptionalTimeValue(child_element, "OFFSET-CORRECTION-JUMP-THRESHOLD", props.getOffsetCorrectionJumpThreshold())
        self.setChildElementOptionalTimeValue(child_element, "RATE-CORRECTION-MEASUREMENT-DURATION", props.getRateCorrectionMeasurementDuration())
        self.setChildElementOptionalPositiveInteger(child_element, "RATE-CORRECTIONS-PER-MEASUREMENT-DURATION", cast(Integer, props.getRateCorrectionsPerMeasurementDuration()))

    def writeTransformationPropsSet(self, element: ET.Element, props_set: TransformationPropsSet):
        self.logger.debug("TransformationPropsSet %s" % props_set.getShortName())
        child_element = ET.SubElement(element, "TRANSFORMATION-PROPS-SET")
        self.writeIdentifiable(child_element, props_set)
        props_list = props_set.getTransformationProps()
        if len(props_list) > 0:
            wrapper_element = ET.SubElement(child_element, "TRANSFORMATION-PROPSS")
            for props in props_list:
                if isinstance(props, SOMEIPTransformationProps):
                    self.writeSOMEIPTransformationProps(ET.SubElement(wrapper_element, "SOMEIP-TRANSFORMATION-PROPS"), props)
                elif isinstance(props, UserDefinedTransformationProps):
                    self.writeUserDefinedTransformationProps(ET.SubElement(wrapper_element, "USER-DEFINED-TRANSFORMATION-PROPS"), props)
                else:
                    self.notImplemented("Unsupported TransformationProps subtype <%s>" % type(props).__name__)

    def writeTransformationProps(self, element: ET.Element, props: TransformationProps):
        # Populates the concrete subclass element (AP-SOMEIP-/SOMEIP-/USER-DEFINED-
        # TRANSFORMATION-PROPS) created by the caller; the XSD TRANSFORMATION-PROPS group
        # (AUTOSAR_00052.xsd l.125529) has an empty sequence, so the helper owns the
        # Identifiable level only.
        self.writeIdentifiable(element, props)

    def writeSOMEIPTransformationProps(self, element: ET.Element, props: SOMEIPTransformationProps):
        # Populates the SOMEIP-TRANSFORMATION-PROPS element created by the caller; the XSD
        # SOMEIP-TRANSFORMATION-PROPS group (AUTOSAR_00052.xsd l.111546) follows the
        # TRANSFORMATION-PROPS group: ALIGNMENT then the four SIZE-OF-*-LENGTH-FIELD elements.
        self.writeTransformationProps(element, props)
        self.setChildElementOptionalPositiveInteger(element, "ALIGNMENT", cast(Integer, props.getAlignment()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-ARRAY-LENGTH-FIELD", cast(Integer, props.getSizeOfArrayLengthField()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-STRING-LENGTH-FIELD", cast(Integer, props.getSizeOfStringLengthField()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-STRUCT-LENGTH-FIELD", cast(Integer, props.getSizeOfStructLengthField()))
        self.setChildElementOptionalPositiveInteger(element, "SIZE-OF-UNION-LENGTH-FIELD", cast(Integer, props.getSizeOfUnionLengthField()))

    def writeUserDefinedTransformationProps(self, element: ET.Element, props: UserDefinedTransformationProps):
        # Populates the USER-DEFINED-TRANSFORMATION-PROPS element created by the caller; the
        # XSD USER-DEFINED-TRANSFORMATION-PROPS group (AUTOSAR_00052.xsd l.129197) has an empty
        # sequence, so the helper owns only the Identifiable level reached through
        # writeTransformationProps.
        self.writeTransformationProps(element, props)

    def writeGlobalTimeDomain(self, element: ET.Element, domain: GlobalTimeDomain):
        # The XSD GLOBAL-TIME-DOMAIN group (AUTOSAR_00052.xsd l.64373) element order is
        # DEBOUNCE-TIME, DOMAIN-ID, GATEWAYS, GLOBAL-TIME-CORRECTION-PROPS,
        # GLOBAL-TIME-DOMAIN-PROPERTYS, GLOBAL-TIME-MASTERS, GLOBAL-TIME-SUB-DOMAINS,
        # NETWORK-SEGMENT-ID, OFFSET-TIME-DOMAIN-REF, PDU-TRIGGERINGS, SLAVES,
        # SYNC-LOSS-TIMEOUT; the aggregation wrappers are emitted only when non-empty.
        self.logger.debug("GlobalTimeDomain %s" % domain.getShortName())
        child_element = ET.SubElement(element, "GLOBAL-TIME-DOMAIN")
        self.writeIdentifiable(child_element, domain)
        self.setChildElementOptionalTimeValue(child_element, "DEBOUNCE-TIME", domain.getDebounceTime())
        self.setChildElementOptionalPositiveInteger(child_element, "DOMAIN-ID", cast(Integer, domain.getDomainId()))
        gateways = domain.getGateways()
        if len(gateways) > 0:
            wrapper_element = ET.SubElement(child_element, "GATEWAYS")
            for gateway in gateways:
                self.writeGlobalTimeGateway(ET.SubElement(wrapper_element, "GLOBAL-TIME-GATEWAY"), gateway)
        correction_props = domain.getGlobalTimeCorrectionProps()
        if correction_props is not None:
            self.writeGlobalTimeCorrectionProps(child_element, correction_props)
        props = domain.getGlobalTimeDomainProperty()
        if props is not None:
            wrapper_element = ET.SubElement(child_element, "GLOBAL-TIME-DOMAIN-PROPERTYS")
            if isinstance(props, CanGlobalTimeDomainProps):
                self.writeCanGlobalTimeDomainProps(ET.SubElement(wrapper_element, "CAN-GLOBAL-TIME-DOMAIN-PROPS"), props)
            elif isinstance(props, EthGlobalTimeDomainProps):
                self.writeEthGlobalTimeDomainProps(ET.SubElement(wrapper_element, "ETH-GLOBAL-TIME-DOMAIN-PROPS"), props)
            elif isinstance(props, FrGlobalTimeDomainProps):
                self.writeFrGlobalTimeDomainProps(ET.SubElement(wrapper_element, "FR-GLOBAL-TIME-DOMAIN-PROPS"), props)
            else:
                self.notImplemented("Unsupported AbstractGlobalTimeDomainProps subtype <%s>" % type(props).__name__)
        master = domain.getGlobalTimeMaster()
        if master is not None:
            wrapper_element = ET.SubElement(child_element, "GLOBAL-TIME-MASTERS")
            if isinstance(master, GlobalTimeCanMaster):
                self.writeGlobalTimeCanMaster(ET.SubElement(wrapper_element, "GLOBAL-TIME-CAN-MASTER"), master)
            elif isinstance(master, GlobalTimeEthMaster):
                self.writeGlobalTimeEthMaster(ET.SubElement(wrapper_element, "GLOBAL-TIME-ETH-MASTER"), master)
            elif isinstance(master, GlobalTimeFrMaster):
                self.writeGlobalTimeFrMaster(ET.SubElement(wrapper_element, "GLOBAL-TIME-FR-MASTER"), master)
            elif isinstance(master, UserDefinedGlobalTimeMaster):
                self.writeUserDefinedGlobalTimeMaster(ET.SubElement(wrapper_element, "USER-DEFINED-GLOBAL-TIME-MASTER"), master)
            else:
                self.notImplemented("Unsupported GlobalTimeMaster subtype <%s>" % type(master).__name__)
        sub_domain_refs = domain.getGlobalTimeSubDomainRefs()
        if len(sub_domain_refs) > 0:
            wrapper_element = ET.SubElement(child_element, "GLOBAL-TIME-SUB-DOMAINS")
            for ref in sub_domain_refs:
                conditional_element = ET.SubElement(wrapper_element, "GLOBAL-TIME-DOMAIN-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "GLOBAL-TIME-DOMAIN-REF", ref)
        segment_id = domain.getNetworkSegmentId()
        if segment_id is not None:
            self.writeNetworkSegmentIdentification(child_element, segment_id)
        self.setChildElementOptionalRefType(child_element, "OFFSET-TIME-DOMAIN-REF", domain.getOffsetTimeDomainRef())
        if domain.getPduTriggeringRef() is not None:
            wrapper_element = ET.SubElement(child_element, "PDU-TRIGGERINGS")
            conditional_element = ET.SubElement(wrapper_element, "PDU-TRIGGERING-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_element, "PDU-TRIGGERING-REF", domain.getPduTriggeringRef())
        slaves = domain.getSlaves()
        if len(slaves) > 0:
            wrapper_element = ET.SubElement(child_element, "SLAVES")
            for slave in slaves:
                if isinstance(slave, GlobalTimeCanSlave):
                    self.writeGlobalTimeCanSlave(ET.SubElement(wrapper_element, "GLOBAL-TIME-CAN-SLAVE"), slave)
                elif isinstance(slave, GlobalTimeEthSlave):
                    self.writeGlobalTimeEthSlave(ET.SubElement(wrapper_element, "GLOBAL-TIME-ETH-SLAVE"), slave)
                elif isinstance(slave, GlobalTimeFrSlave):
                    self.writeGlobalTimeFrSlave(ET.SubElement(wrapper_element, "GLOBAL-TIME-FR-SLAVE"), slave)
                elif isinstance(slave, UserDefinedGlobalTimeSlave):
                    self.writeUserDefinedGlobalTimeSlave(ET.SubElement(wrapper_element, "USER-DEFINED-GLOBAL-TIME-SLAVE"), slave)
                else:
                    self.notImplemented("Unsupported GlobalTimeSlave subtype <%s>" % type(slave).__name__)
        self.setChildElementOptionalTimeValue(child_element, "SYNC-LOSS-TIMEOUT", domain.getSyncLossTimeout())

    def writeGlobalTimeSlave(self, element: ET.Element, slave: GlobalTimeSlave):
        # Populates the concrete subclass element (GLOBAL-TIME-CAN-/ETH-/FR-/USER-DEFINED-
        # GLOBAL-TIME-SLAVE) created by the caller. VARIATION-POINT is the last element of the
        # XSD GLOBAL-TIME-SLAVE group (AUTOSAR_00052.xsd l.64988, xml.sequenceOffset=10000),
        # so the generic emission inside writeIdentifiable is suppressed here and re-emitted
        # after the class's own elements.
        self.writeIdentifiable(element, slave, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CONNECTOR-REF", slave.getCommunicationConnectorRef())
        self.setChildElementOptionalTimeValue(element, "FOLLOW-UP-TIMEOUT-VALUE", slave.getFollowUpTimeoutValue())
        self.setChildElementOptionalLiteral(element, "ICV-VERIFICATION", slave.getIcvVerification())
        self.setChildElementOptionalTimeValue(element, "TIME-LEAP-FUTURE-THRESHOLD", slave.getTimeLeapFutureThreshold())
        self.setChildElementOptionalPositiveInteger(element, "TIME-LEAP-HEALING-COUNTER", cast(Integer, slave.getTimeLeapHealingCounter()))
        self.setChildElementOptionalTimeValue(element, "TIME-LEAP-PAST-THRESHOLD", slave.getTimeLeapPastThreshold())
        self.writeVariationPoint(element, slave.getVariationPoint())

    def writeGlobalTimeMaster(self, element: ET.Element, master: GlobalTimeMaster):
        # Populates the concrete subclass element (GLOBAL-TIME-CAN-/ETH-/FR-/USER-DEFINED-
        # GLOBAL-TIME-MASTER) created by the caller. VARIATION-POINT is the last element of the
        # XSD GLOBAL-TIME-MASTER group (AUTOSAR_00052.xsd l.64923, xml.sequenceOffset=10000),
        # so the generic emission inside writeIdentifiable is suppressed here and re-emitted
        # after the class's own elements.
        self.writeIdentifiable(element, master, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CONNECTOR-REF", master.getCommunicationConnectorRef())
        self.setChildElementOptionalLiteral(element, "ICV-SECURED", master.getIcvSecured())
        self.setChildElementOptionalTimeValue(element, "IMMEDIATE-RESUME-TIME", master.getImmediateResumeTime())
        self.setChildElementOptionalBooleanValue(element, "IS-SYSTEM-WIDE-GLOBAL-TIME-MASTER", master.getIsSystemWideGlobalTimeMaster())
        self.setChildElementOptionalTimeValue(element, "SYNC-PERIOD", master.getSyncPeriod())
        self.writeVariationPoint(element, master.getVariationPoint())

    def writeGlobalTimeGateway(self, element: ET.Element, gateway: GlobalTimeGateway):
        # VARIATION-POINT is the last element of the XSD GLOBAL-TIME-GATEWAY group
        # (AUTOSAR_00052.xsd l.64849, xml.sequenceOffset=10000), so the generic emission inside
        # writeIdentifiable is suppressed here and re-emitted after the class's own elements.
        self.writeIdentifiable(element, gateway, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "HOST-REF", gateway.getHostRef())
        self.setChildElementOptionalRefType(element, "MASTER-REF", gateway.getMasterRef())
        self.setChildElementOptionalRefType(element, "SLAVE-REF", gateway.getSlaveRef())
        self.writeVariationPoint(element, gateway.getVariationPoint())

    def writeGlobalTimeCanMaster(self, element: ET.Element, master: GlobalTimeCanMaster):
        # Populates the GLOBAL-TIME-CAN-MASTER element created by the caller; the XSD
        # GLOBAL-TIME-CAN-MASTER group (AUTOSAR_00052.xsd l.64210) follows the
        # GLOBAL-TIME-MASTER group: CRC-SECURED then SYNC-CONFIRMATION-TIMEOUT. The removed
        # FOLLOW-UP-OFFSET element (atp.Status="removed", absent from Table 9.8) is not written.
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())
        self.setChildElementOptionalTimeValue(element, "SYNC-CONFIRMATION-TIMEOUT", master.getSyncConfirmationTimeout())

    def writeGlobalTimeCanSlave(self, element: ET.Element, slave: GlobalTimeCanSlave):
        # Populates the GLOBAL-TIME-CAN-SLAVE element created by the caller; the XSD
        # GLOBAL-TIME-CAN-SLAVE group (AUTOSAR_00052.xsd l.64256) follows the
        # GLOBAL-TIME-SLAVE group: CRC-VALIDATED then SEQUENCE-COUNTER-JUMP-WIDTH.
        self.writeGlobalTimeSlave(element, slave)
        self.setChildElementOptionalLiteral(element, "CRC-VALIDATED", slave.getCrcValidated())
        self.setChildElementOptionalPositiveInteger(element, "SEQUENCE-COUNTER-JUMP-WIDTH", cast(Integer, slave.getSequenceCounterJumpWidth()))

    def writeGlobalTimeEthSlave(self, element: ET.Element, slave: GlobalTimeEthSlave):
        # Populates the GLOBAL-TIME-ETH-SLAVE element created by the caller; the XSD
        # GLOBAL-TIME-ETH-SLAVE group (AUTOSAR_00052.xsd l.64735) follows the
        # GLOBAL-TIME-SLAVE group and carries only the CRC-VALIDATED element. The removed
        # TIME-HARDWARE-CORRECTION-THRESHOLD element (atp.Status="removed", absent from
        # Table 9.13) is not written.
        self.writeGlobalTimeSlave(element, slave)
        self.setChildElementOptionalLiteral(element, "CRC-VALIDATED", slave.getCrcValidated())

    def writeGlobalTimeFrSlave(self, element: ET.Element, slave: GlobalTimeFrSlave):
        # Populates the GLOBAL-TIME-FR-SLAVE element created by the caller; the XSD
        # GLOBAL-TIME-FR-SLAVE group (AUTOSAR_00052.xsd l.64809) follows the
        # GLOBAL-TIME-SLAVE group: CRC-VALIDATED then SEQUENCE-COUNTER-JUMP-WIDTH.
        self.writeGlobalTimeSlave(element, slave)
        self.setChildElementOptionalLiteral(element, "CRC-VALIDATED", slave.getCrcValidated())
        self.setChildElementOptionalPositiveInteger(element, "SEQUENCE-COUNTER-JUMP-WIDTH", cast(Integer, slave.getSequenceCounterJumpWidth()))

    def writeGlobalTimeFrMaster(self, element: ET.Element, master: GlobalTimeFrMaster):
        # Populates the GLOBAL-TIME-FR-MASTER element created by the caller; the XSD
        # GLOBAL-TIME-FR-MASTER group (AUTOSAR_00052.xsd l.64775) follows the
        # GLOBAL-TIME-MASTER group and carries only the CRC-SECURED element.
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())

    def writeUserDefinedGlobalTimeMaster(self, element: ET.Element, master: UserDefinedGlobalTimeMaster):
        # Populates the USER-DEFINED-GLOBAL-TIME-MASTER element created by the caller; the XSD
        # USER-DEFINED-GLOBAL-TIME-MASTER group (AUTOSAR_00052.xsd l.128818) follows the
        # GLOBAL-TIME-MASTER group and has an empty sequence, so the helper owns only the base
        # level reached through writeGlobalTimeMaster.
        self.writeGlobalTimeMaster(element, master)

    def writeUserDefinedGlobalTimeSlave(self, element: ET.Element, slave: UserDefinedGlobalTimeSlave):
        # Populates the USER-DEFINED-GLOBAL-TIME-SLAVE element created by the caller; the XSD
        # USER-DEFINED-GLOBAL-TIME-SLAVE group (AUTOSAR_00052.xsd l.128845) follows the
        # GLOBAL-TIME-SLAVE group and has an empty sequence, so the helper owns only the base
        # level reached through writeGlobalTimeSlave.
        self.writeGlobalTimeSlave(element, slave)

    def writeGlobalTimeEthMaster(self, element: ET.Element, master: GlobalTimeEthMaster):
        # Populates the GLOBAL-TIME-ETH-MASTER element created by the caller; the XSD
        # GLOBAL-TIME-ETH-MASTER group (AUTOSAR_00052.xsd l.64689) follows the
        # GLOBAL-TIME-MASTER group: CRC-SECURED, HOLD-OVER-TIME then SUB-TLV-CONFIG. The
        # aggregated EthTSynSubTlvConfig rides in the <SUB-TLV-CONFIG> element named by the
        # group (not the type's own tag), so it is emitted here and populated field by field.
        self.writeGlobalTimeMaster(element, master)
        self.setChildElementOptionalLiteral(element, "CRC-SECURED", master.getCrcSecured())
        self.setChildElementOptionalTimeValue(element, "HOLD-OVER-TIME", master.getHoldOverTime())
        sub_tlv_config = master.getSubTlvConfig()
        if sub_tlv_config is not None:
            sub_tlv_config_element = ET.SubElement(element, "SUB-TLV-CONFIG")
            self.writeARObject(sub_tlv_config_element, sub_tlv_config)
            self.setChildElementOptionalBooleanValue(sub_tlv_config_element, "OFS-SUB-TLV", sub_tlv_config.getOfsSubTlv())
            self.setChildElementOptionalBooleanValue(sub_tlv_config_element, "STATUS-SUB-TLV", sub_tlv_config.getStatusSubTlv())
            self.setChildElementOptionalBooleanValue(sub_tlv_config_element, "TIME-SUB-TLV", sub_tlv_config.getTimeSubTlv())
            self.setChildElementOptionalBooleanValue(sub_tlv_config_element, "USER-DATA-SUB-TLV", sub_tlv_config.getUserDataSubTlv())

    def writeEthGlobalTimeManagedCouplingPort(self, element: ET.Element, port: EthGlobalTimeManagedCouplingPort):
        child_element = ET.SubElement(element, "ETH-GLOBAL-TIME-MANAGED-COUPLING-PORT")
        self.writeARObject(child_element, port)
        self.setChildElementOptionalRefType(child_element, "COUPLING-PORT-REF", port.getCouplingPortRef())
        self.setChildElementOptionalLiteral(child_element, "GLOBAL-TIME-PORT-ROLE", port.getGlobalTimePortRole())
        self.setChildElementOptionalTimeValue(child_element, "GLOBAL-TIME-TX-PERIOD", port.getGlobalTimeTxPeriod())
        self.setChildElementOptionalTimeValue(child_element, "PDELAY-LATENCY-THRESHOLD", port.getPdelayLatencyThreshold())
        self.setChildElementOptionalTimeValue(child_element, "PDELAY-REQUEST-PERIOD", port.getPdelayRequestPeriod())
        self.setChildElementOptionalTimeValue(child_element, "PDELAY-RESP-AND-RESP-FOLLOW-UP-TIMEOUT", port.getPdelayRespAndRespFollowUpTimeout())
        self.setChildElementOptionalBooleanValue(child_element, "PDELAY-RESPONSE-ENABLED", port.getPdelayResponseEnabled())

    def writeEthTSynSubTlvConfig(self, element: ET.Element, config: EthTSynSubTlvConfig):
        child_element = ET.SubElement(element, "ETH-T-SYN-SUB-TLV-CONFIG")
        self.writeARObject(child_element, config)
        self.setChildElementOptionalBooleanValue(child_element, "OFS-SUB-TLV", config.getOfsSubTlv())
        self.setChildElementOptionalBooleanValue(child_element, "STATUS-SUB-TLV", config.getStatusSubTlv())
        self.setChildElementOptionalBooleanValue(child_element, "TIME-SUB-TLV", config.getTimeSubTlv())
        self.setChildElementOptionalBooleanValue(child_element, "USER-DATA-SUB-TLV", config.getUserDataSubTlv())

    def writeEthTSynCrcFlags(self, element: ET.Element, flags: EthTSynCrcFlags):
        child_element = ET.SubElement(element, "ETH-T-SYN-CRC-FLAGS")
        self.writeARObject(child_element, flags)
        self.setChildElementOptionalBooleanValue(child_element, "CRC-CORRECTION-FIELD", flags.getCrcCorrectionField())
        self.setChildElementOptionalBooleanValue(child_element, "CRC-DOMAIN-NUMBER", flags.getCrcDomainNumber())
        self.setChildElementOptionalBooleanValue(child_element, "CRC-MESSAGE-LENGTH", flags.getCrcMessageLength())
        self.setChildElementOptionalBooleanValue(child_element, "CRC-PRECISE-ORIGIN-TIMESTAMP", flags.getCrcPreciseOriginTimestamp())
        self.setChildElementOptionalBooleanValue(child_element, "CRC-SEQUENCE-ID", flags.getCrcSequenceId())
        self.setChildElementOptionalBooleanValue(child_element, "CRC-SOURCE-PORT-IDENTITY", flags.getCrcSourcePortIdentity())

    def writeEthGlobalTimeDomainProps(self, element: ET.Element, props: EthGlobalTimeDomainProps):
        # Populates the ETH-GLOBAL-TIME-DOMAIN-PROPS element created by the caller; the XSD
        # ETH-GLOBAL-TIME-DOMAIN-PROPS group (AUTOSAR_00052.xsd l.55564) follows the
        # ABSTRACT-GLOBAL-TIME-DOMAIN-PROPS group and wraps the ordered fupDataIDList attribute in a
        # <FUP-DATA-ID-LISTS> element and the managedCouplingPort aggregation in a
        # <MANAGED-COUPLING-PORTS> wrapper, each emitted only when non-empty. The aggregated
        # EthTSynCrcFlags rides in the <CRC-FLAGS> element named by the group (not the type's own
        # tag), so it is emitted here and populated field by field; the ports dispatch to
        # writeEthGlobalTimeManagedCouplingPort.
        self.writeAbstractGlobalTimeDomainProps(element, props)
        crc_flags = props.getCrcFlags()
        if crc_flags is not None:
            crc_flags_element = ET.SubElement(element, "CRC-FLAGS")
            self.writeARObject(crc_flags_element, crc_flags)
            self.setChildElementOptionalBooleanValue(crc_flags_element, "CRC-CORRECTION-FIELD", crc_flags.getCrcCorrectionField())
            self.setChildElementOptionalBooleanValue(crc_flags_element, "CRC-DOMAIN-NUMBER", crc_flags.getCrcDomainNumber())
            self.setChildElementOptionalBooleanValue(crc_flags_element, "CRC-MESSAGE-LENGTH", crc_flags.getCrcMessageLength())
            self.setChildElementOptionalBooleanValue(crc_flags_element, "CRC-PRECISE-ORIGIN-TIMESTAMP", crc_flags.getCrcPreciseOriginTimestamp())
            self.setChildElementOptionalBooleanValue(crc_flags_element, "CRC-SEQUENCE-ID", crc_flags.getCrcSequenceId())
            self.setChildElementOptionalBooleanValue(crc_flags_element, "CRC-SOURCE-PORT-IDENTITY", crc_flags.getCrcSourcePortIdentity())
        self.setChildElementOptionalMacAddressString(element, "DESTINATION-PHYSICAL-ADDRESS", props.getDestinationPhysicalAddress())
        fup_data_id_lists = props.getFupDataIDLists()
        if len(fup_data_id_lists) > 0:
            wrapper = ET.SubElement(element, "FUP-DATA-ID-LISTS")
            for value in fup_data_id_lists:
                self.setChildElementOptionalPositiveInteger(wrapper, "FUP-DATA-ID-LIST", cast(Integer, value))
        managed_coupling_ports = props.getManagedCouplingPorts()
        if len(managed_coupling_ports) > 0:
            wrapper = ET.SubElement(element, "MANAGED-COUPLING-PORTS")
            for port in managed_coupling_ports:
                self.writeEthGlobalTimeManagedCouplingPort(wrapper, port)
        self.setChildElementOptionalLiteral(element, "MESSAGE-COMPLIANCE", props.getMessageCompliance())
        self.setChildElementOptionalPositiveInteger(element, "VLAN-PRIORITY", cast(Integer, props.getVlanPriority()))

    def writeFrGlobalTimeDomainProps(self, element: ET.Element, props: FrGlobalTimeDomainProps):
        # Populates the FR-GLOBAL-TIME-DOMAIN-PROPS element created by the caller; the XSD
        # FR-GLOBAL-TIME-DOMAIN-PROPS group (AUTOSAR_00052.xsd l.62914) follows the
        # ABSTRACT-GLOBAL-TIME-DOMAIN-PROPS group and wraps each ordered DataIDList attribute in a
        # <...-DATA-ID-LISTS> element emitted only when non-empty.
        self.writeAbstractGlobalTimeDomainProps(element, props)
        for wrapper_key, item_key, data_id_lists in [
            ("OFS-DATA-ID-LISTS", "OFS-DATA-ID-LIST", props.getOfsDataIDLists()),
            ("SYNC-DATA-ID-LISTS", "SYNC-DATA-ID-LIST", props.getSyncDataIDLists()),
        ]:
            if len(data_id_lists) > 0:
                wrapper = ET.SubElement(element, wrapper_key)
                for value in data_id_lists:
                    self.setChildElementOptionalPositiveInteger(wrapper, item_key, cast(Integer, value))

    def writeCpSoftwareClusterCommunicationResourceProps(self, element: ET.Element, props: CpSoftwareClusterCommunicationResourceProps):
        # Populates the concrete subclass element (CLIENT-SERVER-OPERATION-COM-PROPS /
        # DATA-COM-PROPS) created by the caller; the XSD CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE-PROPS
        # group (AUTOSAR_00052.xsd l.24290) has an empty sequence, so the helper owns the
        # ARObject level only.
        self.writeARObject(element, props)

    def writeDataComProps(self, element: ET.Element, props: DataComProps):
        # Populates the DATA-COM-PROPS element created by the caller; the XSD DATA-COM-PROPS group
        # (AUTOSAR_00052.xsd l.26787) follows the (empty) CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE-PROPS
        # group: DATA-CONSISTENCY-POLICY then SEND-INDICATION, both enumeration literals.
        self.writeCpSoftwareClusterCommunicationResourceProps(element, props)
        self.setChildElementOptionalLiteral(element, "DATA-CONSISTENCY-POLICY", props.getDataConsistencyPolicy())
        self.setChildElementOptionalLiteral(element, "SEND-INDICATION", props.getSendIndication())

    def writeClientServerOperationComProps(self, element: ET.Element, props: ClientServerOperationComProps):
        # Populates the CLIENT-SERVER-OPERATION-COM-PROPS element created by the caller; the XSD
        # CLIENT-SERVER-OPERATION-COM-PROPS group (AUTOSAR_00052.xsd l.17582) follows the (empty)
        # CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE-PROPS group: QUEUE-LENGTH.
        self.writeCpSoftwareClusterCommunicationResourceProps(element, props)
        self.setChildElementOptionalPositiveInteger(element, "QUEUE-LENGTH", cast(Integer, props.getQueueLength()))

    def writeBinaryManifestResource(self, element: ET.Element, resource: BinaryManifestResource):
        # Populates the concrete subclass element (BINARY-MANIFEST-PROVIDE-RESOURCE /
        # BINARY-MANIFEST-REQUIRE-RESOURCE) created by the caller; the XSD BINARY-MANIFEST-RESOURCE
        # group (AUTOSAR_00052.xsd l.8886) orders GLOBAL-RESOURCE-ID, ITEMS, RESOURCE-REF. ITEMS
        # children are fully serialized via the synced writeBinaryManifestItem (Table 11.22); the
        # wrapper is written only when non-empty.
        self.writeIdentifiable(element, resource)
        self.setChildElementOptionalPositiveInteger(element, "GLOBAL-RESOURCE-ID", cast(Integer, resource.getGlobalResourceId()))
        items = resource.getItems()
        if len(items) > 0:
            items_tag = ET.SubElement(element, "ITEMS")
            for item in items:
                item_element = ET.SubElement(items_tag, "BINARY-MANIFEST-ITEM")
                self.writeBinaryManifestItem(item_element, item)
        self.setChildElementOptionalRefType(element, "RESOURCE-REF", resource.getResourceRef())

    def writeBinaryManifestProvideResource(self, element: ET.Element, provide_resource: BinaryManifestProvideResource):
        # Populates the BINARY-MANIFEST-PROVIDE-RESOURCE element created by the caller; the XSD
        # BINARY-MANIFEST-PROVIDE-RESOURCE group (AUTOSAR_00052.xsd l.8812) orders
        # NUMBER-OF-NOTIFIER-SETS, SUPPORTS-MULTIPLE-NOTIFIER-SETS after the BINARY-MANIFEST-RESOURCE
        # group, which the writeBinaryManifestResource base helper owns. The spec Aggregated-by row
        # names CpSoftwareClusterBinaryManifestDescriptor.provideResource (XSD PROVIDE-RESOURCES,
        # AUTOSAR_00052.xsd l.24176), an unsynced stub — its call-site dispatch lands with that
        # class's own sync.
        self.writeBinaryManifestResource(element, provide_resource)
        self.setChildElementOptionalPositiveInteger(element, "NUMBER-OF-NOTIFIER-SETS", cast(Integer, provide_resource.getNumberOfNotifierSets()))
        self.setChildElementOptionalBooleanValue(element, "SUPPORTS-MULTIPLE-NOTIFIER-SETS", provide_resource.getSupportsMultipleNotifierSets())

    def writeBinaryManifestRequireResource(self, element: ET.Element, require_resource: BinaryManifestRequireResource):
        # Populates the BINARY-MANIFEST-REQUIRE-RESOURCE element created by the caller; the XSD
        # BINARY-MANIFEST-REQUIRE-RESOURCE group (AUTOSAR_00052.xsd l.8852) orders
        # CONNECTION-IS-MANDATORY after the BINARY-MANIFEST-RESOURCE group, which the
        # writeBinaryManifestResource base helper owns. The spec Aggregated-by row names
        # CpSoftwareClusterBinaryManifestDescriptor.requireResource (XSD REQUIRE-RESOURCES,
        # AUTOSAR_00052.xsd l.24187), an unsynced stub — its call-site dispatch lands with that
        # class's own sync.
        self.writeBinaryManifestResource(element, require_resource)
        self.setChildElementOptionalBooleanValue(element, "CONNECTION-IS-MANDATORY", require_resource.getConnectionIsMandatory())

    def writeBinaryManifestAddressableObject(self, element: ET.Element, obj: BinaryManifestAddressableObject):
        # Populates the concrete subclass element (BINARY-MANIFEST-ITEM /
        # BINARY-MANIFEST-META-DATA-FIELD) created by the caller; the XSD
        # BINARY-MANIFEST-ADDRESSABLE-OBJECT group (AUTOSAR_00052.xsd l.8552) orders ADDRESS then
        # SYMBOL after the Identifiable level.
        self.writeIdentifiable(element, obj)
        self.setChildElementOptionalAddress(element, "ADDRESS", obj.getAddress())
        self.setChildElementOptionalSymbolString(element, "SYMBOL", obj.getSymbol())

    def writeBinaryManifestItem(self, element: ET.Element, item: BinaryManifestItem):
        # Populates the BINARY-MANIFEST-ITEM element created by the caller; the XSD
        # BINARY-MANIFEST-ITEM group (AUTOSAR_00052.xsd l.8574) orders IS-UNUSED, VALUE,
        # DEFAULT-VALUE, AUXILIARY-FIELDS after the BinaryManifestAddressableObject level; VALUE /
        # DEFAULT-VALUE wrap a 0..1 choice of BINARY-MANIFEST-ITEM-NUMERICAL-VALUE /
        # BINARY-MANIFEST-ITEM-POINTER-VALUE and AUXILIARY-FIELDS wraps the unbounded
        # BINARY-MANIFEST-ITEM self-aggregation; the wrappers are written only when non-empty.
        self.writeBinaryManifestAddressableObject(element, item)
        self.setChildElementOptionalBooleanValue(element, "IS-UNUSED", item.getIsUnused())
        value = item.getValue()
        if value is not None:
            value_element = ET.SubElement(element, "VALUE")
            if isinstance(value, BinaryManifestItemNumericalValue):
                self.writeBinaryManifestItemNumericalValue(ET.SubElement(value_element, "BINARY-MANIFEST-ITEM-NUMERICAL-VALUE"), value)
            elif isinstance(value, BinaryManifestItemPointerValue):
                self.writeBinaryManifestItemPointerValue(ET.SubElement(value_element, "BINARY-MANIFEST-ITEM-POINTER-VALUE"), value)
            else:
                self.notImplemented("Unsupported element type of <%s> of BinaryManifestItem value" % type(value))
        default_value = item.getDefaultValue()
        if default_value is not None:
            default_value_element = ET.SubElement(element, "DEFAULT-VALUE")
            if isinstance(default_value, BinaryManifestItemNumericalValue):
                self.writeBinaryManifestItemNumericalValue(ET.SubElement(default_value_element, "BINARY-MANIFEST-ITEM-NUMERICAL-VALUE"), default_value)
            elif isinstance(default_value, BinaryManifestItemPointerValue):
                self.writeBinaryManifestItemPointerValue(ET.SubElement(default_value_element, "BINARY-MANIFEST-ITEM-POINTER-VALUE"), default_value)
            else:
                self.notImplemented("Unsupported element type of <%s> of BinaryManifestItem defaultValue" % type(default_value))
        auxiliary_fields = item.getAuxiliaryFields()
        if len(auxiliary_fields) > 0:
            auxiliary_fields_element = ET.SubElement(element, "AUXILIARY-FIELDS")
            for auxiliary_field in auxiliary_fields:
                self.writeBinaryManifestItem(ET.SubElement(auxiliary_fields_element, "BINARY-MANIFEST-ITEM"), auxiliary_field)

    def writeBinaryManifestItemValue(self, element: ET.Element, value: BinaryManifestItemValue):
        # Populates the concrete subclass element (BINARY-MANIFEST-ITEM-NUMERICAL-VALUE /
        # BINARY-MANIFEST-ITEM-POINTER-VALUE) created by the caller; the XSD
        # BINARY-MANIFEST-ITEM-VALUE group (AUTOSAR_00052.xsd l.8763) has an empty sequence, so the
        # helper owns the ARObject level only.
        self.writeARObject(element, value)

    def writeBinaryManifestItemNumericalValue(self, element: ET.Element, value: BinaryManifestItemNumericalValue):
        # Populates the BINARY-MANIFEST-ITEM-NUMERICAL-VALUE element created by the caller; the XSD
        # BINARY-MANIFEST-ITEM-NUMERICAL-VALUE group (AUTOSAR_00052.xsd l.8697) follows the (empty)
        # BINARY-MANIFEST-ITEM-VALUE group: VALUE.
        self.writeBinaryManifestItemValue(element, value)
        self.setChildElementOptionalNumerical(element, "VALUE", value.getValue())

    def writeBinaryManifestItemPointerValue(self, element: ET.Element, value: BinaryManifestItemPointerValue):
        # Populates the BINARY-MANIFEST-ITEM-POINTER-VALUE element created by the caller; the XSD
        # BINARY-MANIFEST-ITEM-POINTER-VALUE group (AUTOSAR_00052.xsd l.8727) follows the (empty)
        # BINARY-MANIFEST-ITEM-VALUE group: ADDRESS then SYMBOL.
        self.writeBinaryManifestItemValue(element, value)
        self.setChildElementOptionalAddress(element, "ADDRESS", value.getAddress())
        self.setChildElementOptionalSymbolString(element, "SYMBOL", value.getSymbol())

    def writeBinaryManifestItemDefinition(self, element: ET.Element, item_definition: BinaryManifestItemDefinition):
        # Populates the BINARY-MANIFEST-ITEM-DEFINITION element created by the caller; the XSD
        # BINARY-MANIFEST-ITEM-DEFINITION group (AUTOSAR_00052.xsd l.8647) orders
        # AUXILIARY-FIELD-DEFINITIONS, IS-OPTIONAL, SIZE after the Identifiable level;
        # AUXILIARY-FIELD-DEFINITIONS wraps the unbounded BINARY-MANIFEST-ITEM-DEFINITION
        # self-aggregation and the wrapper is written only when non-empty. The aggregator dispatch
        # (BinaryManifestResourceDefinition.itemDefinition, Table 11.21) is owned by
        # writeBinaryManifestResourceDefinition, which emits the ITEM-DEFINITIONS wrapper and
        # feeds the items through this helper.
        self.writeIdentifiable(element, item_definition)
        auxiliary_field_definitions = item_definition.getAuxiliaryFieldDefinitions()
        if len(auxiliary_field_definitions) > 0:
            auxiliary_field_definitions_element = ET.SubElement(element, "AUXILIARY-FIELD-DEFINITIONS")
            for auxiliary_field_definition in auxiliary_field_definitions:
                self.writeBinaryManifestItemDefinition(ET.SubElement(auxiliary_field_definitions_element, "BINARY-MANIFEST-ITEM-DEFINITION"), auxiliary_field_definition)
        self.setChildElementOptionalBooleanValue(element, "IS-OPTIONAL", item_definition.getIsOptional())
        self.setChildElementOptionalPositiveInteger(element, "SIZE", cast(Integer, item_definition.getSize()))

    def writeBinaryManifestResourceDefinition(self, element: ET.Element, resource_definition: BinaryManifestResourceDefinition):
        # Populates the BINARY-MANIFEST-RESOURCE-DEFINITION element created by the caller; the XSD
        # BINARY-MANIFEST-RESOURCE-DEFINITION group (AUTOSAR_00052.xsd l.8947) wraps the unbounded
        # BINARY-MANIFEST-ITEM-DEFINITION aggregation (pureMM.isOrdered="true") in the
        # ITEM-DEFINITIONS element; the wrapper is written only when non-empty and the items are
        # dispatched through writeBinaryManifestItemDefinition (the aggregator side of the
        # BinaryManifestResourceDefinition.itemDefinition aggregation, Table 11.21). The spec
        # Aggregated-by row names CpSoftwareClusterBinaryManifestDescriptor.resourceDefinition
        # (XSD RESOURCE-DEFINITIONS, AUTOSAR_00052.xsd l.24198), an unsynced stub — its call-site
        # dispatch lands with that class's own sync.
        self.writeIdentifiable(element, resource_definition)
        item_definitions = resource_definition.getItemDefinitions()
        if len(item_definitions) > 0:
            item_definitions_element = ET.SubElement(element, "ITEM-DEFINITIONS")
            for item_definition in item_definitions:
                self.writeBinaryManifestItemDefinition(ET.SubElement(item_definitions_element, "BINARY-MANIFEST-ITEM-DEFINITION"), item_definition)

    def setGlobalTimeProps(self, element: ET.Element, key: str, props: Optional[GlobalTimeCouplingPortProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalTimeValue(child_element, "PROPAGATION-DELAY", props.getPropagationDelay())

    def writeMacSecGlobalKayProps(self, element: ET.Element, props: MacSecGlobalKayProps):
        child_element = ET.SubElement(element, "MAC-SEC-GLOBAL-KAY-PROPS")
        self.writeARElement(child_element, props)
        ether_types = props.getBypassEtherTypes()
        if len(ether_types) > 0:
            wrapper = ET.SubElement(child_element, "BYPASS-ETHER-TYPES")
            for value in ether_types:
                self.setChildElementOptionalPositiveInteger(wrapper, "BYPASS-ETHER-TYPE", cast(Integer, value))
        vlans = props.getBypassVlans()
        if len(vlans) > 0:
            wrapper = ET.SubElement(child_element, "BYPASS-VLANS")
            for value in vlans:
                self.setChildElementOptionalPositiveInteger(wrapper, "BYPASS-VLAN", cast(Integer, value))

    def writeMacSecParticipantSet(self, element: ET.Element, participant_set: MacSecParticipantSet):
        child_element = ET.SubElement(element, "MAC-SEC-PARTICIPANT-SET")
        self.writeARElement(child_element, participant_set)
        self.setChildElementOptionalRefType(child_element, "ETHERNET-CLUSTER-REF", participant_set.getEthernetClusterRef())
        participants = participant_set.getMkaParticipants()
        if len(participants) > 0:
            wrapper = ET.SubElement(child_element, "MKA-PARTICIPANTS")
            for participant in participants:
                self.writeMacSecKayParticipant(wrapper, participant)

    def writeMacSecCipherSuiteConfig(self, element: ET.Element, config: MacSecCipherSuiteConfig):
        child_element = ET.SubElement(element, "MAC-SEC-CIPHER-SUITE-CONFIG")
        self.writeARObject(child_element, config)
        self.setChildElementOptionalString(child_element, "CIPHER-SUITE", config.getCipherSuite())
        self.setChildElementOptionalPositiveInteger(child_element, "CIPHER-SUITE-PRIORITY", cast(Integer, config.getCipherSuitePriority()))

    def writeMacSecCryptoAlgoConfig(self, element: ET.Element, config: MacSecCryptoAlgoConfig):
        child_element = ET.SubElement(element, "CRYPTO-ALGO-CONFIG")
        self.writeARObject(child_element, config)
        self.setChildElementOptionalLiteral(child_element, "CAPABILITY", config.getCapability())
        cipher_configs = config.getCipherSuiteConfigs()
        if len(cipher_configs) > 0:
            wrapper = ET.SubElement(child_element, "CIPHER-SUITE-CONFIGS")
            for cipher_config in cipher_configs:
                self.writeMacSecCipherSuiteConfig(wrapper, cipher_config)
        self.setChildElementOptionalLiteral(child_element, "CONFIDENTIALITY-OFFSET", config.getConfidentialityOffset())
        self.setChildElementOptionalBooleanValue(child_element, "REPLAY-PROTECTION", config.getReplayProtection())
        self.setChildElementOptionalPositiveInteger(child_element, "REPLAY-PROTECTION-WINDOW", cast(Integer, config.getReplayProtectionWindow()))

    def writeMacSecKayParticipant(self, element: ET.Element, participant: MacSecKayParticipant):
        child_element = ET.SubElement(element, "MAC-SEC-KAY-PARTICIPANT")
        self.writeIdentifiable(child_element, participant)
        self.setChildElementOptionalRefType(child_element, "CKN-REF", participant.getCknRef())
        config = participant.getCryptoAlgoConfig()
        if config is not None:
            self.writeMacSecCryptoAlgoConfig(child_element, config)
        self.setChildElementOptionalRefType(child_element, "SAK-REF", participant.getSakRef())

    def setMacSecLocalKayProps(self, element: ET.Element, key: str, props: Optional[MacSecLocalKayProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeMacSecLocalKayProps(child_element, props)

    def writeMacSecLocalKayProps(self, element: ET.Element, props: Optional[MacSecLocalKayProps]):
        if props is not None:
            self.writeARObject(element, props)
            self.setChildElementOptionalMacAddressString(element, "DESTINATION-MAC-ADDRESS", props.getDestinationMacAddress())
            self.setChildElementOptionalRefType(element, "GLOBAL-KAY-PROPS-REF", props.getGlobalKayPropsRef())
            self.setChildElementOptionalPositiveInteger(element, "KEY-SERVER-PRIORITY", cast(Integer, props.getKeyServerPriority()))
            refs = props.getMkaParticipantRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(element, "MKA-PARTICIPANT-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "MKA-PARTICIPANT-REF", ref)
            self.setChildElementOptionalLiteral(element, "ROLE", props.getRole())
            self.setChildElementOptionalMacAddressString(element, "SOURCE-MAC-ADDRESS", props.getSourceMacAddress())

    def setMacSecProps(self, element: ET.Element, key: str, props: Optional[MacSecProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeMacSecProps(child_element, props)

    def writeMacSecProps(self, element: ET.Element, props: Optional[MacSecProps]):
        if props is not None:
            self.writeARObject(element, props)
            self.setChildElementOptionalBooleanValue(element, "AUTO-START", props.getAutoStart())
            self.setMacSecLocalKayProps(element, "MAC-SEC-KAY-CONFIG", props.getMacSecKayConfig())
            self.setChildElementOptionalLiteral(element, "ON-FAIL-PERMISSIVE-MODE", props.getOnFailPermissiveMode())
            self.setChildElementOptionalTimeValue(element, "ON-FAIL-PERMISSIVE-MODE-TIMEOUT", props.getOnFailPermissiveModeTimeout())
            self.setChildElementOptionalTimeValue(element, "SAK-REKEY-TIME-SPAN", props.getSakRekeyTimeSpan())

    def setCouplingPortDetails(self, element: ET.Element, key: str, details: Optional[CouplingPortDetails]):
        if details is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, details)
            self.writeCouplingPortDetailsCouplingPortStructuralElements(child_element, details)
            self.writeCouplingPortDetailsEthernetPriorityRegenerations(child_element, details)
            self.writeCouplingPortDetailsEthernetTrafficClassAssignments(child_element, details)
            self.setGlobalTimeProps(child_element, "GLOBAL-TIME-PROPS", details.getGlobalTimeProps())
            self.setChildElementOptionalRefType(child_element, "LAST-EGRESS-SCHEDULER-REF", details.getLastEgressSchedulerRef())
            self.writeCouplingPortDetailsRatePolicys(child_element, details)

    def setDhcpServerConfiguration(self, element: ET.Element, key: str, config: Optional[DhcpServerConfiguration]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.setIpv4DhcpServerConfiguration(child_element, "IPV-4-DHCP-SERVER-CONFIGURATION", config.getIpv4DhcpServerConfiguration())
            self.setIpv6DhcpServerConfiguration(child_element, "IPV-6-DHCP-SERVER-CONFIGURATION", config.getIpv6DhcpServerConfiguration())

    def setIpv4DhcpServerConfiguration(self, element: ET.Element, key: str, config: Optional[Ipv4DhcpServerConfiguration]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeDescribable(child_element, config)
            self.setChildElementOptionalLiteral(child_element, "ADDRESS-RANGE-LOWER-BOUND", config.getAddressRangeLowerBound())
            self.setChildElementOptionalLiteral(child_element, "ADDRESS-RANGE-UPPER-BOUND", config.getAddressRangeUpperBound())
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-GATEWAY", config.getDefaultGateway())
            self.setChildElementOptionalTimeValue(child_element, "DEFAULT-LEASE-TIME", config.getDefaultLeaseTime())
            addresses = config.getDnsServerAddresses()
            if len(addresses) > 0:
                dns_element = ET.SubElement(child_element, "DNS-SERVER-ADDRESSES")
                for address in addresses:
                    self.setChildElementOptionalLiteral(dns_element, "DNS-SERVER-ADDRESS", address)
            self.setChildElementOptionalLiteral(child_element, "NETWORK-MASK", config.getNetworkMask())

    def setPduActivationRoutingGroup(self, element: ET.Element, group: PduActivationRoutingGroup):
        if group is not None:
            child_element = ET.SubElement(element, "PDU-ACTIVATION-ROUTING-GROUP")
            self.writeIdentifiable(child_element, group)
            self.setChildElementOptionalLiteral(child_element, "EVENT-GROUP-CONTROL-TYPE", group.getEventGroupControlType())
            refs = group.getIPduIdentifierTcpRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "I-PDU-IDENTIFIER-TCP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "I-PDU-IDENTIFIER-TCP-REF", ref)
            refs = group.getIPduIdentifierUdpRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "I-PDU-IDENTIFIER-UDP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "I-PDU-IDENTIFIER-UDP-REF", ref)

    def writeServiceInstanceCollectionSet(self, element: ET.Element, collection_set: ServiceInstanceCollectionSet):
        self.logger.debug("Write ServiceInstanceCollectionSet <%s>" % collection_set.getShortName())
        child_element = ET.SubElement(element, "SERVICE-INSTANCE-COLLECTION-SET")
        self.writeIdentifiable(child_element, collection_set)
        instances = collection_set.getServiceInstances()
        if len(instances) > 0:
            wrapper = ET.SubElement(child_element, "SERVICE-INSTANCES")
            for instance in instances:
                if isinstance(instance, ConsumedServiceInstance):
                    self.writeConsumedServiceInstance(wrapper, instance)
                elif isinstance(instance, DdsCpConsumedServiceInstance):
                    self.writeDdsCpConsumedServiceInstance(wrapper, instance)
                elif isinstance(instance, DdsCpProvidedServiceInstance):
                    self.writeDdsCpProvidedServiceInstance(wrapper, instance)
                elif isinstance(instance, ProvidedServiceInstance):
                    self.writeProvidedServiceInstance(wrapper, instance)

    def writeSocketConnectionIpduIdentifierSet(self, element: ET.Element, identifier_set: SocketConnectionIpduIdentifierSet):
        self.logger.debug("Write SocketConnectionIpduIdentifierSet <%s>" % identifier_set.getShortName())
        child_element = ET.SubElement(element, "SOCKET-CONNECTION-IPDU-IDENTIFIER-SET")
        self.writeIdentifiable(child_element, identifier_set)
        identifiers = identifier_set.getIPduIdentifiers()
        if len(identifiers) > 0:
            wrapper = ET.SubElement(child_element, "I-PDU-IDENTIFIERS")
            for identifier in identifiers:
                self.writeSoConIPduIdentifier(wrapper, identifier)

    def writeSoConIPduIdentifier(self, element: ET.Element, identifier: SoConIPduIdentifier):
        if identifier is not None:
            child_element = ET.SubElement(element, "SO-CON-I-PDU-IDENTIFIER")
            self.writeReferrable(child_element, identifier)
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID", cast(Integer, identifier.getHeaderId()))
            self.setChildElementOptionalTimeValue(child_element, "PDU-COLLECTION-PDU-TIMEOUT", identifier.getPduCollectionPduTimeout())
            self.setChildElementOptionalLiteral(child_element, "PDU-COLLECTION-SEMANTICS", identifier.getPduCollectionSemantics())
            self.setChildElementOptionalLiteral(child_element, "PDU-COLLECTION-TRIGGER", identifier.getPduCollectionTrigger())
            self.setChildElementOptionalRefType(child_element, "PDU-TRIGGERING-REF", identifier.getPduTriggeringRef())

    def writeStaticSocketConnection(self, element: ET.Element, connection: StaticSocketConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "STATIC-SOCKET-CONNECTION")
            self.writeIdentifiable(child_element, connection)
            refs = connection.getIPduIdentifierRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "I-PDU-IDENTIFIERS")
                for ref in refs:
                    conditional_element = ET.SubElement(refs_element, "SO-CON-I-PDU-IDENTIFIER-REF-CONDITIONAL")
                    self.setChildElementOptionalRefType(conditional_element, "SO-CON-I-PDU-IDENTIFIER-REF", ref)
            remoteAddressRef_value = connection.getRemoteAddressRef()
            if remoteAddressRef_value is not None:
                remote_element = ET.SubElement(child_element, "REMOTE-ADDRESSS")
                conditional_element = ET.SubElement(remote_element, "SOCKET-ADDRESS-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "SOCKET-ADDRESS-REF", remoteAddressRef_value)
            self.setChildElementOptionalTimeValue(child_element, "TCP-CONNECT-TIMEOUT", connection.getTcpConnectTimeout())
            self.setChildElementOptionalLiteral(child_element, "TCP-ROLE", connection.getTcpRole())

    def setIpv6DhcpServerConfiguration(self, element: ET.Element, key: str, config: Optional[Ipv6DhcpServerConfiguration]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeDescribable(child_element, config)
            self.setChildElementOptionalLiteral(child_element, "ADDRESS-RANGE-LOWER-BOUND", config.getAddressRangeLowerBound())
            self.setChildElementOptionalLiteral(child_element, "ADDRESS-RANGE-UPPER-BOUND", config.getAddressRangeUpperBound())
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-GATEWAY", config.getDefaultGateway())
            self.setChildElementOptionalTimeValue(child_element, "DEFAULT-LEASE-TIME", config.getDefaultLeaseTime())
            addresses = config.getDnsServerAddresses()
            if len(addresses) > 0:
                dns_element = ET.SubElement(child_element, "DNS-SERVER-ADDRESSES")
                for address in addresses:
                    self.setChildElementOptionalLiteral(dns_element, "DNS-SERVER-ADDRESS", address)
            self.setChildElementOptionalLiteral(child_element, "NETWORK-MASK", config.getNetworkMask())

    def writeVlanMembership(self, element: ET.Element, membership: VlanMembership):
        if membership is not None:
            child_element = ET.SubElement(element, "VLAN-MEMBERSHIP")
            self.setChildElementOptionalPositiveInteger(child_element, "DEFAULT-PRIORITY", cast(Integer, membership.getDefaultPriority()))
            self.setDhcpServerConfiguration(child_element, "DHCP-ADDRESS-ASSIGNMENT", membership.getDhcpAddressAssignment())
            self.setChildElementOptionalLiteral(child_element, "SEND-ACTIVITY", membership.getSendActivity())
            self.setChildElementOptionalRefType(child_element, "VLAN-REF", membership.getVlanRef())

    def writeCouplingPortVlanMemberships(self, element: ET.Element, port: CouplingPort):
        memberships = port.getVlanMemberships()
        if len(memberships) > 0:
            child_element = ET.SubElement(element, "VLAN-MEMBERSHIPS")
            for membership in memberships:
                if isinstance(membership, VlanMembership):
                    self.writeVlanMembership(child_element, membership)
                else:
                    self.notImplemented("Unsupported VlanMembership <%s>" % type(membership))

    def writeCouplingPort(self, element: ET.Element, port: CouplingPort):
        child_element = ET.SubElement(element, "COUPLING-PORT")
        # VARIATION-POINT is emitted after the COUPLING-PORT group attributes
        # (xml.sequenceOffset="10000" in AUTOSAR_00052.xsd group COUPLING-PORT).
        self.writeIdentifiable(child_element, port, write_variation_point=False)
        self.setChildElementOptionalLiteral(child_element, "CONNECTION-NEGOTIATION-BEHAVIOR", port.getConnectionNegotiationBehavior())
        self.setCouplingPortDetails(child_element, "COUPLING-PORT-DETAILS", port.getCouplingPortDetails())
        self.setChildElementOptionalLiteral(child_element, "COUPLING-PORT-ROLE", port.getCouplingPortRole())
        self.setChildElementOptionalRefType(child_element, "DEFAULT-VLAN-REF", port.getDefaultVlanRef())
        self.setChildElementOptionalLiteral(child_element, "MAC-LAYER-TYPE", port.getMacLayerType())

        refs = port.getMacMulticastAddressRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "MAC-MULTICAST-ADDRESS-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "MAC-MULTICAST-ADDRESS-REF", ref)

        props_list = port.getMacSecProps()
        if len(props_list) > 0:
            props_element = ET.SubElement(child_element, "MAC-SEC-PROPSS")
            for props in props_list:
                self.setMacSecProps(props_element, "MAC-SEC-PROPS", props)
        self.setChildElementOptionalLiteral(child_element, "PHYSICAL-LAYER-TYPE", port.getPhysicalLayerType())
        self.setPlcaProps(child_element, "PLCA-PROPS", port.getPlcaProps())

        refs = port.getPncMappingRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "PNC-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "PNC-MAPPING-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "RECEIVE-ACTIVITY", port.getReceiveActivity())
        self.writeCouplingPortVlanMemberships(child_element, port)
        self.setChildElementOptionalRefType(child_element, "VLAN-MODIFIER-REF", port.getVlanModifierRef())
        self.setChildElementOptionalRefType(child_element, "WAKEUP-SLEEP-ON-DATALINE-CONFIG-REF", port.getWakeupSleepOnDatalineConfigRef())
        self.writeVariationPointCapable(child_element, port)

    def writeEthernetCommunicationControllerCouplingPorts(self, element: ET.Element, controller: EthernetCommunicationController):
        ports = controller.getCouplingPorts()
        if len(ports) > 0:
            child_element = ET.SubElement(element, "COUPLING-PORTS")
            for port in ports:
                if isinstance(port, CouplingPort):
                    self.writeCouplingPort(child_element, port)
                else:
                    self.notImplemented("Unsupported Coupling Port <%s>" % type(port))

    def writeEcuInstanceAssociatedConsumedProvidedServiceInstanceGroupRefs(self, element: ET.Element, instance: EcuInstance):
        refs = instance.getAssociatedConsumedProvidedServiceInstanceGroupRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ASSOCIATED-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS")
            for ref in refs:
                conditional_tag = ET.SubElement(child_element, "CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP-REF", ref)

    def writeEcuInstanceEcuTaskProxyRefs(self, element: ET.Element, instance: EcuInstance):
        refs = instance.getEcuTaskProxyRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ECU-TASK-PROXY-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "ECU-TASK-PROXY-REF", ref)

    def writeEcuInstanceFirewallRuleRefs(self, element: ET.Element, instance: EcuInstance):
        refs = instance.getFirewallRuleRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "FIREWALL-RULE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "FIREWALL-RULE-REF", ref)

    def writePrivacyLevel(self, element: ET.Element, privacy_level: Optional[PrivacyLevel]):
        if privacy_level is not None:
            child_element = ET.SubElement(element, "PRIVACY-LEVEL")
            self.setChildElementOptionalRefType(child_element, "COMPU-METHOD-REF", privacy_level.getCompuMethodRef())
            self.setChildElementOptionalPositiveInteger(child_element, "PRIVACY-LEVEL", privacy_level.getPrivacyLevel())

    def writeDltArgument(self, element: ET.Element, argument: DltArgument):
        child_element = ET.SubElement(element, "DLT-ARGUMENT")
        self.writeIdentifiable(child_element, argument)
        entries = argument.getDltArgumentEntries()
        if len(entries) > 0:
            entries_element = ET.SubElement(child_element, "DLT-ARGUMENT-ENTRYS")
            for entry in entries:
                self.writeDltArgument(entries_element, entry)
        self.setChildElementOptionalPositiveInteger(child_element, "LENGTH", cast(Integer, argument.getLength()))
        self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION", argument.getNetworkRepresentation())
        self.setChildElementOptionalBooleanValue(child_element, "OPTIONAL", argument.getOptional())
        self.setChildElementOptionalBooleanValue(child_element, "PREDEFINED-TEXT", argument.getPredefinedText())
        self.setChildElementOptionalBooleanValue(child_element, "VARIABLE-LENGTH", argument.getVariableLength())

    def writeDltMessage(self, element: ET.Element, message: DltMessage):
        child_element = ET.SubElement(element, "DLT-MESSAGE")
        self.writeIdentifiable(child_element, message)
        arguments = message.getDltArguments()
        if len(arguments) > 0:
            arguments_element = ET.SubElement(child_element, "DLT-ARGUMENTS")
            for argument in arguments:
                self.writeDltArgument(arguments_element, argument)
        self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-ID", cast(Integer, message.getMessageId()))
        self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-LINE-NUMBER", cast(Integer, message.getMessageLineNumber()))
        self.setChildElementOptionalString(child_element, "MESSAGE-SOURCE-FILE", message.getMessageSourceFile())
        self.setChildElementOptionalString(child_element, "MESSAGE-TYPE-INFO", message.getMessageTypeInfo())
        privacyLevel_value = message.getPrivacyLevel()
        if privacyLevel_value is not None:
            self.writePrivacyLevel(child_element, privacyLevel_value)

    def writeDltContext(self, element: ET.Element, context: DltContext):
        child_element = ET.SubElement(element, "DLT-CONTEXT")
        self.writeIdentifiable(child_element, context)
        self.setChildElementOptionalString(child_element, "CONTEXT-DESCRIPTION", context.getContextDescription())
        self.setChildElementOptionalString(child_element, "CONTEXT-ID", context.getContextId())
        refs = context.getDltMessageRefs()
        if len(refs) > 0:
            messages_element = ET.SubElement(child_element, "DLT-MESSAGES")
            for ref in refs:
                conditional_element = ET.SubElement(messages_element, "DLT-MESSAGE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "DLT-MESSAGE-REF", ref)

    def writeDltApplication(self, element: ET.Element, application: DltApplication):
        child_element = ET.SubElement(element, "DLT-APPLICATION")
        self.writeIdentifiable(child_element, application)
        self.setChildElementOptionalString(child_element, "APPLICATION-DESCRIPTION", application.getApplicationDescription())
        self.setChildElementOptionalString(child_element, "APPLICATION-ID", application.getApplicationId())
        refs = application.getContextRefs()
        if len(refs) > 0:
            contexts_element = ET.SubElement(child_element, "CONTEXTS")
            for ref in refs:
                conditional_element = ET.SubElement(contexts_element, "DLT-CONTEXT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "DLT-CONTEXT-REF", ref)

    def writeDltEcu(self, element: ET.Element, ecu: DltEcu):
        child_element = ET.SubElement(element, "DLT-ECU")
        self.writeIdentifiable(child_element, ecu)
        applications = ecu.getApplications()
        if len(applications) > 0:
            applications_element = ET.SubElement(child_element, "APPLICATIONS")
            for application in applications:
                self.writeDltApplication(applications_element, application)
        self.setChildElementOptionalString(child_element, "ECU-ID", ecu.getEcuId())

    def writeDltLogChannel(self, element: ET.Element, channel: DltLogChannel):
        child_element = ET.SubElement(element, "DLT-LOG-CHANNEL")
        self.writeIdentifiable(child_element, channel)
        context_refs = channel.getApplicationContextRefs()
        if len(context_refs) > 0:
            contexts_element = ET.SubElement(child_element, "APPLICATION-CONTEXT-REFS")
            for ref in context_refs:
                self.setChildElementOptionalRefType(contexts_element, "APPLICATION-CONTEXT-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "DEFAULT-TRACE-STATE", channel.getDefaultTraceState())
        message_refs = channel.getDltMessageRefs()
        if len(message_refs) > 0:
            messages_element = ET.SubElement(child_element, "DLT-MESSAGE-REFS")
            for ref in message_refs:
                self.setChildElementOptionalRefType(messages_element, "DLT-MESSAGE-REF", ref)
        self.setChildElementOptionalString(child_element, "LOG-CHANNEL-ID", channel.getLogChannelId())
        self.setChildElementOptionalLiteral(child_element, "LOG-TRACE-DEFAULT-LOG-THRESHOLD", channel.getLogTraceDefaultLogThreshold())
        self.setChildElementOptionalBooleanValue(child_element, "NON-VERBOSE-MODE", channel.getNonVerboseMode())
        self.setChildElementOptionalRefType(child_element, "RX-PDU-TRIGGERING-REF", channel.getRxPduTriggeringRef())
        self.setChildElementOptionalBooleanValue(child_element, "SEGMENTATION-SUPPORTED", channel.getSegmentationSupported())
        self.setChildElementOptionalRefType(child_element, "TX-PDU-TRIGGERING-REF", channel.getTxPduTriggeringRef())

    def writeDltConfig(self, element: ET.Element, config: Optional[DltConfig]):
        if config is not None:
            child_element = ET.SubElement(element, "DLT-CONFIG")
            self.writeARObject(child_element, config)
            self.setChildElementOptionalRefType(child_element, "DLT-ECU-REF", config.getDltEcuRef())
            channels = config.getDltLogChannels()
            if len(channels) > 0:
                channels_element = ET.SubElement(child_element, "DLT-LOG-CHANNELS")
                for channel in channels:
                    if isinstance(channel, DltLogChannel):
                        self.writeDltLogChannel(channels_element, channel)
                    else:
                        self.notImplemented("Unsupported DltConfig DltLogChannel <%s>" % type(channel))
            self.setChildElementOptionalBooleanValue(child_element, "SESSION-ID-SUPPORT", config.getSessionIdSupport())
            self.setChildElementOptionalBooleanValue(child_element, "TIMESTAMP-SUPPORT", config.getTimestampSupport())

    def writeClientIdRange(self, element: ET.Element, id_range: Optional[ClientIdRange]):
        if id_range is not None:
            child_element = ET.SubElement(element, "CLIENT-ID-RANGE")
            self.setChildLimitElement(child_element, "LOWER-LIMIT", id_range.getLowerLimit())
            self.setChildLimitElement(child_element, "UPPER-LIMIT", id_range.getUpperLimit())

    def writeTriggerToSignalMapping(self, element: ET.Element, mapping: TriggerToSignalMapping):
        child_element = ET.SubElement(element, "TRIGGER-TO-SIGNAL-MAPPING")
        self.writeDataMapping(child_element, mapping)
        self.setTriggerInSystemInstanceRef(child_element, "TRIGGER-IREF", mapping.getTriggerIRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeClientServerToSignalMapping(self, element: ET.Element, mapping: ClientServerToSignalMapping):
        child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-MAPPING")
        self.writeDataMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CALL-SIGNAL-REF", mapping.getCallSignalRef())
        self.setOperationInSystemInstanceRef(child_element, "CLIENT-SERVER-OPERATION-IREF", mapping.getClientServerOperationIRef())
        self.setChildElementOptionalRefType(child_element, "RETURN-SIGNAL-REF", mapping.getReturnSignalRef())

    def writeSenderReceiverCompositeElementToSignalMapping(self, element: ET.Element, mapping: SenderReceiverCompositeElementToSignalMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-COMPOSITE-ELEMENT-TO-SIGNAL-MAPPING")
        self.writeDataMapping(child_element, mapping)
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())
        type_mapping = mapping.getTypeMapping()
        if type_mapping is not None:
            complex_element = ET.SubElement(child_element, "TYPE-MAPPING")
            if isinstance(type_mapping, SenderRecArrayTypeMapping):
                self.writeSenderRecArrayTypeMapping(complex_element, type_mapping)
            elif isinstance(type_mapping, SenderRecRecordTypeMapping):
                self.writeSenderRecRecordTypeMapping(complex_element, type_mapping)
            else:
                self.notImplemented("Unsupported Type Mapping %s" % type(type_mapping))

    def writeDdsCpISignalToDdsTopicMapping(self, element: ET.Element, mapping: DdsCpISignalToDdsTopicMapping):
        child_element = ET.SubElement(element, "DDS-CP-I-SIGNAL-TO-DDS-TOPIC-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DDS-TOPIC-REF", mapping.getDdsTopicRef())
        self.setChildElementOptionalRefType(child_element, "I-SIGNAL-REF", mapping.getISignalRef())

    def writeSystemMappingDdsISignalToTopicMappings(self, element: ET.Element, system_mapping: SystemMapping):
        topic_mappings = system_mapping.getDdsISignalToTopicMappings()
        if len(topic_mappings) > 0:
            child_element = ET.SubElement(element, "DDS-I-SIGNAL-TO-TOPIC-MAPPINGS")
            for topic_mapping in topic_mappings:
                if isinstance(topic_mapping, DdsCpISignalToDdsTopicMapping):
                    self.writeDdsCpISignalToDdsTopicMapping(child_element, topic_mapping)
                else:
                    self.notImplemented("Unsupported DdsISignalToTopicMapping %s" % type(topic_mapping))

    def writeApplicationPartition(self, element: ET.Element, app_partition: ApplicationPartition):
        if app_partition is not None:
            child_element = ET.SubElement(element, "APPLICATION-PARTITION")
            self.writeIdentifiable(child_element, app_partition)

    def writeApplicationPartitionToEcuPartitionMapping(self, element: ET.Element, mapping: ApplicationPartitionToEcuPartitionMapping):
        child_element = ET.SubElement(element, "APPLICATION-PARTITION-TO-ECU-PARTITION-MAPPING")
        self.writeIdentifiable(child_element, mapping, write_variation_point=False)
        refs = mapping.getApplicationPartitionRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "APPLICATION-PARTITION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "APPLICATION-PARTITION-REF", ref)
        self.setChildElementOptionalRefType(child_element, "ECU-PARTITION-REF", mapping.getEcuPartitionRef())
        self.writeVariationPointCapable(child_element, mapping)

    def writeSystemMappingApplicationPartitionToEcuPartitionMappings(self, element: ET.Element, mapping: SystemMapping):
        partition_mappings = mapping.getApplicationPartitionToEcuPartitionMappings()
        if len(partition_mappings) > 0:
            mappings_tag = ET.SubElement(element, "APPLICATION-PARTITION-TO-ECU-PARTITION-MAPPINGS")
            for partition_mapping in partition_mappings:
                self.writeApplicationPartitionToEcuPartitionMapping(mappings_tag, partition_mapping)

    def writeAppOsTaskProxyToEcuTaskProxyMapping(self, element: ET.Element, mapping: AppOsTaskProxyToEcuTaskProxyMapping):
        child_element = ET.SubElement(element, "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "APP-TASK-PROXY-REF", mapping.getAppTaskProxyRef())
        self.setChildElementOptionalRefType(child_element, "ECU-TASK-PROXY-REF", mapping.getEcuTaskProxyRef())
        self.setChildElementOptionalIntegerValue(child_element, "OFFSET", mapping.getOffset())

    def writeRteEventInCompositionToOsTaskProxyMapping(self, element: ET.Element, mapping: RteEventInCompositionToOsTaskProxyMapping):
        child_element = ET.SubElement(element, "RTE-EVENT-IN-COMPOSITION-TO-OS-TASK-PROXY-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", mapping.getOffset())
        self.setChildElementOptionalRefType(child_element, "OS-TASK-PROXY-REF", mapping.getOsTaskProxyRef())
        self.setRteEventInCompositionInstanceRef(child_element, "RTE-EVENT-IREF", mapping.getRteEventIRef())

    def writeRteEventInCompositionSeparation(self, element: ET.Element, separation: RteEventInCompositionSeparation):
        child_element = ET.SubElement(element, "RTE-EVENT-IN-COMPOSITION-SEPARATION")
        self.writeIdentifiable(child_element, separation)
        irefs = separation.getRteEventIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "RTE-EVENT-IREFS")
            for iref in irefs:
                self.setRteEventInCompositionInstanceRef(irefs_tag, "RTE-EVENT-IREF", iref)

    def writeRteEventInSystemToOsTaskProxyMapping(self, element: ET.Element, mapping: RteEventInSystemToOsTaskProxyMapping):
        child_element = ET.SubElement(element, "RTE-EVENT-IN-SYSTEM-TO-OS-TASK-PROXY-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalIntegerValue(child_element, "OFFSET", mapping.getOffset())
        self.setChildElementOptionalRefType(child_element, "OS-TASK-PROXY-REF", mapping.getOsTaskProxyRef())
        self.setRteEventInSystemInstanceRef(child_element, "RTE-EVENT-IREF", mapping.getRteEventIRef())

    def writeRteEventInSystemSeparation(self, element: ET.Element, separation: RteEventInSystemSeparation):
        child_element = ET.SubElement(element, "RTE-EVENT-IN-SYSTEM-SEPARATION")
        self.writeIdentifiable(child_element, separation)
        irefs = separation.getRteEventIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "RTE-EVENT-IREFS")
            for iref in irefs:
                self.setRteEventInSystemInstanceRef(irefs_tag, "RTE-EVENT-IREF", iref)

    def writeSystemMappingRteEventSeparations(self, element: ET.Element, mapping: SystemMapping):
        separations = mapping.getRteEventSeparations()
        if len(separations) > 0:
            separations_tag = ET.SubElement(element, "RTE-EVENT-SEPARATIONS")
            for separation in separations:
                self.writeRteEventInSystemSeparation(separations_tag, separation)

    def writeSystemMappingRteEventToOsTaskProxyMappings(self, element: ET.Element, mapping: SystemMapping):
        rte_event_mappings = mapping.getRteEventToOsTaskProxyMappings()
        if len(rte_event_mappings) > 0:
            mappings_tag = ET.SubElement(element, "RTE-EVENT-TO-OS-TASK-PROXY-MAPPINGS")
            for rte_event_mapping in rte_event_mappings:
                self.writeRteEventInSystemToOsTaskProxyMapping(mappings_tag, rte_event_mapping)

    def writeSystemMappingAppOsTaskProxyToEcuTaskProxyMappings(self, element: ET.Element, mapping: SystemMapping):
        app_ecu_mappings = mapping.getAppOsTaskProxyToEcuTaskProxyMappings()
        if len(app_ecu_mappings) > 0:
            mappings_tag = ET.SubElement(element, "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPINGS")
            for app_ecu_mapping in app_ecu_mappings:
                self.writeAppOsTaskProxyToEcuTaskProxyMapping(mappings_tag, app_ecu_mapping)

    def writeSystemMappingJ1939ControllerApplicationToJ1939NmNodeMappings(self, element: ET.Element, mapping: SystemMapping):
        j1939_mappings = mapping.getJ1939ControllerApplicationToJ1939NmNodeMappings()
        if len(j1939_mappings) > 0:
            mappings_tag = ET.SubElement(element, "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NM-NODE-MAPPINGS")
            for j1939_mapping in j1939_mappings:
                self.writeJ1939ControllerApplicationToJ1939NmNodeMapping(mappings_tag, j1939_mapping)

    def writeJ1939ControllerApplicationToJ1939NmNodeMapping(self, element: ET.Element, j1939_mapping: J1939ControllerApplicationToJ1939NmNodeMapping):
        child_element = ET.SubElement(element, "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NM-NODE-MAPPING")
        self.writeARObject(child_element, j1939_mapping)
        self.setChildElementOptionalRefType(child_element, "J-1939-CONTROLLER-APPLICATION-REF", j1939_mapping.getJ1939ControllerApplicationRef())
        self.setChildElementOptionalRefType(child_element, "J-1939-NM-NODE-REF", j1939_mapping.getJ1939NmNodeRef())

    def writePortElementToCommunicationResourceMapping(self, element: ET.Element, mapping: PortElementToCommunicationResourceMapping):
        self.writeIdentifiable(element, mapping)
        self.setOperationInSystemInstanceRef(element, "CLIENT-SERVER-OPERATION-IREF", mapping.getClientServerOperationIRef())
        self.setChildElementOptionalRefType(element, "COMMUNICATION-RESOURCE-REF", mapping.getCommunicationResourceRef())
        self.setModeDeclarationGroupPrototypeInSystemInstanceRef(element, "MODE-DECLARATION-GROUP-PROTOTYPE-IREF", mapping.getModeDeclarationGroupPrototypeIRef())
        self.setParameterDataPrototypeInSystemInstanceRef(element, "PARAMETER-DATA-PROTOTYPE-IREF", mapping.getParameterDataPrototypeIRef())
        self.setTriggerInSystemInstanceRef(element, "TRIGGER-IREF", mapping.getTriggerIRef())
        self.setVariableDataPrototypeInSystemInstanceRef(element, "VARIABLE-DATA-PROTOTYPE-IREF", mapping.getVariableDataPrototypeIRef())

    def writeSystemMappingPortElementToComResourceMappings(self, element: ET.Element, mapping: SystemMapping):
        port_mappings = mapping.getPortElementToComResourceMappings()
        if len(port_mappings) > 0:
            mappings_tag = ET.SubElement(element, "PORT-ELEMENT-TO-COM-RESOURCE-MAPPINGS")
            for port_mapping in port_mappings:
                child_element = ET.SubElement(mappings_tag, "PORT-ELEMENT-TO-COMMUNICATION-RESOURCE-MAPPING")
                self.writePortElementToCommunicationResourceMapping(child_element, port_mapping)

    def writeSystemMappingSwcToApplicationPartitionMappings(self, element: ET.Element, mapping: SystemMapping):
        swc_mappings = mapping.getSwcToApplicationPartitionMappings()
        if len(swc_mappings) > 0:
            mappings_tag = ET.SubElement(element, "SWC-TO-APPLICATION-PARTITION-MAPPINGS")
            for swc_mapping in swc_mappings:
                self.writeSwcToApplicationPartitionMapping(mappings_tag, swc_mapping)

    def writeSwcToApplicationPartitionMapping(self, element: ET.Element, mapping: SwcToApplicationPartitionMapping):
        child_element = ET.SubElement(element, "SWC-TO-APPLICATION-PARTITION-MAPPING")
        self.writeIdentifiable(child_element, mapping, write_variation_point=False)
        self.setChildElementOptionalRefType(child_element, "APPLICATION-PARTITION-REF", mapping.getApplicationPartitionRef())
        self.setComponentInSystemInstanceRef(child_element, "SW-COMPONENT-PROTOTYPE-IREF", mapping.getSwComponentPrototypeIRef())
        self.writeVariationPointCapable(child_element, mapping)

    def writeComManagementMapping(self, element: ET.Element, mapping: ComManagementMapping):
        self.writeIdentifiable(element, mapping, write_variation_point=False)
        refs = mapping.getComManagementGroupRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "COM-MANAGEMENT-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "COM-MANAGEMENT-GROUP-REF", ref)
        irefs = mapping.getComManagementPortGroupIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(element, "COM-MANAGEMENT-PORT-GROUP-IREFS")
            for iref in irefs:
                self.setPortGroupInSystemInstanceRef(irefs_tag, "COM-MANAGEMENT-PORT-GROUP-IREF", iref)
        refs = mapping.getPhysicalChannelRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "PHYSICAL-CHANNEL-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PHYSICAL-CHANNEL-REF", ref)
        self.writeVariationPoint(element, mapping.getVariationPoint())

    def writeSystemMappingComManagementMappings(self, element: ET.Element, mapping: SystemMapping):
        com_mappings = mapping.getComManagementMappings()
        if len(com_mappings) > 0:
            mappings_tag = ET.SubElement(element, "COM-MANAGEMENT-MAPPINGS")
            for com_mapping in com_mappings:
                child_element = ET.SubElement(mappings_tag, "COM-MANAGEMENT-MAPPING")
                self.writeComManagementMapping(child_element, com_mapping)

    def writeSystemMappingCryptoServiceMappings(self, element: ET.Element, mapping: SystemMapping):
        crypto_mappings = mapping.getCryptoServiceMappings()
        if len(crypto_mappings) > 0:
            mappings_tag = ET.SubElement(element, "CRYPTO-SERVICE-MAPPINGS")
            for crypto_mapping in crypto_mappings:
                if isinstance(crypto_mapping, SecOcCryptoServiceMapping):
                    child_element = ET.SubElement(mappings_tag, "SEC-OC-CRYPTO-SERVICE-MAPPING")
                    self.writeSecOcCryptoServiceMapping(child_element, crypto_mapping)
                elif isinstance(crypto_mapping, TlsCryptoServiceMapping):
                    child_element = ET.SubElement(mappings_tag, "TLS-CRYPTO-SERVICE-MAPPING")
                    self.writeTlsCryptoServiceMapping(child_element, crypto_mapping)
                else:
                    self.notImplemented("Unsupported CryptoServiceMapping %s" % type(crypto_mapping))

    def writeCryptoEllipticCurveProps(self, element: ET.Element, props: CryptoEllipticCurveProps):
        self.logger.debug("Write CryptoEllipticCurveProps <%s>" % props.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-ELLIPTIC-CURVE-PROPS")
        self.writeIdentifiable(child_element, props)
        self.setChildElementOptionalPositiveInteger(child_element, "NAMED-CURVE-ID", cast(Integer, props.getNamedCurveId()))

    def writeCryptoSignatureScheme(self, element: ET.Element, scheme: CryptoSignatureScheme):
        self.logger.debug("Write CryptoSignatureScheme <%s>" % scheme.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SIGNATURE-SCHEME")
        self.writeIdentifiable(child_element, scheme)
        self.setChildElementOptionalPositiveInteger(child_element, "SIGNATURE-SCHEME-ID", cast(Integer, scheme.getSignatureSchemeId()))

    def writeIPSecRule(self, parent: ET.Element, rule: IPSecRule):
        self.logger.debug("Write IPSecRule <%s>" % rule.getShortName())
        element = ET.SubElement(parent, "IP-SEC-RULE")
        self.writeIdentifiable(element, rule)
        self.setChildElementOptionalLiteral(element, "DIRECTION", rule.getDirection())
        self.setChildElementOptionalLiteral(element, "HEADER-TYPE", rule.getHeaderType())
        self.setChildElementOptionalLiteral(element, "IP-PROTOCOL", rule.getIpProtocol())
        refs = rule.getLocalCertificateRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "LOCAL-CERTIFICATE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "LOCAL-CERTIFICATE-REF", ref)
        self.setChildElementOptionalString(element, "LOCAL-ID", rule.getLocalId())
        self.setChildElementOptionalPositiveInteger(element, "LOCAL-PORT-RANGE-END", cast(Integer, rule.getLocalPortRangeEnd()))
        self.setChildElementOptionalPositiveInteger(element, "LOCAL-PORT-RANGE-START", cast(Integer, rule.getLocalPortRangeStart()))
        self.setChildElementOptionalLiteral(element, "MODE", rule.getMode())
        self.setChildElementOptionalLiteral(element, "POLICY", rule.getPolicy())
        self.setChildElementOptionalRefType(element, "PRE-SHARED-KEY-REF", rule.getPreSharedKeyRef())
        self.setChildElementOptionalPositiveInteger(element, "PRIORITY", cast(Integer, rule.getPriority()))
        refs = rule.getRemoteCertificateRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "REMOTE-CERTIFICATE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "REMOTE-CERTIFICATE-REF", ref)
        self.setChildElementOptionalString(element, "REMOTE-ID", rule.getRemoteId())
        refs = rule.getRemoteIpAddressRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "REMOTE-IP-ADDRESS-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "REMOTE-IP-ADDRESS-REF", ref)
        self.setChildElementOptionalPositiveInteger(element, "REMOTE-PORT-RANGE-END", cast(Integer, rule.getRemotePortRangeEnd()))
        self.setChildElementOptionalPositiveInteger(element, "REMOTE-PORT-RANGE-START", cast(Integer, rule.getRemotePortRangeStart()))

    def writeIPSecConfigProps(self, parent: ET.Element, props: IPSecConfigProps):
        self.logger.debug("Write IPSecConfigProps <%s>" % props.getShortName())
        element = ET.SubElement(parent, "IP-SEC-CONFIG-PROPS")
        self.writeIdentifiable(element, props)
        names = props.getAhCipherSuiteNames()
        if len(names) > 0:
            names_tag = ET.SubElement(element, "AH-CIPHER-SUITE-NAMES")
            for name in names:
                self.setChildElementOptionalString(names_tag, "AH-CIPHER-SUITE-NAME", name)
        self.setChildElementOptionalLiteral(element, "DPD-ACTION", props.getDpdAction())
        self.setChildElementOptionalTimeValue(element, "DPD-DELAY", props.getDpdDelay())
        names = props.getEspCipherSuiteNames()
        if len(names) > 0:
            names_tag = ET.SubElement(element, "ESP-CIPHER-SUITE-NAMES")
            for name in names:
                self.setChildElementOptionalString(names_tag, "ESP-CIPHER-SUITE-NAME", name)
        self.setChildElementOptionalString(element, "IKE-CIPHER-SUITE-NAME", props.getIkeCipherSuiteName())
        self.setChildElementOptionalTimeValue(element, "IKE-OVER-TIME", props.getIkeOverTime())
        self.setChildElementOptionalPositiveInteger(element, "IKE-RAND-TIME", cast(Integer, props.getIkeRandTime()))
        self.setChildElementOptionalTimeValue(element, "IKE-REAUTH-TIME", props.getIkeReauthTime())
        self.setChildElementOptionalTimeValue(element, "IKE-REKEY-TIME", props.getIkeRekeyTime())
        self.setChildElementOptionalPositiveInteger(element, "SA-OVER-TIME", cast(Integer, props.getSaOverTime()))
        self.setChildElementOptionalTimeValue(element, "SA-RAND-TIME", props.getSaRandTime())
        self.setChildElementOptionalTimeValue(element, "SA-REKEY-TIME", props.getSaRekeyTime())

    def writeIPSecConfig(self, parent: ET.Element, config: IPSecConfig):
        self.logger.debug("Write IPSecConfig")
        element = ET.SubElement(parent, "IP-SEC-CONFIG")
        self.setChildElementOptionalRefType(element, "IP-SEC-CONFIG-PROPS-REF", config.getIpSecConfigPropsRef())
        rules = config.getIPSecRules()
        if len(rules) > 0:
            rules_tag = ET.SubElement(element, "IP-SEC-RULES")
            for rule in rules:
                self.writeIPSecRule(rules_tag, rule)

    def writeCryptoServiceCertificate(self, element: ET.Element, certificate: CryptoServiceCertificate):
        self.logger.debug("Write CryptoServiceCertificate <%s>" % certificate.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-CERTIFICATE")
        self.writeIdentifiable(child_element, certificate)
        self.setChildElementOptionalLiteral(child_element, "ALGORITHM-FAMILY", certificate.getAlgorithmFamily())
        self.setChildElementOptionalLiteral(child_element, "FORMAT", certificate.getFormat())
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-LENGTH", cast(Integer, certificate.getMaximumLength()))
        self.setChildElementOptionalRefType(child_element, "NEXT-HIGHER-CERTIFICATE-REF", certificate.getNextHigherCertificateRef())
        self.setChildElementOptionalString(child_element, "SERVER-NAME-IDENTIFICATION", certificate.getServerNameIdentification())

    def writeCryptoServicePrimitive(self, element: ET.Element, primitive: CryptoServicePrimitive):
        self.logger.debug("Write CryptoServicePrimitive <%s>" % primitive.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-PRIMITIVE")
        self.writeIdentifiable(child_element, primitive)
        self.setChildElementOptionalString(child_element, "ALGORITHM-FAMILY", primitive.getAlgorithmFamily())
        self.setChildElementOptionalString(child_element, "ALGORITHM-MODE", primitive.getAlgorithmMode())
        self.setChildElementOptionalString(child_element, "ALGORITHM-SECONDARY-FAMILY", primitive.getAlgorithmSecondaryFamily())

    def writeCryptoServiceKey(self, element: ET.Element, key: CryptoServiceKey):
        self.logger.debug("writeCryptoServiceKey %s" % key.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-KEY")
        self.writeIdentifiable(child_element, key)
        self.setChildElementOptionalString(child_element, "ALGORITHM-FAMILY", key.getAlgorithmFamily())
        self.setChildValueSpecification(child_element, "DEVELOPMENT-VALUE", key.getDevelopmentValue())
        self.setChildElementOptionalLiteral(child_element, "KEY-GENERATION", key.getKeyGeneration())
        self.setChildElementOptionalString(child_element, "KEY-STORAGE-TYPE", key.getKeyStorageType())
        self.setChildElementOptionalPositiveInteger(child_element, "LENGTH", cast(Integer, key.getLength()))

    def writeCryptoServiceQueue(self, element: ET.Element, queue: CryptoServiceQueue):
        self.logger.debug("writeCryptoServiceQueue %s" % queue.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-QUEUE")
        self.writeIdentifiable(child_element, queue)
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-SIZE", cast(Integer, queue.getQueueSize()))

    def writeGeneralPurposeConnection(self, element: ET.Element, connection: GeneralPurposeConnection):
        self.logger.debug("writeGeneralPurposeConnection %s" % connection.getShortName())
        child_element = ET.SubElement(element, "GENERAL-PURPOSE-CONNECTION")
        self.writeIdentifiable(child_element, connection)
        refs = connection.getPduTriggeringRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "PDU-TRIGGERING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PDU-TRIGGERING-REF", ref)

    def writeSecOcCryptoServiceMapping(self, element: ET.Element, mapping: SecOcCryptoServiceMapping):
        self.writeIdentifiable(element, mapping)
        self.setChildElementOptionalRefType(element, "AUTHENTICATION-REF", mapping.getAuthenticationRef())
        self.setChildElementOptionalRefType(element, "CRYPTO-SERVICE-KEY-REF", mapping.getCryptoServiceKeyRef())
        self.setChildElementOptionalRefType(element, "CRYPTO-SERVICE-QUEUE-REF", mapping.getCryptoServiceQueueRef())

    def writeTlsCryptoServiceMapping(self, element: ET.Element, mapping: TlsCryptoServiceMapping):
        self.writeIdentifiable(element, mapping)
        refs = mapping.getKeyExchangeRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "KEY-EXCHANGE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "KEY-EXCHANGE-REF", ref)
        cipher_suites = mapping.getTlsCipherSuites()
        if len(cipher_suites) > 0:
            suites_tag = ET.SubElement(element, "TLS-CIPHER-SUITES")
            for cipher_suite in cipher_suites:
                self.writeTlsCryptoCipherSuite(suites_tag, cipher_suite)
        self.setChildElementOptionalBooleanValue(element, "USE-CLIENT-AUTHENTICATION-REQUEST", mapping.getUseClientAuthenticationRequest())
        self.setChildElementOptionalBooleanValue(element, "USE-SECURITY-EXTENSION-RECORD-SIZE-LIMIT", mapping.getUseSecurityExtensionRecordSizeLimit())

    def writeTlsCryptoCipherSuite(self, parent: ET.Element, cipher_suite: TlsCryptoCipherSuite):
        self.logger.debug("Write TlsCryptoCipherSuite <%s>" % cipher_suite.getShortName())
        element = ET.SubElement(parent, "TLS-CRYPTO-CIPHER-SUITE")
        self.writeIdentifiable(element, cipher_suite)
        self.setChildElementOptionalRefType(element, "AUTHENTICATION-REF", cipher_suite.getAuthenticationRef())
        self.setChildElementOptionalRefType(element, "CERTIFICATE-REF", cipher_suite.getCertificateRef())
        self.setChildElementOptionalPositiveInteger(element, "CIPHER-SUITE-ID", cast(Integer, cipher_suite.getCipherSuiteId()))
        self.setChildElementOptionalString(element, "CIPHER-SUITE-SHORT-LABEL", cipher_suite.getCipherSuiteShortLabel())
        refs = cipher_suite.getEllipticCurveRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "ELLIPTIC-CURVE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "ELLIPTIC-CURVE-REF", ref)
        self.setChildElementOptionalRefType(element, "ENCRYPTION-REF", cipher_suite.getEncryptionRef())
        refs = cipher_suite.getKeyExchangeAuthenticationRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "KEY-EXCHANGE-AUTHENTICATION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "KEY-EXCHANGE-AUTHENTICATION-REF", ref)
        refs = cipher_suite.getKeyExchangeRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "KEY-EXCHANGE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "KEY-EXCHANGE-REF", ref)
        self.setChildElementOptionalPositiveInteger(element, "PRIORITY", cipher_suite.getPriority())
        props_value = cipher_suite.getProps()
        if props_value is not None:
            self.writeTlsCryptoCipherSuiteProps(element, props_value)
        pskIdentity_value = cipher_suite.getPskIdentity()
        if pskIdentity_value is not None:
            self.writeTlsPskIdentity(element, pskIdentity_value)
        self.setChildElementOptionalRefType(element, "REMOTE-CERTIFICATE-REF", cipher_suite.getRemoteCertificateRef())
        refs = cipher_suite.getSignatureSchemeRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "SIGNATURE-SCHEME-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "SIGNATURE-SCHEME-REF", ref)
        self.setChildElementOptionalLiteral(element, "VERSION", cipher_suite.getVersion())

    def writeTlsPskIdentity(self, parent: ET.Element, psk_identity: Optional[TlsPskIdentity]):
        if psk_identity is not None:
            element = ET.SubElement(parent, "PSK-IDENTITY")
            self.setChildElementOptionalRefType(element, "PRE-SHARED-KEY-REF", psk_identity.getPreSharedKeyRef())
            self.setChildElementOptionalString(element, "PSK-IDENTITY", psk_identity.getPskIdentity())
            self.setChildElementOptionalString(element, "PSK-IDENTITY-HINT", psk_identity.getPskIdentityHint())

    def writeTlsCryptoCipherSuiteProps(self, parent: ET.Element, cipher_suite_props: Optional[TlsCryptoCipherSuiteProps]):
        if cipher_suite_props is not None:
            element = ET.SubElement(parent, "PROPS")
            self.writeIdentifiable(element, cipher_suite_props)
            self.setChildElementOptionalBooleanValue(element, "TCP-IP-TLS-USE-SECURITY-EXTENSION-FORCE-ENCRYPT-THEN-MAC", cipher_suite_props.getTcpIpTlsUseSecurityExtensionForceEncryptThenMac())

    def writeTlvDataIdDefinition(self, parent: ET.Element, tlv_data_id_definition: TlvDataIdDefinition):
        element = ET.SubElement(parent, "TLV-DATA-ID-DEFINITION")
        self.setChildElementOptionalPositiveInteger(element, "ID", cast(Integer, tlv_data_id_definition.getId()))
        self.setChildElementOptionalRefType(element, "TLV-ARGUMENT-REF", tlv_data_id_definition.getTlvArgumentRef())
        self.setChildElementOptionalRefType(element, "TLV-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF", tlv_data_id_definition.getTlvImplementationDataTypeElementRef())
        self.setChildElementOptionalRefType(element, "TLV-RECORD-ELEMENT-REF", tlv_data_id_definition.getTlvRecordElementRef())

    def writeTlvDataIdDefinitionSetTlvDataIdDefinitions(self, element: ET.Element, tlv_data_id_definition_set: TlvDataIdDefinitionSet):
        definitions = tlv_data_id_definition_set.getTlvDataIdDefinitions()
        if len(definitions) > 0:
            child_element = ET.SubElement(element, "TLV-DATA-ID-DEFINITIONS")
            for tlv_data_id_definition in definitions:
                if isinstance(tlv_data_id_definition, TlvDataIdDefinition):
                    self.writeTlvDataIdDefinition(child_element, tlv_data_id_definition)
                else:
                    self.notImplemented("Unsupported TlvDataIdDefinition <%s>" % type(tlv_data_id_definition))

    def writeTlvDataIdDefinitionSet(self, element: ET.Element, tlv_data_id_definition_set: TlvDataIdDefinitionSet):
        if tlv_data_id_definition_set is not None:
            child_element = ET.SubElement(element, "TLV-DATA-ID-DEFINITION-SET")
            self.writeIdentifiable(child_element, tlv_data_id_definition_set)
            self.writeTlvDataIdDefinitionSetTlvDataIdDefinitions(child_element, tlv_data_id_definition_set)

    def writeSystemClientIdDefinitionSetRefs(self, element: ET.Element, system: System):
        refs = system.getClientIdDefinitionSetRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "CLIENT-ID-DEFINITION-SET-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "CLIENT-ID-DEFINITION-SET-REF", ref)

    def writeSystemInterpolationRoutineMappingSetRefs(self, element: ET.Element, system: System):
        refs = system.getInterpolationRoutineMappingSetRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "INTERPOLATION-ROUTINE-MAPPING-SET-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "INTERPOLATION-ROUTINE-MAPPING-SET-REF", ref)

    def writeJ1939SharedAddressCluster(self, element: ET.Element, cluster: J1939SharedAddressCluster):
        self.writeIdentifiable(element, cluster, write_variation_point=False)
        refs = cluster.getParticipatingJ1939ClusterRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "PARTICIPATING-J-1939-CLUSTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PARTICIPATING-J-1939-CLUSTER-REF", ref)
        self.writeVariationPoint(element, cluster.getVariationPoint())

    def writeClientIdDefinition(self, element: ET.Element, id_definition: ClientIdDefinition):
        child_element = ET.SubElement(element, "CLIENT-ID-DEFINITION")
        self.writeIdentifiable(child_element, id_definition, write_variation_point=False)
        self.setChildElementOptionalNumerical(child_element, "CLIENT-ID", id_definition.getClientId())
        self.setOperationInSystemInstanceRef(child_element, "CLIENT-SERVER-OPERATION-IREF", id_definition.getClientServerOperationIRef())
        self.writeVariationPoint(child_element, id_definition.getVariationPoint())

    def writeClientIdDefinitionSet(self, element: ET.Element, id_definition_set: ClientIdDefinitionSet):
        self.logger.debug("Write ClientIdDefinitionSet %s" % id_definition_set.getShortName())
        child_element = ET.SubElement(element, "CLIENT-ID-DEFINITION-SET")
        self.writeARElement(child_element, id_definition_set)
        definitions = id_definition_set.getClientIdDefinitions()
        if len(definitions) > 0:
            definitions_tag = ET.SubElement(child_element, "CLIENT-ID-DEFINITIONS")
            for id_definition in definitions:
                self.writeClientIdDefinition(definitions_tag, id_definition)

    def writeSwComponentPrototypeAssignment(self, element: ET.Element, assignment: SwComponentPrototypeAssignment):
        child_element = ET.SubElement(element, "SW-COMPONENT-PROTOTYPE-ASSIGNMENT")
        self.writeARObject(child_element, assignment)
        self.setComponentInSystemInstanceRef(child_element, "SW-COMPONENT-IREF", assignment.getSwComponentIRef())
        self.writeVariationPoint(child_element, assignment.getVariationPoint())

    def writeCpSoftwareCluster(self, element: ET.Element, cluster: CpSoftwareCluster):
        child_element = ET.SubElement(element, "CP-SOFTWARE-CLUSTER")
        self.writeARElement(child_element, cluster)
        self.setChildElementOptionalPositiveInteger(child_element, "SOFTWARE-CLUSTER-ID", cast(Integer, cluster.getSoftwareClusterId()))
        assignments = cluster.getSwComponentAssignments()
        if len(assignments) > 0:
            assignments_tag = ET.SubElement(child_element, "SW-COMPONENT-ASSIGNMENTS")
            for assignment in assignments:
                self.writeSwComponentPrototypeAssignment(assignments_tag, assignment)
        refs = cluster.getSwCompositionRefs()
        if len(refs) > 0:
            compositions_tag = ET.SubElement(child_element, "SW-COMPOSITIONS")
            for ref in refs:
                conditional_element = ET.SubElement(compositions_tag, "COMPOSITION-SW-COMPONENT-TYPE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "COMPOSITION-SW-COMPONENT-TYPE-REF", ref)

    def writeSystemJ1939SharedAddressClusters(self, element: ET.Element, system: System):
        clusters = system.getJ1939SharedAddressClusters()
        if len(clusters) > 0:
            clusters_tag = ET.SubElement(element, "J-1939-SHARED-ADDRESS-CLUSTERS")
            for cluster in clusters:
                cluster_element = ET.SubElement(clusters_tag, "J-1939-SHARED-ADDRESS-CLUSTER")
                self.writeJ1939SharedAddressCluster(cluster_element, cluster)

    def writeSystemSwClusterRefs(self, element: ET.Element, system: System):
        refs = system.getSwClusterRefs()
        if len(refs) > 0:
            sw_clusters_tag = ET.SubElement(element, "SW-CLUSTERS")
            for ref in refs:
                child_element = ET.SubElement(sw_clusters_tag, "CP-SOFTWARE-CLUSTER-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "CP-SOFTWARE-CLUSTER-REF", ref)

    def writeCpSoftwareClusterToEcuInstanceMapping(self, element: ET.Element, mapping: CpSoftwareClusterToEcuInstanceMapping):
        child_element = ET.SubElement(element, "CP-SOFTWARE-CLUSTER-TO-ECU-INSTANCE-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", mapping.getEcuInstanceRef())
        self.setChildElementOptionalPositiveInteger(child_element, "MACHINE-ID", mapping.getMachineId())
        refs = mapping.getSwClusterRefs()
        if len(refs) > 0:
            sw_clusters_tag = ET.SubElement(child_element, "SW-CLUSTERS")
            for ref in refs:
                ref_conditional_tag = ET.SubElement(sw_clusters_tag, "CP-SOFTWARE-CLUSTER-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(ref_conditional_tag, "CP-SOFTWARE-CLUSTER-REF", ref)

    def writeSystemMappingSwClusterMappings(self, element: ET.Element, mapping: SystemMapping):
        mappings = mapping.getSwClusterMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "SW-CLUSTER-MAPPINGS")
            for sw_cluster_mapping in mappings:
                if isinstance(sw_cluster_mapping, CpSoftwareClusterToEcuInstanceMapping):
                    self.writeCpSoftwareClusterToEcuInstanceMapping(mappings_tag, sw_cluster_mapping)
                else:
                    self.notImplemented("Unsupported SwClusterMapping %s" % type(sw_cluster_mapping))

    def writeCpSoftwareClusterResourceToApplicationPartitionMapping(self, element: ET.Element, mapping: CpSoftwareClusterResourceToApplicationPartitionMapping):
        child_element = ET.SubElement(element, "CP-SOFTWARE-CLUSTER-RESOURCE-TO-APPLICATION-PARTITION-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "APPLICATION-PARTITION-REF", mapping.getApplicationPartitionRef())
        self.setChildElementOptionalRefType(child_element, "RESOURCE-REF", mapping.getResourceRef())

    def writeSystemMappingResourceToApplicationPartitionMappings(self, element: ET.Element, mapping: SystemMapping):
        mappings = mapping.getResourceToApplicationPartitionMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "RESOURCE-TO-APPLICATION-PARTITION-MAPPINGS")
            for resource_mapping in mappings:
                if isinstance(resource_mapping, CpSoftwareClusterResourceToApplicationPartitionMapping):
                    self.writeCpSoftwareClusterResourceToApplicationPartitionMapping(mappings_tag, resource_mapping)
                else:
                    self.notImplemented("Unsupported ResourceToApplicationPartitionMapping %s" % type(resource_mapping))

    def writeCpSoftwareClusterToApplicationPartitionMapping(
        self, element: ET.Element, mapping: CpSoftwareClusterToApplicationPartitionMapping, tag_name: str = "CP-SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPING"
    ):
        child_element = ET.SubElement(element, tag_name)
        self.writeIdentifiable(child_element, mapping)
        refs = mapping.getApplicationPartitionRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "APPLICATION-PARTITION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "APPLICATION-PARTITION-REF", ref)
        self.setChildElementOptionalRefType(child_element, "SOFTWARE-CLUSTER-REF", mapping.getSoftwareClusterRef())

    def writeSystemMappingSoftwareClusterToApplicationPartitionMappings(self, element: ET.Element, mapping: SystemMapping):
        mappings = mapping.getSoftwareClusterToApplicationPartitionMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPINGS")
            for sc_mapping in mappings:
                if isinstance(sc_mapping, CpSoftwareClusterToApplicationPartitionMapping):
                    self.writeCpSoftwareClusterToApplicationPartitionMapping(mappings_tag, sc_mapping)
                else:
                    self.notImplemented("Unsupported SoftwareClusterToApplicationPartitionMapping %s" % type(sc_mapping))

    def writeSystemMappingSoftwareClusterToResourceMappings(self, element: ET.Element, mapping: SystemMapping):
        mappings = mapping.getSoftwareClusterToResourceMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "SOFTWARE-CLUSTER-TO-RESOURCE-MAPPINGS")
            for scr_mapping in mappings:
                if isinstance(scr_mapping, CpSoftwareClusterToResourceMapping):
                    child_element = ET.SubElement(mappings_tag, "CP-SOFTWARE-CLUSTER-TO-RESOURCE-MAPPING")
                    self.writeCpSoftwareClusterToResourceMapping(child_element, scr_mapping)
                else:
                    self.notImplemented("Unsupported SoftwareClusterToResourceMapping %s" % type(scr_mapping))

    def writeSystemSignalToCommunicationResourceMapping(self, element: ET.Element, mapping: SystemSignalToCommunicationResourceMapping):
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL-TO-COMMUNICATION-RESOURCE-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "SOFTWARE-CLUSTER-COM-RESOURCE-REF", mapping.getSoftwareClusterComResourceRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeSystemMappingSystemSignalToComResourceMappings(self, element: ET.Element, mapping: SystemMapping):
        mappings = mapping.getSystemSignalToComResourceMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "SYSTEM-SIGNAL-TO-COM-RESOURCE-MAPPINGS")
            for signal_mapping in mappings:
                if isinstance(signal_mapping, SystemSignalToCommunicationResourceMapping):
                    self.writeSystemSignalToCommunicationResourceMapping(mappings_tag, signal_mapping)
                else:
                    self.notImplemented("Unsupported SystemSignalToComResourceMapping %s" % type(signal_mapping))

    def writeSystemSignalGroupToCommunicationResourceMapping(self, element: ET.Element, mapping: SystemSignalGroupToCommunicationResourceMapping):
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL-GROUP-TO-COMMUNICATION-RESOURCE-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "SOFTWARE-CLUSTER-COM-RESOURCE-REF", mapping.getSoftwareClusterComResourceRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-GROUP-REF", mapping.getSystemSignalGroupRef())

    def writeSystemMappingSystemSignalGroupToComResourceMappings(self, element: ET.Element, mapping: SystemMapping):
        mappings = mapping.getSystemSignalGroupToComResourceMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "SYSTEM-SIGNAL-GROUP-TO-COM-RESOURCE-MAPPINGS")
            for group_mapping in mappings:
                if isinstance(group_mapping, SystemSignalGroupToCommunicationResourceMapping):
                    self.writeSystemSignalGroupToCommunicationResourceMapping(mappings_tag, group_mapping)
                else:
                    self.notImplemented("Unsupported SystemSignalGroupToComResourceMapping %s" % type(group_mapping))

    def writeCpSoftwareClusterToResourceMapping(self, element: ET.Element, mapping: CpSoftwareClusterToResourceMapping):
        self.writeIdentifiable(element, mapping)
        self.setChildElementOptionalRefType(element, "PROVIDER-REF", mapping.getProviderRef())
        refs = mapping.getRequesterRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "REQUESTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "REQUESTER-REF", ref)
        self.setChildElementOptionalRefType(element, "SERVICE-RESOURCE-REF", mapping.getServiceResourceRef())

    def writeCpSoftwareClusterMappingSet(self, element: ET.Element, mapping_set: CpSoftwareClusterMappingSet):
        child_element = ET.SubElement(element, "CP-SOFTWARE-CLUSTER-MAPPING-SET")
        self.writeARElement(child_element, mapping_set)
        port_mappings = mapping_set.getPortElementToComResourceMappings()
        if len(port_mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "PORT-ELEMENT-TO-COM-RESOURCE-MAPPINGS")
            for port_mapping in port_mappings:
                if isinstance(port_mapping, PortElementToCommunicationResourceMapping):
                    port_element = ET.SubElement(mappings_tag, "PORT-ELEMENT-TO-COMMUNICATION-RESOURCE-MAPPING")
                    self.writePortElementToCommunicationResourceMapping(port_element, port_mapping)
                else:
                    self.notImplemented("Unsupported PortElementToComResourceMapping %s" % type(port_mapping))
        res_mappings = mapping_set.getResourceToApplicationPartitionMappings()
        if len(res_mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "RESOURCE-TO-APPLICATION-PARTITION-MAPPINGS")
            for resource_mapping in res_mappings:
                if isinstance(resource_mapping, CpSoftwareClusterResourceToApplicationPartitionMapping):
                    self.writeCpSoftwareClusterResourceToApplicationPartitionMapping(mappings_tag, resource_mapping)
                else:
                    self.notImplemented("Unsupported ResourceToApplicationPartitionMapping %s" % type(resource_mapping))
        sc_mapping = mapping_set.getSoftwareClusterToApplicationPartitionMapping()
        if sc_mapping is not None:
            self.writeCpSoftwareClusterToApplicationPartitionMapping(child_element, sc_mapping, tag_name="SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPING")
        scr_mappings = mapping_set.getSoftwareClusterToResourceMappings()
        if len(scr_mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "SOFTWARE-CLUSTER-TO-RESOURCE-MAPPINGS")
            for scr_mapping in scr_mappings:
                if isinstance(scr_mapping, CpSoftwareClusterToResourceMapping):
                    scr_element = ET.SubElement(mappings_tag, "CP-SOFTWARE-CLUSTER-TO-RESOURCE-MAPPING")
                    self.writeCpSoftwareClusterToResourceMapping(scr_element, scr_mapping)
                else:
                    self.notImplemented("Unsupported SoftwareClusterToResourceMapping %s" % type(scr_mapping))
        swc_mappings = mapping_set.getSwcToApplicationPartitionMappings()
        if len(swc_mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "SWC-TO-APPLICATION-PARTITION-MAPPINGS")
            for swc_mapping in swc_mappings:
                if isinstance(swc_mapping, SwcToApplicationPartitionMapping):
                    self.writeSwcToApplicationPartitionMapping(mappings_tag, swc_mapping)
                else:
                    self.notImplemented("Unsupported SwcToApplicationPartitionMapping %s" % type(swc_mapping))

    def setRtePluginProps(self, element: ET.Element, props: Optional[RtePluginProps]):
        if props is not None:
            self.logger.debug("Set RtePluginProps")
            child_element = ET.SubElement(element, "RTE-PLUGIN-PROPS")
            self.setChildElementOptionalRefType(
                child_element,
                "ASSOCIATED-CROSS-SW-CLUSTER-COM-RTE-PLUGIN-REF",
                props.getAssociatedCrossSwClusterComRtePluginRef(),
            )
            self.setChildElementOptionalRefType(child_element, "ASSOCIATED-RTE-PLUGIN-REF", props.getAssociatedRtePluginRef())

    def writeClientServerApplicationErrorMapping(self, element: ET.Element, mapping: ClientServerApplicationErrorMapping):
        child_element = ET.SubElement(element, "CLIENT-SERVER-APPLICATION-ERROR-MAPPING")
        self.setChildElementOptionalRefType(child_element, "FIRST-APPLICATION-ERROR-REF", mapping.getFirstApplicationErrorRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-APPLICATION-ERROR-REF", mapping.getSecondApplicationErrorRef())

    def writeClientServerInterfaceMappingErrorMappings(self, element: ET.Element, mapping: ClientServerInterfaceMapping):
        error_mappings = mapping.getErrorMappings()
        if len(error_mappings) > 0:
            child_element = ET.SubElement(element, "ERROR-MAPPINGS")
            for error_mapping in error_mappings:
                if isinstance(error_mapping, ClientServerApplicationErrorMapping):
                    self.writeClientServerApplicationErrorMapping(child_element, error_mapping)
                else:
                    self.notImplemented("Unsupported Error Mapping <%s>" % type(error_mapping))

    def writeFieldContent(self, element: ET.Element, field: Field):
        self.writeIdentifiable(element, field, write_variation_point=False)
        self.setChildElementOptionalBooleanValue(element, "HAS-GETTER", field.getHasGetter())
        self.setChildElementOptionalBooleanValue(element, "HAS-NOTIFIER", field.getHasNotifier())
        self.setChildElementOptionalBooleanValue(element, "HAS-SETTER", field.getHasSetter())
        if isinstance(field, VariationPointCapable):
            self.writeVariationPoint(element, field.getVariationPoint())

    def writeISignalDataTransformation(self, element: ET.Element, signal: ISignal):
        data_transformation_ref = signal.getDataTransformationRef()
        if data_transformation_ref is not None:
            child_element = ET.SubElement(element, "DATA-TRANSFORMATIONS")
            ref_conditional_element = ET.SubElement(child_element, "DATA-TRANSFORMATION-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(ref_conditional_element, "DATA-TRANSFORMATION-REF", data_transformation_ref)

    def writeISignalTransformationISignalProps(self, element: ET.Element, signal: ISignal):
        props_list = signal.getTransformationISignalProps()
        if len(props_list) > 0:
            child_element = ET.SubElement(element, "TRANSFORMATION-I-SIGNAL-PROPSS")
            for props in props_list:
                if isinstance(props, EndToEndTransformationISignalProps):
                    self.writeEndToEndTransformationISignalProps(child_element, props)
                elif isinstance(props, SOMEIPTransformationISignalProps):
                    self.writeSOMEIPTransformationISignalProps(child_element, props)
                elif isinstance(props, UserDefinedTransformationISignalProps):
                    self.writeUserDefinedTransformationISignalProps(child_element, props)
                else:
                    self.notImplemented("Unsupported TransformationISignalProps %s" % type(props))

    def writeParameterValue(self, element: ET.Element, param_value: ParameterValue):
        """Write the R3.2.3 abstract ParameterValue members (DEFINITION-REF without a forced DEST attribute)."""
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", param_value.getDefinitionRef())

    def writeIntegerValue(self, element: ET.Element, integer_value: IntegerValue):
        """Write an R3.2.3 <INTEGER-VALUE> element (Table 3.34): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "INTEGER-VALUE")
        self.writeParameterValue(child_element, integer_value)
        self.setChildElementOptionalIntegerValue(child_element, "VALUE", integer_value.getValue())

    def writeBooleanValue(self, element: ET.Element, boolean_value: BooleanValue):
        """Write an R3.2.3 <BOOLEAN-VALUE> element (Table 3.33): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "BOOLEAN-VALUE")
        self.writeParameterValue(child_element, boolean_value)
        self.setChildElementOptionalBooleanValue(child_element, "VALUE", boolean_value.getValue())

    def writeFloatValue(self, element: ET.Element, float_value: FloatValue):
        """Write an R3.2.3 <FLOAT-VALUE> element (Table 3.35): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "FLOAT-VALUE")
        self.writeParameterValue(child_element, float_value)
        self.setChildElementOptionalFloatValue(child_element, "VALUE", float_value.getValue())

    def writeStringValue(self, element: ET.Element, string_value: StringValue):
        """Write an R3.2.3 <STRING-VALUE> element (Table 3.36): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "STRING-VALUE")
        self.writeParameterValue(child_element, string_value)
        self.setChildElementOptionalString(child_element, "VALUE", string_value.getValue())

    def writeLinkerSymbolValue(self, element: ET.Element, linker_symbol_value: LinkerSymbolValue):
        """Write an R3.2.3 <LINKER-SYMBOL-VALUE> element (Table 3.37): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "LINKER-SYMBOL-VALUE")
        self.writeParameterValue(child_element, linker_symbol_value)
        self.setChildElementOptionalString(child_element, "VALUE", linker_symbol_value.getValue())

    def writeFunctionNameValue(self, element: ET.Element, function_name_value: FunctionNameValue):
        """Write an R3.2.3 <FUNCTION-NAME-VALUE> element (Table 3.38): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "FUNCTION-NAME-VALUE")
        self.writeParameterValue(child_element, function_name_value)
        self.setChildElementOptionalString(child_element, "VALUE", function_name_value.getValue())

    def writeEnumerationValue(self, element: ET.Element, enumeration_value: EnumerationValue):
        """Write an R3.2.3 <ENUMERATION-VALUE> element (Table 3.39): DEFINITION-REF followed by VALUE."""
        child_element = ET.SubElement(element, "ENUMERATION-VALUE")
        self.writeParameterValue(child_element, enumeration_value)
        self.setChildElementOptionalString(child_element, "VALUE", enumeration_value.getValue())

    def writeConfigReferenceValue(self, element: ET.Element, config_reference_value: ConfigReferenceValue):
        """Write the R3.2.3 abstract ConfigReferenceValue members (S/T, DEFINITION-REF without a forced DEST attribute)."""
        self.writeARObject(element, config_reference_value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", config_reference_value.getDefinitionRef())

    def writeReferenceValue(self, element: ET.Element, reference_value: ReferenceValue):
        """Write an R3.2.3 <REFERENCE-VALUE> element (Table 3.41): DEFINITION-REF followed by VALUE-REF."""
        child_element = ET.SubElement(element, "REFERENCE-VALUE")
        self.writeConfigReferenceValue(child_element, reference_value)
        self.setChildElementOptionalRefType(child_element, "VALUE-REF", reference_value.getValueRef())

    def writeInstanceReferenceValue(self, element: ET.Element, instance_reference_value: InstanceReferenceValue):
        """Write an R3.2.3 <INSTANCE-REFERENCE-VALUE> element (Table 3.42): DEFINITION-REF followed by VALUE-IREF (CONTEXT-REF* then VALUE-REF)."""
        child_element = ET.SubElement(element, "INSTANCE-REFERENCE-VALUE")
        self.writeConfigReferenceValue(child_element, instance_reference_value)
        iref = instance_reference_value.getValueIRef()
        if iref is not None:
            value_iref_element = ET.SubElement(child_element, "VALUE-IREF")
            for ref in iref.getContextElementRefs():
                self.setChildElementOptionalRefType(value_iref_element, "CONTEXT-REF", ref)
            self.setChildElementOptionalRefType(value_iref_element, "VALUE-REF", iref.getTargetRef())

    def writeContainer(self, element: ET.Element, container: Container):
        """Write an R3.2.3 <CONTAINER> element (Table 3.31): SHORT-NAME, DEFINITION-REF, PARAMETER-VALUES, REFERENCE-VALUES, SUB-CONTAINERS."""
        if container is not None:
            child_element = ET.SubElement(element, "CONTAINER")
            self.writeIdentifiable(child_element, container)
            self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", container.getDefinitionRef())
            param_values = container.getParameterValues()
            if len(param_values) > 0:
                wrapper_element = ET.SubElement(child_element, "PARAMETER-VALUES")
                for param_value in param_values:
                    if isinstance(param_value, BooleanValue):
                        self.writeBooleanValue(wrapper_element, param_value)
                    elif isinstance(param_value, EnumerationValue):
                        self.writeEnumerationValue(wrapper_element, param_value)
                    elif isinstance(param_value, FloatValue):
                        self.writeFloatValue(wrapper_element, param_value)
                    elif isinstance(param_value, FunctionNameValue):
                        self.writeFunctionNameValue(wrapper_element, param_value)
                    elif isinstance(param_value, LinkerSymbolValue):
                        self.writeLinkerSymbolValue(wrapper_element, param_value)
                    elif isinstance(param_value, IntegerValue):
                        self.writeIntegerValue(wrapper_element, param_value)
                    elif isinstance(param_value, StringValue):
                        self.writeStringValue(wrapper_element, param_value)
                    else:
                        self.notImplemented("Unsupported Container parameter value <%s>" % type(param_value))
            reference_values = container.getReferenceValues()
            if len(reference_values) > 0:
                wrapper_element = ET.SubElement(child_element, "REFERENCE-VALUES")
                for reference_value in reference_values:
                    if isinstance(reference_value, ReferenceValue):
                        self.writeReferenceValue(wrapper_element, reference_value)
                    elif isinstance(reference_value, InstanceReferenceValue):
                        self.writeInstanceReferenceValue(wrapper_element, reference_value)
                    else:
                        self.notImplemented("Unsupported Container reference value <%s>" % type(reference_value))
            sub_containers = container.getSubContainers()
            if len(sub_containers) > 0:
                wrapper_element = ET.SubElement(child_element, "SUB-CONTAINERS")
                for sub_container in sub_containers:
                    self.writeContainer(wrapper_element, sub_container)

    def writeModuleConfiguration(self, element: ET.Element, module_configuration: ModuleConfiguration):
        """Write an R3.2.3 <MODULE-CONFIGURATION> element (Table 3.30): DEFINITION-REF, IMPLEMENTATION-CONFIG-VARIANT, MODULE-DESCRIPTION-REF, CONTAINERS."""
        if module_configuration is not None:
            child_element = ET.SubElement(element, "MODULE-CONFIGURATION")
            self.writeIdentifiable(child_element, module_configuration)
            self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", module_configuration.getDefinitionRef())
            self.setChildElementOptionalLiteral(child_element, "IMPLEMENTATION-CONFIG-VARIANT", module_configuration.getImplementationConfigVariant())
            self.setChildElementOptionalRefType(child_element, "MODULE-DESCRIPTION-REF", module_configuration.getModuleDescriptionRef())
            containers = module_configuration.getContainers()
            if len(containers) > 0:
                wrapper_element = ET.SubElement(child_element, "CONTAINERS")
                for container in containers:
                    self.writeContainer(wrapper_element, container)

    def writeAbstractVariationRestriction(self, element: ET.Element, restriction: AbstractVariationRestriction):
        self.writeARObject(element, restriction)
        self.setChildElementOptionalBooleanValue(element, "VARIATION", restriction.getVariation())
        times = restriction.getValidBindingTimes()
        if len(times) > 0:
            times_element = ET.SubElement(element, "VALID-BINDING-TIMES")
            for time in times:
                time_element = ET.SubElement(times_element, "VALID-BINDING-TIME")
                time_element.text = time.getValue()

    def writeAbstractValueRestriction(self, element: ET.Element, restriction: AbstractValueRestriction):
        self.writeARObject(element, restriction)
        self.setChildLimitElement(element, "MAX", restriction.getMax())
        self.setChildElementOptionalPositiveInteger(element, "MAX-LENGTH", cast(Integer, restriction.getMaxLength()))
        self.setChildLimitElement(element, "MIN", restriction.getMin())
        self.setChildElementOptionalPositiveInteger(element, "MIN-LENGTH", cast(Integer, restriction.getMinLength()))
        self.setChildElementOptionalRegularExpression(element, "PATTERN", restriction.getPattern())

    def writeSdgDef(self, element: ET.Element, sdg_def: SdgDef):
        self.logger.debug("SdgDef %s" % sdg_def.getShortName())
        child_element = ET.SubElement(element, "SDG-DEF")
        self.writeIdentifiable(child_element, sdg_def)
        self.writeSdgDefSdgClasses(child_element, sdg_def)

    def writeSdgDefSdgClasses(self, element: ET.Element, sdg_def: SdgDef):
        sdg_classes = sdg_def.getSdgClasses()
        if len(sdg_classes) > 0:
            classes_element = ET.SubElement(element, "SDG-CLASSES")
            for sdg_class in sdg_classes:
                self.writeSdgClass(classes_element, sdg_class)

    def writeSdgClass(self, element: ET.Element, sdg_class: SdgClass):
        child_element = ET.SubElement(element, "SDG-CLASS")
        self.writeIdentifiable(child_element, sdg_class)
        self.setChildElementOptionalNameToken(child_element, "GID", sdg_class.getGid())
        self.setChildElementOptionalMetaClassName(child_element, "EXTENDS-META-CLASS", sdg_class.getExtendsMetaClass())
        self.setChildElementOptionalBooleanValue(child_element, "CAPTION", sdg_class.getCaption())
        self.writeSdgClassAttributes(child_element, sdg_class)
        self.writeSdgClassSdgConstraintRefs(child_element, sdg_class)

    def writeSdgClassAttributes(self, element: ET.Element, sdg_class: SdgClass):
        attributes = sdg_class.getAttributes()
        if len(attributes) > 0:
            attributes_element = ET.SubElement(element, "ATTRIBUTES")
            for attribute in attributes:
                if isinstance(attribute, SdgAggregationWithVariation):
                    self.writeSdgAggregationWithVariation(attributes_element, attribute)
                elif isinstance(attribute, SdgForeignReferenceWithVariation):
                    self.writeSdgForeignReferenceWithVariation(attributes_element, attribute)
                elif isinstance(attribute, SdgForeignReference):
                    self.writeSdgForeignReference(attributes_element, attribute)
                elif isinstance(attribute, SdgPrimitiveAttributeWithVariation):
                    self.writeSdgPrimitiveAttributeWithVariation(attributes_element, attribute)
                elif isinstance(attribute, SdgPrimitiveAttribute):
                    self.writeSdgPrimitiveAttribute(attributes_element, attribute)
                elif isinstance(attribute, SdgReference):
                    self.writeSdgReference(attributes_element, attribute)

    def writeSdgClassSdgConstraintRefs(self, element: ET.Element, sdg_class: SdgClass):
        refs = sdg_class.getSdgConstraintRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "SDG-CONSTRAINT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "SDG-CONSTRAINT-REF", ref)

    def writeSdgPrimitiveAttribute(self, element: ET.Element, attribute: SdgPrimitiveAttribute):
        child_element = ET.SubElement(element, "SDG-PRIMITIVE-ATTRIBUTE")
        self.writeIdentifiable(child_element, attribute)
        self.setChildElementOptionalNameToken(child_element, "GID", attribute.getGid())
        self.writeAbstractValueRestriction(child_element, attribute)

    def writeSdgPrimitiveAttributeWithVariation(self, element: ET.Element, attribute: SdgPrimitiveAttributeWithVariation):
        child_element = ET.SubElement(element, "SDG-PRIMITIVE-ATTRIBUTE-WITH-VARIATION")
        self.writeIdentifiable(child_element, attribute)
        self.setChildElementOptionalNameToken(child_element, "GID", attribute.getGid())
        self.writeAbstractValueRestriction(child_element, attribute)
        self.writeAbstractVariationRestriction(child_element, attribute)

    def writeSdgAggregationWithVariation(self, element: ET.Element, attribute: SdgAggregationWithVariation):
        child_element = ET.SubElement(element, "SDG-AGGREGATION-WITH-VARIATION")
        self.writeIdentifiable(child_element, attribute)
        self.setChildElementOptionalNameToken(child_element, "GID", attribute.getGid())
        self.writeAbstractVariationRestriction(child_element, attribute)
        self.setChildElementOptionalRefType(child_element, "SUB-SDG-REF", attribute.getSubSdgRef())

    def writeSdgReference(self, element: ET.Element, attribute: SdgReference):
        child_element = ET.SubElement(element, "SDG-REFERENCE")
        self.writeIdentifiable(child_element, attribute)
        self.setChildElementOptionalRefType(child_element, "DEST-SDG-REF", attribute.getDestSdgRef())

    def writeSdgForeignReference(self, element: ET.Element, attribute: SdgForeignReference):
        child_element = ET.SubElement(element, "SDG-FOREIGN-REFERENCE")
        self.writeIdentifiable(child_element, attribute)
        self.setChildElementOptionalNameToken(child_element, "GID", attribute.getGid())
        self.setChildElementOptionalMetaClassName(child_element, "DEST-META-CLASS", attribute.getDestMetaClass())

    def writeSdgForeignReferenceWithVariation(self, element: ET.Element, attribute: SdgForeignReferenceWithVariation):
        child_element = ET.SubElement(element, "SDG-FOREIGN-REFERENCE-WITH-VARIATION")
        self.writeIdentifiable(child_element, attribute)
        self.setChildElementOptionalNameToken(child_element, "GID", attribute.getGid())
        self.setChildElementOptionalMetaClassName(child_element, "DEST-META-CLASS", attribute.getDestMetaClass())
        self.writeAbstractVariationRestriction(child_element, attribute)

    def writeISignalGroupComBasedSignalGroupTransformation(self, element: ET.Element, group: ISignalGroup):
        ref = group.getComBasedSignalGroupTransformationRef()
        if ref is not None:
            com_based_element = ET.SubElement(element, "COM-BASED-SIGNAL-GROUP-TRANSFORMATIONS")
            cond_element = ET.SubElement(com_based_element, "DATA-TRANSFORMATION-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(cond_element, "DATA-TRANSFORMATION-REF", ref)

    def writeTransformationISignalProps(self, element: ET.Element, props: TransformationISignalProps):
        self.writeDescribable(element, props)
        self.setChildElementOptionalLiteral(element, "CS-ERROR-REACTION", props.getCsErrorReaction())
        dp_props_list = props.getDataPrototypeTransformationProps()
        if len(dp_props_list) > 0:
            child_element = ET.SubElement(element, "DATA-PROTOTYPE-TRANSFORMATION-PROPSS")
            for dp_props in dp_props_list:
                self.writeDataPrototypeTransformationProps(child_element, dp_props)

    def writeDataPrototypeReference(self, element: ET.Element, ref: DataPrototypeReference):
        self.writeARObject(element, ref)
        self.setChildElementOptionalPositiveInteger(element, "TAG-ID", cast(Integer, ref.getTagId()))

    def writeDataPrototypeInPortInterfaceRef(self, element: ET.Element, ref: DataPrototypeInPortInterfaceRef):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-IN-PORT-INTERFACE-REF")
        self.writeDataPrototypeReference(child_element, ref)
        cs_ref = ref.getDataPrototypeInClientServerInterface()
        if cs_ref is not None:
            self.writeDataPrototypeInClientServerInterfaceInstanceRef(child_element, cs_ref)
        sr_ref = ref.getDataPrototypeInSenderReceiverInterface()
        if sr_ref is not None:
            self.writeDataPrototypeInSenderReceiverInterfaceInstanceRef(child_element, sr_ref)

    def writeImplementationDataTypeElementInPortInterfaceRef(self, element: ET.Element, ref: ImplementationDataTypeElementInPortInterfaceRef):
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-PORT-INTERFACE-REF")
        self.writeDataPrototypeReference(child_element, ref)
        self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", ref.getRootDataPrototypeRef())
        ctx_refs = ref.getContextImplementationDataElementRefs()
        if len(ctx_refs) > 0:
            ctxs_element = ET.SubElement(child_element, "CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REFS")
            for ctx in ctx_refs:
                self.setChildElementOptionalRefType(ctxs_element, "CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REF", ctx)
        self.setChildElementOptionalRefType(child_element, "TARGET-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF", ref.getTargetImplementationDataTypeElementRef())

    def writeDataPrototypeTransformationProps(self, element: ET.Element, props: DataPrototypeTransformationProps):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-TRANSFORMATION-PROPS")
        self.writeARObject(child_element, props)
        dp_ref = props.getDataPrototypeInPortInterfaceRef()
        if dp_ref is not None:
            outer_element = ET.SubElement(child_element, "DATA-PROTOTYPE-IN-PORT-INTERFACE-REF")
            if isinstance(dp_ref, ImplementationDataTypeElementInPortInterfaceRef):
                self.writeImplementationDataTypeElementInPortInterfaceRef(outer_element, dp_ref)
            else:
                self.writeDataPrototypeInPortInterfaceRef(outer_element, cast(DataPrototypeInPortInterfaceRef, dp_ref))
        self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION-PROPS", props.getNetworkRepresentationProps())
        self.setChildElementOptionalRefType(child_element, "TRANSFORMATION-PROPS-REF", props.getTransformationPropsRef())

    def writeDataPrototypeInSenderReceiverInterfaceInstanceRef(self, element: ET.Element, iref: DataPrototypeInSenderReceiverInterfaceInstanceRef):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-IN-SENDER-RECEIVER-INTERFACE-IREF")
        self.writeARObject(child_element, iref)
        self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-IN-SR-REF", iref.getRootDataPrototypeInSrRef())
        for ctx in iref.getContextDataPrototypeInSrRefs():
            self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-IN-SR-REF", ctx)
        self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-IN-SR-REF", iref.getTargetDataPrototypeInSrRef())

    def writeDataPrototypeInClientServerInterfaceInstanceRef(self, element: ET.Element, iref: DataPrototypeInClientServerInterfaceInstanceRef):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-IN-CLIENT-SERVER-INTERFACE-IREF")
        self.writeARObject(child_element, iref)
        self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-IN-CS-REF", iref.getRootDataPrototypeInCsRef())
        for ctx in iref.getContextDataPrototypeInCsRefs():
            self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-IN-CS-REF", ctx)
        self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-IN-CS-REF", iref.getTargetDataPrototypeInCsRef())

    def writeDoIpConfig(self, element: ET.Element, config: Optional[DoIpConfig]):
        if config is not None:
            child_element = ET.SubElement(element, "DO-IP-CONFIG")
            self.writeARObject(child_element, config)
            interfaces = config.getDoIpInterfaces()
            if len(interfaces) > 0:
                interfaces_tag = ET.SubElement(child_element, "DOIP-INTERFACES")
                for interface in interfaces:
                    if isinstance(interface, DoIpInterface):
                        self.writeDoIpInterface(interfaces_tag, interface)
                    else:
                        self.notImplemented("Unsupported DoIpInterface <%s>" % type(interface))
            address = config.getLogicAddress()
            if address is not None:
                address_tag = ET.SubElement(child_element, "LOGIC-ADDRESS")
                self.writeIdentifiable(address_tag, address)
                self.setChildElementOptionalIntegerValue(address_tag, "ADDRESS", address.getAddress())

    def writeDoIpInterface(self, element: ET.Element, interface: DoIpInterface):
        self.logger.debug("Set DoIpInterface %s" % interface.getShortName())
        child_element = ET.SubElement(element, "DO-IP-INTERFACE")
        self.writeIdentifiable(child_element, interface)
        self.setChildElementOptionalTimeValue(child_element, "ALIVE-CHECK-RESPONSE-TIMEOUT", interface.getAliveCheckResponseTimeout())
        activations = interface.getDoIpRoutingActivations()
        if len(activations) > 0:
            activations_tag = ET.SubElement(child_element, "DO-IP-ROUTING-ACTIVATIONS")
            for activation in activations:
                self.writeDoIpRoutingActivation(activations_tag, activation)
        self.setChildElementOptionalRefType(child_element, "DOIP-CHANNEL-COLLECTION-REF", interface.getDoipChannelCollectionRef())
        doip_connection_refs = interface.getDoipConnectionRefs()
        if len(doip_connection_refs) > 0:
            refs_tag = ET.SubElement(child_element, "DOIP-CONNECTION-REFS")
            for ref in doip_connection_refs:
                self.setChildElementOptionalRefType(refs_tag, "DOIP-CONNECTION-REF", ref)
        self.setChildElementOptionalTimeValue(child_element, "GENERAL-INACTIVITY-TIME", interface.getGeneralInactivityTime())
        self.setChildElementOptionalTimeValue(child_element, "INITIAL-INACTIVITY-TIME", interface.getInitialInactivityTime())
        self.setChildElementOptionalTimeValue(child_element, "INITIAL-VEHICLE-ANNOUNCEMENT-TIME", interface.getInitialVehicleAnnouncementTime())
        self.setChildElementOptionalBooleanValue(child_element, "IS-ACTIVATION-LINE-DEPENDENT", interface.getIsActivationLineDependent())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-TESTER-CONNECTIONS", cast(Integer, interface.getMaxTesterConnections()))
        socket_connection_refs = interface.getSocketConnectionRefs()
        if len(socket_connection_refs) > 0:
            refs_tag = ET.SubElement(child_element, "SOCKET-CONNECTION-REFS")
            for ref in socket_connection_refs:
                self.setChildElementOptionalRefType(refs_tag, "SOCKET-CONNECTION-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "USE-MAC-ADDRESS-FOR-IDENTIFICATION", interface.getUseMacAddressForIdentification())
        self.setChildElementOptionalBooleanValue(child_element, "USE-VEHICLE-IDENTIFICATION-SYNC-STATUS", interface.getUseVehicleIdentificationSyncStatus())
        self.setChildElementOptionalPositiveInteger(child_element, "VEHICLE-ANNOUNCEMENT-COUNT", cast(Integer, interface.getVehicleAnnouncementCount()))
        self.setChildElementOptionalTimeValue(child_element, "VEHICLE-ANNOUNCEMENT-INTERVAL", interface.getVehicleAnnouncementInterval())

    def writeDoIpRoutingActivation(self, element: ET.Element, activation: DoIpRoutingActivation):
        self.logger.debug("Set DoIpRoutingActivation %s" % activation.getShortName())
        child_element = ET.SubElement(element, "DO-IP-ROUTING-ACTIVATION")
        self.writeIdentifiable(child_element, activation)
        refs = activation.getDoIpTargetAddressRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "DO-IP-TARGET-ADDRESS-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "DO-IP-TARGET-ADDRESS-REF", ref)

    def writeEndToEndTransformationISignalPropsDataIds(self, element: ET.Element, props: EndToEndTransformationISignalProps):
        ids = props.getDataIds()
        if len(ids) > 0:
            child_element = ET.SubElement(element, "DATA-IDS")
            for id in ids:
                self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID", cast(Integer, id))

    def writeEndToEndTransformationISignalProps(self, element: ET.Element, props: EndToEndTransformationISignalProps):
        if props is not None:
            props_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS")
            variant_element = ET.SubElement(props_element, "END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS-VARIANTS")
            child_element = ET.SubElement(variant_element, "END-TO-END-TRANSFORMATION-I-SIGNAL-PROPS-CONDITIONAL")
            self.writeTransformationISignalProps(child_element, props)
            self.setChildElementOptionalRefType(child_element, "TRANSFORMER-REF", props.getTransformerRef())
            self.writeEndToEndTransformationISignalPropsDataIds(child_element, props)
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, props.getDataLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DATA-LENGTH", cast(Integer, props.getMaxDataLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-DATA-LENGTH", cast(Integer, props.getMinDataLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "SOURCE-ID", cast(Integer, props.getSourceId()))

    def writeSOMEIPTransformationISignalProps(self, element: ET.Element, props: SOMEIPTransformationISignalProps):
        if props is not None:
            props_element = ET.SubElement(element, "SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS")
            variant_element = ET.SubElement(props_element, "SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS-VARIANTS")
            child_element = ET.SubElement(variant_element, "SOMEIP-TRANSFORMATION-I-SIGNAL-PROPS-CONDITIONAL")
            self.writeTransformationISignalProps(child_element, props)
            self.setChildElementOptionalRefType(child_element, "TRANSFORMER-REF", props.getTransformerRef())
            self.setChildElementOptionalBooleanValue(child_element, "IMPLEMENTS-LEGACY-STRING-SERIALIZATION", props.getImplementsLegacyStringSerialization())
            self.setChildElementOptionalPositiveInteger(child_element, "INTERFACE-VERSION", cast(Integer, props.getInterfaceVersion()))
            self.setChildElementOptionalBooleanValue(child_element, "IS-DYNAMIC-LENGTH-FIELD-SIZE", props.getIsDynamicLengthFieldSize())
            self.setChildElementOptionalLiteral(child_element, "MESSAGE-TYPE", props.getMessageType())
            self.setChildElementOptionalPositiveInteger(child_element, "SIZE-OF-ARRAY-LENGTH-FIELDS", cast(Integer, props.getSizeOfArrayLengthFields()))
            self.setChildElementOptionalPositiveInteger(child_element, "SIZE-OF-STRING-LENGTH-FIELDS", cast(Integer, props.getSizeOfStringLengthFields()))
            self.setChildElementOptionalPositiveInteger(child_element, "SIZE-OF-STRUCT-LENGTH-FIELDS", cast(Integer, props.getSizeOfStructLengthFields()))
            self.setChildElementOptionalPositiveInteger(child_element, "SIZE-OF-UNION-LENGTH-FIELDS", cast(Integer, props.getSizeOfUnionLengthFields()))
            refs = props.getTlvDataIdDefinitionRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "TLV-DATA-ID-DEFINITION-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "TLV-DATA-ID-DEFINITION-REF", ref)

    def writeUserDefinedTransformationISignalProps(self, element: ET.Element, props: UserDefinedTransformationISignalProps):
        if props is not None:
            props_element = ET.SubElement(element, "USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS")
            variant_element = ET.SubElement(props_element, "USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS-VARIANTS")
            child_element = ET.SubElement(variant_element, "USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS-CONDITIONAL")
            self.writeTransformationISignalProps(child_element, props)
            self.setChildElementOptionalRefType(child_element, "TRANSFORMER-REF", props.getTransformerRef())

    def writeISignalGroupTransformationISignalProps(self, element: ET.Element, group: ISignalGroup):
        props_list = group.getTransformationISignalProps()
        if len(props_list) > 0:
            child_element = ET.SubElement(element, "TRANSFORMATION-I-SIGNAL-PROPSS")
            for props in props_list:
                if isinstance(props, EndToEndTransformationISignalProps):
                    self.writeEndToEndTransformationISignalProps(child_element, props)
                elif isinstance(props, SOMEIPTransformationISignalProps):
                    self.writeSOMEIPTransformationISignalProps(child_element, props)
                elif isinstance(props, UserDefinedTransformationISignalProps):
                    self.writeUserDefinedTransformationISignalProps(child_element, props)
                else:
                    self.notImplemented("Unsupported TransformationISignalProps %s" % type(props))

    def writeSignalServiceTranslationPropsSet(self, element: ET.Element, props_set: SignalServiceTranslationPropsSet):
        self.logger.debug("SignalServiceTranslationPropsSet %s" % props_set.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-SERVICE-TRANSLATION-PROPS-SET")
        self.writeIdentifiable(child_element, props_set)
        props_list = props_set.getSignalServiceTranslationProps()
        if len(props_list) > 0:
            props_tag = ET.SubElement(child_element, "SIGNAL-SERVICE-TRANSLATION-PROPSS")
            for props in props_list:
                self.writeSignalServiceTranslationProps(props_tag, props)

    def writeSignalServiceTranslationProps(self, element: ET.Element, props: SignalServiceTranslationProps):
        self.logger.debug("SignalServiceTranslationProps %s" % props.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-SERVICE-TRANSLATION-PROPS")
        self.writeIdentifiable(child_element, props)
        consumed_event_group_refs = props.getControlConsumedEventGroupRefs()
        if len(consumed_event_group_refs) > 0:
            refs_tag = ET.SubElement(child_element, "CONTROL-CONSUMED-EVENT-GROUP-REFS")
            for ref in consumed_event_group_refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTROL-CONSUMED-EVENT-GROUP-REF", ref)
        pnc_refs = props.getControlPncRefs()
        if len(pnc_refs) > 0:
            refs_tag = ET.SubElement(child_element, "CONTROL-PNC-REFS")
            for ref in pnc_refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTROL-PNC-REF", ref)
        provided_event_group_refs = props.getControlProvidedEventGroupRefs()
        if len(provided_event_group_refs) > 0:
            refs_tag = ET.SubElement(child_element, "CONTROL-PROVIDED-EVENT-GROUP-REFS")
            for ref in provided_event_group_refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTROL-PROVIDED-EVENT-GROUP-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "SERVICE-CONTROL", props.getServiceControl())
        event_props_list = props.getSignalServiceTranslationEventProps()
        if len(event_props_list) > 0:
            event_props_tag = ET.SubElement(child_element, "SIGNAL-SERVICE-TRANSLATION-EVENT-PROPSS")
            for event_props in event_props_list:
                self.writeSignalServiceTranslationEventProps(event_props_tag, event_props)

    def writeSignalServiceTranslationEventProps(self, element: ET.Element, event_props: SignalServiceTranslationEventProps):
        self.logger.debug("SignalServiceTranslationEventProps %s" % event_props.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-SERVICE-TRANSLATION-EVENT-PROPS")
        self.writeIdentifiable(child_element, event_props)
        element_props_list = event_props.getSignalServiceTranslationElementProps()
        if len(element_props_list) > 0:
            element_props_tag = ET.SubElement(child_element, "ELEMENT-PROPSS")
            for element_props in element_props_list:
                self.writeSignalServiceTranslationElementProps(element_props_tag, element_props)
        self.setChildElementOptionalBooleanValue(child_element, "SAFE-TRANSLATION", event_props.getSafeTranslation())
        self.setChildElementOptionalBooleanValue(child_element, "SECURE-TRANSLATION", event_props.getSecureTranslation())
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "TRANSLATION-TARGET-IREF", event_props.getTranslationTarget())

    def writeSignalServiceTranslationElementProps(self, element: ET.Element, element_props: SignalServiceTranslationElementProps):
        self.logger.debug("SignalServiceTranslationElementProps %s" % element_props.getShortName())
        child_element = ET.SubElement(element, "SIGNAL-SERVICE-TRANSLATION-ELEMENT-PROPS")
        self.writeIdentifiable(child_element, element_props)
        dp_ref = element_props.getElement()
        if dp_ref is not None:
            outer_element = ET.SubElement(child_element, "ELEMENT")
            if isinstance(dp_ref, ImplementationDataTypeElementInPortInterfaceRef):
                self.writeImplementationDataTypeElementInPortInterfaceRef(outer_element, dp_ref)
            else:
                self.writeDataPrototypeInPortInterfaceRef(outer_element, cast(DataPrototypeInPortInterfaceRef, dp_ref))
        self.setDataFilter(child_element, "FILTER", element_props.getFilter())
        self.setChildElementOptionalBooleanValue(child_element, "TRANSMISSION-TRIGGER", element_props.getTransmissionTrigger())

    def writeGenericEthernetFrame(self, element: ET.Element, frame: GenericEthernetFrame):
        self.logger.debug("Write GenericEthernetFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "GENERIC-ETHERNET-FRAME")
        self.writeFrame(child_element, frame)

    def writeUserDefinedEthernetFrame(self, element: ET.Element, frame: UserDefinedEthernetFrame):
        self.logger.debug("Write UserDefinedEthernetFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "USER-DEFINED-ETHERNET-FRAME")
        self.writeFrame(child_element, frame)

    def writeIeee1722TpEthernetFrame(self, element: ET.Element, frame: Ieee1722TpEthernetFrame):
        self.logger.debug("Write Ieee1722TpEthernetFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "IEEE-1722-TP-ETHERNET-FRAME")
        self.writeFrame(child_element, frame)
        self.setChildElementOptionalTimeValue(child_element, "RELATIVE-REPRESENTATION-TIME", frame.getRelativeRepresentationTime())
        self.setChildElementOptionalPositiveInteger(child_element, "STREAM-IDENTIFIER", frame.getStreamIdentifier())
        self.setChildElementOptionalPositiveInteger(child_element, "SUB-TYPE", frame.getSubType())
        self.setChildElementOptionalPositiveInteger(child_element, "VERSION", frame.getVersion())

    def setLifeCyclePeriod(self, element: ET.Element, key: str, period: Optional[LifeCyclePeriod]):
        if period is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalDateTime(child_element, "DATE", period.getDate())
            self.setChildElementOptionalRevisionLabelString(child_element, "AR-RELEASE-VERSION", period.getArReleaseVersion())
            self.setChildElementOptionalRevisionLabelString(child_element, "PRODUCT-RELEASE", period.getProductRelease())

    def writeLifeCycleInfoUseInsteadRefs(self, element: ET.Element, info: LifeCycleInfo):
        refs = info.getUseInsteadRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "USE-INSTEAD-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "USE-INSTEAD-REF", ref)

    def writeLifeCycleInfo(self, element: ET.Element, info: LifeCycleInfo):
        if info is not None:
            child_element = ET.SubElement(element, "LIFE-CYCLE-INFO")
            self.writeARObject(child_element, info)
            self.setChildElementOptionalRefType(child_element, "LC-OBJECT-REF", info.getLcObjectRef())
            self.setChildElementOptionalRefType(child_element, "LC-STATE-REF", info.getLcStateRef())
            self.setLifeCyclePeriod(child_element, "PERIOD-BEGIN", info.getPeriodBegin())
            self.setLifeCyclePeriod(child_element, "PERIOD-END", info.getPeriodEnd())
            self.writeDocumentationBlock(child_element, "REMARK", info.getRemark())
            self.writeLifeCycleInfoUseInsteadRefs(child_element, info)

    def writeLifeCycleInfoSetLifeCycleInfos(self, element: ET.Element, info_set: LifeCycleInfoSet):
        infos = info_set.getLifeCycleInfos()
        if len(infos) > 0:
            child_element = ET.SubElement(element, "LIFE-CYCLE-INFOS")
            for info in infos:
                if isinstance(info, LifeCycleInfo):
                    self.writeLifeCycleInfo(child_element, info)
                else:
                    self.notImplemented("Unsupported Life Cycle Info <%s>" % type(info))

    def writeLifeCycleInfoSet(self, element: ET.Element, info_set: LifeCycleInfoSet):
        if info_set is not None:
            self.logger.debug("Write LifeCycleInfoSet %s" % info_set.getShortName())
            child_element = ET.SubElement(element, "LIFE-CYCLE-INFO-SET")
            self.writeIdentifiable(child_element, info_set)
            self.setChildElementOptionalRefType(child_element, "DEFAULT-LC-STATE-REF", info_set.getDefaultLcStateRef())
            self.setLifeCyclePeriod(child_element, "DEFAULT-PERIOD-BEGIN", info_set.getDefaultPeriodBegin())
            self.setLifeCyclePeriod(child_element, "DEFAULT-PERIOD-END", info_set.getDefaultPeriodEnd())
            self.writeLifeCycleInfoSetLifeCycleInfos(child_element, info_set)
            self.setChildElementOptionalRefType(child_element, "USED-LIFE-CYCLE-STATE-DEFINITION-GROUP-REF", info_set.getUsedLifeCycleStateDefinitionGroupRef())

    def writeDiagnosticCondition(self, element: ET.Element, condition: DiagnosticCondition):
        self.setChildElementOptionalBooleanValue(element, "INIT-VALUE", condition.getInitValue())

    def writeDiagnosticConditionGroup(self, element: ET.Element, condition_group: DiagnosticConditionGroup):
        pass

    def writeDiagnosticEnableCondition(self, element: ET.Element, enable_condition: DiagnosticEnableCondition):
        self.logger.debug("Write DiagnosticEnableCondition %s" % enable_condition.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENABLE-CONDITION")
        self.writeIdentifiable(child_element, enable_condition)
        self.writeDiagnosticCondition(child_element, enable_condition)

    def writeDiagnosticStorageCondition(self, element: ET.Element, storage_condition: DiagnosticStorageCondition):
        self.logger.debug("Write DiagnosticStorageCondition %s" % storage_condition.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-STORAGE-CONDITION")
        self.writeIdentifiable(child_element, storage_condition)
        self.writeDiagnosticCondition(child_element, storage_condition)

    def writeDiagnosticEnableConditionGroup(self, element: ET.Element, enable_condition_group: DiagnosticEnableConditionGroup):
        self.logger.debug("Write DiagnosticEnableConditionGroup %s" % enable_condition_group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENABLE-CONDITION-GROUP")
        self.writeIdentifiable(child_element, enable_condition_group)
        self.writeDiagnosticConditionGroup(child_element, enable_condition_group)
        refs = enable_condition_group.getEnableConditionRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "ENABLE-CONDITIONS")
            for ref in refs:
                conditional_element = ET.SubElement(refs_element, "DIAGNOSTIC-ENABLE-CONDITION-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "DIAGNOSTIC-ENABLE-CONDITION-REF", ref)

    def writeDiagnosticStorageConditionGroup(self, element: ET.Element, storage_condition_group: DiagnosticStorageConditionGroup):
        self.logger.debug("Write DiagnosticStorageConditionGroup %s" % storage_condition_group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-STORAGE-CONDITION-GROUP")
        self.writeIdentifiable(child_element, storage_condition_group)
        self.writeDiagnosticConditionGroup(child_element, storage_condition_group)
        refs = storage_condition_group.getStorageConditionRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "STORAGE-CONDITIONS")
            for ref in refs:
                conditional_element = ET.SubElement(refs_element, "DIAGNOSTIC-STORAGE-CONDITION-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "DIAGNOSTIC-STORAGE-CONDITION-REF", ref)

    def writeDiagnosticConnectionFunctionalRequestRefs(self, element: ET.Element, connection: DiagnosticConnection):
        refs = connection.getFunctionalRequestRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "FUNCTIONAL-REQUEST-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "FUNCTIONAL-REQUEST-REF", ref)

    def writeDiagnosticConnectionPeriodicResponseUudtRefs(self, element: ET.Element, connection: DiagnosticConnection):
        refs = connection.getPeriodicResponseUudtRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "PERIODIC-RESPONSE-UUDT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PERIODIC-RESPONSE-UUDT-REF", ref)

    def writeDiagnosticConnection(self, element: ET.Element, connection: DiagnosticConnection):
        self.logger.debug("Write DiagnosticConnection %s" % connection.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CONNECTION")
        self.writeIdentifiable(child_element, connection)
        self.writeDiagnosticConnectionFunctionalRequestRefs(child_element, connection)
        self.writeDiagnosticConnectionPeriodicResponseUudtRefs(child_element, connection)
        self.setChildElementOptionalRefType(child_element, "PHYSICAL-REQUEST-REF", connection.getPhysicalRequestRef())
        self.setChildElementOptionalRefType(child_element, "RESPONSE-ON-EVENT-REF", connection.getResponseOnEventRef())
        self.setChildElementOptionalRefType(child_element, "RESPONSE-REF", connection.getResponseRef())

    def writeDiagnosticDebounceAlgorithmProps(self, element: ET.Element, debounce_props: DiagnosticDebounceAlgorithmProps):
        self.logger.debug("Write DiagnosticDebounceAlgorithmProps %s" % debounce_props.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DEBOUNCE-ALGORITHM-PROPS")
        self.writeIdentifiable(child_element, debounce_props)
        algorithm = debounce_props.getDebounceAlgorithm()
        if algorithm is not None:
            debounce_algorithm_element = ET.SubElement(child_element, "DEBOUNCE-ALGORITHM")
            if isinstance(algorithm, DiagEventDebounceCounterBased):
                self.setDiagEventDebounceCounterBased(debounce_algorithm_element, algorithm)
            elif isinstance(algorithm, DiagEventDebounceMonitorInternal):
                self.setDiagEventDebounceMonitorInternal(debounce_algorithm_element, algorithm)
            elif isinstance(algorithm, DiagEventDebounceTimeBased):
                self.setDiagEventDebounceTimeBased(debounce_algorithm_element, algorithm)
            else:
                self.notImplemented("Unsupported DiagEventDebounceAlgorithm <%s>" % type(algorithm))
        self.setChildElementOptionalEnumValue(child_element, "DEBOUNCE-BEHAVIOR", debounce_props.getDebounceBehavior())
        self.setChildElementOptionalBooleanValue(child_element, "DEBOUNCE-COUNTER-STORAGE", debounce_props.getDebounceCounterStorage())

    def writeDiagnosticCommonProps(self, element: ET.Element, common_props: Optional[DiagnosticCommonProps]):
        if common_props is not None:
            self.logger.debug("Write DiagnosticCommonProps")
            child_element = ET.SubElement(element, "COMMON-PROPERTIES")
            self.writeARObject(child_element, common_props)
            variants_tag = ET.SubElement(child_element, "DIAGNOSTIC-COMMON-PROPS-VARIANTS")
            conditional_tag = ET.SubElement(variants_tag, "DIAGNOSTIC-COMMON-PROPS-CONDITIONAL")
            self.setChildElementOptionalTimeValue(conditional_tag, "AUTHENTICATION-TIMEOUT", common_props.getAuthenticationTimeout())
            debounce_props = common_props.getDebounceAlgorithmProps()
            if len(debounce_props) > 0:
                debounce_tag = ET.SubElement(conditional_tag, "DEBOUNCE-ALGORITHM-PROPSS")
                for item in debounce_props:
                    self.writeDiagnosticDebounceAlgorithmProps(debounce_tag, item)
            self.setChildElementOptionalEnumValue(conditional_tag, "DEFAULT-ENDIANNESS", common_props.getDefaultEndianness())
            self.setChildElementOptionalEnumValue(conditional_tag, "EVENT-COMBINATION-REPORTING-BEHAVIOR", common_props.getEventCombinationReportingBehavior())
            self.setChildElementOptionalPositiveInteger(
                conditional_tag, "MAX-NUMBER-OF-REQUEST-CORRECTLY-RECEIVED-RESPONSE-PENDING", common_props.getMaxNumberOfRequestCorrectlyReceivedResponsePending()
            )
            self.setChildElementOptionalEnumValue(conditional_tag, "OCCURRENCE-COUNTER-PROCESSING", common_props.getOccurrenceCounterProcessing())
            self.setChildElementOptionalBooleanValue(conditional_tag, "RESET-CONFIRMED-BIT-ON-OVERFLOW", common_props.getResetConfirmedBitOnOverflow())
            self.setChildElementOptionalBooleanValue(conditional_tag, "RESET-PENDING-BIT-ON-OVERFLOW", common_props.getResetPendingBitOnOverflow())
            self.setChildElementOptionalBooleanValue(conditional_tag, "RESPONSE-ON-ALL-REQUEST-SIDS", common_props.getResponseOnAllRequestSids())
            self.setChildElementOptionalBooleanValue(conditional_tag, "RESPONSE-ON-SECOND-DECLINED-REQUEST", common_props.getResponseOnSecondDeclinedRequest())
            self.setChildElementOptionalEnumValue(conditional_tag, "TYPE-OF-EVENT-COMBINATION-SUPPORTED", common_props.getTypeOfEventCombinationSupported())

    def writeDiagnosticFimEventGroup(self, element: ET.Element, fim_event_group: DiagnosticFimEventGroup):
        self.logger.debug("Write DiagnosticFimEventGroup %s" % fim_event_group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FIM-EVENT-GROUP")
        self.writeIdentifiable(child_element, fim_event_group)
        event_refs = fim_event_group.getEventRefs()
        if len(event_refs) > 0:
            refs_tag = ET.SubElement(child_element, "EVENT-REFS")
            for ref in event_refs:
                self.setChildElementOptionalRefType(refs_tag, "EVENT-REF", ref)

    def writeDiagnosticJ1939Spn(self, element: ET.Element, j1939_spn: DiagnosticJ1939Spn):
        self.logger.debug("Write DiagnosticJ1939Spn %s" % j1939_spn.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-J-1939-SPN")
        self.writeIdentifiable(child_element, j1939_spn)
        self.setChildElementOptionalPositiveInteger(child_element, "SPN", cast(Integer, j1939_spn.getSpn()))

    def writeDiagnosticJ1939FreezeFrame(self, element: ET.Element, freeze_frame: DiagnosticJ1939FreezeFrame):
        self.logger.debug("Write DiagnosticJ1939FreezeFrame %s" % freeze_frame.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-J-1939-FREEZE-FRAME")
        self.writeIdentifiable(child_element, freeze_frame)
        self.setChildElementOptionalRefType(child_element, "NODE-REF", freeze_frame.getNodeRef())
        spn_refs = freeze_frame.getSpnRefs()
        if len(spn_refs) > 0:
            refs_tag = ET.SubElement(child_element, "SPN-REFS")
            for ref in spn_refs:
                self.setChildElementOptionalRefType(refs_tag, "SPN-REF", ref)

    def writeDiagnosticJ1939ExpandedFreezeFrame(self, element: ET.Element, expanded_freeze_frame: DiagnosticJ1939ExpandedFreezeFrame):
        self.logger.debug("Write DiagnosticJ1939ExpandedFreezeFrame %s" % expanded_freeze_frame.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-J-1939-EXPANDED-FREEZE-FRAME")
        self.writeIdentifiable(child_element, expanded_freeze_frame)
        self.setChildElementOptionalRefType(child_element, "NODE-REF", expanded_freeze_frame.getNodeRef())
        spn_refs = expanded_freeze_frame.getSpnRefs()
        if len(spn_refs) > 0:
            refs_tag = ET.SubElement(child_element, "SPN-REFS")
            for ref in spn_refs:
                self.setChildElementOptionalRefType(refs_tag, "SPN-REF", ref)

    def writeDiagnosticTroubleCodeGroup(self, element: ET.Element, trouble_code_group: DiagnosticTroubleCodeGroup):
        self.logger.debug("Write DiagnosticTroubleCodeGroup %s" % trouble_code_group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TROUBLE-CODE-GROUP")
        self.writeIdentifiable(child_element, trouble_code_group)
        refs = trouble_code_group.getDtcRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "DTCS")
            for ref in refs:
                conditional_element = ET.SubElement(refs_element, "DIAGNOSTIC-TROUBLE-CODE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_element, "DIAGNOSTIC-TROUBLE-CODE-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "GROUP-NUMBER", trouble_code_group.getGroupNumber())

    def writeDiagnosticTroubleCodeJ1939(self, element: ET.Element, trouble_code: DiagnosticTroubleCodeJ1939):
        self.logger.debug("Write DiagnosticTroubleCodeJ1939 %s" % trouble_code.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TROUBLE-CODE-J-1939")
        self.writeIdentifiable(child_element, trouble_code)
        self.setChildElementOptionalRefType(child_element, "DTC-PROPS-REF", trouble_code.getDtcPropsRef())
        self.setChildElementOptionalPositiveInteger(child_element, "FMI", cast(Integer, trouble_code.getFmi()))
        self.setChildElementOptionalEnumValue(child_element, "KIND", trouble_code.getKind())
        self.setChildElementOptionalRefType(child_element, "NODE-REF", trouble_code.getNodeRef())
        self.setChildElementOptionalRefType(child_element, "SPN-REF", trouble_code.getSpnRef())

    def writeDiagnosticParameterElementAccess(self, element: ET.Element, parameter_element_access: DiagnosticParameterElementAccess):
        self.logger.debug("Write DiagnosticParameterElementAccess")
        context_element_refs = parameter_element_access.getContextElementRefs()
        if len(context_element_refs) > 0:
            refs_tag = ET.SubElement(element, "CONTEXT-ELEMENT-REFS")
            for ref in context_element_refs:
                self.setChildElementOptionalRefType(refs_tag, "CONTEXT-ELEMENT-REF", ref)
        self.setChildElementOptionalRefType(element, "TARGET-ELEMENT-REF", parameter_element_access.getTargetElementRef())

    def writeDiagnosticServiceDataMapping(self, element: ET.Element, service_data_mapping: DiagnosticServiceDataMapping):
        self.logger.debug("Write DiagnosticServiceDataMapping %s" % service_data_mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-DATA-MAPPING")
        self.writeDiagnosticMapping(child_element, service_data_mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", service_data_mapping.getDiagnosticDataElementRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-DATA-ELEMENT-IREF", service_data_mapping.getMappedDataElementIRef())
        parameter_element_access = service_data_mapping.getParameterElementAccess()
        if parameter_element_access is not None:
            pea_element = ET.SubElement(child_element, "PARAMETER-ELEMENT-ACCESS")
            self.writeDiagnosticParameterElementAccess(pea_element, parameter_element_access)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-PARAMETER-REF", service_data_mapping.getDiagnosticParameterRef())

    def writeDiagnosticServiceSwMapping(self, element: ET.Element, mapping: DiagnosticServiceSwMapping):
        self.logger.debug("Write DiagnosticServiceSwMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-SW-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "ACCESSED-DATA-PROTOTYPE-IREF", mapping.getAccessedDataPrototypeIRef())
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", mapping.getDiagnosticDataElementRef())
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-PARAMETER-REF", mapping.getDiagnosticParameterRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-BSW-SERVICE-DEPENDENCY-REF", mapping.getMappedBswServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-FLAT-SWC-SERVICE-DEPENDENCY-REF", mapping.getMappedFlatSwcServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getMappedSwcServiceDependencyInSystemIRef())
        parameter_element_access = mapping.getParameterElementAccess()
        if parameter_element_access is not None:
            pea_element = ET.SubElement(child_element, "PARAMETER-ELEMENT-ACCESS")
            self.writeDiagnosticParameterElementAccess(pea_element, parameter_element_access)
        self.setChildElementOptionalRefType(child_element, "SERVICE-INSTANCE-REF", mapping.getServiceInstanceRef())

    def writeDiagnosticEvent(self, element: ET.Element, event: DiagnosticEvent):
        self.logger.debug("Write DiagnosticEvent %s" % event.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT")
        self.writeIdentifiable(child_element, event)
        self.setChildElementOptionalPositiveInteger(child_element, "ASSOCIATED-EVENT-IDENTIFICATION", event.getAssociatedEventIdentification())
        self.setChildElementOptionalEnumValue(child_element, "CLEAR-EVENT-ALLOWED-BEHAVIOR", event.getClearEventAllowedBehavior())
        self.setChildElementOptionalPositiveInteger(child_element, "CONFIRMATION-THRESHOLD", event.getConfirmationThreshold())
        indicators = event.getConnectedIndicators()
        if len(indicators) > 0:
            indicators_element = ET.SubElement(child_element, "CONNECTED-INDICATORS")
            for indicator in indicators:
                self.writeDiagnosticConnectedIndicator(indicators_element, indicator)
        self.setChildElementOptionalEnumValue(child_element, "EVENT-CLEAR-ALLOWED", event.getEventClearAllowed())
        self.setChildElementOptionalEnumValue(child_element, "EVENT-KIND", event.getEventKind())
        self.setChildElementOptionalBooleanValue(child_element, "PRESTORAGE-FREEZE-FRAME", event.getPrestorageFreezeFrame())
        self.setChildElementOptionalBooleanValue(child_element, "PRESTORED-FREEZEFRAME-STORED-IN-NVM", event.getPrestoredFreezeframeStoredInNvm())
        self.setChildElementOptionalBooleanValue(child_element, "RECOVERABLE-IN-SAME-OPERATION-CYCLE", event.getRecoverableInSameOperationCycle())

    def writeDiagnosticExtendedDataRecord(self, element: ET.Element, record: DiagnosticExtendedDataRecord):
        self.logger.debug("Write DiagnosticExtendedDataRecord %s" % record.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EXTENDED-DATA-RECORD")
        self.writeIdentifiable(child_element, record)
        self.setChildElementOptionalString(child_element, "CUSTOM-TRIGGER", record.getCustomTrigger())
        record_elements = record.getRecordElements()
        if len(record_elements) > 0:
            record_elements_element = ET.SubElement(child_element, "RECORD-ELEMENTS")
            for record_element in record_elements:
                self.writeDiagnosticParameter(record_elements_element, record_element)
        self.setChildElementOptionalPositiveInteger(child_element, "RECORD-NUMBER", record.getRecordNumber())
        self.setChildElementOptionalEnumValue(child_element, "TRIGGER", record.getTrigger())
        self.setChildElementOptionalBooleanValue(child_element, "UPDATE", record.getUpdate())

    def writeDiagnosticFreezeFrame(self, element: ET.Element, freeze_frame: DiagnosticFreezeFrame):
        self.logger.debug("Write DiagnosticFreezeFrame %s" % freeze_frame.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FREEZE-FRAME")
        self.writeIdentifiable(child_element, freeze_frame)
        self.setChildElementOptionalString(child_element, "CUSTOM-TRIGGER", freeze_frame.getCustomTrigger())
        self.setChildElementOptionalPositiveInteger(child_element, "RECORD-NUMBER", freeze_frame.getRecordNumber())
        self.setChildElementOptionalEnumValue(child_element, "TRIGGER", freeze_frame.getTrigger())
        self.setChildElementOptionalBooleanValue(child_element, "UPDATE", freeze_frame.getUpdate())

    def writeDiagnosticFunctionIdentifier(self, element: ET.Element, identifier: DiagnosticFunctionIdentifier):
        self.logger.debug("Write DiagnosticFunctionIdentifier %s" % identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FUNCTION-IDENTIFIER")
        self.writeIdentifiable(child_element, identifier)

    def writeDiagnosticEventPortMapping(self, element: ET.Element, mapping: DiagnosticEventPortMapping):
        self.logger.debug("Write DiagnosticEventPortMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-PORT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "BSW-SERVICE-DEPENDENCY-REF", mapping.getBswServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "SWC-FLAT-SERVICE-DEPENDENCY-REF", mapping.getSwcFlatServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getSwcServiceDependencyInSystemIRef())

    def writeDiagnosticAuthTransmitCertificateMapping(self, element: ET.Element, mapping: DiagnosticAuthTransmitCertificateMapping):
        self.logger.debug("Write DiagnosticAuthTransmitCertificateMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AUTH-TRANSMIT-CERTIFICATE-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        cryptoServiceCertificate_refs = mapping.getCryptoServiceCertificateRefs()
        if len(cryptoServiceCertificate_refs) > 0:
            refs_tag = ET.SubElement(child_element, "CRYPTO-SERVICE-CERTIFICATE-REFS")
            for ref in cryptoServiceCertificate_refs:
                self.setChildElementOptionalRefType(refs_tag, "CRYPTO-SERVICE-CERTIFICATE-REF", ref)
        self.setChildElementOptionalRefType(child_element, "SERVICE-INSTANCE-REF", mapping.getServiceInstanceRef())

    def writeDiagnosticSecurityEventReportingModeMapping(self, element: ET.Element, mapping: DiagnosticSecurityEventReportingModeMapping):
        self.logger.debug("Write DiagnosticSecurityEventReportingModeMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SECURITY-EVENT-REPORTING-MODE-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", mapping.getDataElementRef())
        self.setChildElementOptionalRefType(child_element, "SECURITY-EVENT-REF", mapping.getSecurityEventRef())

    def writeDiagnosticDemProvidedDataMapping(self, element: ET.Element, mapping: DiagnosticDemProvidedDataMapping):
        self.logger.debug("Write DiagnosticDemProvidedDataMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DEM-PROVIDED-DATA-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", mapping.getDataElementRef())
        self.setChildElementOptionalNameToken(child_element, "DATA-PROVIDER", mapping.getDataProvider())

    def writeDiagnosticMasterToSlaveEventMapping(self, element: ET.Element, mapping: DiagnosticMasterToSlaveEventMapping):
        self.logger.debug("Write DiagnosticMasterToSlaveEventMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-MASTER-TO-SLAVE-EVENT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "MASTER-EVENT-REF", mapping.getMasterEventRef())
        self.setChildElementOptionalRefType(child_element, "SLAVE-EVENT-REF", mapping.getSlaveEventRef())

    def writeDiagnosticEventToSecurityEventMapping(self, element: ET.Element, mapping: DiagnosticEventToSecurityEventMapping):
        self.logger.debug("Write DiagnosticEventToSecurityEventMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-SECURITY-EVENT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "SECURITY-EVENT-PROPS-REF", mapping.getSecurityEventPropsRef())

    def writeDiagnosticInhibitSourceEventMapping(self, element: ET.Element, mapping: DiagnosticInhibitSourceEventMapping):
        self.logger.debug("Write DiagnosticInhibitSourceEventMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-INHIBIT-SOURCE-EVENT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "EVENT-GROUP-REF", mapping.getEventGroupRef())
        self.setChildElementOptionalRefType(child_element, "INHIBITION-SOURCE-REF", mapping.getInhibitionSourceRef())

    def writeDiagnosticFimAliasEventMapping(self, element: ET.Element, mapping: DiagnosticFimAliasEventMapping):
        self.logger.debug("Write DiagnosticFimAliasEventMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FIM-ALIAS-EVENT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "ACTUAL-EVENT-REF", mapping.getActualEventRef())
        self.setChildElementOptionalRefType(child_element, "ALIAS-EVENT-REF", mapping.getAliasEventRef())

    def writeCpSwClusterToDiagEventMapping(self, element: ET.Element, mapping: CpSwClusterToDiagEventMapping):
        self.logger.debug("Write CpSwClusterToDiagEventMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "CP-SW-CLUSTER-TO-DIAG-EVENT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CP-SOFTWARE-CLUSTER-RESOURCE-REF", mapping.getCpSoftwareClusterResourceRef())
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())

    def writeCpSwClusterResourceToDiagDataElemMapping(self, element: ET.Element, mapping: CpSwClusterResourceToDiagDataElemMapping):
        self.logger.debug("Write CpSwClusterResourceToDiagDataElemMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "CP-SW-CLUSTER-RESOURCE-TO-DIAG-DATA-ELEM-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CP-SOFTWARE-CLUSTER-RESOURCE-REF", mapping.getCpSoftwareClusterResourceRef())
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-DATA-ELEMENT-REF", mapping.getDiagnosticDataElementRef())

    def writeCpSwClusterToDiagRoutineSubfunctionMapping(self, element: ET.Element, mapping: CpSwClusterToDiagRoutineSubfunctionMapping):
        self.logger.debug("Write CpSwClusterToDiagRoutineSubfunctionMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "CP-SW-CLUSTER-TO-DIAG-ROUTINE-SUBFUNCTION-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CP-SOFTWARE-CLUSTER-RESOURCE-REF", mapping.getCpSoftwareClusterResourceRef())
        self.setChildElementOptionalRefType(child_element, "ROUTINE-SUBFUNCTION-REF", mapping.getRoutineSubfunctionRef())

    def writeCpSwClusterResourceToDiagFunctionIdMapping(self, element: ET.Element, mapping: CpSwClusterResourceToDiagFunctionIdMapping):
        self.logger.debug("Write CpSwClusterResourceToDiagFunctionIdMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "CP-SW-CLUSTER-RESOURCE-TO-DIAG-FUNCTION-ID-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "CP-SOFTWARE-CLUSTER-RESOURCE-REF", mapping.getCpSoftwareClusterResourceRef())
        self.setChildElementOptionalRefType(child_element, "FUNCTION-IDENTIFIER-REF", mapping.getFunctionIdentifierRef())

    def writeRoleBasedResourceDependency(self, element: ET.Element, dependency: RoleBasedResourceDependency):
        self.logger.debug("Write RoleBasedResourceDependency")
        self.setChildElementOptionalRefType(element, "RESOURCE-REF", dependency.getResourceRef())
        self.setChildElementOptionalIdentifier(element, "ROLE", dependency.getRole())

    def writeCpSoftwareClusterResource(self, element: ET.Element, resource: CpSoftwareClusterResource):
        self.logger.debug("Write CpSoftwareClusterResource %s" % resource.getShortName())
        self.writeIdentifiable(element, resource)
        dependent_resources = resource.getDependentResources()
        if len(dependent_resources) > 0:
            deps_tag = ET.SubElement(element, "DEPENDENT-RESOURCES")
            for dependency in dependent_resources:
                dep_element = ET.SubElement(deps_tag, "ROLE-BASED-RESOURCE-DEPENDENCY")
                self.writeRoleBasedResourceDependency(dep_element, dependency)
        self.setChildElementOptionalPositiveInteger(element, "GLOBAL-RESOURCE-ID", cast(Integer, resource.getGlobalResourceId()))
        self.setChildElementOptionalBooleanValue(element, "IS-MANDATORY", resource.getIsMandatory())

    def writeCpSoftwareClusterCommunicationResource(self, element: ET.Element, resource: CpSoftwareClusterCommunicationResource):
        # Populates the CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE element created by the caller;
        # the XSD CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE group (AUTOSAR_00052.xsd l.24239)
        # orders COM-PROPS (atp.Status="removed", not modeled) then COMMUNICATION-RESOURCE-PROPS,
        # a 0..1 wrapper whose inner choice names the concrete props element.
        self.logger.debug("Write CpSoftwareClusterCommunicationResource %s" % resource.getShortName())
        self.writeCpSoftwareClusterResource(element, resource)
        props = resource.getCommunicationResourceProps()
        if props is not None:
            communication_resource_props_element = ET.SubElement(element, "COMMUNICATION-RESOURCE-PROPS")
            if isinstance(props, ClientServerOperationComProps):
                client_server_element = ET.SubElement(communication_resource_props_element, "CLIENT-SERVER-OPERATION-COM-PROPS")
                self.writeClientServerOperationComProps(client_server_element, props)
            elif isinstance(props, DataComProps):
                data_com_element = ET.SubElement(communication_resource_props_element, "DATA-COM-PROPS")
                self.writeDataComProps(data_com_element, props)

    def writeCpSoftwareClusterServiceResource(self, element: ET.Element, resource: CpSoftwareClusterServiceResource):
        # Populates the CP-SOFTWARE-CLUSTER-SERVICE-RESOURCE element created by the caller;
        # the XSD CP-SOFTWARE-CLUSTER-SERVICE-RESOURCE group (AUTOSAR_00052.xsd l.24595) carries
        # the 0..1 RESOURCE-NEEDS-REFS wrapper (Table 11.14 resourceNeeds), emitted only when
        # non-empty; the CpSoftwareClusterResource base level is owned by the base helper.
        self.logger.debug("Write CpSoftwareClusterServiceResource %s" % resource.getShortName())
        self.writeCpSoftwareClusterResource(element, resource)
        resource_needs_refs = resource.getResourceNeedsRefs()
        if len(resource_needs_refs) > 0:
            refs_tag = ET.SubElement(element, "RESOURCE-NEEDS-REFS")
            for ref in resource_needs_refs:
                self.setChildElementOptionalRefType(refs_tag, "RESOURCE-NEEDS-REF", ref)

    def writeCpSoftwareClusterResourcePool(self, element: ET.Element, resource_pool: CpSoftwareClusterResourcePool):
        # The XSD CP-SOFTWARE-CLUSTER-RESOURCE-POOL group (AUTOSAR_00052.xsd l.24470) element
        # order is ECU-SCOPE-REFS then RESOURCES; the aggregation wrappers are emitted only
        # when non-empty and the RESOURCES choice names the concrete CpSoftwareClusterResource
        # subtypes.
        self.logger.debug("Write CpSoftwareClusterResourcePool %s" % resource_pool.getShortName())
        child_element = ET.SubElement(element, "CP-SOFTWARE-CLUSTER-RESOURCE-POOL")
        self.writeIdentifiable(child_element, resource_pool)
        ecu_scope_refs = resource_pool.getEcuScopeRefs()
        if len(ecu_scope_refs) > 0:
            wrapper_element = ET.SubElement(child_element, "ECU-SCOPE-REFS")
            for ref in ecu_scope_refs:
                self.setChildElementOptionalRefType(wrapper_element, "ECU-SCOPE-REF", ref)
        resources = resource_pool.getResources()
        if len(resources) > 0:
            wrapper_element = ET.SubElement(child_element, "RESOURCES")
            for resource in resources:
                if isinstance(resource, CpSoftwareClusterCommunicationResource):
                    self.writeCpSoftwareClusterCommunicationResource(ET.SubElement(wrapper_element, "CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE"), resource)
                elif isinstance(resource, CpSoftwareClusterServiceResource):
                    self.writeCpSoftwareClusterServiceResource(ET.SubElement(wrapper_element, "CP-SOFTWARE-CLUSTER-SERVICE-RESOURCE"), resource)
                else:
                    self.notImplemented("Unsupported CpSoftwareClusterResource subtype <%s>" % type(resource).__name__)

    def writeCpSoftwareClusterBinaryManifestDescriptor(self, element: ET.Element, descriptor: CpSoftwareClusterBinaryManifestDescriptor):
        # The XSD CP-SOFTWARE-CLUSTER-BINARY-MANIFEST-DESCRIPTOR group (AUTOSAR_00052.xsd l.24143)
        # element order is CP-SOFTWARE-CLUSTER-REF, META-DATA-FIELDS, PROVIDE-RESOURCES,
        # REQUIRE-RESOURCES, RESOURCE-DEFINITIONS, SOFTWARE-CLUSTER-ID; the aggregation wrappers
        # are emitted only when non-empty. The resource-family wrappers dispatch to the synced
        # BinaryManifest* helpers (PROVIDE-RESOURCES l.24176 / REQUIRE-RESOURCES l.24187 /
        # RESOURCE-DEFINITIONS l.24198, caller-created item elements) and META-DATA-FIELDS
        # (l.24165) to writeBinaryManifestMetaDataField, which creates its own
        # BINARY-MANIFEST-META-DATA-FIELD element.
        self.logger.debug("CpSoftwareClusterBinaryManifestDescriptor %s" % descriptor.getShortName())
        child_element = ET.SubElement(element, "CP-SOFTWARE-CLUSTER-BINARY-MANIFEST-DESCRIPTOR")
        self.writeIdentifiable(child_element, descriptor)
        self.setChildElementOptionalRefType(child_element, "CP-SOFTWARE-CLUSTER-REF", descriptor.getCpSoftwareClusterRef())
        meta_data_fields = descriptor.getMetaDataFields()
        if len(meta_data_fields) > 0:
            wrapper_element = ET.SubElement(child_element, "META-DATA-FIELDS")
            for field in meta_data_fields:
                self.writeBinaryManifestMetaDataField(wrapper_element, field)
        provide_resources = descriptor.getProvideResources()
        if len(provide_resources) > 0:
            wrapper_element = ET.SubElement(child_element, "PROVIDE-RESOURCES")
            for provide_resource in provide_resources:
                self.writeBinaryManifestProvideResource(ET.SubElement(wrapper_element, "BINARY-MANIFEST-PROVIDE-RESOURCE"), provide_resource)
        require_resources = descriptor.getRequireResources()
        if len(require_resources) > 0:
            wrapper_element = ET.SubElement(child_element, "REQUIRE-RESOURCES")
            for require_resource in require_resources:
                self.writeBinaryManifestRequireResource(ET.SubElement(wrapper_element, "BINARY-MANIFEST-REQUIRE-RESOURCE"), require_resource)
        resource_definitions = descriptor.getResourceDefinitions()
        if len(resource_definitions) > 0:
            wrapper_element = ET.SubElement(child_element, "RESOURCE-DEFINITIONS")
            for resource_definition in resource_definitions:
                self.writeBinaryManifestResourceDefinition(ET.SubElement(wrapper_element, "BINARY-MANIFEST-RESOURCE-DEFINITION"), resource_definition)
        self.setChildElementOptionalPositiveInteger(child_element, "SOFTWARE-CLUSTER-ID", cast(Integer, descriptor.getSoftwareClusterId()))

    def writeDiagnosticEventToTroubleCodeJ1939Mapping(self, element: ET.Element, mapping: DiagnosticEventToTroubleCodeJ1939Mapping):
        self.logger.debug("Write DiagnosticEventToTroubleCodeJ1939Mapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-TROUBLE-CODE-J-1939-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "TROUBLE-CODE-J-1939-REF", mapping.getTroubleCodeJ1939Ref())

    def writeDiagnosticTroubleCodeUdsToTroubleCodeObdMapping(self, element: ET.Element, mapping: DiagnosticTroubleCodeUdsToTroubleCodeObdMapping):
        self.logger.debug("Write DiagnosticTroubleCodeUdsToTroubleCodeObdMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TROUBLE-CODE-UDS-TO-TROUBLE-CODE-OBD-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "TROUBLE-CODE-OBD-REF", mapping.getTroubleCodeObdRef())
        self.setChildElementOptionalRefType(child_element, "TROUBLE-CODE-UDS-REF", mapping.getTroubleCodeUdsRef())

    def writeDiagnosticIumpr(self, element: ET.Element, iumpr: DiagnosticIumpr):
        self.logger.debug("Write DiagnosticIumpr %s" % iumpr.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR")
        self.writeIdentifiable(child_element, iumpr)
        self.setChildElementOptionalRefType(child_element, "EVENT-REF", iumpr.getEventRef())
        self.setChildElementOptionalEnumValue(child_element, "RATIO-KIND", iumpr.getRatioKind())

    def writeDiagnosticIumprDenominatorGroup(self, element: ET.Element, group: DiagnosticIumprDenominatorGroup):
        self.logger.debug("Write DiagnosticIumprDenominatorGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR-DENOMINATOR-GROUP")
        self.writeIdentifiable(child_element, group)
        refs = group.getIumprRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "IUMPR-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "IUMPR-REF", ref)

    def writeDiagnosticIumprGroup(self, element: ET.Element, group: DiagnosticIumprGroup):
        self.logger.debug("Write DiagnosticIumprGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR-GROUP")
        self.writeIdentifiable(child_element, group)
        group_identifier = group.getGroupIdentifier()
        if group_identifier is not None:
            self.writeNameTokenValueVariationPoint(child_element, group_identifier, "GROUP-IDENTIFIER")
        identifier = group.getIumprGroupIdentifier()
        if identifier is not None:
            identifiers_tag = ET.SubElement(child_element, "IUMPR-GROUP-IDENTIFIERS")
            self.writeDiagnosticIumprGroupIdentifier(identifiers_tag, identifier)
        refs = group.getIumprRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "IUMPR-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "IUMPR-REF", ref)

    def writeDiagnosticIumprGroupIdentifier(self, element: ET.Element, identifier: DiagnosticIumprGroupIdentifier):
        self.logger.debug("Write DiagnosticIumprGroupIdentifier")
        identifier_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR-GROUP-IDENTIFIER")
        self.setChildElementOptionalNameToken(identifier_element, "GROUP-ID", identifier.getGroupId())

    def writeDiagnosticIumprToFunctionIdentifierMapping(self, element: ET.Element, mapping: DiagnosticIumprToFunctionIdentifierMapping):
        self.logger.debug("Write DiagnosticIumprToFunctionIdentifierMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IUMPR-TO-FUNCTION-IDENTIFIER-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "FUNCTION-IDENTIFIER-REF", mapping.getFunctionIdentifierRef())
        self.setChildElementOptionalRefType(child_element, "IUMPR-REF", mapping.getIumprRef())

    def writeDiagnosticJ1939SpnMapping(self, element: ET.Element, mapping: DiagnosticJ1939SpnMapping):
        self.logger.debug("Write DiagnosticJ1939SpnMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-J-1939-SPN-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        sendingNode_refs = mapping.getSendingNodeRefs()
        if len(sendingNode_refs) > 0:
            refs_tag = ET.SubElement(child_element, "SENDING-NODE-REFS")
            for ref in sendingNode_refs:
                self.setChildElementOptionalRefType(refs_tag, "SENDING-NODE-REF", ref)
        self.setChildElementOptionalRefType(child_element, "SPN-REF", mapping.getSpnRef())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeDiagnosticJ1939Node(self, element: ET.Element, mapping: DiagnosticJ1939Node):
        self.logger.debug("Write DiagnosticJ1939Node %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-J-1939-NODE")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "NM-NODE-REF", mapping.getNmNodeRef())

    def writeDiagnosticJ1939SwMapping(self, element: ET.Element, mapping: DiagnosticJ1939SwMapping):
        self.logger.debug("Write DiagnosticJ1939SwMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-J-1939-SW-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "NODE-REF", mapping.getNodeRef())
        self.setChildElementOptionalRefType(child_element, "SW-COMPONENT-PROTOTYPE-IREF", mapping.getSwComponentPrototypeRef())

    def writeDiagnosticFimFunctionMapping(self, element: ET.Element, mapping: DiagnosticFimFunctionMapping):
        self.logger.debug("Write DiagnosticFimFunctionMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FIM-FUNCTION-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "MAPPED-BSW-SERVICE-DEPENDENCY-REF", mapping.getMappedBswServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-FLAT-SWC-SERVICE-DEPENDENCY-REF", mapping.getMappedFlatSwcServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-FUNCTION-REF", mapping.getMappedFunctionRef())
        self.setChildElementOptionalRefType(child_element, "MAPPED-SWC-SERVICE-DEPENDENCY-IREF", mapping.getMappedSwcServiceDependencyRef())

    def writeDiagnosticFimAliasEvent(self, element: ET.Element, alias_event: DiagnosticFimAliasEvent):
        self.logger.debug("Write DiagnosticFimAliasEvent %s" % alias_event.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FIM-ALIAS-EVENT")
        self.writeIdentifiable(child_element, alias_event)

    def writeDiagnosticFimAliasEventGroup(self, element: ET.Element, mapping: DiagnosticFimAliasEventGroup):
        self.logger.debug("Write DiagnosticFimAliasEventGroup %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FIM-ALIAS-EVENT-GROUP")
        self.writeIdentifiable(child_element, mapping)
        groupedAliasEvent_refs = mapping.getGroupedAliasEventRefs()
        if len(groupedAliasEvent_refs) > 0:
            refs_tag = ET.SubElement(child_element, "GROUPED-ALIAS-EVENT-REFS")
            for ref in groupedAliasEvent_refs:
                self.setChildElementOptionalRefType(refs_tag, "GROUPED-ALIAS-EVENT-REF", ref)

    def writeDiagnosticFimAliasEventGroupMapping(self, element: ET.Element, mapping: DiagnosticFimAliasEventGroupMapping):
        self.logger.debug("Write DiagnosticFimAliasEventGroupMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-FIM-ALIAS-EVENT-GROUP-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "ACTUAL-EVENT-REF", mapping.getActualEventRef())
        self.setChildElementOptionalRefType(child_element, "ALIAS-EVENT-REF", mapping.getAliasEventRef())

    def writeDiagnosticOperationCycle(self, element: ET.Element, cycle: DiagnosticOperationCycle):
        self.logger.debug("Write DiagnosticOperationCycle %s" % cycle.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-OPERATION-CYCLE")
        self.writeIdentifiable(child_element, cycle)
        self.setChildElementOptionalEnumValue(child_element, "TYPE", cycle.getType())

    def writeDiagnosticOperationCyclePortMapping(self, element: ET.Element, mapping: DiagnosticOperationCyclePortMapping):
        self.logger.debug("Write DiagnosticOperationCyclePortMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-OPERATION-CYCLE-PORT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "OPERATION-CYCLE-REF", mapping.getOperationCycleRef())
        self.setChildElementOptionalRefType(child_element, "SWC-FLAT-SERVICE-DEPENDENCY-REF", mapping.getSwcFlatServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getSwcServiceDependencyInSystemIRef())

    def writeDiagnosticEnableConditionPortMapping(self, element: ET.Element, mapping: DiagnosticEnableConditionPortMapping):
        self.logger.debug("Write DiagnosticEnableConditionPortMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENABLE-CONDITION-PORT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "ENABLE-CONDITION-REF", mapping.getEnableConditionRef())
        self.setChildElementOptionalRefType(child_element, "SWC-FLAT-SERVICE-DEPENDENCY-REF", mapping.getSwcFlatServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getSwcServiceDependencyInSystemIRef())

    def writeDiagnosticStorageConditionPortMapping(self, element: ET.Element, mapping: DiagnosticStorageConditionPortMapping):
        self.logger.debug("Write DiagnosticStorageConditionPortMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-STORAGE-CONDITION-PORT-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-STORAGE-CONDITION-REF", mapping.getDiagnosticStorageConditionRef())
        self.setChildElementOptionalRefType(child_element, "SWC-FLAT-SERVICE-DEPENDENCY-REF", mapping.getSwcFlatServiceDependencyRef())
        self.setChildElementOptionalRefType(child_element, "SWC-SERVICE-DEPENDENCY-IN-SYSTEM-IREF", mapping.getSwcServiceDependencyInSystemIRef())

    def writeDiagnosticEventToDebounceAlgorithmMapping(self, element: ET.Element, mapping: DiagnosticEventToDebounceAlgorithmMapping):
        self.logger.debug("Write DiagnosticEventToDebounceAlgorithmMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-DEBOUNCE-ALGORITHM-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DEBOUNCE-ALGORITHM-REF", mapping.getDebounceAlgorithmRef())
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())

    def writeDiagnosticEventToEnableConditionGroupMapping(self, element: ET.Element, mapping: DiagnosticEventToEnableConditionGroupMapping):
        self.logger.debug("Write DiagnosticEventToEnableConditionGroupMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-ENABLE-CONDITION-GROUP-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "ENABLE-CONDITION-GROUP-REF", mapping.getEnableConditionGroupRef())

    def writeDiagnosticEventToOperationCycleMapping(self, element: ET.Element, mapping: DiagnosticEventToOperationCycleMapping):
        self.logger.debug("Write DiagnosticEventToOperationCycleMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-OPERATION-CYCLE-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "OPERATION-CYCLE-REF", mapping.getOperationCycleRef())

    def writeDiagnosticEventToStorageConditionGroupMapping(self, element: ET.Element, mapping: DiagnosticEventToStorageConditionGroupMapping):
        self.logger.debug("Write DiagnosticEventToStorageConditionGroupMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-STORAGE-CONDITION-GROUP-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "STORAGE-CONDITION-GROUP-REF", mapping.getStorageConditionGroupRef())

    def writeDiagnosticEventToTroubleCodeUdsMapping(self, element: ET.Element, mapping: DiagnosticEventToTroubleCodeUdsMapping):
        self.logger.debug("Write DiagnosticEventToTroubleCodeUdsMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-TO-TROUBLE-CODE-UDS-MAPPING")
        self.writeDiagnosticMapping(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-EVENT-REF", mapping.getDiagnosticEventRef())
        self.setChildElementOptionalRefType(child_element, "TROUBLE-CODE-UDS-REF", mapping.getTroubleCodeUdsRef())

    def writeDiagnosticContributionSet(self, element: ET.Element, contribution_set: DiagnosticContributionSet):
        self.logger.debug("Write DiagnosticContributionSet %s" % contribution_set.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CONTRIBUTION-SET")
        self.writeIdentifiable(child_element, contribution_set)
        commonProperties_value = contribution_set.getCommonProperties()
        if commonProperties_value is not None:
            self.writeDiagnosticCommonProps(child_element, commonProperties_value)
        element_refs = contribution_set.getElementRefs()
        if len(element_refs) > 0:
            elements_tag = ET.SubElement(child_element, "ELEMENTS")
            for ref in element_refs:
                conditional_tag = ET.SubElement(elements_tag, "DIAGNOSTIC-COMMON-ELEMENT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "DIAGNOSTIC-COMMON-ELEMENT-REF", ref)
        service_table_refs = contribution_set.getServiceTableRefs()
        if len(service_table_refs) > 0:
            service_tables_tag = ET.SubElement(child_element, "SERVICE-TABLES")
            for ref in service_table_refs:
                conditional_tag = ET.SubElement(service_tables_tag, "DIAGNOSTIC-SERVICE-TABLE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "DIAGNOSTIC-SERVICE-TABLE-REF", ref)

    def writeDiagnosticProtocol(self, element: ET.Element, protocol: DiagnosticProtocol):
        self.logger.debug("Write DiagnosticProtocol %s" % protocol.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-PROTOCOL")
        self.writeIdentifiable(child_element, protocol)
        connection_refs = protocol.getDiagnosticConnectionRefs()
        if len(connection_refs) > 0:
            connections_tag = ET.SubElement(child_element, "DIAGNOSTIC-CONNECTIONS")
            for ref in connection_refs:
                conditional_tag = ET.SubElement(connections_tag, "DIAGNOSTIC-CONNECTION-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "DIAGNOSTIC-CONNECTION-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", protocol.getPriority())
        self.setChildElementOptionalNameToken(child_element, "PROTOCOL-KIND", protocol.getProtocolKind())
        self.setChildElementOptionalBooleanValue(child_element, "SEND-RESP-PEND-ON-TRANS-TO-BOOT", protocol.getSendRespPendOnTransToBoot())
        service_table_ref = protocol.getServiceTableRef()
        if service_table_ref is not None:
            service_tables_tag = ET.SubElement(child_element, "SERVICE-TABLES")
            conditional_tag = ET.SubElement(service_tables_tag, "DIAGNOSTIC-SERVICE-TABLE-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_tag, "DIAGNOSTIC-SERVICE-TABLE-REF", service_table_ref)

    def writeDiagnosticMapping(self, element: ET.Element, mapping: DiagnosticMapping):
        self.writeIdentifiable(element, mapping)
        self.setChildElementOptionalRefType(element, "PROVIDER-SOFTWARE-CLUSTER-REF", mapping.getProviderSoftwareClusterRef())
        self.setChildElementOptionalRefType(element, "REQUESTER-SOFTWARE-CLUSTER-REF", mapping.getRequesterSoftwareClusterRef())

    def writeDiagnosticAbstractDataIdentifier(self, element: ET.Element, did: DiagnosticAbstractDataIdentifier):
        self.writeIdentifiable(element, did)
        self.setChildElementOptionalPositiveInteger(element, "ID", did.getId())

    def writeDiagnosticDataByIdentifier(self, element: ET.Element, data_by_identifier: DiagnosticDataByIdentifier):
        self.setChildElementOptionalRefType(element, "DATA-IDENTIFIER-REF", data_by_identifier.getDataIdentifier())

    def writeDiagnosticReadDataByIdentifier(self, element: ET.Element, read_data_by_identifier: DiagnosticReadDataByIdentifier):
        self.logger.debug("Write DiagnosticReadDataByIdentifier %s" % read_data_by_identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-DATA-BY-IDENTIFIER")
        self.writeIdentifiable(child_element, read_data_by_identifier)
        self.writeDiagnosticDataByIdentifier(child_element, read_data_by_identifier)
        self.setChildElementOptionalRefType(child_element, "READ-CLASS-REF", read_data_by_identifier.getReadClass())

    def writeDiagnosticWriteDataByIdentifier(self, element: ET.Element, write_data_by_identifier: DiagnosticWriteDataByIdentifier):
        self.logger.debug("Write DiagnosticWriteDataByIdentifier %s" % write_data_by_identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-WRITE-DATA-BY-IDENTIFIER")
        self.writeIdentifiable(child_element, write_data_by_identifier)
        self.writeDiagnosticDataByIdentifier(child_element, write_data_by_identifier)
        self.setChildElementOptionalRefType(child_element, "WRITE-CLASS-REF", write_data_by_identifier.getWriteClass())

    def writeDiagnosticReadScalingDataByIdentifier(self, element: ET.Element, read_scaling_data_by_identifier: DiagnosticReadScalingDataByIdentifier):
        self.logger.debug("Write DiagnosticReadScalingDataByIdentifier %s" % read_scaling_data_by_identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-SCALING-DATA-BY-IDENTIFIER")
        self.writeIdentifiable(child_element, read_scaling_data_by_identifier)
        self.writeDiagnosticDataByIdentifier(child_element, read_scaling_data_by_identifier)
        self.setChildElementOptionalRefType(child_element, "READ-SCALING-DATA-CLASS-REF", read_scaling_data_by_identifier.getReadScalingDataClass())

    def writeDiagnosticRoutineSubfunction(self, element: ET.Element, routine_subfunction: DiagnosticRoutineSubfunction):
        self.setChildElementOptionalRefType(element, "ACCESS-PERMISSION-REF", routine_subfunction.getAccessPermission())

    def writeDiagnosticStartRoutine(self, element: ET.Element, start_routine: Optional[DiagnosticStartRoutine]):
        if start_routine is not None:
            self.logger.debug("Write DiagnosticStartRoutine %s" % start_routine.getShortName())
            self.writeIdentifiable(element, start_routine)
            self.writeDiagnosticRoutineSubfunction(element, start_routine)
            requests = start_routine.getRequest()
            if len(requests) > 0:
                requests_tag = ET.SubElement(element, "REQUESTS")
                for request in requests:
                    self.writeDiagnosticParameter(requests_tag, request)
            responses = start_routine.getResponse()
            if len(responses) > 0:
                responses_tag = ET.SubElement(element, "RESPONSES")
                for response in responses:
                    self.writeDiagnosticParameter(responses_tag, response)

    def writeDiagnosticStopRoutine(self, element: ET.Element, stop_routine: Optional[DiagnosticStopRoutine]):
        if stop_routine is not None:
            self.logger.debug("Write DiagnosticStopRoutine %s" % stop_routine.getShortName())
            self.writeIdentifiable(element, stop_routine)
            self.writeDiagnosticRoutineSubfunction(element, stop_routine)
            requests = stop_routine.getRequest()
            if len(requests) > 0:
                requests_tag = ET.SubElement(element, "REQUESTS")
                for request in requests:
                    self.writeDiagnosticParameter(requests_tag, request)
            responses = stop_routine.getResponse()
            if len(responses) > 0:
                responses_tag = ET.SubElement(element, "RESPONSES")
                for response in responses:
                    self.writeDiagnosticParameter(responses_tag, response)

    def writeDiagnosticRequestRoutineResults(self, element: ET.Element, request_results: Optional[DiagnosticRequestRoutineResults]):
        if request_results is not None:
            self.logger.debug("Write DiagnosticRequestRoutineResults %s" % request_results.getShortName())
            self.writeIdentifiable(element, request_results)
            self.writeDiagnosticRoutineSubfunction(element, request_results)
            requests = request_results.getRequest()
            if len(requests) > 0:
                requests_tag = ET.SubElement(element, "REQUESTS")
                for request in requests:
                    self.writeDiagnosticParameter(requests_tag, request)
            responses = request_results.getResponse()
            if len(responses) > 0:
                responses_tag = ET.SubElement(element, "RESPONSES")
                for response in responses:
                    self.writeDiagnosticParameter(responses_tag, response)

    def writeDiagnosticRoutine(self, element: ET.Element, routine: DiagnosticRoutine):
        self.logger.debug("Write DiagnosticRoutine %s" % routine.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE")
        self.writeIdentifiable(child_element, routine)
        self.setChildElementOptionalPositiveInteger(child_element, "ID", routine.getId())
        requestResult_value = routine.getRequestResult()
        if requestResult_value is not None:
            request_result_element = ET.SubElement(child_element, "REQUEST-RESULT")
            self.writeDiagnosticRequestRoutineResults(request_result_element, requestResult_value)
        self.setChildElementOptionalPositiveInteger(child_element, "ROUTINE-INFO", routine.getRoutineInfo())
        start_value = routine.getStart()
        if start_value is not None:
            start_element = ET.SubElement(child_element, "START")
            self.writeDiagnosticStartRoutine(start_element, start_value)
        stop_value = routine.getStop()
        if stop_value is not None:
            stop_element = ET.SubElement(child_element, "STOP")
            self.writeDiagnosticStopRoutine(stop_element, stop_value)

    def writeDiagnosticRoutineControl(self, element: ET.Element, routine_control: DiagnosticRoutineControl):
        self.logger.debug("Write DiagnosticRoutineControl %s" % routine_control.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-CONTROL")
        self.writeIdentifiable(child_element, routine_control)
        self.setChildElementOptionalRefType(child_element, "ROUTINE-CONTROL-CLASS-REF", routine_control.getRoutineControlClass())
        self.setChildElementOptionalRefType(child_element, "ROUTINE-REF", routine_control.getRoutine())

    def writeDiagnosticRoutineControlClass(self, element: ET.Element, routine_control_class: DiagnosticRoutineControlClass):
        self.logger.debug("Write DiagnosticRoutineControlClass %s" % routine_control_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-CONTROL-CLASS")
        self.writeIdentifiable(child_element, routine_control_class)

    def writeDiagnosticDataIdentifier(self, element: ET.Element, did: DiagnosticDataIdentifier):
        self.logger.debug("Write DiagnosticDataIdentifier %s" % did.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-IDENTIFIER")
        self.writeDiagnosticAbstractDataIdentifier(child_element, did)
        data_elements = did.getDataElements()
        if len(data_elements) > 0:
            data_elements_tag = ET.SubElement(child_element, "DATA-ELEMENTS")
            for data_element in data_elements:
                self.writeDiagnosticParameter(data_elements_tag, data_element)
        self.setChildElementOptionalPositiveInteger(child_element, "DID-SIZE", cast(Integer, did.getDidSize()))
        self.setChildElementOptionalBooleanValue(child_element, "REPRESENTS-VIN", did.getRepresentsVin())
        supportInfoByte_value = did.getSupportInfoByte()
        if supportInfoByte_value is not None:
            self.writeDiagnosticSupportInfoByte(child_element, supportInfoByte_value)

    def writeDiagnosticDataIdentifierSet(self, element: ET.Element, data_identifier_set: DiagnosticDataIdentifierSet):
        self.logger.debug("Write DiagnosticDataIdentifierSet %s" % data_identifier_set.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-IDENTIFIER-SET")
        self.writeIdentifiable(child_element, data_identifier_set)
        refs = data_identifier_set.getDataIdentifierRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "DATA-IDENTIFIER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "DATA-IDENTIFIER-REF", ref)

    def writeDiagnosticAbstractParameter(self, element: ET.Element, parameter: DiagnosticAbstractParameter):
        self.writeARObject(element, parameter)
        self.setChildElementOptionalPositiveInteger(element, "BIT-OFFSET", cast(Integer, parameter.getBitOffset()))
        data_element = parameter.getDataElement()
        if data_element is not None:
            data_elements_tag = ET.SubElement(element, "DATA-ELEMENTS")
            self.writeDiagnosticDataElement(data_elements_tag, data_element)
        self.setChildElementOptionalPositiveInteger(element, "PARAMETER-SIZE", cast(Integer, parameter.getParameterSize()))

    def writeDiagnosticDataElement(self, element: ET.Element, data_element: DiagnosticDataElement):
        self.logger.debug("Write DiagnosticDataElement %s" % data_element.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-ELEMENT")
        self.writeIdentifiable(child_element, data_element, write_variation_point=False)
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", data_element.getArraySizeSemantics())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUMBER-OF-ELEMENTS", cast(Integer, data_element.getMaxNumberOfElements()))
        self.setChildElementOptionalPositiveInteger(child_element, "SCALING-INFO-SIZE", cast(Integer, data_element.getScalingInfoSize()))
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", data_element.getSwDataDefProps())
        self.writeVariationPoint(child_element, data_element.getVariationPoint())

    def writeDiagnosticSupportInfoByte(self, element: ET.Element, support_info_byte: Optional[DiagnosticSupportInfoByte]):
        if support_info_byte is not None:
            self.logger.debug("Write DiagnosticSupportInfoByte")
            support_info_byte_element = ET.SubElement(element, "SUPPORT-INFO-BYTE")
            self.setChildElementOptionalPositiveInteger(support_info_byte_element, "POSITION", support_info_byte.getPosition())
            self.setChildElementOptionalPositiveInteger(support_info_byte_element, "SIZE", support_info_byte.getSize())

    def writeDiagnosticParameterSupportInfo(self, element: ET.Element, support_info: Optional[DiagnosticParameterSupportInfo]):
        if support_info is not None:
            self.logger.debug("Write DiagnosticParameterSupportInfo")
            support_info_element = ET.SubElement(element, "SUPPORT-INFO")
            self.setChildElementOptionalPositiveInteger(support_info_element, "SUPPORT-INFO-BIT", support_info.getSupportInfoBit())

    def writeDdsCpQosProfile(self, element: ET.Element, profile: DdsCpQosProfile):
        child_element = ET.SubElement(element, "DDS-CP-QOS-PROFILE")
        self.writeIdentifiable(child_element, profile)
        deadline = profile.getDeadline()
        if deadline is not None:
            self.writeDdsDeadline(child_element, deadline)
        destination_order = profile.getDestinationOrder()
        if destination_order is not None:
            self.writeDdsDestinationOrder(child_element, destination_order)
        durability = profile.getDurability()
        if durability is not None:
            self.writeDdsDurability(child_element, durability)
        durability_service = profile.getDurabilityService()
        if durability_service is not None:
            self.writeDdsDurabilityService(child_element, durability_service)
        history = profile.getHistory()
        if history is not None:
            self.writeDdsHistory(child_element, history)
        latency_budget = profile.getLatencyBudget()
        if latency_budget is not None:
            self.writeDdsLatencyBudget(child_element, latency_budget)
        lifespan = profile.getLifespan()
        if lifespan is not None:
            self.writeDdsLifespan(child_element, lifespan)
        liveliness = profile.getLiveliness()
        if liveliness is not None:
            self.writeDdsLiveliness(child_element, liveliness)
        ownership = profile.getOwnership()
        if ownership is not None:
            self.writeDdsOwnership(child_element, ownership)
        ownership_strength = profile.getOwnershipStrength()
        if ownership_strength is not None:
            self.writeDdsOwnershipStrength(child_element, ownership_strength)
        reliability = profile.getReliability()
        if reliability is not None:
            self.writeDdsReliability(child_element, reliability)
        resource_limits = profile.getResourceLimits()
        if resource_limits is not None:
            self.writeDdsResourceLimits(child_element, resource_limits)
        topic_data = profile.getTopicData()
        if topic_data is not None:
            self.writeDdsTopicData(child_element, topic_data)
        transport_priority = profile.getTransportPriority()
        if transport_priority is not None:
            self.writeDdsTransportPriority(child_element, transport_priority)

    def writeBinaryManifestMetaDataField(self, element: ET.Element, field: Optional[BinaryManifestMetaDataField]):
        if field is not None:
            child_element = ET.SubElement(element, "BINARY-MANIFEST-META-DATA-FIELD")
            self.writeIdentifiable(child_element, field)
            self.setChildElementOptionalPositiveInteger(child_element, "SIZE", field.getSize())
            self.setChildElementOptionalVerbatimString(child_element, "VALUE", field.getValue())

    def writeDdsCpTopic(self, element: ET.Element, topic: DdsCpTopic):
        child_element = ET.SubElement(element, "DDS-CP-TOPIC")
        self.writeIdentifiable(child_element, topic)
        self.setChildElementOptionalRefType(child_element, "DDS-PARTITION-REF", topic.getDdsPartitionRef())
        self.setChildElementOptionalString(child_element, "TOPIC-NAME", topic.getTopicName())

    def writeDdsCpServiceInstance(self, element: ET.Element, instance: DdsCpServiceInstance):
        if instance is not None:
            self.writeIdentifiable(element, instance)
            self.setChildElementOptionalRefType(element, "DDS-FIELD-REPLY-TOPIC-REF", instance.getDdsFieldReplyTopicRef())
            self.setChildElementOptionalRefType(element, "DDS-FIELD-REQUEST-TOPIC-REF", instance.getDdsFieldRequestTopicRef())
            self.setChildElementOptionalRefType(element, "DDS-METHOD-REPLY-TOPIC-REF", instance.getDdsMethodReplyTopicRef())
            self.setChildElementOptionalRefType(element, "DDS-METHOD-REQUEST-TOPIC-REF", instance.getDdsMethodRequestTopicRef())
            self.setChildElementOptionalRefType(element, "DDS-SERVICE-QOS-PROFILE-REF", instance.getDdsServiceQosProfileRef())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INSTANCE-ID", cast(Integer, instance.getServiceInstanceId()))
            self.setChildElementOptionalString(element, "SERVICE-INTERFACE-ID", instance.getServiceInterfaceId())

    def writeDdsTopicData(self, element: ET.Element, topic_data: DdsTopicData):
        child_element = ET.SubElement(element, "TOPIC-DATA")
        self.writeARObject(child_element, topic_data)
        self.setChildElementOptionalString(child_element, "TOPIC-DATA", topic_data.getTopicData())

    def writeDdsResourceLimits(self, element: ET.Element, resource_limits: DdsResourceLimits):
        child_element = ET.SubElement(element, "RESOURCE-LIMITS")
        self.writeARObject(child_element, resource_limits)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-INSTANCES", resource_limits.getMaxInstances())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-SAMPLES", resource_limits.getMaxSamples())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-SAMPLES-PER-INSTANCE", resource_limits.getMaxSamplesPerInstance())

    def writeDdsLiveliness(self, element: ET.Element, liveliness: DdsLiveliness):
        child_element = ET.SubElement(element, "LIVELINESS")
        self.writeARObject(child_element, liveliness)
        self.setChildElementOptionalFloatValue(child_element, "LIVELINESS-LEASE-DURATION", liveliness.getLivelinessLeaseDuration())
        self.setChildElementOptionalEnumValue(child_element, "LIVENESS-KIND", liveliness.getLivenessKind())

    def writeDdsOwnershipStrength(self, element: ET.Element, ownership_strength: DdsOwnershipStrength):
        child_element = ET.SubElement(element, "OWNERSHIP-STRENGTH")
        self.writeARObject(child_element, ownership_strength)
        self.setChildElementOptionalPositiveInteger(child_element, "OWNERSHIP-STRENGTH", ownership_strength.getOwnershipStrength())

    def writeDdsOwnership(self, element: ET.Element, ownership: DdsOwnership):
        child_element = ET.SubElement(element, "OWNERSHIP")
        self.writeARObject(child_element, ownership)
        self.setChildElementOptionalEnumValue(child_element, "OWNERSHIP-KIND", ownership.getOwnershipKind())

    def writeDdsLatencyBudget(self, element: ET.Element, latency_budget: DdsLatencyBudget):
        child_element = ET.SubElement(element, "LATENCY-BUDGET")
        self.writeARObject(child_element, latency_budget)
        self.setChildElementOptionalFloatValue(child_element, "LATENCY-BUDGET-DURATION", latency_budget.getLatencyBudgetDuration())

    def writeDdsDeadline(self, element: ET.Element, deadline: DdsDeadline):
        child_element = ET.SubElement(element, "DEADLINE")
        self.writeARObject(child_element, deadline)
        self.setChildElementOptionalFloatValue(child_element, "DEADLINE-PERIOD", deadline.getDeadlinePeriod())

    def writeDdsDurability(self, element: ET.Element, durability: DdsDurability):
        child_element = ET.SubElement(element, "DURABILITY")
        self.writeARObject(child_element, durability)
        self.setChildElementOptionalEnumValue(child_element, "DURABILITY-KIND", durability.getDurabilityKind())

    def writeDdsDurabilityService(self, element: ET.Element, durability_service: DdsDurabilityService):
        child_element = ET.SubElement(element, "DURABILITY-SERVICE")
        self.writeARObject(child_element, durability_service)
        self.setChildElementOptionalFloatValue(child_element, "DURABILITY-SERVICE-CLEANUP-DELAY", durability_service.getDurabilityServiceCleanupDelay())
        self.setChildElementOptionalPositiveInteger(child_element, "DURABILITY-SERVICE-HISTORY-DEPTH", durability_service.getDurabilityServiceHistoryDepth())
        self.setChildElementOptionalEnumValue(child_element, "DURABILITY-SERVICE-HISTORY-KIND", durability_service.getDurabilityServiceHistoryKind())
        self.setChildElementOptionalPositiveInteger(child_element, "DURABILITY-SERVICE-MAX-INSTANCES", durability_service.getDurabilityServiceMaxInstances())
        self.setChildElementOptionalPositiveInteger(child_element, "DURABILITY-SERVICE-MAX-SAMPLES", durability_service.getDurabilityServiceMaxSamples())
        self.setChildElementOptionalPositiveInteger(child_element, "DURABILITY-SERVICE-MAX-SAMPLES-PER-INSTANCE", durability_service.getDurabilityServiceMaxSamplesPerInstance())

    def writeDdsReliability(self, element: ET.Element, reliability: DdsReliability):
        child_element = ET.SubElement(element, "RELIABILITY")
        self.writeARObject(child_element, reliability)
        self.setChildElementOptionalEnumValue(child_element, "RELIABILITY-KIND", reliability.getReliabilityKind())
        self.setChildElementOptionalFloatValue(child_element, "RELIABILITY-MAX-BLOCKING-TIME", reliability.getReliabilityMaxBlockingTime())

    def writeDdsTransportPriority(self, element: ET.Element, transport_priority: DdsTransportPriority):
        child_element = ET.SubElement(element, "TRANSPORT-PRIORITY")
        self.writeARObject(child_element, transport_priority)
        self.setChildElementOptionalPositiveInteger(child_element, "TRANSPORT-PRIORITY", transport_priority.getTransportPriority())

    def writeDdsLifespan(self, element: ET.Element, lifespan: DdsLifespan):
        child_element = ET.SubElement(element, "LIFESPAN")
        self.writeARObject(child_element, lifespan)
        self.setChildElementOptionalFloatValue(child_element, "LIFESPAN-DURATION", lifespan.getLifespanDuration())

    def writeDdsDestinationOrder(self, element: ET.Element, destination_order: DdsDestinationOrder):
        child_element = ET.SubElement(element, "DESTINATION-ORDER")
        self.writeARObject(child_element, destination_order)
        self.setChildElementOptionalEnumValue(child_element, "DESTINATION-ORDER-KIND", destination_order.getDestinationOrderKind())

    def writeDdsHistory(self, element: ET.Element, history: DdsHistory):
        child_element = ET.SubElement(element, "HISTORY")
        self.writeARObject(child_element, history)
        self.setChildElementOptionalEnumValue(child_element, "HISTORY-KIND", history.getHistoryKind())
        self.setChildElementOptionalPositiveInteger(child_element, "HISTORY-ORDER-DEPTH", history.getHistoryOrderDepth())

    def writeDdsCpPartition(self, element: ET.Element, partition: DdsCpPartition):
        child_element = ET.SubElement(element, "DDS-CP-PARTITION")
        self.writeIdentifiable(child_element, partition)
        self.setChildElementOptionalString(child_element, "PARTITION-NAME", partition.getPartitionName())

    def writeDdsCpConfig(self, element: ET.Element, config: DdsCpConfig):
        child_element = ET.SubElement(element, "DDS-CP-CONFIG")
        self.writeIdentifiable(child_element, config)
        domains = config.getDdsDomains()
        if len(domains) > 0:
            domains_tag = ET.SubElement(child_element, "DDS-DOMAINS")
            for domain in domains:
                self.writeDdsCpDomain(domains_tag, domain)
        profiles = config.getDdsQosProfiles()
        if len(profiles) > 0:
            profiles_tag = ET.SubElement(child_element, "DDS-QOS-PROFILES")
            for profile in profiles:
                self.writeDdsCpQosProfile(profiles_tag, profile)

    def writeDdsCpDomain(self, element: ET.Element, domain: DdsCpDomain):
        child_element = ET.SubElement(element, "DDS-CP-DOMAIN")
        self.writeIdentifiable(child_element, domain)
        partitions = domain.getDdsPartitions()
        if len(partitions) > 0:
            partitions_tag = ET.SubElement(child_element, "DDS-PARTITIONS")
            for partition in partitions:
                self.writeDdsCpPartition(partitions_tag, partition)
        topics = domain.getDdsTopics()
        if len(topics) > 0:
            topics_tag = ET.SubElement(child_element, "DDS-TOPICS")
            for topic in topics:
                self.writeDdsCpTopic(topics_tag, topic)
        self.setChildElementOptionalPositiveInteger(child_element, "DOMAIN-ID", domain.getDomainId())

    def writeDdsCpConsumedServiceInstance(self, element: ET.Element, instance: DdsCpConsumedServiceInstance):
        child_element = ET.SubElement(element, "DDS-CP-CONSUMED-SERVICE-INSTANCE")
        self.writeDdsCpServiceInstance(child_element, instance)
        operations = instance.getConsumedDdsOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(child_element, "CONSUMED-DDS-OPERATIONS")
            for operation in operations:
                self.writeDdsCpServiceInstanceOperation(operations_tag, operation)
        events = instance.getConsumedDdsServiceEvents()
        if len(events) > 0:
            events_tag = ET.SubElement(child_element, "CONSUMED-DDS-SERVICE-EVENTS")
            for event in events:
                self.writeDdsCpServiceInstanceEvent(events_tag, event)
        local_unicast_address_ref = instance.getLocalUnicastAddressRef()
        if local_unicast_address_ref is not None:
            local_unicast_addresses_tag = ET.SubElement(child_element, "LOCAL-UNICAST-ADDRESSES")
            conditional_tag = ET.SubElement(local_unicast_addresses_tag, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_tag, "APPLICATION-ENDPOINT-REF", local_unicast_address_ref)
        self.setChildElementOptionalLiteral(child_element, "MINOR-VERSION", instance.getMinorVersion())
        static_remote_multicast_address_ref = instance.getStaticRemoteMulticastAddressRef()
        if static_remote_multicast_address_ref is not None:
            multicast_addresses_tag = ET.SubElement(child_element, "STATIC-REMOTE-MULTICAST-ADDRESSES")
            multicast_conditional_tag = ET.SubElement(multicast_addresses_tag, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(multicast_conditional_tag, "APPLICATION-ENDPOINT-REF", static_remote_multicast_address_ref)
        static_remote_unicast_address_ref = instance.getStaticRemoteUnicastAddressRef()
        if static_remote_unicast_address_ref is not None:
            unicast_addresses_tag = ET.SubElement(child_element, "STATIC-REMOTE-UNICAST-ADDRESSES")
            unicast_conditional_tag = ET.SubElement(unicast_addresses_tag, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(unicast_conditional_tag, "APPLICATION-ENDPOINT-REF", static_remote_unicast_address_ref)

    def writeDdsCpProvidedServiceInstance(self, element: ET.Element, instance: DdsCpProvidedServiceInstance):
        child_element = ET.SubElement(element, "DDS-CP-PROVIDED-SERVICE-INSTANCE")
        self.writeARObject(child_element, instance)
        local_unicast_address_ref = instance.getLocalUnicastAddressRef()
        if local_unicast_address_ref is not None:
            local_unicast_addresses_tag = ET.SubElement(child_element, "LOCAL-UNICAST-ADDRESSES")
            conditional_tag = ET.SubElement(local_unicast_addresses_tag, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_tag, "APPLICATION-ENDPOINT-REF", local_unicast_address_ref)
        self.setChildElementOptionalPositiveInteger(child_element, "MINOR-VERSION", cast(Integer, instance.getMinorVersion()))
        operations = instance.getProvidedDdsOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(child_element, "PROVIDED-DDS-OPERATIONS")
            for operation in operations:
                self.writeDdsCpServiceInstanceOperation(operations_tag, operation)
        events = instance.getProvidedDdsServiceInstanceEvents()
        if len(events) > 0:
            events_tag = ET.SubElement(child_element, "PROVIDED-DDS-SERVICE-INSTANCE-EVENTS")
            for event in events:
                self.writeDdsCpServiceInstanceEvent(events_tag, event)
        static_remote_multicast_address_ref = instance.getStaticRemoteMulticastAddressRef()
        if static_remote_multicast_address_ref is not None:
            multicast_addresses_tag = ET.SubElement(child_element, "STATIC-REMOTE-MULTICAST-ADDRESSES")
            multicast_conditional_tag = ET.SubElement(multicast_addresses_tag, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(multicast_conditional_tag, "APPLICATION-ENDPOINT-REF", static_remote_multicast_address_ref)
        unicast_address_refs = instance.getStaticRemoteUnicastAddressRefs()
        if len(unicast_address_refs) > 0:
            unicast_addresses_tag = ET.SubElement(child_element, "STATIC-REMOTE-UNICAST-ADDRESSES")
            for ref in unicast_address_refs:
                conditional_tag = ET.SubElement(unicast_addresses_tag, "APPLICATION-ENDPOINT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "APPLICATION-ENDPOINT-REF", ref)

    def writeDdsCpServiceInstanceEvent(self, element: ET.Element, event: DdsCpServiceInstanceEvent):
        child_element = ET.SubElement(element, "DDS-CP-SERVICE-INSTANCE-EVENT")
        self.writeARObject(child_element, event)
        self.setChildElementOptionalRefType(child_element, "DDS-EVENT-QOS-PROFILE-REF", event.getDdsEventQosProfileRef())
        self.setChildElementOptionalRefType(child_element, "DDS-EVENT-REF", event.getDdsEventRef())
        self.setChildElementOptionalRefType(child_element, "DDS-EVENT-TOPIC-REF", event.getDdsEventTopicRef())
        self.writeVariationPointCapable(child_element, event)

    def writeDdsCpServiceInstanceOperation(self, element: ET.Element, operation: DdsCpServiceInstanceOperation):
        child_element = ET.SubElement(element, "DDS-CP-SERVICE-INSTANCE-OPERATION")
        self.writeARObject(child_element, operation)
        self.setChildElementOptionalRefType(child_element, "DDS-OPERATION-REQUEST-TRIGGERING-REF", operation.getDdsOperationRequestTriggeringRef())
        self.setChildElementOptionalRefType(child_element, "DDS-OPERATION-RESPONSE-TRIGGERING-REF", operation.getDdsOperationResponseTriggeringRef())
        self.writeVariationPointCapable(child_element, operation)

    def writeDiagnosticParameter(self, element: ET.Element, parameter: DiagnosticParameter):
        child_element = ET.SubElement(element, "DIAGNOSTIC-PARAMETER")
        self.writeDiagnosticAbstractParameter(child_element, parameter)
        ident = parameter.getIdent()
        if ident is not None:
            self.writeDiagnosticParameterIdent(child_element, ident)
        supportInfo_value = parameter.getSupportInfo()
        if supportInfo_value is not None:
            self.writeDiagnosticParameterSupportInfo(child_element, supportInfo_value)
        self.writeVariationPointCapable(child_element, parameter)

    def writeDiagnosticParameterElement(self, element: ET.Element, parameter_element: DiagnosticParameterElement):
        self.logger.debug("Write DiagnosticParameterElement %s" % parameter_element.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-PARAMETER-ELEMENT")
        self.writeIdentifiable(child_element, parameter_element)
        self.writeDiagnosticAbstractParameter(child_element, parameter_element)
        self.setChildElementOptionalPositiveInteger(child_element, "ARRAY-SIZE", cast(Integer, parameter_element.getArraySize()))
        sub_elements = parameter_element.getSubElements()
        if len(sub_elements) > 0:
            sub_elements_tag = ET.SubElement(child_element, "SUB-ELEMENTS")
            for sub_element in sub_elements:
                self.writeDiagnosticParameterElement(sub_elements_tag, sub_element)

    def writeDiagnosticParameterIdent(self, element: ET.Element, ident: DiagnosticParameterIdent):
        self.logger.debug("Write DiagnosticParameterIdent %s" % ident.getShortName())
        ident_element = ET.SubElement(element, "IDENT")
        self.writeIdentifiable(ident_element, ident)
        sub_elements = ident.getSubElements()
        if len(sub_elements) > 0:
            sub_elements_tag = ET.SubElement(ident_element, "SUB-ELEMENTS")
            for sub_element in sub_elements:
                self.writeDiagnosticParameterElement(sub_elements_tag, sub_element)

    def writeDiagnosticDynamicDataIdentifier(self, element: ET.Element, did: DiagnosticDynamicDataIdentifier):
        self.logger.debug("Write DiagnosticDynamicDataIdentifier %s" % did.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DYNAMIC-DATA-IDENTIFIER")
        self.writeDiagnosticAbstractDataIdentifier(child_element, did)

    def writeDiagnosticDynamicallyDefineDataIdentifier(self, element: ET.Element, dddi: DiagnosticDynamicallyDefineDataIdentifier):
        self.logger.debug("Write DiagnosticDynamicallyDefineDataIdentifier %s" % dddi.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DYNAMICALLY-DEFINE-DATA-IDENTIFIER")
        self.writeIdentifiable(child_element, dddi)
        self.setChildElementOptionalRefType(child_element, "DATA-IDENTIFIER-REF", dddi.getDataIdentifier())
        self.setChildElementOptionalRefType(child_element, "DYNAMICALLY-DEFINE-DATA-IDENTIFIER-CLASS-REF", dddi.getDynamicallyDefineDataIdentifierClass())
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-SOURCE-ELEMENT", cast(Integer, dddi.getMaxSourceElement()))

    def writeDiagnosticDynamicallyDefineDataIdentifierClass(self, element: ET.Element, dddi_class: DiagnosticDynamicallyDefineDataIdentifierClass):
        self.logger.debug("Write DiagnosticDynamicallyDefineDataIdentifierClass %s" % dddi_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DYNAMICALLY-DEFINE-DATA-IDENTIFIER-CLASS")
        self.writeIdentifiable(child_element, dddi_class)
        self.setChildElementOptionalBooleanValue(child_element, "CHECK-PER-SOURCE-ID", dddi_class.getCheckPerSourceId())
        self.setChildElementOptionalEnumValue(child_element, "CONFIGURATION-HANDLING", dddi_class.getConfigurationHandling())
        subfunctions = dddi_class.getSubfunctions()
        if len(subfunctions) > 0:
            subfunctions_tag = ET.SubElement(child_element, "SUBFUNCTIONS")
            for subfunction in subfunctions:
                subfunction_element = ET.SubElement(subfunctions_tag, "SUBFUNCTION")
                subfunction_element.text = subfunction.getValue()

    def writeDiagnosticEcuInstanceProps(self, element: ET.Element, props: DiagnosticEcuInstanceProps):
        self.logger.debug("Write DiagnosticEcuInstanceProps %s" % props.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ECU-INSTANCE-PROPS")
        self.writeIdentifiable(child_element, props)
        ecu_instance_refs = props.getEcuInstanceRefs()
        if len(ecu_instance_refs) > 0:
            refs_element = ET.SubElement(child_element, "ECU-INSTANCE-REFS")
            for ecu_instance_ref in ecu_instance_refs:
                self.setChildElementOptionalRefType(refs_element, "ECU-INSTANCE-REF", ecu_instance_ref)
        self.setChildElementOptionalEnumValue(child_element, "OBD-SUPPORT", props.getObdSupport())

    def writeDiagnosticEcuReset(self, element: ET.Element, ecu_reset: DiagnosticEcuReset):
        self.logger.debug("Write DiagnosticEcuReset %s" % ecu_reset.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ECU-RESET")
        self.writeIdentifiable(child_element, ecu_reset)
        self.setChildElementOptionalPositiveInteger(child_element, "CUSTOM-SUB-FUNCTION-NUMBER", cast(Integer, ecu_reset.getCustomSubFunctionNumber()))
        self.setChildElementOptionalRefType(child_element, "ECU-RESET-CLASS-REF", ecu_reset.getEcuResetClass())

    def writeDiagnosticClearDiagnosticInformation(self, element: ET.Element, clear_diagnostic_information: DiagnosticClearDiagnosticInformation):
        self.logger.debug("Write DiagnosticClearDiagnosticInformation %s" % clear_diagnostic_information.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CLEAR-DIAGNOSTIC-INFORMATION")
        self.writeIdentifiable(child_element, clear_diagnostic_information)
        self.setChildElementOptionalRefType(child_element, "CLEAR-DIAGNOSTIC-INFORMATION-CLASS-REF", clear_diagnostic_information.getClearDiagnosticInformationClass())

    def writeDiagnosticMemoryAddressableRangeAccess(self, element: ET.Element, range_access: DiagnosticMemoryAddressableRangeAccess):
        memory_ranges = range_access.getMemoryRanges()
        if len(memory_ranges) > 0:
            child_element = ET.SubElement(element, "MEMORY-RANGE-REFS")
            for memory_range in memory_ranges:
                self.setChildElementOptionalRefType(child_element, "MEMORY-RANGE-REF", memory_range)

    def writeDiagnosticMemoryDestination(self, element: ET.Element, destination: DiagnosticMemoryDestination):
        self.setChildElementOptionalBooleanValue(element, "AGING-REQUIRES-TESTED-CYCLE", destination.getAgingRequiresTestedCycle())
        self.setChildElementOptionalEnumValue(element, "CLEAR-DTC-LIMITATION", destination.getClearDtcLimitation())
        self.setChildElementOptionalPositiveInteger(element, "DTC-STATUS-AVAILABILITY-MASK", destination.getDtcStatusAvailabilityMask())
        self.setChildElementOptionalEnumValue(element, "EVENT-DISPLACEMENT-STRATEGY", destination.getEventDisplacementStrategy())
        self.setChildElementOptionalPositiveInteger(element, "MAX-NUMBER-OF-EVENT-ENTRIES", destination.getMaxNumberOfEventEntries())
        self.setChildElementOptionalEnumValue(element, "MEMORY-ENTRY-STORAGE-TRIGGER", destination.getMemoryEntryStorageTrigger())
        self.setChildElementOptionalEnumValue(element, "STATUS-BIT-HANDLING-TEST-FAILED-SINCE-LAST-CLEAR", destination.getStatusBitHandlingTestFailedSinceLastClear())
        self.setChildElementOptionalBooleanValue(element, "STATUS-BIT-STORAGE-TEST-FAILED", destination.getStatusBitStorageTestFailed())
        self.setChildElementOptionalEnumValue(element, "TYPE-OF-FREEZE-FRAME-RECORD-NUMERATION", destination.getTypeOfFreezeFrameRecordNumeration())

    def writeDiagnosticMemoryDestinationPrimary(self, element: ET.Element, primary: DiagnosticMemoryDestinationPrimary):
        self.logger.debug("Write DiagnosticMemoryDestinationPrimary %s" % primary.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-MEMORY-DESTINATION-PRIMARY")
        self.writeIdentifiable(child_element, primary)
        self.writeDiagnosticMemoryDestination(child_element, primary)
        self.setChildElementOptionalEnumValue(child_element, "TYPE-OF-DTC-SUPPORTED", primary.getTypeOfDtcSupported())

    def writeDiagnosticMeasurementIdentifier(self, element: ET.Element, identifier: DiagnosticMeasurementIdentifier):
        self.logger.debug("Write DiagnosticMeasurementIdentifier %s" % identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-MEASUREMENT-IDENTIFIER")
        self.writeIdentifiable(child_element, identifier)
        self.setChildElementOptionalPositiveInteger(child_element, "OBD-MID", identifier.getObdMid())

    def writeDiagnosticMemoryIdentifier(self, element: ET.Element, identifier: DiagnosticMemoryIdentifier):
        self.logger.debug("Write DiagnosticMemoryIdentifier %s" % identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-MEMORY-IDENTIFIER")
        self.writeIdentifiable(child_element, identifier)
        self.setChildElementOptionalRefType(child_element, "ACCESS-PERMISSION-REF", identifier.getAccessPermissionRef())
        self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, identifier.getId()))
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-HIGH-ADDRESS", cast(Integer, identifier.getMemoryHighAddress()))
        self.setChildElementOptionalString(child_element, "MEMORY-HIGH-ADDRESS-LABEL", identifier.getMemoryHighAddressLabel())
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-LOW-ADDRESS", cast(Integer, identifier.getMemoryLowAddress()))
        self.setChildElementOptionalString(child_element, "MEMORY-LOW-ADDRESS-LABEL", identifier.getMemoryLowAddressLabel())

    def writeDiagnosticClearDiagnosticInformationClass(self, element: ET.Element, clear_diagnostic_information_class: DiagnosticClearDiagnosticInformationClass):
        self.logger.debug("Write DiagnosticClearDiagnosticInformationClass %s" % clear_diagnostic_information_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CLEAR-DIAGNOSTIC-INFORMATION-CLASS")
        self.writeIdentifiable(child_element, clear_diagnostic_information_class)

    def writeDiagnosticClearResetEmissionRelatedInfoClass(self, element: ET.Element, clear_reset_emission_related_info_class: DiagnosticClearResetEmissionRelatedInfoClass):
        self.logger.debug("Write DiagnosticClearResetEmissionRelatedInfoClass %s" % clear_reset_emission_related_info_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CLEAR-RESET-EMISSION-RELATED-INFO-CLASS")
        self.writeIdentifiable(child_element, clear_reset_emission_related_info_class)

    def writeDiagnosticConnectedIndicator(self, element: ET.Element, connected_indicator: DiagnosticConnectedIndicator):
        self.logger.debug("Write DiagnosticConnectedIndicator")
        connected_indicator_element = ET.SubElement(element, "DIAGNOSTIC-CONNECTED-INDICATOR")
        self.writeIdentifiable(connected_indicator_element, connected_indicator)
        self.setChildElementOptionalEnumValue(connected_indicator_element, "BEHAVIOR", connected_indicator.getBehavior())
        self.setChildElementOptionalPositiveInteger(connected_indicator_element, "HEALING-CYCLE-COUNTER-THRESHOLD", connected_indicator.getHealingCycleCounterThreshold())
        self.setChildElementOptionalRefType(connected_indicator_element, "HEALING-CYCLE-REF", connected_indicator.getHealingCycleRef())
        self.setChildElementOptionalPositiveInteger(connected_indicator_element, "INDICATOR-FAILURE-CYCLE-COUNTER-THRESHOLD", connected_indicator.getIndicatorFailureCycleCounterThreshold())
        self.setChildElementOptionalRefType(connected_indicator_element, "INDICATOR-REF", connected_indicator.getIndicatorRef())

    def writeDiagnosticComControl(self, element: ET.Element, com_control: DiagnosticComControl):
        self.logger.debug("Write DiagnosticComControl %s" % com_control.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL")
        self.writeIdentifiable(child_element, com_control)
        self.setChildElementOptionalRefType(child_element, "COM-CONTROL-CLASS-REF", com_control.getComControlClass())
        self.setChildElementOptionalPositiveInteger(child_element, "CUSTOM-SUB-FUNCTION-NUMBER", cast(Integer, com_control.getCustomSubFunctionNumber()))

    def writeDiagnosticComControlClass(self, element: ET.Element, com_control_class: DiagnosticComControlClass):
        self.logger.debug("Write DiagnosticComControlClass %s" % com_control_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-CLASS")
        self.writeIdentifiable(child_element, com_control_class)
        all_channels = com_control_class.getAllChannels()
        if len(all_channels) > 0:
            channels_tag = ET.SubElement(child_element, "ALL-CHANNELS-REFS")
            for ref in all_channels:
                self.setChildElementOptionalRefType(channels_tag, "ALL-CHANNELS-REF", ref)
        all_physical_channels = com_control_class.getAllPhysicalChannels()
        if len(all_physical_channels) > 0:
            channels_tag = ET.SubElement(child_element, "ALL-PHYSICAL-CHANNELS")
            for ref in all_physical_channels:
                self.setChildElementOptionalRefType(channels_tag, "ALL-PHYSICAL-CHANNELS-REF", ref)
        specific_channels = com_control_class.getSpecificChannels()
        if len(specific_channels) > 0:
            channels_tag = ET.SubElement(child_element, "SPECIFIC-CHANNELS")
            for channel in specific_channels:
                self.writeDiagnosticComControlSpecificChannel(channels_tag, channel)
        sub_node_channels = com_control_class.getSubNodeChannels()
        if len(sub_node_channels) > 0:
            channels_tag = ET.SubElement(child_element, "SUB-NODE-CHANNELS")
            for sub_node_channel in sub_node_channels:
                self.writeDiagnosticComControlSubNodeChannel(channels_tag, sub_node_channel)

    def writeDiagnosticControlDTCSetting(self, element: ET.Element, control_dtc_setting: DiagnosticControlDTCSetting):
        self.logger.debug("Write DiagnosticControlDTCSetting %s" % control_dtc_setting.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CONTROL-DTC-SETTING")
        self.writeIdentifiable(child_element, control_dtc_setting)
        self.setChildElementOptionalRefType(child_element, "DTC-SETTING-CLASS-REF", control_dtc_setting.getDtcSettingClass())

    def writeDiagnosticControlDTCSettingClass(self, element: ET.Element, control_dtc_setting_class: DiagnosticControlDTCSettingClass):
        self.logger.debug("Write DiagnosticControlDTCSettingClass %s" % control_dtc_setting_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CONTROL-DTC-SETTING-CLASS")
        self.writeIdentifiable(child_element, control_dtc_setting_class)
        self.setChildElementOptionalBooleanValue(child_element, "CONTROL-OPTION-RECORD-PRESENT", control_dtc_setting_class.getControlOptionRecordPresent())

    def writeDiagnosticComControlSpecificChannel(self, element: ET.Element, channel: DiagnosticComControlSpecificChannel):
        self.logger.debug("Write DiagnosticComControlSpecificChannel")
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-SPECIFIC-CHANNEL")
        self.setChildElementOptionalRefType(child_element, "SPECIFIC-CHANNEL-REF", channel.getSpecificChannel())
        self.setChildElementOptionalRefType(child_element, "SPECIFIC-PHYSICAL-CHANNEL-REF", channel.getSpecificPhysicalChannel())
        self.setChildElementOptionalPositiveInteger(child_element, "SUBNET-NUMBER", cast(Integer, channel.getSubnetNumber()))

    def writeDiagnosticComControlSubNodeChannel(self, element: ET.Element, channel: DiagnosticComControlSubNodeChannel):
        self.logger.debug("Write DiagnosticComControlSubNodeChannel")
        child_element = ET.SubElement(element, "DIAGNOSTIC-COM-CONTROL-SUB-NODE-CHANNEL")
        self.setChildElementOptionalRefType(child_element, "SUB-NODE-CHANNEL-REF", channel.getSubNodeChannel())
        self.setChildElementOptionalPositiveInteger(child_element, "SUB-NODE-NUMBER", cast(Integer, channel.getSubNodeNumber()))
        self.setChildElementOptionalRefType(child_element, "SUB-NODE-PHYSICAL-CHANNEL-REF", channel.getSubNodePhysicalChannel())

    def writeDiagnosticEcuResetClass(self, element: ET.Element, ecu_reset_class: DiagnosticEcuResetClass):
        self.logger.debug("Write DiagnosticEcuResetClass %s" % ecu_reset_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ECU-RESET-CLASS")
        self.writeIdentifiable(child_element, ecu_reset_class)
        self.setChildElementOptionalEnumValue(child_element, "RESPOND-TO-RESET", ecu_reset_class.getRespondToReset())

    def writeDiagnosticReadDataByIdentifierClass(self, element: ET.Element, read_data_by_identifier_class: DiagnosticReadDataByIdentifierClass):
        self.logger.debug("Write DiagnosticReadDataByIdentifierClass %s" % read_data_by_identifier_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-DATA-BY-IDENTIFIER-CLASS")
        self.writeIdentifiable(child_element, read_data_by_identifier_class)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-DID-TO-READ", cast(Integer, read_data_by_identifier_class.getMaxDidToRead()))

    def writeDiagnosticPeriodicRate(self, element: ET.Element, rate: DiagnosticPeriodicRate):
        self.logger.debug("Write DiagnosticPeriodicRate")
        child_element = ET.SubElement(element, "DIAGNOSTIC-PERIODIC-RATE")
        self.writeARObject(child_element, rate)
        self.setChildElementOptionalTimeValue(child_element, "PERIOD", rate.getPeriod())
        self.setChildElementOptionalEnumValue(child_element, "PERIODIC-RATE-CATEGORY", rate.getPeriodicRateCategory())

    def writeDiagnosticReadDataByPeriodicID(self, element: ET.Element, read_data_by_periodic_id: DiagnosticReadDataByPeriodicID):
        self.logger.debug("Write DiagnosticReadDataByPeriodicID %s" % read_data_by_periodic_id.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-DATA-BY-PERIODIC-ID")
        self.writeIdentifiable(child_element, read_data_by_periodic_id)
        self.setChildElementOptionalRefType(child_element, "READ-DATA-CLASS-REF", read_data_by_periodic_id.getReadDataClass())

    def writeDiagnosticReadDataByPeriodicIDClass(self, element: ET.Element, read_data_by_periodic_id_class: DiagnosticReadDataByPeriodicIDClass):
        self.logger.debug("Write DiagnosticReadDataByPeriodicIDClass %s" % read_data_by_periodic_id_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-DATA-BY-PERIODIC-ID-CLASS")
        self.writeIdentifiable(child_element, read_data_by_periodic_id_class)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-PERIODIC-DID-TO-READ", cast(Integer, read_data_by_periodic_id_class.getMaxPeriodicDidToRead()))
        periodic_rates = read_data_by_periodic_id_class.getPeriodicRates()
        if len(periodic_rates) > 0:
            periodic_rates_tag = ET.SubElement(child_element, "PERIODIC-RATES")
            for periodic_rate in periodic_rates:
                self.writeDiagnosticPeriodicRate(periodic_rates_tag, periodic_rate)
        self.setChildElementOptionalPositiveInteger(child_element, "SCHEDULER-MAX-NUMBER", cast(Integer, read_data_by_periodic_id_class.getSchedulerMaxNumber()))

    def writeDiagnosticWriteDataByIdentifierClass(self, element: ET.Element, write_data_by_identifier_class: DiagnosticWriteDataByIdentifierClass):
        self.logger.debug("Write DiagnosticWriteDataByIdentifierClass %s" % write_data_by_identifier_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-WRITE-DATA-BY-IDENTIFIER-CLASS")
        self.writeIdentifiable(child_element, write_data_by_identifier_class)

    def writeDiagnosticReadScalingDataByIdentifierClass(self, element: ET.Element, read_scaling_data_by_identifier_class: DiagnosticReadScalingDataByIdentifierClass):
        self.logger.debug("Write DiagnosticReadScalingDataByIdentifierClass %s" % read_scaling_data_by_identifier_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-SCALING-DATA-BY-IDENTIFIER-CLASS")
        self.writeIdentifiable(child_element, read_scaling_data_by_identifier_class)

    def writeDiagnosticReadDTCInformation(self, element: ET.Element, read_dtc_information: DiagnosticReadDTCInformation):
        self.logger.debug("Write DiagnosticReadDTCInformation %s" % read_dtc_information.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-DTC-INFORMATION")
        self.writeIdentifiable(child_element, read_dtc_information)
        self.setChildElementOptionalRefType(child_element, "READ-DTC-INFORMATION-CLASS-REF", read_dtc_information.getReadDTCInformationClass())

    def writeDiagnosticReadDTCInformationClass(self, element: ET.Element, read_dtc_information_class: DiagnosticReadDTCInformationClass):
        self.logger.debug("Write DiagnosticReadDTCInformationClass %s" % read_dtc_information_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-DTC-INFORMATION-CLASS")
        self.writeIdentifiable(child_element, read_dtc_information_class)

    def writeDiagnosticResponseOnEvent(self, element: ET.Element, response_on_event: DiagnosticResponseOnEvent):
        self.logger.debug("Write DiagnosticResponseOnEvent %s" % response_on_event.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-RESPONSE-ON-EVENT")
        self.writeIdentifiable(child_element, response_on_event)
        event_windows = response_on_event.getEventWindows()
        if len(event_windows) > 0:
            event_windows_tag = ET.SubElement(child_element, "EVENT-WINDOWS")
            for event_window in event_windows:
                self.writeDiagnosticEventWindow(event_windows_tag, event_window)
        self.setChildElementOptionalEnumValue(child_element, "RESPONSE-ON-EVENT-ACTION", response_on_event.getResponseOnEventAction())
        self.setChildElementOptionalRefType(child_element, "RESPONSE-ON-EVENT-CLASS-REF", response_on_event.getResponseOnEventClass())

    def writeDiagnosticResponseOnEventClass(self, element: ET.Element, response_on_event_class: DiagnosticResponseOnEventClass):
        self.logger.debug("Write DiagnosticResponseOnEventClass %s" % response_on_event_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-RESPONSE-ON-EVENT-CLASS")
        self.writeIdentifiable(child_element, response_on_event_class)
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUM-CHANGE-OF-DATA-IDENTFIER-EVENTS", cast(Integer, response_on_event_class.getMaxNumChangeOfDataIdentfierEvents()))
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUM-COMPARISION-OF-VALUE-EVENTS", cast(Integer, response_on_event_class.getMaxNumComparisionOfValueEvents()))
        self.setChildElementOptionalPositiveInteger(
            child_element, "MAX-NUMBER-OF-STORED-DTC-STATUS-CHANGED-EVENTS", cast(Integer, response_on_event_class.getMaxNumberOfStoredDTCStatusChangedEvents())
        )
        self.setChildElementOptionalPositiveInteger(child_element, "MAX-SUPPORTED-DID-LENGTH", cast(Integer, response_on_event_class.getMaxSupportedDIDLength()))
        self.setChildElementOptionalTimeValue(child_element, "RESPONSE-ON-EVENT-SCHEDULER-RATE", response_on_event_class.getResponseOnEventSchedulerRate())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-EVENT-ENABLED", response_on_event_class.getStoreEventEnabled())

    def writeDiagnosticControlEnableMaskBit(self, element: ET.Element, mask_bit: DiagnosticControlEnableMaskBit):
        self.logger.debug("Write DiagnosticControlEnableMaskBit")
        child_element = ET.SubElement(element, "DIAGNOSTIC-CONTROL-ENABLE-MASK-BIT")
        self.writeARObject(child_element, mask_bit)
        self.setChildElementOptionalPositiveInteger(child_element, "BIT-NUMBER", cast(Integer, mask_bit.getBitNumber()))
        controlled_data_elements = mask_bit.getControlledDataElements()
        if len(controlled_data_elements) > 0:
            refs_tag = ET.SubElement(child_element, "CONTROLLED-DATA-ELEMENT-REFS")
            for ref in controlled_data_elements:
                self.setChildElementOptionalRefType(refs_tag, "CONTROLLED-DATA-ELEMENT-REF", ref)

    def writeDiagnosticIOControl(self, element: ET.Element, io_control: DiagnosticIOControl):
        self.logger.debug("Write DiagnosticIOControl %s" % io_control.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL")
        self.writeIdentifiable(child_element, io_control)
        mask_bits = io_control.getControlEnableMaskBits()
        if len(mask_bits) > 0:
            mask_bits_tag = ET.SubElement(child_element, "CONTROL-ENABLE-MASK-BITS")
            for mask_bit in mask_bits:
                self.writeDiagnosticControlEnableMaskBit(mask_bits_tag, mask_bit)
        self.setChildElementOptionalRefType(child_element, "DATA-IDENTIFIER-REF", io_control.getDataIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE", io_control.getFreezeCurrentState())
        self.setChildElementOptionalRefType(child_element, "IO-CONTROL-CLASS-REF", io_control.getIoControlClass())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT", io_control.getResetToDefault())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT", io_control.getShortTermAdjustment())

    def writeDiagnosticIoControlClass(self, element: ET.Element, io_control_class: DiagnosticIoControlClass):
        self.logger.debug("Write DiagnosticIoControlClass %s" % io_control_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL-CLASS")
        self.writeIdentifiable(child_element, io_control_class)

    def writeDiagnosticServiceInstance(self, element: ET.Element, instance: DiagnosticServiceInstance):
        self.setChildElementOptionalRefType(element, "ACCESS-PERMISSION-REF", instance.getAccessPermissionRef())
        self.setChildElementOptionalRefType(element, "SERVICE-CLASS-REF", instance.getServiceClassRef())

    def writeDiagnosticCustomServiceClass(self, element: ET.Element, service_class: DiagnosticCustomServiceClass):
        self.logger.debug("Write DiagnosticCustomServiceClass %s" % service_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CUSTOM-SERVICE-CLASS")
        self.writeIdentifiable(child_element, service_class)
        self.setChildElementOptionalPositiveInteger(child_element, "CUSTOM-SERVICE-ID", cast(Integer, service_class.getCustomServiceId()))

    def writeDiagnosticCustomServiceInstance(self, element: ET.Element, instance: DiagnosticCustomServiceInstance):
        self.logger.debug("Write DiagnosticCustomServiceInstance %s" % instance.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CUSTOM-SERVICE-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.writeDiagnosticServiceInstance(child_element, instance)
        self.setChildElementOptionalRefType(child_element, "CUSTOM-SERVICE-CLASS-REF", instance.getCustomServiceClassRef())

    def writeDiagnosticAuthRoleProxy(self, element: ET.Element, proxy: Optional[DiagnosticAuthRoleProxy]):
        if proxy is not None:
            self.writeARObject(element, proxy)
            refs = proxy.getAuthenticationRoleRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(element, "AUTHENTICATION-ROLE-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "AUTHENTICATION-ROLE-REF", ref)

    def writeDiagnosticSession(self, element: ET.Element, session: DiagnosticSession):
        self.logger.debug("Write DiagnosticSession %s" % session.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SESSION")
        self.writeIdentifiable(child_element, session)
        self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, session.getId()))
        self.setChildElementOptionalLiteral(child_element, "JUMP-TO-BOOT-LOADER", session.getJumpToBootLoader())
        self.setChildElementOptionalTimeValue(child_element, "P-2-SERVER-MAX", session.getP2ServerMax())
        self.setChildElementOptionalTimeValue(child_element, "P-2-STAR-SERVER-MAX", session.getP2StarServerMax())

    def writeDiagnosticSessionControl(self, element: ET.Element, session_control: DiagnosticSessionControl):
        self.logger.debug("Write DiagnosticSessionControl %s" % session_control.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SESSION-CONTROL")
        self.writeIdentifiable(child_element, session_control)
        self.writeDiagnosticServiceInstance(child_element, session_control)
        self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-SESSION-REF", session_control.getDiagnosticSessionRef())
        self.setChildElementOptionalRefType(child_element, "SESSION-CONTROL-CLASS-REF", session_control.getSessionControlClassRef())

    def writeDiagnosticSessionControlClass(self, element: ET.Element, service_class: DiagnosticSessionControlClass):
        self.logger.debug("Write DiagnosticSessionControlClass %s" % service_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SESSION-CONTROL-CLASS")
        self.writeIdentifiable(child_element, service_class)
        self.setChildElementOptionalTimeValue(child_element, "S-3-SERVER-TIMEOUT", service_class.getS3ServerTimeout())

    def writeDiagnosticSecurityAccessClass(self, element: ET.Element, service_class: DiagnosticSecurityAccessClass):
        self.logger.debug("Write DiagnosticSecurityAccessClass %s" % service_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SECURITY-ACCESS-CLASS")
        self.writeIdentifiable(child_element, service_class)

    def writeDiagnosticSecurityAccess(self, element: ET.Element, security_access: DiagnosticSecurityAccess):
        self.logger.debug("Write DiagnosticSecurityAccess %s" % security_access.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SECURITY-ACCESS")
        self.writeIdentifiable(child_element, security_access)
        self.setChildElementOptionalPositiveInteger(child_element, "REQUEST-SEED-ID", cast(Integer, security_access.getRequestSeedId()))
        self.setChildElementOptionalRefType(child_element, "SECURITY-ACCESS-CLASS-REF", security_access.getSecurityAccessClass())
        self.setChildElementOptionalTimeValue(child_element, "SECURITY-DELAY-TIME-ON-BOOT", security_access.getSecurityDelayTimeOnBoot())
        self.setChildElementOptionalRefType(child_element, "SECURITY-LEVEL-REF", security_access.getSecurityLevel())

    def writeDiagnosticSecurityLevel(self, element: ET.Element, security_level: DiagnosticSecurityLevel):
        self.logger.debug("Write DiagnosticSecurityLevel %s" % security_level.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SECURITY-LEVEL")
        self.writeIdentifiable(child_element, security_level)
        self.setChildElementOptionalPositiveInteger(child_element, "ACCESS-DATA-RECORD-SIZE", cast(Integer, security_level.getAccessDataRecordSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "KEY-SIZE", cast(Integer, security_level.getKeySize()))
        self.setChildElementOptionalPositiveInteger(child_element, "NUM-FAILED-SECURITY-ACCESS", cast(Integer, security_level.getNumFailedSecurityAccess()))
        self.setChildElementOptionalTimeValue(child_element, "SECURITY-DELAY-TIME", security_level.getSecurityDelayTime())
        self.setChildElementOptionalPositiveInteger(child_element, "SEED-SIZE", cast(Integer, security_level.getSeedSize()))

    def writeDiagnosticEnvCompareCondition(self, element: ET.Element, condition: DiagnosticEnvCompareCondition):
        self.writeARObject(element, condition)
        self.setChildElementOptionalEnumValue(element, "COMPARE-TYPE", condition.getCompareType())

    def writeDiagnosticEnvDataCondition(self, element: ET.Element, condition: DiagnosticEnvDataCondition):
        self.logger.debug("Write DiagnosticEnvDataCondition")
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENV-DATA-CONDITION")
        self.writeDiagnosticEnvCompareCondition(child_element, condition)
        self.setChildValueSpecification(child_element, "COMPARE-VALUE", condition.getCompareValue())
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", condition.getDataElementRef())

    def writeDiagnosticEnvDataElementCondition(self, element: ET.Element, condition: DiagnosticEnvDataElementCondition):
        self.logger.debug("Write DiagnosticEnvDataElementCondition")
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENV-DATA-ELEMENT-CONDITION")
        self.writeDiagnosticEnvCompareCondition(child_element, condition)
        self.setChildValueSpecification(child_element, "COMPARE-VALUE", condition.getCompareValue())
        data_prototype_iref_value = condition.getDataPrototypeIRef()
        if data_prototype_iref_value is not None:
            self.writeDataPrototypeInSystemInstanceRef(child_element, "DATA-PROTOTYPE-IREF", data_prototype_iref_value)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", condition.getSwDataDefProps())

    def writeDiagnosticEnvModeCondition(self, element: ET.Element, condition: DiagnosticEnvModeCondition):
        self.logger.debug("Write DiagnosticEnvModeCondition")
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENV-MODE-CONDITION")
        self.writeDiagnosticEnvCompareCondition(child_element, condition)
        self.setChildElementOptionalRefType(child_element, "MODE-ELEMENT-REF", condition.getModeElementRef())

    def writeDiagnosticEnvConditionFormula(self, element: ET.Element, formula: Optional[DiagnosticEnvConditionFormula]):
        if formula is not None:
            self.writeARObject(element, formula)
            self.setChildElementOptionalPositiveInteger(element, "NRC-VALUE", formula.getNrcValue())
            self.setChildElementOptionalLiteral(element, "OP", formula.getOp())
            parts = formula.getParts()
            if len(parts) > 0:
                parts_tag = ET.SubElement(element, "PARTS")
                for part in parts:
                    if isinstance(part, DiagnosticEnvConditionFormula):
                        child_element = ET.SubElement(parts_tag, "DIAGNOSTIC-ENV-CONDITION-FORMULA")
                        self.writeDiagnosticEnvConditionFormula(child_element, part)
                    elif isinstance(part, DiagnosticEnvDataCondition):
                        self.writeDiagnosticEnvDataCondition(parts_tag, part)
                    elif isinstance(part, DiagnosticEnvDataElementCondition):
                        self.writeDiagnosticEnvDataElementCondition(parts_tag, part)
                    elif isinstance(part, DiagnosticEnvModeCondition):
                        self.writeDiagnosticEnvModeCondition(parts_tag, part)
                    else:
                        self.notImplemented("Unsupported DiagnosticEnvConditionFormulaPart <%s>" % type(part).__name__)

    def writeDiagnosticEnvironmentalCondition(self, element: ET.Element, condition: DiagnosticEnvironmentalCondition):
        self.logger.debug("Write DiagnosticEnvironmentalCondition %s" % condition.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENVIRONMENTAL-CONDITION")
        self.writeIdentifiable(child_element, condition)
        formula_value = condition.getFormula()
        if formula_value is not None:
            formula_element = ET.SubElement(child_element, "FORMULA")
            self.writeDiagnosticEnvConditionFormula(formula_element, formula_value)
        if len(condition.getModeElements()) > 0:
            mode_elements_tag = ET.SubElement(child_element, "MODE-ELEMENTS")
            for mode_element in condition.getModeElements():
                if isinstance(mode_element, DiagnosticEnvSwcModeElement):
                    self.writeDiagnosticEnvSwcModeElement(mode_elements_tag, mode_element)
                elif isinstance(mode_element, DiagnosticEnvBswModeElement):
                    self.writeDiagnosticEnvBswModeElement(mode_elements_tag, mode_element)
                else:
                    self.notImplemented("Unsupported DiagnosticEnvironmentalCondition modeElement <%s>" % type(mode_element).__name__)

    def writeDiagnosticEnvSwcModeElement(self, element: ET.Element, mode_element: DiagnosticEnvSwcModeElement):
        self.logger.debug("Write DiagnosticEnvSwcModeElement")
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENV-SWC-MODE-ELEMENT")
        self.writeReferrable(child_element, mode_element)
        modeIRef_value = mode_element.getModeIRef()
        if modeIRef_value is not None:
            self.setPModeInSystemInstanceRef(child_element, "MODE-IREF", cast(PModeInSystemInstanceRef, modeIRef_value))

    def writeDiagnosticEnvBswModeElement(self, element: ET.Element, mode_element: DiagnosticEnvBswModeElement):
        self.logger.debug("Write DiagnosticEnvBswModeElement")
        child_element = ET.SubElement(element, "DIAGNOSTIC-ENV-BSW-MODE-ELEMENT")
        self.writeReferrable(child_element, mode_element)
        modeIRef_value = mode_element.getModeIRef()
        if modeIRef_value is not None:
            self.setModeInBswModuleDescriptionInstanceRef(child_element, "MODE-IREF", cast(ModeInBswModuleDescriptionInstanceRef, modeIRef_value))

    def writeDiagnosticEventWindow(self, element: ET.Element, event_window: DiagnosticEventWindow):
        self.logger.debug("Write DiagnosticEventWindow")
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-WINDOW")
        self.writeARObject(child_element, event_window)
        self.setChildElementOptionalEnumValue(child_element, "EVENT-WINDOW-TIME", event_window.getEventWindowTime())

    def writeDiagnosticAccessPermission(self, element: ET.Element, permission: DiagnosticAccessPermission):
        self.logger.debug("Write DiagnosticAccessPermission %s" % permission.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-ACCESS-PERMISSION")
        self.writeIdentifiable(child_element, permission)
        authenticationEnabled_value = permission.getAuthenticationEnabled()
        if authenticationEnabled_value is not None:
            enabled_element = ET.SubElement(child_element, "AUTHENTICATION-ENABLED")
            self.writeDiagnosticAuthRoleProxy(enabled_element, authenticationEnabled_value)
        session_refs = permission.getDiagnosticSessionRefs()
        if len(session_refs) > 0:
            refs_tag = ET.SubElement(child_element, "DIAGNOSTIC-SESSION-REFS")
            for ref in session_refs:
                self.setChildElementOptionalRefType(refs_tag, "DIAGNOSTIC-SESSION-REF", ref)
        self.setChildElementOptionalRefType(child_element, "ENVIRONMENTAL-CONDITION-REF", permission.getEnvironmentalConditionRef())
        level_refs = permission.getSecurityLevelRefs()
        if len(level_refs) > 0:
            refs_tag = ET.SubElement(child_element, "SECURITY-LEVEL-REFS")
            for ref in level_refs:
                self.setChildElementOptionalRefType(refs_tag, "SECURITY-LEVEL-REF", ref)

    def writeDiagnosticAuthentication(self, element: ET.Element, authentication: DiagnosticAuthentication):
        self.setChildElementOptionalRefType(element, "AUTHENTICATION-CLASS-REF", authentication.getAuthenticationClass())

    def writeDiagnosticAuthenticationClass(self, element: ET.Element, service_class: DiagnosticAuthenticationClass):
        self.logger.debug("Write DiagnosticAuthenticationClass %s" % service_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AUTHENTICATION-CLASS")
        self.writeIdentifiable(child_element, service_class)

    def writeDiagnosticAuthenticationConfiguration(self, element: ET.Element, configuration: DiagnosticAuthenticationConfiguration):
        self.logger.debug("Write DiagnosticAuthenticationConfiguration %s" % configuration.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AUTHENTICATION-CONFIGURATION")
        self.writeIdentifiable(child_element, configuration)
        self.writeDiagnosticAuthentication(child_element, configuration)

    def writeDiagnosticAuthTransmitCertificate(self, element: ET.Element, certificate: DiagnosticAuthTransmitCertificate):
        self.logger.debug("Write DiagnosticAuthTransmitCertificate %s" % certificate.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AUTH-TRANSMIT-CERTIFICATE")
        self.writeIdentifiable(child_element, certificate)
        self.writeDiagnosticAuthentication(child_element, certificate)
        evaluations = certificate.getCertificateEvaluations()
        if len(evaluations) > 0:
            evaluations_element = ET.SubElement(child_element, "CERTIFICATE-EVALUATIONS")
            for evaluation in evaluations:
                self.writeDiagnosticAuthTransmitCertificateEvaluation(evaluations_element, evaluation)

    def writeDiagnosticAuthTransmitCertificateEvaluation(self, element: ET.Element, evaluation: DiagnosticAuthTransmitCertificateEvaluation):
        self.logger.debug("Write DiagnosticAuthTransmitCertificateEvaluation %s" % evaluation.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AUTH-TRANSMIT-CERTIFICATE-EVALUATION")
        self.writeIdentifiable(child_element, evaluation)
        self.setChildElementOptionalPositiveInteger(child_element, "EVALUATION-ID", cast(Integer, evaluation.getEvaluationId()))
        self.setChildElementOptionalString(child_element, "FUNCTION", evaluation.getFunction())

    def writeDiagnosticDeAuthentication(self, element: ET.Element, de_authentication: DiagnosticDeAuthentication):
        self.logger.debug("Write DiagnosticDeAuthentication %s" % de_authentication.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DE-AUTHENTICATION")
        self.writeIdentifiable(child_element, de_authentication)
        self.writeDiagnosticAuthentication(child_element, de_authentication)

    def writeDiagnosticProofOfOwnership(self, element: ET.Element, proof_of_ownership: DiagnosticProofOfOwnership):
        self.logger.debug("Write DiagnosticProofOfOwnership %s" % proof_of_ownership.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-PROOF-OF-OWNERSHIP")
        self.writeIdentifiable(child_element, proof_of_ownership)
        self.writeDiagnosticAuthentication(child_element, proof_of_ownership)

    def writeDiagnosticVerifyCertificateBidirectional(self, element: ET.Element, verification: DiagnosticVerifyCertificateBidirectional):
        self.logger.debug("Write DiagnosticVerifyCertificateBidirectional %s" % verification.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-VERIFY-CERTIFICATE-BIDIRECTIONAL")
        self.writeIdentifiable(child_element, verification)
        self.writeDiagnosticAuthentication(child_element, verification)

    def writeDiagnosticVerifyCertificateUnidirectional(self, element: ET.Element, verification: DiagnosticVerifyCertificateUnidirectional):
        self.logger.debug("Write DiagnosticVerifyCertificateUnidirectional %s" % verification.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-VERIFY-CERTIFICATE-UNIDIRECTIONAL")
        self.writeIdentifiable(child_element, verification)
        self.writeDiagnosticAuthentication(child_element, verification)

    def writeDiagnosticReadMemoryByAddress(self, element: ET.Element, read_memory_by_address: DiagnosticReadMemoryByAddress):
        self.logger.debug("Write DiagnosticReadMemoryByAddress %s" % read_memory_by_address.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-MEMORY-BY-ADDRESS")
        self.writeIdentifiable(child_element, read_memory_by_address)
        self.writeDiagnosticMemoryAddressableRangeAccess(child_element, read_memory_by_address)
        self.setChildElementOptionalRefType(child_element, "READ-CLASS-REF", read_memory_by_address.getReadClassRef())

    def writeDiagnosticTransferExit(self, element: ET.Element, transfer_exit: DiagnosticTransferExit):
        self.logger.debug("Write DiagnosticTransferExit %s" % transfer_exit.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TRANSFER-EXIT")
        self.writeIdentifiable(child_element, transfer_exit)
        self.setChildElementOptionalRefType(child_element, "TRANSFER-EXIT-CLASS-REF", transfer_exit.getTransferExitClassRef())

    def writeDiagnosticDataTransfer(self, element: ET.Element, data_transfer: DiagnosticDataTransfer):
        self.logger.debug("Write DiagnosticDataTransfer %s" % data_transfer.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-TRANSFER")
        self.writeIdentifiable(child_element, data_transfer)
        self.setChildElementOptionalRefType(child_element, "DATA-TRANSFER-CLASS-REF", data_transfer.getDataTransferClassRef())

    def writeDiagnosticDataTransferClass(self, element: ET.Element, data_transfer_class: DiagnosticDataTransferClass):
        self.logger.debug("Write DiagnosticDataTransferClass %s" % data_transfer_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-DATA-TRANSFER-CLASS")
        self.writeIdentifiable(child_element, data_transfer_class)

    def writeDiagnosticRequestDownloadClass(self, element: ET.Element, request_download_class: DiagnosticRequestDownloadClass):
        self.logger.debug("Write DiagnosticRequestDownloadClass %s" % request_download_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-DOWNLOAD-CLASS")
        self.writeIdentifiable(child_element, request_download_class)

    def writeDiagnosticRequestEmissionRelatedDTCPermanentStatusClass(
        self, element: ET.Element, request_emission_related_dtc_permanent_status_class: DiagnosticRequestEmissionRelatedDTCPermanentStatusClass
    ):
        self.logger.debug("Write DiagnosticRequestEmissionRelatedDTCPermanentStatusClass %s" % request_emission_related_dtc_permanent_status_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS")
        self.writeIdentifiable(child_element, request_emission_related_dtc_permanent_status_class)

    def writeDiagnosticRequestControlOfOnBoardDeviceClass(self, element: ET.Element, request_control_of_on_board_device_class: DiagnosticRequestControlOfOnBoardDeviceClass):
        self.logger.debug("Write DiagnosticRequestControlOfOnBoardDeviceClass %s" % request_control_of_on_board_device_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-CONTROL-OF-ON-BOARD-DEVICE-CLASS")
        self.writeIdentifiable(child_element, request_control_of_on_board_device_class)

    def writeDiagnosticRequestCurrentPowertrainDataClass(self, element: ET.Element, request_current_powertrain_data_class: DiagnosticRequestCurrentPowertrainDataClass):
        self.logger.debug("Write DiagnosticRequestCurrentPowertrainDataClass %s" % request_current_powertrain_data_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-CURRENT-POWERTRAIN-DATA-CLASS")
        self.writeIdentifiable(child_element, request_current_powertrain_data_class)

    def writeDiagnosticRequestUploadClass(self, element: ET.Element, request_upload_class: DiagnosticRequestUploadClass):
        self.logger.debug("Write DiagnosticRequestUploadClass %s" % request_upload_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-UPLOAD-CLASS")
        self.writeIdentifiable(child_element, request_upload_class)

    def writeDiagnosticRequestVehicleInfoClass(self, element: ET.Element, request_vehicle_info_class: DiagnosticRequestVehicleInfoClass):
        self.logger.debug("Write DiagnosticRequestVehicleInfoClass %s" % request_vehicle_info_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-VEHICLE-INFO-CLASS")
        self.writeIdentifiable(child_element, request_vehicle_info_class)

    def writeDiagnosticRequestFileTransferClass(self, element: ET.Element, request_file_transfer_class: DiagnosticRequestFileTransferClass):
        self.logger.debug("Write DiagnosticRequestFileTransferClass %s" % request_file_transfer_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-FILE-TRANSFER-CLASS")
        self.writeIdentifiable(child_element, request_file_transfer_class)

    def writeDiagnosticRequestPowertrainFreezeFrameDataClass(self, element: ET.Element, request_powertrain_freeze_frame_data_class: DiagnosticRequestPowertrainFreezeFrameDataClass):
        self.logger.debug("Write DiagnosticRequestPowertrainFreezeFrameDataClass %s" % request_powertrain_freeze_frame_data_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-POWERTRAIN-FREEZE-FRAME-DATA-CLASS")
        self.writeIdentifiable(child_element, request_powertrain_freeze_frame_data_class)

    def writeDiagnosticRequestEmissionRelatedDTCClass(self, element: ET.Element, request_emission_related_dtc_class: DiagnosticRequestEmissionRelatedDTCClass):
        self.logger.debug("Write DiagnosticRequestEmissionRelatedDTCClass %s" % request_emission_related_dtc_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-CLASS")
        self.writeIdentifiable(child_element, request_emission_related_dtc_class)

    def writeDiagnosticRequestOnBoardMonitoringTestResultsClass(self, element: ET.Element, request_on_board_monitoring_test_results_class: DiagnosticRequestOnBoardMonitoringTestResultsClass):
        self.logger.debug("Write DiagnosticRequestOnBoardMonitoringTestResultsClass %s" % request_on_board_monitoring_test_results_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-ON-BOARD-MONITORING-TEST-RESULTS-CLASS")
        self.writeIdentifiable(child_element, request_on_board_monitoring_test_results_class)

    def writeDiagnosticRequestDownload(self, element: ET.Element, request_download: DiagnosticRequestDownload):
        self.logger.debug("Write DiagnosticRequestDownload %s" % request_download.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-DOWNLOAD")
        self.writeIdentifiable(child_element, request_download)
        self.setChildElementOptionalRefType(child_element, "REQUEST-DOWNLOAD-CLASS-REF", request_download.getRequestDownloadClassRef())

    def writeDiagnosticRequestUpload(self, element: ET.Element, request_upload: DiagnosticRequestUpload):
        self.logger.debug("Write DiagnosticRequestUpload %s" % request_upload.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-UPLOAD")
        self.writeIdentifiable(child_element, request_upload)
        self.setChildElementOptionalRefType(child_element, "REQUEST-UPLOAD-CLASS-REF", request_upload.getRequestUploadClassRef())

    def writeDiagnosticRequestFileTransfer(self, element: ET.Element, request_file_transfer: DiagnosticRequestFileTransfer):
        self.logger.debug("Write DiagnosticRequestFileTransfer %s" % request_file_transfer.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-FILE-TRANSFER")
        self.writeIdentifiable(child_element, request_file_transfer)
        self.setChildElementOptionalRefType(child_element, "REQUEST-FILE-TRANSFER-CLASS-REF", request_file_transfer.getRequestFileTransferClassRef())

    def writeDiagnosticParameterIdentifier(self, element: ET.Element, parameter_identifier: DiagnosticParameterIdentifier):
        self.logger.debug("Write DiagnosticParameterIdentifier %s" % parameter_identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-PARAMETER-IDENTIFIER")
        self.writeIdentifiable(child_element, parameter_identifier)
        data_elements = parameter_identifier.getDataElements()
        if len(data_elements) > 0:
            data_elements_tag = ET.SubElement(child_element, "DATA-ELEMENTS")
            for data_element in data_elements:
                self.writeDiagnosticParameter(data_elements_tag, data_element)
        self.setChildElementOptionalPositiveInteger(child_element, "ID", parameter_identifier.getId())
        self.setChildElementOptionalPositiveInteger(child_element, "PID-SIZE", parameter_identifier.getPidSize())
        supportInfoByte_value = parameter_identifier.getSupportInfoByte()
        if supportInfoByte_value is not None:
            self.writeDiagnosticSupportInfoByte(child_element, supportInfoByte_value)

    def writeDiagnosticRequestCurrentPowertrainData(self, element: ET.Element, request_current_powertrain_data: DiagnosticRequestCurrentPowertrainData):
        self.logger.debug("Write DiagnosticRequestCurrentPowertrainData %s" % request_current_powertrain_data.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-CURRENT-POWERTRAIN-DATA")
        self.writeIdentifiable(child_element, request_current_powertrain_data)
        self.setChildElementOptionalRefType(child_element, "PID-REF", request_current_powertrain_data.getPidRef())
        self.setChildElementOptionalRefType(child_element, "REQUEST-CURRENT-POWERTRAIN-DIAGNOSTIC-DATA-CLASS-REF", request_current_powertrain_data.getRequestCurrentPowertrainDiagnosticDataClassRef())

    def writeDiagnosticRequestPowertrainFreezeFrameData(self, element: ET.Element, request_powertrain_freeze_frame_data: DiagnosticRequestPowertrainFreezeFrameData):
        self.logger.debug("Write DiagnosticRequestPowertrainFreezeFrameData %s" % request_powertrain_freeze_frame_data.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-POWERTRAIN-FREEZE-FRAME-DATA")
        self.writeIdentifiable(child_element, request_powertrain_freeze_frame_data)
        self.setChildElementOptionalRefType(child_element, "FREEZE-FRAME-REF", request_powertrain_freeze_frame_data.getFreezeFrameRef())
        self.setChildElementOptionalRefType(child_element, "REQUEST-POWERTRAIN-FREEZE-FRAME-DATA-REF", request_powertrain_freeze_frame_data.getRequestPowertrainFreezeFrameDataRef())

    def writeDiagnosticPowertrainFreezeFrame(self, element: ET.Element, powertrain_freeze_frame: DiagnosticPowertrainFreezeFrame):
        self.logger.debug("Write DiagnosticPowertrainFreezeFrame %s" % powertrain_freeze_frame.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-POWERTRAIN-FREEZE-FRAME")
        self.writeIdentifiable(child_element, powertrain_freeze_frame)
        pid_refs = powertrain_freeze_frame.getPidRefs()
        if len(pid_refs) > 0:
            pid_refs_tag = ET.SubElement(child_element, "PID-REFS")
            for pid_ref in pid_refs:
                self.setChildElementOptionalRefType(pid_refs_tag, "PID-REF", pid_ref)

    def writeDiagnosticRequestEmissionRelatedDTC(self, element: ET.Element, request_emission_related_dtc: DiagnosticRequestEmissionRelatedDTC):
        self.logger.debug("Write DiagnosticRequestEmissionRelatedDTC %s" % request_emission_related_dtc.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC")
        self.writeIdentifiable(child_element, request_emission_related_dtc)
        self.setChildElementOptionalRefType(child_element, "REQUEST-EMISSION-RELATED-DTC-CLASS-REF", request_emission_related_dtc.getRequestEmissionRelatedDtcClassRef())

    def writeDiagnosticRequestEmissionRelatedDTCPermanentStatus(self, element: ET.Element, request_emission_related_dtc_permanent_status: DiagnosticRequestEmissionRelatedDTCPermanentStatus):
        self.logger.debug("Write DiagnosticRequestEmissionRelatedDTCPermanentStatus %s" % request_emission_related_dtc_permanent_status.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS")
        self.writeIdentifiable(child_element, request_emission_related_dtc_permanent_status)
        self.writeDiagnosticServiceInstance(child_element, request_emission_related_dtc_permanent_status)
        self.setChildElementOptionalRefType(
            child_element, "REQUEST-EMISSION-RELATED-DTC-CLASS-PERMANENT-STATUS-REF", request_emission_related_dtc_permanent_status.getRequestEmissionRelatedDtcClassPermanentStatusRef()
        )

    def writeDiagnosticClearResetEmissionRelatedInfo(self, element: ET.Element, clear_reset_emission_related_info: DiagnosticClearResetEmissionRelatedInfo):
        self.logger.debug("Write DiagnosticClearResetEmissionRelatedInfo %s" % clear_reset_emission_related_info.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-CLEAR-RESET-EMISSION-RELATED-INFO")
        self.writeIdentifiable(child_element, clear_reset_emission_related_info)
        self.setChildElementOptionalRefType(
            child_element, "CLEAR-RESET-EMISSION-RELATED-DIAGNOSTIC-INFO-CLASS-REF", clear_reset_emission_related_info.getClearResetEmissionRelatedDiagnosticInfoClassRef()
        )

    def writeDiagnosticRequestOnBoardMonitoringTestResults(self, element: ET.Element, request_on_board_monitoring_test_results: DiagnosticRequestOnBoardMonitoringTestResults):
        self.logger.debug("Write DiagnosticRequestOnBoardMonitoringTestResults %s" % request_on_board_monitoring_test_results.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-ON-BOARD-MONITORING-TEST-RESULTS")
        self.writeIdentifiable(child_element, request_on_board_monitoring_test_results)
        diagnostic_test_result_refs = request_on_board_monitoring_test_results.getDiagnosticTestResultRefs()
        if len(diagnostic_test_result_refs) > 0:
            test_result_refs_tag = ET.SubElement(child_element, "DIAGNOSTIC-TEST-RESULT-REFS")
            for test_result_ref in diagnostic_test_result_refs:
                self.setChildElementOptionalRefType(test_result_refs_tag, "DIAGNOSTIC-TEST-RESULT-REF", test_result_ref)
        self.setChildElementOptionalRefType(
            child_element, "REQUEST-ON-BOARD-MONITORING-TEST-RESULTS-CLASS-REF", request_on_board_monitoring_test_results.getRequestOnBoardMonitoringTestResultsClassRef()
        )

    def writeDiagnosticRequestControlOfOnBoardDevice(self, element: ET.Element, request_control_of_on_board_device: DiagnosticRequestControlOfOnBoardDevice):
        self.logger.debug("Write DiagnosticRequestControlOfOnBoardDevice %s" % request_control_of_on_board_device.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-CONTROL-OF-ON-BOARD-DEVICE")
        self.writeIdentifiable(child_element, request_control_of_on_board_device)
        self.setChildElementOptionalRefType(child_element, "REQUEST-CONTROL-OF-ON-BOARD-DEVICE-CLASS-REF", request_control_of_on_board_device.getRequestControlOfOnBoardDeviceClassRef())
        self.setChildElementOptionalRefType(child_element, "TEST-ID-REF", request_control_of_on_board_device.getTestIdRef())

    def writeDiagnosticTestRoutineIdentifier(self, element: ET.Element, test_routine_identifier: DiagnosticTestRoutineIdentifier):
        self.logger.debug("Write DiagnosticTestRoutineIdentifier %s" % test_routine_identifier.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TEST-ROUTINE-IDENTIFIER")
        self.writeIdentifiable(child_element, test_routine_identifier)
        self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, test_routine_identifier.getId()))
        self.setChildElementOptionalPositiveInteger(child_element, "REQUEST-DATA-SIZE", cast(Integer, test_routine_identifier.getRequestDataSize()))
        self.setChildElementOptionalPositiveInteger(child_element, "RESPONSE-DATA-SIZE", cast(Integer, test_routine_identifier.getResponseDataSize()))

    def setDiagnosticTestIdentifier(self, element: ET.Element, key: str, identifier: Optional[DiagnosticTestIdentifier]):
        if identifier is None:
            return
        child_element = ET.SubElement(element, key)
        self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, identifier.getId()))
        self.setChildElementOptionalPositiveInteger(child_element, "UAS-ID", cast(Integer, identifier.getUasId()))

    def writeDiagnosticTestResult(self, element: ET.Element, test_result: DiagnosticTestResult):
        self.logger.debug("Write DiagnosticTestResult %s" % test_result.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TEST-RESULT")
        self.writeIdentifiable(child_element, test_result)
        diagnostic_event_ref = test_result.getDiagnosticEventRef()
        if diagnostic_event_ref is not None:
            events_tag = ET.SubElement(child_element, "DIAGNOSTIC-EVENTS")
            conditional_tag = ET.SubElement(events_tag, "DIAGNOSTIC-EVENT-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_tag, "DIAGNOSTIC-EVENT-REF", diagnostic_event_ref)
        self.setChildElementOptionalRefType(child_element, "MONITORED-IDENTIFIER-REF", test_result.getMonitoredIdentifierRef())
        self.setDiagnosticTestIdentifier(child_element, "TEST-IDENTIFIER", test_result.getTestIdentifier())
        self.setChildElementOptionalLiteral(child_element, "UPDATE-KIND", test_result.getUpdateKind())

    def writeDiagnosticRequestVehicleInfo(self, element: ET.Element, request_vehicle_info: DiagnosticRequestVehicleInfo):
        self.logger.debug("Write DiagnosticRequestVehicleInfo %s" % request_vehicle_info.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-REQUEST-VEHICLE-INFO")
        self.writeIdentifiable(child_element, request_vehicle_info)
        self.setChildElementOptionalRefType(child_element, "INFO-TYPE-REF", request_vehicle_info.getInfoTypeRef())
        self.setChildElementOptionalRefType(child_element, "REQUEST-VEHICLE-INFORMATION-CLASS-REF", request_vehicle_info.getRequestVehicleInformationClassRef())

    def writeDiagnosticIndicator(self, element: ET.Element, indicator: DiagnosticIndicator):
        self.logger.debug("Write DiagnosticIndicator %s" % indicator.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-INDICATOR")
        self.writeIdentifiable(child_element, indicator)
        self.setChildElementOptionalLiteral(child_element, "TYPE", cast(ARLiteral, indicator.getType()))

    def writeDiagnosticInfoType(self, element: ET.Element, info_type: DiagnosticInfoType):
        self.logger.debug("Write DiagnosticInfoType %s" % info_type.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-INFO-TYPE")
        self.writeIdentifiable(child_element, info_type)
        data_elements = info_type.getDataElements()
        if len(data_elements) > 0:
            data_elements_tag = ET.SubElement(child_element, "DATA-ELEMENTS")
            for data_element in data_elements:
                self.writeDiagnosticParameter(data_elements_tag, data_element)
        self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, info_type.getId()))

    def writeDiagnosticReadMemoryByAddressClass(self, element: ET.Element, read_memory_by_address_class: DiagnosticReadMemoryByAddressClass):
        self.logger.debug("Write DiagnosticReadMemoryByAddressClass %s" % read_memory_by_address_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-READ-MEMORY-BY-ADDRESS-CLASS")
        self.writeIdentifiable(child_element, read_memory_by_address_class)

    def writeDiagnosticTransferExitClass(self, element: ET.Element, transfer_exit_class: DiagnosticTransferExitClass):
        self.logger.debug("Write DiagnosticTransferExitClass %s" % transfer_exit_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-TRANSFER-EXIT-CLASS")
        self.writeIdentifiable(child_element, transfer_exit_class)

    def writeDiagnosticWriteMemoryByAddress(self, element: ET.Element, write_memory_by_address: DiagnosticWriteMemoryByAddress):
        self.logger.debug("Write DiagnosticWriteMemoryByAddress %s" % write_memory_by_address.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-WRITE-MEMORY-BY-ADDRESS")
        self.writeIdentifiable(child_element, write_memory_by_address)
        self.writeDiagnosticMemoryAddressableRangeAccess(child_element, write_memory_by_address)
        self.setChildElementOptionalRefType(child_element, "WRITE-CLASS-REF", write_memory_by_address.getWriteClassRef())

    def writeDiagnosticWriteMemoryByAddressClass(self, element: ET.Element, write_memory_by_address_class: DiagnosticWriteMemoryByAddressClass):
        self.logger.debug("Write DiagnosticWriteMemoryByAddressClass %s" % write_memory_by_address_class.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-WRITE-MEMORY-BY-ADDRESS-CLASS")
        self.writeIdentifiable(child_element, write_memory_by_address_class)

    def writeDiagnosticAging(self, element: ET.Element, aging: DiagnosticAging):
        self.logger.debug("Write DiagnosticAging %s" % aging.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AGING")
        self.writeIdentifiable(child_element, aging)
        ref = aging.getAgingCycleRef()
        if ref is not None:
            aging_cycles_element = ET.SubElement(child_element, "AGING-CYCLES")
            ref_conditional_element = ET.SubElement(aging_cycles_element, "DIAGNOSTIC-OPERATION-CYCLE-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(ref_conditional_element, "DIAGNOSTIC-OPERATION-CYCLE-REF", ref)
        threshold = aging.getThreshold()
        if threshold is not None:
            threshold_element = ET.SubElement(child_element, "THRESHOLD")
            if threshold._text is not None:
                threshold_element.text = threshold._text
            elif threshold._value is not None:
                threshold_element.text = str(threshold._value)

    def writeDiagnosticAuthRole(self, element: ET.Element, auth_role: DiagnosticAuthRole):
        self.logger.debug("Write DiagnosticAuthRole %s" % auth_role.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-AUTH-ROLE")
        self.writeIdentifiable(child_element, auth_role)
        self.setChildElementOptionalPositiveInteger(child_element, "BIT-POSITION", cast(Integer, auth_role.getBitPosition()))
        self.setChildElementOptionalBooleanValue(child_element, "IS-DEFAULT", auth_role.getIsDefault())

    def writeDiagnosticServiceTableDiagnosticConnectionRefs(self, element: ET.Element, table: DiagnosticServiceTable):
        refs = table.getDiagnosticConnectionRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "DIAGNOSTIC-CONNECTIONS")
            for ref in refs:
                child_element = ET.SubElement(refs_tag, "DIAGNOSTIC-CONNECTION-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "DIAGNOSTIC-CONNECTION-REF", ref)

    def writeDiagnosticServiceTableServiceInstanceRefs(self, element: ET.Element, table: DiagnosticServiceTable):
        refs = table.getServiceInstanceRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "SERVICE-INSTANCE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "SERVICE-INSTANCE-REF", ref)

    def writeDiagnosticServiceTable(self, element: ET.Element, table: DiagnosticServiceTable):
        self.logger.debug("Write DiagnosticServiceTable %s" % table.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-SERVICE-TABLE")
        self.writeIdentifiable(child_element, table)
        self.writeDiagnosticServiceTableDiagnosticConnectionRefs(child_element, table)
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", table.getEcuInstanceRef())
        self.setChildElementOptionalLiteral(child_element, "PROTOCOL-KIND", table.getProtocolKind())
        self.writeDiagnosticServiceTableServiceInstanceRefs(child_element, table)

    def writeContainedIPduProps(self, element: ET.Element, props: Optional[ContainedIPduProps]):
        if props is not None:
            child_element = ET.SubElement(element, "CONTAINED-I-PDU-PROPS")
            self.setChildElementOptionalLiteral(child_element, "COLLECTION-SEMANTICS", props.getCollectionSemantics())
            self.setChildElementOptionalRefType(child_element, "CONTAINED-PDU-TRIGGERING-REF", props.getContainedPduTriggeringRef())
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID-LONG-HEADER", cast(Integer, props.getHeaderIdLongHeader()))
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID-SHORT-HEADER", cast(Integer, props.getHeaderIdShortHeader()))
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", cast(Integer, props.getOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY", cast(Integer, props.getPriority()))
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", props.getTimeout())
            self.setChildElementOptionalLiteral(child_element, "TRIGGER", props.getTrigger())
            self.setChildElementOptionalPositiveInteger(child_element, "UPDATE-INDICATION-BIT-POSITION", cast(Integer, props.getUpdateIndicationBitPosition()))

    def writeGeneralPurposePdu(self, element: ET.Element, pdu: GeneralPurposePdu):
        self.logger.debug("Write GeneralPurposePdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "GENERAL-PURPOSE-PDU")
        self.writePdu(child_element, pdu)

    def writeGeneralPurposeIPdu(self, element: ET.Element, i_pdu: GeneralPurposeIPdu):
        self.logger.debug("Write GeneralPurposeIPdu <%s>" % i_pdu.getShortName())
        child_element = ET.SubElement(element, "GENERAL-PURPOSE-I-PDU")
        self.writeIPdu(child_element, i_pdu)

    def writeSecureCommunicationAuthenticationProps(self, element: ET.Element, props: SecureCommunicationAuthenticationProps):
        chile_element = ET.SubElement(element, "SECURE-COMMUNICATION-AUTHENTICATION-PROPS")
        self.writeIdentifiable(chile_element, props)
        self.setChildElementOptionalPositiveInteger(chile_element, "AUTH-INFO-TX-LENGTH", cast(Integer, props.getAuthInfoTxLength()))

    def writeSecureCommunicationPropsSetAuthenticationProps(self, element: ET.Element, props_set: SecureCommunicationPropsSet):
        propses = props_set.getAuthenticationProps()
        if len(propses) > 0:
            child_element = ET.SubElement(element, "AUTHENTICATION-PROPSS")
            for props in propses:
                if isinstance(props, SecureCommunicationAuthenticationProps):
                    self.writeSecureCommunicationAuthenticationProps(child_element, props)
                else:
                    self.notImplemented("Unsupported AuthenticationProps <%s>" % type(props))

    def writeSecureCommunicationFreshnessProps(self, element: ET.Element, props: SecureCommunicationFreshnessProps):
        child_element = ET.SubElement(element, "SECURE-COMMUNICATION-FRESHNESS-PROPS")
        self.writeIdentifiable(child_element, props)
        self.setChildElementOptionalPositiveInteger(child_element, "FRESHNESS-COUNTER-SYNC-ATTEMPTS", cast(Integer, props.getFreshnessCounterSyncAttempts()))
        self.setChildElementOptionalPositiveInteger(child_element, "FRESHNESS-TIMESTAMP-TIME-PERIOD-FACTOR", cast(Integer, props.getFreshnessTimestampTimePeriodFactor()))
        self.setChildElementOptionalPositiveInteger(child_element, "FRESHNESS-VALUE-LENGTH", cast(Integer, props.getFreshnessValueLength()))
        self.setChildElementOptionalPositiveInteger(child_element, "FRESHNESS-VALUE-TX-LENGTH", cast(Integer, props.getFreshnessValueTxLength()))
        self.setChildElementOptionalBooleanValue(child_element, "USE-FRESHNESS-TIMESTAMP", props.getUseFreshnessTimestamp())

    def writeSecureCommunicationPropsSetFreshnessProps(self, element: ET.Element, props_set: SecureCommunicationPropsSet):
        propses = props_set.getFreshnessProps()
        if len(propses) > 0:
            child_element = ET.SubElement(element, "FRESHNESS-PROPSS")
            for props in propses:
                if isinstance(props, SecureCommunicationFreshnessProps):
                    self.writeSecureCommunicationFreshnessProps(child_element, props)
                else:
                    self.notImplemented("Unsupported FreshnessProps <%s>" % type(props))

    def writeSecureCommunicationPropsSet(self, element: ET.Element, set: SecureCommunicationPropsSet):
        self.logger.debug("Write SecureCommunicationPropsSet %s" % set.getShortName())
        child_element = ET.SubElement(element, "SECURE-COMMUNICATION-PROPS-SET")
        self.writeIdentifiable(child_element, set)
        self.writeSecureCommunicationPropsSetAuthenticationProps(child_element, set)
        self.writeSecureCommunicationPropsSetFreshnessProps(child_element, set)

    def writeSoAdRoutingGroup(self, element: ET.Element, group: SoAdRoutingGroup):
        self.logger.debug("Write SoAdRoutingGroup <%s>" % group.getShortName())
        child_element = ET.SubElement(element, "SO-AD-ROUTING-GROUP")
        self.writeIdentifiable(child_element, group)
        self.setChildElementOptionalLiteral(child_element, "EVENT-GROUP-CONTROL-TYPE", group.getEventGroupControlType())

    def writeDoIpLogicAddress(self, element: ET.Element, address: DoIpLogicAddress):
        if address is not None:
            child_element = ET.SubElement(element, "DO-IP-LOGIC-ADDRESS")
            self.writeIdentifiable(child_element, address)
            self.setChildElementOptionalIntegerValue(child_element, "ADDRESS", address.getAddress())
            self.writeDoIpLogicAddressProps(child_element, address)

    def writeDoIpLogicAddressProps(self, element: ET.Element, address: DoIpLogicAddress):
        props = address.getDoIpLogicAddressProps()
        if props is not None:
            props_tag = ET.SubElement(element, "DO-IP-LOGIC-ADDRESS-PROPS")
            if isinstance(props, DoIpLogicTargetAddressProps):
                props_element = ET.SubElement(props_tag, "DO-IP-LOGIC-TARGET-ADDRESS-PROPS")
                self.writeIdentifiable(props_element, props)
            elif isinstance(props, DoIpLogicTesterAddressProps):
                props_element = ET.SubElement(props_tag, "DO-IP-LOGIC-TESTER-ADDRESS-PROPS")
                self.writeIdentifiable(props_element, props)
                refs = props.getDoIpTesterRoutingActivationRefs()
                if len(refs) > 0:
                    refs_tag = ET.SubElement(props_element, "DO-IP-TESTER-ROUTING-ACTIVATION-REFS")
                    for ref in refs:
                        self.setChildElementOptionalRefType(refs_tag, "DO-IP-TESTER-ROUTING-ACTIVATION-REF", ref)
            else:
                self.notImplemented("Unsupported DoIpLogicAddressProps <%s>" % type(props))

    def writeDoIpTpConfigDoIpLogicAddresses(self, element: ET.Element, config: DoIpTpConfig):
        addresses = config.getDoIpLogicAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "DO-IP-LOGIC-ADDRESSS")
            for address in addresses:
                if isinstance(address, DoIpLogicAddress):
                    self.writeDoIpLogicAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported DoIpLogicAddress <%s>" % type(address))

    def writeDoIpTpConnection(self, element: ET.Element, connection: DoIpTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "DO-IP-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            self.setChildElementOptionalRefType(child_element, "DO-IP-SOURCE-ADDRESS-REF", connection.getDoIpSourceAddressRef())
            self.setChildElementOptionalRefType(child_element, "DO-IP-TARGET-ADDRESS-REF", connection.getDoIpTargetAddressRef())
            self.setChildElementOptionalRefType(child_element, "TP-SDU-REF", connection.getTpSduRef())

    def writeDoIpTpConfigTpConnections(self, element: ET.Element, config: DoIpTpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for address in connections:
                if isinstance(address, DoIpTpConnection):
                    self.writeDoIpTpConnection(child_element, address)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(address))

    def writeDoIpTpConfig(self, element: ET.Element, config: DoIpTpConfig):
        self.logger.debug("Write DoIpTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "DO-IP-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeDoIpTpConfigDoIpLogicAddresses(child_element, config)
        self.writeDoIpTpConfigTpConnections(child_element, config)

    def setCanXlFrameTriggeringProps(self, element: ET.Element, key: str, props: CanXlFrameTriggeringProps):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalPositiveInteger(child_element, "ACCEPTANCE-FIELD", cast(Integer, props.getAcceptanceField()))
            self.setChildElementOptionalPositiveInteger(child_element, "PRIORITY-ID", cast(Integer, props.getPriorityId()))
            self.setChildElementOptionalPositiveInteger(child_element, "SDU-TYPE", cast(Integer, props.getSduType()))
            self.setChildElementOptionalPositiveInteger(child_element, "VCID", cast(Integer, props.getVcid()))

    def writeCryptoKeySlot(self, element: ET.Element, key_slot: CryptoKeySlot):
        if key_slot is not None:
            self.logger.debug("Write CryptoKeySlot <%s>" % key_slot.getShortName())
            child_element = ET.SubElement(element, "CRYPTO-KEY-SLOT")
            self.writeIdentifiable(child_element, key_slot)
            self.setChildElementOptionalBooleanValue(child_element, "ALLOCATE-SHADOW-COPY", key_slot.getAllocateShadowCopy())
            self.setChildElementOptionalString(child_element, "CRYPTO-ALG-ID", key_slot.getCryptoAlgId())
            self.setChildElementOptionalLiteral(child_element, "CRYPTO-OBJECT-TYPE", key_slot.getCryptoObjectType())
            modification = key_slot.getKeySlotAllowedModification()
            if modification is not None:
                modification_element = ET.SubElement(child_element, "KEY-SLOT-ALLOWED-MODIFICATION")
                self.writeCryptoKeySlotAllowedModification(modification_element, modification)
            usages = key_slot.getKeySlotContentAllowedUsages()
            if len(usages) > 0:
                usages_tag = ET.SubElement(child_element, "KEY-SLOT-CONTENT-ALLOWED-USAGES")
                for usage in usages:
                    usage_element = ET.SubElement(usages_tag, "CRYPTO-KEY-SLOT-CONTENT-ALLOWED-USAGE")
                    self.writeCryptoKeySlotContentAllowedUsage(usage_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "SLOT-CAPACITY", cast(Integer, key_slot.getSlotCapacity()))
            self.setChildElementOptionalLiteral(child_element, "SLOT-TYPE", key_slot.getSlotType())

    def writeCryptoKeySlotAllowedModification(self, element: ET.Element, modification: CryptoKeySlotAllowedModification):
        self.writeARObject(element, modification)
        self.setChildElementOptionalBooleanValue(element, "ALLOW-CONTENT-TYPE-CHANGE", modification.getAllowContentTypeChange())
        self.setChildElementOptionalBooleanValue(element, "EXPORTABILITY", modification.getExportability())
        self.setChildElementOptionalPositiveInteger(element, "MAX-NUMBER-OF-ALLOWED-UPDATES", cast(Integer, modification.getMaxNumberOfAllowedUpdates()))
        self.setChildElementOptionalBooleanValue(element, "RESTRICT-UPDATE", modification.getRestrictUpdate())

    def writeCryptoKeySlotContentAllowedUsage(self, element: ET.Element, usage: CryptoKeySlotContentAllowedUsage):
        self.writeARObject(element, usage)
        self.setChildElementOptionalString(element, "ALLOWED-KEYSLOT-USAGE", usage.getAllowedKeyslotUsage())

    def writeDataTransformationTransformerChainRefs(self, element: ET.Element, dtf: DataTransformation):
        refs = dtf.getTransformerChainRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "TRANSFORMER-CHAIN-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "TRANSFORMER-CHAIN-REF", ref)

    def writeDataTransformation(self, element: ET.Element, dtf: DataTransformation):
        if dtf is not None:
            child_element = ET.SubElement(element, "DATA-TRANSFORMATION")
            self.writeIdentifiable(child_element, dtf)
            self.setChildElementOptionalLiteral(child_element, "DATA-TRANSFORMATION-KIND", dtf.getDataTransformationKind())
            self.setChildElementOptionalBooleanValue(child_element, "EXECUTE-DESPITE-DATA-UNAVAILABILITY", dtf.getExecuteDespiteDataUnavailability())
            self.writeDataTransformationTransformerChainRefs(child_element, dtf)

    def writeDataTransformationSetDataTransformations(self, element: ET.Element, dtf_set: DataTransformationSet):
        dtfs = dtf_set.getDataTransformations()
        if len(dtfs) > 0:
            child_element = ET.SubElement(element, "DATA-TRANSFORMATIONS")
            for dtf in dtfs:
                if isinstance(dtf, DataTransformation):
                    self.writeDataTransformation(child_element, dtf)
                else:
                    self.notImplemented("Unsupported DataTransformation <%s>" % type(dtf))

    def writeDataTransformationSetTransformationTechnologies(self, element: ET.Element, dtf_set: DataTransformationSet):
        techs = dtf_set.getTransformationTechnologies()
        if len(techs) > 0:
            child_element = ET.SubElement(element, "TRANSFORMATION-TECHNOLOGYS")
            for tech in techs:
                if isinstance(tech, TransformationTechnology):
                    self.writeTransformationTechnology(child_element, tech)
                else:
                    self.notImplemented("Unsupported TransformationTechnology <%s>" % type(tech))

    def setBufferProperties(self, element: ET.Element, key: str, properties: Optional[BufferProperties]):
        if properties is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalIntegerValue(child_element, "HEADER-LENGTH", properties.getHeaderLength())
            self.setChildElementOptionalBooleanValue(child_element, "IN-PLACE", properties.getInPlace())

    def writeTransformationDescription(self, element: ET.Element, desc: TransformationDescription):
        self.writeDescribable(element, desc)
        self.writeVariationPointCapable(element, desc)

    def writeEndToEndTransformationDescription(self, element: ET.Element, desc: EndToEndTransformationDescription):
        if desc is not None:
            child_element = ET.SubElement(element, "END-TO-END-TRANSFORMATION-DESCRIPTION")
            self.writeTransformationDescription(child_element, desc)
            self.setChildElementOptionalBooleanValue(child_element, "CLEAR-FROM-VALID-TO-INVALID", desc.getClearFromValidToInvalid())
            self.setChildElementOptionalPositiveInteger(child_element, "COUNTER-OFFSET", cast(Integer, desc.getCounterOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "CRC-OFFSET", cast(Integer, desc.getCrcOffset()))
            self.setChildElementOptionalLiteral(child_element, "DATA-ID-MODE", desc.getDataIdMode())
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID-NIBBLE-OFFSET", cast(Integer, desc.getDataIdNibbleOffset()))
            self.setChildElementOptionalRefType(child_element, "E-2-E-PROFILE-COMPATIBILITY-PROPS-REF", desc.getE2eProfileCompatibilityPropsRef())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DELTA-COUNTER", cast(Integer, desc.getMaxDeltaCounter()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INIT", cast(Integer, desc.getMaxErrorStateInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-INVALID", cast(Integer, desc.getMaxErrorStateInvalid()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-ERROR-STATE-VALID", cast(Integer, desc.getMaxErrorStateValid()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NO-NEW-OR-REPEATED-DATA", cast(Integer, desc.getMaxNoNewOrRepeatedData()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INIT", cast(Integer, desc.getMinOkStateInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-INVALID", cast(Integer, desc.getMinOkStateInvalid()))
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-OK-STATE-VALID", cast(Integer, desc.getMinOkStateValid()))
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", cast(Integer, desc.getOffset()))
            self.setChildElementOptionalLiteral(child_element, "PROFILE-BEHAVIOR", desc.getProfileBehavior())
            self.setChildElementOptionalLiteral(child_element, "PROFILE-NAME", desc.getProfileName())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-COUNTER-INIT", cast(Integer, desc.getSyncCounterInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "UPPER-HEADER-BITS-TO-SHIFT", cast(Integer, desc.getUpperHeaderBitsToShift()))
            self.setChildElementOptionalPositiveInteger(child_element, "WINDOW-SIZE-INIT", cast(Integer, desc.getWindowSizeInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "WINDOW-SIZE-INVALID", cast(Integer, desc.getWindowSizeInvalid()))
            self.setChildElementOptionalPositiveInteger(child_element, "WINDOW-SIZE-VALID", cast(Integer, desc.getWindowSizeValid()))

    def writeSOMEIPTransformationDescription(self, element: ET.Element, desc: SOMEIPTransformationDescription):
        if desc is not None:
            child_element = ET.SubElement(element, "SOMEIP-TRANSFORMATION-DESCRIPTION")
            self.writeTransformationDescription(child_element, desc)
            self.setChildElementOptionalPositiveInteger(child_element, "ALIGNMENT", cast(Integer, desc.getAlignment()))
            self.setChildElementOptionalEnumValue(child_element, "BYTE-ORDER", desc.getByteOrder())
            self.setChildElementOptionalPositiveInteger(child_element, "INTERFACE-VERSION", cast(Integer, desc.getInterfaceVersion()))

    def writeUserDefinedTransformationDescription(self, element: ET.Element, desc: UserDefinedTransformationDescription):
        if desc is not None:
            child_element = ET.SubElement(element, "USER-DEFINED-TRANSFORMATION-DESCRIPTION")
            self.writeTransformationDescription(child_element, desc)

    def writeTransformationTechnologyTransformationDescriptions(self, element: ET.Element, tech: TransformationTechnology):
        desc = tech.getTransformationDescription()
        if desc is not None:
            child_element = ET.SubElement(element, "TRANSFORMATION-DESCRIPTIONS")
            if isinstance(desc, EndToEndTransformationDescription):
                self.writeEndToEndTransformationDescription(child_element, desc)
            elif isinstance(desc, SOMEIPTransformationDescription):
                self.writeSOMEIPTransformationDescription(child_element, desc)
            elif isinstance(desc, UserDefinedTransformationDescription):
                self.writeUserDefinedTransformationDescription(child_element, desc)
            else:
                self.notImplemented("Unsupported TransformationDescription <%s>" % type(desc))

    def writeTransformationTechnology(self, element: ET.Element, tech: TransformationTechnology):
        if tech is not None:
            child_element = ET.SubElement(element, "TRANSFORMATION-TECHNOLOGY")
            self.writeIdentifiable(child_element, tech)
            self.setBufferProperties(child_element, "BUFFER-PROPERTIES", tech.getBufferProperties())
            self.setChildElementOptionalBooleanValue(child_element, "HAS-INTERNAL-STATE", tech.getHasInternalState())
            self.setChildElementOptionalBooleanValue(child_element, "NEEDS-ORIGINAL-DATA", tech.getNeedsOriginalData())
            self.setChildElementOptionalLiteral(child_element, "PROTOCOL", tech.getProtocol())
            self.writeTransformationTechnologyTransformationDescriptions(child_element, tech)
            self.setChildElementOptionalLiteral(child_element, "TRANSFORMER-CLASS", tech.getTransformerClass())
            self.setChildElementOptionalLiteral(child_element, "VERSION", tech.getVersion())

    def writeDataTransformationSet(self, element: ET.Element, dtf_set: DataTransformationSet):
        if dtf_set is not None:
            child_element = ET.SubElement(element, "DATA-TRANSFORMATION-SET")
            self.writeIdentifiable(child_element, dtf_set)
            self.writeDataTransformationSetDataTransformations(child_element, dtf_set)
            self.writeDataTransformationSetTransformationTechnologies(child_element, dtf_set)

    def writeE2EProfileCompatibilityProps(self, element: ET.Element, props: E2EProfileCompatibilityProps):
        if props is not None:
            child_element = ET.SubElement(element, "E-2-E-PROFILE-COMPATIBILITY-PROPS")
            self.writeIdentifiable(child_element, props)
            self.setChildElementOptionalBooleanValue(child_element, "TRANSIT-TO-INVALID-EXTENDED", props.getTransitToInvalidExtended())

    def writeField(self, element: ET.Element, field: Field):
        if field is not None:
            child_element = ET.SubElement(element, "FIELD")
            self.writeIdentifiable(child_element, field)
            for tag, getter in (("HAS-GETTER", field.getHasGetter()), ("HAS-NOTIFIER", field.getHasNotifier()), ("HAS-SETTER", field.getHasSetter())):
                if getter is not None:
                    value = getter if isinstance(getter, Boolean) else Boolean().setValue(getter)
                    self.setChildElementOptionalBooleanValue(child_element, tag, value)

    def writeApplicationInterface(self, element: ET.Element, interface: ApplicationInterface):
        if interface is not None:
            child_element = ET.SubElement(element, "APPLICATION-INTERFACE")
            self.writeIdentifiable(child_element, interface)
            attributes = interface.getAttributes()
            if len(attributes) > 0:
                attributes_tag = ET.SubElement(child_element, "ATTRIBUTES")
                for field in attributes:
                    self.writeField(attributes_tag, field)
            commands = interface.getCommands()
            if len(commands) > 0:
                commands_tag = ET.SubElement(child_element, "COMMANDS")
                for operation in commands:
                    self.writeClientServerOperation(commands_tag, operation)
            indications = interface.getIndications()
            if len(indications) > 0:
                indications_tag = ET.SubElement(child_element, "INDICATIONS")
                for indication in indications:
                    self.writeVariableDataPrototype(indications_tag, indication)

    def writeDataLinkLayerRule(self, element: ET.Element, rule: Optional[DataLinkLayerRule]):
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalMacAddressString(element, "DESTINATION-MAC-ADDRESS", rule.getDestinationMacAddress())
            self.setChildElementOptionalMacAddressString(element, "DESTINATION-MAC-ADDRESS-MASK", rule.getDestinationMacAddressMask())
            self.setChildElementOptionalPositiveInteger(element, "ETHER-TYPE", rule.getEtherType())
            self.setChildElementOptionalMacAddressString(element, "SOURCE-MAC-ADDRESS", rule.getSourceMacAddress())
            self.setChildElementOptionalMacAddressString(element, "SOURCE-MAC-ADDRESS-MASK", rule.getSourceMacAddressMask())
            self.setChildElementOptionalPositiveInteger(element, "VLAN-ID", rule.getVlanId())
            self.setChildElementOptionalPositiveInteger(element, "VLAN-PRIORITY", rule.getVlanPriority())

    def writePayloadBytePatternRule(self, element: ET.Element, payload_rule: PayloadBytePatternRule):
        self.writeARObject(element, payload_rule)
        parts = payload_rule.getPayloadBytePatternRuleParts()
        if len(parts) > 0:
            parts_tag = ET.SubElement(element, "PAYLOAD-BYTE-PATTERN-RULE-PARTS")
            for part in parts:
                part_tag = ET.SubElement(parts_tag, "PAYLOAD-BYTE-PATTERN-RULE-PART")
                self.writePayloadBytePatternRulePart(part_tag, part)

    def writePayloadBytePatternRulePart(self, element: ET.Element, part: PayloadBytePatternRulePart):
        self.writeARObject(element, part)
        self.setChildElementOptionalPositiveInteger(element, "OFFSET", cast(Integer, part.getOffset()))
        self.setChildElementOptionalPositiveInteger(element, "VALUE", cast(Integer, part.getValue()))

    def writeSomeipProtocolRule(self, element: ET.Element, rule: Optional[SomeipProtocolRule]):
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "CLIENT-ID", rule.getClientId())
            self.setChildElementOptionalBooleanValue(element, "LENGTH-VERIFICATION", rule.getLengthVerification())
            self.setChildElementOptionalPositiveInteger(element, "MAJOR-VERSION", rule.getMajorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MESSAGE-TYPE", rule.getMessageType())
            self.setChildElementOptionalPositiveInteger(element, "METHOD-ID", rule.getMethodId())
            self.setChildElementOptionalPositiveInteger(element, "PROTOCOL-VERSION", rule.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "RETURN-CODE", rule.getReturnCode())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INTERFACE-ID", rule.getServiceInterfaceId())

    def writeSomeipSdRule(self, element: ET.Element, rule: Optional[SomeipSdRule]):
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "ENTRY-TYPE", rule.getEntryType())
            self.setChildElementOptionalPositiveInteger(element, "EVENT-GROUP-ID", rule.getEventGroupId())
            self.setChildElementOptionalPositiveInteger(element, "MAX-MAJOR-VERSION", rule.getMaxMajorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MAX-MINOR-VERSION", rule.getMaxMinorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MIN-MAJOR-VERSION", rule.getMinMajorVersion())
            self.setChildElementOptionalPositiveInteger(element, "MIN-MINOR-VERSION", rule.getMinMinorVersion())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INSTANCE-ID", rule.getServiceInstanceId())
            self.setChildElementOptionalPositiveInteger(element, "SERVICE-INTERFACE-ID", rule.getServiceInterfaceId())

    def writeDoIpRule(self, element: ET.Element, rule: Optional[DoIpRule]):
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalPositiveInteger(element, "DESTINATION-MAX-ADDRESS", rule.getDestinationMaxAddress())
            self.setChildElementOptionalPositiveInteger(element, "DESTINATION-MIN-ADDRESS", rule.getDestinationMinAddress())
            self.setChildElementOptionalPositiveInteger(element, "INVERSE-PROTOCOL-VERSION", rule.getInverseProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "PAYLOAD-LENGTH", rule.getPayloadLength())
            self.setChildElementOptionalPositiveInteger(element, "PAYLOAD-TYPE", rule.getPayloadType())
            self.setChildElementOptionalPositiveInteger(element, "PROTOCOL-VERSION", rule.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(element, "SOURCE-MAX-ADDRESS", rule.getSourceMaxAddress())
            self.setChildElementOptionalPositiveInteger(element, "SOURCE-MIN-ADDRESS", rule.getSourceMinAddress())
            self.setChildElementOptionalPositiveInteger(element, "UDS-SERVICE", rule.getUdsService())

    def writeTransportLayerRule(self, element: ET.Element, rule: TransportLayerRule):
        self.writeARObject(element, rule)
        self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
        self.setChildElementOptionalPositiveInteger(element, "MAX-DESTINATION-PORT-NUMBER", cast(Integer, rule.getMaxDestinationPortNumber()))
        self.setChildElementOptionalPositiveInteger(element, "MAX-SOURCE-PORT-NUMBER", cast(Integer, rule.getMaxSourcePortNumber()))
        self.setChildElementOptionalPositiveInteger(element, "MIN-DESTINATION-PORT-NUMBER", cast(Integer, rule.getMinDestinationPortNumber()))
        self.setChildElementOptionalPositiveInteger(element, "MIN-SOURCE-PORT-NUMBER", cast(Integer, rule.getMinSourcePortNumber()))

    def writeTcpRule(self, element: ET.Element, rule: TcpRule):
        self.writeTransportLayerRule(element, rule)
        self.setChildElementOptionalPositiveInteger(element, "NUMBER-OF-PARALLEL-TCP-SESSIONS", cast(Integer, rule.getNumberOfParallelTcpSessions()))
        self.setChildElementOptionalBooleanValue(element, "STATE-MANAGEMENT-BASED-ON-TCP-FLAGS", rule.getStateManagementBasedOnTcpFlags())
        self.setChildElementOptionalPositiveInteger(element, "TIMEOUT-CHECK", cast(Integer, rule.getTimeoutCheck()))

    def writeUdpRule(self, element: ET.Element, rule: UdpRule):
        self.writeTransportLayerRule(element, rule)

    def writeIcmpRule(self, element: ET.Element, rule: Optional[IcmpRule]):
        if rule is not None:
            self.writeARObject(element, rule)
            self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
            self.setChildElementOptionalPositiveInteger(element, "CODE", rule.getCode())
            self.setChildElementOptionalPositiveInteger(element, "TYPE", rule.getType())

    def writeIpv4Rule(self, element: ET.Element, rule: Ipv4Rule):
        self.writeARObject(element, rule)
        self.setChildElementOptionalBooleanValue(element, "CHECKSUM-VERIFICATION", rule.getChecksumVerification())
        self.setChildElementOptionalLiteral(element, "DESTINATION-IP-ADDRESS", rule.getDestinationIpAddress())
        self.setChildElementOptionalLiteral(element, "DESTINATION-NETWORK-MASK", rule.getDestinationNetworkMask())
        self.setChildElementOptionalPositiveInteger(element, "DIFFERENTIATED-SERVICE-CODE-POINT", cast(Integer, rule.getDifferentiatedServiceCodePoint()))
        self.setChildElementOptionalBooleanValue(element, "DO-NOT-FRAGMENT", rule.getDoNotFragment())
        self.setChildElementOptionalPositiveInteger(element, "EXPLICIT-CONGESTION-NOTIFICATION", rule.getExplicitCongestionNotification())
        icmpRule_value = rule.getIcmpRule()
        if icmpRule_value is not None:
            icmp_rule_tag = ET.SubElement(element, "ICMP-RULE")
            self.writeIcmpRule(icmp_rule_tag, icmpRule_value)
        self.setChildElementOptionalPositiveInteger(element, "INTERNET-HEADER-LENGTH", rule.getInternetHeaderLength())
        self.setChildElementOptionalBooleanValue(element, "MORE-FRAGMENTS", rule.getMoreFragments())
        self.setChildElementOptionalPositiveInteger(element, "PROTOCOL", cast(Integer, rule.getProtocol()))
        self.setChildElementOptionalLiteral(element, "SOURCE-IP-ADDRESS", rule.getSourceIpAddress())
        self.setChildElementOptionalLiteral(element, "SOURCE-NETWORK-MASK", rule.getSourceNetworkMask())
        self.setChildElementOptionalPositiveInteger(element, "TTL-MAX", cast(Integer, rule.getTtlMax()))
        self.setChildElementOptionalPositiveInteger(element, "TTL-MIN", cast(Integer, rule.getTtlMin()))

    def writeIpv6Rule(self, element: ET.Element, rule: Ipv6Rule):
        self.writeARObject(element, rule)
        self.setChildElementOptionalLiteral(element, "DESTINATION-IP-ADDRESS", rule.getDestinationIpAddress())
        self.setChildElementOptionalLiteral(element, "DESTINATION-NETWORK-MASK", rule.getDestinationNetworkMask())
        self.setChildElementOptionalPositiveInteger(element, "FLOW-LABEL", rule.getFlowLabel())
        self.setChildElementOptionalPositiveInteger(element, "HOP-LIMIT", rule.getHopLimit())
        icmpRule_value = rule.getIcmpRule()
        if icmpRule_value is not None:
            icmp_rule_tag = ET.SubElement(element, "ICMP-RULE")
            self.writeIcmpRule(icmp_rule_tag, icmpRule_value)
        self.setChildElementOptionalPositiveInteger(element, "NEXT-HEADER", rule.getNextHeader())
        self.setChildElementOptionalLiteral(element, "SOURCE-IP-ADDRESS", rule.getSourceIpAddress())
        self.setChildElementOptionalLiteral(element, "SOURCE-NETWORK-MASK", rule.getSourceNetworkMask())
        self.setChildElementOptionalPositiveInteger(element, "TRAFFIC-CLASS", cast(Integer, rule.getTrafficClass()))

    def writeFirewallRule(self, element: ET.Element, rule: FirewallRule):
        self.logger.debug("Write FirewallRule %s" % rule.getShortName())
        rule_tag = ET.SubElement(element, "FIREWALL-RULE")
        self.writeIdentifiable(rule_tag, rule)
        self.setChildElementOptionalPositiveInteger(rule_tag, "BUCKET-SIZE", rule.getBucketSize())
        dataLinkLayerRule_value = rule.getDataLinkLayerRule()
        if dataLinkLayerRule_value is not None:
            data_link_layer_rule_tag = ET.SubElement(rule_tag, "DATA-LINK-LAYER-RULE")
            self.writeDataLinkLayerRule(data_link_layer_rule_tag, dataLinkLayerRule_value)
        if rule.getDdsRule() is not None:
            ET.SubElement(rule_tag, "DDS-RULE")
        doIpRule_value = rule.getDoIpRule()
        if doIpRule_value is not None:
            do_ip_rule_tag = ET.SubElement(rule_tag, "DO-IP-RULE")
            self.writeDoIpRule(do_ip_rule_tag, doIpRule_value)
        networkLayerRule_value = rule.getNetworkLayerRule()
        if networkLayerRule_value is not None:
            network_layer_rule = networkLayerRule_value
            if isinstance(network_layer_rule, Ipv4Rule):
                network_layer_rule_tag = ET.SubElement(rule_tag, "NETWORK-LAYER-RULE")
                ipv4_rule_tag = ET.SubElement(network_layer_rule_tag, "IPV-4-RULE")
                self.writeIpv4Rule(ipv4_rule_tag, network_layer_rule)
            elif isinstance(network_layer_rule, Ipv6Rule):
                network_layer_rule_tag = ET.SubElement(rule_tag, "NETWORK-LAYER-RULE")
                ipv6_rule_tag = ET.SubElement(network_layer_rule_tag, "IPV-6-RULE")
                self.writeIpv6Rule(ipv6_rule_tag, network_layer_rule)
            else:
                network_layer_rule_tag = ET.SubElement(rule_tag, "NETWORK-LAYER-RULE")
                self.writeARObject(network_layer_rule_tag, network_layer_rule)
        payload_rules = rule.getPayloadBytePatternRules()
        if len(payload_rules) > 0:
            rules_tag = ET.SubElement(rule_tag, "PAYLOAD-BYTE-PATTERN-RULES")
            for payload_rule in payload_rules:
                payload_rule_tag = ET.SubElement(rules_tag, "PAYLOAD-BYTE-PATTERN-RULE")
                self.writePayloadBytePatternRule(payload_rule_tag, payload_rule)
        self.setChildElementOptionalPositiveInteger(rule_tag, "REFILL-AMOUNT", rule.getRefillAmount())
        someipRule_value = rule.getSomeipRule()
        if someipRule_value is not None:
            someip_rule_tag = ET.SubElement(rule_tag, "SOMEIP-RULE")
            self.writeSomeipProtocolRule(someip_rule_tag, someipRule_value)
        someipSdRule_value = rule.getSomeipSdRule()
        if someipSdRule_value is not None:
            someip_sd_rule_tag = ET.SubElement(rule_tag, "SOMEIP-SD-RULE")
            self.writeSomeipSdRule(someip_sd_rule_tag, someipSdRule_value)
        transportLayerRule_value = rule.getTransportLayerRule()
        if transportLayerRule_value is not None:
            transport_rule = transportLayerRule_value
            if isinstance(transport_rule, TcpRule):
                transport_layer_rule_tag = ET.SubElement(rule_tag, "TRANSPORT-LAYER-RULE")
                tcp_rule_tag = ET.SubElement(transport_layer_rule_tag, "TCP-RULE")
                self.writeTcpRule(tcp_rule_tag, transport_rule)
            elif isinstance(transport_rule, UdpRule):
                transport_layer_rule_tag = ET.SubElement(rule_tag, "TRANSPORT-LAYER-RULE")
                udp_rule_tag = ET.SubElement(transport_layer_rule_tag, "UDP-RULE")
                self.writeUdpRule(udp_rule_tag, transport_rule)
            else:
                transport_layer_rule_tag = ET.SubElement(rule_tag, "TRANSPORT-LAYER-RULE")
                self.writeTransportLayerRule(transport_layer_rule_tag, transport_rule)

    def writeStateDependentFirewall(self, element: ET.Element, firewall: StateDependentFirewall):
        self.logger.debug("Write StateDependentFirewall %s" % firewall.getShortName())
        firewall_tag = ET.SubElement(element, "STATE-DEPENDENT-FIREWALL")
        self.writeIdentifiable(firewall_tag, firewall)
        self.setChildElementOptionalLiteral(firewall_tag, "DEFAULT-ACTION", firewall.getDefaultAction())
        rule_props = firewall.getFirewallRuleProps()
        if len(rule_props) > 0:
            props_tag = ET.SubElement(firewall_tag, "FIREWALL-RULE-PROPSS")
            for props in rule_props:
                self.writeFirewallRuleProps(props_tag, props)
        mode_refs = firewall.getFirewallStateModeDeclarationRefs()
        if len(mode_refs) > 0:
            refs_tag = ET.SubElement(firewall_tag, "FIREWALL-STATE-MODE-DECLARATION-REFS")
            for ref in mode_refs:
                self.setChildElementOptionalRefType(refs_tag, "FIREWALL-STATE-MODE-DECLARATION-REF", ref)

    def writeFirewallRuleProps(self, props_tag: ET.Element, props: FirewallRuleProps):
        props_element = ET.SubElement(props_tag, "FIREWALL-RULE-PROPS")
        self.setChildElementOptionalLiteral(props_element, "ACTION", props.getAction())
        egress_refs = props.getMatchingEgressRuleRefs()
        if len(egress_refs) > 0:
            refs_tag = ET.SubElement(props_element, "MATCHING-EGRESS-RULE-REFS")
            for ref in egress_refs:
                self.setChildElementOptionalRefType(refs_tag, "MATCHING-EGRESS-RULE-REF", ref)
        ingress_refs = props.getMatchingIngressRuleRefs()
        if len(ingress_refs) > 0:
            refs_tag = ET.SubElement(props_element, "MATCHING-INGRESS-RULE-REFS")
            for ref in ingress_refs:
                self.setChildElementOptionalRefType(refs_tag, "MATCHING-INGRESS-RULE-REF", ref)

    def writeIdsPlatformInstantiation(self, element: ET.Element, ar_element: IdsPlatformInstantiation):
        self.writeIdentifiable(element, ar_element)
        refs = ar_element.getNetworkInterfaceRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "NETWORK-INTERFACE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "NETWORK-INTERFACE-REF", ref)
        time_base_ref = ar_element.getTimeBaseRef()
        if time_base_ref is not None:
            time_bases_tag = ET.SubElement(element, "TIME-BASES")
            conditional_tag = ET.SubElement(time_bases_tag, "TIME-BASE-RESOURCE-REF-CONDITIONAL")
            self.setChildElementOptionalRefType(conditional_tag, "TIME-BASE-RESOURCE-REF", time_base_ref)

    def writeIdsmModuleInstantiation(self, element: ET.Element, instantiation: IdsmModuleInstantiation):
        self.logger.debug("Write IdsmModuleInstantiation %s" % instantiation.getShortName())
        instantiation_tag = ET.SubElement(element, "IDSM-MODULE-INSTANTIATION")
        self.writeIdsPlatformInstantiation(instantiation_tag, instantiation)

    def writePlatformModuleEthernetEndpointConfiguration(self, element: ET.Element, configuration: PlatformModuleEthernetEndpointConfiguration):
        self.logger.debug("Write PlatformModuleEthernetEndpointConfiguration %s" % configuration.getShortName())
        configuration_tag = ET.SubElement(element, "PLATFORM-MODULE-ETHERNET-ENDPOINT-CONFIGURATION")
        self.writeIdentifiable(configuration_tag, configuration)
        self.setChildElementOptionalRefType(configuration_tag, "COMMUNICATION-CONNECTOR-REF", configuration.getCommunicationConnectorRef())
        self.setChildElementOptionalLiteral(configuration_tag, "IPV-4-MULTICAST-IP-ADDRESS", configuration.getIpv4MulticastIpAddress())
        self.setChildElementOptionalLiteral(configuration_tag, "IPV-6-MULTICAST-IP-ADDRESS", configuration.getIpv6MulticastIpAddress())

    def writeAclPermission(self, element: ET.Element, acl_permission: AclPermission):
        if acl_permission is not None:
            self.logger.debug("Write AclPermission <%s>" % acl_permission.getShortName())
            child_element = ET.SubElement(element, "ACL-PERMISSION")
            self.writeIdentifiable(child_element, acl_permission)
            acl_contexts = acl_permission.getAclContexts()
            if len(acl_contexts) > 0:
                contexts_tag = ET.SubElement(child_element, "ACL-CONTEXTS")
                for acl_context in acl_contexts:
                    context_tag = ET.SubElement(contexts_tag, "ACL-CONTEXT")
                    context_tag.text = acl_context.getValue()
            acl_object_refs = acl_permission.getAclObjectRefs()
            if len(acl_object_refs) > 0:
                refs_tag = ET.SubElement(child_element, "ACL-OBJECT-REFS")
                for ref in acl_object_refs:
                    self.setChildElementOptionalRefType(refs_tag, "ACL-OBJECT-REF", ref)
            acl_operation_refs = acl_permission.getAclOperationRefs()
            if len(acl_operation_refs) > 0:
                refs_tag = ET.SubElement(child_element, "ACL-OPERATION-REFS")
                for ref in acl_operation_refs:
                    self.setChildElementOptionalRefType(refs_tag, "ACL-OPERATION-REF", ref)
            acl_role_refs = acl_permission.getAclRoleRefs()
            if len(acl_role_refs) > 0:
                refs_tag = ET.SubElement(child_element, "ACL-ROLE-REFS")
                for ref in acl_role_refs:
                    self.setChildElementOptionalRefType(refs_tag, "ACL-ROLE-REF", ref)
            acl_scope = acl_permission.getAclScope()
            if acl_scope is not None:
                scope_tag = ET.SubElement(child_element, "ACL-SCOPE")
                scope_tag.text = acl_scope.getValue()

    def writeAclObjectSet(self, element: ET.Element, acl_object_set: AclObjectSet):
        if acl_object_set is not None:
            self.logger.debug("Write AclObjectSet <%s>" % acl_object_set.getShortName())
            child_element = ET.SubElement(element, "ACL-OBJECT-SET")
            self.writeIdentifiable(child_element, acl_object_set)
            acl_object_classes = acl_object_set.getAclObjectClasses()
            if len(acl_object_classes) > 0:
                classes_tag = ET.SubElement(child_element, "ACL-OBJECT-CLASSS")
                for acl_object_class in acl_object_classes:
                    self.setChildElementOptionalLiteral(classes_tag, "ACL-OBJECT-CLASS", acl_object_class)
            acl_scope = acl_object_set.getAclScope()
            if acl_scope is not None:
                scope_tag = ET.SubElement(child_element, "ACL-SCOPE")
                scope_tag.text = acl_scope.getValue()
            self.setChildElementOptionalRefType(child_element, "COLLECTION-REF", acl_object_set.getCollectionRef())
            blueprint_refs = acl_object_set.getDerivedFromBlueprintRefs()
            if len(blueprint_refs) > 0:
                refs_tag = ET.SubElement(child_element, "DERIVED-FROM-BLUEPRINT-REFS")
                for ref in blueprint_refs:
                    self.setChildElementOptionalRefType(refs_tag, "DERIVED-FROM-BLUEPRINT-REF", ref)
            engineering_objects = acl_object_set.getEngineeringObjects()
            if len(engineering_objects) > 0:
                objects_tag = ET.SubElement(child_element, "ENGINEERING-OBJECTS")
                for engineering_object in engineering_objects:
                    if isinstance(engineering_object, AutosarEngineeringObject):
                        self.writeAutosarEngineeringObject(objects_tag, engineering_object)
                    else:
                        self.notImplemented("Unsupported EngineeringObject <%s>" % type(engineering_object))
            object_definition_refs = acl_object_set.getObjectDefinitionRefs()
            if len(object_definition_refs) > 0:
                refs_tag = ET.SubElement(child_element, "OBJECT-DEFINITION-REFS")
                for ref in object_definition_refs:
                    self.setChildElementOptionalRefType(refs_tag, "OBJECT-DEFINITION-REF", ref)
            object_refs = acl_object_set.getObjectRefs()
            if len(object_refs) > 0:
                refs_tag = ET.SubElement(child_element, "OBJECT-REFS")
                for ref in object_refs:
                    self.setChildElementOptionalRefType(refs_tag, "OBJECT-REF", ref)

    def writeAclOperation(self, element: ET.Element, acl_operation: AclOperation):
        if acl_operation is not None:
            self.logger.debug("Write AclOperation <%s>" % acl_operation.getShortName())
            child_element = ET.SubElement(element, "ACL-OPERATION")
            self.writeIdentifiable(child_element, acl_operation)
            implied_operation_refs = acl_operation.getImpliedOperationRefs()
            if len(implied_operation_refs) > 0:
                refs_tag = ET.SubElement(child_element, "IMPLIED-OPERATION-REFS")
                for ref in implied_operation_refs:
                    self.setChildElementOptionalRefType(refs_tag, "IMPLIED-OPERATION-REF", ref)

    def writeAclRole(self, element: ET.Element, acl_role: AclRole):
        if acl_role is not None:
            self.logger.debug("Write AclRole <%s>" % acl_role.getShortName())
            child_element = ET.SubElement(element, "ACL-ROLE")
            self.writeIdentifiable(child_element, acl_role)
            self.setChildElementOptionalUriString(child_element, "LDAP-URL", acl_role.getLdapUrl())

    def writeLifeCycleState(self, element: ET.Element, lc_state: LifeCycleState):
        if lc_state is not None:
            child_element = ET.SubElement(element, "LIFE-CYCLE-STATE")
            self.writeIdentifiable(child_element, lc_state)
            self.setChildElementOptionalString(child_element, "SHORT-NAME-PATTERN", lc_state.getShortNamePattern())

    def writeLifeCycleStateDefinitionGroupLcStates(self, element: ET.Element, group: LifeCycleStateDefinitionGroup):
        lc_states = group.getLcStates()
        if len(lc_states) > 0:
            states_tag = ET.SubElement(element, "LC-STATES")
            for lc_state in lc_states:
                if isinstance(lc_state, LifeCycleState):
                    self.writeLifeCycleState(states_tag, lc_state)
                else:
                    self.notImplemented("Unsupported LifeCycleState <%s>" % type(lc_state))

    def writeLifeCycleStateDefinitionGroup(self, element: ET.Element, group: LifeCycleStateDefinitionGroup):
        if group is not None:
            self.logger.debug("Write LifeCycleStateDefinitionGroup <%s>" % group.getShortName())
            child_element = ET.SubElement(element, "LIFE-CYCLE-STATE-DEFINITION-GROUP")
            self.writeIdentifiable(child_element, group)
            self.writeLifeCycleStateDefinitionGroupLcStates(child_element, group)

    def writeViewMap(self, element: ET.Element, view_map: ViewMap):
        if view_map is not None:
            self.logger.debug("Write ViewMap <%s>" % view_map.getShortName())
            child_element = ET.SubElement(element, "VIEW-MAP")
            self.writeIdentifiable(child_element, view_map)
            self.setChildElementOptionalIdentifier(child_element, "ROLE", view_map.getRole())
            first_element_refs = view_map.getFirstElementRefs()
            if len(first_element_refs) > 0:
                refs_tag = ET.SubElement(child_element, "FIRST-ELEMENT-REFS")
                for ref in first_element_refs:
                    self.setChildElementOptionalRefType(refs_tag, "FIRST-ELEMENT-REF", ref)
            second_element_refs = view_map.getSecondElementRefs()
            if len(second_element_refs) > 0:
                refs_tag = ET.SubElement(child_element, "SECOND-ELEMENT-REFS")
                for ref in second_element_refs:
                    self.setChildElementOptionalRefType(refs_tag, "SECOND-ELEMENT-REF", ref)
            first_element_instance_irefs = view_map.getFirstElementInstanceIRefs()
            if len(first_element_instance_irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "FIRST-ELEMENT-INSTANCE-IREFS")
                for instance_ref in first_element_instance_irefs:
                    self.setAnyInstanceRef(irefs_tag, "FIRST-ELEMENT-INSTANCE-IREF", instance_ref)
            second_element_instance_irefs = view_map.getSecondElementInstanceIRefs()
            if len(second_element_instance_irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "SECOND-ELEMENT-INSTANCE-IREFS")
                for instance_ref in second_element_instance_irefs:
                    self.setAnyInstanceRef(irefs_tag, "SECOND-ELEMENT-INSTANCE-IREF", instance_ref)

    def writeViewMapSetViewMaps(self, element: ET.Element, view_map_set: ViewMapSet):
        view_maps = view_map_set.getViewMaps()
        if len(view_maps) > 0:
            maps_tag = ET.SubElement(element, "VIEW-MAPS")
            for view_map in view_maps:
                if isinstance(view_map, ViewMap):
                    self.writeViewMap(maps_tag, view_map)
                else:
                    self.notImplemented("Unsupported ViewMap <%s>" % type(view_map))

    def writeViewMapSet(self, element: ET.Element, view_map_set: ViewMapSet):
        if view_map_set is not None:
            self.logger.debug("Write ViewMapSet <%s>" % view_map_set.getShortName())
            child_element = ET.SubElement(element, "VIEW-MAP-SET")
            self.writeIdentifiable(child_element, view_map_set)
            self.writeViewMapSetViewMaps(child_element, view_map_set)

    def writeCollectionSourceElementRefs(self, element: ET.Element, collection: Collection):
        refs = collection.getSourceElementRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "SOURCE-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "SOURCE-ELEMENT-REF", ref)

    def writeMcFunctionDataRefSet(self, element: ET.Element, data_ref_set: Optional[McFunctionDataRefSet]):
        if data_ref_set is not None:
            variants_element = ET.SubElement(element, "MC-FUNCTION-DATA-REF-SET-VARIANTS")
            conditional_element = ET.SubElement(variants_element, "MC-FUNCTION-DATA-REF-SET-CONDITIONAL")
            flat_map_entry_refs = data_ref_set.getFlatMapEntryRefs()
            if len(flat_map_entry_refs) > 0:
                refs_element = ET.SubElement(conditional_element, "FLAT-MAP-ENTRY-REFS")
                for ref in flat_map_entry_refs:
                    self.setChildElementOptionalRefType(refs_element, "FLAT-MAP-ENTRY-REF", ref)
            mc_data_instance_refs = data_ref_set.getMcDataInstanceRefs()
            if len(mc_data_instance_refs) > 0:
                refs_element = ET.SubElement(conditional_element, "MC-DATA-INSTANCE-REFS")
                for ref in mc_data_instance_refs:
                    self.setChildElementOptionalRefType(refs_element, "MC-DATA-INSTANCE-REF", ref)

    def writeMcGroup(self, element: ET.Element, group: McGroup):
        if group is not None:
            child_element = ET.SubElement(element, "MC-GROUP")
            self.writeIdentifiable(child_element, group)
            sub_group_refs = group.getSubGroupRefs()
            if len(sub_group_refs) > 0:
                refs_element = ET.SubElement(child_element, "SUB-GROUP-REFS")
                for ref in sub_group_refs:
                    self.setChildElementOptionalRefType(refs_element, "SUB-GROUP-REF", ref)
            refCalprmSet_value = group.getRefCalprmSet()
            if refCalprmSet_value is not None:
                ref_calprm_set_element = ET.SubElement(child_element, "REF-CALPRM-SET")
                self.writeMcGroupDataRefSet(ref_calprm_set_element, refCalprmSet_value)
            refMeasurementSet_value = group.getRefMeasurementSet()
            if refMeasurementSet_value is not None:
                ref_measurement_set_element = ET.SubElement(child_element, "REF-MEASUREMENT-SET")
                self.writeMcGroupDataRefSet(ref_measurement_set_element, refMeasurementSet_value)
            mc_function_refs = group.getMcFunctionRefs()
            if len(mc_function_refs) > 0:
                refs_element = ET.SubElement(child_element, "MC-FUNCTION-REFS")
                for ref in mc_function_refs:
                    self.setChildElementOptionalRefType(refs_element, "MC-FUNCTION-REF", ref)

    def writeMcGroupDataRefSet(self, element: ET.Element, data_ref_set: Optional[McGroupDataRefSet]):
        if data_ref_set is not None:
            variants_element = ET.SubElement(element, "MC-GROUP-DATA-REF-SET-VARIANTS")
            conditional_element = ET.SubElement(variants_element, "MC-GROUP-DATA-REF-SET-CONDITIONAL")
            flat_map_entry_refs = data_ref_set.getFlatMapEntryRefs()
            if len(flat_map_entry_refs) > 0:
                refs_element = ET.SubElement(conditional_element, "FLAT-MAP-ENTRY-REFS")
                for ref in flat_map_entry_refs:
                    self.setChildElementOptionalRefType(refs_element, "FLAT-MAP-ENTRY-REF", ref)
            mc_data_instance_refs = data_ref_set.getMcDataInstanceRefs()
            if len(mc_data_instance_refs) > 0:
                refs_element = ET.SubElement(conditional_element, "MC-DATA-INSTANCE-REFS")
                for ref in mc_data_instance_refs:
                    self.setChildElementOptionalRefType(refs_element, "MC-DATA-INSTANCE-REF", ref)

    def setCanControllerConfiguration(self, element: ET.Element, key: str, configuration: Optional[CanControllerConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeCanControllerConfiguration(child_element, configuration)

    def writeCanXlProps(self, parent: ET.Element, can_xl_props: CanXlProps):
        self.logger.debug("Write CanXlProps %s" % can_xl_props.getShortName())
        element = ET.SubElement(parent, "CAN-XL-PROPS")
        self.writeIdentifiable(element, can_xl_props)
        self.setChildElementOptionalPositiveInteger(element, "CAN-BAUDRATE", cast(Integer, can_xl_props.getCanBaudrate()))
        self.setCanControllerConfiguration(element, "CAN-CONFIG", can_xl_props.getCanConfig())
        self.setChildElementOptionalPositiveInteger(element, "CAN-FD-BAUDRATE", cast(Integer, can_xl_props.getCanFdBaudrate()))
        self.setCanControllerFdConfiguration(element, "CAN-FD-CONFIG", can_xl_props.getCanFdConfig())
        self.setChildElementOptionalPositiveInteger(element, "CAN-XL-BAUDRATE", cast(Integer, can_xl_props.getCanXlBaudrate()))
        self.setCanControllerXlConfiguration(element, "CAN-XL-CONFIG", can_xl_props.getCanXlConfig())
        self.setCanControllerXlConfigurationRequirements(element, "CAN-XL-CONFIG-REQS", can_xl_props.getCanXlConfigReqs())

    def writeTopLevelARPackages(self, element: ET.Element, pkgs: List[ARPackage]):
        if len(pkgs) > 0:
            child_element = ET.SubElement(element, "TOP-LEVEL-PACKAGES")
            for pkg in pkgs:
                if isinstance(pkg, ARPackage):
                    self.writeARPackage(child_element, pkg)
                else:
                    self.notImplemented("Unsupported ARPackage <%s>" % type(pkg))

    def _validateDocument(self, root, filename):
        if self.options["validate"] is False:
            return
        data = ET.tostring(root, encoding="UTF-8")
        validator = ARXMLValidator.for_document(data)
        if validator is None:
            if ARXMLValidator.schema_namespace_mismatch(data):
                message = "Document namespace in <%s> does not match the schema target namespace" % filename
                if self.options["warning"] is True:
                    self.logger.warning(message)
                else:
                    raise ValueError(message)
            else:
                self.logger.warning("No XSD schema found for <%s>; validation skipped" % filename)
            return
        errors = validator.validate_bytes(data)
        if not errors:
            return
        if self.options["warning"] is True:
            for error in errors:
                self.logger.warning("Schema error in <%s> line %s, col %s: %s" % (filename, error.line, error.column, error.message))
            return
        for error in errors:
            self.logger.error("Schema error in <%s> line %s, col %s: %s" % (filename, error.line, error.column, error.message))
        first = errors[0]
        raise ValueError("Generated ARXML file <%s> failed schema validation with %d error(s) (first: line %s, col %s: %s)" % (filename, len(errors), first.line, first.column, first.message))

    def save(self, filename, document: AUTOSAR):
        self.logger.info("Saving %s ..." % filename)

        schema_location = document.schema_location
        if schema_location is None:
            # No release was selected (document.clear() without setARRelease). Fall back to
            # the newest schema bundled with the package: naming a schema the validator does
            # not ship makes ARXMLValidator.for_document() return None, which silently skips
            # schema validation instead of reporting it.
            schema_location = schema_location_for_release(DEFAULT_RELEASE)
        ns_uri = schema_location.split(" ")[0]

        # Legacy R3.x releases use the pre-R4 namespace http://autosar.org
        self._legacy_namespace = ns_uri == "http://autosar.org"
        self.nsmap = {"xmlns": ns_uri}

        root = ET.Element("AUTOSAR", self.nsmap)
        root.attrib["xmlns:xsi"] = "http://www.w3.org/2001/XMLSchema-instance"
        root.attrib["xsi:schemaLocation"] = schema_location

        self.setAdminData(root, document.getAdminData())
        if self._legacy_namespace:
            # Legacy R3.x root sequence is ADMIN-DATA -> TOP-LEVEL-PACKAGES only
            self.writeTopLevelARPackages(root, document.getARPackages())
        else:
            self.setFileInfoComment(root, document.getFileInfoComment())
            self.writeDocumentationBlock(root, "INTRODUCTION", document.getIntroduction())
            self.writeARPackages(root, document.getARPackages())

        self._validateDocument(root, filename)
        self.saveToFile(filename, root)
