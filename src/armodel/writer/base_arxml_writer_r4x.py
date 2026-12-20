"""Abstract base for the AUTOSAR 4.x ARXML writers."""

import xml.etree.cElementTree as ET
from typing import Any, List, Optional, Union, cast

from armodel.models.M2.AUTOSARTemplates.AbstractPlatform import ApplicationDeferredDataType, ApplicationInterface
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.AdaptiveModuleImplementation import PlatformModuleEthernetEndpointConfiguration
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import FirewallRule, StateDependentFirewall
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswAsynchronousServerCallReturnsEvent,
    BswBackgroundEvent,
    BswCalledEntity,
    BswDataReceivedEvent,
    BswEvent,
    BswExternalTriggerOccurredEvent,
    BswInternalBehavior,
    BswInternalTriggeringPoint,
    BswInternalTriggerOccurredEvent,
    BswInterruptEntity,
    BswInterruptEvent,
    BswModeManagerErrorEvent,
    BswModeReceiverPolicy,
    BswModeSenderPolicy,
    BswModeSwitchAckRequest,
    BswModeSwitchedAckEvent,
    BswModeSwitchEvent,
    BswModuleEntity,
    BswOperationInvokedEvent,
    BswOsTaskExecutionEvent,
    BswSchedulableEntity,
    BswScheduleEvent,
    BswSchedulerNamePrefix,
    BswServiceDependency,
    BswTimingEvent,
    BswTriggerDirectImplementation,
    BswVariableAccess,
    RoleBasedBswModuleEntryAssignment,
)
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswDebugInfo, BswImplementation
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswInterfaces import BswEntryRelationshipSet, BswModuleDependency, BswModuleEntry
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview import BswModuleDescription
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import ModeInBswModuleDescriptionInstanceRef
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
from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import AliasNameAssignment, AliasNameSet, FlatInstanceDescriptor, FlatMap
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Implementation import Code, Compiler, DependencyOnArtifact, Implementation, ImplementationProps, Linker
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import AbstractImplementationDataTypeElement, ImplementationDataType, ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ExecutableEntity, InternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.McGroups import McGroup
from armodel.models.M2.AUTOSARTemplates.CommonStructure.MeasurementCalibrationSupport import (
    McDataInstance,
    McFunction,
    McParameterElementGroup,
    McSupportData,
    McSwEmulationMethodSupport,
    RoleBasedMcDataAssignment,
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
    DiagEventDebounceCounterBased,
    DiagEventDebounceMonitorInternal,
    DiagEventDebounceTimeBased,
    DiagnosticCapabilityElement,
    DiagnosticCommunicationManagerNeeds,
    DiagnosticComponentNeeds,
    DiagnosticControlNeeds,
    DiagnosticEnableConditionNeeds,
    DiagnosticEventInfoNeeds,
    DiagnosticEventManagerNeeds,
    DiagnosticEventNeeds,
    DiagnosticIoControlNeeds,
    DiagnosticOperationCycleNeeds,
    DiagnosticRequestFileTransferNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticsCommunicationSecurityNeeds,
    DiagnosticStorageConditionNeeds,
    DiagnosticUploadDownloadNeeds,
    DiagnosticValueNeeds,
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
    RoleBasedDataAssignment,
    SecureOnBoardCommunicationNeeds,
    ServiceDependency,
    ServiceNeeds,
    SupervisedEntityCheckpointNeeds,
    SupervisedEntityNeeds,
    SyncTimeBaseMgrUserNeeds,
    V2xDataManagerNeeds,
    V2xFacUserNeeds,
    V2xMUserNeeds,
    VendorSpecificServiceNeeds,
    WarningIndicatorRequestedBitNeeds,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintMapping
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import (
    PortPrototypeBlueprint,
    PortPrototypeBlueprintInitValue,
    PortPrototypeBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintMapping import BlueprintMapping, BlueprintMappingSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.Keyword import Keyword, KeywordSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SwcBswMapping import SwcBswMapping, SwcBswRunnableMapping, SwcBswSynchronizedModeGroupPrototype, SwcBswSynchronizedTrigger
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint import TimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.AgeConstraint import AgeConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.EventTriggeringConstraint import (
    ArbitraryEventTriggering,
    BurstPatternEventTriggering,
    ConcretePatternEventTriggering,
    ConfidenceInterval,
    EventTriggeringConstraint,
    PeriodicEventTriggering,
    SporadicEventTriggering,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import (
    EOCEventRef,
    EOCExecutableEntityRef,
    EOCExecutableEntityRefGroup,
    ExecutionOrderConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionTimeConstraint import ExecutionTimeConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.LatencyTimingConstraint import LatencyTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.OffsetConstraint import OffsetTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationPointConstraint import SynchronizationPointConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationTimingConstraint import SynchronizationTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingCpSoftwareCluster import TDCpSoftwareClusterMappingSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import TimingDescriptionEvent, TimingDescriptionEventChain
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBsw import TDEventBsw, TDEventBswModeDeclaration, TDEventBswModule
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBswInternalBehavior import TDEventBswInternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDEventCom,
    TDEventCycleStart,
    TDEventFrame,
    TDEventFrameEthernet,
    TDEventFrClusterCycleStart,
    TDEventIPdu,
    TDEventISignal,
    TDEventTTCanCycleStart,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventComplex import TDEventComplex
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventOccurrenceExpression import (
    AutosarOperationArgumentInstance,
    AutosarVariableInstance,
    OperationArgumentInComponentInstanceRef,
    TDEventOccurrenceExpression,
    TDEventOccurrenceExpressionFormula,
    VariableInComponentInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSLLET import TDEventSLLET, TDEventSLLETPort
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSwcInternalBehavior import (
    TDEventSwc,
    TDEventSwcInternalBehavior,
    TDEventSwcInternalBehaviorReference,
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
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import BswCompositionTiming, BswModuleTiming, EcuTiming, SwcTiming, SystemTiming, TimingExtension, VfbTiming
from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import Trigger, TriggerMapping
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticDataIdentifier, DiagnosticDynamicDataIdentifier
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonService import (
    DiagnosticAuthenticationClass,
    DiagnosticClearDiagnosticInformationClass,
    DiagnosticClearResetEmissionRelatedInfoClass,
    DiagnosticComControlClass,
    DiagnosticControlDTCSettingClass,
    DiagnosticDataTransferClass,
    DiagnosticDynamicallyDefineDataIdentifierClass,
    DiagnosticEcuResetClass,
    DiagnosticIoControlClass,
    DiagnosticReadDataByIdentifierClass,
    DiagnosticReadDataByPeriodicIDClass,
    DiagnosticReadDTCInformationClass,
    DiagnosticReadMemoryByAddressClass,
    DiagnosticReadScalingDataByIdentifierClass,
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
    DiagnosticResponseOnEventClass,
    DiagnosticRoutineControlClass,
    DiagnosticSecurityAccessClass,
    DiagnosticSessionControlClass,
    DiagnosticTransferExitClass,
    DiagnosticWriteDataByIdentifierClass,
    DiagnosticWriteMemoryByAddressClass,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm import DiagnosticAccessPermission, DiagnosticAuthRole, DiagnosticSecurityLevel, DiagnosticSession
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.CommonService import DiagnosticCustomServiceClass
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.CustomServiceInstance import DiagnosticCustomServiceInstance
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.DiagnosticService.SessionControl import DiagnosticSessionControl
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticContribution import DiagnosticContributionSet, DiagnosticProtocol, DiagnosticServiceTable
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvironmentalCondition
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Fim import DiagnosticFimEventGroup
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.J1939 import DiagnosticJ1939FreezeFrame, DiagnosticJ1939Spn
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    EcucAbstractReferenceValue,
    EcucAddInfoParamValue,
    EcucContainerValue,
    EcucIndexableValue,
    EcucInstanceReferenceValue,
    EcucModuleConfigurationValues,
    EcucNumericalParamValue,
    EcucParameterValue,
    EcucReferenceValue,
    EcucTextualParamValue,
    EcucValueCollection,
    ModuleConfiguration,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAbstractExternalReferenceDef,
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
    EcucDestinationUriDefSet,
    EcucEnumerationLiteralDef,
    EcucEnumerationParamDef,
    EcucFloatParamDef,
    EcucForeignReferenceDef,
    EcucFunctionNameDef,
    EcucImplementationConfigurationClass,
    EcucInstanceReferenceDef,
    EcucIntegerParamDef,
    EcucLinkerSymbolDef,
    EcucModuleDef,
    EcucMultilineStringParamDef,
    EcucParamConfContainerDef,
    EcucParameterDef,
    EcucParameterDerivationFormula,
    EcucQuery,
    EcucReferenceDef,
    EcucStringParamDef,
    EcucSymbolicNameReferenceDef,
    EcucUriReferenceDef,
)
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwDescriptionEntity, HwElement, HwElementConnector, HwPin, HwPinConnector, HwPinGroup, HwPinGroupConnector, HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeDef, HwAttributeValue, HwCategory, HwType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import BuildActionManifest
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import Documentation, DocumentationContext
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import CalibrationParameterValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    ARElement,
    ARPackage,
    CalibrationParameterValueSet,
    CpSoftwareClusterBinaryManifestDescriptor,
    CpSoftwareClusterResourcePool,
    CpSwClusterResourceToDiagDataElemMapping,
    CpSwClusterResourceToDiagFunctionIdMapping,
    CpSwClusterToDiagEventMapping,
    CpSwClusterToDiagRoutineSubfunctionMapping,
    CryptoServiceKey,
    CryptoServiceQueue,
    DataExchangePoint,
    DiagnosticAging,
    DiagnosticAuthenticationConfiguration,
    DiagnosticAuthTransmitCertificate,
    DiagnosticAuthTransmitCertificateMapping,
    DiagnosticClearDiagnosticInformation,
    DiagnosticClearResetEmissionRelatedInfo,
    DiagnosticComControl,
    DiagnosticControlDTCSetting,
    DiagnosticDataIdentifierSet,
    DiagnosticDataTransfer,
    DiagnosticDeAuthentication,
    DiagnosticDemProvidedDataMapping,
    DiagnosticDynamicallyDefineDataIdentifier,
    DiagnosticEcuInstanceProps,
    DiagnosticEcuReset,
    DiagnosticEnableCondition,
    DiagnosticEnableConditionGroup,
    DiagnosticEnableConditionPortMapping,
    DiagnosticEvent,
    DiagnosticEventPortMapping,
    DiagnosticEventToDebounceAlgorithmMapping,
    DiagnosticEventToEnableConditionGroupMapping,
    DiagnosticEventToOperationCycleMapping,
    DiagnosticEventToSecurityEventMapping,
    DiagnosticEventToStorageConditionGroupMapping,
    DiagnosticEventToTroubleCodeJ1939Mapping,
    DiagnosticEventToTroubleCodeUdsMapping,
    DiagnosticExtendedDataRecord,
    DiagnosticFimAliasEvent,
    DiagnosticFimAliasEventGroup,
    DiagnosticFimAliasEventGroupMapping,
    DiagnosticFimAliasEventMapping,
    DiagnosticFimFunctionMapping,
    DiagnosticFreezeFrame,
    DiagnosticFunctionIdentifier,
    DiagnosticIndicator,
    DiagnosticInfoType,
    DiagnosticInhibitSourceEventMapping,
    DiagnosticIOControl,
    DiagnosticIumpr,
    DiagnosticIumprDenominatorGroup,
    DiagnosticIumprGroup,
    DiagnosticIumprToFunctionIdentifierMapping,
    DiagnosticJ1939ExpandedFreezeFrame,
    DiagnosticJ1939Node,
    DiagnosticJ1939SpnMapping,
    DiagnosticJ1939SwMapping,
    DiagnosticMasterToSlaveEventMapping,
    DiagnosticMeasurementIdentifier,
    DiagnosticMemoryDestinationPrimary,
    DiagnosticMemoryIdentifier,
    DiagnosticOperationCycle,
    DiagnosticOperationCyclePortMapping,
    DiagnosticParameterIdentifier,
    DiagnosticPowertrainFreezeFrame,
    DiagnosticProofOfOwnership,
    DiagnosticReadDataByIdentifier,
    DiagnosticReadDataByPeriodicID,
    DiagnosticReadDTCInformation,
    DiagnosticReadMemoryByAddress,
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
    DiagnosticSecurityEventReportingModeMapping,
    DiagnosticServiceDataMapping,
    DiagnosticServiceSwMapping,
    DiagnosticStorageCondition,
    DiagnosticStorageConditionGroup,
    DiagnosticStorageConditionPortMapping,
    DiagnosticTestResult,
    DiagnosticTestRoutineIdentifier,
    DiagnosticTransferExit,
    DiagnosticTroubleCodeGroup,
    DiagnosticTroubleCodeJ1939,
    DiagnosticTroubleCodeUdsToTroubleCodeObdMapping,
    DiagnosticVerifyCertificateBidirectional,
    DiagnosticVerifyCertificateUnidirectional,
    DiagnosticWriteDataByIdentifier,
    DiagnosticWriteMemoryByAddress,
    FMFeature,
    FMFeatureMap,
    FMFeatureModel,
    FMFeatureSelectionSet,
    GeneralPurposeConnection,
    GlobalTimeDomain,
    IdsDesign,
    IdsmInstance,
    IdsmProperties,
    LifeCycleStateDefinitionGroup,
    LogAndTraceMessageCollectionSet,
    PhysicalDimensionMappingSet,
    PostBuildVariantCriterionValueSet,
    ReferenceBase,
    SecurityEventContextMappingApplication,
    SecurityEventContextMappingBswModule,
    SecurityEventContextMappingCommConnector,
    SecurityEventContextMappingFunctionalCluster,
    SecurityEventDefinition,
    SecurityEventFilterChain,
    TransformationPropsSet,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject, EngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Describable, Identifiable, MultilanguageReferrable, Referrable, SingleLanguageReferrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, Identifier, Integer, Limit, RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.SpecialDataDef import SdgDef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import AtpMixedString, VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.LifeCycles import LifeCycleInfoSet
from armodel.models.M2.AUTOSARTemplates.GenericStructure.RolesAndRights import AclObjectSet, AclOperation, AclPermission, AclRole
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import (
    ConditionByFormula,
    EvaluatedVariantSet,
    PostBuildVariantCondition,
    PostBuildVariantCriterion,
    PostBuildVariantCriterionValue,
    PredefinedVariant,
    SwSystemconstantValueSet,
    SwSystemconstDependentFormula,
    SwSystemconstValue,
    VariationPoint,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling.AttributeValueVariationPoints import AttributeValueVariationPoint, LimitValueVariationPoint
from armodel.models.M2.AUTOSARTemplates.GenericStructure.ViewMapSet import ViewMapSet
from armodel.models.M2.AUTOSARTemplates.LogAndTraceExtract import DltContext, DltEcu
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import PortInterfaceBlueprintMapping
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
    TransmissionAcknowledgementRequest,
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
    POperationInAtomicSwcInstanceRef,
    PTriggerInAtomicSwcTypeInstanceRef,
    RModeGroupInAtomicSWCInstanceRef,
    RModeInAtomicSwcInstanceRef,
    ROperationInAtomicSwcInstanceRef,
    RTriggerInAtomicSwcInstanceRef,
    RVariableInAtomicSwcInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import (
    AssemblySwConnector,
    CompositionSwComponentType,
    DelegationSwConnector,
    PassThroughSwConnector,
    SwComponentPrototype,
    SwConnector,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import ComponentInCompositionInstanceRef, PPortInCompositionInstanceRef, RPortInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import (
    ApplicationArrayElement,
    ApplicationCompositeElementDataPrototype,
    ApplicationRecordElement,
    AutosarDataPrototype,
    DataPrototype,
    ParameterDataPrototype,
    VariableDataPrototype,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import (
    ApplicationArrayDataType,
    ApplicationCompositeDataType,
    ApplicationDataType,
    ApplicationPrimitiveDataType,
    ApplicationRecordDataType,
    AutosarDataType,
    DataTypeMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.EndToEndProtection import EndToEndDescription, EndToEndProtection, EndToEndProtectionSet, EndToEndProtectionVariablePrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ImplicitCommunicationBehavior import ConsistencyNeeds, DataPrototypeGroup, RunnableEntityGroup
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.MeasurementAndCalibration.InterpolationRoutineMappingSet import (
    InterpolationRoutine,
    InterpolationRoutineMapping,
    InterpolationRoutineMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.NvBlockComponent import ModeSwitchEventTriggeredActivity, NvBlockDataMapping, NvBlockDescriptor
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    ApplicationCompositeDataTypeSubElementRef,
    ApplicationError,
    ArgumentDataPrototype,
    ClientServerInterface,
    ClientServerInterfaceMapping,
    ClientServerOperation,
    ClientServerOperationMapping,
    DataInterface,
    DataPrototypeMapping,
    ImplementationDataTypeSubElementRef,
    ModeDeclarationMappingSet,
    ModeInterfaceMapping,
    ModeSwitchInterface,
    NvDataInterface,
    ParameterInterface,
    PortInterface,
    PortInterfaceMappingSet,
    SenderReceiverInterface,
    SubElementMapping,
    SubElementRef,
    TextTableMapping,
    TextTableValuePair,
    TriggerInterface,
    TriggerInterfaceMapping,
    VariableAndParameterInterfaceMapping,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface.InstanceRefs import ApplicationCompositeElementInPortInterfaceInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import RapidPrototypingScenario
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcImplementation import PerInstanceMemorySize, SwcImplementation
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import (
    AsynchronousServerCallPoint,
    InternalTriggeringPoint,
    RunnableEntity,
    RunnableEntityArgument,
    SwcInternalBehavior,
    SynchronousServerCallPoint,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import AutosarParameterRef, AutosarVariableRef, ParameterAccess, VariableAccess
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements.InstanceRefsUsage import ParameterInAtomicSWCTypeInstanceRef, VariableInAtomicSWCTypeInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.IncludedDataTypes import IncludedDataTypeSet
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.InstantiationDataDefProps import InstantiationDataDefProps
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import IncludedModeDeclarationGroupSet, ModeAccessPoint, ModeSwitchPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.PortAPIOptions import PortDefinedArgumentValue
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import (
    AsynchronousServerCallReturnsEvent,
    BackgroundEvent,
    DataReceivedEvent,
    DataReceiveErrorEvent,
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
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServiceMapping import RoleBasedPortAssignment, SwcServiceDependency
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.VariantHandling import VariationPointProxy
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import ClientIdDefinitionSet, CpSoftwareCluster, SwcToEcuMapping, System, SystemMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.BusMirror import BusMirrorChannelMappingCan, BusMirrorChannelMappingFlexray, BusMirrorChannelMappingIp, BusMirrorChannelMappingUserDefined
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
    SenderRecArrayElementMapping,
    SenderRecArrayTypeMapping,
    SenderRecCompositeTypeMapping,
    SenderReceiverCompositeElementToSignalMapping,
    SenderReceiverToSignalGroupMapping,
    SenderReceiverToSignalMapping,
    SenderRecRecordElementMapping,
    SenderRecRecordTypeMapping,
    SequenceCounterMapping,
    SerializationTechnology,
    TriggerToSignalMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DiagnosticConnection import DiagnosticConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.ECUResourceMapping import CommunicationControllerMapping, ECUMapping, HwPortMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.EndToEndProtection import EndToEndProtectionISignalIPdu
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.CddSupport import UserDefinedCluster, UserDefinedCommunicationConnector, UserDefinedCommunicationController, UserDefinedPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import CanFrame, CanFrameTriggering, RxIdentifierRange
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
    AbstractCanCommunicationController,
    AbstractCanCommunicationControllerAttributes,
    CanClusterBusOffRecovery,
    CanCommunicationConnector,
    CanCommunicationController,
    CanControllerConfiguration,
    CanControllerConfigurationRequirements,
    CanControllerFdConfiguration,
    CanControllerFdConfigurationRequirements,
    CanControllerXlConfiguration,
    CanControllerXlConfigurationRequirements,
    CanPhysicalChannel,
    CanXlProps,
    J1939Cluster,
    TtcanCommunicationConnector,
    TtcanCommunicationController,
    TtcanPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.Dds import DdsCpConfig
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetCommunication import SocketConnectionIpduIdentifier
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetFrame import EthernetFrameTriggering, GenericEthernetFrame, Ieee1722TpEthernetFrame, UserDefinedEthernetFrame
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    CouplingElement,
    EthernetCluster,
    EthernetCommunicationConnector,
    EthernetCommunicationController,
    EthernetPhysicalChannel,
    EthernetWakeupSleepOnDatalineConfigSet,
    EthIpProps,
    EthTcpIpIcmpProps,
    EthTcpIpProps,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.IPv6HeaderFilterList import IPv6ExtHeaderFilterSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import SoAdRoutingGroup, SocketConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import (
    ConsumedProvidedServiceInstanceGroup,
    ServiceInstanceCollectionSet,
    SoAdConfig,
    SocketAddress,
    SocketConnectionIpduIdentifierSet,
    SomeipSdClientEventGroupTimingConfig,
    SomeipSdClientServiceInstanceConfig,
    SomeipSdServerEventGroupTimingConfig,
    SomeipSdServerServiceInstanceConfig,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.TcpOptionFilterSet import TcpOptionFilterSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayCommunication import FlexrayAbsolutelyScheduledTiming, FlexrayFrame, FlexrayFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import (
    FlexrayCluster,
    FlexrayCommunicationConnector,
    FlexrayCommunicationController,
    FlexrayFifoConfiguration,
    FlexrayFifoRange,
    FlexrayPhysicalChannel,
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
    LinPhysicalChannel,
    LinSlave,
    LinSlaveConfig,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Multiplatform import DefaultValueElement, FrameMapping, Gateway, IPduMapping, ISignalMapping, TargetIPduRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ttcan.TtcanCommunication import TtcanAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    CommConnectorPort,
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
    PdurIPduGroup,
    PduTriggering,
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
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import (
    AbsoluteTolerance,
    CyclicTiming,
    EventControlledTiming,
    ModeDrivenTransmissionModeCondition,
    RelativeTolerance,
    TimeRangeType,
    TransmissionModeCondition,
    TransmissionModeDeclaration,
    TransmissionModeTiming,
    TriggerIPduSendCondition,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import (
    AbstractCanCluster,
    CanCluster,
    CommunicationCluster,
    CommunicationConnector,
    CommunicationController,
    CommunicationCycle,
    CycleCounter,
    CycleRepetition,
    EcuInstance,
    PhysicalChannel,
    TtcanCluster,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import (
    ComponentInSystemInstanceRef,
    OperationInSystemInstanceRef,
    PortGroupInSystemInstanceRef,
    VariableDataPrototypeInSystemInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import (
    CanNmCluster,
    CanNmClusterCoupling,
    CanNmEcu,
    CanNmNode,
    CanNmRangeConfig,
    FlexrayNmCluster,
    FlexrayNmClusterCoupling,
    FlexrayNmEcu,
    FlexrayNmNode,
    J1939NmCluster,
    J1939NmNode,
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
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.PncMapping import PncMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.RteEventToOsTaskMapping import OsTaskProxy
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SecureCommunication import (
    CryptoEllipticCurveProps,
    CryptoServiceCertificate,
    CryptoServicePrimitive,
    CryptoSignatureScheme,
    IPSecConfigProps,
    MacSecGlobalKayProps,
    MacSecParticipantSet,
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
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SoftwareCluster import CpSoftwareClusterMappingSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import (
    ApplicationPartition,
    ComponentClustering,
    ComponentSeparation,
    EcuPartition,
    EcuResourceEstimation,
    J1939ControllerApplication,
    MappingConstraint,
    SwcToEcuMappingConstraint,
    SwcToImplMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataTransformationSet, E2EProfileCompatibilityProps, TlvDataIdDefinitionSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import (
    CanTpAddress,
    CanTpChannel,
    CanTpConfig,
    CanTpConnection,
    CanTpEcu,
    CanTpNode,
    DoIpTpConfig,
    EthTpConfig,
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
    IEEE1722TpAafConnection,
    IEEE1722TpAcfConnection,
    IEEE1722TpConfig,
    IEEE1722TpCrfConnection,
    IEEE1722TpIidcConnection,
    IEEE1722TpRvfConnection,
    J1939TpConfig,
    J1939TpConnection,
    J1939TpNode,
    LinTpConfig,
    LinTpConnection,
    LinTpNode,
    SomeipTpConfig,
    TpAddress,
    TpConfig,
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
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwBitRepresentation, SwDataDefProps, SwDataDependency, SwPointerTargetProps, SwTextProps, ValueList
from armodel.models.M2.MSR.DataDictionary.DatadictionaryProxies import SwCalprmRefProxy, SwVariableRefProxy
from armodel.models.M2.MSR.DataDictionary.RecordLayout import SwRecordLayout, SwRecordLayoutGroup, SwRecordLayoutV
from armodel.models.M2.MSR.DataDictionary.ServiceProcessTask import SwServiceArg
from armodel.models.M2.MSR.DataDictionary.SystemConstant import SwSystemconst
from armodel.models.M2.MSR.Documentation.Annotation import Annotation
from armodel.models.M2.MSR.Documentation.BlockElements import Caption, Colspec, DocumentationBlock, Entry, Row, Table, Tbody, Tgroup, Url
from armodel.models.M2.MSR.Documentation.BlockElements.Figure import Area, Graphic, LGraphic, Map, MlFigure
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula
from armodel.models.M2.MSR.Documentation.BlockElements.GerneralParameters import GeneralParameter, PrmChar, Prms
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import ARList, DefItem, DefList, IndentSample, Item, LabeledItem, LabeledList, ListEnum
from armodel.models.M2.MSR.Documentation.BlockElements.Note import Note
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import DocumentViewSelectable, Paginateable
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq, Traceable, TraceableTable, TraceableText
from armodel.models.M2.MSR.Documentation.Chapters import Chapter, ChapterContent, ChapterModel, ChapterOrMsrQuery, PredefinedChapter, Topic1, TopicContent, TopicContentOrMsrQuery, TopicOrMsrQuery
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryArg, MsrQueryChapter, MsrQueryP1, MsrQueryProps, MsrQueryResultChapter, MsrQueryResultTopic1, MsrQueryTopic1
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
    MixedContentForUnitNames,
    MixedContentForVerbatim,
    SlParagraph,
    WhitespaceControlled,
)
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageOverviewParagraph, MultiLanguageParagraph, MultiLanguagePlainText, MultiLanguageVerbatim
from armodel.models.M2.MSR.Documentation.TextModel.SingleLanguageData import SingleLanguageLongName, SlOverviewParagraph
from armodel.writer.arxml_writer import VALUE_ACCESS_CLASS_TO_TAG, ARXMLWriter


class BaseARXMLWriterR4x(ARXMLWriter):
    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterR4x:
            raise TypeError("BaseARXMLWriterR4x is an abstract class.")
        super().__init__(options)

    def setShortName(self, parent: ET.Element, name: str) -> ET.Element:
        sub_element = ET.SubElement(parent, "SHORT-NAME")
        sub_element.text = name

        return sub_element

    def setRxIdentifierRange(self, element: ET.Element, key: str, range: Optional[RxIdentifierRange]):
        if range is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, range)
            self.setChildElementOptionalPositiveInteger(child_element, "LOWER-CAN-ID", range.getLowerCanId())
            self.setChildElementOptionalPositiveInteger(child_element, "UPPER-CAN-ID", range.getUpperCanId())

    def writeSds(self, parent: ET.Element, contents: SdgContents):
        for sd in contents.getSds():
            sd_tag = ET.SubElement(parent, "SD")
            self.writeARObject(sd_tag, sd)
            gid = sd.getGID()
            if gid is not None:
                sd_tag.attrib["GID"] = gid.getValue()
            self.writeWhitespaceControlled(sd_tag, sd)
            value = sd.getValue()
            if value is not None:
                sd_tag.text = value.getValue()

    def writeSdgCaption(self, element: ET.Element, sdg: Sdg):
        caption = sdg.getSdgCaption()
        if caption is not None:
            child_element = ET.SubElement(element, "SDG-CAPTION")
            self.writeMultilanguageReferrable(child_element, caption)

    def writeSdgSdxRefs(self, element: ET.Element, contents: SdgContents):
        for ref in contents.getSdxRefs():
            self.setChildElementOptionalRefType(element, "SDX-REF", ref)

    def setSdg(self, element: ET.Element, sdg: Optional[Sdg]):
        if sdg is not None:
            child_element = ET.SubElement(element, "SDG")
            self.writeARObject(child_element, sdg)
            gid = sdg.getGID()
            if gid is not None:
                child_element.attrib["GID"] = gid.getValue()
            self.writeSdgCaption(child_element, sdg)
            contents = sdg.getSdgContentsType()
            if contents is not None:
                for sdg_item in contents.getSdgs():
                    self.setSdg(child_element, sdg_item)
                self.writeSds(child_element, contents)
                self.writeSdfs(child_element, contents)
                self.writeSdgSdxRefs(child_element, contents)
                self.writeSdgSdxfRefs(child_element, contents)

    def writeConditionByFormula(self, element: ET.Element, condition: Optional[ConditionByFormula], key: str = "SW-SYSCOND"):
        if condition is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, condition)
            binding_time = condition.getBindingTime()
            if binding_time is not None:
                child_element.attrib["BINDING-TIME"] = binding_time.getValue()
            text = condition.getMixedString()
            if text is not None:
                child_element.text = text
            if isinstance(condition, SwSystemconstDependentFormula):
                self.writeSwSystemconstDependentFormula(child_element, condition)

    def writeSwSystemconstDependentFormula(self, element: ET.Element, formula: SwSystemconstDependentFormula):
        self.setChildElementOptionalRefType(element, "SYSC-REF", formula.getSyscRef())
        self.setChildElementOptionalRefType(element, "SYSC-STRING-REF", formula.getSyscStringRef())

    def writePostBuildVariantCriterionValueSet(self, element: ET.Element, value_set: PostBuildVariantCriterionValueSet):
        if value_set is not None:
            child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CRITERION-VALUE-SET")
            self.writeIdentifiable(child_element, value_set)
            values = value_set.getPostBuildVariantCriterionValues()
            if len(values) > 0:
                values_tag = ET.SubElement(child_element, "POST-BUILD-VARIANT-CRITERION-VALUES")
                for value in values:
                    self.writePostBuildVariantCriterionValue(values_tag, value)

    def writePostBuildVariantCondition(self, element: ET.Element, condition: PostBuildVariantCondition):
        child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CONDITION")
        self.writeARObject(child_element, condition)
        self.setChildElementOptionalRefType(child_element, "MATCHING-CRITERION-REF", condition.getMatchingCriterionRef())
        self.setChildElementOptionalIntegerValue(child_element, "VALUE", condition.getValue())

    def writePostBuildVariantCriterionValue(self, element: ET.Element, value: PostBuildVariantCriterionValue):
        child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CRITERION-VALUE")
        self.writeARObject(child_element, value)
        self.setChildElementOptionalRefType(child_element, "VARIANT-CRITERION-REF", value.getVariantCriterionRef())
        self.setChildElementOptionalIntegerValue(child_element, "VALUE", value.getValue())
        self.setAnnotations(child_element, value.getAnnotations())

    def writeVariationPoint(self, element: ET.Element, variation_point: Optional[VariationPoint]):
        if variation_point is not None:
            child_element = ET.SubElement(element, "VARIATION-POINT")
            self.writeARObject(child_element, variation_point)
            # XSD sequence (R23-11 AUTOSAR_00052.xsd group AR:VARIATION-POINT, line 130012):
            # SHORT-LABEL, DESC, BLUEPRINT-CONDITION, [FORMAL-BLUEPRINT-CONDITION removed],
            # FORMAL-BLUEPRINT-GENERATOR, SW-SYSCOND, POST-BUILD-VARIANT-CONDITIONS, SDG.
            short_label = variation_point.getShortLabel()
            if short_label is not None:
                label_element = ET.SubElement(child_element, "SHORT-LABEL")
                label_element.text = short_label.getValue()
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", variation_point.getDesc())
            self.writeDocumentationBlock(child_element, "BLUEPRINT-CONDITION", variation_point.getBlueprintCondition())
            self.writeBlueprintGenerator(child_element, variation_point.getFormalBlueprintGenerator())
            self.writeConditionByFormula(child_element, variation_point.getSwSyscond())
            conditions = variation_point.getPostBuildVariantConditions()
            if len(conditions) > 0:
                conditions_element = ET.SubElement(child_element, "POST-BUILD-VARIANT-CONDITIONS")
                for condition in conditions:
                    self.writePostBuildVariantCondition(conditions_element, condition)
            self.setSdg(child_element, variation_point.getSdg())

    def writeVariationPointCapable(self, element: ET.Element, obj):
        if isinstance(obj, VariationPointCapable):
            self.writeVariationPoint(element, obj.getVariationPoint())

    def writeAdminDataSdgs(self, parent: ET.Element, admin_data: AdminData):
        sdgs = admin_data.getSdgs()
        if len(sdgs) > 0:
            sdgs_tag = ET.SubElement(parent, "SDGS")
            for sdg in sdgs:
                self.setSdg(sdgs_tag, sdg)

    def setChildLimitElement(self, element: ET.Element, key: str, limit: Optional[Limit]):
        if limit is not None:
            limit_tag = ET.SubElement(element, key)
            self.writeARType(limit_tag, limit)
            interval_type = limit.getIntervalType()
            if interval_type is not None:
                limit_tag.attrib["INTERVAL-TYPE"] = interval_type.getValue()
            text = limit.getValue()
            if text:
                limit_tag.text = text

    def writeReferrable(self, element: ET.Element, referrable: Referrable):
        self.writeARObject(element, referrable)
        self.setShortName(element, referrable.getShortName())
        if isinstance(referrable, Referrable):
            self.setShortNameFragments(element, referrable.getShortNameFragments())

    def writeTraceableLevel(self, element: ET.Element, traceable: Traceable):
        trace_refs = traceable.getTraceRefs()
        if trace_refs is not None and len(trace_refs) > 0:
            refs_tag = ET.SubElement(element, "TRACE-REFS")
            for trace_ref in trace_refs:
                ref_tag = ET.SubElement(refs_tag, "TRACE-REF")
                base_value = trace_ref.getBase()
                if base_value is not None:
                    ref_tag.attrib["BASE"] = base_value
                dest_value = trace_ref.getDest()
                if dest_value is not None:
                    ref_tag.attrib["DEST"] = dest_value
                ref_tag.text = trace_ref.getValue()

    def writeTraceable(self, element: ET.Element, traceable: Traceable):
        self.writeMultilanguageReferrable(element, traceable)
        self.writeTraceableLevel(element, traceable)

    def setLanguageSpecific(self, element: ET.Element, key: str, specific: LanguageSpecific) -> ET.Element:
        child_element = ET.SubElement(element, key)
        self.writeARObject(child_element, specific)
        l_value = specific.getL()
        if l_value is not None:
            child_element.attrib["L"] = str(l_value)
        child_element.text = specific.getValue()
        return child_element

    def writeWhitespaceControlled(self, element: ET.Element, specific: Union[Sd, WhitespaceControlled]):
        xml_space = specific.getXmlSpace()
        if xml_space is not None:
            element.attrib["{http://www.w3.org/XML/1998/namespace}space"] = xml_space.getValue()

    def setLLongName(self, element: ET.Element, name: LLongName):
        child_element = ET.SubElement(element, "L-4")
        l_value = name.getL()
        if l_value is not None:
            child_element.attrib["L"] = str(l_value)
        child_element.text = name.getValue()
        blueprint_value = name.getBlueprintValue()
        if blueprint_value is not None:
            child_element.attrib["BLUEPRINT-VALUE"] = blueprint_value.getValue()
        self.writeMixedContentForLongName(child_element, name)

    def writeMixedContentForLongName(self, element: ET.Element, content: MixedContentForLongName):
        self.writeARObject(element, content)
        e_value = content.getE()
        if e_value is not None:
            self.setEmphasisText(element, "E", e_value)
        self.setSuperscriptText(element, "SUP", content.getSup())
        self.setSuperscriptText(element, "SUB", content.getSub())
        ie_value = content.getIe()
        if ie_value is not None:
            self.setIndexEntry(element, "IE", ie_value)
        tt_value = content.getTt()
        if tt_value is not None:
            self.setTt(element, "TT", tt_value)

    def setBr(self, element: ET.Element, key: str, br: Optional[Br]):
        if br is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, br)

    def setStd(self, element: ET.Element, key: str, std: Std):
        if std is not None:
            child_element = ET.SubElement(element, key)
            self.writeSingleLanguageReferrable(child_element, std)
            self.setChildElementOptionalString(child_element, "SUBTITLE", std.getSubtitle())
            self.setChildElementOptionalString(child_element, "STATE", std.getState())
            self.setChildElementOptionalDateTime(child_element, "DATE", std.getDate())
            self.setUrl(child_element, "URL", std.getUrl())
            self.setChildElementOptionalString(child_element, "POSITION", std.getPosition())

    def setXdoc(self, element: ET.Element, key: str, xdoc: Xdoc):
        if xdoc is not None:
            child_element = ET.SubElement(element, key)
            self.writeSingleLanguageReferrable(child_element, xdoc)
            self.setChildElementOptionalString(child_element, "NUMBER", xdoc.getNumber())
            self.setChildElementOptionalString(child_element, "STATE", xdoc.getState())
            self.setChildElementOptionalDateTime(child_element, "DATE", xdoc.getDate())
            self.setChildElementOptionalString(child_element, "PUBLISHER", xdoc.getPublisher())
            self.setUrl(child_element, "URL", xdoc.getUrl())
            self.setChildElementOptionalString(child_element, "POSITION", xdoc.getPosition())

    def setXfile(self, element: ET.Element, key: str, xfile: Xfile):
        if xfile is not None:
            child_element = ET.SubElement(element, key)
            self.writeSingleLanguageReferrable(child_element, xfile)
            self.setUrl(child_element, "URL", xfile.getUrl())
            self.setChildElementOptionalString(child_element, "TOOL", xfile.getTool())
            self.setChildElementOptionalString(child_element, "TOOL-VERSION", xfile.getToolVersion())

    def setXrefTarget(self, element: ET.Element, key: str, target: Optional[XrefTarget]):
        if target is not None:
            child_element = ET.SubElement(element, key)
            self.writeSingleLanguageReferrable(child_element, target)

    def setXref(self, element: ET.Element, key: str, xref: Optional[Xref]):
        if xref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, xref)
            label1_value = xref.getLabel1()
            if label1_value is not None:
                self.setSingleLanguageLongName(child_element, "LABEL-1", label1_value)
            self.setChildElementOptionalRefType(child_element, "REFERRABLE-REF", xref.getReferrableRef())
            resolutionPolicy_value = xref.getResolutionPolicy()
            if resolutionPolicy_value is not None:
                child_element.attrib["RESOLUTION-POLICY"] = resolutionPolicy_value.getValue()
            showContent_value = xref.getShowContent()
            if showContent_value is not None:
                child_element.attrib["SHOW-CONTENT"] = showContent_value.getValue()
            showResourceAliasName_value = xref.getShowResourceAliasName()
            if showResourceAliasName_value is not None:
                child_element.attrib["SHOW-RESOURCE-ALIAS-NAME"] = showResourceAliasName_value.getValue()
            showResourceCategory_value = xref.getShowResourceCategory()
            if showResourceCategory_value is not None:
                child_element.attrib["SHOW-RESOURCE-CATEGORY"] = showResourceCategory_value.getValue()
            showResourceLongName_value = xref.getShowResourceLongName()
            if showResourceLongName_value is not None:
                child_element.attrib["SHOW-RESOURCE-LONG-NAME"] = showResourceLongName_value.getValue()
            showResourceNumber_value = xref.getShowResourceNumber()
            if showResourceNumber_value is not None:
                child_element.attrib["SHOW-RESOURCE-NUMBER"] = showResourceNumber_value.getValue()
            showResourcePage_value = xref.getShowResourcePage()
            if showResourcePage_value is not None:
                child_element.attrib["SHOW-RESOURCE-PAGE"] = showResourcePage_value.getValue()
            showResourceShortName_value = xref.getShowResourceShortName()
            if showResourceShortName_value is not None:
                child_element.attrib["SHOW-RESOURCE-SHORT-NAME"] = showResourceShortName_value.getValue()
            showResourceType_value = xref.getShowResourceType()
            if showResourceType_value is not None:
                child_element.attrib["SHOW-RESOURCE-TYPE"] = showResourceType_value.getValue()
            showSee_value = xref.getShowSee()
            if showSee_value is not None:
                child_element.attrib["SHOW-SEE"] = showSee_value.getValue()

    def writeMixedContentForParagraph(self, element: ET.Element, content):
        self.setBr(element, "BR", content.getBr())
        ft_value = content.getFt()
        if ft_value is not None:
            footnote = ET.SubElement(element, "FT")
            self.writeSlParagraphContent(footnote, ft_value)
        e_value = content.getE()
        if e_value is not None:
            self.setEmphasisText(element, "E", e_value)
        ie_value = content.getIe()
        if ie_value is not None:
            self.setIndexEntry(element, "IE", ie_value)
        std_value = content.getStd()
        if std_value is not None:
            self.setStd(element, "STD", std_value)
        self.setSuperscriptText(element, "SUP", content.getSup())
        self.setSuperscriptText(element, "SUB", content.getSub())
        self.setChildElementOptionalRefType(element, "TRACE-REF", content.getTraceRef())
        tt_value = content.getTt()
        if tt_value is not None:
            self.setTt(element, "TT", tt_value)
        xdoc_value = content.getXdoc()
        if xdoc_value is not None:
            self.setXdoc(element, "XDOC", xdoc_value)
        xfile_value = content.getXfile()
        if xfile_value is not None:
            self.setXfile(element, "XFILE", xfile_value)
        xref_value = content.getXref()
        if xref_value is not None:
            self.setXref(element, "XREF", xref_value)
        xrefTarget_value = content.getXrefTarget()
        if xrefTarget_value is not None:
            self.setXrefTarget(element, "XREF-TARGET", xrefTarget_value)

    def writeSlParagraphContent(self, element: ET.Element, paragraph: SlParagraph):
        self.writeARObject(element, paragraph)
        self.writeMixedContentForParagraph(element, paragraph)
        element.text = paragraph.getValue()
        l_value = paragraph.getL()
        if l_value is not None:
            element.attrib["L"] = str(l_value)

    def setSingleLanguageLongName(self, element: ET.Element, key: str, name: Optional[SingleLanguageLongName]):
        if name is not None:
            child_element = ET.SubElement(element, key)
            self.writeMixedStringText(child_element, name)
            self.writeMixedContentForLongName(child_element, name)

    def writeMixedContentForUnitNames(self, element: ET.Element, content: MixedContentForUnitNames):
        self.writeARObject(element, content)
        self.setSuperscriptText(element, "SUP", content.getSup())
        self.setSuperscriptText(element, "SUB", content.getSub())

    def writeMixedContentForOverviewParagraph(self, element: ET.Element, content: MixedContentForOverviewParagraph):
        self.setBr(element, "BR", content.getBr())
        ft_value = content.getFt()
        if ft_value is not None:
            footnote = ET.SubElement(element, "FT")
            self.writeSlOverviewParagraphContent(footnote, ft_value)
        e_value = content.getE()
        if e_value is not None:
            self.setEmphasisText(element, "E", e_value)
        ie_value = content.getIe()
        if ie_value is not None:
            self.setIndexEntry(element, "IE", ie_value)
        self.setSuperscriptText(element, "SUP", content.getSup())
        self.setSuperscriptText(element, "SUB", content.getSub())
        self.setChildElementOptionalRefType(element, "TRACE-REF", cast(RefType, content.getTraceRef()))
        tt_value = content.getTt()
        if tt_value is not None:
            self.setTt(element, "TT", tt_value)
        xref_value = content.getXref()
        if xref_value is not None:
            self.setXref(element, "XREF", xref_value)
        xrefTarget_value = content.getXrefTarget()
        if xrefTarget_value is not None:
            self.setXrefTarget(element, "XREF-TARGET", xrefTarget_value)

    def writeSlOverviewParagraphContent(self, element: ET.Element, paragraph: Optional[SlOverviewParagraph]):
        if paragraph is not None:
            self.writeARObject(element, paragraph)
            self.writeMixedContentForOverviewParagraph(element, paragraph)
            element.text = paragraph.getMixedString()
            l_value = paragraph.getL()
            if l_value is not None:
                element.attrib["L"] = str(l_value)

    def writeMixedContentForVerbatim(self, element: ET.Element, content: MixedContentForVerbatim):
        self.setBr(element, "BR", content.getBr())
        e_value = content.getE()
        if e_value is not None:
            self.setEmphasisText(element, "E", e_value)
        tt_value = content.getTt()
        if tt_value is not None:
            self.setTt(element, "TT", tt_value)
        xref_value = content.getXref()
        if xref_value is not None:
            self.setXref(element, "XREF", xref_value)

    def setSingleLanguageUnitNames(self, element: ET.Element, key: str, name: Optional[SingleLanguageUnitNames]):
        if name is not None:
            child_element = ET.SubElement(element, key)
            self.writeMixedStringText(child_element, name)
            self.writeMixedContentForUnitNames(child_element, name)

    def setSuperscriptText(self, element: ET.Element, key: str, value: Optional[Superscript]):
        # SUP/SUB are SUPSCRIPT child elements in the R23-11 XSD (MIXED-CONTENT-FOR-LONG-NAME,
        # MIXED-CONTENT-FOR-PARAGRAPH and EMPHASIS-TEXT all declare them as elements, not
        # attributes). SUPSCRIPT carries no attributes, so the element is text-only.
        if value is not None:
            child_element = ET.SubElement(element, key)
            child_element.text = value.getValue()

    def setEmphasisText(self, element: ET.Element, key: str, emphasis: Optional[EmphasisText]):
        if emphasis is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, emphasis)
            color_value = emphasis.getColor()
            if color_value is not None:
                child_element.attrib["COLOR"] = color_value.getValue()
            font_value = emphasis.getFont()
            if font_value is not None:
                child_element.attrib["FONT"] = font_value.getValue()
            type_value = emphasis.getType()
            if type_value is not None:
                child_element.attrib["TYPE"] = type_value.getValue()
            self.setSuperscriptText(child_element, "SUP", emphasis.getSup())
            self.setSuperscriptText(child_element, "SUB", emphasis.getSub())
            emphasis_value = emphasis.getValue()
            child_element.text = emphasis_value.getValue() if emphasis_value is not None else None
            tt_value = emphasis.getTt()
            if tt_value is not None:
                self.setTt(child_element, "TT", tt_value)

    def setIndexEntry(self, element: ET.Element, key: str, index_entry: Optional[IndexEntry]):
        if index_entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, index_entry)
            self.setSuperscriptText(child_element, "SUP", index_entry.getSup())
            self.setSuperscriptText(child_element, "SUB", index_entry.getSub())
            index_value = index_entry.getValue()
            child_element.text = index_value.getValue() if index_value is not None else None

    def setTt(self, element: ET.Element, key: str, tt: Optional[Tt]):
        if tt is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, tt)
            type_value = tt.getType()
            if type_value is not None:
                child_element.attrib["TYPE"] = type_value.getValue()
            texRender_value = tt.getTexRender()
            if texRender_value is not None:
                child_element.attrib["TEX-RENDER"] = texRender_value.getValue()
            term = tt.getTerm()
            child_element.text = term.getValue() if term is not None else None

    def setMultiLongName(self, element: ET.Element, key: str, long_name: Optional[MultilanguageLongName]):
        if long_name is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, long_name)
            for l4 in long_name.getL4s():
                self.setLLongName(child_element, l4)

    def setLOverviewParagraph(self, element: ET.Element, name: LOverviewParagraph):
        child_element = self.setLanguageSpecific(element, "L-2", name)
        blueprintValue_value = name.getBlueprintValue()
        if blueprintValue_value is not None:
            child_element.attrib["BLUEPRINT-VALUE"] = blueprintValue_value.getValue()
        self.writeMixedContentForOverviewParagraph(child_element, name)

    def setMultiLanguageOverviewParagraph(self, element: ET.Element, key: str, paragraph: Optional[MultiLanguageOverviewParagraph]):
        if paragraph is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, paragraph)
            for l2 in paragraph.getL2s():
                self.setLOverviewParagraph(child_element, l2)

    def writeMultilanguageReferrable(self, element: ET.Element, referrable: MultilanguageReferrable):
        self.writeReferrable(element, referrable)
        longName_value = referrable.getLongName()
        if longName_value is not None:
            self.setMultiLongName(element, "LONG-NAME", longName_value)

    def writeSingleLanguageReferrable(self, element: ET.Element, referrable: SingleLanguageReferrable):
        self.writeReferrable(element, referrable)
        longName1_value = referrable.getLongName1()
        if longName1_value is not None:
            self.setSingleLanguageLongName(element, "LONG-NAME-1", longName1_value)

    def setCaption(self, element: ET.Element, key: str, caption: Optional[Caption]):
        if caption is not None:
            child_element = ET.SubElement(element, key)
            self.writeMultilanguageReferrable(child_element, caption)
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", caption.getDesc())

    def setLPlainText(self, element: ET.Element, text: LPlainText):
        child_element = self.setLanguageSpecific(element, "L-10", text)
        self.writeWhitespaceControlled(child_element, text)

    def setMultiLanguagePlainText(self, element: ET.Element, key: str, paragraph: Optional[MultiLanguagePlainText]):
        if paragraph is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, paragraph)
            for l10 in paragraph.getL10s():
                self.setLPlainText(child_element, l10)

    def writeModification(self, element: ET.Element, modification: Modification):
        if modification is not None:
            child_element = ET.SubElement(element, "MODIFICATION")
            self.setMultiLanguageOverviewParagraph(child_element, "CHANGE", modification.getChange())
            self.setMultiLanguageOverviewParagraph(child_element, "REASON", modification.getReason())

    def writeDocRevisionModifications(self, element: ET.Element, revision: DocRevision):
        modifications = revision.getModifications()
        if len(modifications) > 0:
            child_element = ET.SubElement(element, "MODIFICATIONS")
            for modification in modifications:
                if isinstance(modification, Modification):
                    self.writeModification(child_element, modification)
                else:
                    self.notImplemented("Unsupported Modification <%s>" % type(modification))

    def writeDocRevision(self, element: ET.Element, revision: DocRevision):
        if revision is not None:
            child_element = ET.SubElement(element, "DOC-REVISION")
            # self.setChildElementOptionalDateTime(child_element, "DATE", revision.getDate())
            # self.setChildElementOptionalLiteral(child_element, "ISSUED-BY", revision.getIssuedBy())
            self.setChildElementOptionalRevisionLabelString(child_element, "REVISION-LABEL", revision.getRevisionLabel())
            self.setChildElementOptionalRevisionLabelString(child_element, "REVISION-LABEL-P-1", revision.getRevisionLabelP1())
            self.setChildElementOptionalRevisionLabelString(child_element, "REVISION-LABEL-P-2", revision.getRevisionLabelP2())
            self.setChildElementOptionalLiteral(child_element, "STATE", revision.getState())
            self.setChildElementOptionalLiteral(child_element, "ISSUED-BY", revision.getIssuedBy())
            self.setChildElementOptionalDateTime(child_element, "DATE", revision.getDate())
            self.writeDocRevisionModifications(child_element, revision)

    def writeAdminDataDocRevisions(self, element: ET.Element, admin_data: AdminData):
        revisions = admin_data.getDocRevisions()
        if len(revisions) > 0:
            child_element = ET.SubElement(element, "DOC-REVISIONS")
            for revision in revisions:
                if isinstance(revision, DocRevision):
                    self.writeDocRevision(child_element, revision)
                else:
                    self.notImplemented("Unsupported DocRevision <%s>" % type(revision))

    def setAdminData(self, element: ET.Element, admin_data: Optional[AdminData]):
        if admin_data is not None:
            self.logger.debug("Write AdminData")
            child_element = ET.SubElement(element, "ADMIN-DATA")
            self.writeARObject(child_element, admin_data)
            self.setChildElementOptionalLiteral(child_element, "LANGUAGE", admin_data.getLanguage())
            self.setMultiLanguagePlainText(child_element, "USED-LANGUAGES", admin_data.getUsedLanguages())
            self.writeAdminDataDocRevisions(child_element, admin_data)
            self.writeAdminDataSdgs(child_element, admin_data)

    def writeIdentifiableLevel(self, element: ET.Element, identifiable: Identifiable, write_variation_point: bool = True):
        # Emitted after the S/T attributes (written by writeARObject at the
        # bottom of the chain) to keep the historical attribute order S, T, UUID.
        uuid_value = identifiable.getUuid()
        if uuid_value is not None:
            element.attrib["UUID"] = uuid_value.getValue()
        self.setMultiLanguageOverviewParagraph(element, "DESC", identifiable.getDesc())
        self.setChildElementOptionalCategoryString(element, "CATEGORY", identifiable.getCategory())
        self.setAdminData(element, identifiable.getAdminData())
        self.writeDocumentationBlock(element, "INTRODUCTION", identifiable.getIntroduction())
        self.setAnnotations(element, identifiable.getAnnotations())
        if write_variation_point and isinstance(identifiable, VariationPointCapable):
            self.writeVariationPoint(element, identifiable.getVariationPoint())

    def writeIdentifiable(self, element: ET.Element, identifiable: Identifiable, write_variation_point: bool = True):
        self.writeMultilanguageReferrable(element, identifiable)
        self.writeIdentifiableLevel(element, identifiable, write_variation_point=write_variation_point)

    def writeARElement(self, parent: ET.Element, ar_element: ARElement):
        self.writeIdentifiable(parent, ar_element)

    def writeTransmissionAcknowledgementRequest(self, element: ET.Element, acknowledge: Optional[TransmissionAcknowledgementRequest]):
        if acknowledge is not None:
            child_element = ET.SubElement(element, "TRANSMISSION-ACKNOWLEDGE")
            self.writeARObject(child_element, acknowledge)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", acknowledge.getTimeout())

    def writeSenderComSpec(self, element: ET.Element, com_spec: SenderComSpec):
        self.writeARObject(element, com_spec)
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            child_element = ET.SubElement(element, "COMPOSITE-NETWORK-REPRESENTATIONS")
            for representation in representations:
                self.writeCompositeNetworkRepresentation(child_element, representation)
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        self.setChildElementOptionalEnumValue(element, "HANDLE-OUT-OF-RANGE", com_spec.getHandleOutOfRange())
        self.setSwDataDefProps(element, "NETWORK-REPRESENTATION", com_spec.getNetworkRepresentation())
        self.writeTransmissionAcknowledgementRequest(element, com_spec.getTransmissionAcknowledge())
        self.writeTransmissionComSpecProps(element, com_spec.getTransmissionProps())
        self.setChildElementOptionalBooleanValue(element, "USES-END-TO-END-PROTECTION", com_spec.getUsesEndToEndProtection())

    def writeNonqueuedSenderComSpec(self, element: ET.Element, com_spec: NonqueuedSenderComSpec):
        child_element = ET.SubElement(element, "NONQUEUED-SENDER-COM-SPEC")
        self.writeSenderComSpec(child_element, com_spec)
        self.setDataFilter(child_element, "DATA-FILTER", com_spec.getDataFilter())
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())

    def writeServerComSpecTransformationComSpecProps(self, element: ET.Element, com_spec: ServerComSpec):
        self.writeTransformationComSpecPropss(element, com_spec.getTransformationComSpecProps())

    def writeServerComSpec(self, element: ET.Element, com_spec: ServerComSpec):
        child_element = ET.SubElement(element, "SERVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", com_spec.getOperationRef())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))
        self.writeServerComSpecTransformationComSpecProps(child_element, com_spec)

    def writeQueuedSenderComSpec(self, element: ET.Element, com_spec: QueuedSenderComSpec):
        child_element = ET.SubElement(element, "QUEUED-SENDER-COM-SPEC")
        self.writeSenderComSpec(child_element, com_spec)

    def setModeSwitchedAckRequest(self, element: ET.Element, key: str, request: Optional[ModeSwitchedAckRequest]):
        if request is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, request)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", request.getTimeout())

    def writeModeSwitchSenderComSpec(self, element: ET.Element, com_spec: ModeSwitchSenderComSpec):
        child_element = ET.SubElement(element, "MODE-SWITCH-SENDER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", com_spec.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", com_spec.getModeGroupRef())
        self.setModeSwitchedAckRequest(child_element, "MODE-SWITCHED-ACK", com_spec.getModeSwitchedAck())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))

    def writeNvProvideComSpec(self, com_specs_tag: ET.Element, com_spec: NvProvideComSpec):
        if com_spec is not None:
            child_element = ET.SubElement(com_specs_tag, "NV-PROVIDE-COM-SPEC")
            self.writeARObject(child_element, com_spec)
            self.setChildValueSpecification(child_element, "RAM-BLOCK-INIT-VALUE", com_spec.getRamBlockInitValue())
            self.setChildValueSpecification(child_element, "ROM-BLOCK-INIT-VALUE", com_spec.getRomBlockInitValue())
            self.setChildElementOptionalRefType(child_element, "VARIABLE-REF", com_spec.getVariableRef())

    def writePPortComSpec(self, com_specs_tag: ET.Element, com_spec: PPortComSpec):
        if isinstance(com_spec, NonqueuedSenderComSpec):
            self.writeNonqueuedSenderComSpec(com_specs_tag, com_spec)
        elif isinstance(com_spec, ServerComSpec):
            self.writeServerComSpec(com_specs_tag, com_spec)
        elif isinstance(com_spec, QueuedSenderComSpec):
            self.writeQueuedSenderComSpec(com_specs_tag, com_spec)
        elif isinstance(com_spec, ModeSwitchSenderComSpec):
            self.writeModeSwitchSenderComSpec(com_specs_tag, com_spec)
        elif isinstance(com_spec, NvProvideComSpec):
            self.writeNvProvideComSpec(com_specs_tag, com_spec)
        elif isinstance(com_spec, ParameterProvideComSpec):
            self.writeParameterProvideComSpec(com_specs_tag, com_spec)
        else:
            self.notImplemented("Unsupported PPortComSpec %s" % type(com_spec))

    def setApplicationCompositeElementInPortInterfaceInstanceRef(self, element: ET.Element, key: str, iref: Optional[ApplicationCompositeElementInPortInterfaceInstanceRef]):  # noqa E501
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
            for ref in iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())
        return iref

    def writeReceiverComSpec(self, element: ET.Element, com_spec: ReceiverComSpec):
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            child_element = ET.SubElement(element, "COMPOSITE-NETWORK-REPRESENTATIONS")
            for representation in representations:
                self.writeCompositeNetworkRepresentation(child_element, representation)
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        self.setChildElementOptionalEnumValue(element, "HANDLE-OUT-OF-RANGE", com_spec.getHandleOutOfRange())
        self.setChildElementOptionalLiteral(element, "HANDLE-OUT-OF-RANGE-STATUS", com_spec.getHandleOutOfRangeStatus())
        self.setChildElementOptionalPositiveInteger(element, "MAX-DELTA-COUNTER-INIT", cast(Integer, com_spec.getMaxDeltaCounterInit()))
        self.setChildElementOptionalPositiveInteger(element, "MAX-NO-NEW-OR-REPEATED-DATA", cast(Integer, com_spec.getMaxNoNewOrRepeatedData()))
        self.setSwDataDefProps(element, "NETWORK-REPRESENTATION", com_spec.getNetworkRepresentation())
        self.writeReceptionComSpecProps(element, "RECEPTION-PROPS", com_spec.getReceptionProps())
        self.writeReceiverReplaceWith(element, "REPLACE-WITH", com_spec.getReplaceWith())
        self.setChildElementOptionalPositiveInteger(element, "SYNC-COUNTER-INIT", com_spec.getSyncCounterInit())
        self.writeTransformationComSpecPropss(element, com_spec.getTransformationComSpecProps())
        self.setChildElementOptionalBooleanValue(element, "USES-END-TO-END-PROTECTION", com_spec.getUsesEndToEndProtection())

    def writeReceptionComSpecProps(self, element: ET.Element, key: str, props: Optional[ReceptionComSpecProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            self.setChildElementOptionalTimeValue(child_element, "DATA-UPDATE-PERIOD", props.getDataUpdatePeriod())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", props.getTimeout())

    def writeReceiverReplaceWith(self, element: ET.Element, key: str, access: Optional[VariableAccess]):
        if access is not None:
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, access)
            self.setAutosarVariableRef(child_element, "ACCESSED-VARIABLE", access.getAccessedVariable())
            scope = access.getScope()
            if scope is not None:
                scope_element = ET.SubElement(child_element, "SCOPE")
                scope_element.text = scope.getValue()

    def setSwValues(self, element: ET.Element, key: str, sw_values: Optional[SwValues]):
        if sw_values is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, sw_values)
            for vf in sw_values.getVfs():
                self.setChildElementOptionalNumericalValue(child_element, "VF", vf)
            self.setChildElementOptionalVerbatimString(child_element, "VT", sw_values.getVt())
            for v in sw_values.getVs():
                self.setChildElementOptionalNumericalValue(child_element, "V", v)
            self.setValueGroup(child_element, "VG", sw_values.getVg())
            for vtf in sw_values.getVtfs():
                self.writeNumericalOrText(child_element, "VTF", vtf)

    def setValueGroup(self, element: ET.Element, key: str, value_group: Optional[ValueGroup]):
        if value_group is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, value_group)
            self.setMultiLongName(child_element, "LABEL", value_group.getLabel())
            contents = value_group.getVgContents()
            if contents is not None:
                for vf in contents.getVfs():
                    self.setChildElementOptionalNumericalValue(child_element, "VF", vf)
                self.setChildElementOptionalVerbatimString(child_element, "VT", contents.getVt())
                for v in contents.getVs():
                    self.setChildElementOptionalNumericalValue(child_element, "V", v)
                self.setValueGroup(child_element, "VG", contents.getVg())
                for vtf in contents.getVtfs():
                    self.writeNumericalOrText(child_element, "VTF", vtf)

    def setValueList(self, element: ET.Element, key: str, value_list: Optional[ValueList]):
        if value_list is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, value_list)
            for vf in value_list.getVfs():
                self.setChildElementOptionalNumericalValue(child_element, "VF", vf)
            self.setChildElementOptionalNumerical(child_element, "V", value_list.getV())

    def writeSwValueCont(self, element: ET.Element, cont: Optional[SwValueCont]):
        if cont is not None:
            child_element = ET.SubElement(element, "SW-VALUE-CONT")
            self.writeARObject(child_element, cont)
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", cont.unitRef)
            self.setSingleLanguageUnitNames(child_element, "UNIT-DISPLAY-NAME", cont.unitDisplayName)
            self.setValueList(child_element, "SW-ARRAYSIZE", cont.swArraysize)
            self.setSwValues(child_element, "SW-VALUES-PHYS", cont.swValuesPhys)

    def writeValueSpecification(self, element: ET.Element, value_spec: ValueSpecification):
        if value_spec is not None:
            self.writeARObject(element, value_spec)
            self.setChildElementOptionalLiteral(element, "SHORT-LABEL", value_spec.getShortLabel())
            self.writeVariationPointCapable(element, value_spec)

    def writeTextValueSpecification(self, element: ET.Element, value_spec: TextValueSpecification):
        if value_spec is not None:
            value_spec_tag = ET.SubElement(element, "TEXT-VALUE-SPECIFICATION")
            self.writeValueSpecification(value_spec_tag, value_spec)
            self.setChildElementOptionalLiteral(value_spec_tag, "VALUE", value_spec.getValue())

    def writeNumericalValueSpecification(self, element: ET.Element, value_spec: NumericalValueSpecification):
        if value_spec is not None:
            value_spec_tag = ET.SubElement(element, "NUMERICAL-VALUE-SPECIFICATION")
            self.writeValueSpecification(value_spec_tag, value_spec)
            self.setChildElementOptionalNumericalValue(value_spec_tag, "VALUE", value_spec.getValue())

    def writeArrayValueSpecification(self, element: ET.Element, value_spec: ArrayValueSpecification):
        value_spec_tag = ET.SubElement(element, "ARRAY-VALUE-SPECIFICATION")
        self.writeValueSpecification(value_spec_tag, value_spec)
        sub_elements = value_spec.getElements()
        if len(sub_elements) > 0:
            elements_tag = ET.SubElement(value_spec_tag, "ELEMENTS")
            for sub_element in sub_elements:
                if isinstance(sub_element, NumericalValueSpecification):
                    self.writeNumericalValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ApplicationValueSpecification):
                    self.writeApplicationValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ApplicationRuleBasedValueSpecification):
                    self.writeApplicationRuleBasedValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, CompositeRuleBasedValueSpecification):
                    self.writeCompositeRuleBasedValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, NumericalRuleBasedValueSpecification):
                    self.writeNumericalRuleBasedValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, TextValueSpecification):
                    self.writeTextValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ConstantReference):
                    self.setConstantReference(elements_tag, sub_element)
                elif isinstance(sub_element, ArrayValueSpecification):
                    self.writeArrayValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, RecordValueSpecification):
                    self.writeRecordValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, ReferenceValueSpecification):
                    self.writeReferenceValueSpecification(elements_tag, sub_element)
                elif isinstance(sub_element, NotAvailableValueSpecification):
                    self.writeNotAvailableValueSpecification(elements_tag, sub_element)
                else:
                    self.notImplemented("Unsupported element type of <%s> of ArrayValueSpecification" % type(sub_element))
        self.setChildElementOptionalPositiveInteger(value_spec_tag, "INTENDED-PARTIAL-INITIALIZATION-COUNT", cast(Integer, value_spec.getIntendedPartialInitializationCount()))

    def setConstantReference(self, element: ET.Element, value_spec: ConstantReference):
        value_spec_tag = ET.SubElement(element, "CONSTANT-REFERENCE")
        self.writeValueSpecification(value_spec_tag, value_spec)
        self.setChildElementOptionalRefType(value_spec_tag, "CONSTANT-REF", value_spec.getConstantRef())

    def writeReferenceValueSpecification(self, element: ET.Element, value_spec: ReferenceValueSpecification):
        if value_spec is not None:
            value_spec_tag = ET.SubElement(element, "REFERENCE-VALUE-SPECIFICATION")
            self.writeValueSpecification(value_spec_tag, value_spec)
            self.setChildElementOptionalRefType(value_spec_tag, "REFERENCE-VALUE-REF", value_spec.getReferenceValueRef())

    def writeConstantSpecificationMapping(self, element: ET.Element, mapping: ConstantSpecificationMapping):
        if mapping is not None:
            mapping_tag = ET.SubElement(element, "CONSTANT-SPECIFICATION-MAPPING")
            self.writeARObject(mapping_tag, mapping)
            self.setChildElementOptionalRefType(mapping_tag, "APPL-CONSTANT-REF", mapping.getApplConstantRef())
            self.setChildElementOptionalRefType(mapping_tag, "IMPL-CONSTANT-REF", mapping.getImplConstantRef())

    def setChildValueSpecification(self, element: ET.Element, key: str, value_spec: Optional[ValueSpecification]):
        if value_spec is not None:
            child_element = ET.SubElement(element, key)
            if isinstance(value_spec, ApplicationValueSpecification):
                self.writeApplicationValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, ApplicationRuleBasedValueSpecification):
                self.writeApplicationRuleBasedValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, CompositeRuleBasedValueSpecification):
                self.writeCompositeRuleBasedValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, NumericalRuleBasedValueSpecification):
                self.writeNumericalRuleBasedValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, TextValueSpecification):
                self.writeTextValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, ConstantReference):
                self.setConstantReference(child_element, value_spec)
            elif isinstance(value_spec, ReferenceValueSpecification):
                self.writeReferenceValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, NotAvailableValueSpecification):
                self.writeNotAvailableValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, NumericalValueSpecification):
                self.writeNumericalValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, ArrayValueSpecification):
                self.writeArrayValueSpecification(child_element, value_spec)
            elif isinstance(value_spec, RecordValueSpecification):
                self.writeRecordValueSpecification(child_element, value_spec)
            else:
                self.notImplemented("Unsupported ValueSpecification %s" % type(value_spec))

    def writeNonqueuedReceiverComSpec(self, element: ET.Element, com_spec: NonqueuedReceiverComSpec):
        child_element = ET.SubElement(element, "NONQUEUED-RECEIVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.writeReceiverComSpec(child_element, com_spec)
        self.setChildElementOptionalTimeValue(child_element, "ALIVE-TIMEOUT", com_spec.getAliveTimeout())
        self.setChildElementOptionalBooleanValue(child_element, "ENABLE-UPDATE", com_spec.getEnableUpdate())
        self.setDataFilter(child_element, "FILTER", com_spec.getFilter())
        self.setChildElementOptionalBooleanValue(child_element, "HANDLE-DATA-STATUS", com_spec.getHandleDataStatus())
        self.setChildElementOptionalBooleanValue(child_element, "HANDLE-NEVER-RECEIVED", com_spec.getHandleNeverReceived())
        self.setChildElementOptionalEnumValue(child_element, "HANDLE-TIMEOUT-TYPE", com_spec.getHandleTimeoutType())
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())
        self.setChildValueSpecification(child_element, "TIMEOUT-SUBSTITUTION-VALUE", com_spec.getTimeoutSubstitutionValue())

    def writeQueuedReceiverComSpec(self, element: ET.Element, com_spec: QueuedReceiverComSpec):
        child_element = ET.SubElement(element, "QUEUED-RECEIVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.writeReceiverComSpec(child_element, com_spec)
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))

    def writeClientComSpec(self, element: ET.Element, com_spec: ClientComSpec):
        self.logger.debug("writeClientComSpec")
        child_element = ET.SubElement(element, "CLIENT-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalTimeValue(child_element, "END-TO-END-CALL-RESPONSE-TIMEOUT", com_spec.getEndToEndCallResponseTimeout())
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", com_spec.getOperationRef())
        self.writeTransformationComSpecPropss(child_element, com_spec.getTransformationComSpecProps())

    def writeParameterProvideComSpec(self, element: ET.Element, com_spec: ParameterProvideComSpec):
        self.logger.debug("writeParameterProvideComSpec")
        child_element = ET.SubElement(element, "PARAMETER-PROVIDE-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())
        self.setChildElementOptionalRefType(child_element, "PARAMETER-REF", com_spec.getParameterRef())

    def writeParameterRequireComSpec(self, element: ET.Element, com_spec: ParameterRequireComSpec):
        self.logger.debug("writeParameterRequireComSpec")
        child_element = ET.SubElement(element, "PARAMETER-REQUIRE-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())
        self.setChildElementOptionalRefType(child_element, "PARAMETER-REF", com_spec.getParameterRef())

    def writeNvRequireComSpec(self, element: ET.Element, com_spec: NvRequireComSpec):
        self.logger.debug("writeNvRequireComSpec")
        child_element = ET.SubElement(element, "NV-REQUIRE-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())
        self.setChildElementOptionalRefType(child_element, "VARIABLE-REF", com_spec.getVariableRef())

    def setModeSwitchReceiverComSpec(self, element: ET.Element, com_spec: ModeSwitchReceiverComSpec):
        self.logger.debug("writeModeSwitchReceiverComSpec")
        child_element = ET.SubElement(element, "MODE-SWITCH-RECEIVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", com_spec.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", com_spec.getModeGroupRef())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-ASYNCHRONOUS-MODE-SWITCH", com_spec.getSupportsAsynchronousModeSwitch())

    def writeRPortComSpec(self, element: ET.Element, com_spec: RPortComSpec):
        if isinstance(com_spec, NonqueuedReceiverComSpec):
            self.writeNonqueuedReceiverComSpec(element, com_spec)
        elif isinstance(com_spec, QueuedReceiverComSpec):
            self.writeQueuedReceiverComSpec(element, com_spec)
        elif isinstance(com_spec, ClientComSpec):
            self.writeClientComSpec(element, com_spec)
        elif isinstance(com_spec, ModeSwitchReceiverComSpec):
            self.setModeSwitchReceiverComSpec(element, com_spec)
        elif isinstance(com_spec, ParameterRequireComSpec):
            self.writeParameterRequireComSpec(element, com_spec)
        elif isinstance(com_spec, NvRequireComSpec):
            self.writeNvRequireComSpec(element, com_spec)
        else:
            raise ValueError("Unsupported RPortComSpec %s" % type(com_spec))

    def setAbstractProvidedPortPrototype(self, element: ET.Element, prototype: AbstractProvidedPortPrototype):
        com_specs = prototype.getProvidedComSpecs()
        if len(com_specs):
            com_specs_tag = ET.SubElement(element, "PROVIDED-COM-SPECS")
            for com_spec in com_specs:
                self.writePPortComSpec(com_specs_tag, com_spec)

    def writePPortPrototype(self, ports_tag: ET.Element, prototype: PPortPrototype):
        prototype_tag = ET.SubElement(ports_tag, "P-PORT-PROTOTYPE")

        self.writeIdentifiable(prototype_tag, prototype)
        self.logger.debug("write PPortPrototype %s" % prototype.getShortName())
        self.setAbstractProvidedPortPrototype(prototype_tag, prototype)
        self.setChildElementOptionalRefType(prototype_tag, "PROVIDED-INTERFACE-TREF", prototype.getProvidedInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def setAbstractRequiredPortPrototype(self, element: ET.Element, prototype: AbstractRequiredPortPrototype):
        com_specs = prototype.getRequiredComSpecs()
        if len(com_specs) > 0:
            com_specs_tag = ET.SubElement(element, "REQUIRED-COM-SPECS")
            for com_spec in com_specs:
                self.writeRPortComSpec(com_specs_tag, com_spec)

    def writeRPortPrototype(self, ports_tag: ET.Element, prototype: RPortPrototype):
        self.logger.debug("write RPortPrototype %s" % prototype.getShortName())
        prototype_tag = ET.SubElement(ports_tag, "R-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.setAbstractRequiredPortPrototype(prototype_tag, prototype)
        self.setChildElementOptionalBooleanValue(prototype_tag, "MAY-BE-UNCONNECTED", prototype.getMayBeUnconnected())
        self.setChildElementOptionalRefType(prototype_tag, "REQUIRED-INTERFACE-TREF", prototype.getRequiredInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def setPortPrototype(self, element: ET.Element, prototype: PortPrototype):
        client_server_annotations = prototype.getClientServerAnnotations()
        if len(client_server_annotations) > 0:
            annotations_tag = ET.SubElement(element, "CLIENT-SERVER-ANNOTATIONS")
            for annotation in client_server_annotations:
                self.writeClientServerAnnotation(annotations_tag, annotation)
        delegated_port_annotation = prototype.getDelegatedPortAnnotation()
        if delegated_port_annotation is not None:
            self.writeDelegatedPortAnnotation(element, delegated_port_annotation)
        io_hw_annotations = prototype.getIoHwAbstractionServerAnnotations()
        if len(io_hw_annotations) > 0:
            annotations_tag = ET.SubElement(element, "IO-HW-ABSTRACTION-SERVER-ANNOTATIONS")
            for io_hw_annotation in io_hw_annotations:
                self.writeIoHwAbstractionServerAnnotation(annotations_tag, io_hw_annotation)
        mode_annotations = prototype.getModePortAnnotations()
        if len(mode_annotations) > 0:
            annotations_tag = ET.SubElement(element, "MODE-PORT-ANNOTATIONS")
            for mode_annotation in mode_annotations:
                self.writeModePortAnnotation(annotations_tag, mode_annotation)
        nv_data_annotations = prototype.getNvDataPortAnnotations()
        if len(nv_data_annotations) > 0:
            annotations_tag = ET.SubElement(element, "NV-DATA-PORT-ANNOTATIONS")
            for nv_data_annotation in nv_data_annotations:
                self.writeNvDataPortAnnotation(annotations_tag, nv_data_annotation)
        parameter_annotations = prototype.getParameterPortAnnotations()
        if len(parameter_annotations) > 0:
            annotations_tag = ET.SubElement(element, "PARAMETER-PORT-ANNOTATIONS")
            for parameter_annotation in parameter_annotations:
                self.writeParameterPortAnnotation(annotations_tag, parameter_annotation)
        sender_receiver_annotations = prototype.getSenderReceiverAnnotations()
        if len(sender_receiver_annotations) > 0:
            annotations_tag = ET.SubElement(element, "SENDER-RECEIVER-ANNOTATIONS")
            for sender_receiver_annotation in sender_receiver_annotations:
                self.writeSenderReceiverAnnotation(annotations_tag, sender_receiver_annotation)
        trigger_annotations = prototype.getTriggerPortAnnotations()
        if len(trigger_annotations) > 0:
            annotations_tag = ET.SubElement(element, "TRIGGER-PORT-ANNOTATIONS")
            for trigger_annotation in trigger_annotations:
                self.writeTriggerPortAnnotation(annotations_tag, trigger_annotation)

    def writeClientServerAnnotation(self, element: ET.Element, annotation: ClientServerAnnotation):
        child_element = ET.SubElement(element, "CLIENT-SERVER-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", annotation.getOperationRef())

    def writeDelegatedPortAnnotation(self, element: ET.Element, annotation: DelegatedPortAnnotation):
        child_element = ET.SubElement(element, "DELEGATED-PORT-ANNOTATION")
        self.setChildElementOptionalLiteral(child_element, "SIGNAL-FAN", annotation.getSignalFan())

    def writeIoHwAbstractionServerAnnotation(self, element: ET.Element, annotation: IoHwAbstractionServerAnnotation):
        child_element = ET.SubElement(element, "IO-HW-ABSTRACTION-SERVER-ANNOTATION")
        self.setMultidimensionalTime(child_element, "AGE", annotation.getAge())
        self.setChildElementOptionalRefType(child_element, "ARGUMENT-REF", annotation.getArgumentRef())
        self.setChildElementOptionalFloatValue(child_element, "BSW-RESOLUTION", annotation.getBswResolution())
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", annotation.getDataElementRef())
        self.setChildElementOptionalRefType(child_element, "FAILURE-MONITORING-REF", annotation.getFailureMonitoringRef())
        self.setChildElementOptionalLiteral(child_element, "FILTERING-DEBOUNCING", annotation.getFilteringDebouncing())
        self.setChildElementOptionalLiteral(child_element, "PULSE-TEST", annotation.getPulseTest())
        self.setChildElementOptionalRefType(child_element, "TRIGGER-REF", annotation.getTriggerRef())

    def writeModePortAnnotation(self, element: ET.Element, annotation: ModePortAnnotation):
        child_element = ET.SubElement(element, "MODE-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", annotation.getModeGroupRef())

    def writeNvDataPortAnnotation(self, element: ET.Element, annotation: NvDataPortAnnotation):
        child_element = ET.SubElement(element, "NV-DATA-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "VARIABLE-REF", annotation.getVariableRef())

    def writeParameterPortAnnotation(self, element: ET.Element, annotation: ParameterPortAnnotation):
        child_element = ET.SubElement(element, "PARAMETER-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "PARAMETER-REF", annotation.getParameterRef())

    def writeSenderReceiverAnnotation(self, element: ET.Element, annotation: SenderReceiverAnnotation):
        if isinstance(annotation, ReceiverAnnotation):
            child_element = ET.SubElement(element, "RECEIVER-ANNOTATION")
        else:
            child_element = ET.SubElement(element, "SENDER-ANNOTATION")
        self.setChildElementOptionalBooleanValue(child_element, "COMPUTED", annotation.getComputed())
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", annotation.getDataElementRef())
        self.setChildElementOptionalLiteral(child_element, "LIMIT-KIND", annotation.getLimitKind())
        self.setChildElementOptionalLiteral(child_element, "PROCESSING-KIND", annotation.getProcessingKind())
        if isinstance(annotation, ReceiverAnnotation):
            self.setMultidimensionalTime(child_element, "SIGNAL-AGE", annotation.getSignalAge())

    def writeTriggerPortAnnotation(self, element: ET.Element, annotation: TriggerPortAnnotation):
        child_element = ET.SubElement(element, "TRIGGER-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "TRIGGER-REF", annotation.getTriggerRef())

    def writeParameterSwComponentTypeConstantMappingRefs(self, element: ET.Element, parent: ParameterSwComponentType):
        refs = parent.getConstantMappingRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "CONSTANT-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "CONSTANT-MAPPING-REF", ref)

    def writeParameterSwComponentTypeDataTypeMappingRefs(self, element: ET.Element, parent: ParameterSwComponentType):
        refs = parent.getDataTypeMappingRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "DATA-TYPE-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "DATA-TYPE-MAPPING-REF", ref)

    def writeParameterSwComponentTypeInstantiationDataDefProps(self, element: ET.Element, parent: ParameterSwComponentType):
        props_list = parent.getInstantiationDataDefProps()
        if len(props_list) > 0:
            props_tag = ET.SubElement(element, "INSTANTIATION-DATA-DEF-PROPSS")
            for props in props_list:
                if isinstance(props, InstantiationDataDefProps):
                    child_element = ET.SubElement(props_tag, "INSTANTIATION-DATA-DEF-PROPS")
                    self.writeARObject(child_element, props)
                    self.setAutosarParameterRef(child_element, "PARAMETER-INSTANCE", props.getParameterInstance())
                    self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
                    self.setAutosarVariableRef(child_element, "VARIABLE-INSTANCE", props.getVariableInstance())
                    self.writeVariationPointCapable(child_element, props)
                else:
                    self.notImplemented("Unsupported InstantiationDataDefProps <%s>" % type(props))

    def writeParameterSwComponentType(self, element: ET.Element, sw_component: ParameterSwComponentType):
        self.logger.debug("writeParameterSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "PARAMETER-SW-COMPONENT-TYPE")
        self.writeSwComponentType(child_element, sw_component)
        self.writeParameterSwComponentTypeConstantMappingRefs(child_element, sw_component)
        self.writeParameterSwComponentTypeDataTypeMappingRefs(child_element, sw_component)
        self.writeParameterSwComponentTypeInstantiationDataDefProps(child_element, sw_component)

    def writeSwComponentTypePorts(self, element: ET.Element, sw_component: SwComponentType):
        ports = sw_component.getPorts()
        if len(ports) > 0:
            child_element = ET.SubElement(element, "PORTS")
            for port in ports:
                if isinstance(port, PPortPrototype):
                    self.writePPortPrototype(child_element, port)
                elif isinstance(port, RPortPrototype):
                    self.writeRPortPrototype(child_element, port)
                elif isinstance(port, PRPortPrototype):
                    self.writePRPortPrototype(child_element, port)
                else:
                    self.notImplemented("Unsupported Port Prototype <%s>" % type(port))

    def writeInnerGroupIRef(self, element: ET.Element, inner_group_iref: InnerPortGroupInCompositionInstanceRef):
        child_element = ET.SubElement(element, "INNER-GROUP-IREF")
        for context_ref in inner_group_iref.getContextRefs():
            self.setChildElementOptionalRefType(child_element, "CONTEXT-REF", context_ref)
        self.setChildElementOptionalRefType(child_element, "TARGET-REF", inner_group_iref.getTargetRef())

    def writePortGroupInnerGroupIRefs(self, element: ET.Element, parent: PortGroup):
        irefs = parent.getInnerGroupIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "INNER-GROUP-IREFS")
            for iref in irefs:
                self.writeInnerGroupIRef(child_element, iref)

    def writePortGroupOuterPortRefs(self, element: ET.Element, parent: PortGroup):
        refs = parent.getOuterPortRefs()
        if len(refs) > 0:
            outer_ports_element = ET.SubElement(element, "OUTER-PORTS")
            for ref in refs:
                child_element = ET.SubElement(outer_ports_element, "PORT-PROTOTYPE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "PORT-PROTOTYPE-REF", ref)

    def writePortGroup(self, element: ET.Element, port_group: PortGroup):
        self.logger.debug("writePortGroup %s" % port_group.getShortName())
        child_element = ET.SubElement(element, "PORT-GROUP")
        self.writeIdentifiable(child_element, port_group)
        self.writePortGroupInnerGroupIRefs(child_element, port_group)
        self.writePortGroupOuterPortRefs(child_element, port_group)

    def writeSwComponentTypePortGroups(self, element: ET.Element, parent: SwComponentType):
        port_groups = parent.getPortGroups()
        if len(port_groups) > 0:
            child_element = ET.SubElement(element, "PORT-GROUPS")
            for port_group in port_groups:
                self.writePortGroup(child_element, port_group)

    def writeSwComponentDocumentationElement(self, child_element: ET.Element, documentation):
        predefined_chapters = [
            (documentation.getSwFeatureDef(), "SW-FEATURE-DEF"),
            (documentation.getSwFeatureDesc(), "SW-FEATURE-DESC"),
            (documentation.getSwTestDesc(), "SW-TEST-DESC"),
            (documentation.getSwCalibrationNotes(), "SW-CALIBRATION-NOTES"),
            (documentation.getSwMaintenanceNotes(), "SW-MAINTENANCE-NOTES"),
            (documentation.getSwDiagnosticsNotes(), "SW-DIAGNOSTICS-NOTES"),
            (documentation.getSwCarbDoc(), "SW-CARB-DOC"),
        ]
        for chapter, tag_name in predefined_chapters:
            if chapter is not None:
                self.writeChapter(child_element, chapter, tag_name)
        for chapter in documentation.getChapters():
            self.writeChapter(child_element, chapter, "CHAPTER")

    def writeSwComponentTypeSwComponentDocumentation(self, element: ET.Element, parent: SwComponentType):
        documentation = parent.getSwComponentDocumentation()
        if documentation is None:
            return
        # The XSD SW-COMPONENT-TYPE group wraps the documentation in a splitable
        # SW-COMPONENT-DOCUMENTATIONS element (AUTOSAR_00052.xsd, atpVariation
        # resolution raised the role to *); a bare SW-COMPONENT-DOCUMENTATION child
        # of the SWC element is schema-invalid.
        container = ET.SubElement(element, "SW-COMPONENT-DOCUMENTATIONS")
        child_element = ET.SubElement(container, "SW-COMPONENT-DOCUMENTATION")
        self.writeARObject(child_element, documentation)
        self.writeSwComponentDocumentationElement(child_element, documentation)
        self.writeVariationPointCapable(child_element, documentation)

    def writeChapter(self, element: ET.Element, chapter: Chapter, tag_name: str):
        child_element = ET.SubElement(element, tag_name)
        # VARIATION-POINT is held back here and emitted last: XSD group CHAPTER
        # (AUTOSAR_00052.xsd L16355) declares the CHAPTER-MODEL choice first and
        # VARIATION-POINT at sequenceOffset=10000.
        self.writeIdentifiable(child_element, chapter, write_variation_point=False)
        helpEntry_value = chapter.getHelpEntry()
        if helpEntry_value is not None:
            child_element.set("HELP-ENTRY", helpEntry_value.getValue())
        chapter_model = chapter.getChapterModel()
        if chapter_model is not None:
            self.writeChapterModel(child_element, chapter_model)
        self.writeVariationPointCapable(child_element, chapter)

    def writeChapterModelChapterContent(self, element: ET.Element, chapter_model: ChapterModel):
        chapter_content = chapter_model.getChapterContent()
        if chapter_content is not None:
            self.writeChapterContent(element, chapter_content)

    def writeChapterModelTopic1(self, element: ET.Element, chapter_model: ChapterModel):
        topic1 = chapter_model.getTopic1()
        if topic1 is not None:
            self.writeTopicOrMsrQuery(element, topic1)

    def writeChapterModelChapter(self, element: ET.Element, chapter_model: ChapterModel):
        chapter = chapter_model.getChapter()
        if chapter is not None:
            self.writeChapterOrMsrQuery(element, chapter)

    def writeChapterModel(self, element: ET.Element, chapter_model: ChapterModel):
        # The CHAPTER-MODEL XSD group is inlined into CHAPTER / PREDEFINED-CHAPTER:
        # its members are written directly under the owning element, with no
        # CHAPTER-MODEL wrapper (Rule 0027).
        # Payload order follows the XSD sequenceOffsets (30 < 170 < 200), not the displayed
        # spec row order — Rule 0001.11 keeps those two orders independent.
        self.writeChapterModelChapterContent(element, chapter_model)
        self.writeChapterModelTopic1(element, chapter_model)
        self.writeChapterModelChapter(element, chapter_model)

    def writePredefinedChapter(self, element: ET.Element, predefined: Optional[PredefinedChapter]):
        if predefined is not None:
            self.writeARObject(element, predefined)
            chapter_model = predefined.getChapterModel()
            if chapter_model is not None:
                self.writeChapterModel(element, chapter_model)
        return predefined

    def writeDocumentationContext(self, element: ET.Element, context: DocumentationContext):
        self.writeMultilanguageReferrable(element, context)
        feature_iref = context.getFeatureIRef()
        if feature_iref is not None:
            self.setAnyInstanceRef(element, "FEATURE-IREF", feature_iref)
        self.setChildElementOptionalRefType(element, "IDENTIFIABLE-REF", context.getIdentifiableRef())

    def writeDocumentation(self, element: ET.Element, documentation: Documentation):
        child_element = ET.SubElement(element, "DOCUMENTATION")
        self.writeARElement(child_element, documentation)
        contexts = documentation.getContexts()
        if len(contexts) > 0:
            contexts_tag = ET.SubElement(child_element, "CONTEXTS")
            for context in contexts:
                context_el = ET.SubElement(contexts_tag, "DOCUMENTATION-CONTEXT")
                self.writeDocumentationContext(context_el, context)
        documentation_content = documentation.getDocumentationContent()
        if documentation_content is not None:
            content_el = ET.SubElement(child_element, "DOCUMENTATION-CONTENT")
            self.writePredefinedChapter(content_el, documentation_content)
        return documentation

    def writeChapterContent(self, element: ET.Element, chapter_content: ChapterContent):
        # The CHAPTER-CONTENT XSD group is inlined into CHAPTER / PREDEFINED-CHAPTER:
        # its members are written directly under the owning element (Rule 0027).
        self.writeTopicContentOrMsrQuery(element, chapter_content.getTopicContent())
        self.writePrms(element, chapter_content.getPrms())

    def writePrms(self, element: ET.Element, prms: Optional[Prms]):
        if prms is None:
            return
        child_element = ET.SubElement(element, "PRMS")
        self.writePaginateable(child_element, prms)
        self.setMultiLongName(child_element, "LABEL", prms.getLabel())
        for prm in prms.getPrms():
            self.writeGeneralParameter(child_element, prm)

    def writeGeneralParameter(self, element: ET.Element, prm: GeneralParameter):
        child_element = ET.SubElement(element, "PRM")
        self.writeIdentifiable(child_element, prm)
        for prm_char in prm.getPrmChars():
            self.writePrmChar(child_element, prm_char)

    def writePrmChar(self, element: ET.Element, prm_char: PrmChar):
        child_element = ET.SubElement(element, "PRM-CHAR")
        self.writeDocumentationBlock(child_element, "COND", prm_char.getCond())
        numerical = prm_char.getNumericalContents()
        if numerical is not None:
            abs_tol = numerical.getAbsTol()
            if abs_tol is not None:
                self.setChildElementOptionalNumericalValue(child_element, "ABS", abs_tol.getAbs())
                self.setChildElementOptionalNumericalValue(child_element, "TOL", abs_tol.getTol())
            min_typ_max = numerical.getMinTypMax()
            if min_typ_max is not None:
                self.setChildElementOptionalNumericalValue(child_element, "MIN", min_typ_max.getMin())
                self.setChildElementOptionalNumericalValue(child_element, "TYP", min_typ_max.getTyp())
                self.setChildElementOptionalNumericalValue(child_element, "MAX", min_typ_max.getMax())
            self.setSingleLanguageUnitNames(child_element, "PRM-UNIT", numerical.getPrmUnit())
        textual = prm_char.getTextualContents()
        if textual is not None:
            text_value = textual.getText()
            if text_value is not None:
                text_element = ET.SubElement(child_element, "TEXT")
                text_element.text = str(text_value.getValue())
        self.writeDocumentationBlock(child_element, "REMARK", prm_char.getRemark())

    def writeChapterOrMsrQuery(self, element: ET.Element, chapter_or_msr_query: ChapterOrMsrQuery):
        """Write the inline CHAPTER-OR-MSR-QUERY payload (XSD group CHAPTER-OR-MSR-QUERY, 00052):
        N CHAPTER elements and an optional MSR-QUERY-CHAPTER.

        The inherited ARObject level is deliberately NOT written here: the XSD inlines this group
        into the owning element, which already carries the AR-OBJECT attributeGroup, so there is
        no element of its own to carry S/T. See the synthetic-wrapper note in Chapters.py.
        """
        for chapter in chapter_or_msr_query.getChapters():
            self.writeChapter(element, chapter, "CHAPTER")
        msr_query_chapter = chapter_or_msr_query.getMsrQueryChapter()
        if msr_query_chapter is not None:
            self.writeMsrQueryChapter(element, msr_query_chapter)

    def writeTopicOrMsrQuery(self, element: ET.Element, topic_or_msr_query: TopicOrMsrQuery):
        """Write the inline TOPIC-OR-MSR-QUERY payload (XSD group TOPIC-OR-MSR-QUERY, 00052):
        N TOPIC-1 elements and an optional MSR-QUERY-TOPIC-1.

        The inherited ARObject level is deliberately NOT written here: the XSD inlines this group
        into the owning element, which already carries the AR-OBJECT attributeGroup, so there is
        no element of its own to carry S/T. See the synthetic-wrapper note in Chapters.py.
        """
        for topic in topic_or_msr_query.getTopic1s():
            self.writeTopic1(element, topic)
        msr_query_topic1 = topic_or_msr_query.getMsrQueryTopic1()
        if msr_query_topic1 is not None:
            self.writeMsrQueryTopic1(element, msr_query_topic1)

    def writeTopicContentOrMsrQuery(self, element: ET.Element, topic_content_or_msr_query: Optional[TopicContentOrMsrQuery]):
        if topic_content_or_msr_query is None:
            return
        msrQueryP1_value = topic_content_or_msr_query.getMsrQueryP1()
        if msrQueryP1_value is not None:
            self.writeMsrQueryP1(element, msrQueryP1_value)
        topicContent_value = topic_content_or_msr_query.getTopicContent()
        if topicContent_value is not None:
            self.writeTopicContent(element, topicContent_value)

    def writeMsrQueryP1(self, element: ET.Element, msr_query_p1: Optional[MsrQueryP1]):
        if msr_query_p1 is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-P-1")
            self.writePaginateable(child_element, msr_query_p1)
            msrQueryProps_value = msr_query_p1.getMsrQueryProps()
            if msrQueryProps_value is not None:
                self.setMsrQueryProps(child_element, msrQueryProps_value)
            msrQueryResultP1_value = msr_query_p1.getMsrQueryResultP1()
            if msrQueryResultP1_value is not None:
                self.writeTopicContent(child_element, msrQueryResultP1_value)

    def writeTopicContent(self, element: ET.Element, topic_content: Optional[TopicContent]):
        # The TOPIC-CONTENT XSD group is inlined into its owning element, which already
        # carries the AR-OBJECT attributeGroup, so there is no wrapper of its own.
        if topic_content is not None:
            self.writeDocumentationBlockContent(element, topic_content.getBlockLevelContent(), write_ar_object=False)
            table_value = topic_content.getTable()
            if table_value is not None:
                table_element = ET.SubElement(element, "TABLE")
                self.writeTable(table_element, table_value)
            traceableTable_value = topic_content.getTraceableTable()
            if traceableTable_value is not None:
                self.setTraceableTable(element, "TRACEABLE-TABLE", traceableTable_value)

    def writeTopic1(self, element: ET.Element, topic1: Topic1):
        child_element = ET.SubElement(element, "TOPIC-1")
        # VARIATION-POINT is held back here and emitted last: XSD group TOPIC-1
        # (AUTOSAR_00052.xsd L16707) declares the TOPIC-CONTENT-OR-MSR-QUERY choice
        # first and VARIATION-POINT at sequenceOffset=10000.
        self.writeIdentifiable(child_element, topic1, write_variation_point=False)
        helpEntry_value = topic1.getHelpEntry()
        if helpEntry_value is not None:
            child_element.set("HELP-ENTRY", helpEntry_value.getValue())
        self.writeTopicContentOrMsrQuery(child_element, topic1.getTopicContent())
        self.writeVariationPointCapable(child_element, topic1)

    def writeMsrQueryTopic1(self, element: ET.Element, msr_query_topic1: Optional[MsrQueryTopic1]):
        if msr_query_topic1 is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-TOPIC-1")
            self.writePaginateable(child_element, msr_query_topic1)
            msrQueryProps_value = msr_query_topic1.getMsrQueryProps()
            if msrQueryProps_value is not None:
                self.setMsrQueryProps(child_element, msrQueryProps_value)
            msrQueryResultTopic1_value = msr_query_topic1.getMsrQueryResultTopic1()
            if msrQueryResultTopic1_value is not None:
                self.setMsrQueryResultTopic1(child_element, "MSR-QUERY-RESULT-TOPIC-1", msrQueryResultTopic1_value)

    def setMsrQueryResultChapter(self, element: ET.Element, key: str, result: Optional[MsrQueryResultChapter]):
        if result is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, result)
            for chapter in result.getChapters():
                self.writeChapter(child_element, chapter, "CHAPTER")

    def setMsrQueryResultTopic1(self, element: ET.Element, key: str, result: Optional[MsrQueryResultTopic1]):
        if result is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, result)
            for topic1 in result.getTopic1s():
                self.writeTopic1(child_element, topic1)

    def writeMsrQueryChapter(self, element: ET.Element, msr_query_chapter: Optional[MsrQueryChapter]):
        if msr_query_chapter is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-CHAPTER")
            self.writePaginateable(child_element, msr_query_chapter)
            msrQueryProps_value = msr_query_chapter.getMsrQueryProps()
            if msrQueryProps_value is not None:
                self.setMsrQueryProps(child_element, msrQueryProps_value)
            msrQueryResultChapter_value = msr_query_chapter.getMsrQueryResultChapter()
            if msrQueryResultChapter_value is not None:
                self.setMsrQueryResultChapter(child_element, "MSR-QUERY-RESULT-CHAPTER", msrQueryResultChapter_value)

    def writeSwComponentType(self, element: ET.Element, sw_component: SwComponentType):
        self.writeIdentifiable(element, sw_component)
        self.writeSwComponentTypeSwComponentDocumentation(element, sw_component)
        self.writeSwComponentTypeConsistencyNeeds(element, sw_component)
        self.writeSwComponentTypePorts(element, sw_component)
        self.writeSwComponentTypePortGroups(element, sw_component)
        self.writeSwComponentTypeSwcMappingConstraints(element, sw_component)
        self.writeSwComponentTypeUnitGroups(element, sw_component)

    def writeSwComponentPrototype(self, element: ET.Element, prototype: SwComponentPrototype):
        prototype_tag = ET.SubElement(element, "SW-COMPONENT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.setChildElementOptionalRefType(prototype_tag, "TYPE-TREF", prototype.getTypeTRef())

    def writeCompositionSwComponentTypeComponents(self, element: ET.Element, sw_component: CompositionSwComponentType):
        components = sw_component.getComponents()
        if len(components) > 0:
            components_tag = ET.SubElement(element, "COMPONENTS")
            for component in components:
                if isinstance(component, SwComponentPrototype):
                    self.writeSwComponentPrototype(components_tag, component)
                else:
                    self.notImplemented("Unsupported Component <%s>" % type(component))

    def writePPortInCompositionInstanceRef(self, element: ET.Element, p_port_in_composition_instance_ref: Optional[PPortInCompositionInstanceRef]):
        if p_port_in_composition_instance_ref is not None:
            self.writeARObject(element, p_port_in_composition_instance_ref)
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", p_port_in_composition_instance_ref.getContextComponentRef())
            self.setChildElementOptionalRefType(element, "TARGET-P-PORT-REF", p_port_in_composition_instance_ref.getTargetPPortRef())

    def writeRPortInCompositionInstanceRef(self, element: ET.Element, r_port_in_composition_instance_ref: Optional[RPortInCompositionInstanceRef]):
        if r_port_in_composition_instance_ref is not None:
            self.writeARObject(element, r_port_in_composition_instance_ref)
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", r_port_in_composition_instance_ref.getContextComponentRef())
            self.setChildElementOptionalRefType(element, "TARGET-R-PORT-REF", r_port_in_composition_instance_ref.getTargetRPortRef())

    def writeAssemblySwConnector(self, element: ET.Element, sw_connector: AssemblySwConnector):
        child_element = ET.SubElement(element, "ASSEMBLY-SW-CONNECTOR")
        self.writeSwConnector(child_element, sw_connector)

        providerIRef_value = sw_connector.getProviderIRef()
        if providerIRef_value is not None:
            provider_iref_tag = ET.SubElement(child_element, "PROVIDER-IREF")
            provider_iref = providerIRef_value
            self.writePPortInCompositionInstanceRef(provider_iref_tag, provider_iref)

        requesterIRef_value = sw_connector.getRequesterIRef()
        if requesterIRef_value is not None:
            requester_iref_tag = ET.SubElement(child_element, "REQUESTER-IREF")
            requester_iref = requesterIRef_value
            self.writeRPortInCompositionInstanceRef(requester_iref_tag, requester_iref)

    def writeDelegationSwConnector(self, element: ET.Element, sw_connector: DelegationSwConnector):
        connector_tag = ET.SubElement(element, "DELEGATION-SW-CONNECTOR")
        self.writeIdentifiable(connector_tag, sw_connector)

        innerPortIRef_value = sw_connector.getInnerPortIRef()
        if innerPortIRef_value is not None:
            inner_port_iref_tag = ET.SubElement(connector_tag, "INNER-PORT-IREF")
            inner_port_iref = innerPortIRef_value
            if isinstance(inner_port_iref, PPortInCompositionInstanceRef):
                instance_ref_tag = ET.SubElement(inner_port_iref_tag, "P-PORT-IN-COMPOSITION-INSTANCE-REF")
                self.writePPortInCompositionInstanceRef(instance_ref_tag, inner_port_iref)
            elif isinstance(inner_port_iref, RPortInCompositionInstanceRef):
                instance_ref_tag = ET.SubElement(inner_port_iref_tag, "R-PORT-IN-COMPOSITION-INSTANCE-REF")
                self.writeRPortInCompositionInstanceRef(instance_ref_tag, inner_port_iref)
            else:
                self._raiseError("Invalid inner port of DelegationSwConnector <%s>" % sw_connector.getShortName())

        outerPortRef_value = sw_connector.getOuterPortRef()
        if outerPortRef_value is not None:
            self.setChildElementOptionalRefType(connector_tag, "OUTER-PORT-REF", outerPortRef_value)

    def writeSwConnector(self, element: ET.Element, sw_connector: SwConnector):
        self.writeIdentifiable(element, sw_connector)
        self.setChildElementOptionalRefType(element, "MAPPING-REF", sw_connector.getMappingRef())

    def writeCompositionSwComponentTypeSwConnectors(self, element: ET.Element, sw_component: CompositionSwComponentType):
        sw_connectors = sw_component.getSwConnectors()
        if len(sw_connectors) > 0:
            child_element = ET.SubElement(element, "CONNECTORS")
            for sw_connector in sw_connectors:
                if isinstance(sw_connector, AssemblySwConnector):
                    self.writeAssemblySwConnector(child_element, sw_connector)
                elif isinstance(sw_connector, DelegationSwConnector):
                    self.writeDelegationSwConnector(child_element, sw_connector)
                elif isinstance(sw_connector, PassThroughSwConnector):
                    self.writePassThroughSwConnector(child_element, sw_connector)
                else:
                    self.notImplemented("Unsupported Sw Connector %s" % type(sw_connector))

    def writeCompositionSwComponentTypeDataTypeMappingSet(self, element: ET.Element, parent: CompositionSwComponentType):
        data_type_mappings = parent.getDataTypeMappingRefs()
        if len(data_type_mappings) > 0:
            child_element = ET.SubElement(element, "DATA-TYPE-MAPPING-REFS")
            self.logger.debug("writeDataTypeMappingSet")
            for data_type_mapping in data_type_mappings:
                self.setChildElementOptionalRefType(child_element, "DATA-TYPE-MAPPING-REF", data_type_mapping)

    def writeCompositionSwComponentTypeConstantValueMappingSet(self, element: ET.Element, parent: CompositionSwComponentType):
        constant_value_mappings = parent.getConstantValueMappingRefs()
        if len(constant_value_mappings) > 0:
            child_element = ET.SubElement(element, "CONSTANT-VALUE-MAPPING-REFS")
            for constant_value_mapping in constant_value_mappings:
                self.setChildElementOptionalRefType(child_element, "CONSTANT-VALUE-MAPPING-REF", constant_value_mapping)

    def writeCompositionSwComponentType(self, parent: ET.Element, sw_component: CompositionSwComponentType):
        child_element = ET.SubElement(parent, "COMPOSITION-SW-COMPONENT-TYPE")

        self.writeSwComponentType(child_element, sw_component)
        self.writeCompositionSwComponentTypeComponents(child_element, sw_component)
        self.writeCompositionSwComponentTypeSwConnectors(child_element, sw_component)
        self.writeCompositionSwComponentTypeConstantValueMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeDataTypeMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeInstantiationRTEEventProps(child_element, sw_component)
        self.writeCompositionSwComponentTypePhysicalDimensionMapping(child_element, sw_component)

    def writeLParagraphs(self, element: ET.Element, paragraph: MultiLanguageParagraph):
        for l1 in paragraph.getL1s():
            l1_tag = ET.SubElement(element, "L-1")
            self.writeARObject(l1_tag, l1)
            if isinstance(l1, MixedContentForParagraph):
                self.writeMixedContentForParagraph(l1_tag, l1)
            l1_tag.text = l1.getValue()
            l_value = l1.getL()
            if l_value is not None:
                l1_tag.attrib["L"] = str(l_value)

    def setMultiLanguageParagraphs(self, element: ET.Element, key: str, paragraphs: List[MultiLanguageParagraph]):
        for paragraph in paragraphs:
            child_element = ET.SubElement(element, key)
            self.writePaginateable(child_element, paragraph)
            helpEntry_value = paragraph.getHelpEntry()
            if helpEntry_value is not None:
                child_element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
            self.writeLParagraphs(child_element, paragraph)
        return paragraphs

    def setListElement(self, element: ET.Element, key: str, list: ARList):
        if list is not None:
            child_element = ET.SubElement(element, key)
            self.writePaginateable(child_element, list)
            type = list.getType()
            if type is not None:
                if isinstance(type, ListEnum):
                    child_element.attrib["TYPE"] = type.getValue()
                else:
                    child_element.attrib["TYPE"] = type
            for item in list.getItems():
                if isinstance(item, Item):
                    item_element = ET.SubElement(child_element, "ITEM")
                    self.writePaginateable(item_element, item)
                    itemContents_value = item.getItemContents()
                    if itemContents_value is not None:
                        self.writeDocumentationBlockContent(item_element, itemContents_value)
                    self.writeVariationPointCapable(item_element, item)
                else:
                    self.writeDocumentationBlock(child_element, "ITEM", item)
            self.writeVariationPointCapable(child_element, list)

    def setGraphic(self, element: ET.Element, key: str, graphic: Graphic):
        if graphic is not None:
            child_element = ET.SubElement(element, key)
            editfit_value = graphic.getEditfit()
            if editfit_value is not None:
                child_element.attrib["EDITFIT"] = editfit_value.getValue()
            editHeight_value = graphic.getEditHeight()
            if editHeight_value is not None:
                child_element.attrib["EDIT-HEIGHT"] = editHeight_value.getValue()
            editscale_value = graphic.getEditscale()
            if editscale_value is not None:
                child_element.attrib["EDITSCALE"] = editscale_value.getValue()
            editWidth_value = graphic.getEditWidth()
            if editWidth_value is not None:
                child_element.attrib["EDIT-WIDTH"] = editWidth_value.getValue()
            filename_value = graphic.getFilename()
            if filename_value is not None:
                child_element.attrib["FILENAME"] = filename_value.getValue()
            fit_value = graphic.getFit()
            if fit_value is not None:
                child_element.attrib["FIT"] = fit_value.getValue()
            generator_value = graphic.getGenerator()
            if generator_value is not None:
                child_element.attrib["GENERATOR"] = generator_value.getValue()
            height_value = graphic.getHeight()
            if height_value is not None:
                child_element.attrib["HEIGHT"] = height_value.getValue()
            htmlFit_value = graphic.getHtmlFit()
            if htmlFit_value is not None:
                child_element.attrib["HTML-FIT"] = htmlFit_value.getValue()
            htmlHeight_value = graphic.getHtmlHeight()
            if htmlHeight_value is not None:
                child_element.attrib["HTML-HEIGHT"] = htmlHeight_value.getValue()
            htmlScale_value = graphic.getHtmlScale()
            if htmlScale_value is not None:
                child_element.attrib["HTML-SCALE"] = htmlScale_value.getValue()
            htmlWidth_value = graphic.getHtmlWidth()
            if htmlWidth_value is not None:
                child_element.attrib["HTML-WIDTH"] = htmlWidth_value.getValue()
            notation_value = graphic.getNotation()
            if notation_value is not None:
                child_element.attrib["NOTATION"] = notation_value.getValue()
            scale_value = graphic.getScale()
            if scale_value is not None:
                child_element.attrib["SCALE"] = scale_value.getValue()
            width_value = graphic.getWidth()
            if width_value is not None:
                child_element.attrib["WIDTH"] = width_value.getValue()

    def writeArea(self, element: ET.Element, area: Area):
        self.writeARObject(element, area)
        accesskey_value = area.getAccesskey()
        if accesskey_value is not None:
            element.attrib["ACCESSKEY"] = accesskey_value.getValue()
        alt_value = area.getAlt()
        if alt_value is not None:
            element.attrib["ALT"] = alt_value.getValue()
        class_value = area.getClass()
        if class_value is not None:
            element.attrib["CLASS"] = class_value.getValue()
        coords_value = area.getCoords()
        if coords_value is not None:
            element.attrib["COORDS"] = coords_value.getValue()
        href_value = area.getHref()
        if href_value is not None:
            element.attrib["HREF"] = href_value.getValue()
        nohref_value = area.getNohref()
        if nohref_value is not None:
            element.attrib["NOHREF"] = nohref_value.getValue()
        onblur_value = area.getOnblur()
        if onblur_value is not None:
            element.attrib["ONBLUR"] = onblur_value.getValue()
        onclick_value = area.getOnclick()
        if onclick_value is not None:
            element.attrib["ONCLICK"] = onclick_value.getValue()
        ondblclick_value = area.getOndblclick()
        if ondblclick_value is not None:
            element.attrib["ONDBLCLICK"] = ondblclick_value.getValue()
        onfocus_value = area.getOnfocus()
        if onfocus_value is not None:
            element.attrib["ONFOCUS"] = onfocus_value.getValue()
        onkeydown_value = area.getOnkeydown()
        if onkeydown_value is not None:
            element.attrib["ONKEYDOWN"] = onkeydown_value.getValue()
        onkeypress_value = area.getOnkeypress()
        if onkeypress_value is not None:
            element.attrib["ONKEYPRESS"] = onkeypress_value.getValue()
        onkeyup_value = area.getOnkeyup()
        if onkeyup_value is not None:
            element.attrib["ONKEYUP"] = onkeyup_value.getValue()
        onmousedown_value = area.getOnmousedown()
        if onmousedown_value is not None:
            element.attrib["ONMOUSEDOWN"] = onmousedown_value.getValue()
        onmousemove_value = area.getOnmousemove()
        if onmousemove_value is not None:
            element.attrib["ONMOUSEMOVE"] = onmousemove_value.getValue()
        onmouseout_value = area.getOnmouseout()
        if onmouseout_value is not None:
            element.attrib["ONMOUSEOUT"] = onmouseout_value.getValue()
        onmouseover_value = area.getOnmouseover()
        if onmouseover_value is not None:
            element.attrib["ONMOUSEOVER"] = onmouseover_value.getValue()
        onmouseup_value = area.getOnmouseup()
        if onmouseup_value is not None:
            element.attrib["ONMOUSEUP"] = onmouseup_value.getValue()
        shape_value = area.getShape()
        if shape_value is not None:
            element.attrib["SHAPE"] = shape_value.getValue()
        style_value = area.getStyle()
        if style_value is not None:
            element.attrib["STYLE"] = style_value.getValue()
        tabindex_value = area.getTabindex()
        if tabindex_value is not None:
            element.attrib["TABINDEX"] = tabindex_value.getValue()
        title_value = area.getTitle()
        if title_value is not None:
            element.attrib["TITLE"] = title_value.getValue()

    def setArea(self, element: ET.Element, key: str, area: Area):
        if area is not None:
            child_element = ET.SubElement(element, key)
            self.writeArea(child_element, area)

    def writeMap(self, element: ET.Element, map_obj: Map):
        self.writeARObject(element, map_obj)
        for area in map_obj.getAreas():
            area_element = ET.SubElement(element, "AREA")
            self.writeArea(area_element, area)
        class_value = map_obj.getClass()
        if class_value is not None:
            element.attrib["CLASS"] = class_value.getValue()
        name_value = map_obj.getName()
        if name_value is not None:
            element.attrib["NAME"] = name_value.getValue()
        onclick_value = map_obj.getOnclick()
        if onclick_value is not None:
            element.attrib["ONCLICK"] = onclick_value.getValue()
        ondblclick_value = map_obj.getOndblclick()
        if ondblclick_value is not None:
            element.attrib["ONDBLCLICK"] = ondblclick_value.getValue()
        onkeydown_value = map_obj.getOnkeydown()
        if onkeydown_value is not None:
            element.attrib["ONKEYDOWN"] = onkeydown_value.getValue()
        onkeypress_value = map_obj.getOnkeypress()
        if onkeypress_value is not None:
            element.attrib["ONKEYPRESS"] = onkeypress_value.getValue()
        onkeyup_value = map_obj.getOnkeyup()
        if onkeyup_value is not None:
            element.attrib["ONKEYUP"] = onkeyup_value.getValue()
        onmousedown_value = map_obj.getOnmousedown()
        if onmousedown_value is not None:
            element.attrib["ONMOUSEDOWN"] = onmousedown_value.getValue()
        onmousemove_value = map_obj.getOnmousemove()
        if onmousemove_value is not None:
            element.attrib["ONMOUSEMOVE"] = onmousemove_value.getValue()
        onmouseout_value = map_obj.getOnmouseout()
        if onmouseout_value is not None:
            element.attrib["ONMOUSEOUT"] = onmouseout_value.getValue()
        onmouseover_value = map_obj.getOnmouseover()
        if onmouseover_value is not None:
            element.attrib["ONMOUSEOVER"] = onmouseover_value.getValue()
        onmouseup_value = map_obj.getOnmouseup()
        if onmouseup_value is not None:
            element.attrib["ONMOUSEUP"] = onmouseup_value.getValue()
        title_value = map_obj.getTitle()
        if title_value is not None:
            element.attrib["TITLE"] = title_value.getValue()

    def setMap(self, element: ET.Element, key: str, map_obj: Map):
        if map_obj is not None:
            child_element = ET.SubElement(element, key)
            self.writeMap(child_element, map_obj)

    def setUrl(self, element: ET.Element, key: str, url: Optional[Url]):
        if url is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, url)
            mimeType_value = url.getMimeType()
            if mimeType_value is not None:
                child_element.attrib["MIME-TYPE"] = mimeType_value.getValue()
            value_value = url.getValue()
            if value_value is not None:
                child_element.text = value_value.getText()

    def writeLGraphic(self, element: ET.Element, graphic: LGraphic):
        self.writeARObject(element, graphic)
        l_value = graphic.getL()
        if l_value is not None:
            element.attrib["L"] = str(l_value)
        self.setGraphic(element, "GRAPHIC", graphic.getGraphic())
        self.setMap(element, "MAP", graphic.getMap())

    def setLGraphic(self, element: ET.Element, key: str, graphic: LGraphic):
        if graphic is not None:
            child_element = ET.SubElement(element, key)
            self.writeLGraphic(child_element, graphic)

    def writeMlFigureLGraphics(self, element: ET.Element, figure: MlFigure):
        graphics = figure.getLGraphics()
        for graphic in graphics:
            child_element = ET.SubElement(element, "L-GRAPHIC")
            self.writeLGraphic(child_element, graphic)

    def writeDocumentViewSelectable(self, element: ET.Element, selectable: DocumentViewSelectable):
        self.writeARObject(element, selectable)
        si_value = selectable.getSi()
        if si_value is not None:
            element.attrib["SI"] = si_value.getValue()
        view_value = selectable.getView()
        if view_value is not None:
            element.attrib["VIEW"] = view_value.getValue()

    def writeColspec(self, element: ET.Element, colspec: Colspec):
        self.writeARObject(element, colspec)
        align_value = colspec.getAlign()
        if align_value is not None:
            element.attrib["ALIGN"] = align_value.getValue()
        colname_value = colspec.getColname()
        if colname_value is not None:
            element.attrib["COLNAME"] = colname_value.getValue()
        colnum_value = colspec.getColnum()
        if colnum_value is not None:
            element.attrib["COLNUM"] = colnum_value.getValue()
        colsep_value = colspec.getColsep()
        if colsep_value is not None:
            element.attrib["COLSEP"] = colsep_value.getValue()
        colwidth_value = colspec.getColwidth()
        if colwidth_value is not None:
            element.attrib["COLWIDTH"] = colwidth_value.getValue()
        rowsep_value = colspec.getRowsep()
        if rowsep_value is not None:
            element.attrib["ROWSEP"] = rowsep_value.getValue()

    def writeEntry(self, element: ET.Element, entry: Entry):
        self.writeARObject(element, entry)
        align_value = entry.getAlign()
        if align_value is not None:
            element.attrib["ALIGN"] = align_value.getValue()
        bgcolor_value = entry.getBgcolor()
        if bgcolor_value is not None:
            element.attrib["BGCOLOR"] = bgcolor_value.getValue()
        colname_value = entry.getColname()
        if colname_value is not None:
            element.attrib["COLNAME"] = colname_value.getValue()
        colsep_value = entry.getColsep()
        if colsep_value is not None:
            element.attrib["COLSEP"] = colsep_value.getValue()
        self.writeDocumentationBlock(element, "DOCUMENTATION-BLOCK", entry.getEntryContents())
        morerows_value = entry.getMorerows()
        if morerows_value is not None:
            element.attrib["MOREROWS"] = morerows_value.getValue()
        nameend_value = entry.getNameend()
        if nameend_value is not None:
            element.attrib["NAMEEND"] = nameend_value.getValue()
        namest_value = entry.getNamest()
        if namest_value is not None:
            element.attrib["NAMEST"] = namest_value.getValue()
        rotate_value = entry.getRotate()
        if rotate_value is not None:
            element.attrib["ROTATE"] = rotate_value.getValue()
        rowsep_value = entry.getRowsep()
        if rowsep_value is not None:
            element.attrib["ROWSEP"] = rowsep_value.getValue()
        spanname_value = entry.getSpanname()
        if spanname_value is not None:
            element.attrib["SPANNAME"] = spanname_value.getValue()
        valign_value = entry.getValign()
        if valign_value is not None:
            element.attrib["VALIGN"] = valign_value.getValue()

    def writeRow(self, element: ET.Element, row: Row):
        self.writePaginateable(element, row)
        for entry in row.getEntries():
            child_element = ET.SubElement(element, "ENTRY")
            self.writeEntry(child_element, entry)
        rowsep_value = row.getRowsep()
        if rowsep_value is not None:
            element.attrib["ROWSEP"] = rowsep_value.getValue()
        valign_value = row.getValign()
        if valign_value is not None:
            element.attrib["VALIGN"] = valign_value.getValue()

    def writeTbody(self, element: ET.Element, tbody: Optional[Tbody]):
        if tbody is not None:
            self.writeARObject(element, tbody)
            for row in tbody.getRows():
                child_element = ET.SubElement(element, "ROW")
                self.writeRow(child_element, row)
            valign_value = tbody.getValign()
            if valign_value is not None:
                element.attrib["VALIGN"] = valign_value.getValue()

    def writeTgroup(self, element: ET.Element, tgroup: Tgroup):
        self.writeARObject(element, tgroup)
        for colspec in tgroup.getColspecs():
            child_element = ET.SubElement(element, "COLSPEC")
            self.writeColspec(child_element, colspec)
        thead_value = tgroup.getThead()
        if thead_value is not None:
            child_element = ET.SubElement(element, "THEAD")
            self.writeTbody(child_element, thead_value)
        tfoot_value = tgroup.getTfoot()
        if tfoot_value is not None:
            child_element = ET.SubElement(element, "TFOOT")
            self.writeTbody(child_element, tfoot_value)
        tbody_value = tgroup.getTbody()
        if tbody_value is not None:
            child_element = ET.SubElement(element, "TBODY")
            self.writeTbody(child_element, tbody_value)
        align_value = tgroup.getAlign()
        if align_value is not None:
            element.attrib["ALIGN"] = align_value.getValue()
        cols_value = tgroup.getCols()
        if cols_value is not None:
            element.attrib["COLS"] = str(cols_value.getValue())
        colsep_value = tgroup.getColsep()
        if colsep_value is not None:
            element.attrib["COLSEP"] = colsep_value.getValue()
        rowsep_value = tgroup.getRowsep()
        if rowsep_value is not None:
            element.attrib["ROWSEP"] = rowsep_value.getValue()

    def writeTable(self, element: ET.Element, table: Optional[Table]):
        if table is not None:
            self.writePaginateable(element, table)
            self.setCaption(element, "TABLE-CAPTION", table.getTableCaption())
            for tgroup in table.getTgroups():
                child_element = ET.SubElement(element, "TGROUP")
                self.writeTgroup(child_element, tgroup)
            colsep_value = table.getColsep()
            if colsep_value is not None:
                element.attrib["COLSEP"] = colsep_value.getValue()
            float_value = table.getFloat()
            if float_value is not None:
                element.attrib["FLOAT"] = float_value.getValue()
            frame_value = table.getFrame()
            if frame_value is not None:
                element.attrib["FRAME"] = frame_value.getValue()
            helpEntry_value = table.getHelpEntry()
            if helpEntry_value is not None:
                element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
            orient_value = table.getOrient()
            if orient_value is not None:
                element.attrib["ORIENT"] = orient_value.getValue()
            pgwide_value = table.getPgwide()
            if pgwide_value is not None:
                element.attrib["PGWIDE"] = pgwide_value.getValue()
            rowsep_value = table.getRowsep()
            if rowsep_value is not None:
                element.attrib["ROWSEP"] = rowsep_value.getValue()
            tabstyle_value = table.getTabstyle()
            if tabstyle_value is not None:
                element.attrib["TABSTYLE"] = tabstyle_value.getValue()

    def writePaginateable(self, element: ET.Element, paginateable: Paginateable):
        self.writeDocumentViewSelectable(element, paginateable)
        break_value = paginateable.getBreak()
        if break_value is not None:
            element.attrib["BREAK"] = break_value.getValue()
        keepWithPrevious_value = paginateable.getKeepWithPrevious()
        if keepWithPrevious_value is not None:
            element.attrib["KEEP-WITH-PREVIOUS"] = keepWithPrevious_value.getValue()

    def writeMlFigure(self, element: ET.Element, figure: MlFigure):
        self.writePaginateable(element, figure)
        frame_value = figure.getFrame()
        if frame_value is not None:
            element.attrib["FRAME"] = frame_value.getValue()
        helpEntry_value = figure.getHelpEntry()
        if helpEntry_value is not None:
            element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
        pgwide_value = figure.getPgwide()
        if pgwide_value is not None:
            element.attrib["PGWIDE"] = pgwide_value.getValue()
        self.setCaption(element, "FIGURE-CAPTION", figure.getFigureCaption())
        self.writeMlFigureLGraphics(element, figure)
        self.setMultiLanguageVerbatim(element, "VERBATIM", figure.getVerbatim())

    def setMlFigures(self, element: ET.Element, key: str, figures: List[MlFigure]):
        for figure in figures:
            child_element = ET.SubElement(element, key)
            self.writeMlFigure(child_element, figure)

    def writeDocumentationBlock(self, element: ET.Element, key: str, block: Optional[DocumentationBlock]):
        if block is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, block)
            self.writeDocumentationBlockContent(child_element, block)

    def writeDocumentationBlockContent(self, element: ET.Element, block: Optional[DocumentationBlock], write_ar_object: bool = True):
        # The block's S/T land on the WRAPPER element when one exists. The XSD
        # groups that embed the DOCUMENTATION-BLOCK content INLINE (NOTE,
        # TRACEABLE-TEXT) give the block no attribute home of its own, so those
        # callers pass write_ar_object=False (Rule 0027).
        if block is not None:
            if write_ar_object:
                self.writeARObject(element, block)
            self.setMsrQueryP2(element, block.getMsrQueryP2())
            self.setMultiLanguageParagraphs(element, "P", block.getPs())
            self.setMultiLanguageVerbatim(element, "VERBATIM", block.getVerbatim())
            for list in block.getLists():
                self.setListElement(element, "LIST", list)
            self.writeDefList(element, block.getDefList())
            self.setLabeledList(element, block.getLabeledList())
            self.setMlFormula(element, "FORMULA", block.getFormula())
            self.setMlFigures(element, "FIGURE", block.getFigures())
            self.setNote(element, block.getNote())
            self.setTraceableText(element, "TRACE", block.getTrace())
            self.setStructuredReq(element, block.getStructuredReq())

    def writeDefList(self, element: ET.Element, def_list: Optional[DefList]):
        if def_list is not None:
            child_element = ET.SubElement(element, "DEF-LIST")
            self.writePaginateable(child_element, def_list)
            for def_item in def_list.getDefItems():
                self.writeDefItem(child_element, def_item)
            self.writeVariationPointCapable(child_element, def_list)

    def writeDefItem(self, element: ET.Element, def_item: DefItem):
        child_element = ET.SubElement(element, "DEF-ITEM")
        # The XSD DEF-ITEM complexType carries the REFERRABLE + MULTILANGUAGE-REFERRABLE
        # groups (SHORT-NAME required) but NO IDENTIFIABLE group — writeMultilanguageReferrable,
        # not writeIdentifiable (Rule 0027 / SPEC-BASE).
        self.writeMultilanguageReferrable(child_element, def_item)
        # SI/VIEW (DOCUMENT-VIEW-SELECTABLE) and BREAK/KEEP-WITH-PREVIOUS (PAGINATEABLE) are
        # written as plain attributes: writePaginateable would re-invoke writeARObject on top
        # of writeMultilanguageReferrable (rules 0013.1/0025).
        si_value = def_item.getSi()
        if si_value is not None:
            child_element.attrib["SI"] = si_value.getValue()
        view_value = def_item.getView()
        if view_value is not None:
            child_element.attrib["VIEW"] = view_value.getValue()
        break_value = def_item.getBreak()
        if break_value is not None:
            child_element.attrib["BREAK"] = break_value.getValue()
        keepWithPrevious_value = def_item.getKeepWithPrevious()
        if keepWithPrevious_value is not None:
            child_element.attrib["KEEP-WITH-PREVIOUS"] = keepWithPrevious_value.getValue()
        helpEntry_value = def_item.getHelpEntry()
        if helpEntry_value is not None:
            child_element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
        self.writeDocumentationBlock(child_element, "DEF", def_item.getDef())
        self.writeVariationPointCapable(child_element, def_item)

    def setMlFormula(self, element: ET.Element, key: str, formula: Optional[MlFormula]):
        if formula is not None:
            child_element = ET.SubElement(element, key)
            self.writePaginateable(child_element, formula)
            self.setCaption(child_element, "FORMULA-CAPTION", formula.getFormulaCaption())
            for graphic in formula.getLGraphics():
                self.setLGraphic(child_element, "L-GRAPHIC", graphic)
            self.setMultiLanguageVerbatim(child_element, "VERBATIM", formula.getVerbatim())
            self.setMultiLanguagePlainText(child_element, "TEX-MATH", formula.getTexMath())
            self.setMultiLanguagePlainText(child_element, "GENERIC-MATH", formula.getGenericMath())
            self.writeVariationPointCapable(child_element, formula)

    def setLabeledList(self, element: ET.Element, labeled_list: Optional[LabeledList]):
        if labeled_list is not None:
            child_element = ET.SubElement(element, "LABELED-LIST")
            self.writePaginateable(child_element, labeled_list)
            indentSample_value = labeled_list.getIndentSample()
            if indentSample_value is not None:
                self.setIndentSample(child_element, indentSample_value)
            for labeled_item in labeled_list.getLabeledItems():
                self.setLabeledItem(child_element, labeled_item)
            self.writeVariationPointCapable(child_element, labeled_list)

    def setIndentSample(self, element: ET.Element, indent_sample: Optional[IndentSample]):
        if indent_sample is not None:
            child_element = ET.SubElement(element, "INDENT-SAMPLE")
            self.writeARObject(child_element, indent_sample)
            itemLabelPos_value = indent_sample.getItemLabelPos()
            if itemLabelPos_value is not None:
                child_element.attrib["ITEM-LABEL-POS"] = itemLabelPos_value.getValue()
            for l2 in indent_sample.getL2s():
                self.setLOverviewParagraph(child_element, l2)

    def setLabeledItem(self, element: ET.Element, labeled_item: LabeledItem):
        child_element = ET.SubElement(element, "LABELED-ITEM")
        self.writePaginateable(child_element, labeled_item)
        helpEntry_value = labeled_item.getHelpEntry()
        if helpEntry_value is not None:
            child_element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
        self.setMultiLanguageOverviewParagraph(child_element, "ITEM-LABEL", labeled_item.getItemLabel())
        # The XSD LABELED-ITEM group embeds the DOCUMENTATION-BLOCK content INLINE
        # via a choice (no ITEM-CONTENTS wrapper); the block's S/T have no attribute
        # home here — the LABELED-ITEM element carries the identity (Rule 0027).
        self.writeDocumentationBlockContent(child_element, labeled_item.getItemContents(), write_ar_object=False)
        self.writeVariationPointCapable(child_element, labeled_item)

    def setNote(self, element: ET.Element, note: Optional[Note]):
        if note is not None:
            child_element = ET.SubElement(element, "NOTE")
            self.writePaginateable(child_element, note)
            # XSD group NOTE (AUTOSAR_00052.xsd): LABEL, then the DOCUMENTATION-BLOCK
            # content INLINE via the choice (no NOTE-TEXT wrapper), then
            # VARIATION-POINT; the noteType is the NOTE-TYPE attribute.
            self.setMultiLongName(child_element, "LABEL", note.getLabel())
            self.writeDocumentationBlockContent(child_element, note.getNoteText(), write_ar_object=False)
            noteType_value = note.getNoteType()
            if noteType_value is not None:
                child_element.attrib["NOTE-TYPE"] = noteType_value.getValue()
            self.writeVariationPointCapable(child_element, note)

    def setTraceableText(self, element: ET.Element, key: str, traceable_text: Optional[TraceableText]):
        if traceable_text is not None:
            child_element = ET.SubElement(element, key)
            # XSD group TRACEABLE-TEXT (AUTOSAR_00052.xsd): the class is a full
            # Identifiable (writeIdentifiable called explicitly below) and the
            # DOCUMENTATION-BLOCK content follows INLINE — the TEXT wrapper is a
            # fabrication, and the block's S/T have no attribute home here.
            self.writeIdentifiable(child_element, traceable_text)
            self.writeTraceableLevel(child_element, traceable_text)
            self.writeDocumentationBlockContent(child_element, traceable_text.getText(), write_ar_object=False)

    def setTraceableTable(self, element: ET.Element, key: str, traceable_table: Optional[TraceableTable]):
        if traceable_table is not None:
            child_element = ET.SubElement(element, key)
            # SI/VIEW (DOCUMENT-VIEW-SELECTABLE) and BREAK/KEEP-WITH-PREVIOUS (PAGINATEABLE) are
            # written as plain attributes: writeDocumentViewSelectable/writePaginateable would
            # re-invoke writeARObject on top of the explicit writeIdentifiable call (Rule 0013.1).
            si_value = traceable_table.getSi()
            if si_value is not None:
                child_element.attrib["SI"] = si_value.getValue()
            view_value = traceable_table.getView()
            if view_value is not None:
                child_element.attrib["VIEW"] = view_value.getValue()
            self.writeIdentifiable(child_element, traceable_table)
            self.writeTraceableLevel(child_element, traceable_table)
            break_value = traceable_table.getBreak()
            if break_value is not None:
                child_element.attrib["BREAK"] = break_value.getValue()
            keepWithPrevious_value = traceable_table.getKeepWithPrevious()
            if keepWithPrevious_value is not None:
                child_element.attrib["KEEP-WITH-PREVIOUS"] = keepWithPrevious_value.getValue()
            table = traceable_table.getTable()
            if table is not None:
                table_element = ET.SubElement(child_element, "TABLE")
                self.writeTable(table_element, table)

    def setStructuredReq(self, element: ET.Element, structured_req: Optional[StructuredReq]):
        if structured_req is not None:
            child_element = ET.SubElement(element, "STRUCTURED-REQ")
            self.writeIdentifiable(child_element, structured_req, write_variation_point=False)
            self.writeTraceableLevel(child_element, structured_req)
            self.setChildElementOptionalLiteral(child_element, "DATE", structured_req.getDate())
            self.setChildElementOptionalLiteral(child_element, "ISSUED-BY", structured_req.getIssuedBy())
            self.setChildElementOptionalLiteral(child_element, "TYPE", structured_req.getType())
            self.setChildElementOptionalLiteral(child_element, "IMPORTANCE", structured_req.getImportance())
            self.writeDocumentationBlock(child_element, "DESCRIPTION", structured_req.getDescription())
            self.writeDocumentationBlock(child_element, "RATIONALE", structured_req.getRationale())
            applies_to = structured_req.getAppliesTos()
            if len(applies_to) > 0:
                applies_to_tag = ET.SubElement(child_element, "APPLIES-TO-DEPENDENCIES")
                for value in applies_to:
                    applies_to_element = ET.SubElement(applies_to_tag, "APPLIES-TO")
                    applies_to_element.text = value.getValue()
            self.writeDocumentationBlock(child_element, "DEPENDENCIES", structured_req.getDependencies())
            self.writeDocumentationBlock(child_element, "USE-CASE", structured_req.getUseCase())
            self.writeDocumentationBlock(child_element, "CONFLICTS", structured_req.getConflicts())
            self.writeDocumentationBlock(child_element, "SUPPORTING-MATERIAL", structured_req.getSupportingMaterial())
            self.writeDocumentationBlock(child_element, "REMARK", structured_req.getRemark())
            tested_item_refs = structured_req.getTestedItemRefs()
            if len(tested_item_refs) > 0:
                refs_tag = ET.SubElement(child_element, "TESTED-ITEM-REFS")
                for tested_item_ref in tested_item_refs:
                    ref_tag = ET.SubElement(refs_tag, "TESTED-ITEM-REF")
                    dest = tested_item_ref.getDest()
                    if dest is not None:
                        ref_tag.attrib["DEST"] = dest
                    ref_tag.text = tested_item_ref.getValue()
            self.writeVariationPoint(child_element, structured_req.getVariationPoint())

    def setMultiLanguageVerbatim(self, element: ET.Element, key: str, verbatim: Optional[MultiLanguageVerbatim]):
        if verbatim is not None:
            child_element = ET.SubElement(element, key)
            self.writePaginateable(child_element, verbatim)
            allowBreak_value = verbatim.getAllowBreak()
            if allowBreak_value is not None:
                child_element.attrib["ALLOW-BREAK"] = allowBreak_value.getValue()
            float_value = verbatim.getFloat()
            if float_value is not None:
                child_element.attrib["FLOAT"] = float_value.getValue()
            helpEntry_value = verbatim.getHelpEntry()
            if helpEntry_value is not None:
                child_element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
            pgwide_value = verbatim.getPgwide()
            if pgwide_value is not None:
                child_element.attrib["PGWIDE"] = pgwide_value.getValue()
            for l5 in verbatim.getL5s():
                self.setLVerbatim(child_element, l5)
            self.writeVariationPointCapable(child_element, verbatim)

    def setLVerbatim(self, element: ET.Element, text: LVerbatim):
        child_element = self.setLanguageSpecific(element, "L-5", text)
        self.writeWhitespaceControlled(child_element, text)
        self.writeMixedContentForVerbatim(child_element, text)

    def setMsrQueryProps(self, element: ET.Element, msr_query_props: Optional[MsrQueryProps]):
        if msr_query_props is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-PROPS")
            self.writeARObject(child_element, msr_query_props)
            self.setChildElementOptionalLiteral(child_element, "MSR-QUERY-NAME", msr_query_props.getMsrQueryName())
            for msr_query_arg in msr_query_props.getMsrQueryArgs():
                self.setMsrQueryArg(child_element, msr_query_arg)
            self.setChildElementOptionalLiteral(child_element, "COMMENT", msr_query_props.getComment())

    def setMsrQueryArg(self, element: ET.Element, msr_query_arg: MsrQueryArg):
        # The XSD MSR-QUERY-ARG complexType is a simpleContent extension of
        # STRING--SIMPLE (AUTOSAR_00052.xsd): the arg value is the element TEXT and
        # si is an attribute — child elements are schema-invalid.
        child_element = ET.SubElement(element, "MSR-QUERY-ARG")
        self.writeARObject(child_element, msr_query_arg)
        arg_value = msr_query_arg.getArg()
        if arg_value is not None:
            child_element.text = arg_value.getValue()
        si_value = msr_query_arg.getSi()
        if si_value is not None:
            child_element.attrib["SI"] = si_value.getValue()

    def writeGeneralAnnotation(self, element: ET.Element, annotation: Annotation):
        self.setMultiLongName(element, "LABEL", annotation.getLabel())
        self.setChildElementOptionalString(element, "ANNOTATION-ORIGIN", annotation.getAnnotationOrigin())
        self.writeDocumentationBlock(element, "ANNOTATION-TEXT", annotation.getAnnotationText())

    def setAnnotations(self, element: ET.Element, annotations: List[Annotation]):
        if len(annotations) > 0:
            annotations_tag = ET.SubElement(element, "ANNOTATIONS")
            for annotation in annotations:
                annotation_tag = ET.SubElement(annotations_tag, "ANNOTATION")
                self.writeGeneralAnnotation(annotation_tag, annotation)

    def writeSwCalprmAxisTypeProps(self, element: ET.Element, props: SwCalprmAxisTypeProps):
        self.setChildElementOptionalFloatValue(element, "MAX-GRADIENT", props.getMaxGradient())
        self.setChildElementOptionalEnumValue(element, "MONOTONY", props.getMonotony())

    def setSwAxisIndividual(self, element: ET.Element, props: SwAxisIndividual):
        child_element = ET.SubElement(element, "SW-AXIS-INDIVIDUAL")
        self.writeARObject(child_element, props)
        self.writeSwCalprmAxisTypeProps(child_element, props)
        self.setChildElementOptionalRefType(child_element, "INPUT-VARIABLE-TYPE-REF", props.getInputVariableTypeRef())
        if props.getSwVariableRefs():
            variables_element = ET.SubElement(child_element, "SW-VARIABLE-REFS")
            for variable in props.getSwVariableRefs():
                self.writeSwVariableRefProxyContent(variables_element, variable)
        self.setChildElementOptionalRefType(child_element, "COMPU-METHOD-REF", props.getCompuMethodRef())
        self.setChildElementOptionalRefType(child_element, "UNIT-REF", props.getUnitRef())
        self.setChildElementOptionalNumericalValue(child_element, "SW-MAX-AXIS-POINTS", props.getSwMaxAxisPoints())
        self.setChildElementOptionalNumericalValue(child_element, "SW-MIN-AXIS-POINTS", props.getSwMinAxisPoints())
        self.setChildElementOptionalRefType(child_element, "DATA-CONSTR-REF", props.getDataConstrRef())
        swAxisGeneric_value = props.getSwAxisGeneric()
        if swAxisGeneric_value is not None:
            self.setSwAxisGeneric(child_element, swAxisGeneric_value)

    def setSwAxisGeneric(self, element: ET.Element, axis: Optional[SwAxisGeneric]):
        if axis is not None:
            child_element = ET.SubElement(element, "SW-AXIS-GENERIC")
            self.writeARObject(child_element, axis)
            self.setChildElementOptionalRefType(child_element, "SW-AXIS-TYPE-REF", axis.getSwAxisTypeRef())
            if axis.getSwGenericAxisParams():
                params_wrapper = ET.SubElement(child_element, "SW-GENERIC-AXIS-PARAMS")
                for param in axis.getSwGenericAxisParams():
                    self.setSwGenericAxisParam(params_wrapper, param)

    def setSwGenericAxisParam(self, element: ET.Element, param: SwGenericAxisParam):
        param_element = ET.SubElement(element, "SW-GENERIC-AXIS-PARAM")
        self.writeARObject(param_element, param)
        self.setChildElementOptionalRefType(param_element, "SW-GENERIC-AXIS-PARAM-TYPE-REF", param.getSwGenericAxisParamTypeRef())
        for vf in param.getVfs():
            self.setChildElementOptionalNumericalValue(param_element, "VF", vf)

    def setSwGenericAxisParamType(self, element: ET.Element, param_type: SwGenericAxisParamType):
        child_element = ET.SubElement(element, "SW-GENERIC-AXIS-PARAM-TYPE")
        self.writeIdentifiable(child_element, param_type)
        self.setChildElementOptionalRefType(child_element, "DATA-CONSTR-REF", param_type.getDataConstrRef())

    def setSwAxisGrouped(self, element: ET.Element, props: SwAxisGrouped):
        child_element = ET.SubElement(element, "SW-AXIS-GROUPED")
        self.writeARObject(child_element, props)
        self.writeSwCalprmAxisTypeProps(child_element, props)
        self.setChildElementOptionalRefType(child_element, "SHARED-AXIS-TYPE-REF", props.getSharedAxisTypeRef())
        self.setChildElementOptionalLiteral(child_element, "SW-AXIS-INDEX", props.getSwAxisIndex())
        self.writeSwCalprmRefProxyContent(child_element, props.getSwCalprmRef())

    def setSwCalprmAxis(self, element: ET.Element, axis: SwCalprmAxis):
        if axis is not None:
            child_element = ET.SubElement(element, "SW-CALPRM-AXIS")
            self.setChildElementOptionalLiteral(child_element, "SW-AXIS-INDEX", axis.getSwAxisIndex())
            self.setChildElementOptionalEnumValue(child_element, "CATEGORY", axis.getCategory())
            axis_props = axis.getSwCalprmAxisTypeProps()
            if axis_props is not None:
                if isinstance(axis_props, SwAxisIndividual):
                    self.setSwAxisIndividual(child_element, axis_props)
                elif isinstance(axis_props, SwAxisGrouped):
                    self.setSwAxisGrouped(child_element, axis_props)
                else:
                    self.notImplemented("Unsupported SwCalprmAxisTypeProps %s" % type(axis_props))
            self.setChildElementOptionalEnumValue(child_element, "SW-CALIBRATION-ACCESS", axis.getSwCalibrationAccess())
            self.setChildElementOptionalLiteral(child_element, "DISPLAY-FORMAT", axis.getDisplayFormat())

    def setSwCalprmAxisSet(self, element: ET.Element, key: str, set: Optional[SwCalprmAxisSet]):
        if set is not None:
            axises = set.getSwCalprmAxises()
            if len(axises) > 0:
                child_element = ET.SubElement(element, key)
                for axis in axises:
                    self.setSwCalprmAxis(child_element, axis)

    def setSwPointerTargetProps(self, element: ET.Element, key: str, props: Optional[SwPointerTargetProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            self.setChildElementOptionalLiteral(child_element, "TARGET-CATEGORY", props.getTargetCategory())
            self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
            self.setChildElementOptionalRefType(child_element, "FUNCTION-POINTER-SIGNATURE-REF", props.getFunctionPointerSignatureRef())

    def setSwDataDefProps(self, element: ET.Element, key: str, props: Optional[SwDataDefProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            sw_data_def_props_variants_tag = ET.SubElement(child_element, "SW-DATA-DEF-PROPS-VARIANTS")
            conditional_tag = ET.SubElement(sw_data_def_props_variants_tag, "SW-DATA-DEF-PROPS-CONDITIONAL")
            self.setChildElementOptionalEnumValue(conditional_tag, "DISPLAY-PRESENTATION", props.getDisplayPresentation())
            self.setChildElementOptionalFloatValue(conditional_tag, "STEP-SIZE", props.getStepSize())
            self.setSwValueBlockSizeMults(conditional_tag, props.getSwValueBlockSizeMults())
            self.setAnnotations(conditional_tag, props.getAnnotations())
            self.setChildElementOptionalRefType(conditional_tag, "SW-ADDR-METHOD-REF", props.getSwAddrMethodRef())
            self.setChildElementOptionalLiteral(conditional_tag, "SW-ALIGNMENT", props.getSwAlignment())
            self.setChildElementOptionalRefType(conditional_tag, "BASE-TYPE-REF", props.getBaseTypeRef())
            self.setSwBitRepresentation(conditional_tag, props.getSwBitRepresentation())
            self.setChildElementOptionalEnumValue(conditional_tag, "SW-CALIBRATION-ACCESS", props.getSwCalibrationAccess())
            self.setChildElementOptionalNumericalValue(conditional_tag, "SW-VALUE-BLOCK-SIZE", props.getSwValueBlockSize())
            self.setSwCalprmAxisSet(conditional_tag, "SW-CALPRM-AXIS-SET", props.getSwCalprmAxisSet())
            self.setSwTextProps(conditional_tag, props.getSwTextProps())
            self.setSwComparisonVariables(conditional_tag, props.getSwComparisonVariables())
            self.setChildElementOptionalRefType(conditional_tag, "COMPU-METHOD-REF", props.getCompuMethodRef())
            self.setChildElementOptionalRefType(conditional_tag, "DATA-CONSTR-REF", props.getDataConstrRef())
            self.setSwDataDependency(conditional_tag, props.getSwDataDependency())
            self.setChildElementOptionalLiteral(conditional_tag, "DISPLAY-FORMAT", props.getDisplayFormat())
            self.setChildElementOptionalRefType(conditional_tag, "IMPLEMENTATION-DATA-TYPE-REF", props.getImplementationDataTypeRef())
            self.setSwHostVariable(conditional_tag, props.getSwHostVariable())
            self.setChildElementOptionalEnumValue(conditional_tag, "SW-IMPL-POLICY", props.getSwImplPolicy())
            self.setChildElementOptionalLiteral(conditional_tag, "ADDITIONAL-NATIVE-TYPE-QUALIFIER", props.getAdditionalNativeTypeQualifier())
            self.setChildElementOptionalNumericalValue(conditional_tag, "SW-INTENDED-RESOLUTION", props.getSwIntendedResolution())
            self.setChildElementOptionalLiteral(conditional_tag, "SW-INTERPOLATION-METHOD", props.getSwInterpolationMethod())
            self.setChildValueSpecification(conditional_tag, "INVALID-VALUE", props.getInvalidValue())
            self.setChildElementOptionalBooleanValue(conditional_tag, "SW-IS-VIRTUAL", props.getSwIsVirtual())
            self.setSwPointerTargetProps(conditional_tag, "SW-POINTER-TARGET-PROPS", props.getSwPointerTargetProps())
            self.setChildElementOptionalRefType(conditional_tag, "SW-RECORD-LAYOUT-REF", props.getSwRecordLayoutRef())
            self.setMultidimensionalTime(conditional_tag, "SW-REFRESH-TIMING", props.getSwRefreshTiming())
            self.setChildElementOptionalRefType(conditional_tag, "UNIT-REF", props.getUnitRef())
            self.setChildElementOptionalRefType(conditional_tag, "VALUE-AXIS-DATA-TYPE-REF", props.getValueAxisDataTypeRef())

    def setSwBitRepresentation(self, element: ET.Element, bit_representation: Optional[SwBitRepresentation]):
        if bit_representation is not None:
            child_element = ET.SubElement(element, "SW-BIT-REPRESENTATION")
            self.writeARObject(child_element, bit_representation)
            self.setChildElementOptionalIntegerValue(child_element, "BIT-POSITION", bit_representation.getBitPosition())
            self.setChildElementOptionalIntegerValue(child_element, "NUMBER-OF-BITS", bit_representation.getNumberOfBits())

    def setSwComparisonVariables(self, element: ET.Element, comparison_variables: List[SwVariableRefProxy]):
        if len(comparison_variables) > 0:
            comparison_variables_element = ET.SubElement(element, "SW-COMPARISON-VARIABLES")
            for comparison_variable in comparison_variables:
                self.writeSwVariableRefProxyContent(comparison_variables_element, comparison_variable)

    def setSwHostVariable(self, element: ET.Element, host_variable: Optional[SwVariableRefProxy]):
        if host_variable is not None:
            self.setSwVariableRefProxy(element, "SW-HOST-VARIABLE", host_variable)

    def setSwVariableRefProxy(self, element: ET.Element, key: str, proxy: Optional[SwVariableRefProxy]):
        if proxy is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, proxy)
            self.writeSwVariableRefProxyContent(child_element, proxy)

    def writeSwVariableRefProxyContent(self, element: ET.Element, proxy: Optional[SwVariableRefProxy]):
        """Write the SW-VARIABLE-REF-PROXY group members (AUTOSAR-VARIABLE, MC-DATA-INSTANCE-VAR-REF) inline."""
        if proxy is not None:
            self.setAutosarVariableRef(element, "AUTOSAR-VARIABLE", proxy.getAutosarVariable())
            self.setChildElementOptionalRefType(element, "MC-DATA-INSTANCE-VAR-REF", proxy.getMcDataInstanceVarRef())

    def writeSwCalprmRefProxyContent(self, element: ET.Element, proxy: Optional[SwCalprmRefProxy]):
        """Write the SW-CALPRM-REF-PROXY group members (AR-PARAMETER, MC-DATA-INSTANCE-REF) inline."""
        if proxy is not None:
            self.setAutosarParameterRef(element, "AR-PARAMETER", proxy.getArParameter())
            self.setChildElementOptionalRefType(element, "MC-DATA-INSTANCE-REF", proxy.getMcDataInstanceRef())

    def setSwDataDependency(self, element: ET.Element, dependency: Optional[SwDataDependency]):
        if dependency is not None:
            dependency_element = ET.SubElement(element, "SW-DATA-DEPENDENCY")
            self.writeARObject(dependency_element, dependency)
            formula = dependency.getSwDataDependencyFormula()
            if formula is not None:
                formula_element = ET.SubElement(dependency_element, "SW-DATA-DEPENDENCY-FORMULA")
                self.writeARObject(formula_element, formula)
                level_value = formula.getLevel()
                if level_value is not None:
                    formula_element.set("LEVEL", level_value.value)
                self.writeMixedStringText(formula_element, formula)
            args = dependency.getSwDataDependencyArgs()
            if args is not None:
                args_element = ET.SubElement(dependency_element, "SW-DATA-DEPENDENCY-ARGS")
                self.writeARObject(args_element, args)
                self.writeSwCalprmRefProxyContent(args_element, args.getSwCalprmRef())
                self.writeSwVariableRefProxyContent(args_element, args.getSwVariable())

    def setSwTextProps(self, element: ET.Element, props: Optional[SwTextProps]):
        if props is not None:
            child_element = ET.SubElement(element, "SW-TEXT-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", props.getArraySizeSemantics())
            self.setChildElementOptionalIntegerValue(child_element, "SW-MAX-TEXT-SIZE", props.getSwMaxTextSize())
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", props.getBaseTypeRef())
            self.setChildElementOptionalIntegerValue(child_element, "SW-FILL-CHARACTER", props.getSwFillCharacter())

    def setApplicationDataType(self, element: ET.Element, data_type: ApplicationDataType):
        self.writeAutosarDataType(element, data_type)

    def setApplicationCompositeDataType(self, element: ET.Element, data_type: ApplicationCompositeDataType):
        self.setApplicationDataType(element, data_type)

    def writeAutosarDataType(self, element: ET.Element, data_type: AutosarDataType):
        self.writeARElement(element, data_type)
        self.setSwDataDefProps(element, "SW-DATA-DEF-PROPS", data_type.getSwDataDefProps())

    def writeApplicationPrimitiveDataType(self, element: ET.Element, data_type: ApplicationPrimitiveDataType):
        self.logger.debug("writeApplicationPrimitiveDataType %s" % data_type.getShortName())
        data_type_tag = ET.SubElement(element, "APPLICATION-PRIMITIVE-DATA-TYPE")
        self.setApplicationDataType(data_type_tag, data_type)

    def writeDataPrototype(self, element: ET.Element, prototype: DataPrototype):
        self.writeIdentifiable(element, prototype)
        self.setSwDataDefProps(element, "SW-DATA-DEF-PROPS", prototype.getSwDataDefProps())

    def writeApplicationCompositeElementDataPrototype(self, element: ET.Element, prototype: ApplicationCompositeElementDataPrototype):
        self.writeDataPrototype(element, prototype)
        self.setChildElementOptionalRefType(element, "TYPE-TREF", prototype.getTypeTRef())

    def writeApplicationRecordElement(self, element: ET.Element, prototype: ApplicationRecordElement):
        child_element = ET.SubElement(element, "APPLICATION-RECORD-ELEMENT")
        self.writeApplicationCompositeElementDataPrototype(child_element, prototype)
        self.setChildElementOptionalBooleanValue(child_element, "IS-OPTIONAL", prototype.getIsOptional())

    def writeApplicationRecordDataTypeElements(self, element: ET.Element, data_type: ApplicationRecordDataType):
        record_elements = data_type.getElements()
        if len(record_elements) > 0:
            child_element = ET.SubElement(element, "ELEMENTS")
            for record_element in record_elements:
                if isinstance(record_element, ApplicationRecordElement):
                    self.writeApplicationRecordElement(child_element, record_element)
                else:
                    self.notImplemented("Unsupported ApplicationRecordDataType Element <%s>" % type(record_element))

    def writeApplicationRecordDataType(self, element: ET.Element, data_type: ApplicationRecordDataType):
        data_type_tag = ET.SubElement(element, "APPLICATION-RECORD-DATA-TYPE")
        self.setApplicationDataType(data_type_tag, data_type)
        self.writeApplicationRecordDataTypeElements(data_type_tag, data_type)

    def setBaseTypeDirectDefinition(self, element: ET.Element, base_type_definition: BaseTypeDirectDefinition):
        self.setChildElementOptionalPositiveInteger(element, "BASE-TYPE-SIZE", cast(Integer, base_type_definition.getBaseTypeSize()))
        self.setChildElementOptionalLiteral(element, "BASE-TYPE-ENCODING", base_type_definition.getBaseTypeEncoding())
        self.setChildElementOptionalPositiveInteger(element, "MEM-ALIGNMENT", base_type_definition.getMemAlignment())
        self.setChildElementOptionalEnumValue(element, "BYTE-ORDER", base_type_definition.getByteOrder())
        self.setChildElementOptionalLiteral(element, "NATIVE-DECLARATION", base_type_definition.getNativeDeclaration())

    def writeSwBaseType(self, element: ET.Element, base_type: SwBaseType):
        data_type_tag = ET.SubElement(element, "SW-BASE-TYPE")
        self.writeIdentifiable(data_type_tag, base_type)
        self.setBaseTypeDirectDefinition(data_type_tag, base_type.getBaseTypeDefinition())

    def writeCompuScaleConstantContents(self, element: ET.Element, contents: CompuScaleConstantContents):
        compu_const_tag = ET.SubElement(element, "COMPU-CONST")
        compu_const_content = contents.compuConst
        if compu_const_content is not None and isinstance(compu_const_content.compuConstContentType, CompuConstTextContent):
            self.setChildElementOptionalLiteral(compu_const_tag, "VT", compu_const_content.compuConstContentType.vt)

    def writeCompuNominatorDenominator(self, element: ET.Element, key: str, parent: CompuNominatorDenominator):
        child_element = ET.SubElement(element, key)
        self.writeARObject(child_element, parent)
        for v in parent.getVs():
            v_tag = ET.SubElement(child_element, "V")
            v_tag.text = str(v)

    def writeCompuScaleRationalFormula(self, element: ET.Element, contents: CompuScaleRationalFormula):
        if contents.compuRationalCoeffs is not None:
            coeffs_tag = ET.SubElement(element, "COMPU-RATIONAL-COEFFS")
            if contents.compuRationalCoeffs.compuNumerator:
                self.writeCompuNominatorDenominator(coeffs_tag, "COMPU-NUMERATOR", contents.compuRationalCoeffs.compuNumerator)
            if contents.compuRationalCoeffs.compuDenominator:
                self.writeCompuNominatorDenominator(coeffs_tag, "COMPU-DENOMINATOR", contents.compuRationalCoeffs.compuDenominator)

    def writeCompuScaleContents(self, element: ET.Element, compu_scale: CompuScale):
        if compu_scale.compuScaleContents is None:
            return
        if isinstance(compu_scale.compuScaleContents, CompuScaleConstantContents):
            self.writeCompuScaleConstantContents(element, compu_scale.compuScaleContents)
        elif isinstance(compu_scale.compuScaleContents, CompuScaleRationalFormula):
            self.writeCompuScaleRationalFormula(element, compu_scale.compuScaleContents)
        else:
            self.notImplemented("Unsupported CompuScaleContents %s" % type(compu_scale.compuScaleContents))

    def setCompuConstContent(self, element: ET.Element, content: Optional[CompuConstContent]):
        if content is not None:
            if isinstance(content, CompuConstFormulaContent):
                self.setChildElementOptionalNumericalValue(element, "VF", content.getVf())
            elif isinstance(content, CompuConstNumericContent):
                self.setChildElementOptionalNumericalValue(element, "V", content.getV())
            elif isinstance(content, CompuConstTextContent):
                self.setChildElementOptionalLiteral(element, "VT", content.getVt())
            else:
                self.notImplemented("Unsupported CompuConstContent <%s>" % type(content))

    def writeCompuScale(self, element: ET.Element, key: str, compu_scale: CompuScale):
        if compu_scale is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu_scale)
            self.setChildElementOptionalLiteral(child_element, "A-2-L-DISPLAY-TEXT", compu_scale.getA2lDisplayText())
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", compu_scale.getShortLabel())
            self.setChildElementOptionalLiteral(child_element, "SYMBOL", compu_scale.getSymbol())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", compu_scale.getDesc())
            self.setChildElementOptionalPositiveInteger(child_element, "MASK", cast(Integer, compu_scale.getMask()))
            self.setChildLimitElement(child_element, "LOWER-LIMIT", compu_scale.getLowerLimit())
            self.setChildLimitElement(child_element, "UPPER-LIMIT", compu_scale.getUpperLimit())
            self.setCompuConst(child_element, "COMPU-INVERSE-VALUE", compu_scale.getCompuInverseValue())
            self.writeCompuScaleContents(child_element, compu_scale)

    def setCompuScales(self, element: ET.Element, compu_scales: CompuScales):
        if compu_scales is not None:
            child_element = ET.SubElement(element, "COMPU-SCALES")
            for compu_scale in compu_scales.getCompuScales():
                self.writeCompuScale(child_element, "COMPU-SCALE", compu_scale)

    def setCompuConst(self, element: ET.Element, key: str, compu_const: Optional[CompuConst]):
        if compu_const is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu_const)
            self.setCompuConstContent(child_element, compu_const.getCompuConstContentType())

    def setCompu(self, element: ET.Element, key: str, compu: Optional[Compu]):
        if compu is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu)
            self.setCompuScales(child_element, cast(CompuScales, compu.getCompuContent()))
            self.setCompuConst(child_element, "COMPU-DEFAULT-VALUE", compu.getCompuDefaultValue())

    def writeCompuMethod(self, element: ET.Element, compu_method: CompuMethod):
        child_element = ET.SubElement(element, "COMPU-METHOD")
        self.logger.debug("write CompuMethods %s" % compu_method.getShortName())
        self.writeIdentifiable(child_element, compu_method)
        self.setChildElementOptionalLiteral(child_element, "DISPLAY-FORMAT", compu_method.getDisplayFormat())
        self.setChildElementOptionalRefType(child_element, "UNIT-REF", compu_method.getUnitRef())
        self.setCompu(child_element, "COMPU-INTERNAL-TO-PHYS", compu_method.getCompuInternalToPhys())
        self.setCompu(child_element, "COMPU-PHYS-TO-INTERNAL", compu_method.getCompuPhysToInternal())

    def writeApplicationValueSpecification(self, element: ET.Element, value_spec: ApplicationValueSpecification):
        if value_spec is not None:
            child_element = ET.SubElement(element, "APPLICATION-VALUE-SPECIFICATION")
            self.writeValueSpecification(child_element, value_spec)
            self.setChildElementOptionalIdentifier(child_element, "CATEGORY", value_spec.getCategory())
            axis_conts = value_spec.getSwAxisConts()
            if len(axis_conts) > 0:
                axis_conts_tag = ET.SubElement(child_element, "SW-AXIS-CONTS")
                for axis_cont in axis_conts:
                    self.writeSwAxisCont(axis_conts_tag, axis_cont)
            self.writeSwValueCont(child_element, value_spec.getSwValueCont())

    def writeSwAxisCont(self, element: ET.Element, axis_cont: SwAxisCont):
        if axis_cont is not None:
            child_element = ET.SubElement(element, "SW-AXIS-CONT")
            self.writeARObject(child_element, axis_cont)
            self.setChildElementOptionalEnumValue(child_element, "CATEGORY", axis_cont.getCategory())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", axis_cont.getUnitRef())
            self.setSingleLanguageUnitNames(child_element, "UNIT-DISPLAY-NAME", axis_cont.getUnitDisplayName())
            self.setChildElementOptionalAxisIndexType(child_element, "SW-AXIS-INDEX", axis_cont.getSwAxisIndex())
            self.setValueList(child_element, "SW-ARRAYSIZE", axis_cont.getSwArraysize())
            self.setSwValues(child_element, "SW-VALUES-PHYS", axis_cont.getSwValuesPhys())

    def writeNumericalOrText(self, element: ET.Element, key: str, not_text: Optional[NumericalOrText]):
        if not_text is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, not_text)
            self.setChildElementOptionalNumericalValue(child_element, "VF", not_text.getVf())
            self.setChildElementOptionalString(child_element, "VT", not_text.getVt())
            self.writeVariationPointCapable(child_element, not_text)

    def writeRecordValueSpecification(self, element: ET.Element, spec: RecordValueSpecification):
        child_element = ET.SubElement(element, "RECORD-VALUE-SPECIFICATION")
        self.writeARObject(child_element, spec)
        self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", spec.getShortLabel())
        fields = spec.getFields()
        if len(fields) > 0:
            fields_tag = ET.SubElement(child_element, "FIELDS")
            for field in fields:
                if isinstance(field, ApplicationValueSpecification):
                    self.writeApplicationValueSpecification(fields_tag, field)
                elif isinstance(field, ApplicationRuleBasedValueSpecification):
                    self.writeApplicationRuleBasedValueSpecification(fields_tag, field)
                elif isinstance(field, CompositeRuleBasedValueSpecification):
                    self.writeCompositeRuleBasedValueSpecification(fields_tag, field)
                elif isinstance(field, NumericalValueSpecification):
                    self.writeNumericalValueSpecification(fields_tag, field)
                elif isinstance(field, TextValueSpecification):
                    self.writeTextValueSpecification(fields_tag, field)
                elif isinstance(field, ArrayValueSpecification):
                    self.writeArrayValueSpecification(fields_tag, field)
                elif isinstance(field, RecordValueSpecification):
                    self.writeRecordValueSpecification(fields_tag, field)
                elif isinstance(field, NotAvailableValueSpecification):
                    self.writeNotAvailableValueSpecification(fields_tag, field)
                else:
                    self.notImplemented("Unsupported Field <%s>" % type(field))

    def writeConstantSpecification(self, element: ET.Element, spec: ConstantSpecification):
        spec_tag = ET.SubElement(element, "CONSTANT-SPECIFICATION")
        self.writeIdentifiable(spec_tag, spec)

        valueSpec_value = spec.getValueSpec()
        if valueSpec_value is not None:
            self.setChildValueSpecification(spec_tag, "VALUE-SPEC", valueSpec_value)

    def setInternalConstrs(self, element: ET.Element, constrs: Optional[InternalConstrs]):
        if constrs is not None:
            constrs_tag = ET.SubElement(element, "INTERNAL-CONSTRS")
            self.writeARObject(constrs_tag, constrs)
            lowerLimit_value = constrs.getLowerLimit()
            if lowerLimit_value is not None:
                self.setChildLimitElement(constrs_tag, "LOWER-LIMIT", lowerLimit_value)
            upperLimit_value = constrs.getUpperLimit()
            if upperLimit_value is not None:
                self.setChildLimitElement(constrs_tag, "UPPER-LIMIT", upperLimit_value)
            scale_constrs = constrs.getScaleConstrs()
            if len(scale_constrs) > 0:
                scales_element = ET.SubElement(constrs_tag, "SCALE-CONSTRS")
                for scale_constr in scale_constrs:
                    self.setScaleConstr(scales_element, "SCALE-CONSTR", scale_constr)
            self.setChildElementOptionalNumericalValue(constrs_tag, "MAX-GRADIENT", constrs.getMaxGradient())
            self.setChildElementOptionalNumericalValue(constrs_tag, "MAX-DIFF", constrs.getMaxDiff())
            self.setChildElementOptionalEnumValue(constrs_tag, "MONOTONY", constrs.getMonotony())

    def setScaleConstr(self, element: ET.Element, key: str, scale_constr: ScaleConstr):
        if scale_constr is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, scale_constr)
            self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", scale_constr.getShortLabel())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", scale_constr.getDesc())
            lowerLimit_value = scale_constr.getLowerLimit()
            if lowerLimit_value is not None:
                self.setChildLimitElement(child_element, "LOWER-LIMIT", lowerLimit_value)
            upperLimit_value = scale_constr.getUpperLimit()
            if upperLimit_value is not None:
                self.setChildLimitElement(child_element, "UPPER-LIMIT", upperLimit_value)
            validity_value = scale_constr.getValidity()
            if validity_value is not None:
                child_element.set("VALIDITY", validity_value.getValue())

    def setPhysConstrs(self, element: ET.Element, constrs: Optional[PhysConstrs]):
        if constrs is not None:
            child_element = ET.SubElement(element, "PHYS-CONSTRS")
            self.writeARObject(child_element, constrs)
            lowerLimit_value = constrs.getLowerLimit()
            if lowerLimit_value is not None:
                self.setChildLimitElement(child_element, "LOWER-LIMIT", lowerLimit_value)
            upperLimit_value = constrs.getUpperLimit()
            if upperLimit_value is not None:
                self.setChildLimitElement(child_element, "UPPER-LIMIT", upperLimit_value)
            scale_constrs = constrs.getScaleConstrs()
            if len(scale_constrs) > 0:
                scales_element = ET.SubElement(child_element, "SCALE-CONSTRS")
                for scale_constr in scale_constrs:
                    self.setScaleConstr(scales_element, "SCALE-CONSTR", scale_constr)
            self.setChildElementOptionalNumericalValue(child_element, "MAX-GRADIENT", constrs.getMaxGradient())
            self.setChildElementOptionalNumericalValue(child_element, "MAX-DIFF", constrs.getMaxDiff())
            self.setChildElementOptionalEnumValue(child_element, "MONOTONY", constrs.getMonotony())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", constrs.getUnitRef())

    def writeDataConstrRules(self, element: ET.Element, parent: DataConstr):
        rules = parent.getDataConstrRules()
        if len(rules) > 0:
            rules_tag = ET.SubElement(element, "DATA-CONSTR-RULES")
            for rule in rules:
                child_element = ET.SubElement(rules_tag, "DATA-CONSTR-RULE")
                self.writeARObject(child_element, rule)
                self.setChildElementOptionalIntegerValue(child_element, "CONSTR-LEVEL", rule.getConstrLevel())
                self.setPhysConstrs(child_element, rule.getPhysConstrs())
                self.setInternalConstrs(child_element, rule.getInternalConstrs())

    def writeDataConstr(self, element: ET.Element, constr: DataConstr):
        child_element = ET.SubElement(element, "DATA-CONSTR")
        self.writeIdentifiable(child_element, constr)
        self.writeDataConstrRules(child_element, constr)

    def writeUnit(self, element: ET.Element, unit: Unit):
        self.logger.debug("writeUnit %s" % unit.getShortName())
        child_element = ET.SubElement(element, "UNIT")
        self.writeIdentifiable(child_element, unit)
        self.setSingleLanguageUnitNames(child_element, "DISPLAY-NAME", unit.getDisplayName())
        self.setChildElementOptionalFloatValue(child_element, "FACTOR-SI-TO-UNIT", unit.getFactorSiToUnit())
        self.setChildElementOptionalFloatValue(child_element, "OFFSET-SI-TO-UNIT", unit.getOffsetSiToUnit())
        self.setChildElementOptionalRefType(child_element, "PHYSICAL-DIMENSION-REF", unit.getPhysicalDimensionRef())

    def writeUnitGroup(self, element: ET.Element, unit_group: UnitGroup):
        self.logger.debug("writeUnitGroup %s" % unit_group.getShortName())
        child_element = ET.SubElement(element, "UNIT-GROUP")
        self.writeIdentifiable(child_element, unit_group)
        refs = unit_group.getUnitRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "UNIT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "UNIT-REF", ref)

    def writeCalibrationParameterValue(self, element: ET.Element, value: CalibrationParameterValue):
        self.logger.debug("writeCalibrationParameterValue")
        child_element = ET.SubElement(element, "CALIBRATION-PARAMETER-VALUE")
        self.writeARObject(child_element, value)
        self.setChildValueSpecification(child_element, "APPL-INIT-VALUE", value.getApplInitValue())
        self.setChildValueSpecification(child_element, "IMPL-INIT-VALUE", value.getImplInitValue())
        self.setChildElementOptionalRefType(child_element, "INITIALIZED-PARAMETER-REF", value.getInitializedParameterRef())
        self.writeVariationPointCapable(child_element, value)

    def writeCalibrationParameterValueSet(self, element: ET.Element, calprm_value_set: CalibrationParameterValueSet):
        self.logger.debug("writeCalibrationParameterValueSet %s" % calprm_value_set.getShortName())
        child_element = ET.SubElement(element, "CALIBRATION-PARAMETER-VALUE-SET")
        self.writeIdentifiable(child_element, calprm_value_set)
        values = calprm_value_set.getCalibrationParameterValues()
        if len(values) > 0:
            values_element = ET.SubElement(child_element, "CALIBRATION-PARAMETER-VALUES")
            for value in values:
                self.writeCalibrationParameterValue(values_element, value)

    def setRModeInAtomicSwcInstanceRef(self, element: ET.Element, key: str, iref: RModeInAtomicSwcInstanceRef):
        child_element = ET.SubElement(element, key)
        self.writeARObject(child_element, iref)
        self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", iref.getContextPortRef())
        self.setChildElementOptionalRefType(child_element, "CONTEXT-MODE-DECLARATION-GROUP-PROTOTYPE-REF", iref.getContextModeDeclarationGroupPrototypeRef())  # noqa E501
        self.setChildElementOptionalRefType(child_element, "TARGET-MODE-DECLARATION-REF", iref.getTargetModeDeclarationRef())

    def setModeInBswModuleDescriptionInstanceRef(self, element: ET.Element, key: str, iref: ModeInBswModuleDescriptionInstanceRef):
        child_element = ET.SubElement(element, key)
        self.writeARObject(child_element, iref)
        self.setChildElementOptionalRefType(child_element, "CONTEXT-MODE-DECLARATION-GROUP-REF", iref.getContextModeDeclarationGroupRef())
        self.setChildElementOptionalRefType(child_element, "TARGET-MODE-REF", iref.getTargetModeRef())

    def setPOperationInAtomicSwcInstanceRef(self, element: ET.Element, key: str, iref: Optional[POperationInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", iref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-PROVIDED-OPERATION-REF", iref.getTargetProvidedOperationRef())

    def writeRTEEvent(self, element: ET.Element, event: RTEEvent):
        self.writeAbstractEvent(element, event)
        irefs = event.getDisabledModeIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "DISABLED-MODE-IREFS")
            for iref in irefs:
                self.setRModeInAtomicSwcInstanceRef(child_element, "DISABLED-MODE-IREF", iref)
        self.setChildElementOptionalRefType(element, "START-ON-EVENT-REF", event.getStartOnEventRef())

    def writeTimingEvent(self, element: ET.Element, event: TimingEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TIMING-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalTimeValue(child_element, "OFFSET", event.getOffset())
            self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())

    def writeOperationInvokedEvent(self, element: ET.Element, event: OperationInvokedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "OPERATION-INVOKED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setPOperationInAtomicSwcInstanceRef(child_element, "OPERATION-IREF", event.getOperationIRef())

    def writeSwcModeSwitchEvent(self, element: ET.Element, event: SwcModeSwitchEvent):
        if event is not None:
            child_element = ET.SubElement(element, "SWC-MODE-SWITCH-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalEnumValue(child_element, "ACTIVATION", event.getActivation())
            irefs = event.getModeIRefs()
            if len(irefs) > 0:
                mode_irefs_tag = ET.SubElement(child_element, "MODE-IREFS")
                for iref in irefs:
                    self.setRModeInAtomicSwcInstanceRef(mode_irefs_tag, "MODE-IREF", iref)

    def setRVariableInAtomicSwcInstanceRef(self, element: ET.Element, iref: Optional[RVariableInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, "DATA-IREF")
            self.setChildElementOptionalRefType(child_element, "CONTEXT-R-PORT-REF", iref.getContextRPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-ELEMENT-REF", iref.getTargetDataElementRef())

    def writeDataReceivedEvent(self, element: ET.Element, event: DataReceivedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-RECEIVED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setRVariableInAtomicSwcInstanceRef(child_element, event.getDataIRef())

    def writeDataReceiveErrorEvent(self, element: ET.Element, event: DataReceiveErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-RECEIVE-ERROR-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setRVariableInAtomicSwcInstanceRef(child_element, event.getDataIRef())

    def writeInternalTriggerOccurredEvent(self, element: ET.Element, event: InternalTriggerOccurredEvent):
        if event is not None:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGER-OCCURRED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeAsynchronousServerCallReturnsEvent(self, element: ET.Element, event: AsynchronousServerCallReturnsEvent):
        if event is not None:
            child_element = ET.SubElement(element, "ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeModeSwitchedAckEvent(self, element: ET.Element, event: ModeSwitchedAckEvent):
        if event is not None:
            child_element = ET.SubElement(element, "MODE-SWITCHED-ACK-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeBackgroundEvent(self, element: ET.Element, event: BackgroundEvent):
        if event is not None:
            child_element = ET.SubElement(element, "BACKGROUND-EVENT")
            self.writeRTEEvent(child_element, event)

    def writeDataSendCompletedEvent(self, element: ET.Element, event: DataSendCompletedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-SEND-COMPLETED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeDataWriteCompletedEvent(self, element: ET.Element, event: DataWriteCompletedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-WRITE-COMPLETED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeRTriggerInAtomicSwcInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[RTriggerInAtomicSwcInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, instance_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-R-PORT-REF", instance_ref.getContextRPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-TRIGGER-REF", instance_ref.getTargetTriggerRef())

    def writeExternalTriggerOccurredEvent(self, element: ET.Element, event: ExternalTriggerOccurredEvent):
        if event is not None:
            child_element = ET.SubElement(element, "EXTERNAL-TRIGGER-OCCURRED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.writeRTriggerInAtomicSwcInstanceRef(child_element, "TRIGGER-IREF", event.getTriggerIRef())

    def writeSwcInternalBehaviorEvents(self, element: ET.Element, parent: SwcInternalBehavior):
        events = parent.getRteEvents()
        if len(events) > 0:
            child_element = ET.SubElement(element, "EVENTS")

            for event in events:
                if isinstance(event, TimingEvent):
                    self.writeTimingEvent(child_element, event)
                elif isinstance(event, OperationInvokedEvent):
                    self.writeOperationInvokedEvent(child_element, event)
                elif isinstance(event, SwcModeSwitchEvent):
                    self.writeSwcModeSwitchEvent(child_element, event)
                elif isinstance(event, SwcModeManagerErrorEvent):
                    self.writeSwcModeManagerErrorEvent(child_element, event)
                elif isinstance(event, DataReceivedEvent):
                    self.writeDataReceivedEvent(child_element, event)
                elif isinstance(event, DataReceiveErrorEvent):
                    self.writeDataReceiveErrorEvent(child_element, event)
                elif isinstance(event, InternalTriggerOccurredEvent):
                    self.writeInternalTriggerOccurredEvent(child_element, event)
                elif isinstance(event, InitEvent):
                    self.writeInitEvent(child_element, event)
                elif isinstance(event, AsynchronousServerCallReturnsEvent):
                    self.writeAsynchronousServerCallReturnsEvent(child_element, event)
                elif isinstance(event, ModeSwitchedAckEvent):
                    self.writeModeSwitchedAckEvent(child_element, event)
                elif isinstance(event, BackgroundEvent):
                    self.writeBackgroundEvent(child_element, event)
                elif isinstance(event, DataSendCompletedEvent):
                    self.writeDataSendCompletedEvent(child_element, event)
                elif isinstance(event, DataWriteCompletedEvent):
                    self.writeDataWriteCompletedEvent(child_element, event)
                elif isinstance(event, ExternalTriggerOccurredEvent):
                    self.writeExternalTriggerOccurredEvent(child_element, event)
                elif isinstance(event, TransformerHardErrorEvent):
                    self.writeTransformerHardErrorEvent(child_element, event)
                elif isinstance(event, OsTaskExecutionEvent):
                    self.writeOsTaskExecutionEvent(child_element, event)
                else:
                    self.notImplemented("Unsupported Event <%s>" % type(event))

    def writeExclusiveAreas(self, element: ET.Element, behavior: InternalBehavior):
        areas = behavior.getExclusiveAreas()
        if len(areas) > 0:
            areas_tag = ET.SubElement(element, "EXCLUSIVE-AREAS")
            for area in areas:
                child_element = ET.SubElement(areas_tag, "EXCLUSIVE-AREA")
                self.writeIdentifiable(child_element, area)

    def writeInternalBehaviorConstantValueMappingRefs(self, element: ET.Element, behavior: InternalBehavior):
        refs = behavior.getConstantValueMappingRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "CONSTANT-VALUE-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "CONSTANT-VALUE-MAPPING-REF", ref)

    def writeDataTypeMappingRefs(self, element: ET.Element, behavior: InternalBehavior):
        refs = behavior.getDataTypeMappingRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "DATA-TYPE-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "DATA-TYPE-MAPPING-REF", ref)

    def writeInternalBehaviorStaticMemories(self, element: ET.Element, behavior: InternalBehavior):
        memories = behavior.getStaticMemories()
        if len(memories) > 0:
            child_element = ET.SubElement(element, "STATIC-MEMORYS")
            for memory in memories:
                if isinstance(memory, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, memory)

    def writeInternalBehavior(self, element: ET.Element, behavior: InternalBehavior):
        self.writeIdentifiable(element, behavior)
        self.writeSwcInternalBehaviorParameterDataPrototypes(element, "CONSTANT-MEMORYS", behavior.getConstantMemories())
        self.writeInternalBehaviorConstantValueMappingRefs(element, behavior)
        self.writeDataTypeMappingRefs(element, behavior)
        self.writeExclusiveAreas(element, behavior)
        self.writeExclusiveAreaNestingOrders(element, behavior)
        self.writeInternalBehaviorStaticMemories(element, behavior)

    def setVariableInAtomicSWCTypeInstanceRef(self, element: ET.Element, key: str, iref: Optional[VariableInAtomicSWCTypeInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "PORT-PROTOTYPE-REF", iref.getPortPrototypeRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def setAutosarVariableRef(self, element: ET.Element, key: str, ref: Optional[AutosarVariableRef]):
        if ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, ref)
            implementation_ref = ref.getAutosarVariableInImplDatatype()
            if implementation_ref is not None:
                implementation_element = ET.SubElement(child_element, "AUTOSAR-VARIABLE-IN-IMPL-DATATYPE")
                self.setChildElementOptionalRefType(implementation_element, "PORT-PROTOTYPE-REF", implementation_ref.getPortPrototypeRef())
                self.setChildElementOptionalRefType(implementation_element, "ROOT-VARIABLE-DATA-PROTOTYPE-REF", implementation_ref.getRootVariableDataPrototypeRef())
                for context_ref in implementation_ref.getContextDataPrototypeRefs():
                    self.setChildElementOptionalRefType(implementation_element, "CONTEXT-DATA-PROTOTYPE-REF", context_ref)
                self.setChildElementOptionalRefType(implementation_element, "TARGET-DATA-PROTOTYPE-REF", implementation_ref.getTargetDataPrototypeRef())
            self.setVariableInAtomicSWCTypeInstanceRef(child_element, "AUTOSAR-VARIABLE-IREF", ref.getAutosarVariableIRef())
            self.setChildElementOptionalRefType(child_element, "LOCAL-VARIABLE-REF", ref.getLocalVariableRef())

    def writeNvBlockDataMapping(self, element: ET.Element, mapping: NvBlockDataMapping):
        child_element = ET.SubElement(element, "NV-BLOCK-DATA-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setChildElementOptionalPositiveInteger(child_element, "BITFIELD-TEXT-TABLE-MASK-NV-BLOCK-DESCRIPTOR", cast(Integer, mapping.getBitfieldTextTableMaskNvBlockDescriptor()))
        self.setChildElementOptionalPositiveInteger(child_element, "BITFIELD-TEXT-TABLE-MASK-PORT-PROTOTYPE", cast(Integer, mapping.getBitfieldTextTableMaskPortPrototype()))
        self.setAutosarVariableRef(child_element, "NV-RAM-BLOCK-ELEMENT", mapping.getNvRamBlockElement())
        self.setAutosarVariableRef(child_element, "READ-NV-DATA", mapping.getReadNvData())
        self.setAutosarVariableRef(child_element, "WRITTEN-NV-DATA", mapping.getWrittenNvData())
        self.setAutosarVariableRef(child_element, "WRITTEN-READ-NV-DATA", mapping.getWrittenReadNvData())
        self.writeVariationPointCapable(child_element, mapping)

    def writeNvBlockDescriptor(self, element: ET.Element, descriptor: NvBlockDescriptor):
        child_element = ET.SubElement(element, "NV-BLOCK-DESCRIPTOR")
        self.writeIdentifiable(child_element, descriptor)
        client_server_ports = descriptor.getClientServerPorts()
        if len(client_server_ports) > 0:
            ports_element = ET.SubElement(child_element, "CLIENT-SERVER-PORTS")
            for assignment in client_server_ports:
                if isinstance(assignment, RoleBasedPortAssignment):
                    self.writeRoleBasedPortAssignment(ports_element, assignment)
                else:
                    self.notImplemented("Unsupported Client Server Port <%s>" % type(assignment))
        constant_mapping_refs = descriptor.getConstantValueMappingRefs()
        if len(constant_mapping_refs) > 0:
            refs_element = ET.SubElement(child_element, "CONSTANT-VALUE-MAPPING-REFS")
            for ref in constant_mapping_refs:
                self.setChildElementOptionalRefType(refs_element, "CONSTANT-VALUE-MAPPING-REF", ref)
        data_type_mapping_refs = descriptor.getDataTypeMappingRefs()
        if len(data_type_mapping_refs) > 0:
            refs_element = ET.SubElement(child_element, "DATA-TYPE-MAPPING-REFS")
            for ref in data_type_mapping_refs:
                self.setChildElementOptionalRefType(refs_element, "DATA-TYPE-MAPPING-REF", ref)
        props_list = descriptor.getInstantiationDataDefProps()
        if len(props_list) > 0:
            props_tag = ET.SubElement(child_element, "INSTANTIATION-DATA-DEF-PROPSS")
            for props in props_list:
                if isinstance(props, InstantiationDataDefProps):
                    props_element = ET.SubElement(props_tag, "INSTANTIATION-DATA-DEF-PROPS")
                    self.writeARObject(props_element, props)
                    self.setAutosarParameterRef(props_element, "PARAMETER-INSTANCE", props.getParameterInstance())
                    self.setSwDataDefProps(props_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
                    self.setAutosarVariableRef(props_element, "VARIABLE-INSTANCE", props.getVariableInstance())
                    self.writeVariationPointCapable(props_element, props)
                else:
                    self.notImplemented("Unsupported InstantiationDataDefProps <%s>" % type(props))
        activities = descriptor.getModeSwitchEventTriggeredActivities()
        if len(activities) > 0:
            activities_element = ET.SubElement(child_element, "MODE-SWITCH-EVENT-TRIGGERED-ACTIVITYS")
            for activity in activities:
                if isinstance(activity, ModeSwitchEventTriggeredActivity):
                    self.writeModeSwitchEventTriggeredActivity(activities_element, activity)
                else:
                    self.notImplemented("Unsupported ModeSwitchEventTriggeredActivity <%s>" % type(activity))
        mappings = descriptor.getNvBlockDataMappings()
        if len(mappings) > 0:
            mappings_element = ET.SubElement(child_element, "NV-BLOCK-DATA-MAPPINGS")
            for mapping in mappings:
                self.writeNvBlockDataMapping(mappings_element, mapping)
        needs = descriptor.getNvBlockNeeds()
        if needs is not None:
            self.writeNvBlockNeeds(child_element, needs)
        ram_block = descriptor.getRamBlock()
        if ram_block is not None:
            ram_block_element = ET.SubElement(child_element, "RAM-BLOCK")
            self.writeAutosarDataPrototype(ram_block_element, ram_block)
        rom_block = descriptor.getRomBlock()
        if rom_block is not None:
            rom_block_element = ET.SubElement(child_element, "ROM-BLOCK")
            self.writeAutosarDataPrototype(rom_block_element, rom_block)
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORT-DIRTY-FLAG", descriptor.getSupportDirtyFlag())
        self.setChildElementOptionalRefType(child_element, "TIMING-EVENT-REF", descriptor.getTimingEventRef())
        strategies = descriptor.getWritingStrategies()
        if len(strategies) > 0:
            strategies_element = ET.SubElement(child_element, "WRITING-STRATEGYS")
            for strategy in strategies:
                if isinstance(strategy, RoleBasedDataAssignment):
                    self.writeRoleBasedDataAssignment(strategies_element, strategy)
                else:
                    self.notImplemented("Unsupported Writing Strategy <%s>" % type(strategy))

    def setComponentInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[ComponentInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", ref.getContextCompositionRef())
            for component_ref in ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-COMPONENT-REF", ref.getTargetComponentRef())

    def setOperationInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[OperationInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", ref.getContextCompositionRef())
            for component_ref in ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", ref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-OPERATION-REF", ref.getTargetOperationRef())

    def setRPortPrototypeInExecutableInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[RPortPrototypeInExecutableInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF", ref.getContextRootSwComponentPrototype())
            for component_ref in ref.getContextComponentPrototypes():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-PROTOTYPE-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-R-PORT-PROTOTYPE-REF", ref.getTargetRPortPrototype())

    def setPortGroupInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: PortGroupInSystemInstanceRef):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeARObject(child_element, ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", ref.getBaseRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", ref.getContextCompositionRef())
            for component_ref in ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", component_ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-REF", ref.getTargetRef())

    def writeVariableAccess(self, element: ET.Element, access: VariableAccess):
        child_element = ET.SubElement(element, "VARIABLE-ACCESS")
        self.writeAbstractAccessPoint(child_element, access)
        self.setAutosarVariableRef(child_element, "ACCESSED-VARIABLE", access.getAccessedVariable())
        scope = access.getScope()
        if scope is not None:
            scope_element = ET.SubElement(child_element, "SCOPE")
            scope_element.text = scope.getValue()

    def setParameterInAtomicSWCTypeInstanceRef(self, element: ET.Element, key: str, parameter_iref: Optional[ParameterInAtomicSWCTypeInstanceRef]):
        if parameter_iref is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalRefType(child_element, "PORT-PROTOTYPE-REF", parameter_iref.getPortPrototypeRef())
            self.setChildElementOptionalRefType(child_element, "ROOT-PARAMETER-DATA-PROTOTYPE-REF", parameter_iref.getRootParameterDataPrototypeRef())
            for ref in parameter_iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", parameter_iref.getTargetDataPrototypeRef())

    def setAutosarParameterRef(self, element: ET.Element, key: str, parameter_ref: Optional[AutosarParameterRef]):
        if parameter_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, parameter_ref)
            self.setParameterInAtomicSWCTypeInstanceRef(child_element, "AUTOSAR-PARAMETER-IREF", parameter_ref.getAutosarParameterIRef())
            self.setChildElementOptionalRefType(child_element, "LOCAL-PARAMETER-REF", parameter_ref.getLocalParameterRef())

    def writeParameterAccess(self, element: ET.Element, parameter_access: ParameterAccess):
        child_element = ET.SubElement(element, "PARAMETER-ACCESS")
        self.writeAbstractAccessPoint(child_element, parameter_access)
        self.setAutosarParameterRef(child_element, "ACCESSED-PARAMETER", parameter_access.getAccessedParameter())
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", parameter_access.getSwDataDefProps())

    def writeRunnableEntityParameterAccesses(self, element: ET.Element, entity: RunnableEntity):
        parameter_accesses = entity.getParameterAccesses()
        if len(parameter_accesses) > 0:
            child_element = ET.SubElement(element, "PARAMETER-ACCESSS")
            for parameter_access in parameter_accesses:
                self.writeParameterAccess(child_element, parameter_access)

    def writeRunnableEntityDataReceivePointByArguments(self, element: ET.Element, entity: RunnableEntity):
        accesses = entity.getDataReceivePointByArguments()
        if len(accesses) > 0:
            child_element = ET.SubElement(element, "DATA-RECEIVE-POINT-BY-ARGUMENTS")
            for access in accesses:
                self.writeVariableAccess(child_element, access)

    def writeRunnableEntityDataReceivePointByValues(self, element: ET.Element, entity: RunnableEntity):
        accesses = entity.getDataReceivePointByValues()
        if len(accesses) > 0:
            child_element = ET.SubElement(element, "DATA-RECEIVE-POINT-BY-VALUES")
            for access in accesses:
                self.writeVariableAccess(child_element, access)

    def writeRunnableEntityDataSendPoints(self, element: ET.Element, entity: RunnableEntity):
        points = entity.getDataSendPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "DATA-SEND-POINTS")
            for point in points:
                self.writeVariableAccess(child_element, point)

    def writeRunnableEntityDataReadAccesses(self, element: ET.Element, entity: RunnableEntity):
        accesses = entity.getDataReadAccesses()
        if len(accesses) > 0:
            child_element = ET.SubElement(element, "DATA-READ-ACCESSS")
            for access in accesses:
                self.writeVariableAccess(child_element, access)

    def writeRunnableEntityDataWriteAccesses(self, element: ET.Element, entity: RunnableEntity):
        accesses = entity.getDataWriteAccesses()
        if len(accesses) > 0:
            child_element = ET.SubElement(element, "DATA-WRITE-ACCESSS")
            for access in accesses:
                self.writeVariableAccess(child_element, access)

    def writeRunnableEntityReadLocalVariables(self, element: ET.Element, entity: RunnableEntity):
        variables = entity.getReadLocalVariables()
        if len(variables) > 0:
            child_element = ET.SubElement(element, "READ-LOCAL-VARIABLES")
            for access in variables:
                self.writeVariableAccess(child_element, access)

    def setROperationInAtomicSwcInstanceRef(self, element: ET.Element, key: str, iref: Optional[ROperationInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-R-PORT-REF", iref.getContextRPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-REQUIRED-OPERATION-REF", iref.getTargetRequiredOperationRef())

    def setServerCallPoint(self, element: ET.Element, call_point: ServerCallPoint):
        self.setROperationInAtomicSwcInstanceRef(element, "OPERATION-IREF", call_point.getOperationIRef())
        self.setChildElementOptionalTimeValue(element, "TIMEOUT", call_point.getTimeout())

    def setSynchronousServerCallPoint(self, element: ET.Element, call_point: SynchronousServerCallPoint):
        child_element = ET.SubElement(element, "SYNCHRONOUS-SERVER-CALL-POINT")
        self.writeAbstractAccessPoint(child_element, call_point)
        self.setServerCallPoint(child_element, call_point)
        self.setChildElementOptionalRefType(child_element, "CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF", call_point.getCalledFromWithinExclusiveAreaRef())

    def setAsynchronousServerCallPoint(self, element: ET.Element, call_point: AsynchronousServerCallPoint):
        child_element = ET.SubElement(element, "ASYNCHRONOUS-SERVER-CALL-POINT")
        self.writeAbstractAccessPoint(child_element, call_point)
        self.setServerCallPoint(child_element, call_point)

    def writeRunnableEntityServerCallPoints(self, element: ET.Element, entity: RunnableEntity):
        call_points = entity.getServerCallPoints()
        if len(call_points) > 0:
            child_element = ET.SubElement(element, "SERVER-CALL-POINTS")
            for call_point in call_points:
                if isinstance(call_point, SynchronousServerCallPoint):
                    self.setSynchronousServerCallPoint(child_element, call_point)
                elif isinstance(call_point, AsynchronousServerCallPoint):
                    self.setAsynchronousServerCallPoint(child_element, call_point)
                else:
                    self.notImplemented("Unsupported ServerCallPoint type <%s>" % type(call_point))

    def writeRunnableEntityWrittenLocalVariable(self, element: ET.Element, entity: RunnableEntity):
        variables = entity.getWrittenLocalVariables()
        if len(variables) > 0:
            child_element = ET.SubElement(element, "WRITTEN-LOCAL-VARIABLES")
            for access in variables:
                self.writeVariableAccess(child_element, access)

    def writeModeGroupInAtomicSwcInstanceRef(self, element: ET.Element, instance_ref: ModeGroupInAtomicSwcInstanceRef):
        self.setChildElementOptionalRefType(element, "BASE-REF", instance_ref.getBaseRef())
        self.setChildElementOptionalRefType(element, "CONTEXT-PORT-REF", instance_ref.getContextPortRef())

    def writeRModeGroupInAtomicSWCInstanceRef(self, element: ET.Element, instance_ref: RModeGroupInAtomicSWCInstanceRef):
        if instance_ref is not None:
            child_element = ET.SubElement(element, "R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF")
            self.writeModeGroupInAtomicSwcInstanceRef(child_element, instance_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-R-PORT-REF", instance_ref.getContextRPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-GROUP-REF", instance_ref.getTargetModeGroupRef())

    def writePModeGroupInAtomicSWCInstanceRef(self, element: ET.Element, instance_ref: PModeGroupInAtomicSwcInstanceRef):
        if instance_ref is not None:
            child_element = ET.SubElement(element, "P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF")
            self.writeModeGroupInAtomicSwcInstanceRef(child_element, instance_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", instance_ref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-GROUP-REF", instance_ref.getTargetModeGroupRef())

    def writePTriggerInAtomicSwcTypeInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[PTriggerInAtomicSwcTypeInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", instance_ref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-TRIGGER-REF", instance_ref.getTargetTriggerRef())

    def setPModeGroupInAtomicSwcInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[PModeGroupInAtomicSwcInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeModeGroupInAtomicSwcInstanceRef(child_element, instance_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", instance_ref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-GROUP-REF", instance_ref.getTargetModeGroupRef())

    def setModeGroupIRef(self, element: ET.Element, key: str, instance_ref: Optional[ModeGroupInAtomicSwcInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            if isinstance(instance_ref, PModeGroupInAtomicSwcInstanceRef):
                self.writePModeGroupInAtomicSWCInstanceRef(child_element, instance_ref)
            elif isinstance(instance_ref, RModeGroupInAtomicSWCInstanceRef):
                self.writeRModeGroupInAtomicSWCInstanceRef(child_element, instance_ref)
            else:
                self.notImplemented("Unsupported Mode Group IRef <%s>" % type(instance_ref))
        return instance_ref

    def writeModeAccessPoint(self, element: ET.Element, point: ModeAccessPoint):
        if point is not None:
            child_element = ET.SubElement(element, "MODE-ACCESS-POINT")
            self.writeARObject(child_element, point)
            self.writeModeAccessPointIdent(child_element, point.getIdent())
            self.setModeGroupIRef(child_element, "MODE-GROUP-IREF", point.getModeGroupIRef())
            self.writeVariationPointCapable(child_element, point)

    def writeRunnableEntityExternalTriggeringPoints(self, element: ET.Element, entity: RunnableEntity):
        points = entity.getExternalTriggeringPoints()
        if len(points) > 0:
            points_tag = ET.SubElement(element, "EXTERNAL-TRIGGERING-POINTS")
            for point in points:
                child_element = ET.SubElement(points_tag, "EXTERNAL-TRIGGERING-POINT")
                self.writeARObject(child_element, point)
                ident = point.getIdent()
                if ident is not None:
                    ident_element = ET.SubElement(child_element, "IDENT")
                    self.writeIdentifiable(ident_element, ident)
                trigger = point.getTrigger()
                if trigger is not None:
                    self.writePTriggerInAtomicSwcTypeInstanceRef(child_element, "TRIGGER-IREF", trigger)
                self.writeVariationPointCapable(child_element, point)

    def writeInternalTriggeringPoint(self, element: ET.Element, point: InternalTriggeringPoint):
        if point is not None:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGERING-POINT")
            self.writeAbstractAccessPoint(child_element, point)
            policy = point.getSwImplPolicy()
            if policy is not None:
                policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
                policy_element.text = policy.getValue()

    def writeRunnableEntityInternalTriggeringPoints(self, element: ET.Element, entity: RunnableEntity):
        points = list(entity.getInternalTriggeringPoints())
        if len(points) > 0:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGERING-POINTS")
            for point in points:
                if isinstance(point, InternalTriggeringPoint):
                    self.writeInternalTriggeringPoint(child_element, point)
                else:
                    self.notImplemented("Unsupported Internal Triggering Point <%s>" % type(point))

    def writeRunnableEntityModeAccessPoints(self, element: ET.Element, entity: RunnableEntity):
        points = entity.getModeAccessPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "MODE-ACCESS-POINTS")
            for point in points:
                if isinstance(point, ModeAccessPoint):
                    self.writeModeAccessPoint(child_element, point)
                else:
                    self.notImplemented("Unsupported Mode Access Points <%s>" % type(point))

    def writeModeSwitchPointModeGroupIRef(self, element: ET.Element, point: ModeSwitchPoint):
        instance_ref = point.getModeGroupIRef()
        if instance_ref is not None:
            child_element = ET.SubElement(element, "MODE-GROUP-IREF")
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", instance_ref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-GROUP-REF", instance_ref.getTargetModeGroupRef())

    def writeModeSwitchPoint(self, element: ET.Element, point: ModeSwitchPoint):
        if point is not None:
            child_element = ET.SubElement(element, "MODE-SWITCH-POINT")
            self.writeAbstractAccessPoint(child_element, point)
            self.writeModeSwitchPointModeGroupIRef(child_element, point)

    def writeRunnableEntityModeSwitchPoints(self, element: ET.Element, entity: RunnableEntity):
        points = entity.getModeSwitchPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "MODE-SWITCH-POINTS")
            for point in points:
                if isinstance(point, ModeSwitchPoint):
                    self.writeModeSwitchPoint(child_element, point)
                else:
                    self.notImplemented("unsupported Mode Switch Point <%s>" % type(point))

    def setRunnableEntityArgument(self, element: ET.Element, argument: RunnableEntityArgument):
        child_element = ET.SubElement(element, "RUNNABLE-ENTITY-ARGUMENT")
        self.setChildElementOptionalLiteral(child_element, "SYMBOL", argument.getSymbol())

    def writeRunnableEntityArguments(self, element: ET.Element, entity: RunnableEntity):
        arguments = entity.getArguments()
        if len(arguments) > 0:
            child_element = ET.SubElement(element, "ARGUMENTS")
            for argument in arguments:
                if isinstance(argument, RunnableEntityArgument):
                    self.setRunnableEntityArgument(child_element, argument)
                else:
                    self.notImplemented("Unsupported argument of Runnable Entity <%s>" % type(argument))

    def writeRunnableEntityWaitPoints(self, element: ET.Element, entity: RunnableEntity):
        points = entity.getWaitPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "WAIT-POINTS")
            for point in points:
                if isinstance(point, WaitPoint):
                    wp_element = ET.SubElement(child_element, "WAIT-POINT")
                    self.writeIdentifiable(wp_element, point)
                    self.setChildElementOptionalTimeValue(wp_element, "TIMEOUT", point.getTimeout())
                    self.setChildElementOptionalRefType(wp_element, "TRIGGER-REF", point.getTriggerRef())
                else:
                    self.notImplemented("Unsupported WaitPoint <%s>" % type(point))

    def writeRunnableEntityAsynchronousServerCallResultPoint(self, element: ET.Element, entity: RunnableEntity):
        points = entity.getAsynchronousServerCallResultPoints()
        if len(points) > 0:
            points_tag = ET.SubElement(element, "ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS")
            for point in points:
                child_element = ET.SubElement(points_tag, "ASYNCHRONOUS-SERVER-CALL-RESULT-POINT")
                self.writeAbstractAccessPoint(child_element, point)
                self.setChildElementOptionalRefType(child_element, "ASYNCHRONOUS-SERVER-CALL-POINT-REF", point.getAsynchronousServerCallPointRef())

    def writeRunnableEntity(self, element: ET.Element, entity: RunnableEntity):
        if entity is not None:
            child_element = ET.SubElement(element, "RUNNABLE-ENTITY")
            self.writeExecutableEntity(child_element, entity)
            self.writeRunnableEntityArguments(child_element, entity)
            self.writeRunnableEntityAsynchronousServerCallResultPoint(child_element, entity)
            self.setChildElementOptionalBooleanValue(child_element, "CAN-BE-INVOKED-CONCURRENTLY", entity.getCanBeInvokedConcurrently())
            self.writeRunnableEntityDataReadAccesses(child_element, entity)
            self.writeRunnableEntityDataReceivePointByArguments(child_element, entity)
            self.writeRunnableEntityDataReceivePointByValues(child_element, entity)
            self.writeRunnableEntityDataSendPoints(child_element, entity)
            self.writeRunnableEntityDataWriteAccesses(child_element, entity)
            self.writeRunnableEntityExternalTriggeringPoints(child_element, entity)
            self.writeRunnableEntityInternalTriggeringPoints(child_element, entity)
            self.writeRunnableEntityModeAccessPoints(child_element, entity)
            self.writeRunnableEntityModeSwitchPoints(child_element, entity)
            self.writeRunnableEntityParameterAccesses(child_element, entity)
            self.writeRunnableEntityReadLocalVariables(child_element, entity)
            self.writeRunnableEntityServerCallPoints(child_element, entity)
            self.setChildElementOptionalCIdentifier(child_element, "SYMBOL", entity.getSymbol())
            self.writeRunnableEntityWaitPoints(child_element, entity)
            self.writeRunnableEntityWrittenLocalVariable(child_element, entity)

    def writeSwcInternalBehaviorRunnables(self, element: ET.Element, behavior: SwcInternalBehavior):
        entities = behavior.getRunnableEntities()
        if len(entities) > 0:
            runnables_tag = ET.SubElement(element, "RUNNABLES")
            for entity in entities:
                if isinstance(entity, RunnableEntity):
                    self.writeRunnableEntity(runnables_tag, entity)
                else:
                    self.notImplemented("Unsupported RunnableEntity <%s>" % type(entity))

    def writeSwcInternalBehaviorArTypedPerInstanceMemories(self, element: ET.Element, behavior: SwcInternalBehavior):
        prototypes = behavior.getArTypedPerInstanceMemories()
        if len(prototypes) > 0:
            child_element = ET.SubElement(element, "AR-TYPED-PER-INSTANCE-MEMORYS")
            for prototype in prototypes:
                if isinstance(prototype, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, prototype)
                else:
                    self.notImplemented("Unsupported ArTypedPerInstanceMemories <%s>" % type(prototype))

    def writeSwcInternalBehaviorExplicitInterRunnableVariables(self, element: ET.Element, behavior: SwcInternalBehavior):
        prototypes = behavior.getExplicitInterRunnableVariables()
        if len(prototypes) > 0:
            child_element = ET.SubElement(element, "EXPLICIT-INTER-RUNNABLE-VARIABLES")
            for prototype in prototypes:
                if isinstance(prototype, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, prototype)
                else:
                    self.notImplemented("Unsupported ExplicitInterRunnableVariables <%s>" % type(prototype))

    def writeSwcInternalBehaviorImplicitInterRunnableVariables(self, element: ET.Element, behavior: SwcInternalBehavior):
        prototypes = behavior.getImplicitInterRunnableVariables()
        if len(prototypes) > 0:
            child_element = ET.SubElement(element, "IMPLICIT-INTER-RUNNABLE-VARIABLES")
            for prototype in prototypes:
                if isinstance(prototype, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, prototype)
                else:
                    self.notImplemented("Unsupported ImplicitInterRunnableVariables <%s>" % type(prototype))

    def writeSwcInternalBehaviorPerInstanceMemories(self, element: ET.Element, behavior: SwcInternalBehavior):
        memories = behavior.getPerInstanceMemories()
        if len(memories) > 0:
            memories_tag = ET.SubElement(element, "PER-INSTANCE-MEMORYS")
            for memory in memories:
                child_element = ET.SubElement(memories_tag, "PER-INSTANCE-MEMORY")
                self.writeIdentifiable(child_element, memory)
                self.setChildElementOptionalLiteral(child_element, "INIT-VALUE", memory.getInitValue())
                self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", memory.getSwDataDefProps())
                self.setChildElementOptionalLiteral(child_element, "TYPE", memory.getType())
                self.setChildElementOptionalLiteral(child_element, "TYPE-DEFINITION", memory.getTypeDefinition())

    def writeParameterDataPrototype(self, element: ET.Element, prototype: ParameterDataPrototype):
        child_element = ET.SubElement(element, "PARAMETER-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildValueSpecification(child_element, "INIT-VALUE", prototype.getInitValue())

    def writeSwcInternalBehaviorParameterDataPrototypes(self, element: ET.Element, key: str, parameters: List[ParameterDataPrototype]):
        if len(parameters) > 0:
            child_element = ET.SubElement(element, key)
            for parameter in parameters:
                self.writeParameterDataPrototype(child_element, parameter)

    def writeVariationPointProxy(self, element: ET.Element, proxy: VariationPointProxy):
        child_element = ET.SubElement(element, "VARIATION-POINT-PROXY")
        self.writeIdentifiable(child_element, proxy)
        self.writeConditionByFormula(child_element, proxy.getConditionAccess(), "CONDITION-ACCESS")
        self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-DATA-TYPE-REF", proxy.getImplementationDataTypeRef())
        self.setChildElementOptionalRefType(child_element, "POST-BUILD-VALUE-ACCESS-REF", proxy.getPostBuildValueAccessRef())
        conditions = proxy.getPostBuildVariantConditions()
        if len(conditions) > 0:
            conditions_tag = ET.SubElement(child_element, "POST-BUILD-VARIANT-CONDITIONS")
            for condition in conditions:
                self.writePostBuildVariantCondition(conditions_tag, condition)
        value_access = proxy.getValueAccess()
        if value_access is not None:
            value_access_element = ET.SubElement(child_element, "VALUE-ACCESS")
            tag = VALUE_ACCESS_CLASS_TO_TAG.get(type(value_access))
            if tag is not None:
                sub_element = ET.SubElement(value_access_element, tag)
                self.writeAttributeValueVariationPoint(sub_element, value_access)
            else:
                self.notImplemented("Unsupported VALUE-ACCESS type <%s>" % type(value_access).__name__)

    def writeAttributeValueVariationPoint(self, element: ET.Element, avp: AttributeValueVariationPoint):
        self.writeARObject(element, avp)
        binding_time = avp.getBindingTime()
        if binding_time is not None:
            element.attrib["BINDING-TIME"] = binding_time.getValue()
        blueprint_value = avp.getBlueprintValue()
        if blueprint_value is not None:
            element.attrib["BLUEPRINT-VALUE"] = blueprint_value.getValue()
        sd = avp.getSd()
        if sd is not None:
            element.attrib["SD"] = sd.getValue()
        short_label = avp.getShortLabel()
        if short_label is not None:
            element.attrib["SHORT-LABEL"] = short_label.getValue()
        if isinstance(avp, LimitValueVariationPoint):
            interval_type = avp.getIntervalType()
            if interval_type is not None:
                element.attrib["INTERVAL-TYPE"] = interval_type.getValue()
        text = avp.getMixedString()
        if text is not None:
            element.text = text
        if isinstance(avp, SwSystemconstDependentFormula):
            self.writeSwSystemconstDependentFormula(element, avp)

    def writeTimingDescriptionEventChain(self, element: ET.Element, chain: TimingDescriptionEventChain):
        self.writeIdentifiable(element, chain)
        self.setChildElementOptionalBooleanValue(element, "IS-PIPELINING-PERMITTED", chain.getIsPipeliningPermitted())
        self.setChildElementOptionalRefType(element, "STIMULUS-REF", chain.getStimulusRef())
        self.setChildElementOptionalRefType(element, "RESPONSE-REF", chain.getResponseRef())
        segments = chain.getSegmentRefs()
        if len(segments) > 0:
            segments_tag = ET.SubElement(element, "SEGMENT-REFS")
            for segment in segments:
                self.setChildElementOptionalRefType(segments_tag, "SEGMENT-REF", segment)

    def writeTimingDescriptionEvent(self, element: ET.Element, event: TimingDescriptionEvent):
        self.writeIdentifiable(element, event)
        self.setChildElementOptionalRefType(element, "CLOCK-REFERENCE-REF", event.getClockReferenceRef())
        expression = event.getOccurrenceExpression()
        if expression is not None:
            self.writeTDEventOccurrenceExpression(ET.SubElement(element, "OCCURRENCE-EXPRESSION"), expression)

    def writeTDEventCom(self, element: ET.Element, event: "TDEventCom"):
        self.writeTimingDescriptionEvent(element, event)
        self.setChildElementOptionalRefType(element, "ECU-INSTANCE-REF", event.getEcuInstanceRef())

    def writeTDEventCycleStart(self, element: ET.Element, event: "TDEventCycleStart"):
        self.writeTDEventCom(element, event)
        self.setChildElementOptionalIntegerValue(element, "CYCLE-REPETITION", event.getCycleRepetition())

    def writeTDEventFrClusterCycleStart(self, element: ET.Element, event: "TDEventFrClusterCycleStart"):
        self.writeTDEventCycleStart(element, event)
        self.setChildElementOptionalRefType(element, "FR-CLUSTER-REF", event.getFrClusterRef())

    def writeTDEventTTCanCycleStart(self, element: ET.Element, event: "TDEventTTCanCycleStart"):
        self.writeTDEventCycleStart(element, event)
        self.setChildElementOptionalRefType(element, "TT-CAN-CLUSTER-REF", event.getTtCanClusterRef())

    def writeTDEventISignal(self, element: ET.Element, event: "TDEventISignal"):
        self.writeTDEventCom(element, event)
        self.setChildElementOptionalRefType(element, "I-SIGNAL-REF", event.getISignalRef())
        self.setChildElementOptionalRefType(element, "PHYSICAL-CHANNEL-REF", event.getPhysicalChannelRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-TYPE", enum)

    def writeTDEventIPdu(self, element: ET.Element, event: "TDEventIPdu"):
        self.writeTDEventCom(element, event)
        self.setChildElementOptionalRefType(element, "I-PDU-REF", event.getIPduRef())
        self.setChildElementOptionalRefType(element, "PHYSICAL-CHANNEL-REF", event.getPhysicalChannelRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-TYPE", enum)

    def writeTDEventFrame(self, element: ET.Element, event: "TDEventFrame"):
        self.writeTDEventCom(element, event)
        self.setChildElementOptionalRefType(element, "FRAME-REF", event.getFrameRef())
        self.setChildElementOptionalRefType(element, "PHYSICAL-CHANNEL-REF", event.getPhysicalChannelRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-TYPE", enum)

    def writeTDEventFrameEthernet(self, element: ET.Element, event: "TDEventFrameEthernet"):
        self.writeTDEventCom(element, event)
        self.setChildElementOptionalRefType(element, "STATIC-SOCKET-CONNECTION-REF", event.getStaticSocketConnectionRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-TYPE", enum)
        ranges = event.getTdHeaderIdFilter()
        if len(ranges) > 0:
            filters_element = ET.SubElement(element, "TD-HEADER-ID-FILTERS")
            for header_id_range in ranges:
                range_tag = ET.SubElement(filters_element, "TD-HEADER-ID-RANGE")
                self.writeTDHeaderIdRange(range_tag, header_id_range)
        refs = event.getTdPduTriggeringFilterRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "TD-PDU-TRIGGERING-FILTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "TD-PDU-TRIGGERING-FILTER-REF", ref)

    def writeTDEventVfb(self, element: ET.Element, event: TDEventVfb):
        self.writeTimingDescriptionEvent(element, event)
        self.writeEOCComponentIRef(element, event.getComponentIRef())

    def writeTDEventVfbPort(self, element: ET.Element, event: TDEventVfbPort):
        self.writeTDEventVfb(element, event)
        self.setChildElementOptionalBooleanValue(element, "IS-EXTERNAL", event.getIsExternal())
        self.setChildElementOptionalRefType(element, "PORT-PROTOTYPE-BLUEPRINT-REF", event.getPortPrototypeBlueprintRef())
        self.setChildElementOptionalRefType(element, "PORT-REF", event.getPortRef())

    def writeTDEventVariableDataPrototype(self, element: ET.Element, event: TDEventVariableDataPrototype):
        self.writeTDEventVfbPort(element, event)
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", event.getDataElementRef())
        enum = event.getTdEventVariableDataPrototypeType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-VARIABLE-DATA-PROTOTYPE-TYPE", enum)

    def writeTDEventOperation(self, element: ET.Element, event: TDEventOperation):
        self.writeTDEventVfbPort(element, event)
        self.setChildElementOptionalRefType(element, "OPERATION-REF", event.getOperationRef())
        enum = event.getTdEventOperationType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-OPERATION-TYPE", enum)

    def writeTDEventModeDeclaration(self, element: ET.Element, event: TDEventModeDeclaration):
        self.writeTDEventVfbPort(element, event)
        self.setChildElementOptionalRefType(element, "ENTRY-MODE-DECLARATION-REF", event.getEntryModeDeclarationRef())
        self.setChildElementOptionalRefType(element, "EXIT-MODE-DECLARATION-REF", event.getExitModeDeclarationRef())
        self.setChildElementOptionalRefType(element, "MODE-DECLARATION-REF", event.getModeDeclarationRef())
        enum = event.getTdEventModeDeclarationType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-MODE-DECLARATION-TYPE", enum)

    def writeTDEventTrigger(self, element: ET.Element, event: TDEventTrigger):
        self.writeTDEventVfbPort(element, event)
        enum = event.getTdEventTriggerType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-TRIGGER-TYPE", enum)
        self.setChildElementOptionalRefType(element, "TRIGGER-REF", event.getTriggerRef())

    def writeTDEventSwc(self, element: ET.Element, event: TDEventSwc):
        self.writeTimingDescriptionEvent(element, event)
        self.writeEOCComponentIRef(element, event.getComponentIRef())

    def writeTDEventSwcInternalBehavior(self, element: ET.Element, event: TDEventSwcInternalBehavior):
        self.writeTDEventSwc(element, event)
        self.setChildElementOptionalRefType(element, "RUNNABLE-REF", event.getRunnableRef())
        enum = event.getTdEventSwcInternalBehaviorType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-SWC-INTERNAL-BEHAVIOR-TYPE", enum)
        self.setChildElementOptionalRefType(element, "VARIABLE-ACCESS-REF", event.getVariableAccessRef())

    def writeTDEventBswInternalBehavior(self, element: ET.Element, event: TDEventBswInternalBehavior):
        self.writeTimingDescriptionEvent(element, event)
        self.setChildElementOptionalRefType(element, "BSW-MODULE-ENTITY-REF", event.getBswModuleEntityRef())
        enum = event.getTdEventBswInternalBehaviorType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-BSW-INTERNAL-BEHAVIOR-TYPE", enum)

    def writeTDEventBsw(self, element: ET.Element, event: TDEventBsw):
        self.writeTimingDescriptionEvent(element, event)
        self.setChildElementOptionalRefType(element, "BSW-MODULE-DESCRIPTION-REF", event.getBswModuleDescriptionRef())

    def writeTDEventBswModule(self, element: ET.Element, event: TDEventBswModule):
        self.writeTDEventBsw(element, event)
        self.setChildElementOptionalRefType(element, "BSW-MODULE-ENTRY-REF", event.getBswModuleEntryRef())
        enum = event.getTdEventBswModuleType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-BSW-MODULE-TYPE", enum)

    def writeTDEventBswModeDeclaration(self, element: ET.Element, event: TDEventBswModeDeclaration):
        self.writeTDEventBsw(element, event)
        self.setChildElementOptionalRefType(element, "ENTRY-MODE-DECLARATION-REF", event.getEntryModeDeclarationRef())
        self.setChildElementOptionalRefType(element, "EXIT-MODE-DECLARATION-REF", event.getExitModeDeclarationRef())
        self.setChildElementOptionalRefType(element, "MODE-DECLARATION-REF", event.getModeDeclarationRef())
        enum = event.getTdEventBswModeDeclarationType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-BSW-MODE-DECLARATION-TYPE", enum)

    def writeTDEventComplex(self, element: ET.Element, event: TDEventComplex):
        self.writeTimingDescriptionEvent(element, event)

    def writeTDEventSLLET(self, element: ET.Element, event: TDEventSLLET):
        self.writeTimingDescriptionEvent(element, event)

    def writeTDEventSLLETPort(self, element: ET.Element, event: TDEventSLLETPort):
        self.writeTDEventSLLET(element, event)
        self.setChildElementOptionalRefType(element, "PORT-REF", event.getPortRef())

    def writeTDEventOccurrenceExpression(self, element: ET.Element, expression: TDEventOccurrenceExpression):
        self.writeARObject(element, expression)
        arguments = expression.getArguments()
        if len(arguments) > 0:
            arguments_tag = ET.SubElement(element, "ARGUMENTS")
            for argument in arguments:
                argument_tag = ET.SubElement(arguments_tag, "AUTOSAR-OPERATION-ARGUMENT-INSTANCE")
                self.writeAutosarOperationArgumentInstance(argument_tag, argument)
        formula = expression.getFormula()
        if formula is not None:
            self.writeTDEventOccurrenceExpressionFormula(ET.SubElement(element, "FORMULA"), formula)
        modes = expression.getModes()
        if len(modes) > 0:
            modes_tag = ET.SubElement(element, "MODES")
            for mode in modes:
                mode_tag = ET.SubElement(modes_tag, "TIMING-MODE-INSTANCE")
                self.writeTimingModeInstance(mode_tag, mode)
        variables = expression.getVariables()
        if len(variables) > 0:
            variables_tag = ET.SubElement(element, "VARIABLES")
            for variable in variables:
                variable_tag = ET.SubElement(variables_tag, "AUTOSAR-VARIABLE-INSTANCE")
                self.writeAutosarVariableInstance(variable_tag, variable)

    def writeTDEventOccurrenceExpressionFormula(self, element: ET.Element, formula: TDEventOccurrenceExpressionFormula):
        self.writeARObject(element, formula)
        self.setChildElementOptionalRefType(element, "ARGUMENT-REF", formula.getArgumentRef())
        self.setChildElementOptionalRefType(element, "EVENT-REF", formula.getEventRef())
        self.setChildElementOptionalRefType(element, "MODE-REF", formula.getModeRef())
        self.setChildElementOptionalRefType(element, "VARIABLE-REF", formula.getVariableRef())
        text = formula.getMixedString()
        if text is not None:
            element.text = text

    def writeConfidenceInterval(self, element: ET.Element, interval: ConfidenceInterval):
        self.writeARObject(element, interval)
        self.setMultidimensionalTime(element, "LOWER-BOUND", interval.getLowerBound())
        self.setChildElementOptionalFloatValue(element, "PROPABILITY", interval.getPropability())
        self.setMultidimensionalTime(element, "UPPER-BOUND", interval.getUpperBound())

    def writeAutosarOperationArgumentInstance(self, element: ET.Element, instance: AutosarOperationArgumentInstance):
        self.writeIdentifiable(element, instance)
        iref = instance.getOperationArgumentInstanceIRef()
        if iref is not None:
            iref_tag = ET.SubElement(element, "OPERATION-ARGUMENT-INSTANCE-IREF")
            self.writeOperationArgumentInComponentInstanceRef(iref_tag, iref)

    def writeComponentInCompositionInstanceRef(self, element: ET.Element, iref: ComponentInCompositionInstanceRef):
        self.writeARObject(element, iref)
        self.setChildElementOptionalRefType(element, "BASE-REF", iref.getBaseRef())
        for context_component_ref in iref.getContextComponentRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", context_component_ref)
        self.setChildElementOptionalRefType(element, "TARGET-COMPONENT-REF", iref.getTargetComponentRef())

    def writeOperationArgumentInComponentInstanceRef(self, element: ET.Element, iref: OperationArgumentInComponentInstanceRef):
        for context_component_ref in iref.getContextComponentRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", context_component_ref)
        self.setChildElementOptionalRefType(element, "CONTEXT-PORT-PROTOTYPE-REF", iref.getContextPortPrototypeRef())
        self.setChildElementOptionalRefType(element, "CONTEXT-OPERATION-REF", iref.getContextOperationRef())
        self.setChildElementOptionalRefType(element, "ROOT-ARGUMENT-DATA-PROTOTYPE-REF", iref.getRootArgumentDataPrototypeRef())
        for context_data_prototype_ref in iref.getContextDataPrototypeRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-DATA-PROTOTYPE-REF", context_data_prototype_ref)
        self.setChildElementOptionalRefType(element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def writeAutosarVariableInstance(self, element: ET.Element, instance: AutosarVariableInstance):
        self.writeIdentifiable(element, instance)
        iref = instance.getVariableInstanceIRef()
        if iref is not None:
            iref_tag = ET.SubElement(element, "VARIABLE-INSTANCE-IREF")
            self.writeVariableInComponentInstanceRef(iref_tag, iref)

    def writeVariableInComponentInstanceRef(self, element: ET.Element, iref: VariableInComponentInstanceRef):
        for context_component_ref in iref.getContextComponentRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", context_component_ref)
        self.setChildElementOptionalRefType(element, "CONTEXT-PORT-PROTOTYPE-REF", iref.getContextPortPrototypeRef())
        self.setChildElementOptionalRefType(element, "ROOT-VARIABLE-DATA-PROTOTYPE-REF", iref.getRootVariableDataPrototypeRef())
        for context_data_prototype_ref in iref.getContextDataPrototypeRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-DATA-PROTOTYPE-REF", context_data_prototype_ref)
        self.setChildElementOptionalRefType(element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())

    def writeTimingConstraint(self, element: ET.Element, constraint: TimingConstraint):
        self.writeIdentifiable(element, constraint)
        self.writeTraceableLevel(element, constraint)
        self.setChildElementOptionalRefType(element, "TIMING-CONDITION-REF", constraint.getTimingConditionRef())

    def writeSynchronizationTimingConstraint(self, element: ET.Element, constraint: SynchronizationTimingConstraint):
        self.logger.debug("writeSynchronizationTimingConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalLiteral(element, "EVENT-OCCURRENCE-KIND", constraint.getEventOccurrenceKind())
        scope_events = constraint.getScopeEvents()
        if len(scope_events) > 0:
            refs_tag = ET.SubElement(element, "SCOPE-EVENT-REFS")
            for scope_event in scope_events:
                self.setChildElementOptionalRefType(refs_tag, "SCOPE-EVENT-REF", scope_event)
        scopes = constraint.getScopes()
        if len(scopes) > 0:
            refs_tag = ET.SubElement(element, "SCOPE-REFS")
            for scope in scopes:
                self.setChildElementOptionalRefType(refs_tag, "SCOPE-REF", scope)
        self.setChildElementOptionalLiteral(element, "SYNCHRONIZATION-CONSTRAINT-TYPE", constraint.getSynchronizationConstraintType())
        self.setMultidimensionalTime(element, "TOLERANCE", constraint.getTolerance())

    def writeLatencyTimingConstraint(self, element: ET.Element, constraint: LatencyTimingConstraint):
        self.logger.debug("writeLatencyTimingConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalLiteral(element, "LATENCY-CONSTRAINT-TYPE", constraint.getLatencyConstraintType())
        self.setChildElementOptionalRefType(element, "SCOPE-REF", constraint.getScopeRef())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "NOMINAL", constraint.getNominal())

    def writeOffsetTimingConstraint(self, element: ET.Element, constraint: OffsetTimingConstraint):
        self.logger.debug("writeOffsetTimingConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalRefType(element, "SOURCE-REF", constraint.getSourceRef())
        self.setChildElementOptionalRefType(element, "TARGET-REF", constraint.getTargetRef())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())

    def writeAgeConstraint(self, element: ET.Element, constraint: AgeConstraint):
        self.logger.debug("writeAgeConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setChildElementOptionalRefType(element, "SCOPE-REF", constraint.getScopeRef())

    def writeExecutionTimeConstraint(self, element: ET.Element, constraint: ExecutionTimeConstraint):
        self.logger.debug("writeExecutionTimeConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.writeEOCComponentIRef(element, constraint.getComponentIRef())
        self.setChildElementOptionalRefType(element, "EXECUTABLE-REF", constraint.getExecutableRef())
        self.setChildElementOptionalLiteral(element, "EXECUTION-TIME-TYPE", constraint.getExecutionTimeType())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())

    def writeEventTriggeringConstraint(self, element: ET.Element, constraint: EventTriggeringConstraint):
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalRefType(element, "EVENT-REF", constraint.getEventRef())

    def writePeriodicEventTriggering(self, element: ET.Element, constraint: PeriodicEventTriggering):
        self.logger.debug("writePeriodicEventTriggering %s" % constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setMultidimensionalTime(element, "MINIMUM-INTER-ARRIVAL-TIME", constraint.getMinimumInterArrivalTime())
        self.setMultidimensionalTime(element, "JITTER", constraint.getJitter())
        self.setMultidimensionalTime(element, "PERIOD", constraint.getPeriod())

    def writeSporadicEventTriggering(self, element: ET.Element, constraint: SporadicEventTriggering):
        self.logger.debug("writeSporadicEventTriggering %s" % constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setMultidimensionalTime(element, "MINIMUM-INTER-ARRIVAL-TIME", constraint.getMinimumInterArrivalTime())
        self.setMultidimensionalTime(element, "MAXIMUM-INTER-ARRIVAL-TIME", constraint.getMaximumInterArrivalTime())
        self.setMultidimensionalTime(element, "JITTER", constraint.getJitter())
        self.setMultidimensionalTime(element, "PERIOD", constraint.getPeriod())

    def writeConcretePatternEventTriggering(self, element: ET.Element, constraint: ConcretePatternEventTriggering):
        self.logger.debug("writeConcretePatternEventTriggering %s" % constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setMultidimensionalTime(element, "PATTERN-JITTER", constraint.getPatternJitter())
        self.setMultidimensionalTime(element, "PATTERN-PERIOD", constraint.getPatternPeriod())
        offsets = constraint.getOffsets()
        if len(offsets) > 0:
            offsets_tag = ET.SubElement(element, "OFFSETS")
            for offset in offsets:
                self.setMultidimensionalTime(offsets_tag, "TIME-VALUE", offset)
        self.setMultidimensionalTime(element, "PATTERN-LENGTH", constraint.getPatternLength())

    def writeBurstPatternEventTriggering(self, element: ET.Element, constraint: BurstPatternEventTriggering):
        self.logger.debug("writeBurstPatternEventTriggering %s" % constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setChildElementOptionalPositiveInteger(element, "MAX-NUMBER-OF-OCCURRENCES", cast(Integer, constraint.getMaxNumberOfOccurrences()))
        self.setMultidimensionalTime(element, "MINIMUM-INTER-ARRIVAL-TIME", constraint.getMinimumInterArrivalTime())
        self.setMultidimensionalTime(element, "PATTERN-JITTER", constraint.getPatternJitter())
        self.setMultidimensionalTime(element, "PATTERN-LENGTH", constraint.getPatternLength())
        self.setMultidimensionalTime(element, "PATTERN-PERIOD", constraint.getPatternPeriod())
        self.setChildElementOptionalPositiveInteger(element, "MIN-NUMBER-OF-OCCURRENCES", cast(Integer, constraint.getMinNumberOfOccurrences()))

    def writeArbitraryEventTriggering(self, element: ET.Element, constraint: ArbitraryEventTriggering):
        self.logger.debug("writeArbitraryEventTriggering %s" % constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        minimum_distances = constraint.getMinimumDistances()
        if len(minimum_distances) > 0:
            minimum_distances_tag = ET.SubElement(element, "MINIMUM-DISTANCES")
            for distance in minimum_distances:
                self.setMultidimensionalTime(minimum_distances_tag, "TIME-VALUE", distance)
        maximum_distances = constraint.getMaximumDistances()
        if len(maximum_distances) > 0:
            maximum_distances_tag = ET.SubElement(element, "MAXIMUM-DISTANCES")
            for distance in maximum_distances:
                self.setMultidimensionalTime(maximum_distances_tag, "TIME-VALUE", distance)
        confidence_intervals = constraint.getConfidenceIntervals()
        if len(confidence_intervals) > 0:
            confidence_intervals_tag = ET.SubElement(element, "CONFIDENCE-INTERVALS")
            for interval in confidence_intervals:
                self.writeConfidenceInterval(ET.SubElement(confidence_intervals_tag, "CONFIDENCE-INTERVAL"), interval)

    def setEOCExecutableEntityRefSuccessorRefs(self, element: ET.Element, successor_refs: List[RefType]):
        if len(successor_refs) > 0:
            child_element = ET.SubElement(element, "SUCCESSOR-REFS")
            for successor_ref in successor_refs:
                self.setChildElementOptionalRefType(child_element, "SUCCESSOR-REF", successor_ref)

    def writeEOCComponentIRef(self, element: ET.Element, component_iref: Optional[ComponentInCompositionInstanceRef]):
        if component_iref is not None:
            iref_tag = ET.SubElement(element, "COMPONENT-IREF")
            self.writeComponentInCompositionInstanceRef(iref_tag, component_iref)

    def writeEOCExecutableEntityRef(self, element: ET.Element, entity_ref: EOCExecutableEntityRef):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF")
        self.writeEOCExecutableEntityRefAbstract(child_element, entity_ref)
        self.setChildElementOptionalRefType(child_element, "BSW-MODULE-INSTANCE-REF", entity_ref.getBswModuleInstanceRef())
        self.writeEOCComponentIRef(child_element, entity_ref.getComponentIRef())
        self.setChildElementOptionalRefType(child_element, "EXECUTABLE-REF", entity_ref.getExecutableRef())
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, entity_ref.getSuccessorRefs())

    def writeSwcInternalBehaviorVariationPointProxies(self, element: ET.Element, behavior: SwcInternalBehavior):
        proxies = behavior.getVariationPointProxies()
        if len(proxies) > 0:
            proxies_tag = ET.SubElement(element, "VARIATION-POINT-PROXYS")
            for proxy in proxies:
                self.writeVariationPointProxy(proxies_tag, proxy)

    def writePortDefinedArgumentValues(self, element: ET.Element, argument_values: List[PortDefinedArgumentValue]):
        if len(argument_values) > 0:
            child_element = ET.SubElement(element, "PORT-ARG-VALUES")
            for argument_value in argument_values:
                child_element = ET.SubElement(child_element, "PORT-DEFINED-ARGUMENT-VALUE")
                value_value = argument_value.getValue()
                if value_value is not None:
                    self.setChildValueSpecification(child_element, "VALUE", value_value)
                self.setChildElementOptionalRefType(child_element, "VALUE-TYPE-TREF", argument_value.getValueTypeTRef())

    def writeSwcInternalBehaviorPortAPIOptions(self, element: ET.Element, behavior: SwcInternalBehavior):
        options = behavior.getPortAPIOptions()
        if len(options) > 0:
            port_api_options_tag = ET.SubElement(element, "PORT-API-OPTIONS")
            for option in options:
                child_element = ET.SubElement(port_api_options_tag, "PORT-API-OPTION")
                self.setChildElementOptionalBooleanValue(child_element, "ENABLE-TAKE-ADDRESS", option.getEnableTakeAddress())
                self.setChildElementOptionalLiteral(child_element, "ERROR-HANDLING", option.getErrorHandling())
                self.setChildElementOptionalBooleanValue(child_element, "INDIRECT-API", option.getIndirectAPI())
                self.writePortDefinedArgumentValues(child_element, option.getPortArgValues())
                self.setChildElementOptionalRefType(child_element, "PORT-REF", option.getPortRef())
                self.writeCommunicationBufferLockings(child_element, option.getSupportedFeatures())
                self.setChildElementOptionalLiteral(child_element, "TRANSFORMER-STATUS-FORWARDING", option.getTransformerStatusForwarding())

    def writeServiceDependency(self, element: ET.Element, dependency: ServiceDependency):
        self.writeIdentifiable(element, cast(Identifiable, dependency))
        self.writeServiceDependencyAssignedDataType(element, dependency)
        self.setChildElementOptionalLiteral(element, "DIAGNOSTIC-RELEVANCE", dependency.getDiagnosticRelevance())
        self.writeSymbolicNameProps(element, dependency)

    def writeRoleBasedBswModuleEntryAssignment(self, element: ET.Element, assignment: RoleBasedBswModuleEntryAssignment):
        child_element = ET.SubElement(element, "ROLE-BASED-BSW-MODULE-ENTRY-ASSIGNMENT")
        self.writeARObject(child_element, assignment)
        self.setChildElementOptionalRefType(child_element, "ASSIGNED-ENTRY-REF", assignment.getAssignedEntryRef())
        self.setChildElementOptionalLiteral(child_element, "ROLE", assignment.getRole())
        self.writeVariationPointCapable(child_element, assignment)

    def writeBswServiceDependencyAssignedData(self, element: ET.Element, dependency: BswServiceDependency):
        assigned_data = dependency.getAssignedData()
        if len(assigned_data) > 0:
            child_element = ET.SubElement(element, "ASSIGNED-DATAS")
            for data in assigned_data:
                if isinstance(data, RoleBasedDataAssignment):
                    self.writeRoleBasedDataAssignment(child_element, data)
                else:
                    self.notImplemented("Unsupported Assigned Data <%s>" % type(data))

    def writeBswServiceDependencyAssignedEntryRoles(self, element: ET.Element, dependency: BswServiceDependency):
        assigned_entry_roles = dependency.getAssignedEntryRoles()
        if len(assigned_entry_roles) > 0:
            child_element = ET.SubElement(element, "ASSIGNED-ENTRY-ROLES")
            for assignment in assigned_entry_roles:
                if isinstance(assignment, RoleBasedBswModuleEntryAssignment):
                    self.writeRoleBasedBswModuleEntryAssignment(child_element, assignment)
                else:
                    self.notImplemented("Unsupported Assigned Entry Role <%s>" % type(assignment))

    def writeBswServiceDependencyServiceNeeds(self, element: ET.Element, dependency: BswServiceDependency):
        needs = dependency.getServiceNeeds()
        if needs is None:
            return
        child_element = ET.SubElement(element, "SERVICE-NEEDS")
        if isinstance(needs, BswMgrNeeds):
            self.writeBswMgrNeeds(child_element, needs)
        elif isinstance(needs, CryptoKeyManagementNeeds):
            self.writeCryptoKeyManagementNeeds(child_element, needs)
        elif isinstance(needs, CryptoServiceJobNeeds):
            self.writeCryptoServiceJobNeeds(child_element, needs)
        elif isinstance(needs, NvBlockNeeds):
            self.writeNvBlockNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticCommunicationManagerNeeds):
            self.writeDiagnosticCommunicationManagerNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticComponentNeeds):
            self.writeDiagnosticComponentNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticControlNeeds):
            self.writeDiagnosticControlNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticUploadDownloadNeeds):
            self.writeDiagnosticUploadDownloadNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticsCommunicationSecurityNeeds):
            self.writeDiagnosticsCommunicationSecurityNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticRoutineNeeds):
            self.writeDiagnosticRoutineNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticValueNeeds):
            self.writeDiagnosticValueNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticEventNeeds):
            self.writeDiagnosticEventNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticEventInfoNeeds):
            self.writeDiagnosticEventInfoNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticIoControlNeeds):
            self.writeDiagnosticIoControlNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticEnableConditionNeeds):
            self.writeDiagnosticEnableConditionNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticEventManagerNeeds):
            self.writeDiagnosticEventManagerNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticOperationCycleNeeds):
            self.writeDiagnosticOperationCycleNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticRequestFileTransferNeeds):
            self.writeDiagnosticRequestFileTransferNeeds(child_element, needs)
        elif isinstance(needs, DiagnosticStorageConditionNeeds):
            self.writeDiagnosticStorageConditionNeeds(child_element, needs)
        elif isinstance(needs, IndicatorStatusNeeds):
            self.writeIndicatorStatusNeeds(child_element, needs)
        elif isinstance(needs, J1939DcmDm19Support):
            self.writeJ1939DcmDm19Support(child_element, needs)
        elif isinstance(needs, J1939RmIncomingRequestServiceNeeds):
            self.writeJ1939RmIncomingRequestServiceNeeds(child_element, needs)
        elif isinstance(needs, J1939RmOutgoingRequestServiceNeeds):
            self.writeJ1939RmOutgoingRequestServiceNeeds(child_element, needs)
        elif isinstance(needs, FunctionInhibitionAvailabilityNeeds):
            self.writeFunctionInhibitionAvailabilityNeeds(child_element, needs)
        elif isinstance(needs, FunctionInhibitionNeeds):
            self.writeFunctionInhibitionNeeds(child_element, needs)
        elif isinstance(needs, FurtherActionByteNeeds):
            self.writeFurtherActionByteNeeds(child_element, needs)
        elif isinstance(needs, GlobalSupervisionNeeds):
            self.writeGlobalSupervisionNeeds(child_element, needs)
        elif isinstance(needs, HardwareTestNeeds):
            self.writeHardwareTestNeeds(child_element, needs)
        elif isinstance(needs, CryptoServiceNeeds):
            self.writeCryptoServiceNeeds(child_element, needs)
        elif isinstance(needs, EcuStateMgrUserNeeds):
            self.writeEcuStateMgrUserNeeds(child_element, needs)
        elif isinstance(needs, DtcStatusChangeNotificationNeeds):
            self.writeDtcStatusChangeNotificationNeeds(child_element, needs)
        elif isinstance(needs, DltUserNeeds):
            self.writeDltUserNeeds(child_element, needs)
        elif isinstance(needs, ComMgrUserNeeds):
            self.writeComMgrUserNeeds(child_element, needs)
        elif isinstance(needs, SupervisedEntityCheckpointNeeds):
            self.writeSupervisedEntityCheckpointNeeds(child_element, needs)
        elif isinstance(needs, SupervisedEntityNeeds):
            self.writeSupervisedEntityNeeds(child_element, needs)
        elif isinstance(needs, SyncTimeBaseMgrUserNeeds):
            self.writeSyncTimeBaseMgrUserNeeds(child_element, needs)
        elif isinstance(needs, V2xDataManagerNeeds):
            self.writeV2xDataManagerNeeds(child_element, needs)
        elif isinstance(needs, V2xFacUserNeeds):
            self.writeV2xFacUserNeeds(child_element, needs)
        elif isinstance(needs, V2xMUserNeeds):
            self.writeV2xMUserNeeds(child_element, needs)
        elif isinstance(needs, VendorSpecificServiceNeeds):
            self.writeVendorSpecificServiceNeeds(child_element, needs)
        elif isinstance(needs, WarningIndicatorRequestedBitNeeds):
            self.writeWarningIndicatorRequestedBitNeeds(child_element, needs)
        elif isinstance(needs, ErrorTracerNeeds):
            self.writeErrorTracerNeeds(child_element, needs)
        elif isinstance(needs, ObdInfoServiceNeeds):
            self.writeObdInfoServiceNeeds(child_element, needs)
        elif isinstance(needs, ObdMonitorServiceNeeds):
            self.writeObdMonitorServiceNeeds(child_element, needs)
        elif isinstance(needs, ObdPidServiceNeeds):
            self.writeObdPidServiceNeeds(child_element, needs)
        elif isinstance(needs, ObdControlServiceNeeds):
            self.writeObdControlServiceNeeds(child_element, needs)
        elif isinstance(needs, ObdRatioServiceNeeds):
            self.writeObdRatioServiceNeeds(child_element, needs)
        elif isinstance(needs, ObdRatioDenominatorNeeds):
            self.writeObdRatioDenominatorNeeds(child_element, needs)
        elif isinstance(needs, DoIpActivationLineNeeds):
            self.writeDoIpActivationLineNeeds(child_element, needs)
        elif isinstance(needs, DoIpGidNeeds):
            self.writeDoIpGidNeeds(child_element, needs)
        elif isinstance(needs, DoIpGidSynchronizationNeeds):
            self.writeDoIpGidSynchronizationNeeds(child_element, needs)
        elif isinstance(needs, DoIpPowerModeStatusNeeds):
            self.writeDoIpPowerModeStatusNeeds(child_element, needs)
        elif isinstance(needs, DoIpRoutingActivationAuthenticationNeeds):
            self.writeDoIpRoutingActivationAuthenticationNeeds(child_element, needs)
        elif isinstance(needs, DoIpRoutingActivationConfirmationNeeds):
            self.writeDoIpRoutingActivationConfirmationNeeds(child_element, needs)
        elif isinstance(needs, SecureOnBoardCommunicationNeeds):
            self.writeSecureOnBoardCommunicationNeeds(child_element, needs)
        elif isinstance(needs, IdsMgrCustomTimestampNeeds):
            self.writeIdsMgrCustomTimestampNeeds(child_element, needs)
        elif isinstance(needs, IdsMgrNeeds):
            self.writeIdsMgrNeeds(child_element, needs)
        else:
            self.notImplemented("Unsupported service needs <%s>" % type(needs))

    def writeBswServiceDependency(self, element: ET.Element, dependency: BswServiceDependency):
        child_element = ET.SubElement(element, "BSW-SERVICE-DEPENDENCY")
        self.writeARObject(child_element, dependency)
        ident = dependency.getIdent()
        if ident is not None:
            self.writeBswServiceDependencyIdent(child_element, ident)
        self.writeServiceDependencyAssignedDataType(child_element, dependency)
        self.writeBswServiceDependencyAssignedData(child_element, dependency)
        self.writeBswServiceDependencyAssignedEntryRoles(child_element, dependency)
        self.writeBswServiceDependencyServiceNeeds(child_element, dependency)
        self.writeSymbolicNameProps(child_element, dependency)

    def writeBswInternalBehaviorServiceDependencies(self, element: ET.Element, behavior: BswInternalBehavior):
        dependencies = behavior.getServiceDependencies()
        if len(dependencies) > 0:
            child_element = ET.SubElement(element, "SERVICE-DEPENDENCYS")
            for dependency in dependencies:
                if isinstance(dependency, BswServiceDependency):
                    self.writeBswServiceDependency(child_element, dependency)
                else:
                    self.notImplemented("Unsupported ServiceDependency <%s>" % type(dependency))

    def writeRoleBasedDataAssignment(self, element: ET.Element, assignment: RoleBasedDataAssignment):
        child_element = ET.SubElement(element, "ROLE-BASED-DATA-ASSIGNMENT")
        self.writeARObject(child_element, assignment)
        self.setChildElementOptionalIdentifier(child_element, "ROLE", assignment.getRole())
        self.setAutosarVariableRef(child_element, "USED-DATA-ELEMENT", assignment.getUsedDataElement())
        self.setAutosarParameterRef(child_element, "USED-PARAMETER-ELEMENT", assignment.getUsedParameterElement())
        self.setChildElementOptionalRefType(child_element, "USED-PIM-REF", assignment.getUsedPimRef())
        self.writeVariationPointCapable(child_element, assignment)

    def writeRoleBasedPortAssignment(self, element: ET.Element, assignment: RoleBasedPortAssignment):
        child_element = ET.SubElement(element, "ROLE-BASED-PORT-ASSIGNMENT")
        self.writeARObject(child_element, assignment)
        self.setChildElementOptionalRefType(child_element, "PORT-PROTOTYPE-REF", assignment.getPortPrototypeRef())
        self.setChildElementOptionalIdentifier(child_element, "ROLE", assignment.getRole())

    def writeSwcServiceDependencyAssignedData(self, element: ET.Element, dependency: SwcServiceDependency):
        assigned_data = dependency.getAssignedData()
        if len(assigned_data) > 0:
            child_element = ET.SubElement(element, "ASSIGNED-DATAS")
            for data in assigned_data:
                if isinstance(data, RoleBasedDataAssignment):
                    self.writeRoleBasedDataAssignment(child_element, data)
                else:
                    self.notImplemented("Unsupported Assigned Data <%s>" % type(data))

    def writeSwcServiceDependencyAssignedPorts(self, element: ET.Element, dependency: SwcServiceDependency):
        assigned_data = dependency.getAssignedPorts()
        if len(assigned_data) > 0:
            child_element = ET.SubElement(element, "ASSIGNED-PORTS")
            for data in assigned_data:
                if isinstance(data, RoleBasedPortAssignment):
                    self.writeRoleBasedPortAssignment(child_element, data)
                else:
                    self.notImplemented("Unsupported Assigned Data <%s>" % type(data))

    def writeServiceNeeds(self, element: ET.Element, needs: ServiceNeeds):
        self.writeIdentifiable(element, needs)

    def writeBswMgrNeeds(self, element: ET.Element, needs: BswMgrNeeds):
        child_element = ET.SubElement(element, "BSW-MGR-NEEDS")
        self.writeServiceNeeds(child_element, needs)

    def writeNvBlockNeeds(self, element: ET.Element, needs: NvBlockNeeds):
        child_element = ET.SubElement(element, "NV-BLOCK-NEEDS")
        self.logger.debug("write NvBlockNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "CALC-RAM-BLOCK-CRC", needs.getCalcRamBlockCrc())
        self.setChildElementOptionalBooleanValue(child_element, "CHECK-STATIC-BLOCK-ID", needs.getCheckStaticBlockId())
        self.setChildElementOptionalTimeValue(child_element, "CYCLIC-WRITING-PERIOD", needs.getCyclicWritingPeriod())
        self.setChildElementOptionalPositiveInteger(child_element, "N-DATA-SETS", cast(Integer, needs.getNDataSets()))
        self.setChildElementOptionalPositiveInteger(child_element, "N-ROM-BLOCKS", cast(Integer, needs.getNRomBlocks()))
        self.setChildElementOptionalLiteral(child_element, "RAM-BLOCK-STATUS-CONTROL", needs.getRamBlockStatusControl())
        self.setChildElementOptionalBooleanValue(child_element, "READONLY", needs.getReadonly())
        self.setChildElementOptionalLiteral(child_element, "RELIABILITY", needs.getReliability())
        self.setChildElementOptionalBooleanValue(child_element, "RESISTANT-TO-CHANGED-SW", needs.getResistantToChangedSw())
        self.setChildElementOptionalBooleanValue(child_element, "RESTORE-AT-START", needs.getRestoreAtStart())
        self.setChildElementOptionalBooleanValue(child_element, "SELECT-BLOCK-FOR-FIRST-INIT-ALL", needs.getSelectBlockForFirstInitAll())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-AT-SHUTDOWN", needs.getStoreAtShutdown())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-CYCLIC", needs.getStoreCyclic())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-EMERGENCY", needs.getStoreEmergency())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-IMMEDIATE", needs.getStoreImmediate())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-ON-CHANGE", needs.getStoreOnChange())
        self.setChildElementOptionalBooleanValue(child_element, "USE-AUTO-VALIDATION-AT-SHUT-DOWN", needs.getUseAutoValidationAtShutDown())
        self.setChildElementOptionalBooleanValue(child_element, "USE-CRC-COMP-MECHANISM", needs.getUseCRCCompMechanism())
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-ONLY-ONCE", needs.getWriteOnlyOnce())
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-VERIFICATION", needs.getWriteVerification())
        self.setChildElementOptionalPositiveInteger(child_element, "WRITING-FREQUENCY", cast(Integer, needs.getWritingFrequency()))
        self.setChildElementOptionalLiteral(child_element, "WRITING-PRIORITY", needs.getWritingPriority())

    def writeDiagnosticCapabilityElement(self, element: ET.Element, needs: DiagnosticCapabilityElement):
        self.writeServiceNeeds(element, needs)
        if not isinstance(needs, DiagnosticCapabilityElement):
            return
        audiences = needs.getAudiences()
        if len(audiences) > 0:
            audiences_tag = ET.SubElement(element, "AUDIENCES")
            for audience in audiences:
                audience_element = ET.SubElement(audiences_tag, "AUDIENCE")
                audience_element.text = audience.getValue()
        self.setChildElementOptionalDiagRequirementIdString(element, "DIAG-REQUIREMENT", needs.getDiagRequirement())
        self.setChildElementOptionalPositiveInteger(element, "SECURITY-ACCESS-LEVEL", cast(Integer, needs.getSecurityAccessLevel()))

    def writeDiagnosticCommunicationManagerNeeds(self, element: ET.Element, needs: DiagnosticCommunicationManagerNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS")
        self.logger.debug("write DiagnosticCommunicationManagerNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "SERVICE-REQUEST-CALLBACK-TYPE", needs.getServiceRequestCallbackType())

    def writeDiagnosticRoutineNeeds(self, element: ET.Element, needs: DiagnosticRoutineNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-NEEDS")
        self.logger.debug("write DiagnosticRoutineNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType())
        self.setChildElementOptionalIntegerValue(child_element, "RID-NUMBER", cast(Integer, needs.getRidNumber()))

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self.setChildElementOptionalEnumValue(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess())
        self.setChildElementOptionalIntegerValue(child_element, "DID-NUMBER", cast(Integer, needs.getDidNumber()))
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self.setChildElementOptionalEnumValue(child_element, "PROCESSING-STYLE", needs.getProcessingStyle())

    def writeObdInfoServiceNeeds(self, element: ET.Element, needs: ObdInfoServiceNeeds):
        child_element = ET.SubElement(element, "OBD-INFO-SERVICE-NEEDS")
        self.logger.debug("write ObdInfoServiceNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeObdMonitorServiceNeeds(self, element: ET.Element, needs: ObdMonitorServiceNeeds):
        child_element = ET.SubElement(element, "OBD-MONITOR-SERVICE-NEEDS")
        self.logger.debug("write ObdMonitorServiceNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalRefType(child_element, "APPLICATION-DATA-TYPE-REF", needs.getApplicationDataTypeRef())
        self.setChildElementOptionalRefType(child_element, "EVENT-NEEDS-REF", needs.getEventNeedsRef())
        self.setChildElementOptionalPositiveInteger(child_element, "UNIT-AND-SCALING-ID", cast(Integer, needs.getUnitAndScalingId()))
        self.setChildElementOptionalLiteral(child_element, "UPDATE-KIND", needs.getUpdateKind())

    def writeObdPidServiceNeeds(self, element: ET.Element, needs: ObdPidServiceNeeds):
        child_element = ET.SubElement(element, "OBD-PID-SERVICE-NEEDS")
        self.logger.debug("write ObdPidServiceNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeObdControlServiceNeeds(self, element: ET.Element, needs: ObdControlServiceNeeds):
        child_element = ET.SubElement(element, "OBD-CONTROL-SERVICE-NEEDS")
        self.logger.debug("write ObdControlServiceNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeObdRatioServiceNeeds(self, element: ET.Element, needs: ObdRatioServiceNeeds):
        child_element = ET.SubElement(element, "OBD-RATIO-SERVICE-NEEDS")
        self.logger.debug("write ObdRatioServiceNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "CONNECTION-TYPE", needs.getConnectionType())
        self.setChildElementOptionalRefType(child_element, "RATE-BASED-MONITORED-EVENT-REF", needs.getRateBasedMonitoredEventRef())
        self.setChildElementOptionalRefType(child_element, "USED-FID-REF", needs.getUsedFidRef())

    def setDiagEventDebounceCounterBased(self, element: ET.Element, algorithm: DiagEventDebounceCounterBased):
        child_element = ET.SubElement(element, "DIAG-EVENT-DEBOUNCE-COUNTER-BASED")
        self.writeIdentifiable(child_element, algorithm)
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-BASED-FDC-THRESHOLD-STORAGE-VALUE", algorithm.getCounterBasedFdcThresholdStorageValue())
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-DECREMENT-STEP-SIZE", algorithm.getCounterDecrementStepSize())
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-FAILED-THRESHOLD", algorithm.getCounterFailedThreshold())
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-INCREMENT-STEP-SIZE", algorithm.getCounterIncrementStepSize())
        self.setChildElementOptionalBooleanValue(child_element, "COUNTER-JUMP-DOWN", algorithm.getCounterJumpDown())
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-JUMP-DOWN-VALUE", algorithm.getCounterJumpDownValue())
        self.setChildElementOptionalBooleanValue(child_element, "COUNTER-JUMP-UP", algorithm.getCounterJumpUp())
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-JUMP-UP-VALUE", algorithm.getCounterJumpUpValue())
        self.setChildElementOptionalIntegerValue(child_element, "COUNTER-PASSED-THRESHOLD", algorithm.getCounterPassedThreshold())

    def setDiagEventDebounceMonitorInternal(self, element: ET.Element, algorithm: DiagEventDebounceMonitorInternal):
        child_element = ET.SubElement(element, "DIAG-EVENT-DEBOUNCE-MONITOR-INTERNAL")
        self.writeDiagnosticCapabilityElement(child_element, cast(DiagnosticCapabilityElement, algorithm))

    def setDiagEventDebounceTimeBased(self, element: ET.Element, algorithm: DiagEventDebounceTimeBased):
        child_element = ET.SubElement(element, "DIAG-EVENT-DEBOUNCE-TIME-BASED")
        self.writeDiagnosticCapabilityElement(child_element, cast(DiagnosticCapabilityElement, algorithm))
        self.setChildElementOptionalTimeValue(child_element, "TIME-BASED-FDC-THRESHOLD-STORAGE-VALUE", algorithm.getTimeBasedFdcThresholdStorageValue())
        self.setChildElementOptionalTimeValue(child_element, "TIME-FAILED-THRESHOLD", algorithm.getTimeFailedThreshold())
        self.setChildElementOptionalTimeValue(child_element, "TIME-PASSED-THRESHOLD", algorithm.getTimePassedThreshold())

    def writeDiagEventDebounceAlgorithm(self, element: ET.Element, needs: DiagnosticEventNeeds):
        algorithm = needs.getDiagEventDebounceAlgorithm()
        if algorithm is not None:
            child_element = ET.SubElement(element, "DIAG-EVENT-DEBOUNCE-ALGORITHM")
            if isinstance(algorithm, DiagEventDebounceCounterBased):
                self.setDiagEventDebounceCounterBased(child_element, algorithm)
            elif isinstance(algorithm, DiagEventDebounceMonitorInternal):
                self.setDiagEventDebounceMonitorInternal(child_element, algorithm)
            elif isinstance(algorithm, DiagEventDebounceTimeBased):
                self.setDiagEventDebounceTimeBased(child_element, algorithm)
            else:
                self.notImplemented("Unsupported DiagEventDebounceAlgorithm <%s>" % type(algorithm))

    def writeDiagnosticEventNeeds(self, element: ET.Element, needs: DiagnosticEventNeeds):
        # self.logger.debug("Write DiagnosticEventNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        refs = needs.getDeferringFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "DEFERRING-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "DEFERRING-FID-REF", ref)
        self.writeDiagEventDebounceAlgorithm(child_element, needs)
        self.setChildElementOptionalRefType(child_element, "INHIBITING-FID-REF", needs.getInhibitingFidRef())
        refs = needs.getInhibitingSecondaryFidRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "INHIBITING-SECONDARY-FID-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper, "INHIBITING-SECONDARY-FID-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "PRESTORED-FREEZEFRAME-STORED-IN-NVM", needs.getPrestoredFreezeframeStoredInNvm())
        self.setChildElementOptionalPositiveInteger(child_element, "UDS-DTC-NUMBER", cast(Integer, needs.getUdsDtcNumber()))
        self.setChildElementOptionalBooleanValue(child_element, "USES-MONITOR-DATA", needs.getUsesMonitorData())

    def writeDiagnosticIoControlNeeds(self, element: ET.Element, needs: DiagnosticIoControlNeeds):
        # self.logger.debug("Write DiagnosticIoControlNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalRefType(child_element, "CURRENT-VALUE-REF", needs.getCurrentValueRef())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE-SUPPORTED", needs.getFreezeCurrentStateSupported())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT-SUPPORTED", needs.getResetToDefaultSupported())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT-SUPPORTED", needs.getShortTermAdjustmentSupported())

    def writeDiagnosticEventManagerNeeds(self, element: ET.Element, needs: DiagnosticEventManagerNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-MANAGER-NEEDS")
        self.logger.debug("write DiagnosticEventManagerNeeds %s" % needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeFunctionInhibitionNeeds(self, element: ET.Element, needs: FunctionInhibitionNeeds):
        child_element = ET.SubElement(element, "FUNCTION-INHIBITION-NEEDS")
        self.logger.debug("write FunctionInhibitionNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeCryptoServiceNeeds(self, element: ET.Element, needs: CryptoServiceNeeds):
        # self.logger.debug("Write CryptoServiceNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalString(child_element, "ALGORITHM-FAMILY", needs.getAlgorithmFamily())
        self.setChildElementOptionalString(child_element, "ALGORITHM-MODE", needs.getAlgorithmMode())
        self.setChildElementOptionalString(child_element, "CRYPTO-KEY-DESCRIPTION", needs.getCryptoKeyDescription())
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-KEY-LENGTH", cast(Integer, needs.getMaximumKeyLength()))

    def writeEcuStateMgrUserNeeds(self, element: ET.Element, needs: EcuStateMgrUserNeeds):
        # self.logger.debug("write EcuStateMgrUserNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "ECU-STATE-MGR-USER-NEEDS")
        self.writeServiceNeeds(child_element, needs)

    def writeDltUserNeeds(self, element: ET.Element, needs: DltUserNeeds):
        # self.logger.debug("Write DtcStatusChangeNotificationNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DLT-USER-NEEDS")
        self.writeServiceNeeds(child_element, needs)

    def writeComMgrUserNeeds(self, element: ET.Element, needs: ComMgrUserNeeds):
        # self.logger.debug("Write ComMgrUserNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "COM-MGR-USER-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "MAX-COMM-MODE", needs.getMaxCommMode())

    def writeSyncTimeBaseMgrUserNeeds(self, element: ET.Element, needs: SyncTimeBaseMgrUserNeeds):
        child_element = ET.SubElement(element, "SYNC-TIME-BASE-MGR-USER-NEEDS")
        self.logger.debug("write SyncTimeBaseMgrUserNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeSupervisedEntityNeeds(self, element: ET.Element, needs: SupervisedEntityNeeds):
        child_element = ET.SubElement(element, "SUPERVISED-ENTITY-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "ACTIVATE-AT-START", needs.getActivateAtStart())
        refs = needs.getCheckpointsRefs()
        if len(refs) > 0:
            wrapper = ET.SubElement(child_element, "CHECKPOINTSS")
            for ref in refs:
                cond_tag = ET.SubElement(wrapper, "SUPERVISED-ENTITY-CHECKPOINT-NEEDS-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "SUPERVISED-ENTITY-CHECKPOINT-NEEDS-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "ENABLE-DEACTIVATION", needs.getEnableDeactivation())
        self.setChildElementOptionalTimeValue(child_element, "EXPECTED-ALIVE-CYCLE", needs.getExpectedAliveCycle())
        self.setChildElementOptionalTimeValue(child_element, "MAX-ALIVE-CYCLE", needs.getMaxAliveCycle())
        self.setChildElementOptionalTimeValue(child_element, "MIN-ALIVE-CYCLE", needs.getMinAliveCycle())
        self.setChildElementOptionalPositiveInteger(child_element, "TOLERATED-FAILED-CYCLES", cast(Integer, needs.getToleratedFailedCycles()))

    def writeSwcServiceDependencyServiceNeeds(self, element: ET.Element, parent: SwcServiceDependency):
        needs = parent.getServiceNeeds()
        if needs is not None:
            child_element = ET.SubElement(element, "SERVICE-NEEDS")
            if isinstance(needs, BswMgrNeeds):
                self.writeBswMgrNeeds(child_element, needs)
            elif isinstance(needs, NvBlockNeeds):
                self.writeNvBlockNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticCommunicationManagerNeeds):
                self.writeDiagnosticCommunicationManagerNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticComponentNeeds):
                self.writeDiagnosticComponentNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticControlNeeds):
                self.writeDiagnosticControlNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticUploadDownloadNeeds):
                self.writeDiagnosticUploadDownloadNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticsCommunicationSecurityNeeds):
                self.writeDiagnosticsCommunicationSecurityNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticRoutineNeeds):
                self.writeDiagnosticRoutineNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticValueNeeds):
                self.writeDiagnosticValueNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticEventNeeds):
                self.writeDiagnosticEventNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticEventInfoNeeds):
                self.writeDiagnosticEventInfoNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticIoControlNeeds):
                self.writeDiagnosticIoControlNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticEnableConditionNeeds):
                self.writeDiagnosticEnableConditionNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticEventManagerNeeds):
                self.writeDiagnosticEventManagerNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticOperationCycleNeeds):
                self.writeDiagnosticOperationCycleNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticRequestFileTransferNeeds):
                self.writeDiagnosticRequestFileTransferNeeds(child_element, needs)
            elif isinstance(needs, DiagnosticStorageConditionNeeds):
                self.writeDiagnosticStorageConditionNeeds(child_element, needs)
            elif isinstance(needs, IndicatorStatusNeeds):
                self.writeIndicatorStatusNeeds(child_element, needs)
            elif isinstance(needs, J1939DcmDm19Support):
                self.writeJ1939DcmDm19Support(child_element, needs)
            elif isinstance(needs, J1939RmIncomingRequestServiceNeeds):
                self.writeJ1939RmIncomingRequestServiceNeeds(child_element, needs)
            elif isinstance(needs, J1939RmOutgoingRequestServiceNeeds):
                self.writeJ1939RmOutgoingRequestServiceNeeds(child_element, needs)
            elif isinstance(needs, FunctionInhibitionAvailabilityNeeds):
                self.writeFunctionInhibitionAvailabilityNeeds(child_element, needs)
            elif isinstance(needs, FunctionInhibitionNeeds):
                self.writeFunctionInhibitionNeeds(child_element, needs)
            elif isinstance(needs, FurtherActionByteNeeds):
                self.writeFurtherActionByteNeeds(child_element, needs)
            elif isinstance(needs, GlobalSupervisionNeeds):
                self.writeGlobalSupervisionNeeds(child_element, needs)
            elif isinstance(needs, HardwareTestNeeds):
                self.writeHardwareTestNeeds(child_element, needs)
            elif isinstance(needs, SupervisedEntityCheckpointNeeds):
                self.writeSupervisedEntityCheckpointNeeds(child_element, needs)
            elif isinstance(needs, SyncTimeBaseMgrUserNeeds):
                self.writeSyncTimeBaseMgrUserNeeds(child_element, needs)
            elif isinstance(needs, V2xDataManagerNeeds):
                self.writeV2xDataManagerNeeds(child_element, needs)
            elif isinstance(needs, V2xFacUserNeeds):
                self.writeV2xFacUserNeeds(child_element, needs)
            elif isinstance(needs, V2xMUserNeeds):
                self.writeV2xMUserNeeds(child_element, needs)
            elif isinstance(needs, VendorSpecificServiceNeeds):
                self.writeVendorSpecificServiceNeeds(child_element, needs)
            elif isinstance(needs, WarningIndicatorRequestedBitNeeds):
                self.writeWarningIndicatorRequestedBitNeeds(child_element, needs)
            elif isinstance(needs, CryptoKeyManagementNeeds):
                self.writeCryptoKeyManagementNeeds(child_element, needs)
            elif isinstance(needs, CryptoServiceJobNeeds):
                self.writeCryptoServiceJobNeeds(child_element, needs)
            elif isinstance(needs, CryptoServiceNeeds):
                self.writeCryptoServiceNeeds(child_element, needs)
            elif isinstance(needs, EcuStateMgrUserNeeds):
                self.writeEcuStateMgrUserNeeds(child_element, needs)
            elif isinstance(needs, DtcStatusChangeNotificationNeeds):
                self.writeDtcStatusChangeNotificationNeeds(child_element, needs)
            elif isinstance(needs, DltUserNeeds):
                self.writeDltUserNeeds(child_element, needs)
            elif isinstance(needs, ComMgrUserNeeds):
                self.writeComMgrUserNeeds(child_element, needs)
            elif isinstance(needs, ErrorTracerNeeds):
                self.writeErrorTracerNeeds(child_element, needs)
            elif isinstance(needs, ObdInfoServiceNeeds):
                self.writeObdInfoServiceNeeds(child_element, needs)
            elif isinstance(needs, ObdMonitorServiceNeeds):
                self.writeObdMonitorServiceNeeds(child_element, needs)
            elif isinstance(needs, ObdPidServiceNeeds):
                self.writeObdPidServiceNeeds(child_element, needs)
            elif isinstance(needs, ObdControlServiceNeeds):
                self.writeObdControlServiceNeeds(child_element, needs)
            elif isinstance(needs, ObdRatioServiceNeeds):
                self.writeObdRatioServiceNeeds(child_element, needs)
            elif isinstance(needs, ObdRatioDenominatorNeeds):
                self.writeObdRatioDenominatorNeeds(child_element, needs)
            elif isinstance(needs, DoIpActivationLineNeeds):
                self.writeDoIpActivationLineNeeds(child_element, needs)
            elif isinstance(needs, DoIpGidNeeds):
                self.writeDoIpGidNeeds(child_element, needs)
            elif isinstance(needs, DoIpGidSynchronizationNeeds):
                self.writeDoIpGidSynchronizationNeeds(child_element, needs)
            elif isinstance(needs, DoIpPowerModeStatusNeeds):
                self.writeDoIpPowerModeStatusNeeds(child_element, needs)
            elif isinstance(needs, DoIpRoutingActivationAuthenticationNeeds):
                self.writeDoIpRoutingActivationAuthenticationNeeds(child_element, needs)
            elif isinstance(needs, DoIpRoutingActivationConfirmationNeeds):
                self.writeDoIpRoutingActivationConfirmationNeeds(child_element, needs)
            elif isinstance(needs, SecureOnBoardCommunicationNeeds):
                self.writeSecureOnBoardCommunicationNeeds(child_element, needs)
            elif isinstance(needs, IdsMgrCustomTimestampNeeds):
                self.writeIdsMgrCustomTimestampNeeds(child_element, needs)
            elif isinstance(needs, IdsMgrNeeds):
                self.writeIdsMgrNeeds(child_element, needs)
            else:
                self.notImplemented("Unsupported service needs <%s>" % type(needs))

    def writeSwcServiceDependencyRepresentedPortGroup(self, element: ET.Element, dependency: SwcServiceDependency):
        self.setChildElementOptionalRefType(element, "REPRESENTED-PORT-GROUP-REF", dependency.getRepresentedPortGroupRef())

    def writeSwcServiceDependency(self, element: ET.Element, dependency: SwcServiceDependency):
        child_element = ET.SubElement(element, "SWC-SERVICE-DEPENDENCY")
        self.writeServiceDependency(child_element, dependency)
        self.writeSwcServiceDependencyAssignedData(child_element, dependency)
        self.writeSwcServiceDependencyAssignedPorts(child_element, dependency)
        self.writeSwcServiceDependencyRepresentedPortGroup(child_element, dependency)
        self.writeSwcServiceDependencyServiceNeeds(child_element, dependency)

    def writeSwcInternalBehaviorServiceDependencies(self, element: ET.Element, behavior: SwcInternalBehavior):
        dependencies = behavior.getSwcServiceDependencies()
        if len(dependencies) > 0:
            child_element = ET.SubElement(element, "SERVICE-DEPENDENCYS")
            for dependency in dependencies:
                if isinstance(dependency, SwcServiceDependency):
                    self.writeSwcServiceDependency(child_element, dependency)
                else:
                    self.notImplemented("Unsupported ServiceDependency <%s>" % type(dependency))

    def setIncludedDataTypeSets(self, element: ET.Element, sets: List[IncludedDataTypeSet]):
        if len(sets) > 0:
            include_data_type_sets_tag = ET.SubElement(element, "INCLUDED-DATA-TYPE-SETS")
            for set in sets:
                child_element = ET.SubElement(include_data_type_sets_tag, "INCLUDED-DATA-TYPE-SET")
                self.writeARObject(child_element, set)
                type_refs = set.getDataTypeRefs()
                if len(type_refs) > 0:
                    data_type_refs_tag = ET.SubElement(child_element, "DATA-TYPE-REFS")
                    for type_ref in type_refs:
                        self.setChildElementOptionalRefType(data_type_refs_tag, "DATA-TYPE-REF", type_ref)
                self.setChildElementOptionalLiteral(child_element, "LITERAL-PREFIX", set.getLiteralPrefix())

    def writeIncludedModeDeclarationGroupSet(self, element: ET.Element, set: IncludedModeDeclarationGroupSet):
        if set is not None:
            child_element = ET.SubElement(element, "INCLUDED-MODE-DECLARATION-GROUP-SET")
            refs = set.getModeDeclarationGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "MODE-DECLARATION-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "MODE-DECLARATION-GROUP-REF", ref)
            self.setChildElementOptionalIdentifier(child_element, "PREFIX", set.getPrefix())

    def writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(self, element: ET.Element, behavior: SwcInternalBehavior):
        group_sets = behavior.getIncludedModeDeclarationGroupSets()
        if len(group_sets) > 0:
            child_element = ET.SubElement(element, "INCLUDED-MODE-DECLARATION-GROUP-SETS")
            for group_set in group_sets:
                if isinstance(group_set, IncludedModeDeclarationGroupSet):
                    self.writeIncludedModeDeclarationGroupSet(child_element, group_set)
                else:
                    self.notImplemented("Unsupported IncludedModeDeclarationGroupSet <%s>" % type(group_set))

    def writeSwcInternalBehaviorInstantiationDataDefProps(self, element: ET.Element, behavior: SwcInternalBehavior):
        props_list = behavior.getInstantiationDataDefProps()
        if len(props_list) > 0:
            props_tag = ET.SubElement(element, "INSTANTIATION-DATA-DEF-PROPSS")
            for props in props_list:
                if isinstance(props, InstantiationDataDefProps):
                    child_element = ET.SubElement(props_tag, "INSTANTIATION-DATA-DEF-PROPS")
                    self.writeARObject(child_element, props)
                    self.setAutosarParameterRef(child_element, "PARAMETER-INSTANCE", props.getParameterInstance())
                    self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
                    self.setAutosarVariableRef(child_element, "VARIABLE-INSTANCE", props.getVariableInstance())
                    self.writeVariationPointCapable(child_element, props)
                else:
                    self.notImplemented("Unsupported InstantiationDataDefProps <%s>" % type(props))

    def writeSwcInternalBehavior(self, element: ET.Element, behavior: SwcInternalBehavior):
        self.logger.debug("writeSwInternalBehavior %s" % behavior.getShortName())
        child_element = ET.SubElement(element, "SWC-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)

        self.writeSwcInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorEvents(child_element, behavior)
        self.writeSwcInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeSwcInternalBehaviorExplicitInterRunnableVariables(child_element, behavior)
        self.setChildElementOptionalEnumValue(child_element, "HANDLE-TERMINATION-AND-RESTART", behavior.getHandleTerminationAndRestart())
        self.writeSwcInternalBehaviorImplicitInterRunnableVariables(child_element, behavior)
        self.setIncludedDataTypeSets(child_element, behavior.getIncludedDataTypeSets())
        self.writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(child_element, behavior)
        self.writeSwcInternalBehaviorInstantiationDataDefProps(child_element, behavior)
        self.writeSwcInternalBehaviorPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorParameterDataPrototypes(child_element, "PER-INSTANCE-PARAMETERS", behavior.getPerInstanceParameters())
        self.writeSwcInternalBehaviorPortAPIOptions(child_element, behavior)
        self.writeSwcInternalBehaviorRunnables(child_element, behavior)
        self.writeSwcInternalBehaviorServiceDependencies(child_element, behavior)
        self.writeSwcInternalBehaviorParameterDataPrototypes(child_element, "SHARED-PARAMETERS", behavior.getSharedParameters())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-MULTIPLE-INSTANTIATION", behavior.getSupportsMultipleInstantiation())
        self.writeSwcInternalBehaviorVariationPointProxies(child_element, behavior)

    def writeAtomicSwComponentTypeInternalBehaviors(self, element: ET.Element, behavior: Optional[InternalBehavior]):
        if behavior is not None:
            behaviors_tag = ET.SubElement(element, "INTERNAL-BEHAVIORS")
            if isinstance(behavior, SwcInternalBehavior):
                self.writeSwcInternalBehavior(behaviors_tag, behavior)
            else:
                self.notImplemented("Unsupported Internal Behaviors <%s>" % type(behavior))

    def writeAtomicSwComponentType(self, element: ET.Element, sw_component: AtomicSwComponentType):
        self.writeSwComponentType(element, sw_component)
        self.writeAtomicSwComponentTypeInternalBehaviors(element, sw_component.getInternalBehavior())
        self.writeSymbolProps(element, sw_component.getSymbolProps())

    def writeComplexDeviceDriverSwComponentType(self, element: ET.Element, sw_component: ComplexDeviceDriverSwComponentType):
        self.logger.debug("writeComplexDeviceDriverSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeHardwareElementRefs(child_element, sw_component.getHardwareElementRefs())

    def writeHardwareElementRefs(self, element: ET.Element, refs: List[RefType]):
        if len(refs) > 0:
            child_element = ET.SubElement(element, "HARDWARE-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "HARDWARE-ELEMENT-REF", ref)

    def writeCode(self, element: ET.Element, code_desc: Code):
        # self.logger.debug("Write Code %s" % code_desc.getShortName())
        child_element = ET.SubElement(element, "CODE")
        self.writeIdentifiable(child_element, code_desc)
        self.writeArtifactDescriptor(child_element, code_desc)
        self.writeCodeCallbackHeaderRefs(child_element, code_desc)

    def writeCodeDescriptors(self, element: ET.Element, impl: Implementation):
        descs = impl.getCodeDescriptors()
        if len(descs) > 0:
            child_element = ET.SubElement(element, "CODE-DESCRIPTORS")
            for desc in descs:
                if isinstance(desc, Code):
                    self.writeCode(child_element, desc)
                else:
                    self.notImplemented("Unsupported Code Descriptor <%s>" % type(desc))

    def setMemorySectionOptions(self, element: ET.Element, options: List[Identifier]):
        if len(options) > 0:
            child_element = ET.SubElement(element, "OPTIONS")
            for option in options:
                self.setChildElementOptionalIdentifier(child_element, "OPTION", option)

    def writeMemorySectionExecutableEntityRefs(self, element: ET.Element, memory_section: MemorySection):
        refs = memory_section.getExecutableEntityRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "EXECUTABLE-ENTITY-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "EXECUTABLE-ENTITY-REF", ref)

    def writeMemorySections(self, element: ET.Element, consumption: ResourceConsumption):
        memory_sections = consumption.getMemorySections()
        if len(memory_sections) > 0:
            sections_tag = ET.SubElement(element, "MEMORY-SECTIONS")
            for memory_section in memory_sections:
                child_element = ET.SubElement(sections_tag, "MEMORY-SECTION")
                # VARIATION-POINT is written after the group MEMORY-SECTION members
                # (seqOffset=10000 in the R23-11 XSD), so the generic emission inside
                # writeIdentifiable is suppressed here.
                self.writeIdentifiable(child_element, memory_section, write_variation_point=False)
                self.setChildElementOptionalAlignmentType(child_element, "ALIGNMENT", memory_section.getAlignment())
                self.writeMemorySectionExecutableEntityRefs(child_element, memory_section)
                self.setChildElementOptionalCIdentifier(child_element, "MEM-CLASS-SYMBOL", memory_section.getMemClassSymbol())
                self.setMemorySectionOptions(child_element, memory_section.getOptions())
                self.setChildElementOptionalRefType(child_element, "PREFIX-REF", memory_section.getPrefixRef())
                self.setChildElementOptionalPositiveInteger(child_element, "SIZE", cast(Integer, memory_section.getSize()))
                self.setChildElementOptionalRefType(child_element, "SW-ADDRMETHOD-REF", memory_section.getSwAddrMethodRef())
                self.setChildElementOptionalIdentifier(child_element, "SYMBOL", memory_section.getSymbol())
                self.writeVariationPoint(child_element, memory_section.getVariationPoint())
                self.logger.debug("Write MemorySection %s" % memory_section.getShortName())

    def setMultidimensionalTime(self, element: ET.Element, key: str, value: Optional[MultidimensionalTime]):
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalCseCodeType(child_element, "CSE-CODE", value.getCseCode())
            self.setChildElementOptionalIntegerValue(child_element, "CSE-CODE-FACTOR", value.getCseCodeFactor())

    def writeHardwareConfiguration(self, element: ET.Element, config):
        if config is not None:
            child_element = ET.SubElement(element, "HARDWARE-CONFIGURATION")
            self.writeARObject(child_element, config)
            self.setChildElementOptionalLiteral(child_element, "ADDITIONAL-INFORMATION", config.getAdditionalInformation())
            self.setChildElementOptionalLiteral(child_element, "PROCESSOR-MODE", config.getProcessorMode())
            self.setChildElementOptionalLiteral(child_element, "PROCESSOR-SPEED", config.getProcessorSpeed())

    def writeSoftwareContext(self, element: ET.Element, context):
        if context is not None:
            child_element = ET.SubElement(element, "SOFTWARE-CONTEXT")
            self.writeARObject(child_element, context)
            self.setChildElementOptionalLiteral(child_element, "INPUT", context.getInput())
            self.setChildElementOptionalLiteral(child_element, "STATE", context.getState())

    def writeExecutionTime(self, element: ET.Element, execution_time):
        self.writeIdentifiable(element, execution_time)
        self.setChildElementOptionalRefType(element, "EXCLUSIVE-AREA-REF", execution_time.getExclusiveAreaRef())
        self.setChildElementOptionalRefType(element, "EXECUTABLE-ENTITY-REF", execution_time.getExecutableEntityRef())
        self.writeHardwareConfiguration(element, execution_time.getHardwareConfiguration())
        self.setChildElementOptionalRefType(element, "HW-ELEMENT-REF", execution_time.getHwElementRef())
        included_library_refs = execution_time.getIncludedLibraryRefs()
        if len(included_library_refs) > 0:
            refs_element = ET.SubElement(element, "INCLUDED-LIBRARY-REFS")
            for ref in included_library_refs:
                self.setChildElementOptionalRefType(refs_element, "INCLUDED-LIBRARY-REF", ref)
        memory_section_locations = execution_time.getMemorySectionLocations()
        if len(memory_section_locations) > 0:
            locations_element = ET.SubElement(element, "MEMORY-SECTION-LOCATIONS")
            for location in memory_section_locations:
                location_element = ET.SubElement(locations_element, "MEMORY-SECTION-LOCATION")
                self.setChildElementOptionalRefType(location_element, "PROVIDED-MEMORY-REF", location.getProvidedMemoryRef())
                self.setChildElementOptionalRefType(location_element, "SOFTWARE-MEMORY-SECTION-REF", location.getSoftwareMemorySectionRef())
        self.writeSoftwareContext(element, execution_time.getSoftwareContext())

    def writeAnalyzedExecutionTime(self, element: ET.Element, execution_time: AnalyzedExecutionTime):
        child_element = ET.SubElement(element, "ANALYZED-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setMultidimensionalTime(child_element, "BEST-CASE-EXECUTION-TIME", execution_time.getBestCaseExecutionTime())
        self.setMultidimensionalTime(child_element, "WORST-CASE-EXECUTION-TIME", execution_time.getWorstCaseExecutionTime())

    def writeMeasuredExecutionTime(self, element: ET.Element, execution_time: MeasuredExecutionTime):
        child_element = ET.SubElement(element, "MEASURED-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setMultidimensionalTime(child_element, "MAXIMUM-EXECUTION-TIME", execution_time.getMaximumExecutionTime())
        self.setMultidimensionalTime(child_element, "MINIMUM-EXECUTION-TIME", execution_time.getMinimumExecutionTime())
        self.setMultidimensionalTime(child_element, "NOMINAL-EXECUTION-TIME", execution_time.getNominalExecutionTime())

    def writeSimulatedExecutionTime(self, element: ET.Element, execution_time: SimulatedExecutionTime):
        child_element = ET.SubElement(element, "SIMULATED-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setMultidimensionalTime(child_element, "MAXIMUM-EXECUTION-TIME", execution_time.getMaximumExecutionTime())
        self.setMultidimensionalTime(child_element, "MINIMUM-EXECUTION-TIME", execution_time.getMinimumExecutionTime())
        self.setMultidimensionalTime(child_element, "NOMINAL-EXECUTION-TIME", execution_time.getNominalExecutionTime())

    def writeRoughEstimateOfExecutionTime(self, element: ET.Element, execution_time: RoughEstimateOfExecutionTime):
        child_element = ET.SubElement(element, "ROUGH-ESTIMATE-OF-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setChildElementOptionalLiteral(child_element, "ADDITIONAL-INFORMATION", execution_time.getAdditionalInformation())
        self.setMultidimensionalTime(child_element, "ESTIMATED-EXECUTION-TIME", execution_time.getEstimatedExecutionTime())

    def writeExecutionTimes(self, element: ET.Element, execution_times: List):
        if len(execution_times) > 0:
            child_element = ET.SubElement(element, "EXECUTION-TIMES")
            for execution_time in execution_times:
                if isinstance(execution_time, AnalyzedExecutionTime):
                    self.writeAnalyzedExecutionTime(child_element, execution_time)
                elif isinstance(execution_time, MeasuredExecutionTime):
                    self.writeMeasuredExecutionTime(child_element, execution_time)
                elif isinstance(execution_time, RoughEstimateOfExecutionTime):
                    self.writeRoughEstimateOfExecutionTime(child_element, execution_time)
                elif isinstance(execution_time, SimulatedExecutionTime):
                    self.writeSimulatedExecutionTime(child_element, execution_time)
                else:
                    self.notImplemented("Unsupported Execution Time: <%s>" % type(execution_time))

    def writeHeapUsage(self, element: ET.Element, usage):
        self.writeIdentifiable(element, usage, write_variation_point=False)
        self.writeHardwareConfiguration(element, usage.getHardwareConfiguration())
        self.setChildElementOptionalRefType(element, "HW-ELEMENT-REF", usage.getHwElementRef())
        self.writeSoftwareContext(element, usage.getSoftwareContext())
        self.writeVariationPoint(element, usage.getVariationPoint())

    def writeMeasuredHeapUsage(self, element: ET.Element, usage: MeasuredHeapUsage):
        child_element = ET.SubElement(element, "MEASURED-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "AVERAGE-MEMORY-CONSUMPTION", cast(Integer, usage.getAverageMemoryConsumption()))
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMaximumMemoryConsumption()))
        self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMinimumMemoryConsumption()))
        self.setChildElementOptionalLiteral(child_element, "TEST-PATTERN", usage.getTestPattern())

    def writeRoughEstimateHeapUsage(self, element: ET.Element, usage: RoughEstimateHeapUsage):
        child_element = ET.SubElement(element, "ROUGH-ESTIMATE-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeWorstCaseHeapUsage(self, element: ET.Element, usage: WorstCaseHeapUsage):
        child_element = ET.SubElement(element, "WORST-CASE-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeHeapUsages(self, element: ET.Element, usages: List):
        if len(usages) > 0:
            child_element = ET.SubElement(element, "HEAP-USAGES")
            for usage in usages:
                if isinstance(usage, MeasuredHeapUsage):
                    self.writeMeasuredHeapUsage(child_element, usage)
                elif isinstance(usage, RoughEstimateHeapUsage):
                    self.writeRoughEstimateHeapUsage(child_element, usage)
                elif isinstance(usage, WorstCaseHeapUsage):
                    self.writeWorstCaseHeapUsage(child_element, usage)
                else:
                    self.notImplemented("Unsupported Heap Usage: <%s>" % type(usage))

    def writeSectionNamePrefixes(self, element: ET.Element, prefixes: List[SectionNamePrefix]):
        if len(prefixes) > 0:
            child_element = ET.SubElement(element, "SECTION-NAME-PREFIXS")
            for prefix in prefixes:
                prefix_element = ET.SubElement(child_element, "SECTION-NAME-PREFIX")
                self.writeImplementationProps(prefix_element, prefix)
                self.setChildElementOptionalRefType(prefix_element, "IMPLEMENTED-IN-REF", prefix.getImplementedInRef())
                self.writeVariationPoint(prefix_element, prefix.getVariationPoint())

    def writeStackUsage(self, element: ET.Element, usage: StackUsage):
        self.logger.debug("Write StackUsage %s" % usage.getShortName())
        self.writeIdentifiable(element, usage, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "EXECUTABLE-ENTITY-REF", usage.getExecutableEntityRef())
        self.writeHardwareConfiguration(element, usage.getHardwareConfiguration())
        self.setChildElementOptionalRefType(element, "HW-ELEMENT-REF", usage.getHwElementRef())
        self.writeSoftwareContext(element, usage.getSoftwareContext())
        self.writeVariationPoint(element, usage.getVariationPoint())

    def writeRoughEstimateStackUsage(self, element: ET.Element, usage: RoughEstimateStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "ROUGH-ESTIMATE-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeMeasuredStackUsage(self, element: ET.Element, usage: MeasuredStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "MEASURED-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "AVERAGE-MEMORY-CONSUMPTION", cast(Integer, usage.getAverageMemoryConsumption()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMaximumMemoryConsumption()))
            self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMinimumMemoryConsumption()))
            self.setChildElementOptionalLiteral(child_element, "TEST-PATTERN", usage.getTestPattern())

    def writeWorstCaseStackUsage(self, element: ET.Element, usage: WorstCaseStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "WORST-CASE-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeStackUsages(self, element: ET.Element, usages: List[StackUsage]):
        if len(usages) > 0:
            child_element = ET.SubElement(element, "STACK-USAGES")
            for usage in usages:
                if isinstance(usage, RoughEstimateStackUsage):
                    self.writeRoughEstimateStackUsage(child_element, usage)
                elif isinstance(usage, MeasuredStackUsage):
                    self.writeMeasuredStackUsage(child_element, usage)
                elif isinstance(usage, WorstCaseStackUsage):
                    self.writeWorstCaseStackUsage(child_element, usage)
                else:
                    self.notImplemented("Unsupported Stack Usages: <%s>" % type(usage))

    def setResourceConsumption(self, element: ET.Element, consumption: Optional[ResourceConsumption]):
        if consumption is not None:
            child_element = ET.SubElement(element, "RESOURCE-CONSUMPTION")
            self.writeIdentifiable(child_element, consumption)
            self.writeAccessCountSets(child_element, consumption.getAccessCountSets())
            self.writeExecutionTimes(child_element, consumption.getExecutionTimes())
            self.writeHeapUsages(child_element, consumption.getHeapUsages())
            self.writeMemorySections(child_element, consumption)
            self.writeSectionNamePrefixes(child_element, consumption.getSectionNamePrefixes())
            self.writeStackUsages(child_element, consumption.getStackUsages())

    def writeImplementation(self, element: ET.Element, impl: Implementation):
        self.writeIdentifiable(element, impl)
        self.writeImplementationBuildActionManifests(element, impl)
        self.writeCodeDescriptors(element, impl)
        self.writeCompilers(element, impl)
        self.writeDependencyOnArtifacts(element, impl, "GENERATED-ARTIFACTS", impl.getGeneratedArtifacts())
        self.writeImplementationHwElementRefs(element, impl)
        self.writeLinkers(element, impl)
        self.setChildElementOptionalLiteral(element, "PROGRAMMING-LANGUAGE", impl.getProgrammingLanguage())
        self.writeDependencyOnArtifacts(element, impl, "REQUIRED-ARTIFACTS", impl.getRequiredArtifacts())
        self.writeDependencyOnArtifacts(element, impl, "REQUIRED-GENERATOR-TOOLS", impl.getRequiredGeneratorTools())
        self.setResourceConsumption(element, impl.getResourceConsumption())
        self.setChildElementOptionalLiteral(element, "SW-VERSION", impl.getSwVersion())
        self.setChildElementOptionalRefType(element, "SWC-BSW-MAPPING-REF", impl.getSwcBswMappingRef())
        self.setChildElementOptionalLiteral(element, "USED-CODE-GENERATOR", impl.getUsedCodeGenerator())
        self.setChildElementOptionalPositiveInteger(element, "VENDOR-ID", impl.getVendorId())
        mcSupport_value = impl.getMcSupport()
        if mcSupport_value is not None:
            self.writeMcSupportData(element, mcSupport_value)

    def writeMcSupportData(self, element: ET.Element, support: Optional[McSupportData]):
        if support is not None:
            child_element = ET.SubElement(element, "MC-SUPPORT")
            emulation_supports = support.getEmulationSupports()
            if len(emulation_supports) > 0:
                supports_element = ET.SubElement(child_element, "EMULATION-SUPPORTS")
                for emulation_support in emulation_supports:
                    self.writeMcSwEmulationMethodSupport(ET.SubElement(supports_element, "MC-SW-EMULATION-METHOD-SUPPORT"), emulation_support)
            mc_parameter_instances = support.getMcParameterInstances()
            if len(mc_parameter_instances) > 0:
                instances_element = ET.SubElement(child_element, "MC-PARAMETER-INSTANCES")
                for instance in mc_parameter_instances:
                    self.writeMcDataInstance(ET.SubElement(instances_element, "MC-DATA-INSTANCE"), instance)
            mc_variable_instances = support.getMcVariableInstances()
            if len(mc_variable_instances) > 0:
                instances_element = ET.SubElement(child_element, "MC-VARIABLE-INSTANCES")
                for instance in mc_variable_instances:
                    self.writeMcDataInstance(ET.SubElement(instances_element, "MC-DATA-INSTANCE"), instance)
            measurable_system_constant_values_refs = support.getMeasurableSystemConstantValuesRefs()
            if len(measurable_system_constant_values_refs) > 0:
                refs_element = ET.SubElement(child_element, "MEASURABLE-SYSTEM-CONSTANT-VALUES-REFS")
                for ref in measurable_system_constant_values_refs:
                    self.setChildElementOptionalRefType(refs_element, "MEASURABLE-SYSTEM-CONSTANT-VALUES-REF", ref)
            rpt_support_data = support.getRptSupportData()
            if rpt_support_data is not None:
                self.writeRptSupportData(child_element, rpt_support_data)

    def writeMcSwEmulationMethodSupport(self, element: ET.Element, support: McSwEmulationMethodSupport):
        self.setChildElementOptionalLiteral(element, "SHORT-LABEL", support.getShortLabel())
        self.setChildElementOptionalLiteral(element, "CATEGORY", support.getCategory())
        self.setChildElementOptionalRefType(element, "BASE-REFERENCE-REF", support.getBaseReferenceRef())
        element_groups = support.getElementGroups()
        if len(element_groups) > 0:
            groups_element = ET.SubElement(element, "ELEMENT-GROUPS")
            for group in element_groups:
                self.writeMcParameterElementGroup(ET.SubElement(groups_element, "MC-PARAMETER-ELEMENT-GROUP"), group)
        self.setChildElementOptionalRefType(element, "REFERENCE-TABLE-REF", support.getReferenceTableRef())
        self.writeVariationPointCapable(element, support)

    def writeMcParameterElementGroup(self, element: ET.Element, group: McParameterElementGroup):
        self.setChildElementOptionalLiteral(element, "SHORT-LABEL", group.getShortLabel())
        self.setChildElementOptionalRefType(element, "RAM-LOCATION-REF", group.getRamLocationRef())
        self.setChildElementOptionalRefType(element, "ROM-LOCATION-REF", group.getRomLocationRef())

    def writeMcDataInstance(self, element: ET.Element, instance: McDataInstance):
        self.writeIdentifiable(element, instance)
        self.setChildElementOptionalPositiveInteger(element, "ARRAY-SIZE", cast(Integer, instance.getArraySize()))
        self.setChildElementOptionalMcdIdentifier(element, "DISPLAY-IDENTIFIER", instance.getDisplayIdentifier())
        self.setChildElementOptionalRefType(element, "FLAT-MAP-ENTRY-REF", instance.getFlatMapEntryRef())
        instance_in_memory = instance.getInstanceInMemory()
        if instance_in_memory is not None:
            instance_in_memory_element = ET.SubElement(element, "INSTANCE-IN-MEMORY")
            self.setChildElementOptionalRefType(instance_in_memory_element, "CONTEXT-REF", instance_in_memory.getContextRef())
            self.setChildElementOptionalRefType(instance_in_memory_element, "TARGET-REF", instance_in_memory.getTargetRef())
        mcDataAccessDetails_value = instance.getMcDataAccessDetails()
        if mcDataAccessDetails_value is not None:
            self.writeMcDataAccessDetails(ET.SubElement(element, "MC-DATA-ACCESS-DETAILS"), mcDataAccessDetails_value)
        mc_data_assignments = instance.getMcDataAssignments()
        if len(mc_data_assignments) > 0:
            assignments_element = ET.SubElement(element, "MC-DATA-ASSIGNMENTS")
            for assignment in mc_data_assignments:
                self.writeRoleBasedMcDataAssignment(ET.SubElement(assignments_element, "ROLE-BASED-MC-DATA-ASSIGNMENT"), assignment)
        if instance.getResultingProperties() is not None:
            ET.SubElement(element, "RESULTING-PROPERTIES")
        resultingRptSwPrototypingAccess_value = instance.getResultingRptSwPrototypingAccess()
        if resultingRptSwPrototypingAccess_value is not None:
            self.writeRptSwPrototypingAccess(ET.SubElement(element, "RESULTING-RPT-SW-PROTOTYPING-ACCESS"), resultingRptSwPrototypingAccess_value)
        self.setChildElementOptionalLiteral(element, "ROLE", instance.getRole())
        rptImplPolicy_value = instance.getRptImplPolicy()
        if rptImplPolicy_value is not None:
            self.writeRptImplPolicy(ET.SubElement(element, "RPT-IMPL-POLICY"), rptImplPolicy_value)
        sub_elements = instance.getSubElements()
        if len(sub_elements) > 0:
            sub_elements_element = ET.SubElement(element, "SUB-ELEMENTS")
            for sub_element in sub_elements:
                self.writeMcDataInstance(ET.SubElement(sub_elements_element, "MC-DATA-INSTANCE"), sub_element)
        self.setChildElementOptionalSymbolString(element, "SYMBOL", instance.getSymbol())

    def writeRoleBasedMcDataAssignment(self, element: ET.Element, assignment: RoleBasedMcDataAssignment):
        execution_context_refs = assignment.getExecutionContextRefs()
        if len(execution_context_refs) > 0:
            refs_element = ET.SubElement(element, "EXECUTION-CONTEXT-REFS")
            for ref in execution_context_refs:
                self.setChildElementOptionalRefType(refs_element, "EXECUTION-CONTEXT-REF", ref)
        mc_data_instance_refs = assignment.getMcDataInstanceRefs()
        if len(mc_data_instance_refs) > 0:
            refs_element = ET.SubElement(element, "MC-DATA-INSTANCE-REFS")
            for ref in mc_data_instance_refs:
                self.setChildElementOptionalRefType(refs_element, "MC-DATA-INSTANCE-REF", ref)
        self.setChildElementOptionalIdentifier(element, "ROLE", assignment.getRole())
        self.writeVariationPointCapable(element, assignment)

    def writeCompilers(self, element: ET.Element, impl: Implementation):
        compilers = impl.getCompilers()
        if len(compilers) > 0:
            child_element = ET.SubElement(element, "COMPILERS")
            for compiler in compilers:
                if isinstance(compiler, Compiler):
                    self.writeCompiler(child_element, compiler)
                else:
                    self.notImplemented("Unsupported Compiler <%s>" % type(compiler))

    def writeCompiler(self, element: ET.Element, compiler: Compiler):
        child_element = ET.SubElement(element, "COMPILER")
        self.writeIdentifiable(child_element, compiler)
        self.setChildElementOptionalLiteral(child_element, "NAME", compiler.getName())
        self.setChildElementOptionalLiteral(child_element, "OPTIONS", compiler.getOptions())
        self.setChildElementOptionalLiteral(child_element, "VENDOR", compiler.getVendor())
        self.setChildElementOptionalLiteral(child_element, "VERSION", compiler.getVersion())

    def writeLinkers(self, element: ET.Element, impl: Implementation):
        linkers = impl.getLinkers()
        if len(linkers) > 0:
            child_element = ET.SubElement(element, "LINKERS")
            for linker in linkers:
                if isinstance(linker, Linker):
                    self.writeLinker(child_element, linker)
                else:
                    self.notImplemented("Unsupported Linker <%s>" % type(linker))

    def writeLinker(self, element: ET.Element, linker: Linker):
        child_element = ET.SubElement(element, "LINKER")
        self.writeIdentifiable(child_element, linker)
        self.setChildElementOptionalLiteral(child_element, "NAME", linker.getName())
        self.setChildElementOptionalLiteral(child_element, "OPTIONS", linker.getOptions())
        self.setChildElementOptionalLiteral(child_element, "VENDOR", linker.getVendor())
        self.setChildElementOptionalLiteral(child_element, "VERSION", linker.getVersion())

    def writeDependencyOnArtifacts(self, element: ET.Element, impl: Implementation, key: str, dependencies: List[DependencyOnArtifact]):
        if len(dependencies) > 0:
            child_element = ET.SubElement(element, key)
            for dependency in dependencies:
                if isinstance(dependency, DependencyOnArtifact):
                    self.writeDependencyOnArtifact(child_element, dependency)
                else:
                    self.notImplemented("Unsupported DependencyOnArtifact <%s>" % type(dependency))

    def writeDependencyOnArtifact(self, element: ET.Element, dependency: DependencyOnArtifact):
        child_element = ET.SubElement(element, "DEPENDENCY-ON-ARTIFACT")
        self.writeIdentifiable(child_element, dependency)
        descriptor = dependency.getArtifactDescriptor()
        if descriptor is not None:
            descriptor_element = ET.SubElement(child_element, "ARTIFACT-DESCRIPTOR")
            self.writeEngineeringObject(descriptor_element, descriptor)
        usages = dependency.getUsages()
        if len(usages) > 0:
            usages_element = ET.SubElement(child_element, "USAGES")
            for usage in usages:
                self.setChildElementOptionalLiteral(usages_element, "USAGE", usage)

    def writeImplementationHwElementRefs(self, element: ET.Element, impl: Implementation):
        refs = impl.getHwElementRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "HW-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "HW-ELEMENT-REF", ref)

    def writePerInstanceMemorySize(self, element: ET.Element, value: PerInstanceMemorySize):
        child_element = ET.SubElement(element, "PER-INSTANCE-MEMORY-SIZE")
        self.writeARObject(child_element, value)
        self.setChildElementOptionalPositiveInteger(child_element, "ALIGNMENT", cast(Integer, value.getAlignment()))
        self.setChildElementOptionalRefType(child_element, "PER-INSTANCE-MEMORY-REF", value.getPerInstanceMemoryRef())
        self.setChildElementOptionalPositiveInteger(child_element, "SIZE", cast(Integer, value.getSize()))
        self.writeVariationPoint(child_element, value.getVariationPoint())

    def writeSwcImplementation(self, element: ET.Element, impl: SwcImplementation):
        self.logger.debug("writeSwcImplementation %s" % impl.getShortName())
        child_element = ET.SubElement(element, "SWC-IMPLEMENTATION")
        self.writeImplementation(child_element, impl)
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", impl.getBehaviorRef())
        memory_sizes = impl.getPerInstanceMemorySizes()
        if len(memory_sizes) > 0:
            memory_sizes_element = ET.SubElement(child_element, "PER-INSTANCE-MEMORY-SIZES")
            for memory_size in memory_sizes:
                self.writePerInstanceMemorySize(memory_sizes_element, memory_size)
        self.setChildElementOptionalString(child_element, "REQUIRED-RTE-VENDOR", impl.getRequiredRTEVendor())

    def writeEndToEndDescriptionDataIds(self, element: ET.Element, parent: EndToEndDescription):
        data_ids = parent.getDataIds()
        if len(data_ids) > 0:
            child_element = ET.SubElement(element, "DATA-IDS")
            for data_id in data_ids:
                self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID", cast(Integer, data_id))

    def setEndToEndDescription(self, element: ET.Element, key: str, desc: EndToEndDescription):
        if desc is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, desc)
            self.setChildElementOptionalNameToken(child_element, "CATEGORY", desc.getCategory())
            self.writeEndToEndDescriptionDataIds(child_element, desc)
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID-MODE", cast(Integer, desc.getDataIdMode()))
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, desc.getDataLength()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-DELTA-COUNTER-INIT", cast(Integer, desc.getMaxDeltaCounterInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "CRC-OFFSET", cast(Integer, desc.getCrcOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "COUNTER-OFFSET", cast(Integer, desc.getCounterOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NO-NEW-OR-REPEATED-DATA", cast(Integer, desc.getMaxNoNewOrRepeatedData()))
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-COUNTER-INIT", cast(Integer, desc.getSyncCounterInit()))
            self.setChildElementOptionalPositiveInteger(child_element, "DATA-ID-NIBBLE-OFFSET", cast(Integer, desc.getDataIdNibbleOffset()))

    def setVariableDataPrototypeInSystemInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[VariableDataPrototypeInSystemInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, instance_ref)
            self.setChildElementOptionalRefType(child_element, "BASE-REF", instance_ref.getBaseRef())
            for ref in instance_ref.getContextComponentRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPONENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-COMPOSITION-REF", instance_ref.getContextCompositionRef())
            self.setChildElementOptionalRefType(child_element, "CONTEXT-PORT-REF", instance_ref.getContextPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", instance_ref.getTargetDataPrototypeRef())

    def writeEndToEndProtectionVariablePrototype(self, element: ET.Element, prototype: EndToEndProtectionVariablePrototype):
        if prototype is not None:
            child_element = ET.SubElement(element, "END-TO-END-PROTECTION-VARIABLE-PROTOTYPE")
            self.writeARObject(child_element, prototype)
            irefs = prototype.getReceiverIrefs()
            if len(irefs) > 0:
                receivers_element = ET.SubElement(child_element, "RECEIVER-IREFS")
                for iref in irefs:
                    self.setVariableDataPrototypeInSystemInstanceRef(receivers_element, "RECEIVER-IREF", iref)
            self.setVariableDataPrototypeInSystemInstanceRef(child_element, "SENDER-IREF", prototype.getSenderIref())
            self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", prototype.getShortLabel())
            self.writeVariationPoint(child_element, prototype.getVariationPoint())

    def writeEndToEndProtectionEndToEndProtectionVariablePrototypes(self, element: ET.Element, protection: EndToEndProtection):
        prototypes = protection.getEndToEndProtectionVariablePrototypes()
        if len(prototypes) > 0:
            child_element = ET.SubElement(element, "END-TO-END-PROTECTION-VARIABLE-PROTOTYPES")
            for prototype in prototypes:
                if isinstance(prototype, EndToEndProtectionVariablePrototype):
                    self.writeEndToEndProtectionVariablePrototype(child_element, prototype)
                else:
                    self.notImplemented("Unsupported End To End Protection Variable Prototype <%s>" % type(prototype))

    def writeEndToEndProtectionISignalIPdu(self, element: ET.Element, ipdu: EndToEndProtectionISignalIPdu):
        if ipdu is not None:
            child_element = ET.SubElement(element, "END-TO-END-PROTECTION-I-SIGNAL-I-PDU")
            self.writeARObject(child_element, ipdu)
            self.setChildElementOptionalIntegerValue(child_element, "DATA-OFFSET", ipdu.getDataOffset())
            self.setChildElementOptionalRefType(child_element, "I-SIGNAL-GROUP-REF", ipdu.getISignalGroupRef())
            self.setChildElementOptionalRefType(child_element, "I-SIGNAL-I-PDU-REF", ipdu.getISignalIPduRef())
            self.writeVariationPointCapable(child_element, ipdu)

    def writeEndToEndProtectionEndToEndProtectionISignalIPdus(self, element: ET.Element, protection: EndToEndProtection):
        ipdus = protection.getEndToEndProtectionISignalIPdus()
        if len(ipdus) > 0:
            child_element = ET.SubElement(element, "END-TO-END-PROTECTION-I-SIGNAL-I-PDUS")
            for ipdu in ipdus:
                if isinstance(ipdu, EndToEndProtectionISignalIPdu):
                    self.writeEndToEndProtectionISignalIPdu(child_element, ipdu)
                else:
                    self.notImplemented("Unsupported EndToEndProtectionISignalIPdu <%s>" % type(ipdu))

    def writeEndToEndProtection(self, element: ET.Element, protection: EndToEndProtection):
        if protection is not None:
            child_element = ET.SubElement(element, "END-TO-END-PROTECTION")
            self.writeIdentifiable(child_element, protection, write_variation_point=False)
            self.setEndToEndDescription(child_element, "END-TO-END-PROFILE", cast(EndToEndDescription, protection.getEndToEndProfile()))
            self.writeEndToEndProtectionEndToEndProtectionISignalIPdus(child_element, protection)
            self.writeEndToEndProtectionEndToEndProtectionVariablePrototypes(child_element, protection)
            self.writeVariationPointCapable(child_element, protection)

    def writeEndToEndProtections(self, element: ET.Element, protection_set: EndToEndProtectionSet):
        protections = protection_set.getEndToEndProtections()
        if len(protections) > 0:
            child_element = ET.SubElement(element, "END-TO-END-PROTECTIONS")
            for protection in protections:
                if isinstance(protection, EndToEndProtection):
                    self.writeEndToEndProtection(child_element, protection)

    def writeEndToEndProtectionSet(self, element: ET.Element, protection_set: EndToEndProtectionSet):
        self.logger.debug("writeEndToEndProtectionSet %s" % protection_set.getShortName())
        child_element = ET.SubElement(element, "END-TO-END-PROTECTION-SET")
        self.writeIdentifiable(child_element, protection_set)
        self.writeEndToEndProtections(child_element, protection_set)

    def writeAutosarDataPrototype(self, element: ET.Element, prototype: AutosarDataPrototype):
        self.writeDataPrototype(element, prototype)
        self.setChildElementOptionalRefType(element, "TYPE-TREF", prototype.getTypeTRef())

    def writeVariableDataPrototype(self, element: ET.Element, prototype: VariableDataPrototype):
        self.logger.debug("writeVariableDataPrototype %s" % prototype.getShortName())
        child_element = ET.SubElement(element, "VARIABLE-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildValueSpecification(child_element, "INIT-VALUE", prototype.getInitValue())

    def writeSenderReceiverInterfaceDataElements(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        data_elements = sr_interface.getDataElements()
        if len(data_elements) > 0:
            data_elements_tag = ET.SubElement(element, "DATA-ELEMENTS")
            for data_element in data_elements:
                if isinstance(data_element, VariableDataPrototype):
                    self.writeVariableDataPrototype(data_elements_tag, data_element)
                else:
                    self.notImplemented("Unsupported Data Element <%s>" % type(data_element))

    def writeSenderReceiverInterfaceInvalidationPolicies(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        policies = sr_interface.getInvalidationPolicies()
        if len(policies) > 0:
            policies_tag = ET.SubElement(element, "INVALIDATION-POLICYS")
            for policy in policies:
                child_element = ET.SubElement(policies_tag, "INVALIDATION-POLICY")
                self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", policy.getDataElementRef())
                self.setChildElementOptionalLiteral(child_element, "HANDLE-INVALID", policy.getHandleInvalid())

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        self.logger.debug("writeSenderReceiverInterface %s" % sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        self.writePortInterface(child_element, sr_interface)
        self.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        self.writeSenderReceiverInterfaceInvalidationPolicies(child_element, sr_interface)
        self.writeSenderReceiverInterfaceMetaDataItemSets(child_element, sr_interface)

    def writeBswModuleDescriptionImplementedEntryRefs(self, element: ET.Element, desc: BswModuleDescription):
        refs = desc.getImplementedEntryRefs()
        if len(refs) > 0:
            entries_tag = ET.SubElement(element, "PROVIDED-ENTRYS")
            for ref in refs:
                entry_tag = ET.SubElement(entries_tag, "BSW-MODULE-ENTRY-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(entry_tag, "BSW-MODULE-ENTRY-REF", ref)

    def writeModeDeclarationGroupPrototype(self, element: ET.Element, prototype: ModeDeclarationGroupPrototype):
        child_element = ET.SubElement(element, "MODE-DECLARATION-GROUP-PROTOTYPE")
        self.writeIdentifiable(child_element, prototype)
        self.setChildElementOptionalEnumValue(child_element, "SW-CALIBRATION-ACCESS", prototype.getSwCalibrationAccess())
        self.setChildElementOptionalRefType(child_element, "TYPE-TREF", prototype.getTypeTRef())

    def writeBswModuleDescriptionProvidedModeGroups(self, element: ET.Element, parent: BswModuleDescription):
        mode_groups = parent.getProvidedModeGroups()
        if len(mode_groups) > 0:
            child_element = ET.SubElement(element, "PROVIDED-MODE-GROUPS")
            for mode_group in mode_groups:
                if isinstance(mode_group, ModeDeclarationGroupPrototype):
                    self.writeModeDeclarationGroupPrototype(child_element, mode_group)
                else:
                    self.notImplemented("Unsupported ProvidedModeGroup <%s>" % type(mode_group))

    def writeBswModuleDescriptionRequiredModeGroups(self, element: ET.Element, desc: BswModuleDescription):
        mode_groups = desc.getRequiredModeGroups()
        if len(mode_groups) > 0:
            child_element = ET.SubElement(element, "REQUIRED-MODE-GROUPS")
            for mode_group in mode_groups:
                if isinstance(mode_group, ModeDeclarationGroupPrototype):
                    self.writeModeDeclarationGroupPrototype(child_element, mode_group)
                else:
                    self.notImplemented("Unsupported ProvidedModeGroup <%s>" % type(mode_group))

    def writeCanEnterRefs(self, element: ET.Element, entity: ExecutableEntity):
        refs = entity.getCanEnterRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "CAN-ENTER-EXCLUSIVE-AREA-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "CAN-ENTER-EXCLUSIVE-AREA-REF", ref)

    def writeRunsInsideRefs(self, element: ET.Element, entity: ExecutableEntity):
        refs = entity.getRunsInsideRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "RUNS-INSIDE-EXCLUSIVE-AREA-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "RUNS-INSIDE-EXCLUSIVE-AREA-REF", ref)

    def writeExecutableEntity(self, element: ET.Element, entity: ExecutableEntity):
        self.writeIdentifiable(element, entity)
        self.writeActivationReasons(element, entity)
        self.writeCanEnterRefs(element, entity)
        self.writeExclusiveAreaNestingOrderRefs(element, entity)
        self.setChildElementOptionalTimeValue(element, "MINIMUM-START-INTERVAL", entity.getMinimumStartInterval())
        self.setChildElementOptionalLiteral(element, "REENTRANCY-LEVEL", entity.getReentrancyLevel())
        self.writeRunsInsideRefs(element, entity)
        self.setChildElementOptionalRefType(element, "SW-ADDR-METHOD-REF", entity.getSwAddrMethodRef())

    def writeBswModuleEntityManagedModeGroups(self, element: ET.Element, entity: BswModuleEntity):
        mode_group_refs = entity.getManagedModeGroupRefs()
        if len(mode_group_refs) > 0:
            mode_groups_tag = ET.SubElement(element, "MANAGED-MODE-GROUPS")
            for mode_group_ref in mode_group_refs:
                child_element = ET.SubElement(mode_groups_tag, "MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "MODE-DECLARATION-GROUP-PROTOTYPE-REF", mode_group_ref)

    def writeBswModuleEntityAccessedModeGroups(self, element: ET.Element, entity: BswModuleEntity):
        mode_group_refs = entity.getAccessedModeGroupRefs()
        if len(mode_group_refs) > 0:
            mode_groups_tag = ET.SubElement(element, "ACCESSED-MODE-GROUPS")
            for mode_group_ref in mode_group_refs:
                child_element = ET.SubElement(mode_groups_tag, "MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "MODE-DECLARATION-GROUP-PROTOTYPE-REF", mode_group_ref)

    def writeBswModuleEntityDataSendPoints(self, element: ET.Element, entity: BswModuleEntity):
        points = entity.getDataSendPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "DATA-SEND-POINTS")
            for point in points:
                if isinstance(point, BswVariableAccess):
                    self.writeBswVariableAccess(child_element, point)
                else:
                    self.notImplemented("Unsupported Data Send Point <%s>" % type(point))

    def writeBswModuleEntityIssuedTriggerRefs(self, element: ET.Element, entity: BswModuleEntity):
        refs = entity.getIssuedTriggerRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ISSUED-TRIGGERS")
            for ref in refs:
                cond_tag = ET.SubElement(child_element, "TRIGGER-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "TRIGGER-REF", ref)

    def writeBswModuleEntityActivationPointRefs(self, element: ET.Element, entity: BswModuleEntity):
        refs = entity.getActivationPointRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ACTIVATION-POINTS")
            for ref in refs:
                cond_tag = ET.SubElement(child_element, "BSW-INTERNAL-TRIGGERING-POINT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(cond_tag, "BSW-INTERNAL-TRIGGERING-POINT-REF", ref)

    def writeBswModuleEntity(self, element: ET.Element, entity: BswModuleEntity):
        self.writeExecutableEntity(element, entity)
        self.writeBswModuleEntityAccessedModeGroups(element, entity)
        self.writeBswModuleEntityActivationPointRefs(element, entity)
        self.writeBswModuleEntityCallPoints(element, entity)
        self.writeBswModuleEntityDataReceivePoints(element, entity)
        self.writeBswModuleEntityDataSendPoints(element, entity)
        self.setChildElementOptionalRefType(element, "IMPLEMENTED-ENTRY-REF", entity.implementedEntryRef)
        self.writeBswModuleEntityIssuedTriggerRefs(element, entity)
        self.writeBswModuleEntityManagedModeGroups(element, entity)
        self.setChildElementOptionalRefType(element, "SCHEDULER-NAME-PREFIX-REF", entity.getSchedulerNamePrefixRef())

    def writeBswCalledEntity(self, element: ET.Element, entity: BswCalledEntity):
        self.logger.debug("Write BswCalledEntity <%s>" % entity.getShortName())
        child_element = ET.SubElement(element, "BSW-CALLED-ENTITY")
        self.writeBswModuleEntity(child_element, entity)

    def writeBswSchedulableEntity(self, element: ET.Element, entity: BswSchedulableEntity):
        self.logger.debug("Write BswSchedulableEntity <%s>" % entity.getShortName())
        child_element = ET.SubElement(element, "BSW-SCHEDULABLE-ENTITY")
        self.writeBswModuleEntity(child_element, entity)

    def writeBswInterruptEntity(self, element: ET.Element, entity: BswInterruptEntity):
        self.logger.debug("Write BswInterruptEntity <%s>" % entity.getShortName())
        child_element = ET.SubElement(element, "BSW-INTERRUPT-ENTITY")
        self.writeBswModuleEntity(child_element, entity)
        category = entity.getInterruptCategory()
        if category is not None:
            category_element = ET.SubElement(child_element, "INTERRUPT-CATEGORY")
            category_element.text = category.getValue()
        self.setChildElementOptionalString(child_element, "INTERRUPT-SOURCE", entity.getInterruptSource())

    def writeBswInternalBehaviorEntities(self, element: ET.Element, parent: BswInternalBehavior):
        entities = parent.getBswModuleEntities()
        if len(entities) > 0:
            child_element = ET.SubElement(element, "ENTITYS")
            for entity in entities:
                if isinstance(entity, BswCalledEntity):
                    self.writeBswCalledEntity(child_element, entity)
                elif isinstance(entity, BswSchedulableEntity):
                    self.writeBswSchedulableEntity(child_element, entity)
                elif isinstance(entity, BswInterruptEntity):
                    self.writeBswInterruptEntity(child_element, entity)
                else:
                    self.notImplemented("Unsupported BswModuleEntity <%s>" % type(entity))

    def writeBswEvent(self, element: ET.Element, event: BswEvent):
        self.writeAbstractEvent(element, event)
        context_limitations = event.getContextLimitationRefs()
        if len(context_limitations) > 0:
            child_element = ET.SubElement(element, "CONTEXT-LIMITATION-REFS")
            for ref in context_limitations:
                self.setChildElementOptionalRefType(child_element, "CONTEXT-LIMITATION-REF", ref)
        disabled_modes = event.getDisabledInModeIRefs()
        if len(disabled_modes) > 0:
            child_element = ET.SubElement(element, "DISABLED-IN-MODE-IREFS")
            for iref in disabled_modes:
                self.setModeInBswModuleDescriptionInstanceRef(child_element, "DISABLED-IN-MODE-IREF", iref)
        self.setChildElementOptionalRefType(element, "STARTS-ON-EVENT-REF", event.getStartsOnEventRef())

    def writeBswScheduleEvent(self, element: ET.Element, event: BswScheduleEvent):
        self.writeBswEvent(element, event)

    def writeBswTimingEvent(self, element: ET.Element, event: BswTimingEvent):
        self.logger.debug("Write BswTimingEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-TIMING-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())

    def writeBswBackgroundEvent(self, element: ET.Element, event: BswBackgroundEvent):
        self.logger.debug("Write BswTimingEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-BACKGROUND-EVENT")
        self.writeBswScheduleEvent(child_element, event)

    def writeBswInternalTriggerOccurredEvent(self, element: ET.Element, event: BswInternalTriggerOccurredEvent):
        self.logger.debug("Write BswInternalTriggerOccurredEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-INTERNAL-TRIGGER-OCCURRED-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeBswExternalTriggerOccurredEvent(self, element: ET.Element, event: BswExternalTriggerOccurredEvent):
        self.logger.debug("Write BswExternalTriggerOccurredEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "TRIGGER-REF", event.getTriggerRef())

    def writeBswModeSwitchEvent(self, element: ET.Element, event: BswModeSwitchEvent):
        self.logger.debug("Write BswModeSwitchEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-MODE-SWITCH-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalLiteral(child_element, "ACTIVATION", event.getActivation())
        irefs = event.getModeIRefs()
        if len(irefs) > 0:
            mode_irefs_tag = ET.SubElement(child_element, "MODE-IREFS")
            for iref in irefs:
                self.setModeInBswModuleDescriptionInstanceRef(mode_irefs_tag, "MODE-IREF", iref)

    def writeBswModeSwitchedAckEvent(self, element: ET.Element, event: BswModeSwitchedAckEvent):
        self.logger.debug("Write BswModeSwitchedAckEvent <%s>" % event.getShortName())
        child_element = ET.SubElement(element, "BSW-MODE-SWITCHED-ACK-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", event.getModeGroupRef())

    def writeBswInternalBehaviorEvents(self, element: ET.Element, parent: BswInternalBehavior):
        events = parent.getBswEvents()
        if len(events) > 0:
            child_element = ET.SubElement(element, "EVENTS")
            for event in events:
                if isinstance(event, BswTimingEvent):
                    self.writeBswTimingEvent(child_element, event)
                elif isinstance(event, BswBackgroundEvent):
                    self.writeBswBackgroundEvent(child_element, event)
                elif isinstance(event, BswOsTaskExecutionEvent):
                    self.writeBswOsTaskExecutionEvent(child_element, event)
                elif isinstance(event, BswInterruptEvent):
                    self.writeBswInterruptEvent(child_element, event)
                elif isinstance(event, BswInternalTriggerOccurredEvent):
                    self.writeBswInternalTriggerOccurredEvent(child_element, event)
                elif isinstance(event, BswExternalTriggerOccurredEvent):
                    self.writeBswExternalTriggerOccurredEvent(child_element, event)
                elif isinstance(event, BswDataReceivedEvent):
                    self.writeBswDataReceivedEvent(child_element, event)
                elif isinstance(event, BswOperationInvokedEvent):
                    self.writeBswOperationInvokedEvent(child_element, event)
                elif isinstance(event, BswModeSwitchEvent):
                    self.writeBswModeSwitchEvent(child_element, event)
                elif isinstance(event, BswModeManagerErrorEvent):
                    self.writeBswModeManagerErrorEvent(child_element, event)
                elif isinstance(event, BswModeSwitchedAckEvent):
                    self.writeBswModeSwitchedAckEvent(child_element, event)
                elif isinstance(event, BswAsynchronousServerCallReturnsEvent):
                    self.writeBswAsynchronousServerCallReturnsEvent(child_element, event)
                else:
                    self.notImplemented("Unsupported BswModuleEntity <%s>" % type(event))

    def setBswModeSenderPolicy(self, element: ET.Element, policy: BswModeSenderPolicy):
        child_element = ET.SubElement(element, "BSW-MODE-SENDER-POLICY")
        self.writeARObject(child_element, policy)
        self.setBswModeSwitchAckRequest(child_element, "ACK-REQUEST", policy.getAckRequest())
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", policy.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "PROVIDED-MODE-GROUP-REF", policy.getProvidedModeGroupRef())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, policy.getQueueLength()))
        self.writeVariationPointCapable(child_element, policy)

    def setBswModeSwitchAckRequest(self, element: ET.Element, key: str, request: Optional[BswModeSwitchAckRequest]):
        if request is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", request.getTimeout())

    def writeBswInternalBehaviorModeSenderPolicy(self, element: ET.Element, parent: BswInternalBehavior):
        policies = parent.getModeSenderPolicies()
        if len(policies) > 0:
            child_element = ET.SubElement(element, "MODE-SENDER-POLICYS")
            for policy in policies:
                if isinstance(policy, BswModeSenderPolicy):
                    self.setBswModeSenderPolicy(child_element, policy)
                else:
                    self.notImplemented("Unsupported ModeSenderPolicy type <%s>." % type(policy))

    def writeBswInternalBehaviorIncludedModeDeclarationGroupSets(self, element: ET.Element, behavior: BswInternalBehavior):
        group_sets = behavior.getIncludedModeDeclarationGroupSets()
        if len(group_sets) > 0:
            child_element = ET.SubElement(element, "INCLUDED-MODE-DECLARATION-GROUP-SETS")
            for group_set in group_sets:
                self.writeIncludedModeDeclarationGroupSet(child_element, group_set)

    def writeBswInternalTriggeringPoint(self, element: ET.Element, point: BswInternalTriggeringPoint):
        child_element = ET.SubElement(element, "BSW-INTERNAL-TRIGGERING-POINT")
        self.writeIdentifiable(child_element, point, write_variation_point=False)
        policy = point.getSwImplPolicy()
        if policy is not None:
            policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
            policy_element.text = policy.getValue()
        if isinstance(point, VariationPointCapable):
            self.writeVariationPoint(child_element, point.getVariationPoint())

    def writeBswInternalBehaviorInternalTriggeringPoints(self, element: ET.Element, behavior: BswInternalBehavior):
        points = behavior.getInternalTriggeringPoints()
        if len(points) > 0:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGERING-POINTS")
            for point in points:
                if isinstance(point, BswInternalTriggeringPoint):
                    self.writeBswInternalTriggeringPoint(child_element, point)
                else:
                    self.notImplemented("Unsupported Internal Triggering Points <%s>" % type(point))

    def writeBswInternalBehaviorArTypedPerInstanceMemories(self, element: ET.Element, behavior: BswInternalBehavior):
        memories = behavior.getArTypedPerInstanceMemories()
        if len(memories) > 0:
            memories_tag = ET.SubElement(element, "AR-TYPED-PER-INSTANCE-MEMORYS")
            for memory in memories:
                if isinstance(memory, VariableDataPrototype):
                    self.writeVariableDataPrototype(memories_tag, memory)
                else:
                    self.notImplemented("Unsupported ArTypedPerInstanceMemory <%s>" % type(memory))

    def writeBswInternalBehaviorIncludedDataTypeSets(self, element: ET.Element, behavior: BswInternalBehavior):
        data_type_sets = behavior.getIncludedDataTypeSets()
        if len(data_type_sets) > 0:
            sets_tag = ET.SubElement(element, "INCLUDED-DATA-TYPE-SETS")
            for data_type_set in data_type_sets:
                if isinstance(data_type_set, IncludedDataTypeSet):
                    child_element = ET.SubElement(sets_tag, "INCLUDED-DATA-TYPE-SET")
                    self.writeARObject(child_element, data_type_set)
                    type_refs = data_type_set.getDataTypeRefs()
                    if len(type_refs) > 0:
                        data_type_refs_tag = ET.SubElement(child_element, "DATA-TYPE-REFS")
                        for type_ref in type_refs:
                            self.setChildElementOptionalRefType(data_type_refs_tag, "DATA-TYPE-REF", type_ref)
                    self.setChildElementOptionalLiteral(child_element, "LITERAL-PREFIX", data_type_set.getLiteralPrefix())
                else:
                    self.notImplemented("Unsupported IncludedDataTypeSet <%s>" % type(data_type_set))

    def setBswModeReceiverPolicy(self, element: ET.Element, policy: BswModeReceiverPolicy):
        child_element = ET.SubElement(element, "BSW-MODE-RECEIVER-POLICY")
        self.writeARObject(child_element, policy)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", policy.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "REQUIRED-MODE-GROUP-REF", policy.getRequiredModeGroupRef())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-ASYNCHRONOUS-MODE-SWITCH", policy.getSupportsAsynchronousModeSwitch())
        self.writeVariationPointCapable(child_element, policy)

    def writeBswInternalBehaviorModeReceiverPolicies(self, element: ET.Element, behavior: BswInternalBehavior):
        policies = behavior.getModeReceiverPolicies()
        if len(policies) > 0:
            policies_tag = ET.SubElement(element, "MODE-RECEIVER-POLICYS")
            for policy in policies:
                if isinstance(policy, BswModeReceiverPolicy):
                    self.setBswModeReceiverPolicy(policies_tag, policy)
                else:
                    self.notImplemented("Unsupported ModeReceiverPolicy <%s>" % type(policy))

    def writeBswInternalBehaviorPerInstanceParameters(self, element: ET.Element, behavior: BswInternalBehavior):
        parameters = behavior.getPerInstanceParameters()
        if len(parameters) > 0:
            parameters_tag = ET.SubElement(element, "PER-INSTANCE-PARAMETERS")
            for parameter in parameters:
                if isinstance(parameter, ParameterDataPrototype):
                    self.writeParameterDataPrototype(parameters_tag, parameter)
                else:
                    self.notImplemented("Unsupported PerInstanceParameter <%s>" % type(parameter))

    def setBswTriggerDirectImplementation(self, element: ET.Element, implementation: BswTriggerDirectImplementation):
        child_element = ET.SubElement(element, "BSW-TRIGGER-DIRECT-IMPLEMENTATION")
        self.writeARObject(child_element, implementation)
        self.setChildElementOptionalIdentifier(child_element, "CAT-2-ISR", implementation.getCat2Isr())
        self.setChildElementOptionalRefType(child_element, "MASTERED-TRIGGER-REF", implementation.getMasteredTriggerRef())
        self.setChildElementOptionalIdentifier(child_element, "TASK", implementation.getTask())
        self.writeVariationPointCapable(child_element, implementation)

    def writeBswInternalBehaviorTriggerDirectImplementations(self, element: ET.Element, behavior: BswInternalBehavior):
        implementations = behavior.getTriggerDirectImplementations()
        if len(implementations) > 0:
            implementations_tag = ET.SubElement(element, "TRIGGER-DIRECT-IMPLEMENTATIONS")
            for implementation in implementations:
                if isinstance(implementation, BswTriggerDirectImplementation):
                    self.setBswTriggerDirectImplementation(implementations_tag, implementation)
                else:
                    self.notImplemented("Unsupported TriggerDirectImplementation <%s>" % type(implementation))

    def writeBswInternalBehaviorVariationPointProxies(self, element: ET.Element, behavior: BswInternalBehavior):
        proxies = behavior.getVariationPointProxies()
        if len(proxies) > 0:
            proxies_tag = ET.SubElement(element, "VARIATION-POINT-PROXYS")
            for proxy in proxies:
                if isinstance(proxy, VariationPointProxy):
                    self.writeVariationPointProxy(proxies_tag, proxy)
                else:
                    self.notImplemented("Unsupported VariationPointProxy <%s>" % type(proxy))

    def writeBswInternalBehavior(self, element: ET.Element, behavior: BswInternalBehavior):
        child_element = ET.SubElement(element, "BSW-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)
        self.writeBswInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeBswInternalBehaviorBswPerInstanceMemoryPolicies(child_element, behavior)
        self.writeBswInternalBehaviorClientPolicies(child_element, behavior)
        self.writeBswInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeBswInternalBehaviorIncludedDataTypeSets(child_element, behavior)
        self.writeBswInternalBehaviorIncludedModeDeclarationGroupSets(child_element, behavior)
        self.writeBswInternalBehaviorInternalTriggeringPointPolicies(child_element, behavior)
        self.writeBswInternalBehaviorParameterPolicies(child_element, behavior)
        self.writeBswInternalBehaviorReleasedTriggerPolicies(child_element, behavior)
        self.writeBswInternalBehaviorDataSendPolicies(child_element, behavior)
        self.writeBswInternalBehaviorVariationPointProxies(child_element, behavior)
        self.writeBswInternalBehaviorInternalTriggeringPoints(child_element, behavior)
        self.writeBswInternalBehaviorEntities(child_element, behavior)
        self.writeBswInternalBehaviorEvents(child_element, behavior)
        self.writeBswInternalBehaviorTriggerDirectImplementations(child_element, behavior)
        self.writeBswInternalBehaviorModeSenderPolicy(child_element, behavior)
        self.writeBswInternalBehaviorModeReceiverPolicies(child_element, behavior)
        self.writeBswInternalBehaviorServiceDependencies(child_element, behavior)
        self.writeBswInternalBehaviorPerInstanceParameters(child_element, behavior)
        self.writeBswInternalBehaviorSchedulerNamePrefixes(child_element, behavior)
        self.writeBswInternalBehaviorReceptionPolicies(child_element, behavior)
        self.writeBswInternalBehaviorDistinguishedPartitions(child_element, behavior)

    def writeBswInternalBehaviorSchedulerNamePrefixes(self, element: ET.Element, behavior: BswInternalBehavior):
        prefixes = behavior.getSchedulerNamePrefixes()
        if len(prefixes) > 0:
            prefixes_tag = ET.SubElement(element, "SCHEDULER-NAME-PREFIXS")
            for prefix in prefixes:
                if isinstance(prefix, BswSchedulerNamePrefix):
                    child = ET.SubElement(prefixes_tag, "BSW-SCHEDULER-NAME-PREFIX")
                    self.writeBswSchedulerNamePrefix(child, prefix)
                else:
                    self.notImplemented("Unsupported Scheduler Name Prefix <%s>" % type(prefix))

    def writeBswSchedulerNamePrefix(self, element: ET.Element, prefix: BswSchedulerNamePrefix):
        self.writeImplementationProps(element, prefix)
        self.writeVariationPointCapable(element, prefix)

    def writeBswModuleDescriptionInternalBehaviors(self, element: ET.Element, desc: BswModuleDescription):
        behaviors = desc.getInternalBehaviors()
        if len(behaviors) > 0:
            child_element = ET.SubElement(element, "INTERNAL-BEHAVIORS")
            for behavior in behaviors:
                if isinstance(behavior, BswInternalBehavior):
                    self.writeBswInternalBehavior(child_element, behavior)
                else:
                    self.notImplemented("Unsupported Internal Behavior <%s>" % type(behavior))

    def writeTrigger(self, element: ET.Element, trigger: Trigger):
        child_element = ET.SubElement(element, "TRIGGER")
        self.writeIdentifiable(child_element, trigger)
        policy = trigger.getSwImplPolicy()
        if policy is not None:
            policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
            policy_element.text = policy.getValue()
        self.setMultidimensionalTime(child_element, "TRIGGER-PERIOD", trigger.getTriggerPeriod())

    def writeBswModuleDescriptionReleasedTriggers(self, element: ET.Element, desc: BswModuleDescription):
        triggers = desc.getReleasedTriggers()
        if len(triggers) > 0:
            child_element = ET.SubElement(element, "RELEASED-TRIGGERS")
            for trigger in triggers:
                if isinstance(trigger, Trigger):
                    self.writeTrigger(child_element, trigger)
                else:
                    self.notImplemented("Unsupported Released Trigger <%s>" % type(trigger))

    def writeBswModuleDescriptionRequiredTriggers(self, element: ET.Element, desc: BswModuleDescription):
        triggers = desc.getRequiredTriggers()
        if len(triggers) > 0:
            child_element = ET.SubElement(element, "REQUIRED-TRIGGERS")
            for trigger in triggers:
                if isinstance(trigger, Trigger):
                    self.writeTrigger(child_element, trigger)
                else:
                    self.notImplemented("Unsupported Required Trigger <%s>" % type(trigger))

    def writeBswModuleDescription(self, element: ET.Element, desc: BswModuleDescription):
        self.logger.debug("writeBswModuleDescription %s" % desc.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-DESCRIPTION")
        self.writeIdentifiable(child_element, desc)
        self.writeBswModuleDescriptionExpectedEntryRefs(child_element, desc)
        self.setChildElementOptionalNumericalValue(child_element, "MODULE-ID", desc.getModuleId())
        self.writeBswModuleDescriptionBswModuleDocumentation(child_element, desc)
        self.writeBswModuleDescriptionImplementedEntryRefs(child_element, desc)
        self.writeBswModuleDescriptionBswModuleDependencies(child_element, desc)
        self.writeBswModuleDescriptionProvidedModeGroups(child_element, desc)
        self.writeBswModuleDescriptionRequiredModeGroups(child_element, desc)
        self.writeBswModuleDescriptionReleasedTriggers(child_element, desc)
        self.writeBswModuleDescriptionRequiredTriggers(child_element, desc)
        self.writeBswModuleDescriptionProvidedClientServerEntries(child_element, desc)
        self.writeBswModuleDescriptionRequiredClientServerEntries(child_element, desc)
        self.writeBswModuleDescriptionProvidedDatas(child_element, desc)
        self.writeBswModuleDescriptionRequiredDatas(child_element, desc)
        self.writeBswModuleDescriptionInternalBehaviors(child_element, desc)

    def writeBswModuleDescriptionBswModuleDependencies(self, element: ET.Element, desc: BswModuleDescription):
        dependencies = desc.getBswModuleDependencies()
        if len(dependencies) > 0:
            container = ET.SubElement(element, "BSW-MODULE-DEPENDENCYS")
            for dependency in dependencies:
                if isinstance(dependency, BswModuleDependency):
                    child_element = ET.SubElement(container, "BSW-MODULE-DEPENDENCY")
                    self.writeIdentifiable(child_element, dependency)
                    self.setChildElementOptionalPositiveInteger(child_element, "TARGET-MODULE-ID", dependency.getTargetModuleId())
                    targetModuleRef_value = dependency.getTargetModuleRef()
                    if targetModuleRef_value is not None:
                        refs_tag = ET.SubElement(child_element, "TARGET-MODULE-REFS")
                        ref_conditional = ET.SubElement(refs_tag, "BSW-MODULE-DESCRIPTION-REF-CONDITIONAL")
                        self.setChildElementOptionalRefType(ref_conditional, "BSW-MODULE-DESCRIPTION-REF", targetModuleRef_value)
                else:
                    self.notImplemented("Unsupported BswModuleDependency <%s>" % type(dependency))

    def writeBswModuleDescriptionBswModuleDocumentation(self, element: ET.Element, desc: BswModuleDescription):
        documentation = desc.getBswModuleDocumentation()
        if documentation is None:
            return
        container = ET.SubElement(element, "BSW-MODULE-DOCUMENTATIONS")
        child_element = ET.SubElement(container, "SW-COMPONENT-DOCUMENTATION")
        self.writeARObject(child_element, documentation)
        self.writeSwComponentDocumentationElement(child_element, documentation)
        self.writeVariationPointCapable(child_element, documentation)

    def setSwServiceArg(self, element: ET.Element, key: str, arg: Optional[SwServiceArg]):
        if arg is not None:
            self.logger.debug("Set SwServiceArg <%s>" % arg.getShortName())
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, arg, write_variation_point=False)
            self.setChildElementOptionalLiteral(child_element, "DIRECTION", arg.getDirection())
            self.setValueList(child_element, "SW-ARRAYSIZE", arg.getSwArraysize())
            self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", arg.getSwDataDefProps())
            self.writeVariationPointCapable(child_element, arg)

    def writeBswModuleEntryArguments(self, element: ET.Element, entry: BswModuleEntry):
        arguments = entry.getArguments()
        if len(arguments) > 0:
            child_element = ET.SubElement(element, "ARGUMENTS")
            for argument in arguments:
                self.setSwServiceArg(child_element, "SW-SERVICE-ARG", argument)

    def writeBswModuleEntryReturnType(self, element: ET.Element, entry: BswModuleEntry):
        returnType_value = entry.getReturnType()
        if returnType_value is not None:
            self.setSwServiceArg(element, "RETURN-TYPE", returnType_value)

    def writeBswModuleEntry(self, element: ET.Element, entry: BswModuleEntry):
        self.logger.debug("writeBswModuleDescription %s" % entry.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-ENTRY")
        self.writeIdentifiable(child_element, entry)
        self.setChildElementOptionalLiteral(child_element, "FUNCTION-PROTOTYPE-EMITTER", entry.getFunctionPrototypeEmitter())
        self.setChildElementOptionalNumericalValue(child_element, "SERVICE-ID", entry.getServiceId())
        self.setChildElementOptionalLiteral(child_element, "ROLE", entry.getRole())
        self.setChildElementOptionalBooleanValue(child_element, "IS-REENTRANT", entry.getIsReentrant())
        self.setChildElementOptionalBooleanValue(child_element, "IS-SYNCHRONOUS", entry.getIsSynchronous())
        self.setChildElementOptionalLiteral(child_element, "CALL-TYPE", entry.getCallType())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-CONTEXT", entry.getExecutionContext())
        self.setChildElementOptionalLiteral(child_element, "SW-SERVICE-IMPL-POLICY", entry.getSwServiceImplPolicy())
        self.setChildElementOptionalLiteral(child_element, "BSW-ENTRY-KIND", entry.getBswEntryKind())
        self.writeBswModuleEntryReturnType(child_element, entry)
        self.writeBswModuleEntryArguments(child_element, entry)

    def setSwcBswRunnableMapping(self, element: ET.Element, mapping: SwcBswRunnableMapping):
        child_element = ET.SubElement(element, "SWC-BSW-RUNNABLE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "BSW-ENTITY-REF", mapping.getBswEntityRef())
        self.setChildElementOptionalRefType(child_element, "SWC-RUNNABLE-REF", mapping.getSwcRunnableRef())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())

    def writeSwcBswRunnableMappings(self, element: ET.Element, parent: SwcBswMapping):
        runnable_mappings = parent.getRunnableMappings()
        if len(runnable_mappings) > 0:
            child_element = ET.SubElement(element, "RUNNABLE-MAPPINGS")
            for mapping in runnable_mappings:
                if isinstance(mapping, SwcBswRunnableMapping):
                    self.setSwcBswRunnableMapping(child_element, mapping)
                else:
                    self.notImplemented("Unsupported Runnable Mapping <%s>" % type(mapping))

    def writeSwcBswSynchronizedModeGroupPrototype(self, element: ET.Element, mode_group: SwcBswSynchronizedModeGroupPrototype):
        child_element = ET.SubElement(element, "SWC-BSW-SYNCHRONIZED-MODE-GROUP-PROTOTYPE")
        self.setChildElementOptionalRefType(child_element, "BSW-MODE-GROUP-REF", mode_group.getBswModeGroupRef())
        self.setPModeGroupInAtomicSwcInstanceRef(child_element, "SWC-MODE-GROUP-IREF", mode_group.getSwcModeGroupIRef())
        self.writeVariationPoint(child_element, mode_group.getVariationPoint())

    def writeSwcBswSynchronizedModeGroups(self, element: ET.Element, parent: SwcBswMapping):
        mode_groups = parent.getSynchronizedModeGroups()
        if len(mode_groups) > 0:
            child_element = ET.SubElement(element, "SYNCHRONIZED-MODE-GROUPS")
            for mode_group in mode_groups:
                if isinstance(mode_group, SwcBswSynchronizedModeGroupPrototype):
                    self.writeSwcBswSynchronizedModeGroupPrototype(child_element, mode_group)
                else:
                    self.notImplemented("Unsupported Synchronized Mode Group <%s>" % type(mode_group))

    def writeSwcBswSynchronizedTrigger(self, element: ET.Element, trigger: SwcBswSynchronizedTrigger):
        child_element = ET.SubElement(element, "SWC-BSW-SYNCHRONIZED-TRIGGER")
        self.setChildElementOptionalRefType(child_element, "BSW-TRIGGER-REF", trigger.getBswTriggerRef())
        self.writePTriggerInAtomicSwcTypeInstanceRef(child_element, "SWC-TRIGGER-IREF", trigger.getSwcTriggerIRef())
        self.writeVariationPoint(child_element, trigger.getVariationPoint())

    def writeSwcBswSynchronizedTriggers(self, element: ET.Element, parent: SwcBswMapping):
        triggers = parent.getSynchronizedTriggers()
        if len(triggers) > 0:
            child_element = ET.SubElement(element, "SYNCHRONIZED-TRIGGERS")
            for trigger in triggers:
                if isinstance(trigger, SwcBswSynchronizedTrigger):
                    self.writeSwcBswSynchronizedTrigger(child_element, trigger)
                else:
                    self.notImplemented("Unsupported Synchronized Trigger <%s>" % type(trigger))

    def writeSwcBswMapping(self, element: ET.Element, mapping: SwcBswMapping):
        self.logger.debug("writeBswModuleDescription %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "SWC-BSW-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "BSW-BEHAVIOR-REF", mapping.getBswBehaviorRef())
        self.writeSwcBswRunnableMappings(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "SWC-BEHAVIOR-REF", mapping.getSwcBehaviorRef())
        self.writeSwcBswSynchronizedModeGroups(child_element, mapping)
        self.writeSwcBswSynchronizedTriggers(child_element, mapping)

    def writeEngineeringObject(self, element: ET.Element, engineering_obj: EngineeringObject):
        self.writeARObject(element, engineering_obj)
        self.setChildElementOptionalLiteral(element, "SHORT-LABEL", engineering_obj.getShortLabel())
        self.setChildElementOptionalLiteral(element, "CATEGORY", engineering_obj.getCategory())
        revision_labels = engineering_obj.getRevisionLabels()
        if len(revision_labels) > 0:
            revision_labels_element = ET.SubElement(element, "REVISION-LABELS")
            for revision_label in revision_labels:
                self.setChildElementOptionalRevisionLabelString(revision_labels_element, "REVISION-LABEL", revision_label)
        self.setChildElementOptionalLiteral(element, "DOMAIN", engineering_obj.getDomain())

    def writeAutosarEngineeringObject(self, element: ET.Element, obj: AutosarEngineeringObject):
        # self.logger.debug("write ArtifactDescriptor %s", obj.getShortLabel())
        child_element = ET.SubElement(element, "AUTOSAR-ENGINEERING-OBJECT")
        self.writeEngineeringObject(child_element, obj)

    def writeArtifactDescriptor(self, element: ET.Element, code_desc: Code):
        artifact_descs = code_desc.getArtifactDescriptors()
        if len(artifact_descs) > 0:
            child_element = ET.SubElement(element, "ARTIFACT-DESCRIPTORS")
            for artifact_desc in artifact_descs:
                if isinstance(artifact_desc, AutosarEngineeringObject):
                    self.writeAutosarEngineeringObject(child_element, artifact_desc)
                else:
                    self.notImplemented("Unsupported Artifact descriptor <%s>" % type(artifact_desc))

    def writeBswImplementationVendorSpecificModuleDefRefs(self, element: ET.Element, parent: BswImplementation):
        refs = parent.getVendorSpecificModuleDefRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "VENDOR-SPECIFIC-MODULE-DEF-REFS")
            if child_element is not None:
                for ref in refs:
                    self.setChildElementOptionalRefType(child_element, "VENDOR-SPECIFIC-MODULE-DEF-REF", ref)

    def writeBswImplementationPreconfiguredConfigurationRefs(self, element: ET.Element, parent: BswImplementation):
        refs = parent.getPreconfiguredConfigurationRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "PRECONFIGURED-CONFIGURATION-REFS")
            if child_element is not None:
                for ref in refs:
                    self.setChildElementOptionalRefType(child_element, "PRECONFIGURED-CONFIGURATION-REF", ref)

    def writeBswImplementationRecommendedConfigurationRefs(self, element: ET.Element, parent: BswImplementation):
        refs = parent.getRecommendedConfigurationRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "RECOMMENDED-CONFIGURATION-REFS")
            if child_element is not None:
                for ref in refs:
                    self.setChildElementOptionalRefType(child_element, "RECOMMENDED-CONFIGURATION-REF", ref)

    def writeBswDebugInfo(self, element: ET.Element, debug_info: BswDebugInfo):
        self.logger.debug("Write BswDebugInfo %s" % debug_info.getShortName())
        child_element = ET.SubElement(element, "BSW-DEBUG-INFO")
        self.writeIdentifiable(child_element, debug_info)
        local_debug_datas = debug_info.getLocalDebugDatas()
        if len(local_debug_datas) > 0:
            local_debug_datas_tag = ET.SubElement(child_element, "LOCAL-DEBUG-DATAS")
            for local_debug_data in local_debug_datas:
                self.writeImplementationDataTypeElement(local_debug_datas_tag, local_debug_data)
        parameter_refs = debug_info.getParameterAccessedForDebugRefs()
        if len(parameter_refs) > 0:
            parameter_refs_tag = ET.SubElement(child_element, "PARAMETER-ACCESSED-FOR-DEBUG-REFS")
            for parameter_ref in parameter_refs:
                self.setChildElementOptionalRefType(parameter_refs_tag, "PARAMETER-ACCESSED-FOR-DEBUG-REF", parameter_ref)
        variable_refs = debug_info.getVariableAccessedForDebugRefs()
        if len(variable_refs) > 0:
            variable_refs_tag = ET.SubElement(child_element, "VARIABLE-ACCESSED-FOR-DEBUG-REFS")
            for variable_ref in variable_refs:
                self.setChildElementOptionalRefType(variable_refs_tag, "VARIABLE-ACCESSED-FOR-DEBUG-REF", variable_ref)

    def writeBswImplementation(self, element: ET.Element, impl: BswImplementation):
        self.logger.debug("writeBswModuleDescription %s" % impl.getShortName())
        child_element = ET.SubElement(element, "BSW-IMPLEMENTATION")
        self.writeImplementation(child_element, impl)
        self.setChildElementOptionalLiteral(child_element, "AR-RELEASE-VERSION", impl.getArReleaseVersion())
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", impl.getBehaviorRef())
        debug_info_value = impl.getDebugInfo()
        if debug_info_value is not None:
            debug_infos_tag = ET.SubElement(child_element, "DEBUG-INFOS")
            self.writeBswDebugInfo(debug_infos_tag, debug_info_value)
        self.writeBswImplementationPreconfiguredConfigurationRefs(child_element, impl)
        self.writeBswImplementationRecommendedConfigurationRefs(child_element, impl)
        self.setChildElementOptionalLiteral(child_element, "VENDOR-API-INFIX", impl.getVendorApiInfix())
        self.writeBswImplementationVendorSpecificModuleDefRefs(child_element, impl)

    def writeAbstractImplementationDataTypeElement(self, element: ET.Element, impl_data_type_element: AbstractImplementationDataTypeElement):
        self.writeARElement(element, cast(ARElement, impl_data_type_element))

    def writeImplementationDataTypeElementSubElements(self, element: ET.Element, parent: ImplementationDataTypeElement):
        sub_elements = parent.getSubElements()
        if len(sub_elements) > 0:
            child_element = ET.SubElement(element, "SUB-ELEMENTS")
            for sub_element in sub_elements:
                if isinstance(sub_element, ImplementationDataTypeElement):
                    self.writeImplementationDataTypeElement(child_element, sub_element)
                else:
                    self.notImplemented("Unsupported ImplementationDataTypeElement SubElement <%s>" % type(sub_element))

    def writeImplementationDataTypeElement(self, element: ET.Element, impl_data_type_element: ImplementationDataTypeElement):
        self.logger.debug("writeImplementationDataTypeElement %s" % impl_data_type_element.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE-ELEMENT")
        self.writeAbstractImplementationDataTypeElement(child_element, impl_data_type_element)
        self.setChildElementOptionalLiteral(child_element, "ARRAY-IMPL-POLICY", impl_data_type_element.getArrayImplPolicy())
        self.setChildElementOptionalPositiveInteger(child_element, "ARRAY-SIZE", cast(Integer, impl_data_type_element.getArraySize()))
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-HANDLING", impl_data_type_element.getArraySizeHandling())
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", impl_data_type_element.getArraySizeSemantics())
        self.setChildElementOptionalBooleanValue(child_element, "IS-OPTIONAL", impl_data_type_element.getIsOptional())
        self.writeImplementationDataTypeElementSubElements(child_element, impl_data_type_element)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", impl_data_type_element.getSwDataDefProps())

    def writeImplementationDataTypeSubElements(self, element: ET.Element, parent: ImplementationDataType):
        sub_elements = parent.getSubElements()
        if len(sub_elements) > 0:
            child_element = ET.SubElement(element, "SUB-ELEMENTS")
            for sub_element in sub_elements:
                if isinstance(sub_element, ImplementationDataTypeElement):
                    self.writeImplementationDataTypeElement(child_element, sub_element)
                else:
                    self.notImplemented("Unsupported ImplementationDataType SubElement <%s>" % type(sub_element))

    def writeImplementationProps(self, element: ET.Element, props: ImplementationProps):
        self.writeReferrable(element, props)
        self.setChildElementOptionalLiteral(element, "SYMBOL", props.getSymbol())

    def writeSymbolProps(self, element: ET.Element, props: Optional[SymbolProps]):
        if props is not None:
            child_element = ET.SubElement(element, "SYMBOL-PROPS")
            self.writeImplementationProps(child_element, props)

    def writeImplementationDataTypeSymbolProps(self, element: ET.Element, data_type: ImplementationDataType):
        self.writeSymbolProps(element, data_type.getSymbolProps())

    def writeImplementationDataType(self, element: ET.Element, data_type: ImplementationDataType):
        self.logger.debug("writeImplementationDataType %s" % data_type.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE")
        self.writeAutosarDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        self.setChildElementOptionalBooleanValue(child_element, "IS-STRUCT-WITH-OPTIONAL-ELEMENT", data_type.getIsStructWithOptionalElement())
        self.writeImplementationDataTypeSubElements(child_element, data_type)
        self.writeImplementationDataTypeSymbolProps(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "TYPE-EMITTER", data_type.getTypeEmitter())

    def writeArgumentDataPrototype(self, element: ET.Element, prototype: ArgumentDataPrototype):
        child_element = ET.SubElement(element, "ARGUMENT-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildElementOptionalLiteral(child_element, "DIRECTION", prototype.getDirection())
        self.setChildElementOptionalLiteral(child_element, "SERVER-ARGUMENT-IMPL-POLICY", prototype.getServerArgumentImplPolicy())

    def writeClientServerOperationArguments(self, element: ET.Element, parent: ClientServerOperation):
        arguments = parent.getArguments()
        if len(arguments) > 0:
            child_element = ET.SubElement(element, "ARGUMENTS")
            for argument in arguments:
                if isinstance(argument, ArgumentDataPrototype):
                    self.writeArgumentDataPrototype(child_element, argument)
                else:
                    self.notImplemented("Unsupported Argument <%s>" % type(argument))

    def writeClientServerOperationPossibleErrorRefs(self, element: ET.Element, parent: ClientServerOperation):
        error_refs = parent.getPossibleErrorRefs()
        if len(error_refs) > 0:
            child_element = ET.SubElement(element, "POSSIBLE-ERROR-REFS")
            for error_ref in error_refs:
                self.setChildElementOptionalRefType(child_element, "POSSIBLE-ERROR-REF", error_ref)

    def writeClientServerOperation(self, element: ET.Element, operation: ClientServerOperation):
        self.logger.debug("writeClientServerOperation %s" % operation.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION")
        self.writeIdentifiable(child_element, operation)
        self.writeClientServerOperationArguments(child_element, operation)
        self.setChildElementOptionalBooleanValue(child_element, "DIAG-ARG-INTEGRITY", operation.getDiagArgIntegrity())
        self.writeClientServerOperationPossibleErrorRefs(child_element, operation)

    def writeClientServerInterfaceOperations(self, element: ET.Element, parent: ClientServerInterface):
        operations = parent.getOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(element, "OPERATIONS")
            for operation in operations:
                if isinstance(operation, ClientServerOperation):
                    self.writeClientServerOperation(operations_tag, operation)
                else:
                    self.notImplemented("Unsupported Operation <%s>" % type(operation))

    def writeApplicationError(self, element: ET.Element, error: ApplicationError):
        self.logger.debug("writeApplicationError %s" % error.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-ERROR")
        self.writeIdentifiable(child_element, error)
        self.setChildElementOptionalIntegerValue(child_element, "ERROR-CODE", error.getErrorCode())

    def writePossibleErrors(self, element: ET.Element, parent: ClientServerInterface):
        errors = parent.getPossibleErrors()
        if len(errors) > 0:
            errors_tag = ET.SubElement(element, "POSSIBLE-ERRORS")
            for error in errors:
                if isinstance(error, ApplicationError):
                    self.writeApplicationError(errors_tag, error)
                else:
                    self.notImplemented("Unsupported PossibleError %s" % type(error))

    def writePortInterface(self, element: ET.Element, port_interface: PortInterface):
        self.writeIdentifiable(element, port_interface)
        self.setChildElementOptionalBooleanValue(element, "IS-SERVICE", port_interface.getIsService())
        self.setChildElementOptionalLiteral(element, "SERVICE-KIND", port_interface.getServiceKind())

    def writeDataInterface(self, element: ET.Element, interface: DataInterface):
        self.writePortInterface(element, interface)

    def writeParameterInterface(self, element: ET.Element, interface: ParameterInterface):
        self.logger.debug("Write ParameterInterface %s" % interface.getShortName())
        child_element = ET.SubElement(element, "PARAMETER-INTERFACE")
        self.writeDataInterface(child_element, interface)
        self.writeSwcInternalBehaviorParameterDataPrototypes(child_element, "PARAMETERS", interface.getParameters())

    def writeNvDataInterfaceNvDatas(self, element: ET.Element, interface: NvDataInterface):
        nv_datas = interface.getNvDatas()
        if len(nv_datas) > 0:
            child_element = ET.SubElement(element, "NV-DATAS")
            for nv_data in nv_datas:
                if isinstance(nv_data, VariableDataPrototype):
                    self.writeVariableDataPrototype(child_element, nv_data)
                else:
                    self.notImplemented("Unsupported NvData <%s>" % type(nv_data))

    def writeNvDataInterface(self, element: ET.Element, interface: NvDataInterface):
        self.logger.debug("Write NvDataInterface %s" % interface.getShortName())
        child_element = ET.SubElement(element, "NV-DATA-INTERFACE")
        self.writeDataInterface(child_element, interface)
        self.writeNvDataInterfaceNvDatas(child_element, interface)

    def writeClientServerInterface(self, element: ET.Element, cs_interface: ClientServerInterface):
        self.logger.debug("writeClientServerInterface %s" % cs_interface.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-INTERFACE")
        self.writePortInterface(child_element, cs_interface)
        self.writeClientServerInterfaceOperations(child_element, cs_interface)
        self.writePossibleErrors(child_element, cs_interface)

    def writeApplicationSwComponentType(self, element: ET.Element, sw_component: ApplicationSwComponentType):
        self.logger.debug("writeApplicationSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)

    def writeEcuAbstractionSwComponentType(self, element: ET.Element, sw_component: EcuAbstractionSwComponentType):
        self.logger.debug("writeEcuAbstractionSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "ECU-ABSTRACTION-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeHardwareElementRefs(child_element, sw_component.getHardwareElementRefs())

    def setApplicationArrayElement(self, element: ET.Element, array_element: Optional[ApplicationArrayElement]):
        if array_element is not None:
            child_element = ET.SubElement(element, "ELEMENT")
            self.writeApplicationCompositeElementDataPrototype(child_element, array_element)
            self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-HANDLING", array_element.getArraySizeHandling())
            self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", array_element.getArraySizeSemantics())
            self.setChildElementOptionalRefType(child_element, "INDEX-DATA-TYPE-REF", array_element.getIndexDataTypeRef())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUMBER-OF-ELEMENTS", array_element.getMaxNumberOfElements())

    def writeApplicationArrayDataType(self, element: ET.Element, data_type: ApplicationArrayDataType):
        self.logger.debug("writeApplicationArrayDataType %s" % data_type.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-ARRAY-DATA-TYPE")
        self.setApplicationCompositeDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        self.setApplicationArrayElement(child_element, data_type.getApplicationArrayElement())

    def setSwRecordLayoutV(self, element: ET.Element, key: str, layout_v: SwRecordLayoutV):
        if layout_v is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, layout_v)
            self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", layout_v.getShortLabel())
            self.setChildElementOptionalAsamRecordLayoutSemantics(child_element, "CATEGORY", layout_v.getCategory())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", layout_v.getDesc())
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", layout_v.getBaseTypeRef())
            self.setChildElementOptionalAxisIndexType(child_element, "SW-RECORD-LAYOUT-V-AXIS", layout_v.getSwRecordLayoutVAxis())
            self.setChildElementOptionalNameToken(child_element, "SW-RECORD-LAYOUT-V-PROP", layout_v.getSwRecordLayoutVProp())
            self.setChildElementOptionalNameTokens(child_element, "SW-RECORD-LAYOUT-V-INDEX", layout_v.getSwRecordLayoutVIndex())
            self.setChildElementOptionalRefType(child_element, "SW-GENERIC-AXIS-PARAM-TYPE-REF", layout_v.getSwGenericAxisParamTypeRef())
            self.setChildElementOptionalIntegerValue(child_element, "SW-RECORD-LAYOUT-V-FIX-VALUE", layout_v.getSwRecordLayoutVFixValue())

    def writeSwRecordLayoutGroupSwRecordLayoutGroupContentType(self, element: ET.Element, group: SwRecordLayoutGroup):
        content = group.getSwRecordLayoutGroupContentType()
        self.setChildElementOptionalRefType(element, "SW-RECORD-LAYOUT-REF", content.getSwRecordLayoutRef())
        self.setSwRecordLayoutGroup(element, "SW-RECORD-LAYOUT-GROUP", content.getSwRecordLayoutGroup())
        self.setSwRecordLayoutV(element, "SW-RECORD-LAYOUT-V", content.getSwRecordLayoutV())

    def setSwRecordLayoutGroup(self, element: ET.Element, key: str, group: Optional[SwRecordLayoutGroup]):
        if group is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", group.getShortLabel())
            self.setChildElementOptionalLiteral(child_element, "CATEGORY", group.getCategory())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", group.getDesc())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-AXIS", group.getSwRecordLayoutGroupAxis())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-INDEX", group.getSwRecordLayoutGroupIndex())
            self.setChildElementOptionalRefType(child_element, "SW-GENERIC-AXIS-PARAM-TYPE-REF", group.getSwGenericAxisParamTypeRef())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-FROM", group.getSwRecordLayoutGroupFrom())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-TO", group.getSwRecordLayoutGroupTo())
            self.setChildElementOptionalIntegerValue(child_element, "SW-RECORD-LAYOUT-GROUP-STEP", group.getSwRecordLayoutGroupStep())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-COMPONENT", group.getSwRecordLayoutComponent())
            self.writeSwRecordLayoutGroupSwRecordLayoutGroupContentType(child_element, group)

    def writeSwRecordLayout(self, element: ET.Element, layout: SwRecordLayout):
        self.logger.debug("writeSwRecordLayout %s" % layout.getShortName())
        child_element = ET.SubElement(element, "SW-RECORD-LAYOUT")
        self.writeIdentifiable(child_element, layout)
        self.setSwRecordLayoutGroup(child_element, "SW-RECORD-LAYOUT-GROUP", layout.getSwRecordLayoutGroup())

    def writeSwAddrMethod(self, element: ET.Element, method: SwAddrMethod):
        self.logger.debug("writeSwAddrMethod %s" % method.getShortName())
        child_element = ET.SubElement(element, "SW-ADDR-METHOD")
        self.writeIdentifiable(child_element, method)
        self.setChildElementOptionalLiteral(child_element, "MEMORY-ALLOCATION-KEYWORD-POLICY", method.getMemoryAllocationKeywordPolicy())
        options = method.getOptions()
        if len(options) > 0:
            options_tag = ET.SubElement(child_element, "OPTIONS")
            for option in options:
                self.setChildElementOptionalLiteral(options_tag, "OPTION", option)
        self.setChildElementOptionalLiteral(child_element, "SECTION-INITIALIZATION-POLICY", method.getSectionInitializationPolicy())
        self.setChildElementOptionalLiteral(child_element, "SECTION-TYPE", method.getSectionType())

    def writeTriggerInterfaceTriggers(self, element: ET.Element, trigger_if: TriggerInterface):
        triggers = trigger_if.getTriggers()
        if len(triggers) > 0:
            triggers_tag = ET.SubElement(element, "TRIGGERS")
            for trigger in triggers:
                if isinstance(trigger, Trigger):
                    self.writeTrigger(triggers_tag, trigger)
                else:
                    self.notImplemented("Unsupported Trigger Interface Trigger <%s>" % type(trigger))

    def writeTriggerInterface(self, element: ET.Element, trigger_if: TriggerInterface):
        self.logger.debug("writeTriggerInterface %s" % trigger_if.getShortName())
        child_element = ET.SubElement(element, "TRIGGER-INTERFACE")
        self.writePortInterface(child_element, trigger_if)
        self.writeTriggerInterfaceTriggers(child_element, trigger_if)

    def writeServiceSwComponentType(self, element: ET.Element, sw_component: ServiceSwComponentType):
        self.logger.debug("writeServiceSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "SERVICE-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)

    def writeSensorActuatorSwComponentType(self, element: ET.Element, sw_component: SensorActuatorSwComponentType):
        self.logger.debug("writeSensorActuatorSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "SENSOR-ACTUATOR-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.setChildElementOptionalRefType(child_element, "SENSOR-ACTUATOR-REF", sw_component.getSensorActuatorRef())

    def writeServiceProxySwComponentType(self, element: ET.Element, sw_component: ServiceProxySwComponentType):
        self.logger.debug("writeServiceProxySwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "SERVICE-PROXY-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)

    def writeNvBlockSwComponentType(self, element: ET.Element, sw_component: NvBlockSwComponentType):
        self.logger.debug("writeNvBlockSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "NV-BLOCK-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        bulk_descriptors = sw_component.getBulkNvDataDescriptors()
        if len(bulk_descriptors) > 0:
            descriptors_tag = ET.SubElement(child_element, "BULK-NV-DATA-DESCRIPTORS")
            for descriptor in bulk_descriptors:
                self.writeBulkNvDataDescriptor(descriptors_tag, descriptor)
        nv_descriptors = sw_component.getNvBlockDescriptors()
        if len(nv_descriptors) > 0:
            descriptors_tag = ET.SubElement(child_element, "NV-BLOCK-DESCRIPTORS")
            for nv_descriptor in nv_descriptors:
                self.writeNvBlockDescriptor(descriptors_tag, nv_descriptor)

    def writeDataTypeMaps(self, element: ET.Element, parent: DataTypeMappingSet):
        maps = parent.getDataTypeMaps()
        if len(maps) > 0:
            maps_tag = ET.SubElement(element, "DATA-TYPE-MAPS")
            for map in maps:
                child_element = ET.SubElement(maps_tag, "DATA-TYPE-MAP")
                self.writeARObject(child_element, map)
                self.setChildElementOptionalRefType(child_element, "APPLICATION-DATA-TYPE-REF", map.getApplicationDataTypeRef())
                self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-DATA-TYPE-REF", map.getImplementationDataTypeRef())

    def writeModeRequestTypeMaps(self, element: ET.Element, parent: DataTypeMappingSet):
        maps = parent.getModeRequestTypeMaps()
        if len(maps) > 0:
            maps_tag = ET.SubElement(element, "MODE-REQUEST-TYPE-MAPS")
            for map in maps:
                child_element = ET.SubElement(maps_tag, "MODE-REQUEST-TYPE-MAP")
                self.writeARObject(child_element, map)
                self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-DATA-TYPE-REF", map.getImplementationDataTypeRef())
                self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", map.getModeGroupRef())

    def writeDataTypeMappingSet(self, element: ET.Element, mapping_set: DataTypeMappingSet):
        self.logger.debug("writeDataTypeMappingSet %s" % mapping_set.getShortName())
        child_element = ET.SubElement(element, "DATA-TYPE-MAPPING-SET")
        self.writeIdentifiable(child_element, mapping_set)
        self.writeDataTypeMaps(child_element, mapping_set)
        self.writeModeRequestTypeMaps(child_element, mapping_set)

    def setModeDeclaration(self, element: ET.Element, mode_declaration: ModeDeclaration):
        child_element = ET.SubElement(element, "MODE-DECLARATION")
        self.writeIdentifiable(child_element, mode_declaration, write_variation_point=False)
        self.setChildElementOptionalPositiveInteger(child_element, "VALUE", cast(Integer, mode_declaration.getValue()))
        self.writeVariationPointCapable(child_element, mode_declaration)

    def writeModeDeclarationGroupModeDeclaration(self, element: ET.Element, parent: ModeDeclarationGroup):
        mode_declarations = parent.getModeDeclarations()
        if len(mode_declarations) > 0:
            child_element = ET.SubElement(element, "MODE-DECLARATIONS")
            for mode_declaration in mode_declarations:
                self.setModeDeclaration(child_element, mode_declaration)

    def writeModeErrorBehavior(self, element: ET.Element, key: str, behavior: Optional[ModeErrorBehavior]):
        if behavior is None:
            return element
        child_element = ET.SubElement(element, key)
        self.writeARObject(child_element, behavior)
        self.setChildElementOptionalRefType(child_element, "DEFAULT-MODE-REF", behavior.getDefaultModeRef())
        self.setChildElementOptionalLiteral(child_element, "ERROR-REACTION-POLICY", behavior.getErrorReactionPolicy())
        return child_element

    def writeModeDeclarationGroup(self, element: ET.Element, group: ModeDeclarationGroup):
        self.logger.debug("writeModeDeclarationGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "MODE-DECLARATION-GROUP")
        self.writeIdentifiable(child_element, group)
        self.setChildElementOptionalRefType(child_element, "INITIAL-MODE-REF", group.initialModeRef)
        self.writeModeDeclarationGroupModeDeclaration(child_element, group)
        self.writeModeErrorBehavior(child_element, "MODE-MANAGER-ERROR-BEHAVIOR", group.getModeManagerErrorBehavior())
        self.writeModeDeclarationGroupModeTransition(child_element, group)
        self.writeModeErrorBehavior(child_element, "MODE-USER-ERROR-BEHAVIOR", group.getModeUserErrorBehavior())
        self.setChildElementOptionalPositiveInteger(child_element, "ON-TRANSITION-VALUE", cast(Integer, group.getOnTransitionValue()))

    def writeModeSwitchInterfaceModeGroup(self, element: ET.Element, parent: ModeSwitchInterface):
        mode_group = parent.getModeGroup()
        if mode_group is not None:
            child_element = ET.SubElement(element, "MODE-GROUP")
            self.writeIdentifiable(child_element, mode_group)
            self.setChildElementOptionalRefType(child_element, "TYPE-TREF", mode_group.getTypeTRef())
            self.setChildElementOptionalEnumValue(child_element, "SW-CALIBRATION-ACCESS", mode_group.getSwCalibrationAccess())

    def writeModeSwitchInterface(self, element: ET.Element, mode_interface: ModeSwitchInterface):
        self.logger.debug("writeModeSwitchInterface %s" % mode_interface.getShortName())
        child_element = ET.SubElement(element, "MODE-SWITCH-INTERFACE")
        self.writePortInterface(child_element, mode_interface)
        self.writeModeSwitchInterfaceModeGroup(child_element, mode_interface)

    def writeExecutionOrderConstraintOrderedElement(self, element: ET.Element, constraint: ExecutionOrderConstraint):
        order_elements = constraint.getOrderedElements()
        if len(order_elements) > 0:
            child_element = ET.SubElement(element, "ORDERED-ELEMENTS")
            for order_element in order_elements:
                if isinstance(order_element, EOCExecutableEntityRef):
                    self.writeEOCExecutableEntityRef(child_element, order_element)
                elif isinstance(order_element, EOCEventRef):
                    self.writeEOCEventRef(child_element, order_element)
                elif isinstance(order_element, EOCExecutableEntityRefGroup):
                    self.writeEOCExecutableEntityRefGroup(child_element, order_element)
                else:
                    self.notImplemented("Unsupported order element <%s>" % type(order_element))

    def writeExecutionOrderConstraint(self, element: ET.Element, constraint: ExecutionOrderConstraint):
        self.logger.debug("writeExecutionOrderConstraint %s" % constraint.getShortName())
        child_element = ET.SubElement(element, "EXECUTION-ORDER-CONSTRAINT")
        self.writeTimingConstraint(child_element, constraint)
        self.setChildElementOptionalRefType(child_element, "BASE-COMPOSITION-REF", constraint.getBaseCompositionRef())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-ORDER-CONSTRAINT-TYPE", constraint.getExecutionOrderConstraintType())
        self.setChildElementOptionalBooleanValue(child_element, "IGNORE-ORDER-ALLOWED", constraint.getIgnoreOrderAllowed())
        self.setChildElementOptionalBooleanValue(child_element, "IS-EVENT", constraint.getIsEvent())
        self.writeExecutionOrderConstraintOrderedElement(child_element, constraint)
        self.setChildElementOptionalBooleanValue(child_element, "PERMIT-MULTIPLE-REFERENCES-TO-EE", constraint.getPermitMultipleReferencesToEE())

    def writeTimingConstraintItem(self, parent_element: ET.Element, constraint):
        if isinstance(constraint, ExecutionOrderConstraint):
            self.writeExecutionOrderConstraint(parent_element, constraint)
            return
        tag_map = (
            (AgeConstraint, "AGE-CONSTRAINT", self.writeAgeConstraint),
            (ArbitraryEventTriggering, "ARBITRARY-EVENT-TRIGGERING", self.writeArbitraryEventTriggering),
            (BurstPatternEventTriggering, "BURST-PATTERN-EVENT-TRIGGERING", self.writeBurstPatternEventTriggering),
            (ConcretePatternEventTriggering, "CONCRETE-PATTERN-EVENT-TRIGGERING", self.writeConcretePatternEventTriggering),
            (ExecutionTimeConstraint, "EXECUTION-TIME-CONSTRAINT", self.writeExecutionTimeConstraint),
            (LatencyTimingConstraint, "LATENCY-TIMING-CONSTRAINT", self.writeLatencyTimingConstraint),
            (OffsetTimingConstraint, "OFFSET-TIMING-CONSTRAINT", self.writeOffsetTimingConstraint),
            (PeriodicEventTriggering, "PERIODIC-EVENT-TRIGGERING", self.writePeriodicEventTriggering),
            (SporadicEventTriggering, "SPORADIC-EVENT-TRIGGERING", self.writeSporadicEventTriggering),
            (SynchronizationPointConstraint, "SYNCHRONIZATION-POINT-CONSTRAINT", self.writeSynchronizationPointConstraint),
            (SynchronizationTimingConstraint, "SYNCHRONIZATION-TIMING-CONSTRAINT", self.writeSynchronizationTimingConstraint),
        )
        for cls, tag, writer_method in tag_map:
            if isinstance(constraint, cls):
                child_element = ET.SubElement(parent_element, tag)
                writer_method(child_element, cast(Any, constraint))
                return
        self.notImplemented("Unsupported timing requirement <%s>" % type(constraint).__name__)

    def writeTimingExtension(self, element: ET.Element, extension: TimingExtension):
        clocks = extension.getTimingClocks()
        if len(clocks) > 0:
            clocks_tag = ET.SubElement(element, "TIMING-CLOCKS")
            for clock in clocks:
                self.writeTimingClockItem(clocks_tag, clock)
        sync_accuracies = extension.getTimingClockSyncAccuracies()
        if len(sync_accuracies) > 0:
            sync_accuracies_tag = ET.SubElement(element, "TIMING-CLOCK-SYNC-ACCURACYS")
            for sync_accuracy in sync_accuracies:
                sync_accuracy_tag = ET.SubElement(sync_accuracies_tag, "TIMING-CLOCK-SYNC-ACCURACY")
                self.writeTimingClockSyncAccuracy(sync_accuracy_tag, sync_accuracy)
        conditions = extension.getTimingConditions()
        if len(conditions) > 0:
            conditions_tag = ET.SubElement(element, "TIMING-CONDITIONS")
            for condition in conditions:
                condition_tag = ET.SubElement(conditions_tag, "TIMING-CONDITION")
                self.writeTimingCondition(condition_tag, condition)
        descriptions = extension.getTimingDescriptions()
        if len(descriptions) > 0:
            descriptions_tag = ET.SubElement(element, "TIMING-DESCRIPTIONS")
            for description in descriptions:
                if isinstance(description, TDEventVfbReference):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-VFB-REFERENCE")
                    self.writeTDEventVfbReference(description_tag, description)
                elif isinstance(description, TDEventVariableDataPrototype):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-VARIABLE-DATA-PROTOTYPE")
                    self.writeTDEventVariableDataPrototype(description_tag, description)
                elif isinstance(description, TDEventOperation):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-OPERATION")
                    self.writeTDEventOperation(description_tag, description)
                elif isinstance(description, TDEventModeDeclaration):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-MODE-DECLARATION")
                    self.writeTDEventModeDeclaration(description_tag, description)
                elif isinstance(description, TDEventTrigger):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-TRIGGER")
                    self.writeTDEventTrigger(description_tag, description)
                elif isinstance(description, TDEventSwcInternalBehavior):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-SWC-INTERNAL-BEHAVIOR")
                    self.writeTDEventSwcInternalBehavior(description_tag, description)
                elif isinstance(description, TDEventSwcInternalBehaviorReference):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-SWC-INTERNAL-BEHAVIOR-REFERENCE")
                    self.writeTDEventSwcInternalBehaviorReference(description_tag, description)
                elif isinstance(description, TDEventBswInternalBehavior):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-BSW-INTERNAL-BEHAVIOR")
                    self.writeTDEventBswInternalBehavior(description_tag, description)
                elif isinstance(description, TDEventBswModule):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-BSW-MODULE")
                    self.writeTDEventBswModule(description_tag, description)
                elif isinstance(description, TDEventBswModeDeclaration):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-BSW-MODE-DECLARATION")
                    self.writeTDEventBswModeDeclaration(description_tag, description)
                elif isinstance(description, TDEventComplex):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-COMPLEX")
                    self.writeTDEventComplex(description_tag, description)
                elif isinstance(description, TDEventISignal):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-I-SIGNAL")
                    self.writeTDEventISignal(description_tag, description)
                elif isinstance(description, TDEventIPdu):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-I-PDU")
                    self.writeTDEventIPdu(description_tag, description)
                elif isinstance(description, TDEventFrame):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-FRAME")
                    self.writeTDEventFrame(description_tag, description)
                elif isinstance(description, TDEventFrameEthernet):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-FRAME-ETHERNET")
                    self.writeTDEventFrameEthernet(description_tag, description)
                elif isinstance(description, TDEventFrClusterCycleStart):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-FR-CLUSTER-CYCLE-START")
                    self.writeTDEventFrClusterCycleStart(description_tag, description)
                elif isinstance(description, TDEventTTCanCycleStart):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-TT-CAN-CYCLE-START")
                    self.writeTDEventTTCanCycleStart(description_tag, description)
                elif isinstance(description, TDEventSLLETPort):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-SLLET-PORT")
                    self.writeTDEventSLLETPort(description_tag, description)
                elif isinstance(description, TimingDescriptionEventChain):
                    description_tag = ET.SubElement(descriptions_tag, "TIMING-DESCRIPTION-EVENT-CHAIN")
                    self.writeTimingDescriptionEventChain(description_tag, description)
                elif isinstance(description, TDEventVfb):
                    description_tag = ET.SubElement(descriptions_tag, "TD-EVENT-VFB")
                    self.writeTDEventVfb(description_tag, description)
        guarantees = extension.getTimingGuarantees()
        if len(guarantees) > 0:
            guarantees_tag = ET.SubElement(element, "TIMING-GUARANTEES")
            for guarantee in guarantees:
                self.writeTimingConstraintItem(guarantees_tag, guarantee)
        requirements = extension.getTimingRequirements()
        if len(requirements) > 0:
            requirements_tag = ET.SubElement(element, "TIMING-REQUIREMENTS")
            for requirement in requirements:
                self.writeTimingConstraintItem(requirements_tag, requirement)
        resource = extension.getTimingResource()
        if resource is not None:
            resource_tag = ET.SubElement(element, "TIMING-RESOURCE")
            self.writeTimingExtensionResource(resource_tag, resource)

    def writeSwcTiming(self, element: ET.Element, timing: SwcTiming):
        self.logger.debug("writeSWcTiming %s" % timing.getShortName())
        child_element = ET.SubElement(element, "SWC-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", timing.getBehaviorRef())

    def writeVfbTiming(self, element: ET.Element, timing: VfbTiming):
        self.logger.debug("writeVfbTiming %s" % timing.getShortName())
        child_element = ET.SubElement(element, "VFB-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "COMPONENT-REF", timing.getComponentRef())

    def writeSystemTiming(self, element: ET.Element, timing: SystemTiming):
        self.logger.debug("writeSystemTiming %s" % timing.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "SYSTEM-REF", timing.getSystemRef())

    def writeBswModuleTiming(self, element: ET.Element, timing: BswModuleTiming):
        self.logger.debug("writeBswModuleTiming %s" % timing.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", timing.getBehaviorRef())

    def writeEcuTiming(self, element: ET.Element, timing: EcuTiming):
        self.logger.debug("writeEcuTiming %s" % timing.getShortName())
        child_element = ET.SubElement(element, "ECU-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "ECU-CONFIGURATION-REF", timing.getEcuConfigurationRef())

    def writePduToFrameMappings(self, element: ET.Element, parent: Frame):
        mappings = parent.getPduToFrameMappings()
        if len(mappings) > 0:
            mappings_tags = ET.SubElement(element, "PDU-TO-FRAME-MAPPINGS")
            for mapping in mappings:
                child_element = ET.SubElement(mappings_tags, "PDU-TO-FRAME-MAPPING")
                self.writeIdentifiable(child_element, mapping)
                self.setChildElementOptionalEnumValue(child_element, "PACKING-BYTE-ORDER", mapping.getPackingByteOrder())
                self.setChildElementOptionalRefType(child_element, "PDU-REF", mapping.getPduRef())
                self.setChildElementOptionalIntegerValue(child_element, "START-POSITION", mapping.getStartPosition())
                self.setChildElementOptionalIntegerValue(child_element, "UPDATE-INDICATION-BIT-POSITION", mapping.getUpdateIndicationBitPosition())

    def writeFrame(self, element: ET.Element, frame: Frame):
        self.writeIdentifiable(element, frame)
        self.setChildElementOptionalIntegerValue(element, "FRAME-LENGTH", frame.getFrameLength())
        self.writePduToFrameMappings(element, frame)

    def writeLinUnconditionalFrame(self, element: ET.Element, frame: LinUnconditionalFrame):
        self.logger.debug("LinUnconditionalFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "LIN-UNCONDITIONAL-FRAME")
        self.writeFrame(child_element, frame)

    def writeLinSporadicFrame(self, element: ET.Element, frame: LinSporadicFrame):
        self.logger.debug("Write LinSporadicFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "LIN-SPORADIC-FRAME")
        self.writeFrame(child_element, frame)
        refs = frame.getSubstitutedFrameRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "SUBSTITUTED-FRAME-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "SUBSTITUTED-FRAME-REF", ref)

    def writeLinEventTriggeredFrame(self, element: ET.Element, frame: LinEventTriggeredFrame):
        self.logger.debug("Write LinEventTriggeredFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "LIN-EVENT-TRIGGERED-FRAME")
        self.writeFrame(child_element, frame)
        self.setChildElementOptionalRefType(child_element, "COLLISION-RESOLVING-SCHEDULE-REF", frame.getCollisionResolvingScheduleRef())
        refs = frame.getLinUnconditionalFrameRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "LIN-UNCONDITIONAL-FRAME-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "LIN-UNCONDITIONAL-FRAME-REF", ref)

    def writeNmNode(self, element: ET.Element, nm_node: NmNode):
        self.writeIdentifiable(element, nm_node, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "CONTROLLER-REF", nm_node.getControllerRef())
        self.setChildElementOptionalPositiveInteger(element, "NM-COORD-CLUSTER", cast(Integer, nm_node.getNmCoordCluster()))
        self.setChildElementOptionalLiteral(element, "NM-COORDINATOR-ROLE", nm_node.getNmCoordinatorRole())
        self.setChildElementOptionalRefType(element, "NM-IF-ECU-REF", nm_node.getNmIfEcuRef())
        self.setChildElementOptionalIntegerValue(element, "NM-NODE-ID", nm_node.getNmNodeId())
        self.setChildElementOptionalBooleanValue(element, "NM-PASSIVE-MODE-ENABLED", nm_node.getNmPassiveModeEnabled())

        refs = nm_node.getRxNmPduRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "RX-NM-PDU-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "RX-NM-PDU-REF", ref)

        refs = nm_node.getTxNmPduRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "TX-NM-PDU-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "TX-NM-PDU-REF", ref)

    def writeCanNmRangeConfig(self, element: ET.Element, nm_range_config: CanNmRangeConfig):
        self.logger.debug("Write CanNmRangeConfig")
        child_element = ET.SubElement(element, "NM-RANGE-CONFIG")
        self.writeARObject(child_element, nm_range_config)
        self.setChildElementOptionalPositiveInteger(child_element, "LOWER-CAN-ID", nm_range_config.getLowerCanId())
        self.setChildElementOptionalPositiveInteger(child_element, "UPPER-CAN-ID", nm_range_config.getUpperCanId())

    def writeCanNmNode(self, element: ET.Element, nm_node: CanNmNode):
        self.logger.debug("write CanNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "CAN-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalBooleanValue(child_element, "ALL-NM-MESSAGES-KEEP-AWAKE", nm_node.getAllNmMessagesKeepAwake())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-FILTER-ENABLED", nm_node.getNmCarWakeUpFilterEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-RX-ENABLED", nm_node.getNmCarWakeUpRxEnabled())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-REDUCED-TIME", nm_node.getNmMsgReducedTime())
        nm_range_config = nm_node.getNmRangeConfig()
        if nm_range_config is not None:
            self.writeCanNmRangeConfig(child_element, nm_range_config)
        self.writeVariationPointCapable(child_element, nm_node)

    def writeUdpNmNode(self, element: ET.Element, nm_node: UdpNmNode):
        self.logger.debug("write UdpNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "UDP-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalBooleanValue(child_element, "ALL-NM-MESSAGES-KEEP-AWAKE", nm_node.getAllNmMessagesKeepAwake())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeFlexrayNmNode(self, element: ET.Element, nm_node: FlexrayNmNode):
        self.logger.debug("write FlexrayNmNode %s" % nm_node.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.writeVariationPointCapable(child_element, nm_node)

    def writeNmClusterNmNodes(self, element: ET.Element, parent: NmCluster):
        nodes = parent.getNmNodes()
        if len(nodes) > 0:
            child_element = ET.SubElement(element, "NM-NODES")
            for node in nodes:
                if isinstance(node, CanNmNode):
                    self.writeCanNmNode(child_element, node)
                elif isinstance(node, UdpNmNode):
                    self.writeUdpNmNode(child_element, node)
                elif isinstance(node, J1939NmNode):
                    self.writeJ1939NmNode(child_element, node)
                elif isinstance(node, FlexrayNmNode):
                    self.writeFlexrayNmNode(child_element, node)
                else:
                    self.notImplemented("Unsupported Nm Node <%s>" % type(node))

    def writeCanNmClusterCoupling(self, element: ET.Element, coupling: CanNmClusterCoupling):
        child_element = ET.SubElement(element, "CAN-NM-CLUSTER-COUPLING")
        self.writeARObject(child_element, coupling)
        refs = coupling.getCoupledClusterRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "COUPLED-CLUSTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "COUPLED-CLUSTER-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "NM-BUSLOAD-REDUCTION-ENABLED", coupling.getNmBusloadReductionEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-IMMEDIATE-RESTART-ENABLED", coupling.getNmImmediateRestartEnabled())
        self.writeVariationPointCapable(child_element, coupling)

    def writeUdpNmClusterCoupling(self, element: ET.Element, coupling: UdpNmClusterCoupling):
        child_element = ET.SubElement(element, "UDP-NM-CLUSTER-COUPLING")
        self.writeARObject(child_element, coupling)
        refs = coupling.getCoupledClusterRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "COUPLED-CLUSTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "COUPLED-CLUSTER-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "NM-IMMEDIATE-RESTART-ENABLED", coupling.getNmImmediateRestartEnabled())
        self.writeVariationPointCapable(child_element, coupling)

    def writeFlexrayNmClusterCoupling(self, element: ET.Element, coupling: FlexrayNmClusterCoupling):
        child_element = ET.SubElement(element, "FLEXRAY-NM-CLUSTER-COUPLING")
        self.writeARObject(child_element, coupling)
        refs = coupling.getCoupledClusterRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "COUPLED-CLUSTER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "COUPLED-CLUSTER-REF", ref)
        self.setChildElementOptionalLiteral(child_element, "NM-SCHEDULE-VARIANT", coupling.getNmScheduleVariant())
        self.writeVariationPointCapable(child_element, coupling)

    def writeNmConfigNmClusterCouplings(self, element: ET.Element, config: NmConfig):
        self.logger.debug("Write NmConfigNmClusterCouplings <%s>" % config.getShortName())
        couplings = config.getNmClusterCouplings()
        if len(couplings) > 0:
            child_element = ET.SubElement(element, "NM-CLUSTER-COUPLINGS")
            for coupling in couplings:
                if isinstance(coupling, CanNmClusterCoupling):
                    self.writeCanNmClusterCoupling(child_element, coupling)
                elif isinstance(coupling, UdpNmClusterCoupling):
                    self.writeUdpNmClusterCoupling(child_element, coupling)
                elif isinstance(coupling, FlexrayNmClusterCoupling):
                    self.writeFlexrayNmClusterCoupling(child_element, coupling)
                else:
                    self.notImplemented("Unsupported Nm Cluster Coupling <%s>" % type(coupling))

    def writeNmCluster(self, element: ET.Element, cluster: NmCluster):
        self.logger.debug("Write NmCluster <%s>" % cluster.getShortName())
        self.writeIdentifiable(element, cluster, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", cluster.getCommunicationClusterRef())
        self.setChildElementOptionalNumericalValue(element, "NM-CHANNEL-ID", cluster.getNmChannelId())
        self.setChildElementOptionalBooleanValue(element, "NM-CHANNEL-SLEEP-MASTER", cluster.getNmChannelSleepMaster())
        self.writeNmClusterNmNodes(element, cluster)
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-DETECTION-ENABLED", cluster.getNmNodeDetectionEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-NODE-ID-ENABLED", cluster.getNmNodeIdEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-PNC-PARTICIPATION", cluster.getNmPncParticipation())
        self.setChildElementOptionalBooleanValue(element, "NM-REPEAT-MSG-IND-ENABLED", cluster.getNmRepeatMsgIndEnabled())
        self.setChildElementOptionalBooleanValue(element, "NM-SYNCHRONIZING-NETWORK", cluster.getNmSynchronizingNetwork())
        self.setChildElementOptionalPositiveInteger(element, "PNC-CLUSTER-VECTOR-LENGTH", cast(Integer, cluster.getPncClusterVectorLength()))

    def writeCanNmCluster(self, element: ET.Element, cluster: CanNmCluster):
        self.logger.debug("Write CanNmCluster <%s>" % cluster.getShortName())
        child_element = ET.SubElement(element, "CAN-NM-CLUSTER")
        self.writeNmCluster(child_element, cluster)

        self.setChildElementOptionalBooleanValue(child_element, "NM-BUSLOAD-REDUCTION-ACTIVE", cluster.getNmBusloadReductionActive())
        self.setChildElementOptionalPositiveInteger(child_element, "NM-CAR-WAKE-UP-BIT-POSITION", cast(Integer, cluster.getNmCarWakeUpBitPosition()))
        self.setChildElementOptionalPositiveInteger(child_element, "NM-CAR-WAKE-UP-FILTER-NODE-ID", cast(Integer, cluster.getNmCarWakeUpFilterNodeId()))
        self.setChildElementOptionalIntegerValue(child_element, "NM-CBV-POSITION", cluster.getNmCbvPosition())
        self.setChildElementOptionalTimeValue(child_element, "NM-IMMEDIATE-NM-CYCLE-TIME", cluster.getNmImmediateNmCycleTime())
        self.setChildElementOptionalPositiveInteger(child_element, "NM-IMMEDIATE-NM-TRANSMISSIONS", cast(Integer, cluster.getNmImmediateNmTransmissions()))
        self.setChildElementOptionalTimeValue(child_element, "NM-MESSAGE-TIMEOUT-TIME", cluster.getNmMessageTimeoutTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-TIME", cluster.getNmMsgCycleTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-NETWORK-TIMEOUT", cluster.getNmNetworkTimeout())
        self.setChildElementOptionalIntegerValue(child_element, "NM-NID-POSITION", cluster.getNmNidPosition())
        self.setChildElementOptionalTimeValue(child_element, "NM-REMOTE-SLEEP-INDICATION-TIME", cluster.getNmRemoteSleepIndicationTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-REPEAT-MESSAGE-TIME", cluster.getNmRepeatMessageTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-WAIT-BUS-SLEEP-TIME", cluster.getNmWaitBusSleepTime())
        self.writeVariationPointCapable(child_element, cluster)

    def writeUdpNmCluster(self, element: ET.Element, cluster: UdpNmCluster):
        self.logger.debug("Write UdpNmCluster <%s>" % cluster.getShortName())
        child_element = ET.SubElement(element, "UDP-NM-CLUSTER")
        self.writeNmCluster(child_element, cluster)
        self.setChildElementOptionalIntegerValue(child_element, "NM-CBV-POSITION", cluster.getNmCbvPosition())
        self.setChildElementOptionalTimeValue(child_element, "NM-IMMEDIATE-NM-CYCLE-TIME", cluster.getNmImmediateNmCycleTime())
        self.setChildElementOptionalPositiveInteger(child_element, "NM-IMMEDIATE-NM-TRANSMISSIONS", cast(Integer, cluster.getNmImmediateNmTransmissions()))
        self.setChildElementOptionalTimeValue(child_element, "NM-MESSAGE-TIMEOUT-TIME", cluster.getNmMessageTimeoutTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-TIME", cluster.getNmMsgCycleTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-NETWORK-TIMEOUT", cluster.getNmNetworkTimeout())
        self.setChildElementOptionalIntegerValue(child_element, "NM-NID-POSITION", cluster.getNmNidPosition())
        self.setChildElementOptionalTimeValue(child_element, "NM-REMOTE-SLEEP-INDICATION-TIME", cluster.getNmRemoteSleepIndicationTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-REPEAT-MESSAGE-TIME", cluster.getNmRepeatMessageTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-WAIT-BUS-SLEEP-TIME", cluster.getNmWaitBusSleepTime())
        self.setChildElementOptionalRefType(child_element, "VLAN-REF", cluster.getVlanRef())
        self.writeVariationPointCapable(child_element, cluster)

    def writeFlexrayNmCluster(self, element: ET.Element, cluster: FlexrayNmCluster):
        self.logger.debug("Write FlexrayNmCluster <%s>" % cluster.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-NM-CLUSTER")
        self.writeNmCluster(child_element, cluster)
        self.setChildElementOptionalPositiveInteger(child_element, "NM-CAR-WAKE-UP-BIT-POSITION", cast(Integer, cluster.getNmCarWakeUpBitPosition()))
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-FILTER-ENABLED", cluster.getNmCarWakeUpFilterEnabled())
        self.setChildElementOptionalPositiveInteger(child_element, "NM-CAR-WAKE-UP-FILTER-NODE-ID", cast(Integer, cluster.getNmCarWakeUpFilterNodeId()))
        self.setChildElementOptionalBooleanValue(child_element, "NM-CAR-WAKE-UP-RX-ENABLED", cluster.getNmCarWakeUpRxEnabled())
        self.setChildElementOptionalIntegerValue(child_element, "NM-DATA-CYCLE", cluster.getNmDataCycle())
        self.setChildElementOptionalTimeValue(child_element, "NM-MAIN-FUNCTION-PERIOD", cluster.getNmMainFunctionPeriod())
        self.setChildElementOptionalTimeValue(child_element, "NM-REMOTE-SLEEP-INDICATION-TIME", cluster.getNmRemoteSleepIndicationTime())
        self.setChildElementOptionalTimeValue(child_element, "NM-REPEAT-MESSAGE-TIME", cluster.getNmRepeatMessageTime())
        self.setChildElementOptionalIntegerValue(child_element, "NM-REPETITION-CYCLE", cluster.getNmRepetitionCycle())
        self.setChildElementOptionalIntegerValue(child_element, "NM-VOTING-CYCLE", cluster.getNmVotingCycle())
        self.writeVariationPointCapable(child_element, cluster)

    def writeNmConfigNmClusters(self, element: ET.Element, parent: NmConfig):
        clusters = parent.getNmClusters()
        if len(clusters) > 0:
            child_element = ET.SubElement(element, "NM-CLUSTERS")
            for cluster in clusters:
                if isinstance(cluster, CanNmCluster):
                    self.writeCanNmCluster(child_element, cluster)
                elif isinstance(cluster, UdpNmCluster):
                    self.writeUdpNmCluster(child_element, cluster)
                elif isinstance(cluster, FlexrayNmCluster):
                    self.writeFlexrayNmCluster(child_element, cluster)
                elif isinstance(cluster, J1939NmCluster):
                    self.writeJ1939NmCluster(child_element, cluster)
                else:
                    self.notImplemented("Unsupported Nm Cluster <%s>" % type(cluster))

    def writeNmCoordinator(self, element: ET.Element, coordinator: NmCoordinator):
        child_element = ET.SubElement(element, "NM-COORDINATOR")
        self.writeARObject(child_element, coordinator)
        self.setChildElementOptionalIntegerValue(child_element, "INDEX", coordinator.getIndex())
        self.setChildElementOptionalBooleanValue(child_element, "NM-COORD-SYNC-SUPPORT", coordinator.getNmCoordSyncSupport())
        self.setChildElementOptionalTimeValue(child_element, "NM-GLOBAL-COORDINATOR-TIME", coordinator.getNmGlobalCoordinatorTime())
        refs = coordinator.getNmNodeRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "NM-NODE-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "NM-NODE-REF", ref)

    def writeNmEcu(self, element: ET.Element, nm_ecu: NmEcu):
        child_element = ET.SubElement(element, "NM-ECU")
        self.writeIdentifiable(child_element, nm_ecu, write_variation_point=False)
        self.writeBusDependentNmEcus(child_element, nm_ecu)
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", nm_ecu.getEcuInstanceRef())
        self.setChildElementOptionalBooleanValue(child_element, "NM-BUS-SYNCHRONIZATION-ENABLED", nm_ecu.getNmBusSynchronizationEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-COM-CONTROL-ENABLED", nm_ecu.getNmComControlEnabled())
        coordinator = nm_ecu.getNmCoordinator()
        if coordinator is not None:
            self.writeNmCoordinator(child_element, coordinator)
        self.setChildElementOptionalTimeValue(child_element, "NM-CYCLETIME-MAIN-FUNCTION", nm_ecu.getNmCycletimeMainFunction())
        self.setChildElementOptionalBooleanValue(child_element, "NM-PDU-RX-INDICATION-ENABLED", nm_ecu.getNmPduRxIndicationEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-REMOTE-SLEEP-IND-ENABLED", nm_ecu.getNmRemoteSleepIndEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-STATE-CHANGE-IND-ENABLED", nm_ecu.getNmStateChangeIndEnabled())
        self.setChildElementOptionalBooleanValue(child_element, "NM-USER-DATA-ENABLED", nm_ecu.getNmUserDataEnabled())
        self.writeVariationPointCapable(child_element, nm_ecu)

    def writeNmConfigNmIfEcus(self, element: ET.Element, nm_config: NmConfig):
        ecus = nm_config.getNmIfEcus()
        if len(ecus) > 0:
            child_element = ET.SubElement(element, "NM-IF-ECUS")
            for ecu in ecus:
                if isinstance(ecu, NmEcu):
                    self.writeNmEcu(child_element, ecu)
                else:
                    self.notImplemented("Unsupported NmIfEcus <%s>" % type(ecu))

    def writeNmConfig(self, element: ET.Element, config: NmConfig):
        self.logger.debug("Write NmConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "NM-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.writeNmConfigNmClusters(child_element, config)
        self.writeNmConfigNmClusterCouplings(child_element, config)
        self.writeNmConfigNmIfEcus(child_element, config)

    def writeISignalToIPduMapping(self, element: ET.Element, mapping: ISignalToIPduMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "I-SIGNAL-TO-I-PDU-MAPPING")
            self.writeIdentifiable(child_element, mapping, write_variation_point=False)
            self.setChildElementOptionalRefType(child_element, "I-SIGNAL-GROUP-REF", mapping.getISignalGroupRef())
            self.setChildElementOptionalRefType(child_element, "I-SIGNAL-REF", mapping.getISignalRef())
            self.setChildElementOptionalEnumValue(child_element, "PACKING-BYTE-ORDER", mapping.getPackingByteOrder())
            self.setChildElementOptionalUnlimitedInteger(child_element, "START-POSITION", mapping.getStartPosition())
            self.setChildElementOptionalLiteral(child_element, "TRANSFER-PROPERTY", mapping.getTransferProperty())
            self.setChildElementOptionalUnlimitedInteger(child_element, "UPDATE-INDICATION-BIT-POSITION", mapping.getUpdateIndicationBitPosition())
            self.writeVariationPointCapable(child_element, mapping)

    def writeNmPduISignalToIPduMappings(self, element: ET.Element, pdu: NmPdu):
        mappings = pdu.getISignalToIPduMappings()
        if len(mappings) > 0:
            child_element = ET.SubElement(element, "I-SIGNAL-TO-I-PDU-MAPPINGS")
            for mapping in mappings:
                if isinstance(mapping, ISignalToIPduMapping):
                    self.writeISignalToIPduMapping(child_element, mapping)
                else:
                    self.notImplemented("Unsupported ISignalToIPduMapping <%s>" % type(mapping))

    def writeNmPdu(self, element: ET.Element, pdu: NmPdu):
        self.logger.debug("Write NmPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "NM-PDU")
        self.writePdu(child_element, pdu)
        self.writeNmPduISignalToIPduMappings(child_element, pdu)
        self.setChildElementOptionalBooleanValue(child_element, "NM-DATA-INFORMATION", pdu.getNmDataInformation())
        self.setChildElementOptionalBooleanValue(child_element, "NM-VOTE-INFORMATION", pdu.getNmVoteInformation())
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", pdu.getUnusedBitPattern())

    def writeNPdu(self, element: ET.Element, pdu: NPdu):
        self.logger.debug("Write NPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "N-PDU")
        self.writeIPdu(child_element, pdu)

    def writeComFindServiceGrant(self, element: ET.Element, key: str, grant: ComFindServiceGrant):
        if grant is not None:
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, grant)
            self.setChildElementOptionalRefType(child_element, "DESIGN-REF", grant.getDesignRef())
            self.setChildElementOptionalRefType(child_element, "SERVICE-INSTANCE-REF", grant.getServiceInstanceRef())

    def writeComFindServiceGrantDesign(self, element: ET.Element, key: str, design: ComFindServiceGrantDesign):
        if design is not None:
            child_element = ET.SubElement(element, key)
            self.writeARElement(child_element, design)
            self.setRPortPrototypeInExecutableInstanceRef(child_element, "REQUIRED-SERVICE-PORT-IREF", design.getRequiredServicePort())

    def writeXcpPdu(self, element: ET.Element, pdu: XcpPdu):
        self.logger.debug("Write XcpPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "XCP-PDU")
        self.writeIPdu(child_element, pdu)

    def writeDcmIPdu(self, element: ET.Element, pdu: DcmIPdu):
        self.logger.debug("Write DcmIPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "DCM-I-PDU")
        self.writeIPdu(child_element, pdu)
        self.setChildElementOptionalLiteral(child_element, "DIAG-PDU-TYPE", pdu.getDiagPduType())

    def writeTpConfig(self, element: ET.Element, config: TpConfig):
        self.writeIdentifiable(element, config)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", config.getCommunicationClusterRef())

    def writeCanTpAddress(self, element: ET.Element, address: CanTpAddress):
        if address is not None:
            child_element = ET.SubElement(element, "CAN-TP-ADDRESS")
            self.writeIdentifiable(child_element, address)
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS", address.getTpAddress())
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS-EXTENSION-VALUE", address.getTpAddressExtensionValue())

    def writeCanTpConfigTpAddresses(self, element: ET.Element, config: CanTpConfig):
        addresses = config.getTpAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "TP-ADDRESSS")
            for address in addresses:
                if isinstance(address, CanTpAddress):
                    self.writeCanTpAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported TpAddress <%s>" % type(address))

    def writeCanTpChannel(self, element: ET.Element, channel: CanTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "CAN-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "CHANNEL-ID", cast(Integer, channel.getChannelId()))
            channel_mode = channel.getChannelMode()
            if channel_mode is not None:
                channel_mode_element = ET.SubElement(child_element, "CHANNEL-MODE")
                channel_mode_element.text = channel_mode.getValue()

    def writeCanTpConfigTpChannels(self, element: ET.Element, config: CanTpConfig):
        channels = config.getTpChannels()
        if len(channels) > 0:
            child_element = ET.SubElement(element, "TP-CHANNELS")
            for channel in channels:
                if isinstance(channel, CanTpChannel):
                    self.writeCanTpChannel(child_element, channel)
                else:
                    self.notImplemented("Unsupported TpChannel <%s>" % type(channel))

    def writeTpConnectionReceiverRefs(self, element: ET.Element, connection: Union[CanTpConnection, FlexrayTpConnection, J1939TpConnection, LinTpConnection]):
        refs = connection.getReceiverRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "RECEIVER-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "RECEIVER-REF", ref)

    def writeCanTpConnection(self, element: ET.Element, connection: CanTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "CAN-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            addressing_format = connection.getAddressingFormat()
            if addressing_format is not None:
                addressing_format_element = ET.SubElement(child_element, "ADDRESSING-FORMAT")
                addressing_format_element.text = addressing_format.getValue()
            self.setChildElementOptionalRefType(child_element, "CAN-TP-CHANNEL-REF", connection.getCanTpChannelRef())
            self.setChildElementOptionalBooleanValue(child_element, "CANCELLATION", connection.getCancellation())
            self.setChildElementOptionalRefType(child_element, "DATA-PDU-REF", connection.getDataPduRef())
            self.setChildElementOptionalRefType(child_element, "FLOW-CONTROL-PDU-REF", connection.getFlowControlPduRef())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-BLOCK-SIZE", connection.getMaxBlockSize())
            self.setChildElementOptionalRefType(child_element, "MULTICAST-REF", connection.getMulticastRef())
            self.setChildElementOptionalBooleanValue(child_element, "PADDING-ACTIVATION", connection.getPaddingActivation())
            self.writeTpConnectionReceiverRefs(child_element, connection)
            ta_type = connection.getTaType()
            if ta_type is not None:
                ta_type_element = ET.SubElement(child_element, "TA-TYPE")
                ta_type_element.text = ta_type.getValue()
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-BR", connection.getTimeoutBr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-BS", connection.getTimeoutBs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CR", connection.getTimeoutCr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CS", connection.getTimeoutCs())
            self.setChildElementOptionalRefType(child_element, "TP-SDU-REF", connection.getTpSduRef())
            self.setChildElementOptionalRefType(child_element, "TRANSMITTER-REF", connection.getTransmitterRef())

    def writeCanTpConfigTpConnections(self, element: ET.Element, config: CanTpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, CanTpConnection):
                    self.writeCanTpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeCanTpEcu(self, element: ET.Element, tp_ecu: CanTpEcu):
        if tp_ecu is not None:
            child_element = ET.SubElement(element, "CAN-TP-ECU")
            self.writeARObject(child_element, tp_ecu)
            self.setChildElementOptionalTimeValue(child_element, "CYCLE-TIME-MAIN-FUNCTION", tp_ecu.getCycleTimeMainFunction())
            self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", tp_ecu.getEcuInstanceRef())
            self.writeVariationPointCapable(child_element, tp_ecu)

    def writeCanTpConfigTpEcus(self, element: ET.Element, config: CanTpConfig):
        tp_ecus = config.getTpEcus()
        if len(tp_ecus) > 0:
            child_element = ET.SubElement(element, "TP-ECUS")
            for tp_ecu in tp_ecus:
                if isinstance(tp_ecu, CanTpEcu):
                    self.writeCanTpEcu(child_element, tp_ecu)
                else:
                    self.notImplemented("Unsupported TpEcu <%s>" % type(tp_ecu))

    def writeCanTpNode(self, element: ET.Element, tp_node: CanTpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "CAN-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", tp_node.getConnectorRef())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-FC-WAIT", tp_node.getMaxFcWait())
            self.setChildElementOptionalTimeValue(child_element, "ST-MIN", tp_node.getStMin())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AR", tp_node.getTimeoutAr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AS", tp_node.getTimeoutAs())
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())

    def writeCanTpConfigTpNodes(self, element: ET.Element, config: CanTpConfig):
        tp_nodes = config.getTpNodes()
        if len(tp_nodes) > 0:
            child_element = ET.SubElement(element, "TP-NODES")
            for tp_node in tp_nodes:
                if isinstance(tp_node, CanTpNode):
                    self.writeCanTpNode(child_element, tp_node)
                else:
                    self.notImplemented("Unsupported TpNode <%s>" % type(tp_node))

    def writeCanTpConfig(self, element: ET.Element, config: CanTpConfig):
        self.logger.debug("Write CanTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "CAN-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeCanTpConfigTpAddresses(child_element, config)
        self.writeCanTpConfigTpChannels(child_element, config)
        self.writeCanTpConfigTpConnections(child_element, config)
        self.writeCanTpConfigTpEcus(child_element, config)
        self.writeCanTpConfigTpNodes(child_element, config)

    def writeTpAddress(self, element: ET.Element, address: TpAddress):
        if address is not None:
            child_element = ET.SubElement(element, "TP-ADDRESS")
            self.writeIdentifiable(child_element, address, write_variation_point=False)
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS", address.getTpAddress())
            self.writeVariationPointCapable(child_element, address)

    def writeJ1939TpConnection(self, element: ET.Element, connection: J1939TpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "J-1939-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            self.setChildElementOptionalBooleanValue(child_element, "BROADCAST", connection.getBroadcast())
            self.setChildElementOptionalPositiveInteger(child_element, "BUFFER-RATIO", connection.getBufferRatio())
            self.setChildElementOptionalBooleanValue(child_element, "CANCELLATION", connection.getCancellation())
            self.setChildElementOptionalRefType(child_element, "DATA-PDU-REF", connection.getDataPduRef())
            self.setChildElementOptionalBooleanValue(child_element, "DYNAMIC-BS", connection.getDynamicBs())
            flow_control_pdu_refs = connection.getFlowControlPduRefs()
            if len(flow_control_pdu_refs) > 0:
                flow_control_pdu_refs_element = ET.SubElement(child_element, "FLOW-CONTROL-PDU-REFS")
                for ref in flow_control_pdu_refs:
                    self.setChildElementOptionalRefType(flow_control_pdu_refs_element, "FLOW-CONTROL-PDU-REF", ref)
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-BS", connection.getMaxBs())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-EXP-BS", connection.getMaxExpBs())
            self.writeTpConnectionReceiverRefs(child_element, connection)
            self.setChildElementOptionalBooleanValue(child_element, "RETRY", connection.getRetry())
            self.writeJ1939TpConnectionTpPgs(child_element, connection)
            self.setChildElementOptionalRefType(child_element, "TRANSMITTER-REF", connection.getTransmitterRef())
            self.writeVariationPointCapable(child_element, connection)

    def writeJ1939TpConfigTpAddresses(self, element: ET.Element, config: J1939TpConfig):
        addresses = config.getTpAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "TP-ADDRESSS")
            for address in addresses:
                if isinstance(address, TpAddress):
                    self.writeTpAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported TpAddress <%s>" % type(address))

    def writeJ1939TpConfigTpConnections(self, element: ET.Element, config: J1939TpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, J1939TpConnection):
                    self.writeJ1939TpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeJ1939TpNode(self, element: ET.Element, tp_node: J1939TpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "J-1939-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", tp_node.getConnectorRef())
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())
            self.writeVariationPointCapable(child_element, tp_node)

    def writeJ1939TpConfigTpNodes(self, element: ET.Element, config: J1939TpConfig):
        tp_nodes = config.getTpNodes()
        if len(tp_nodes) > 0:
            child_element = ET.SubElement(element, "TP-NODES")
            for tp_node in tp_nodes:
                if isinstance(tp_node, J1939TpNode):
                    self.writeJ1939TpNode(child_element, tp_node)
                else:
                    self.notImplemented("Unsupported TpNode <%s>" % type(tp_node))

    def writeJ1939TpConfig(self, element: ET.Element, config: J1939TpConfig):
        self.logger.debug("Write J1939TpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "J-1939-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeJ1939TpConfigTpAddresses(child_element, config)
        self.writeJ1939TpConfigTpConnections(child_element, config)
        self.writeJ1939TpConfigTpNodes(child_element, config)

    def writeLinTpConfigTpAddresses(self, element: ET.Element, config: LinTpConfig):
        addresses = config.getTpAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "TP-ADDRESSS")
            for address in addresses:
                if isinstance(address, TpAddress):
                    self.writeTpAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported TpAddress <%s>" % type(address))

    def writeLinTpConnection(self, element: ET.Element, connection: LinTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "LIN-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            self.setChildElementOptionalRefType(child_element, "DATA-PDU-REF", connection.getDataPduRef())
            self.setChildElementOptionalRefType(child_element, "FLOW-CONTROL-REF", connection.getFlowControlRef())
            self.setChildElementOptionalRefType(child_element, "LIN-TP-N-SDU-REF", connection.getLinTpNSduRef())
            self.setChildElementOptionalRefType(child_element, "MULTICAST-REF", connection.getMulticastRef())
            self.writeTpConnectionReceiverRefs(child_element, connection)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AS", connection.getTimeoutAs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CR", connection.getTimeoutCr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CS", connection.getTimeoutCs())
            self.setChildElementOptionalRefType(child_element, "TRANSMITTER-REF", connection.getTransmitterRef())
            self.writeVariationPointCapable(child_element, connection)

    def writeLinTpConfigTpConnections(self, element: ET.Element, config: LinTpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, LinTpConnection):
                    self.writeLinTpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeLinTpNode(self, element: ET.Element, tp_node: LinTpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "LIN-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", tp_node.getConnectorRef())
            self.setChildElementOptionalBooleanValue(child_element, "DROP-NOT-REQUESTED-NAD", tp_node.getDropNotRequestedNad())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-RESP-PENDING-FRAMES", tp_node.getMaxNumberOfRespPendingFrames())
            self.setChildElementOptionalTimeValue(child_element, "P-2-MAX", tp_node.getP2Max())
            self.setChildElementOptionalTimeValue(child_element, "P-2-TIMING", tp_node.getP2Timing())
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())

    def writeLinTpConfigTpNodes(self, element: ET.Element, config: LinTpConfig):
        tp_nodes = config.getTpNodes()
        if len(tp_nodes) > 0:
            child_element = ET.SubElement(element, "TP-NODES")
            for tp_node in tp_nodes:
                if isinstance(tp_node, LinTpNode):
                    self.writeLinTpNode(child_element, tp_node)
                else:
                    self.notImplemented("Unsupported TpNode <%s>" % type(tp_node))

    def writeLinTpConfig(self, element: ET.Element, config: LinTpConfig):
        self.logger.debug("Write LinTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "LIN-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeLinTpConfigTpAddresses(child_element, config)
        self.writeLinTpConfigTpConnections(child_element, config)
        self.writeLinTpConfigTpNodes(child_element, config)

    def writeFlexrayTpPduPool(self, element: ET.Element, pool: FlexrayTpPduPool):
        if pool is not None:
            child_element = ET.SubElement(element, "FLEXRAY-TP-PDU-POOL")
            self.writeIdentifiable(child_element, pool)
            refs = pool.getNPduRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "N-PDU-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "N-PDU-REF", ref)
            self.writeVariationPointCapable(child_element, pool)

    def writeFlexrayTpConfigPduPools(self, element: ET.Element, config: FlexrayTpConfig):
        pools = config.getPduPools()
        if len(pools) > 0:
            child_element = ET.SubElement(element, "PDU-POOLS")
            for pool in pools:
                if isinstance(pool, FlexrayTpPduPool):
                    self.writeFlexrayTpPduPool(child_element, pool)
                else:
                    self.notImplemented("Unsupported TpPduPool <%s>" % type(pool))

    def writeFlexrayTpConfigTpAddresses(self, element: ET.Element, config: FlexrayTpConfig):
        addresses = config.getTpAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "TP-ADDRESSS")
            for address in addresses:
                if isinstance(address, TpAddress):
                    self.writeTpAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported TpAddress <%s>" % type(address))

    def writeFlexrayTpConnection(self, element: ET.Element, connection: FlexrayTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "FLEXRAY-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            self.setChildElementOptionalBooleanValue(child_element, "BANDWIDTH-LIMITATION", connection.getBandwidthLimitation())
            self.setChildElementOptionalRefType(child_element, "DIRECT-TP-SDU-REF", connection.getDirectTpSduRef())
            self.setChildElementOptionalRefType(child_element, "MULTICAST-REF", connection.getMulticastRef())
            self.writeTpConnectionReceiverRefs(child_element, connection)
            self.setChildElementOptionalRefType(child_element, "REVERSED-TP-SDU-REF", connection.getReversedTpSduRef())
            self.setChildElementOptionalRefType(child_element, "RX-PDU-POOL-REF", connection.getRxPduPoolRef())
            self.setChildElementOptionalRefType(child_element, "TP-CONNECTION-CONTROL-REF", connection.getTpConnectionControlRef())
            self.setChildElementOptionalRefType(child_element, "TRANSMITTER-REF", connection.getTransmitterRef())
            self.setChildElementOptionalRefType(child_element, "TX-PDU-POOL-REF", connection.getTxPduPoolRef())
            self.writeVariationPointCapable(child_element, connection)

    def writeFlexrayTpConfigTpConnections(self, element: ET.Element, config: FlexrayTpConfig):
        connections = config.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, FlexrayTpConnection):
                    self.writeFlexrayTpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeFlexrayTpConnectionControl(self, element: ET.Element, control: FlexrayTpConnectionControl):
        if control is not None:
            child_element = ET.SubElement(element, "FLEXRAY-TP-CONNECTION-CONTROL")
            self.writeIdentifiable(child_element, control)
            ack_type = control.getAckType()
            if ack_type is not None:
                ack_type_element = ET.SubElement(child_element, "ACK-TYPE")
                ack_type_element.text = ack_type.getValue()
            self.setChildElementOptionalIntegerValue(child_element, "MAX-FC-WAIT", control.getMaxFcWait())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-NPDU-PER-CYCLE", control.getMaxNumberOfNpduPerCycle())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-RETRIES", control.getMaxRetries())
            self.setChildElementOptionalIntegerValue(child_element, "SEPARATION-CYCLE-EXPONENT", control.getSeparationCycleExponent())
            self.setChildElementOptionalTimeValue(child_element, "TIME-BR", control.getTimeBr())
            self.setChildElementOptionalTimeValue(child_element, "TIME-BUFFER", control.getTimeBuffer())
            self.setChildElementOptionalTimeValue(child_element, "TIME-CS", control.getTimeCs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AR", control.getTimeoutAr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AS", control.getTimeoutAs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-BS", control.getTimeoutBs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CR", control.getTimeoutCr())
            self.writeVariationPointCapable(child_element, control)

    def writeFlexrayTpConfigTpConnectionControls(self, element: ET.Element, config: FlexrayTpConfig):
        controls = config.getTpConnectionControls()
        if len(controls) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTION-CONTROLS")
            for control in controls:
                if isinstance(control, FlexrayTpConnectionControl):
                    self.writeFlexrayTpConnectionControl(child_element, control)
                else:
                    self.notImplemented("Unsupported TpConnectionControl <%s>" % type(control))

    def writeFlexrayTpEcu(self, element: ET.Element, tp_ecu: FlexrayTpEcu):
        if tp_ecu is not None:
            child_element = ET.SubElement(element, "FLEXRAY-TP-ECU")
            self.writeARObject(child_element, tp_ecu)
            self.setChildElementOptionalBooleanValue(child_element, "CANCELLATION", tp_ecu.getCancellation())
            self.setChildElementOptionalTimeValue(child_element, "CYCLE-TIME-MAIN-FUNCTION", tp_ecu.getCycleTimeMainFunction())
            self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", tp_ecu.getEcuInstanceRef())
            self.setChildElementOptionalBooleanValue(child_element, "FULL-DUPLEX-ENABLED", tp_ecu.getFullDuplexEnabled())
            self.writeVariationPointCapable(child_element, tp_ecu)

    def writeFlexrayTpConfigTpEcus(self, element: ET.Element, config: FlexrayTpConfig):
        tp_ecus = config.getTpEcus()
        if len(tp_ecus) > 0:
            child_element = ET.SubElement(element, "TP-ECUS")
            for tp_ecu in tp_ecus:
                if isinstance(tp_ecu, FlexrayTpEcu):
                    self.writeFlexrayTpEcu(child_element, tp_ecu)
                else:
                    self.notImplemented("Unsupported TpEcu <%s>" % type(tp_ecu))

    def writeFlexrayTpNode(self, element: ET.Element, tp_node: FlexrayTpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "FLEXRAY-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            refs = tp_node.getConnectorRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "CONNECTOR-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "CONNECTOR-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())
            self.writeVariationPointCapable(child_element, tp_node)

    def writeFlexrayTpConfigTpNodes(self, element: ET.Element, config: FlexrayTpConfig):
        tp_nodes = config.getTpNodes()
        if len(tp_nodes) > 0:
            child_element = ET.SubElement(element, "TP-NODES")
            for tp_node in tp_nodes:
                if isinstance(tp_node, FlexrayTpNode):
                    self.writeFlexrayTpNode(child_element, tp_node)
                else:
                    self.notImplemented("Unsupported TpNode <%s>" % type(tp_node))

    def writeFlexrayTpConfig(self, element: ET.Element, config: FlexrayTpConfig):
        self.logger.debug("Write FlexrayTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeFlexrayTpConfigPduPools(child_element, config)
        self.writeFlexrayTpConfigTpAddresses(child_element, config)
        self.writeFlexrayTpConfigTpConnections(child_element, config)
        self.writeFlexrayTpConfigTpConnectionControls(child_element, config)
        self.writeFlexrayTpConfigTpEcus(child_element, config)
        self.writeFlexrayTpConfigTpNodes(child_element, config)

    def writeFlexrayArTpConfigTpAddresses(self, element: ET.Element, config: FlexrayArTpConfig):
        addresses = config.getTpAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "TP-ADDRESSS")
            for address in addresses:
                if isinstance(address, TpAddress):
                    self.writeTpAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported TpAddress <%s>" % type(address))

    def writeFlexrayArTpChannel(self, element: ET.Element, channel: FlexrayArTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "FLEXRAY-AR-TP-CHANNEL")
            self.writeARObject(child_element, channel)
            ack_type = channel.getAckType()
            if ack_type is not None:
                ack_type_element = ET.SubElement(child_element, "ACK-TYPE")
                ack_type_element.text = ack_type.getValue()
            self.setChildElementOptionalBooleanValue(child_element, "CANCELLATION", channel.getCancellation())
            self.setChildElementOptionalBooleanValue(child_element, "EXTENDED-ADDRESSING", channel.getExtendedAddressing())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-AR", channel.getMaxAr())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-AS", channel.getMaxAs())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-BS", channel.getMaxBs())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-FC-WAIT", channel.getMaxFcWait())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-RETRIES", channel.getMaxRetries())
            maximum_message_length = channel.getMaximumMessageLength()
            if maximum_message_length is not None:
                maximum_message_length_element = ET.SubElement(child_element, "MAXIMUM-MESSAGE-LENGTH")
                maximum_message_length_element.text = maximum_message_length.getValue()
            self.setChildElementOptionalTimeValue(child_element, "MINIMUM-MULTICAST-SEPERATION-TIME", channel.getMinimumMulticastSeperationTime())
            self.setChildElementOptionalTimeValue(child_element, "MINIMUM-SEPARATION-TIME", channel.getMinimumSeparationTime())
            self.setChildElementOptionalBooleanValue(child_element, "MULTICAST-SEGMENTATION", channel.getMulticastSegmentation())
            refs = channel.getNPduRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "N-PDU-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "N-PDU-REF", ref)
            self.setChildElementOptionalTimeValue(child_element, "TIME-BR", channel.getTimeBr())
            self.setChildElementOptionalTimeValue(child_element, "TIME-CS", channel.getTimeCs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AR", channel.getTimeoutAr())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-AS", channel.getTimeoutAs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-BS", channel.getTimeoutBs())
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT-CR", channel.getTimeoutCr())
            self.writeFlexrayArTpChannelTpConnections(child_element, channel)
            self.writeVariationPointCapable(child_element, channel)

    def writeFlexrayArTpChannelTpConnections(self, element: ET.Element, channel: FlexrayArTpChannel):
        connections = channel.getTpConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "TP-CONNECTIONS")
            for connection in connections:
                if isinstance(connection, FlexrayArTpConnection):
                    self.writeFlexrayArTpConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported TpConnection <%s>" % type(connection))

    def writeFlexrayArTpConnection(self, element: ET.Element, connection: FlexrayArTpConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "FLEXRAY-AR-TP-CONNECTION")
            self.writeTpConnection(child_element, connection)
            self.setChildElementOptionalIntegerValue(child_element, "CONNECTION-PRIO-PDUS", connection.getConnectionPrioPdus())
            self.setChildElementOptionalRefType(child_element, "DIRECT-TP-SDU-REF", connection.getDirectTpSduRef())
            self.setChildElementOptionalRefType(child_element, "MULTICAST-REF", connection.getMulticastRef())
            self.setChildElementOptionalRefType(child_element, "REVERSED-TP-SDU-REF", connection.getReversedTpSduRef())
            self.setChildElementOptionalRefType(child_element, "SOURCE-REF", connection.getSourceRef())
            target_refs = connection.getTargetRefs()
            if len(target_refs) > 0:
                targets_element = ET.SubElement(child_element, "TARGET-REFS")
                for ref in target_refs:
                    self.setChildElementOptionalRefType(targets_element, "TARGET-REF", ref)

    def writeFlexrayArTpConfigTpChannels(self, element: ET.Element, config: FlexrayArTpConfig):
        channels = config.getTpChannels()
        if len(channels) > 0:
            child_element = ET.SubElement(element, "TP-CHANNELS")
            for channel in channels:
                if isinstance(channel, FlexrayArTpChannel):
                    self.writeFlexrayArTpChannel(child_element, channel)
                else:
                    self.notImplemented("Unsupported TpChannel <%s>" % type(channel))

    def writeFlexrayArTpNode(self, element: ET.Element, tp_node: FlexrayArTpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "FLEXRAY-AR-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            refs = tp_node.getConnectorRefs()
            if len(refs) > 0:
                refs_element = ET.SubElement(child_element, "CONNECTOR-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_element, "CONNECTOR-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())
            self.writeVariationPointCapable(child_element, tp_node)

    def writeFlexrayArTpConfigTpNodes(self, element: ET.Element, config: FlexrayArTpConfig):
        tp_nodes = config.getTpNodes()
        if len(tp_nodes) > 0:
            child_element = ET.SubElement(element, "TP-NODES")
            for tp_node in tp_nodes:
                if isinstance(tp_node, FlexrayArTpNode):
                    self.writeFlexrayArTpNode(child_element, tp_node)
                else:
                    self.notImplemented("Unsupported TpNode <%s>" % type(tp_node))

    def writeFlexrayArTpConfig(self, element: ET.Element, config: FlexrayArTpConfig):
        self.logger.debug("Write FlexrayArTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-AR-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeFlexrayArTpConfigTpAddresses(child_element, config)
        self.writeFlexrayArTpConfigTpChannels(child_element, config)
        self.writeFlexrayArTpConfigTpNodes(child_element, config)

    def writeFrameTriggering(self, element: ET.Element, triggering: FrameTriggering):
        self.writeIdentifiable(element, triggering)
        ref_list = triggering.getFramePortRefs()
        if len(ref_list) > 0:
            frame_port_refs_tag = ET.SubElement(element, "FRAME-PORT-REFS")
            for ref in ref_list:
                self.setChildElementOptionalRefType(frame_port_refs_tag, "FRAME-PORT-REF", ref)
        self.setChildElementOptionalRefType(element, "FRAME-REF", triggering.getFrameRef())

        refs = triggering.getPduTriggeringRefs()
        if len(refs) > 0:
            triggerings_tag = ET.SubElement(element, "PDU-TRIGGERINGS")
            for ref in refs:
                child_element = ET.SubElement(triggerings_tag, "PDU-TRIGGERING-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "PDU-TRIGGERING-REF", ref)

    def writeCanFrameTriggering(self, element: ET.Element, triggering: CanFrameTriggering):
        self.logger.debug("WRite CanFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "CAN-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        timings = triggering.getAbsolutelyScheduledTimings()
        if len(timings) > 0:
            timings_element = ET.SubElement(child_element, "ABSOLUTELY-SCHEDULED-TIMINGS")
            for timing in timings:
                if isinstance(timing, TtcanAbsolutelyScheduledTiming):
                    self.writeTtcanAbsolutelyScheduledTiming(timings_element, timing)
                else:
                    self.notImplemented("Unsupported AbsolutelyScheduledTiming <%s>" % type(timing))
        addressing_mode = triggering.getCanAddressingMode()
        if addressing_mode is not None:
            addressing_mode_element = ET.SubElement(child_element, "CAN-ADDRESSING-MODE")
            addressing_mode_element.text = addressing_mode.getValue()
        rx_behavior = triggering.getCanFrameRxBehavior()
        if rx_behavior is not None:
            rx_behavior_element = ET.SubElement(child_element, "CAN-FRAME-RX-BEHAVIOR")
            rx_behavior_element.text = rx_behavior.getValue()
        tx_behavior = triggering.getCanFrameTxBehavior()
        if tx_behavior is not None:
            tx_behavior_element = ET.SubElement(child_element, "CAN-FRAME-TX-BEHAVIOR")
            tx_behavior_element.text = tx_behavior.getValue()
        props = triggering.getCanXlFrameTriggeringProps()
        if props is not None:
            props_element = ET.SubElement(child_element, "CAN-XL-FRAME-TRIGGERING-PROPS")
            self.setChildElementOptionalPositiveInteger(props_element, "ACCEPTANCE-FIELD", cast(Integer, props.getAcceptanceField()))
            self.setChildElementOptionalPositiveInteger(props_element, "PRIORITY-ID", cast(Integer, props.getPriorityId()))
            self.setChildElementOptionalPositiveInteger(props_element, "SDU-TYPE", cast(Integer, props.getSduType()))
            self.setChildElementOptionalPositiveInteger(props_element, "VCID", cast(Integer, props.getVcid()))
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        self.setChildElementOptionalBooleanValue(child_element, "J-1939-REQUESTABLE", triggering.getJ1939requestable())
        self.setRxIdentifierRange(child_element, "RX-IDENTIFIER-RANGE", triggering.getRxIdentifierRange())
        self.setChildElementOptionalPositiveInteger(child_element, "RX-MASK", cast(Integer, triggering.getRxMask()))
        self.setChildElementOptionalPositiveInteger(child_element, "TX-MASK", cast(Integer, triggering.getTxMask()))

    def writeLinFrameTriggering(self, element: ET.Element, triggering: LinFrameTriggering):
        self.logger.debug("Write LinFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "LIN-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        self.setChildElementOptionalLiteral(child_element, "LIN-CHECKSUM", triggering.getLinChecksum())

    def writeEthernetFrameTriggering(self, element: ET.Element, triggering: EthernetFrameTriggering):
        self.logger.debug("Write EthernetFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)

    def writeCommunicationCycle(self, element: ET.Element, cycle: CommunicationCycle):
        self.writeARObject(element, cycle)

    def writeCycleCounter(self, element: ET.Element, cycle: CycleCounter):
        if cycle is not None:
            child_element = ET.SubElement(element, "CYCLE-COUNTER")
            self.writeCommunicationCycle(child_element, cycle)
            self.setChildElementOptionalIntegerValue(child_element, "CYCLE-COUNTER", cycle.getCycleCounter())

    def writeCycleRepetition(self, element: ET.Element, cycle: CycleRepetition):
        if cycle is not None:
            child_element = ET.SubElement(element, "CYCLE-REPETITION")
            self.writeCommunicationCycle(child_element, cycle)
            self.setChildElementOptionalIntegerValue(child_element, "BASE-CYCLE", cycle.getBaseCycle())
            self.setChildElementOptionalLiteral(child_element, "CYCLE-REPETITION", cycle.getCycleRepetition())

    def writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(self, element: ET.Element, timing: FlexrayAbsolutelyScheduledTiming):
        cycle = timing.getCommunicationCycle()
        if cycle is not None:
            child_element = ET.SubElement(element, "COMMUNICATION-CYCLE")
            if isinstance(cycle, CycleCounter):
                self.writeCycleCounter(child_element, cycle)
            elif isinstance(cycle, CycleRepetition):
                self.writeCycleRepetition(child_element, cycle)
            else:
                self.notImplemented("Unsupported CommunicationCycle <%s>" % type(cycle))

    def writeFlexrayAbsolutelyScheduledTiming(self, element: ET.Element, timing: FlexrayAbsolutelyScheduledTiming):
        if timing is not None:
            child_element = ET.SubElement(element, "FLEXRAY-ABSOLUTELY-SCHEDULED-TIMING")
            self.writeARObject(child_element, timing)
            self.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(child_element, timing)
            self.setChildElementOptionalPositiveInteger(child_element, "SLOT-ID", cast(Integer, timing.getSlotID()))

    def writeFlexrayFrameTriggeringAbsolutelyScheduledTimings(self, element: ET.Element, triggering: FlexrayFrameTriggering):
        timings = triggering.getAbsolutelyScheduledTimings()
        if len(timings) > 0:
            child_element = ET.SubElement(element, "ABSOLUTELY-SCHEDULED-TIMINGS")
            for timing in timings:
                if isinstance(timing, FlexrayAbsolutelyScheduledTiming):
                    self.writeFlexrayAbsolutelyScheduledTiming(child_element, timing)
                else:
                    self.notImplemented("Unsupported AbsolutelyScheduledTiming <%s>" % type(timing))

    def writeTtcanAbsolutelyScheduledTimingCommunicationCycle(self, element: ET.Element, timing: TtcanAbsolutelyScheduledTiming):
        cycle = timing.getCommunicationCycle()
        if cycle is not None:
            child_element = ET.SubElement(element, "COMMUNICATION-CYCLE")
            if isinstance(cycle, CycleCounter):
                self.writeCycleCounter(child_element, cycle)
            elif isinstance(cycle, CycleRepetition):
                self.writeCycleRepetition(child_element, cycle)
            else:
                self.notImplemented("Unsupported CommunicationCycle <%s>" % type(cycle))

    def writeTtcanAbsolutelyScheduledTiming(self, element: ET.Element, timing: TtcanAbsolutelyScheduledTiming):
        if timing is not None:
            child_element = ET.SubElement(element, "TTCAN-ABSOLUTELY-SCHEDULED-TIMING")
            self.writeARObject(child_element, timing)
            self.writeTtcanAbsolutelyScheduledTimingCommunicationCycle(child_element, timing)
            self.setChildElementOptionalIntegerValue(child_element, "TIME-MARK", timing.getTimeMark())
            self.setChildElementOptionalLiteral(child_element, "TRIGGER", timing.getTrigger())

    def writeFlexrayFrameTriggering(self, element: ET.Element, triggering: FlexrayFrameTriggering):
        self.logger.debug("Write FlexrayFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.writeFlexrayFrameTriggeringAbsolutelyScheduledTimings(child_element, triggering)
        self.setChildElementOptionalBooleanValue(child_element, "ALLOW-DYNAMIC-L-SDU-LENGTH", triggering.getAllowDynamicLSduLength())
        self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-ID", cast(Integer, triggering.getMessageId()))
        self.setChildElementOptionalBooleanValue(child_element, "PAYLOAD-PREAMBLE-INDICATOR", triggering.getPayloadPreambleIndicator())

    def writeISignalTriggering(self, element: ET.Element, triggering: ISignalTriggering):
        self.logger.debug("Write ISignalTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-TRIGGERING")
        self.writeIdentifiable(child_element, triggering, write_variation_point=False)
        self.setChildElementOptionalRefType(child_element, "I-SIGNAL-GROUP-REF", triggering.getISignalGroupRef())
        ref_list = triggering.getISignalPortRefs()
        if len(ref_list) > 0:
            i_signal_port_refs_tag = ET.SubElement(child_element, "I-SIGNAL-PORT-REFS")
            for ref in ref_list:
                self.setChildElementOptionalRefType(i_signal_port_refs_tag, "I-SIGNAL-PORT-REF", ref)
        self.setChildElementOptionalRefType(child_element, "I-SIGNAL-REF", triggering.getISignalRef())
        self.writeVariationPointCapable(child_element, triggering)

    def writePduTriggering(self, element: ET.Element, triggering: PduTriggering):
        self.logger.debug("Write PduTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "PDU-TRIGGERING")
        self.writeIdentifiable(child_element, triggering, write_variation_point=False)
        ref_list = triggering.getIPduPortRefs()
        if len(ref_list) > 0:
            i_pdu_port_refs_tag = ET.SubElement(child_element, "I-PDU-PORT-REFS")
            for ref in ref_list:
                self.setChildElementOptionalRefType(i_pdu_port_refs_tag, "I-PDU-PORT-REF", ref)
        self.setChildElementOptionalRefType(child_element, "I-PDU-REF", triggering.getIPduRef())

        refs = triggering.getISignalTriggeringRefs()
        if len(refs) > 0:
            triggerings_tag = ET.SubElement(child_element, "I-SIGNAL-TRIGGERINGS")
            for ref in refs:
                conditional_tag = ET.SubElement(triggerings_tag, "I-SIGNAL-TRIGGERING-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "I-SIGNAL-TRIGGERING-REF", ref)
        self.setChildElementOptionalRefType(child_element, "SEC-OC-CRYPTO-MAPPING-REF", triggering.getSecOcCryptoMappingRef())

        conditions = triggering.getTriggerIPduSendConditions()
        if len(conditions) > 0:
            conditions_tag = ET.SubElement(child_element, "TRIGGER-I-PDU-SEND-CONDITIONS")
            for condition in conditions:
                if isinstance(condition, TriggerIPduSendCondition):
                    self.writeTriggerIPduSendCondition(conditions_tag, condition)
                else:
                    self.notImplemented("Unsupported TriggerIPduSendCondition <%s>" % type(condition))
        self.writeVariationPointCapable(child_element, triggering)

    def writeModeDrivenTransmissionModeCondition(self, element: ET.Element, condition: ModeDrivenTransmissionModeCondition):
        child_element = ET.SubElement(element, "MODE-DRIVEN-TRANSMISSION-MODE-CONDITION")
        refs = condition.getModeDeclarationRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "MODE-DECLARATION-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "MODE-DECLARATION-REF", ref)

    def writePhysicalChannelCommConnectorRefs(self, element, channel):
        connectors = channel.getCommConnectorRefs()
        if len(connectors) > 0:
            connectors_tag = ET.SubElement(element, "COMM-CONNECTORS")
            for connector in connectors:
                child_element = ET.SubElement(connectors_tag, "COMMUNICATION-CONNECTOR-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONNECTOR-REF", connector)

    def writePhysicalChannelFrameTriggerings(self, element, channel):
        triggerings = channel.getFrameTriggerings()
        if len(triggerings) > 0:
            triggerings_tag = ET.SubElement(element, "FRAME-TRIGGERINGS")
            for triggering in triggerings:
                if isinstance(triggering, CanFrameTriggering):
                    self.writeCanFrameTriggering(triggerings_tag, triggering)
                elif isinstance(triggering, EthernetFrameTriggering):
                    self.writeEthernetFrameTriggering(triggerings_tag, triggering)
                elif isinstance(triggering, LinFrameTriggering):
                    self.writeLinFrameTriggering(triggerings_tag, triggering)
                elif isinstance(triggering, FlexrayFrameTriggering):
                    self.writeFlexrayFrameTriggering(triggerings_tag, triggering)
                else:
                    self.notImplemented("Unsupported Frame Triggering <%s>" % type(triggering))

    def writePhysicalChannelISignalTriggerings(self, element, channel):
        triggerings = channel.getISignalTriggerings()
        if len(triggerings) > 0:
            triggerings_tag = ET.SubElement(element, "I-SIGNAL-TRIGGERINGS")
            for triggering in triggerings:
                if isinstance(triggering, ISignalTriggering):
                    self.writeISignalTriggering(triggerings_tag, triggering)
                else:
                    self.notImplemented("Unsupported ISignalTriggering <%s>" % type(triggering))

    def writePhysicalChannelPduTriggerings(self, element, channel):
        triggerings = channel.getPduTriggerings()
        if len(triggerings) > 0:
            triggerings_tag = ET.SubElement(element, "PDU-TRIGGERINGS")
            for triggering in triggerings:
                if isinstance(triggering, PduTriggering):
                    self.writePduTriggering(triggerings_tag, triggering)
                else:
                    self.notImplemented("Unsupported PduTriggering <%s>" % type(triggering))

    def writePhysicalChannel(self, element: ET.Element, channel: PhysicalChannel):
        self.writeIdentifiable(element, channel)

        self.writePhysicalChannelCommConnectorRefs(element, channel)
        self.writePhysicalChannelFrameTriggerings(element, channel)
        self.writePhysicalChannelISignalTriggerings(element, channel)
        self.writePhysicalChannelManagedPhysicalChannelRefs(element, channel)
        self.writePhysicalChannelPduTriggerings(element, channel)

    def writeCanPhysicalChannel(self, element: ET.Element, channel: CanPhysicalChannel):
        self.logger.debug("Set CanPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "CAN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)

    def writeTtcanPhysicalChannel(self, element: ET.Element, channel: TtcanPhysicalChannel):
        self.logger.debug("Set TtcanPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "TTCAN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)

    def writeScheduleTableEntry(self, element: ET.Element, entry: ScheduleTableEntry):
        self.writeDocumentationBlock(element, "INTRODUCTION", entry.getIntroduction())
        self.setChildElementOptionalTimeValue(element, "DELAY", entry.getDelay())
        self.setChildElementOptionalIntegerValue(element, "POSITION-IN-TABLE", entry.getPositionInTable())

    def setApplicationEntry(self, element: ET.Element, key: str, entry: ApplicationEntry):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeScheduleTableEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "FRAME-TRIGGERING-REF", entry.getFrameTriggeringRef())

    def writeLinConfigurationEntry(self, element: ET.Element, entry: LinConfigurationEntry):
        self.writeScheduleTableEntry(element, entry)
        self.setChildElementOptionalRefType(element, "ASSIGNED-CONTROLLER-REF", entry.getAssignedControllerRef())
        self.setChildElementOptionalRefType(element, "ASSIGNED-LIN-SLAVE-CONFIG-REF", entry.getAssignedLinSlaveConfigRef())

    def setFreeFormat(self, element: ET.Element, key: str, entry: FreeFormat):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeScheduleTableEntry(child_element, entry)
            if len(entry.getByteValues()) > 0:
                byte_values_element = ET.SubElement(child_element, "BYTE-VALUES")
                for byte_value in entry.getByteValues():
                    self.setChildElementOptionalIntegerValue(byte_values_element, "BYTE-VALUE", byte_value)

    def setAssignFrameId(self, element: ET.Element, key: str, entry: AssignFrameId):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "ASSIGNED-FRAME-TRIGGERING-REF", entry.getAssignedFrameTriggeringRef())

    def setUnassignFrameId(self, element: ET.Element, key: str, entry: UnassignFrameId):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "UNASSIGNED-FRAME-TRIGGERING-REF", entry.getUnassignedFrameTriggeringRef())

    def setAssignFrameIdRange(self, element: ET.Element, key: str, entry: AssignFrameIdRange):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)
            frame_pids = entry.getFramePids()
            if len(frame_pids) > 0:
                frame_pids_element = ET.SubElement(child_element, "FRAME-PIDS")
                for frame_pid in frame_pids:
                    frame_pid_element = ET.SubElement(frame_pids_element, "FRAME-PID")
                    self.setChildElementOptionalIntegerValue(frame_pid_element, "INDEX", frame_pid.getIndex())
                    self.setChildElementOptionalPositiveInteger(frame_pid_element, "PID", cast(Integer, frame_pid.getPid()))
            self.setChildElementOptionalIntegerValue(child_element, "START-INDEX", entry.getStartIndex())

    def setAssignNad(self, element: ET.Element, key: str, entry: AssignNad):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalIntegerValue(child_element, "NEW-NAD", entry.getNewNad())

    def setConditionalChangeNad(self, element: ET.Element, key: str, entry: ConditionalChangeNad):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalIntegerValue(child_element, "BYTE", entry.getByte())
            self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, entry.getId()))
            self.setChildElementOptionalIntegerValue(child_element, "INVERT", entry.getInvert())
            self.setChildElementOptionalIntegerValue(child_element, "MASK", entry.getMask())
            self.setChildElementOptionalIntegerValue(child_element, "NEW-NAD", entry.getNewNad())

    def setSaveConfigurationEntry(self, element: ET.Element, key: str, entry: SaveConfigurationEntry):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)

    def setDataDumpEntry(self, element: ET.Element, key: str, entry: DataDumpEntry):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeLinConfigurationEntry(child_element, entry)
            if len(entry.getByteValues()) > 0:
                byte_values_element = ET.SubElement(child_element, "BYTE-VALUES")
                for byte_value in entry.getByteValues():
                    self.setChildElementOptionalIntegerValue(byte_values_element, "BYTE-VALUE", byte_value)

    def writeLinScheduleTableTableEntries(self, element: ET.Element, table: LinScheduleTable):
        entries = table.getTableEntries()
        if len(entries) > 0:
            child_element = ET.SubElement(element, "TABLE-ENTRYS")
            for entry in entries:
                if isinstance(entry, ApplicationEntry):
                    self.setApplicationEntry(child_element, "APPLICATION-ENTRY", entry)
                elif isinstance(entry, FreeFormat):
                    self.setFreeFormat(child_element, "FREE-FORMAT", entry)
                elif isinstance(entry, AssignFrameIdRange):
                    self.setAssignFrameIdRange(child_element, "ASSIGN-FRAME-ID-RANGE", entry)
                elif isinstance(entry, AssignFrameId):
                    self.setAssignFrameId(child_element, "ASSIGN-FRAME-ID", entry)
                elif isinstance(entry, UnassignFrameId):
                    self.setUnassignFrameId(child_element, "UNASSIGN-FRAME-ID", entry)
                elif isinstance(entry, AssignNad):
                    self.setAssignNad(child_element, "ASSIGN-NAD", entry)
                elif isinstance(entry, ConditionalChangeNad):
                    self.setConditionalChangeNad(child_element, "CONDITIONAL-CHANGE-NAD", entry)
                elif isinstance(entry, SaveConfigurationEntry):
                    self.setSaveConfigurationEntry(child_element, "SAVE-CONFIGURATION-ENTRY", entry)
                elif isinstance(entry, DataDumpEntry):
                    self.setDataDumpEntry(child_element, "DATA-DUMP-ENTRY", entry)
                else:
                    self.notImplemented("Unsupported Schedule Table <%s>" % type(entry))

    def writeLinScheduleTable(self, element: ET.Element, table: LinScheduleTable):
        child_element = ET.SubElement(element, "LIN-SCHEDULE-TABLE")
        self.writeIdentifiable(child_element, table)
        self.setChildElementOptionalLiteral(child_element, "RESUME-POSITION", table.getResumePosition())
        self.setChildElementOptionalLiteral(child_element, "RUN-MODE", table.getRunMode())
        self.writeLinScheduleTableTableEntries(child_element, table)

    def writeLinPhysicalChannelScheduleTables(self, element: ET.Element, channel: LinPhysicalChannel):
        tables = channel.getScheduleTables()
        if len(tables) > 0:
            child_element = ET.SubElement(element, "SCHEDULE-TABLES")
            for table in tables:
                if isinstance(table, LinScheduleTable):
                    self.writeLinScheduleTable(child_element, table)
                else:
                    self.notImplemented("Unsupported Schedule Table <%s>" % type(table))

    def writeLinPhysicalChannel(self, element: ET.Element, channel: LinPhysicalChannel):
        self.logger.debug("Set LinPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "LIN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.setChildElementOptionalTimeValue(child_element, "BUS-IDLE-TIMEOUT-PERIOD", channel.getBusIdleTimeoutPeriod())
        self.writeLinPhysicalChannelScheduleTables(child_element, channel)

    def setSocketConnectionIpduIdentifier(self, element: ET.Element, identifier: SocketConnectionIpduIdentifier):
        if identifier is not None:
            child_element = ET.SubElement(element, "SOCKET-CONNECTION-IPDU-IDENTIFIER")
            self.setChildElementOptionalPositiveInteger(child_element, "HEADER-ID", cast(Integer, identifier.getHeaderId()))
            self.setChildElementOptionalTimeValue(child_element, "PDU-COLLECTION-PDU-TIMEOUT", identifier.getPduCollectionPduTimeout())
            self.setChildElementOptionalLiteral(child_element, "PDU-COLLECTION-SEMANTICS", identifier.getPduCollectionSemantics())
            self.setChildElementOptionalLiteral(child_element, "PDU-COLLECTION-TRIGGER", identifier.getPduCollectionTrigger())
            self.setChildElementOptionalRefType(child_element, "PDU-TRIGGERING-REF", identifier.getPduTriggeringRef())
            routing_group_refs = identifier.getRoutingGroupRefs()
            if len(routing_group_refs) > 0:
                refs_element = ET.SubElement(child_element, "ROUTING-GROUP-REFS")
                for ref in routing_group_refs:
                    self.setChildElementOptionalRefType(refs_element, "ROUTING-GROUP-REF", ref)

    def setSocketConnectionPdus(self, element: ET.Element, key: str, pdus: List[SocketConnectionIpduIdentifier]):
        if len(pdus) > 0:
            child_element = ET.SubElement(element, key)
            for pdu in pdus:
                if isinstance(pdu, SocketConnectionIpduIdentifier):
                    self.setSocketConnectionIpduIdentifier(child_element, pdu)
                else:
                    self.notImplemented("Unsupported Pdu <%s>" % type(pdu))

    def setSocketConnection(self, element: ET.Element, connection: SocketConnection):
        if connection is not None:
            child_element = ET.SubElement(element, "SOCKET-CONNECTION")
            self.setChildElementOptionalRefType(child_element, "ALLOWED-I-PV-6-EXT-HEADERS-REF", connection.getAllowedIPv6ExtHeadersRef())
            self.setChildElementOptionalRefType(child_element, "ALLOWED-TCP-OPTIONS-REF", connection.getAllowedTcpOptionsRef())
            self.setChildElementOptionalBooleanValue(child_element, "CLIENT-IP-ADDR-FROM-CONNECTION-REQUEST", connection.getClientIpAddrFromConnectionRequest())
            self.setChildElementOptionalBooleanValue(child_element, "CLIENT-PORT-FROM-CONNECTION-REQUEST", connection.getClientPortFromConnectionRequest())
            self.setChildElementOptionalRefType(child_element, "CLIENT-PORT-REF", connection.getClientPortRef())
            self.setSocketConnectionPdus(child_element, "PDUS", connection.getPdus())
            self.setChildElementOptionalPositiveInteger(child_element, "PDU-COLLECTION-MAX-BUFFER-SIZE", cast(Integer, connection.getPduCollectionMaxBufferSize()))
            self.setChildElementOptionalTimeValue(child_element, "PDU-COLLECTION-TIMEOUT", connection.getPduCollectionTimeout())
            self.setChildElementOptionalLiteral(child_element, "RUNTIME-IP-ADDRESS-CONFIGURATION", connection.getRuntimeIpAddressConfiguration())
            self.setChildElementOptionalLiteral(child_element, "RUNTIME-PORT-CONFIGURATION", connection.getRuntimePortConfiguration())
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", connection.getShortLabel())

    def writeSocketAddress(self, element: ET.Element, address: SocketAddress):
        child_element = ET.SubElement(element, "SOCKET-ADDRESS")
        self.writeIdentifiable(child_element, address)
        self.setChildElementOptionalRefType(child_element, "ALLOWED-I-PV-6-EXT-HEADERS-REF", address.getAllowedIPv6ExtHeadersRef())
        self.setChildElementOptionalRefType(child_element, "ALLOWED-TCP-OPTIONS-REF", address.getAllowedTcpOptionsRef())
        self.writeSocketAddressApplicationEndpoint(child_element, address)
        self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", address.getConnectorRef())
        self.setChildElementOptionalPositiveInteger(child_element, "DIFFERENTIATED-SERVICE-FIELD", cast(Integer, address.getDifferentiatedServiceField()))
        self.setChildElementOptionalPositiveInteger(child_element, "FLOW-LABEL", cast(Integer, address.getFlowLabel()))
        self.writeSocketAddressMulticastConnectorRefs(child_element, address)
        self.setChildElementOptionalBooleanValue(child_element, "PATH-MTU-DISCOVERY-ENABLED", address.getPathMtuDiscoveryEnabled())
        self.setChildElementOptionalPositiveInteger(child_element, "PDU-COLLECTION-MAX-BUFFER-SIZE", cast(Integer, address.getPduCollectionMaxBufferSize()))
        self.setChildElementOptionalTimeValue(child_element, "PDU-COLLECTION-TIMEOUT", address.getPduCollectionTimeout())
        connections = address.getStaticSocketConnections()
        if len(connections) > 0:
            wrapper = ET.SubElement(child_element, "STATIC-SOCKET-CONNECTIONS")
            for connection in connections:
                self.writeStaticSocketConnection(wrapper, connection)
        self.setChildElementOptionalLiteral(child_element, "UDP-CHECKSUM-HANDLING", address.getUdpChecksumHandling())

    def writeSoAdConfigSocketAddresses(self, element: ET.Element, config: SoAdConfig):
        addresses = config.getSocketAddresses()
        if len(addresses) > 0:
            child_element = ET.SubElement(element, "SOCKET-ADDRESSS")
            for address in addresses:
                if isinstance(address, SocketAddress):
                    self.writeSocketAddress(child_element, address)
                else:
                    self.notImplemented("Unsupported Socket Address <%s>" % type(address))

    def writeSoAdConfigConnections(self, element: ET.Element, config: SoAdConfig):
        connections = config.getConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "CONNECTIONS")
            for connection in connections:
                if isinstance(connection, SocketConnection):
                    self.setSocketConnection(child_element, connection)
                else:
                    self.notImplemented("Unsupported Connection <%s>" % type(connection))

    def writeSoAdConfig(self, element: ET.Element, key: str, config: Optional[SoAdConfig]):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.writeSoAdConfigConnections(child_element, config)
            self.writeSoAdConfigConnectionBundles(child_element, config)
            self.writeSoAdConfigSocketAddresses(child_element, config)

    def writeEthernetPhysicalChannel(self, element: ET.Element, channel: EthernetPhysicalChannel):
        self.logger.debug("Set EthernetPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.writeEthernetPhysicalChannelNetworkEndPoints(child_element, channel.getNetworkEndpoints())
        self.writeSoAdConfig(child_element, "SO-AD-CONFIG", channel.getSoAdConfig())
        self.writeEthernetPhysicalChannelVlan(child_element, channel)

    def writeFlexrayPhysicalChannel(self, element: ET.Element, channel: FlexrayPhysicalChannel):
        self.logger.debug("Set FlexrayPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.setChildElementOptionalLiteral(child_element, "CHANNEL-NAME", channel.getChannelName())

    def writeCommunicationClusterPhysicalChannels(self, element: ET.Element, cluster: CommunicationCluster):
        channels = cluster.getPhysicalChannels()
        if len(channels) > 0:
            child_element = ET.SubElement(element, "PHYSICAL-CHANNELS")
            for channel in channels:
                if isinstance(channel, CanPhysicalChannel):
                    self.writeCanPhysicalChannel(child_element, channel)
                elif isinstance(channel, TtcanPhysicalChannel):
                    self.writeTtcanPhysicalChannel(child_element, channel)
                elif isinstance(channel, LinPhysicalChannel):
                    self.writeLinPhysicalChannel(child_element, channel)
                elif isinstance(channel, EthernetPhysicalChannel):
                    self.writeEthernetPhysicalChannel(child_element, channel)
                elif isinstance(channel, FlexrayPhysicalChannel):
                    self.writeFlexrayPhysicalChannel(child_element, channel)
                elif isinstance(channel, UserDefinedPhysicalChannel):
                    self.writeUserDefinedPhysicalChannel(child_element, channel)
                else:
                    self.notImplemented("Unsupported Physical Channel <%s>" % type(channel))

    def writeCommunicationCluster(self, element: ET.Element, cluster: CommunicationCluster):
        self.writeARObject(element, cluster)
        self.setChildElementOptionalNumericalValue(element, "BAUDRATE", cluster.getBaudrate())
        self.writeCommunicationClusterPhysicalChannels(element, cluster)
        self.setChildElementOptionalLiteral(element, "PROTOCOL-NAME", cluster.getProtocolName())
        self.setChildElementOptionalLiteral(element, "PROTOCOL-VERSION", cluster.getProtocolVersion())

    def setCanClusterBusOffRecovery(self, element: ET.Element, key: str, recovery: Optional[CanClusterBusOffRecovery]):
        if recovery is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, recovery)
            self.setChildElementOptionalPositiveInteger(child_element, "BOR-COUNTER-L-1-TO-L-2", cast(Integer, recovery.getBorCounterL1ToL2()))
            self.setChildElementOptionalTimeValue(child_element, "BOR-TIME-L-1", recovery.getBorTimeL1())
            self.setChildElementOptionalTimeValue(child_element, "BOR-TIME-L-2", recovery.getBorTimeL2())
            self.setChildElementOptionalTimeValue(child_element, "BOR-TIME-TX-ENSURED", recovery.getBorTimeTxEnsured())
            self.setChildElementOptionalTimeValue(child_element, "MAIN-FUNCTION-PERIOD", recovery.getMainFunctionPeriod())

    def writeAbstractCanCluster(self, element: ET.Element, cluster: AbstractCanCluster):
        self.writeCommunicationCluster(element, cluster)
        self.setCanClusterBusOffRecovery(element, "BUS-OFF-RECOVERY", cluster.getBusOffRecovery())
        self.setChildElementOptionalNumericalValue(element, "CAN-FD-BAUDRATE", cluster.getCanFdBaudrate())
        self.setChildElementOptionalNumericalValue(element, "CAN-XL-BAUDRATE", cluster.getCanXlBaudrate())

    def writeLinCluster(self, element: ET.Element, cluster: LinCluster):
        if cluster is not None:
            self.logger.debug("LinCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "LIN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)

            child_element = ET.SubElement(child_element, "LIN-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "LIN-CLUSTER-CONDITIONAL")
            self.writeCommunicationCluster(child_element, cluster)

    def writeCanCluster(self, element: ET.Element, cluster: CanCluster):
        if cluster is not None:
            self.logger.debug("CanCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "CAN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)

            child_element = ET.SubElement(child_element, "CAN-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "CAN-CLUSTER-CONDITIONAL")
            self.writeAbstractCanCluster(child_element, cluster)

    def writeTtcanCluster(self, element: ET.Element, cluster: TtcanCluster):
        if cluster is not None:
            self.logger.debug("TtcanCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "TTCAN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)

            child_element = ET.SubElement(child_element, "TTCAN-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "TTCAN-CLUSTER-CONDITIONAL")
            self.writeAbstractCanCluster(child_element, cluster)
            self.setChildElementOptionalIntegerValue(child_element, "BASIC-CYCLE-LENGTH", cluster.getBasicCycleLength())
            self.setChildElementOptionalTimeValue(child_element, "NTU", cluster.getNtu())
            self.setChildElementOptionalBooleanValue(child_element, "OPERATION-MODE", cluster.getOperationMode())

    def writeFlexrayCluster(self, element: ET.Element, cluster: FlexrayCluster):
        if cluster is not None:
            self.logger.debug("Write FlexrayCluster <%s>" % cluster.getShortName())
            child_element = ET.SubElement(element, "FLEXRAY-CLUSTER")
            self.writeIdentifiable(child_element, cluster)

            child_element = ET.SubElement(child_element, "FLEXRAY-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "FLEXRAY-CLUSTER-CONDITIONAL")
            self.writeCommunicationCluster(child_element, cluster)

            self.setChildElementOptionalIntegerValue(child_element, "ACTION-POINT-OFFSET", cluster.getActionPointOffset())
            self.setChildElementOptionalTimeValue(child_element, "BIT", cluster.getBit())
            self.setChildElementOptionalIntegerValue(child_element, "CAS-RX-LOW-MAX", cluster.getCasRxLowMax())
            self.setChildElementOptionalIntegerValue(child_element, "COLD-START-ATTEMPTS", cluster.getColdStartAttempts())
            self.setChildElementOptionalTimeValue(child_element, "CYCLE", cluster.getCycle())
            self.setChildElementOptionalIntegerValue(child_element, "CYCLE-COUNT-MAX", cluster.getCycleCountMax())
            self.setChildElementOptionalBooleanValue(child_element, "DETECT-NIT-ERROR", cluster.getDetectNitError())
            self.setChildElementOptionalIntegerValue(child_element, "DYNAMIC-SLOT-IDLE-PHASE", cluster.getDynamicSlotIdlePhase())
            self.setChildElementOptionalIntegerValue(child_element, "IGNORE-AFTER-TX", cluster.getIgnoreAfterTx())
            self.setChildElementOptionalIntegerValue(child_element, "LISTEN-NOISE", cluster.getListenNoise())
            self.setChildElementOptionalIntegerValue(child_element, "MACRO-PER-CYCLE", cluster.getMacroPerCycle())
            self.setChildElementOptionalTimeValue(child_element, "MACROTICK-DURATION", cluster.getMacrotickDuration())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-WITHOUT-CLOCK-CORRECTION-FATAL", cluster.getMaxWithoutClockCorrectionFatal())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-WITHOUT-CLOCK-CORRECTION-PASSIVE", cluster.getMaxWithoutClockCorrectionPassive())  # noqa E501
            self.setChildElementOptionalIntegerValue(child_element, "MINISLOT-ACTION-POINT-OFFSET", cluster.getMinislotActionPointOffset())
            self.setChildElementOptionalIntegerValue(child_element, "MINISLOT-DURATION", cluster.getMinislotDuration())
            self.setChildElementOptionalIntegerValue(child_element, "NETWORK-IDLE-TIME", cluster.getNetworkIdleTime())
            self.setChildElementOptionalIntegerValue(child_element, "NETWORK-MANAGEMENT-VECTOR-LENGTH", cluster.getNetworkManagementVectorLength())
            self.setChildElementOptionalIntegerValue(child_element, "NUMBER-OF-MINISLOTS", cluster.getNumberOfMinislots())
            self.setChildElementOptionalIntegerValue(child_element, "NUMBER-OF-STATIC-SLOTS", cluster.getNumberOfStaticSlots())
            self.setChildElementOptionalIntegerValue(child_element, "OFFSET-CORRECTION-START", cluster.getOffsetCorrectionStart())
            self.setChildElementOptionalIntegerValue(child_element, "PAYLOAD-LENGTH-STATIC", cluster.getPayloadLengthStatic())
            self.setChildElementOptionalIntegerValue(child_element, "SAFETY-MARGIN", cluster.getSafetyMargin())
            self.setChildElementOptionalTimeValue(child_element, "SAMPLE-CLOCK-PERIOD", cluster.getSampleClockPeriod())
            self.setChildElementOptionalIntegerValue(child_element, "STATIC-SLOT-DURATION", cluster.getStaticSlotDuration())
            self.setChildElementOptionalIntegerValue(child_element, "SYMBOL-WINDOW", cluster.getSymbolWindow())
            self.setChildElementOptionalIntegerValue(child_element, "SYMBOL-WINDOW-ACTION-POINT-OFFSET", cluster.getSymbolWindowActionPointOffset())
            self.setChildElementOptionalIntegerValue(child_element, "SYNC-FRAME-ID-COUNT-MAX", cluster.getSyncFrameIdCountMax())
            self.setChildElementOptionalFloatValue(child_element, "TRANCEIVER-STANDBY-DELAY", cluster.getTranceiverStandbyDelay())  # noqa E501
            self.setChildElementOptionalIntegerValue(child_element, "TRANSMISSION-START-SEQUENCE-DURATION", cluster.getTransmissionStartSequenceDuration())  # noqa E501
            self.setChildElementOptionalIntegerValue(child_element, "WAKEUP-RX-IDLE", cluster.getWakeupRxIdle())
            self.setChildElementOptionalIntegerValue(child_element, "WAKEUP-RX-LOW", cluster.getWakeupRxLow())
            self.setChildElementOptionalIntegerValue(child_element, "WAKEUP-RX-WINDOW", cluster.getWakeupRxWindow())
            self.setChildElementOptionalIntegerValue(child_element, "WAKEUP-TX-ACTIVE", cluster.getWakeupTxActive())
            self.setChildElementOptionalIntegerValue(child_element, "WAKEUP-TX-IDLE", cluster.getWakeupTxIdle())

    def writeKeywordClassifications(self, element: ET.Element, keyword: Keyword):
        classifications = keyword.getClassifications()
        if len(classifications) > 0:
            child_element = ET.SubElement(element, "CLASSIFICATIONS")
            for classification in classifications:
                self.setChildElementOptionalLiteral(child_element, "CLASSIFICATION", classification)

    def writeKeyword(self, element: ET.Element, keyword: Keyword):
        if keyword is not None:
            # self.logger.debug("Write Keyword <%s>" % keyword.getShortName())
            child_element = ET.SubElement(element, "KEYWORD")
            self.writeIdentifiable(child_element, keyword)
            self.setChildElementOptionalLiteral(child_element, "ABBR-NAME", keyword.getAbbrName())
            self.writeKeywordClassifications(child_element, keyword)

    def writeKeywordSetKeywords(self, element: ET.Element, keyword_set: KeywordSet):
        keywords = keyword_set.getKeywords()
        if len(keywords) > 0:
            child_element = ET.SubElement(element, "KEYWORDS")
            for keyword in keywords:
                if isinstance(keyword, Keyword):
                    self.writeKeyword(child_element, keyword)
                else:
                    self.notImplemented("Unsupported Keyword <%s>" % type(keyword))

    def writeKeywordSet(self, element: ET.Element, keyword_set: KeywordSet):
        if keyword_set is not None:
            self.logger.debug("Write KeywordSet <%s>" % keyword_set.getShortName())
            child_element = ET.SubElement(element, "KEYWORD-SET")
            self.writeARElement(child_element, cast(ARElement, keyword_set))
            self.writeKeywordSetKeywords(child_element, keyword_set)

    def writePortPrototypeBlueprint(self, element: ET.Element, blueprint: PortPrototypeBlueprint):
        if blueprint is not None:
            self.logger.debug("Write PortPrototypeBlueprint <%s>" % blueprint.getShortName())
            child_element = ET.SubElement(element, "PORT-PROTOTYPE-BLUEPRINT")
            self.writeARElement(child_element, cast(ARElement, blueprint))
            self.writePortPrototypeBlueprintInitValues(child_element, blueprint)
            self.setChildElementOptionalRefType(child_element, "INTERFACE-REF", blueprint.getInterfaceRef())
            self.setAbstractProvidedPortPrototype(child_element, cast(AbstractProvidedPortPrototype, blueprint))
            self.setAbstractRequiredPortPrototype(child_element, cast(AbstractRequiredPortPrototype, blueprint))

    def writePortPrototypeBlueprintInitValues(self, element: ET.Element, blueprint: PortPrototypeBlueprint):
        init_values = blueprint.getInitValues()
        if len(init_values) > 0:
            values_tag = ET.SubElement(element, "INIT-VALUES")
            for init_value in init_values:
                self.writePortPrototypeBlueprintInitValue(values_tag, init_value)

    def writePortPrototypeBlueprintInitValue(self, element: ET.Element, init_value: PortPrototypeBlueprintInitValue):
        if init_value is not None:
            child_element = ET.SubElement(element, "PORT-PROTOTYPE-BLUEPRINT-INIT-VALUE")
            self.writeARObject(child_element, init_value)
            self.setChildElementOptionalRefType(child_element, "DATA-PROTOTYPE-REF", init_value.getDataPrototypeRef())
            self.setChildValueSpecification(child_element, "VALUE", init_value.getValue())

    def writeEcucDefinitionElement(self, element: ET.Element, def_element: EcucDefinitionElement):
        self.writeIdentifiable(element, def_element)
        self.setChildElementOptionalRefType(element, "RELATED-TRACE-ITEM-REF", def_element.getRelatedTraceItemRef())
        self.writeEcucValidationConditions(element, def_element.getEcucValidationConds())
        self.writeEcucConditionSpecification(element, def_element.getEcucCond())
        self.setChildElementOptionalPositiveInteger(element, "LOWER-MULTIPLICITY", cast(Integer, def_element.getLowerMultiplicity()))
        self.setChildElementOptionalPositiveInteger(element, "UPPER-MULTIPLICITY", cast(Integer, def_element.getUpperMultiplicity()))
        self.setChildElementOptionalBooleanValue(element, "UPPER-MULTIPLICITY-INFINITE", def_element.getUpperMultiplicityInfinite())
        self.setChildElementOptionalEnumValue(element, "SCOPE", def_element.getScope())

    def writeEcucModuleDefSupportedConfigVariants(self, element: ET.Element, module_def: EcucModuleDef):
        variants = module_def.getSupportedConfigVariants()
        if len(variants) > 0:
            child_element = ET.SubElement(element, "SUPPORTED-CONFIG-VARIANTS")
            for variant in variants:
                self.setChildElementOptionalEnumValue(child_element, "SUPPORTED-CONFIG-VARIANT", variant)

    def writeEcucConfigurationClassAffection(self, element: ET.Element, affection: Optional[EcucConfigurationClassAffection]):
        if affection is None:
            return
        child_element = ET.SubElement(element, "CONFIGURATION-CLASS-AFFECTION")
        self.writeARObject(child_element, affection)
        affected_refs = affection.getAffectedRefs()
        if len(affected_refs) > 0:
            refs_element = ET.SubElement(child_element, "AFFECTED-REFS")
            for affected_ref in affected_refs:
                ref_element = ET.SubElement(refs_element, "AFFECTED-REF")
                self.writeARObject(ref_element, affected_ref)
                base = affected_ref.getBase()
                if base is not None:
                    ref_element.attrib["BASE"] = base
                dest = affected_ref.getDest()
                if dest is not None:
                    ref_element.attrib["DEST"] = dest
                if affected_ref.value is not None:
                    ref_element.text = affected_ref.value
        self.setChildElementOptionalLiteral(child_element, "AFFECTION-KIND", affection.getAffectionKind())

    def writeEcucImplementationConfigurationClass(self, element: ET.Element, cfg_class: EcucImplementationConfigurationClass):
        if cfg_class is not None:
            child_element = ET.SubElement(element, "ECUC-IMPLEMENTATION-CONFIGURATION-CLASS")
            self.writeARObject(child_element, cfg_class)
            self.setChildElementOptionalEnumValue(child_element, "CONFIG-CLASS", cfg_class.getConfigClass())
            self.setChildElementOptionalEnumValue(child_element, "CONFIG-VARIANT", cfg_class.getConfigVariant())

    def setEcucImplementationConfigClasses(self, element: ET.Element, cfg_classes: List[EcucImplementationConfigurationClass]):
        if len(cfg_classes) > 0:
            child_element = ET.SubElement(element, "IMPLEMENTATION-CONFIG-CLASSES")
            for cfg_class in cfg_classes:
                if isinstance(cfg_class, EcucImplementationConfigurationClass):
                    self.writeEcucImplementationConfigurationClass(child_element, cfg_class)
                else:
                    self.notImplemented("Unsupported ImplementationConfigClass <%s>" % type(cfg_class))

    def writeEcucCommonAttributes(self, element: ET.Element, common_attrs: EcucCommonAttributes):
        self.writeEcucDefinitionElement(element, common_attrs)
        self.writeEcucConfigurationClassAffection(element, common_attrs.getConfigurationClassAffection())
        self.setEcucImplementationConfigClasses(element, common_attrs.getImplementationConfigClasses())
        self.setEcucMultiplicityConfigClasses(element, common_attrs.getMultiplicityConfigClasses())
        self.setChildElementOptionalString(element, "ORIGIN", common_attrs.getOrigin())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", common_attrs.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-VALUE", common_attrs.getPostBuildVariantValue())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", common_attrs.getRequiresIndex())
        self.setEcuValueConfigurationClasses(element, common_attrs.getValueConfigClasses())

    def writeEcucParameterDef(self, element: ET.Element, param_def: EcucParameterDef):
        self.writeEcucCommonAttributes(element, param_def)
        self.writeEcucDerivationSpecification(element, param_def.getDerivation())
        self.setChildElementOptionalBooleanValue(element, "SYMBOLIC-NAME-VALUE", param_def.getSymbolicNameValue())
        self.setChildElementOptionalBooleanValue(element, "WITH-AUTO", param_def.getWithAuto())

    def writeEcucAddInfoParamDef(self, element: ET.Element, param_def: EcucAddInfoParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-ADD-INFO-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)

    def writeEcucDerivationSpecification(self, element: ET.Element, derivation: Optional[EcucDerivationSpecification]):
        if derivation is None:
            return
        child_element = ET.SubElement(element, "DERIVATION")
        self.writeEcucParameterDerivationFormula(child_element, derivation.getCalculationFormula())
        queries = derivation.getEcucQueries()
        if len(queries) > 0:
            queries_element = ET.SubElement(child_element, "ECUC-QUERYS")
            for query in queries:
                query_element = ET.SubElement(queries_element, "ECUC-QUERY")
                self.writeEcucQuery(query_element, query)
        self.setMlFormula(child_element, "INFORMAL-FORMULA", derivation.getInformalFormula())

    def writeEcucParameterDerivationFormula(self, element: ET.Element, formula: Optional[EcucParameterDerivationFormula]):
        if formula is None:
            return
        formula_element = ET.SubElement(element, "CALCULATION-FORMULA")
        self.writeARObject(formula_element, formula)
        self.setChildElementOptionalRefType(formula_element, "ECUC-QUERY-REF", formula.getEcucQueryRef())
        self.setChildElementOptionalRefType(formula_element, "ECUC-QUERY-STRING-REF", formula.getEcucQueryStringRef())

    def writeEcucConditionFormula(self, element: ET.Element, key: str, formula: Optional[EcucConditionFormula]):
        if formula is None:
            return
        formula_element = ET.SubElement(element, key)
        self.writeARObject(formula_element, formula)
        self.setChildElementOptionalRefType(formula_element, "ECUC-QUERY-REF", formula.getEcucQueryRef())
        self.setChildElementOptionalRefType(formula_element, "ECUC-QUERY-STRING-REF", formula.getEcucQueryStringRef())

    def writeEcucConditionSpecification(self, element: ET.Element, cond: Optional[EcucConditionSpecification]):
        if cond is None:
            return
        child_element = ET.SubElement(element, "ECUC-COND")
        self.writeEcucConditionFormula(child_element, "CONDITION-FORMULA", cond.getConditionFormula())
        queries = cond.getEcucQueries()
        if len(queries) > 0:
            queries_element = ET.SubElement(child_element, "ECUC-QUERYS")
            for query in queries:
                query_element = ET.SubElement(queries_element, "ECUC-QUERY")
                self.writeEcucQuery(query_element, query)
        self.setMlFormula(child_element, "INFORMAL-FORMULA", cond.getInformalFormula())

    def writeEcucQuery(self, element: ET.Element, query: EcucQuery):
        self.writeIdentifiable(element, query)
        expr = query.getEcucQueryExpression()
        if expr is not None:
            expr_element = ET.SubElement(element, "ECUC-QUERY-EXPRESSION")
            self.writeARObject(expr_element, expr)
            self.setChildElementOptionalRefType(expr_element, "CONFIG-ELEMENT-DEF-GLOBAL-REF", expr.getConfigElementDefGlobalRef())
            self.setChildElementOptionalRefType(expr_element, "CONFIG-ELEMENT-DEF-LOCAL-REF", expr.getConfigElementDefLocalRef())

    def writeEcucBooleanParamDef(self, element: ET.Element, param_def: EcucBooleanParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-BOOLEAN-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            self.setChildElementOptionalBooleanValue(child_element, "DEFAULT-VALUE", param_def.getDefaultValue())

    def writeEcucAbstractStringParamDef(self, element: ET.Element, param_def: EcucAbstractStringParamDef):
        self.writeARObject(element, param_def)
        self.setChildElementOptionalLiteral(element, "DEFAULT-VALUE", param_def.getDefaultValue())
        self.setChildElementOptionalIntegerValue(element, "MAX-LENGTH", cast(Integer, param_def.getMaxLength()))
        self.setChildElementOptionalIntegerValue(element, "MIN-LENGTH", cast(Integer, param_def.getMinLength()))
        self.setChildElementOptionalLiteral(element, "REGULAR-EXPRESSION", param_def.getRegularExpression())

    def writeEcucStringParamDef(self, element: ET.Element, param_def: EcucStringParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-STRING-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            variants_tag = ET.SubElement(child_element, "ECUC-STRING-PARAM-DEF-VARIANTS")
            cond_tag = ET.SubElement(variants_tag, "ECUC-STRING-PARAM-DEF-CONDITIONAL")
            self.writeEcucAbstractStringParamDef(cond_tag, param_def)

    def writeEcucIntegerParamDef(self, element: ET.Element, param_def: EcucIntegerParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-INTEGER-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            self.setChildElementOptionalIntegerValue(child_element, "DEFAULT-VALUE", param_def.getDefaultValue())
            self.setChildElementOptionalIntegerValue(child_element, "MAX", param_def.getMax())
            self.setChildElementOptionalIntegerValue(child_element, "MIN", param_def.getMin())

    def writeEcucFloatParamDef(self, element: ET.Element, param_def: EcucFloatParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-FLOAT-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            self.setChildElementOptionalFloatValue(child_element, "DEFAULT-VALUE", param_def.getDefaultValue())
            self.setChildLimitElement(child_element, "MAX", param_def.getMax())
            self.setChildLimitElement(child_element, "MIN", param_def.getMin())

    def writeEcucEnumerationLiteralDef(self, element: ET.Element, literal: EcucEnumerationLiteralDef):
        if literal is not None:
            child_element = ET.SubElement(element, "ECUC-ENUMERATION-LITERAL-DEF")
            self.writeIdentifiable(child_element, literal)
            self.writeEcucConditionSpecification(child_element, literal.getEcucCond())
            self.setChildElementOptionalLiteral(child_element, "ORIGIN", literal.getOrigin())

    def writeEcucEnumerationParamDefLiterals(self, element: ET.Element, param_def: EcucEnumerationParamDef):
        literals = param_def.getLiterals()
        if len(literals) > 0:
            child_element = ET.SubElement(element, "LITERALS")
            for literal in literals:
                if isinstance(literal, EcucEnumerationLiteralDef):
                    self.writeEcucEnumerationLiteralDef(child_element, literal)
                else:
                    self.notImplemented("Unsupported EnumerationLiteral <%s>" % type(literal))

    def writeEcucEnumerationParamDef(self, element: ET.Element, param_def: EcucEnumerationParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-ENUMERATION-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            self.setChildElementOptionalLiteral(child_element, "DEFAULT-VALUE", param_def.getDefaultValue())
            self.writeEcucEnumerationParamDefLiterals(child_element, param_def)

    def writeEcucFunctionNameDef(self, element: ET.Element, param_def: EcucFunctionNameDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-FUNCTION-NAME-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            variants_tag = ET.SubElement(child_element, "ECUC-FUNCTION-NAME-DEF-VARIANTS")
            cond_tag = ET.SubElement(variants_tag, "ECUC-FUNCTION-NAME-DEF-CONDITIONAL")
            self.writeEcucAbstractStringParamDef(cond_tag, param_def)

    def writeEcucMultilineStringParamDef(self, element: ET.Element, param_def: EcucMultilineStringParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-MULTILINE-STRING-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            variants_tag = ET.SubElement(child_element, "ECUC-MULTILINE-STRING-PARAM-DEF-VARIANTS")
            cond_tag = ET.SubElement(variants_tag, "ECUC-MULTILINE-STRING-PARAM-DEF-CONDITIONAL")
            self.writeEcucAbstractStringParamDef(cond_tag, param_def)

    def writeEcucLinkerSymbolDef(self, element: ET.Element, param_def: EcucLinkerSymbolDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-LINKER-SYMBOL-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            variants_tag = ET.SubElement(child_element, "ECUC-LINKER-SYMBOL-DEF-VARIANTS")
            cond_tag = ET.SubElement(variants_tag, "ECUC-LINKER-SYMBOL-DEF-CONDITIONAL")
            self.writeEcucAbstractStringParamDef(cond_tag, param_def)

    def writeEcucContainerDefParameters(self, element: ET.Element, container_def: EcucParamConfContainerDef):
        parameters = container_def.getParameters()
        if len(parameters) > 0:
            child_element = ET.SubElement(element, "PARAMETERS")
            for parameter in parameters:
                if isinstance(parameter, EcucBooleanParamDef):
                    self.writeEcucBooleanParamDef(child_element, parameter)
                elif isinstance(parameter, EcucAddInfoParamDef):
                    self.writeEcucAddInfoParamDef(child_element, parameter)
                elif isinstance(parameter, EcucStringParamDef):
                    self.writeEcucStringParamDef(child_element, parameter)
                elif isinstance(parameter, EcucIntegerParamDef):
                    self.writeEcucIntegerParamDef(child_element, parameter)
                elif isinstance(parameter, EcucFloatParamDef):
                    self.writeEcucFloatParamDef(child_element, parameter)
                elif isinstance(parameter, EcucEnumerationParamDef):
                    self.writeEcucEnumerationParamDef(child_element, parameter)
                elif isinstance(parameter, EcucFunctionNameDef):
                    self.writeEcucFunctionNameDef(child_element, parameter)
                elif isinstance(parameter, EcucMultilineStringParamDef):
                    self.writeEcucMultilineStringParamDef(child_element, parameter)
                elif isinstance(parameter, EcucLinkerSymbolDef):
                    self.writeEcucLinkerSymbolDef(child_element, parameter)
                else:
                    self.notImplemented("Unsupported Parameter <%s>" % type(parameter))

    def writeEcucContainerDef(self, element: ET.Element, container_def: EcucContainerDef):
        self.writeEcucDefinitionElement(element, container_def)
        self.setEcucDestinationUriRefs(element, container_def.getDestinationUriRefs())
        self.setEcucMultiplicityConfigClasses(element, container_def.getMultiplicityConfigClasses())
        self.setChildElementOptionalString(element, "ORIGIN", container_def.getOrigin())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-CHANGEABLE", container_def.getPostBuildChangeable())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", container_def.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", container_def.getRequiresIndex())

    def writeEcucAbstractReferenceDef(self, element: ET.Element, reference: EcucAbstractReferenceDef):
        self.writeEcucCommonAttributes(element, reference)
        self.setChildElementOptionalBooleanValue(element, "WITH-AUTO", reference.getWithAuto())

    def writeEcucAbstractExternalReferenceDef(self, element: ET.Element, reference: EcucAbstractExternalReferenceDef):
        self.writeEcucAbstractReferenceDef(element, reference)

    def writeEcucSymbolicNameReferenceDef(self, element: ET.Element, reference: EcucSymbolicNameReferenceDef):
        if reference is not None:
            child_element = ET.SubElement(element, "ECUC-SYMBOLIC-NAME-REFERENCE-DEF")
            self.writeEcucAbstractInternalReferenceDef(child_element, reference)
            self.setChildElementOptionalRefType(child_element, "DESTINATION-REF", reference.getDestinationRef())

    def writeEcucReferenceDef(self, element: ET.Element, reference: EcucReferenceDef):
        if reference is not None:
            child_element = ET.SubElement(element, "ECUC-REFERENCE-DEF")
            self.writeEcucAbstractInternalReferenceDef(child_element, reference)
            self.setChildElementOptionalRefType(child_element, "DESTINATION-REF", reference.getDestinationRef())

    def writeEcucChoiceReferenceDef(self, element: ET.Element, reference: EcucChoiceReferenceDef):
        if reference is not None:
            child_element = ET.SubElement(element, "ECUC-CHOICE-REFERENCE-DEF")
            self.writeEcucAbstractInternalReferenceDef(child_element, reference)
            destination_refs = reference.getDestinationRefs()
            if len(destination_refs) > 0:
                refs_element = ET.SubElement(child_element, "DESTINATION-REFS")
                for destination_ref in destination_refs:
                    self.setChildElementOptionalRefType(refs_element, "DESTINATION-REF", destination_ref)

    def writeEcucInstanceReferenceDef(self, element: ET.Element, reference: EcucInstanceReferenceDef):
        if reference is not None:
            child_element = ET.SubElement(element, "ECUC-INSTANCE-REFERENCE-DEF")
            self.writeEcucAbstractExternalReferenceDef(child_element, reference)
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-CONTEXT", reference.getDestinationContext())
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-TYPE", reference.getDestinationType())

    def writeEcucForeignReferenceDef(self, element: ET.Element, reference: EcucForeignReferenceDef):
        if reference is not None:
            child_element = ET.SubElement(element, "ECUC-FOREIGN-REFERENCE-DEF")
            self.writeEcucAbstractExternalReferenceDef(child_element, reference)
            self.setChildElementOptionalLiteral(child_element, "DESTINATION-TYPE", reference.getDestinationType())

    def writeEcucContainerDefReferences(self, element: ET.Element, container_def: EcucParamConfContainerDef):
        references = container_def.getReferences()
        if len(references) > 0:
            child_element = ET.SubElement(element, "REFERENCES")
            for reference in references:
                if isinstance(reference, EcucSymbolicNameReferenceDef):
                    self.writeEcucSymbolicNameReferenceDef(child_element, reference)
                elif isinstance(reference, EcucReferenceDef):
                    self.writeEcucReferenceDef(child_element, reference)
                elif isinstance(reference, EcucUriReferenceDef):
                    self.writeEcucUriReferenceDef(child_element, reference)
                elif isinstance(reference, EcucChoiceReferenceDef):
                    self.writeEcucChoiceReferenceDef(child_element, reference)
                elif isinstance(reference, EcucInstanceReferenceDef):
                    self.writeEcucInstanceReferenceDef(child_element, reference)
                elif isinstance(reference, EcucForeignReferenceDef):
                    self.writeEcucForeignReferenceDef(child_element, reference)
                else:
                    self.notImplemented("Unsupported Reference <%s>" % type(reference))

    def writeEcucContainerDefSubContainers(self, element: ET.Element, container_def: EcucParamConfContainerDef):
        sub_containers = container_def.getSubContainers()
        if len(sub_containers) > 0:
            child_element = ET.SubElement(element, "SUB-CONTAINERS")
            for sub_container in sub_containers:
                if isinstance(sub_container, EcucParamConfContainerDef):
                    self.writeEcucParamConfContainerDef(child_element, sub_container)
                elif isinstance(sub_container, EcucChoiceContainerDef):
                    self.writeEcucChoiceContainerDef(child_element, sub_container)
                else:
                    self.notImplemented("Unsupported SubContainer <%s>" % type(sub_container))

    def writeEcucParamConfContainerDef(self, element: ET.Element, container_def: EcucParamConfContainerDef):
        if container_def is not None:
            child_element = ET.SubElement(element, "ECUC-PARAM-CONF-CONTAINER-DEF")
            self.writeEcucContainerDef(child_element, container_def)
            self.setChildElementOptionalBooleanValue(child_element, "MULTIPLE-CONFIGURATION-CONTAINER", container_def.getMultipleConfigurationContainer())
            self.writeEcucContainerDefParameters(child_element, container_def)
            self.writeEcucContainerDefReferences(child_element, container_def)
            self.writeEcucContainerDefSubContainers(child_element, container_def)

    def writeEcucChoiceContainerDefChoices(self, element: ET.Element, container_def: EcucChoiceContainerDef):
        choices = container_def.getChoices()
        if len(choices) > 0:
            child_element = ET.SubElement(element, "CHOICES")
            for choice in choices:
                if isinstance(choice, EcucParamConfContainerDef):
                    self.writeEcucParamConfContainerDef(child_element, choice)
                else:
                    self.notImplemented("Unsupported Choice <%s>" % type(choice))

    def writeEcucChoiceContainerDef(self, element: ET.Element, container_def: EcucChoiceContainerDef):
        if container_def is not None:
            child_element = ET.SubElement(element, "ECUC-CHOICE-CONTAINER-DEF")
            self.writeEcucContainerDef(child_element, container_def)
            self.writeEcucChoiceContainerDefChoices(child_element, container_def)

    def writeEcucModuleDefContainers(self, element: ET.Element, module_def: EcucModuleDef):
        container_defs = module_def.getContainers()
        if len(container_defs) > 0:
            child_element = ET.SubElement(element, "CONTAINERS")
            for container_def in container_defs:
                if isinstance(container_def, EcucParamConfContainerDef):
                    self.writeEcucParamConfContainerDef(child_element, container_def)
                elif isinstance(container_def, EcucChoiceContainerDef):
                    self.writeEcucChoiceContainerDef(child_element, container_def)
                else:
                    self.notImplemented("Unsupported Container <%s>" % type(container_def))

    def writeEcucModuleDef(self, element: ET.Element, module_def: EcucModuleDef):
        if module_def is not None:
            self.logger.debug("Write EcucModuleDef <%s>" % module_def.getShortName())
            child_element = ET.SubElement(element, "ECUC-MODULE-DEF")
            self.writeEcucDefinitionElement(child_element, module_def)
            self.setChildElementOptionalCIdentifier(child_element, "API-SERVICE-PREFIX", module_def.getApiServicePrefix())
            self.setChildElementOptionalBooleanValue(child_element, "POST-BUILD-VARIANT-SUPPORT", module_def.getPostBuildVariantSupport())
            self.setChildElementOptionalRefType(child_element, "REFINED-MODULE-DEF-REF", module_def.getRefinedModuleDefRef())
            self.writeEcucModuleDefSupportedConfigVariants(child_element, module_def)
            self.writeEcucModuleDefContainers(child_element, module_def)

    def writeEcucDefinitionCollectionModuleRefs(self, element: ET.Element, collection: EcucDefinitionCollection):
        module_refs = collection.getModuleRefs()
        if len(module_refs) > 0:
            child_element = ET.SubElement(element, "MODULE-REFS")
            for module_ref in module_refs:
                self.setChildElementOptionalRefType(child_element, "MODULE-REF", module_ref)

    def writeEcucDefinitionCollection(self, element: ET.Element, collection: EcucDefinitionCollection):
        if collection is not None:
            self.logger.debug("Write EcucDefinitionCollection <%s>" % collection.getShortName())
            child_element = ET.SubElement(element, "ECUC-DEFINITION-COLLECTION")
            self.writeARElement(child_element, cast(ARElement, collection))
            self.writeEcucDefinitionCollectionModuleRefs(child_element, collection)

    def writeEthernetCluster(self, element: ET.Element, cluster: EthernetCluster):
        self.logger.debug("Set EthernetCluster %s" % cluster.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-CLUSTER")
        self.writeIdentifiable(child_element, cluster)

        child_element = ET.SubElement(child_element, "ETHERNET-CLUSTER-VARIANTS")
        child_element = ET.SubElement(child_element, "ETHERNET-CLUSTER-CONDITIONAL")
        self.writeCommunicationCluster(child_element, cluster)
        self.writeEthernetClusterCouplingPortConnections(child_element, cluster)
        self.setChildElementOptionalTimeValue(child_element, "COUPLING-PORT-STARTUP-ACTIVE-TIME", cluster.getCouplingPortStartupActiveTime())
        self.setChildElementOptionalTimeValue(child_element, "COUPLING-PORT-SWITCHOFF-DELAY", cluster.getCouplingPortSwitchoffDelay())
        self.writeEthernetClusterMacMulticastGroups(child_element, cluster)

    def writeCanFrame(self, element: ET.Element, frame: CanFrame):
        self.logger.debug("Write CanFrame %s" % frame.getShortName())
        child_element = ET.SubElement(element, "CAN-FRAME")
        self.writeFrame(child_element, frame)

    def writeCommConnectorPort(self, element: ET.Element, port: CommConnectorPort):
        # VARIATION-POINT is emitted after the COMM-CONNECTOR-PORT group attributes
        # (xml.sequenceOffset="10000" in AUTOSAR_00052.xsd group COMM-CONNECTOR-PORT).
        self.writeIdentifiable(element, port, write_variation_point=False)
        self.setChildElementOptionalLiteral(element, "COMMUNICATION-DIRECTION", port.getCommunicationDirection())
        self.writeVariationPointCapable(element, port)

    def writeFramePort(self, element: ET.Element, port: FramePort):
        child_element = ET.SubElement(element, "FRAME-PORT")
        self.writeCommConnectorPort(child_element, port)

    def writeIPduPort(self, element: ET.Element, port: IPduPort):
        child_element = ET.SubElement(element, "I-PDU-PORT")
        self.writeCommConnectorPort(child_element, port)
        self.setChildElementOptionalLiteral(child_element, "I-PDU-SIGNAL-PROCESSING", port.getIPduSignalProcessing())
        self.setChildElementOptionalBooleanValue(child_element, "RX-SECURITY-VERIFICATION", port.getRxSecurityVerification())
        self.setChildElementOptionalTimeValue(child_element, "TIMESTAMP-RX-ACCEPTANCE-WINDOW", port.getTimestampRxAcceptanceWindow())
        self.setChildElementOptionalBooleanValue(child_element, "USE-AUTH-DATA-FRESHNESS", port.getUseAuthDataFreshness())

    def writeISignalPort(self, element: ET.Element, port: ISignalPort):
        child_element = ET.SubElement(element, "I-SIGNAL-PORT")
        self.writeCommConnectorPort(child_element, port)
        self.setDataFilter(child_element, "DATA-FILTER", port.getDataFilter())
        self.setChildElementOptionalRefType(child_element, "DDS-QOS-PROFILE-REF", port.getDdsQosProfileRef())
        self.setChildElementOptionalTimeValue(child_element, "FIRST-TIMEOUT", port.getFirstTimeout())
        self.setChildElementOptionalLiteral(child_element, "HANDLE-INVALID", port.getHandleInvalid())
        self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", port.getTimeout())

    def writeCommunicationConnectorEcuCommPortInstances(self, element: ET.Element, connector: CommunicationConnector):
        self.logger.debug("write EcuCommPortInstances of CommunicationConnector %s" % connector.getShortName())
        ports = connector.getEcuCommPortInstances()
        if len(ports) > 0:
            instances_tag = ET.SubElement(element, "ECU-COMM-PORT-INSTANCES")
            for port in ports:
                if isinstance(port, FramePort):
                    self.writeFramePort(instances_tag, port)
                elif isinstance(port, IPduPort):
                    self.writeIPduPort(instances_tag, port)
                elif isinstance(port, ISignalPort):
                    self.writeISignalPort(instances_tag, port)
                else:
                    self.notImplemented("Unsupported CommConnectorPort <%s>" % type(port))

    def writeCommunicationController(self, element: ET.Element, controller: CommunicationController):
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-BY-CONTROLLER-SUPPORTED", controller.getWakeUpByControllerSupported())

    def setCanControllerFdConfiguration(self, element: ET.Element, key: str, configuration: Optional[CanControllerFdConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, configuration)
            self.setChildElementOptionalPositiveInteger(child_element, "PADDING-VALUE", configuration.getPaddingValue())
            self.setChildElementOptionalPositiveInteger(child_element, "PROP-SEG", configuration.getPropSeg())
            self.setChildElementOptionalPositiveInteger(child_element, "SSP-OFFSET", configuration.getSspOffset())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-JUMP-WIDTH", configuration.getSyncJumpWidth())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-1", configuration.getTimeSeg1())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-2", configuration.getTimeSeg2())
            self.setChildElementOptionalBooleanValue(child_element, "TX-BIT-RATE-SWITCH", configuration.getTxBitRateSwitch())

    def setFlexrayFifoRange(self, element: ET.Element, key: str, fifo_range: FlexrayFifoRange):
        if fifo_range is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, fifo_range)
            self.setChildElementOptionalIntegerValue(child_element, "RANGE-MAX", fifo_range.getRangeMax())
            self.setChildElementOptionalIntegerValue(child_element, "RANGE-MIN", fifo_range.getRangeMin())

    def setFlexrayFifoConfiguration(self, element: ET.Element, key: str, configuration: FlexrayFifoConfiguration):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, configuration)
            self.setChildElementOptionalBooleanValue(child_element, "ADMIT-WITHOUT-MESSAGE-ID", configuration.getAdmitWithoutMessageId())
            self.setChildElementOptionalIntegerValue(child_element, "BASE-CYCLE", configuration.getBaseCycle())
            self.setChildElementOptionalRefType(child_element, "CHANNEL-REF", configuration.getChannelRef())
            self.setChildElementOptionalIntegerValue(child_element, "CYCLE-REPETITION", configuration.getCycleRepetition())
            self.setChildElementOptionalIntegerValue(child_element, "FIFO-DEPTH", configuration.getFifoDepth())
            fifo_ranges = configuration.getFlexrayFifoRanges()
            if len(fifo_ranges) > 0:
                ranges_element = ET.SubElement(child_element, "FIFO-RANGES")
                for fifo_range in fifo_ranges:
                    self.setFlexrayFifoRange(ranges_element, "FLEXRAY-FIFO-RANGE", fifo_range)
            self.setChildElementOptionalIntegerValue(child_element, "MSG-ID-MASK", configuration.getMsgIdMask())
            self.setChildElementOptionalIntegerValue(child_element, "MSG-ID-MATCH", configuration.getMsgIdMatch())

    def setCanControllerFdConfigurationRequirements(self, element: ET.Element, key: str, requirements: Optional[CanControllerFdConfigurationRequirements]):
        if requirements is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, requirements)
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-TIME-QUANTA-PER-BIT", requirements.getMaxNumberOfTimeQuantaPerBit())  # noqa E501
            self.setChildElementOptionalFloatValue(child_element, "MAX-SAMPLE-POINT", requirements.getMaxSamplePoint())
            self.setChildElementOptionalFloatValue(child_element, "MAX-SYNC-JUMP-WIDTH", requirements.getMaxSyncJumpWidth())
            self.setChildElementOptionalTimeValue(child_element, "MAX-TRCV-DELAY-COMPENSATION-OFFSET", requirements.getMaxTrcvDelayCompensationOffset())  # noqa E501
            self.setChildElementOptionalIntegerValue(child_element, "MIN-NUMBER-OF-TIME-QUANTA-PER-BIT", requirements.getMinNumberOfTimeQuantaPerBit())  # noqa E501
            self.setChildElementOptionalFloatValue(child_element, "MIN-SAMPLE-POINT", requirements.getMinSamplePoint())
            self.setChildElementOptionalFloatValue(child_element, "MIN-SYNC-JUMP-WIDTH", requirements.getMinSyncJumpWidth())
            self.setChildElementOptionalTimeValue(child_element, "MIN-TRCV-DELAY-COMPENSATION-OFFSET", requirements.getMinTrcvDelayCompensationOffset())  # noqa E501
            self.setChildElementOptionalPositiveInteger(child_element, "PADDING-VALUE", cast(Integer, requirements.getPaddingValue()))
            self.setChildElementOptionalBooleanValue(child_element, "TX-BIT-RATE-SWITCH", requirements.getTxBitRateSwitch())

    def setCanControllerXlConfiguration(self, element: ET.Element, key: str, configuration: Optional[CanControllerXlConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, configuration)
            self.setChildElementOptionalBooleanValue(child_element, "ERROR-SIGNALING-ENABLED", configuration.getErrorSignalingEnabled())
            self.setChildElementOptionalPositiveInteger(child_element, "PROP-SEG", configuration.getPropSeg())
            self.setChildElementOptionalPositiveInteger(child_element, "PWM-L", configuration.getPwmL())
            self.setChildElementOptionalPositiveInteger(child_element, "PWM-O", configuration.getPwmO())
            self.setChildElementOptionalPositiveInteger(child_element, "PWM-S", configuration.getPwmS())
            self.setChildElementOptionalPositiveInteger(child_element, "SSP-OFFSET", configuration.getSspOffset())
            self.setChildElementOptionalPositiveInteger(child_element, "SYNC-JUMP-WIDTH", configuration.getSyncJumpWidth())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-1", configuration.getTimeSeg1())
            self.setChildElementOptionalPositiveInteger(child_element, "TIME-SEG-2", configuration.getTimeSeg2())
            self.setChildElementOptionalBooleanValue(child_element, "TRCV-PWM-MODE-ENABLED", configuration.getTrcvPwmModeEnabled())

    def setCanControllerXlConfigurationRequirements(self, element: ET.Element, key: str, requirements: Optional[CanControllerXlConfigurationRequirements]):
        if requirements is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, requirements)
            self.setChildElementOptionalBooleanValue(child_element, "ERROR-SIGNALING-ENABLED", requirements.getErrorSignalingEnabled())
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-TIME-QUANTA-PER-BIT", requirements.getMaxNumberOfTimeQuantaPerBit())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-PWM-L", requirements.getMaxPwmL())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-PWM-O", requirements.getMaxPwmO())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-PWM-S", requirements.getMaxPwmS())
            self.setChildElementOptionalFloatValue(child_element, "MAX-SAMPLE-POINT", requirements.getMaxSamplePoint())
            self.setChildElementOptionalFloatValue(child_element, "MAX-SYNC-JUMP-WIDTH", requirements.getMaxSyncJumpWidth())
            self.setChildElementOptionalTimeValue(child_element, "MAX-TRCV-DELAY-COMPENSATION-OFFSET", requirements.getMaxTrcvDelayCompensationOffset())
            self.setChildElementOptionalIntegerValue(child_element, "MIN-NUMBER-OF-TIME-QUANTA-PER-BIT", requirements.getMinNumberOfTimeQuantaPerBit())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-PWM-L", requirements.getMinPwmL())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-PWM-O", requirements.getMinPwmO())
            self.setChildElementOptionalPositiveInteger(child_element, "MIN-PWM-S", requirements.getMinPwmS())
            self.setChildElementOptionalFloatValue(child_element, "MIN-SAMPLE-POINT", requirements.getMinSamplePoint())
            self.setChildElementOptionalFloatValue(child_element, "MIN-SYNC-JUMP-WIDTH", requirements.getMinSyncJumpWidth())
            self.setChildElementOptionalTimeValue(child_element, "MIN-TRCV-DELAY-COMPENSATION-OFFSET", requirements.getMinTrcvDelayCompensationOffset())
            self.setChildElementOptionalBooleanValue(child_element, "TRCV-PWM-MODE-ENABLED", requirements.getTrcvPwmModeEnabled())

    def writeAbstractCanCommunicationControllerAttributes(self, element: ET.Element, attributes: AbstractCanCommunicationControllerAttributes):
        self.writeARObject(element, attributes)
        self.setCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-ATTRIBUTES", attributes.getCanControllerFdAttributes())
        self.setCanControllerFdConfigurationRequirements(element, "CAN-CONTROLLER-FD-REQUIREMENTS", attributes.getCanControllerFdRequirements())
        self.setCanControllerXlConfiguration(element, "CAN-CONTROLLER-XL-ATTRIBUTES", attributes.getCanControllerXlAttributes())
        self.setCanControllerXlConfigurationRequirements(element, "CAN-CONTROLLER-XL-REQUIREMENTS", attributes.getCanControllerXlRequirements())

    def writeCanControllerConfigurationRequirements(self, element: ET.Element, requirements: CanControllerConfigurationRequirements):
        if requirements is not None:
            child_element = ET.SubElement(element, "CAN-CONTROLLER-CONFIGURATION-REQUIREMENTS")
            self.writeAbstractCanCommunicationControllerAttributes(child_element, requirements)
            self.setChildElementOptionalIntegerValue(child_element, "MAX-NUMBER-OF-TIME-QUANTA-PER-BIT", requirements.getMaxNumberOfTimeQuantaPerBit())  # noqa E501
            self.setChildElementOptionalFloatValue(child_element, "MAX-SAMPLE-POINT", requirements.getMaxSamplePoint())
            self.setChildElementOptionalFloatValue(child_element, "MAX-SYNC-JUMP-WIDTH", requirements.getMaxSyncJumpWidth())
            self.setChildElementOptionalIntegerValue(child_element, "MIN-NUMBER-OF-TIME-QUANTA-PER-BIT", requirements.getMinNumberOfTimeQuantaPerBit())  # noqa E501
            self.setChildElementOptionalFloatValue(child_element, "MIN-SAMPLE-POINT", requirements.getMinSamplePoint())
            self.setChildElementOptionalFloatValue(child_element, "MIN-SYNC-JUMP-WIDTH", requirements.getMinSyncJumpWidth())

    def writeAbstractCanCommunicationControllerCanControllerAttributes(self, element: ET.Element, controller: AbstractCanCommunicationController):
        attributes = controller.getCanControllerAttributes()
        if attributes is not None:
            child_element = ET.SubElement(element, "CAN-CONTROLLER-ATTRIBUTES")
            if isinstance(attributes, CanControllerConfigurationRequirements):
                self.writeCanControllerConfigurationRequirements(child_element, attributes)
            elif isinstance(attributes, CanControllerConfiguration):
                config_element = ET.SubElement(child_element, "CAN-CONTROLLER-CONFIGURATION")
                self.writeCanControllerConfiguration(config_element, attributes)
            else:
                self.notImplemented("Unsupported CanControllerAttributes <%s>" % type(attributes))

    def writeAbstractCanCommunicationController(self, element: ET.Element, controller: AbstractCanCommunicationController):
        self.writeCommunicationController(element, controller)
        self.writeAbstractCanCommunicationControllerCanControllerAttributes(element, controller)

    def writeCanCommunicationController(self, element: ET.Element, controller: CanCommunicationController):
        child_element = ET.SubElement(element, "CAN-COMMUNICATION-CONTROLLER")
        self.logger.debug("Write CanCommunicationController %s" % controller.getShortName())
        self.writeIdentifiable(child_element, controller)
        variants_tag = ET.SubElement(child_element, "CAN-COMMUNICATION-CONTROLLER-VARIANTS")
        cond_tag = ET.SubElement(variants_tag, "CAN-COMMUNICATION-CONTROLLER-CONDITIONAL")
        self.writeAbstractCanCommunicationController(cond_tag, controller)

    def writeTtcanCommunicationController(self, element: ET.Element, controller: TtcanCommunicationController):
        child_element = ET.SubElement(element, "TTCAN-COMMUNICATION-CONTROLLER")
        self.logger.debug("Write TtcanCommunicationController %s" % controller.getShortName())
        self.writeIdentifiable(child_element, controller)
        variants_tag = ET.SubElement(child_element, "TTCAN-COMMUNICATION-CONTROLLER-VARIANTS")
        cond_tag = ET.SubElement(variants_tag, "TTCAN-COMMUNICATION-CONTROLLER-CONDITIONAL")
        self.writeAbstractCanCommunicationController(cond_tag, controller)
        self.setChildElementOptionalIntegerValue(cond_tag, "APPL-WATCHDOG-LIMIT", cast(Integer, controller.getApplWatchdogLimit()))
        self.setChildElementOptionalIntegerValue(cond_tag, "EXPECTED-TX-TRIGGER", cast(Integer, controller.getExpectedTxTrigger()))
        self.setChildElementOptionalBooleanValue(cond_tag, "EXTERNAL-CLOCK-SYNCHRONISATION", controller.getExternalClockSynchronisation())
        self.setChildElementOptionalIntegerValue(cond_tag, "INITIAL-REF-OFFSET", cast(Integer, controller.getInitialRefOffset()))
        self.setChildElementOptionalBooleanValue(cond_tag, "MASTER", controller.getMaster())
        self.setChildElementOptionalIntegerValue(cond_tag, "TIME-MASTER-PRIORITY", cast(Integer, controller.getTimeMasterPriority()))
        self.setChildElementOptionalIntegerValue(cond_tag, "TIME-TRIGGERED-CAN-LEVEL", cast(Integer, controller.getTimeTriggeredCanLevel()))
        self.setChildElementOptionalIntegerValue(cond_tag, "TX-ENABLE-WINDOW-LENGTH", cast(Integer, controller.getTxEnableWindowLength()))

    def writeEthernetCommunicationController(self, element: ET.Element, controller: EthernetCommunicationController):
        child_element = ET.SubElement(element, "ETHERNET-COMMUNICATION-CONTROLLER")
        self.logger.debug("Write EthernetCommunicationController %s" % controller.getShortName())
        self.writeIdentifiable(child_element, controller)
        variants_tag = ET.SubElement(child_element, "ETHERNET-COMMUNICATION-CONTROLLER-VARIANTS")
        cond_tag = ET.SubElement(variants_tag, "ETHERNET-COMMUNICATION-CONTROLLER-CONDITIONAL")
        self.writeCommunicationController(cond_tag, controller)
        self.setChildElementOptionalRefType(cond_tag, "CAN-XL-CONFIG-REF", controller.getCanXlConfigRef())
        self.writeEthernetCommunicationControllerCouplingPorts(cond_tag, controller)
        self.setChildElementOptionalLiteral(cond_tag, "MAC-LAYER-TYPE", controller.getMacLayerType())
        self.setChildElementOptionalMacAddressString(cond_tag, "MAC-UNICAST-ADDRESS", controller.getMacUnicastAddress())
        self.setChildElementOptionalIntegerValue(cond_tag, "MAXIMUM-RECEIVE-BUFFER-LENGTH", controller.getMaximumReceiveBufferLength())
        self.setChildElementOptionalIntegerValue(cond_tag, "MAXIMUM-TRANSMIT-BUFFER-LENGTH", controller.getMaximumTransmitBufferLength())
        self.setChildElementOptionalBooleanValue(cond_tag, "SLAVE-ACT-AS-PASSIVE-COMMUNICATION-SLAVE", controller.getSlaveActAsPassiveCommunicationSlave())
        self.setChildElementOptionalTimeValue(cond_tag, "SLAVE-QUALIFIED-UNEXPECTED-LINK-DOWN-TIME", controller.getSlaveQualifiedUnexpectedLinkDownTime())

    def writeEcuInstanceCommControllers(self, element: ET.Element, instance: EcuInstance):
        controllers = instance.getCommControllers()
        if len(controllers) > 0:
            child_element = ET.SubElement(element, "COMM-CONTROLLERS")
            for controller in controllers:
                if isinstance(controller, CanCommunicationController):
                    self.writeCanCommunicationController(child_element, controller)
                elif isinstance(controller, EthernetCommunicationController):
                    self.writeEthernetCommunicationController(child_element, controller)
                elif isinstance(controller, LinMaster):
                    self.writeLinMaster(child_element, controller)
                elif isinstance(controller, LinSlave):
                    self.writeLinSlave(child_element, controller)
                elif isinstance(controller, FlexrayCommunicationController):
                    self.writeFlexrayCommunicationController(child_element, controller)
                elif isinstance(controller, TtcanCommunicationController):
                    self.writeTtcanCommunicationController(child_element, controller)
                elif isinstance(controller, UserDefinedCommunicationController):
                    self.writeUserDefinedCommunicationController(child_element, controller)
                else:
                    self.notImplemented("Unsupported Communication Controller <%s>" % type(controller))

    def writeCommunicationConnector(self, element: ET.Element, connector: CommunicationConnector):
        self.writeIdentifiable(element, connector)
        self.setChildElementOptionalRefType(element, "COMM-CONTROLLER-REF", connector.getCommControllerRef())
        self.setChildElementOptionalBooleanValue(element, "CREATE-ECU-WAKEUP-SOURCE", connector.getCreateEcuWakeupSource())
        self.setChildElementOptionalBooleanValue(element, "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", connector.getDynamicPncToChannelMappingEnabled())
        self.writeCommunicationConnectorEcuCommPortInstances(element, connector)
        masks = connector.getPncFilterArrayMasks()
        if len(masks) > 0:
            masks_tag = ET.SubElement(element, "PNC-FILTER-ARRAY-MASKS")
            for mask in masks:
                self.setChildElementOptionalPositiveInteger(masks_tag, "PNC-FILTER-ARRAY-MASK", cast(Integer, mask))
        self.setChildElementOptionalLiteral(element, "PNC-GATEWAY-TYPE", connector.getPncGatewayType())

    def writeCanCommunicationConnector(self, element: ET.Element, connector: CanCommunicationConnector):
        self.logger.debug("Write CanCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalPositiveInteger(element, "PNC-WAKEUP-CAN-ID", cast(Integer, connector.getPncWakeupCanId()))
        self.setChildElementOptionalBooleanValue(element, "PNC-WAKEUP-CAN-ID-EXTENDED", connector.getPncWakeupCanIdExtended())
        self.setChildElementOptionalPositiveInteger(element, "PNC-WAKEUP-CAN-ID-MASK", cast(Integer, connector.getPncWakeupCanIdMask()))
        self.setChildElementOptionalPositiveUnlimitedInteger(element, "PNC-WAKEUP-DATA-MASK", connector.getPncWakeupDataMask())
        self.setChildElementOptionalPositiveInteger(element, "PNC-WAKEUP-DLC", cast(Integer, connector.getPncWakeupDlc()))

    def writeTtcanCommunicationConnector(self, element: ET.Element, connector: TtcanCommunicationConnector):
        self.logger.debug("Write TtcanCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)

    def writeUserDefinedCommunicationConnector(self, element: ET.Element, connector: UserDefinedCommunicationConnector):
        self.logger.debug("Write UserDefinedCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)

    def writeEthernetCommunicationConnector(self, element: ET.Element, connector: EthernetCommunicationConnector):
        self.logger.debug("Write EthernetCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalRefType(element, "ETH-IP-PROPS-REF", connector.getEthIpPropsRef())
        self.setChildElementOptionalPositiveInteger(element, "MAXIMUM-TRANSMISSION-UNIT", cast(Integer, connector.getMaximumTransmissionUnit()))
        self.setChildElementOptionalPositiveInteger(element, "NEIGHBOR-CACHE-SIZE", cast(Integer, connector.getNeighborCacheSize()))
        self.setChildElementOptionalBooleanValue(element, "PATH-MTU-ENABLED", connector.getPathMtuEnabled())
        self.setChildElementOptionalTimeValue(element, "PATH-MTU-TIMEOUT", connector.getPathMtuTimeout())

    def writeLinCommunicationConnector(self, element: ET.Element, connector: LinCommunicationConnector):
        self.logger.debug("Write LinCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalIntegerValue(element, "INITIAL-NAD", connector.getInitialNad())
        frames = connector.getLinConfigurableFrames()
        if len(frames) > 0:
            frames_tag = ET.SubElement(element, "LIN-CONFIGURABLE-FRAMES")
            for frame in frames:
                self.setLinConfigurableFrame(frames_tag, "LIN-CONFIGURABLE-FRAME", frame)
        ordered_frames = connector.getLinOrderedConfigurableFrames()
        if len(ordered_frames) > 0:
            ordered_tag = ET.SubElement(element, "LIN-ORDERED-CONFIGURABLE-FRAMES")
            for ordered_frame in ordered_frames:
                self.setLinOrderedConfigurableFrame(ordered_tag, "LIN-ORDERED-CONFIGURABLE-FRAME", ordered_frame)
        self.setChildElementOptionalBooleanValue(element, "SCHEDULE-CHANGE-NEXT-TIME-BASE", connector.getScheduleChangeNextTimeBase())

    def writeFlexrayCommunicationConnector(self, element: ET.Element, connector: FlexrayCommunicationConnector):
        self.logger.debug("Write FlexrayCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalFloatValue(element, "NM-READY-SLEEP-TIME", connector.getNmReadySleepTime())
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-CHANNEL", connector.getWakeUpChannel())

    def writeEcuInstanceConnectors(self, element: ET.Element, instance: EcuInstance):
        connectors = instance.getConnectors()
        if len(connectors) > 0:
            connectors_tag = ET.SubElement(element, "CONNECTORS")
            for connector in connectors:
                if isinstance(connector, CanCommunicationConnector):
                    child_element = ET.SubElement(connectors_tag, "CAN-COMMUNICATION-CONNECTOR")
                    self.writeCanCommunicationConnector(child_element, connector)
                elif isinstance(connector, TtcanCommunicationConnector):
                    child_element = ET.SubElement(connectors_tag, "TTCAN-COMMUNICATION-CONNECTOR")
                    self.writeTtcanCommunicationConnector(child_element, connector)
                elif isinstance(connector, EthernetCommunicationConnector):
                    child_element = ET.SubElement(connectors_tag, "ETHERNET-COMMUNICATION-CONNECTOR")
                    self.writeEthernetCommunicationConnector(child_element, connector)
                elif isinstance(connector, LinCommunicationConnector):
                    child_element = ET.SubElement(connectors_tag, "LIN-COMMUNICATION-CONNECTOR")
                    self.writeLinCommunicationConnector(child_element, connector)
                elif isinstance(connector, FlexrayCommunicationConnector):
                    child_element = ET.SubElement(connectors_tag, "FLEXRAY-COMMUNICATION-CONNECTOR")
                    self.writeFlexrayCommunicationConnector(child_element, connector)
                elif isinstance(connector, UserDefinedCommunicationConnector):
                    child_element = ET.SubElement(connectors_tag, "USER-DEFINED-COMMUNICATION-CONNECTOR")
                    self.writeUserDefinedCommunicationConnector(child_element, connector)
                else:
                    self.notImplemented("Unsupported Communication connector <%s>" % type(connector))

    def writeEcuInstanceAssociatedComIPduGroupRefs(self, element: ET.Element, instance: EcuInstance):
        refs = instance.getAssociatedComIPduGroupRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ASSOCIATED-COM-I-PDU-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "ASSOCIATED-COM-I-PDU-GROUP-REF", ref)

    def writeEcuInstanceAssociatedPdurIPduGroupRefs(self, element: ET.Element, instance: EcuInstance):
        refs = instance.getAssociatedPdurIPduGroupRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "ASSOCIATED-PDUR-I-PDU-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "ASSOCIATED-PDUR-I-PDU-GROUP-REF", ref)

    def writeEcuInstancePartitions(self, element: ET.Element, instance: EcuInstance):
        partitions = instance.getPartitions()
        if len(partitions) > 0:
            child_element = ET.SubElement(element, "PARTITIONS")
            for partition in partitions:
                if isinstance(partition, EcuPartition):
                    self.writeEcuPartition(child_element, partition)
                else:
                    self.notImplemented("Unsupported Partition <%s>" % type(partition))

    def writeEcuPartition(self, element: ET.Element, partition: EcuPartition):
        child_element = ET.SubElement(element, "ECU-PARTITION")
        self.writeIdentifiable(child_element, partition)
        self.setChildElementOptionalBooleanValue(child_element, "EXEC-IN-USER-MODE", partition.getExecInUserMode())

    def writeEcuInstanceClientIdRange(self, element: ET.Element, instance: EcuInstance):
        clientIdRange_value = instance.getClientIdRange()
        if clientIdRange_value is not None:
            self.writeClientIdRange(element, clientIdRange_value)

    def writeEcuInstanceDltConfig(self, element: ET.Element, instance: EcuInstance):
        dltConfig_value = instance.getDltConfig()
        if dltConfig_value is not None:
            self.writeDltConfig(element, dltConfig_value)

    def writeEcuInstanceDoIpConfig(self, element: ET.Element, instance: EcuInstance):
        doIpConfig_value = instance.getDoIpConfig()
        if doIpConfig_value is not None:
            self.writeDoIpConfig(element, doIpConfig_value)

    def writeEcuInstance(self, element: ET.Element, instance: EcuInstance):
        self.logger.debug("EcuInstance %s" % instance.getShortName())
        child_element = ET.SubElement(element, "ECU-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.writeEcuInstanceAssociatedComIPduGroupRefs(child_element, instance)
        self.writeEcuInstanceAssociatedConsumedProvidedServiceInstanceGroupRefs(child_element, instance)
        self.writeEcuInstanceAssociatedPdurIPduGroupRefs(child_element, instance)
        self.setChildElementOptionalBooleanValue(child_element, "CHANNEL-SYNCHRONOUS-WAKEUP", instance.getChannelSynchronousWakeup())
        self.writeEcuInstanceClientIdRange(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-GW-TIME-BASE", instance.getComConfigurationGwTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-RX-TIME-BASE", instance.getComConfigurationRxTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-TX-TIME-BASE", instance.getComConfigurationTxTimeBase())
        self.setChildElementOptionalBooleanValue(child_element, "COM-ENABLE-MDT-FOR-CYCLIC-TRANSMISSION", instance.getComEnableMDTForCyclicTransmission())  # noqa E501
        self.writeEcuInstanceCommControllers(child_element, instance)
        self.writeEcuInstanceConnectors(child_element, instance)
        self.writeEcuInstanceDltConfig(child_element, instance)
        self.writeEcuInstanceDoIpConfig(child_element, instance)
        self.writeEcuInstanceEcuTaskProxyRefs(child_element, instance)
        self.setChildElementOptionalBooleanValue(child_element, "ETH-SWITCH-PORT-GROUP-DERIVATION", instance.getEthSwitchPortGroupDerivation())
        self.writeEcuInstanceFirewallRuleRefs(child_element, instance)
        self.writeEcuInstancePartitions(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "PN-RESET-TIME", instance.getPnResetTime())
        self.setChildElementOptionalBooleanValue(child_element, "PNC-NM-REQUEST", instance.getPncNmRequest())
        self.setChildElementOptionalTimeValue(child_element, "PNC-PREPARE-SLEEP-TIMER", instance.getPncPrepareSleepTimer())
        self.setChildElementOptionalBooleanValue(child_element, "PNC-SYNCHRONOUS-WAKEUP", instance.getPncSynchronousWakeup())
        self.setChildElementOptionalBooleanValue(child_element, "SLEEP-MODE-SUPPORTED", instance.getSleepModeSupported())
        self.setChildElementOptionalRefType(child_element, "TCP-IP-ICMP-PROPS-REF", instance.getTcpIpIcmpPropsRef())
        self.setChildElementOptionalRefType(child_element, "TCP-IP-PROPS-REF", instance.getTcpIpPropsRef())
        self.setChildElementOptionalLiteral(child_element, "V-2-X-SUPPORTED", cast(ARLiteral, instance.getV2xSupported()))
        self.setChildElementOptionalBooleanValue(child_element, "WAKE-UP-OVER-BUS-SUPPORTED", instance.getWakeUpOverBusSupported())

    def writeSystemSignalGroup(self, element: ET.Element, group: SystemSignalGroup):
        self.logger.debug("Write SystemSignalGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL-GROUP")
        self.writeIdentifiable(child_element, group)
        signal_refs = group.getSystemSignalRefs()
        if len(signal_refs) > 0:
            signal_refs_tag = ET.SubElement(child_element, "SYSTEM-SIGNAL-REFS")
            for signal_ref in signal_refs:
                self.setChildElementOptionalRefType(signal_refs_tag, "SYSTEM-SIGNAL-REF", signal_ref)
        self.setChildElementOptionalRefType(child_element, "TRANSFORMING-SYSTEM-SIGNAL-REF", group.getTransformingSystemSignalRef())

    def writeApplicationErrorMapping(self, element: ET.Element, key: str, mapping: ApplicationErrorMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientIdMapping(self, element: ET.Element, key: str, mapping: ClientIdMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeEmptySignalMapping(self, element: ET.Element, key: str, mapping: EmptySignalMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeSequenceCounterMapping(self, element: ET.Element, key: str, mapping: SequenceCounterMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, key: str, mapping: ClientServerToSignalGroupMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeDataMapping(child_element, mapping)
            application_error = mapping.getApplicationError()
            if application_error is not None:
                self.writeApplicationErrorMapping(child_element, "APPLICATION-ERROR", application_error)
            client_id = mapping.getClientID()
            if client_id is not None:
                self.writeClientIdMapping(child_element, "CLIENT-ID", client_id)
            composite_mappings = mapping.getCompositeTypeMappings()
            if len(composite_mappings) > 0:
                wrapper = ET.SubElement(child_element, "COMPOSITE-TYPE-MAPPINGS")
                for type_mapping in composite_mappings:
                    if isinstance(type_mapping, ClientServerArrayTypeMapping):
                        self.writeClientServerArrayTypeMapping(wrapper, "CLIENT-SERVER-ARRAY-TYPE-MAPPING", type_mapping)
                    elif isinstance(type_mapping, ClientServerRecordTypeMapping):
                        self.writeClientServerRecordTypeMapping(wrapper, "CLIENT-SERVER-RECORD-TYPE-MAPPING", type_mapping)
                    else:
                        self.notImplemented("Unsupported CompositeTypeMapping %s" % type(type_mapping))
            empty_signal = mapping.getEmptySignal()
            if empty_signal is not None:
                self.writeEmptySignalMapping(child_element, "EMPTY-SIGNAL", empty_signal)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            primitive_mappings = mapping.getPrimitiveTypeMappings()
            if len(primitive_mappings) > 0:
                wrapper = ET.SubElement(child_element, "PRIMITIVE-TYPE-MAPPINGS")
                for primitive_mapping in primitive_mappings:
                    self.writeClientServerPrimitiveTypeMapping(wrapper, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", primitive_mapping)
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())
            sequence_counter = mapping.getSequenceCounter()
            if sequence_counter is not None:
                self.writeSequenceCounterMapping(child_element, "SEQUENCE-COUNTER", sequence_counter)

    def writeClientServerPrimitiveTypeMapping(self, element: ET.Element, key: str, mapping: ClientServerPrimitiveTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "ARGUMENT-REF", mapping.getArgument())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerCompositeTypeMapping(self, element: ET.Element, mapping: ClientServerCompositeTypeMapping):
        self.writeARObject(element, mapping)
        self.setChildElementOptionalRefType(element, "ARGUMENT-REF", mapping.getArgument())

    def writeClientServerArrayElementMapping(self, element: ET.Element, key: str, mapping: ClientServerArrayElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            complex_type_mapping = mapping.getComplexTypeMapping()
            if complex_type_mapping is not None:
                complex_element = ET.SubElement(child_element, "COMPLEX-TYPE-MAPPING")
                if isinstance(complex_type_mapping, ClientServerArrayTypeMapping):
                    self.writeClientServerArrayTypeMapping(complex_element, "CLIENT-SERVER-ARRAY-TYPE-MAPPING", complex_type_mapping)
                elif isinstance(complex_type_mapping, ClientServerRecordTypeMapping):
                    self.writeClientServerRecordTypeMapping(complex_element, "CLIENT-SERVER-RECORD-TYPE-MAPPING", complex_type_mapping)
                else:
                    self.notImplemented("Unsupported ComplexTypeMapping %s" % type(complex_type_mapping))
            self.setIndexedArrayElement(child_element, "INDEXED-ARRAY-ELEMENT", mapping.getIndexedArrayElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerArrayTypeMapping(self, element: ET.Element, key: str, mapping: ClientServerArrayTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeClientServerCompositeTypeMapping(child_element, mapping)
            array_element_mappings = mapping.getArrayElementMappings()
            if len(array_element_mappings) > 0:
                mappings_tag = ET.SubElement(child_element, "ARRAY-ELEMENT-MAPPINGS")
                for array_element_mapping in array_element_mappings:
                    self.writeClientServerArrayElementMapping(mappings_tag, "CLIENT-SERVER-ARRAY-ELEMENT-MAPPING", array_element_mapping)

    def writeClientServerRecordElementMapping(self, element: ET.Element, key: str, mapping: ClientServerRecordElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-RECORD-ELEMENT-REF", mapping.getApplicationRecordElement())
            complex_type_mapping = mapping.getComplexTypeMapping()
            if complex_type_mapping is not None:
                complex_element = ET.SubElement(child_element, "COMPLEX-TYPE-MAPPING")
                if isinstance(complex_type_mapping, ClientServerArrayTypeMapping):
                    self.writeClientServerArrayTypeMapping(complex_element, "CLIENT-SERVER-ARRAY-TYPE-MAPPING", complex_type_mapping)
                elif isinstance(complex_type_mapping, ClientServerRecordTypeMapping):
                    self.writeClientServerRecordTypeMapping(complex_element, "CLIENT-SERVER-RECORD-TYPE-MAPPING", complex_type_mapping)
                else:
                    self.notImplemented("Unsupported ComplexTypeMapping %s" % type(complex_type_mapping))
            self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-RECORD-ELEMENT-REF", mapping.getImplementationRecordElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeClientServerRecordTypeMapping(self, element: ET.Element, key: str, mapping: ClientServerRecordTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeClientServerCompositeTypeMapping(child_element, mapping)
            record_element_mappings = mapping.getRecordElementMappings()
            if len(record_element_mappings) > 0:
                mappings_tag = ET.SubElement(child_element, "RECORD-ELEMENT-MAPPINGS")
                for record_element_mapping in record_element_mappings:
                    self.writeClientServerRecordElementMapping(mappings_tag, "CLIENT-SERVER-RECORD-ELEMENT-MAPPING", record_element_mapping)

    def writeDataMapping(self, element: ET.Element, mapping: DataMapping):
        self.writeARObject(element, mapping)
        self.setChildElementOptionalLiteral(element, "COMMUNICATION-DIRECTION", mapping.getCommunicationDirection())
        event_group_refs = mapping.getEventGroupRefs()
        if len(event_group_refs) > 0:
            event_group_refs_tag = ET.SubElement(element, "EVENT-GROUP-REFS")
            for event_group_ref in event_group_refs:
                self.setChildElementOptionalRefType(event_group_refs_tag, "EVENT-GROUP-REF", event_group_ref)
        event_handler_refs = mapping.getEventHandlerRefs()
        if len(event_handler_refs) > 0:
            event_handler_refs_tag = ET.SubElement(element, "EVENT-HANDLER-REFS")
            for event_handler_ref in event_handler_refs:
                self.setChildElementOptionalRefType(event_handler_refs_tag, "EVENT-HANDLER-REF", event_handler_ref)
        self.writeDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
        service_instance_refs = mapping.getServiceInstanceRefs()
        if len(service_instance_refs) > 0:
            service_instance_refs_tag = ET.SubElement(element, "SERVICE-INSTANCE-REFS")
            for service_instance_ref in service_instance_refs:
                self.setChildElementOptionalRefType(service_instance_refs_tag, "SERVICE-INSTANCE-REF", service_instance_ref)
        self.writeVariationPoint(element, mapping.getVariationPoint())

    def writeSenderReceiverToSignalMapping(self, element: ET.Element, mapping: SenderReceiverToSignalMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-MAPPING")
        self.writeDataMapping(child_element, mapping)
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
        if senderToSignalTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
        signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
        if signalToReceiverTextTableMapping_value is not None:
            self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeCommonSignalPath(self, element: ET.Element, path: CommonSignalPath):
        child_element = ET.SubElement(element, "COMMON-SIGNAL-PATH")
        self.writeSignalPathConstraint(child_element, path)
        operations = path.getOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(child_element, "OPERATIONS")
            for operation in operations:
                self.writeSwcToSwcOperationArguments(operations_tag, operation)
        signals = path.getSignals()
        if len(signals) > 0:
            signals_tag = ET.SubElement(child_element, "SIGNALS")
            for signal in signals:
                self.writeSwcToSwcSignal(signals_tag, signal)

    def writeForbiddenSignalPath(self, element: ET.Element, path: ForbiddenSignalPath):
        child_element = ET.SubElement(element, "FORBIDDEN-SIGNAL-PATH")
        self.writeSignalPathConstraint(child_element, path)
        operations = path.getOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(child_element, "OPERATIONS")
            for operation in operations:
                self.writeSwcToSwcOperationArguments(operations_tag, operation)
        refs = path.getPhysicalChannelRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "PHYSICAL-CHANNEL-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PHYSICAL-CHANNEL-REF", ref)
        signals = path.getSignals()
        if len(signals) > 0:
            signals_tag = ET.SubElement(child_element, "SIGNALS")
            for signal in signals:
                self.writeSwcToSwcSignal(signals_tag, signal)

    def writePermissibleSignalPath(self, element: ET.Element, path: PermissibleSignalPath):
        child_element = ET.SubElement(element, "PERMISSIBLE-SIGNAL-PATH")
        self.writeSignalPathConstraint(child_element, path)
        operations = path.getOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(child_element, "OPERATIONS")
            for operation in operations:
                self.writeSwcToSwcOperationArguments(operations_tag, operation)
        refs = path.getPhysicalChannelRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "PHYSICAL-CHANNEL-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PHYSICAL-CHANNEL-REF", ref)
        signals = path.getSignals()
        if len(signals) > 0:
            signals_tag = ET.SubElement(child_element, "SIGNALS")
            for signal in signals:
                self.writeSwcToSwcSignal(signals_tag, signal)

    def writeSeparateSignalPath(self, element: ET.Element, path: SeparateSignalPath):
        child_element = ET.SubElement(element, "SEPARATE-SIGNAL-PATH")
        self.writeSignalPathConstraint(child_element, path)
        operations = path.getOperations()
        if len(operations) > 0:
            operations_tag = ET.SubElement(child_element, "OPERATIONS")
            for operation in operations:
                self.writeSwcToSwcOperationArguments(operations_tag, operation)
        signals = path.getSignals()
        if len(signals) > 0:
            signals_tag = ET.SubElement(child_element, "SIGNALS")
            for signal in signals:
                self.writeSwcToSwcSignal(signals_tag, signal)

    def writeSystemMappingSignalPathConstraints(self, element: ET.Element, mapping: SystemMapping):
        constraints = mapping.getSignalPathConstraints()
        if len(constraints) > 0:
            constraints_tag = ET.SubElement(element, "SIGNAL-PATH-CONSTRAINTS")
            for constraint in constraints:
                if isinstance(constraint, CommonSignalPath):
                    self.writeCommonSignalPath(constraints_tag, constraint)
                elif isinstance(constraint, ForbiddenSignalPath):
                    self.writeForbiddenSignalPath(constraints_tag, constraint)
                elif isinstance(constraint, PermissibleSignalPath):
                    self.writePermissibleSignalPath(constraints_tag, constraint)
                elif isinstance(constraint, SeparateSignalPath):
                    self.writeSeparateSignalPath(constraints_tag, constraint)
                else:
                    self.notImplemented("Unsupported SignalPathConstraint %s" % type(constraint))

    def writeSignalPathConstraint(self, element: ET.Element, constraint: SignalPathConstraint):
        self.writeARObject(element, constraint)
        self.writeDocumentationBlock(element, "INTRODUCTION", constraint.getIntroduction())
        self.writeVariationPoint(element, constraint.getVariationPoint())

    def writeSwcToSwcSignal(self, element: ET.Element, signal: SwcToSwcSignal):
        child_element = ET.SubElement(element, "SWC-TO-SWC-SIGNAL")
        self.writeARObject(child_element, signal)
        irefs = signal.getDataElementIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "DATA-ELEMENT-IREFS")
            for iref in irefs:
                self.setVariableDataPrototypeInSystemInstanceRef(irefs_tag, "DATA-ELEMENT-IREF", iref)

    def writeSwcToSwcOperationArguments(self, element: ET.Element, arguments: SwcToSwcOperationArguments):
        child_element = ET.SubElement(element, "SWC-TO-SWC-OPERATION-ARGUMENTS")
        self.writeARObject(child_element, arguments)
        self.setChildElementOptionalLiteral(child_element, "DIRECTION", arguments.getDirection())
        irefs = arguments.getOperationIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "OPERATION-IREFS")
            for iref in irefs:
                self.setOperationInSystemInstanceRef(irefs_tag, "OPERATION-IREF", iref)

    def writeSenderRecCompositeTypeMapping(self, element: ET.Element, mapping: SenderRecCompositeTypeMapping):
        self.writeARObject(element, mapping)

    def writeSenderRecRecordElementMapping(self, element: ET.Element, mapping: SenderRecRecordElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SENDER-REC-RECORD-ELEMENT-MAPPING")
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-RECORD-ELEMENT-REF", mapping.getApplicationRecordElementRef())
            complex_type_mapping = mapping.getComplexTypeMapping()
            if complex_type_mapping is not None:
                complex_element = ET.SubElement(child_element, "COMPLEX-TYPE-MAPPING")
                if isinstance(complex_type_mapping, SenderRecArrayTypeMapping):
                    self.writeSenderRecArrayTypeMapping(complex_element, complex_type_mapping)
                elif isinstance(complex_type_mapping, SenderRecRecordTypeMapping):
                    self.writeSenderRecRecordTypeMapping(complex_element, complex_type_mapping)
                else:
                    self.notImplemented("Unsupported ComplexTypeMapping %s" % type(complex_type_mapping))
            self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-RECORD-ELEMENT-REF", mapping.getImplementationRecordElementRef())
            senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
            if senderToSignalTextTableMapping_value is not None:
                self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
            signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
            if signalToReceiverTextTableMapping_value is not None:
                self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def setIndexedArrayElement(self, element: ET.Element, key: str, indexed: Optional[IndexedArrayElement]):
        if indexed is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, indexed)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-ARRAY-ELEMENT-REF", indexed.getApplicationArrayElementRef())
            self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-ARRAY-ELEMENT-REF", indexed.getImplementationArrayElementRef())
            self.setChildElementOptionalIntegerValue(child_element, "INDEX", indexed.getIndex())

    def writeSenderRecArrayElementMapping(self, element: ET.Element, mapping: SenderRecArrayElementMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SENDER-REC-ARRAY-ELEMENT-MAPPING")
            self.writeARObject(child_element, mapping)
            complex_type_mapping = mapping.getComplexTypeMapping()
            if complex_type_mapping is not None:
                complex_element = ET.SubElement(child_element, "COMPLEX-TYPE-MAPPING")
                if isinstance(complex_type_mapping, SenderRecArrayTypeMapping):
                    self.writeSenderRecArrayTypeMapping(complex_element, complex_type_mapping)
                elif isinstance(complex_type_mapping, SenderRecRecordTypeMapping):
                    self.writeSenderRecRecordTypeMapping(complex_element, complex_type_mapping)
                else:
                    self.notImplemented("Unsupported ComplexTypeMapping %s" % type(complex_type_mapping))
            self.setIndexedArrayElement(child_element, "INDEXED-ARRAY-ELEMENT", mapping.getIndexedArrayElement())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignalRef())

    def writeSenderRecArrayTypeMapping(self, element: ET.Element, mapping: SenderRecArrayTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SENDER-REC-ARRAY-TYPE-MAPPING")
            self.writeSenderRecCompositeTypeMapping(child_element, mapping)
            array_element_mappings = mapping.getArrayElementMappings()
            if len(array_element_mappings) > 0:
                mappings_tag = ET.SubElement(child_element, "ARRAY-ELEMENT-MAPPINGS")
                for array_element_mapping in array_element_mappings:
                    if isinstance(array_element_mapping, SenderRecArrayElementMapping):
                        self.writeSenderRecArrayElementMapping(mappings_tag, array_element_mapping)
                    else:
                        self.notImplemented("Unsupported ArrayElementMapping %s" % type(array_element_mapping))
            senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
            if senderToSignalTextTableMapping_value is not None:
                self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
            signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
            if signalToReceiverTextTableMapping_value is not None:
                self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")

    def writeSenderRecArrayTypeMappingRecordElementMapping(self, element: ET.Element, mapping: SenderRecRecordTypeMapping):
        record_element_mappings = mapping.getRecordElementMappings()
        if len(record_element_mappings) > 0:
            child_element = ET.SubElement(element, "RECORD-ELEMENT-MAPPINGS")
            for record_element_mapping in record_element_mappings:
                if isinstance(record_element_mapping, SenderRecRecordElementMapping):
                    self.writeSenderRecRecordElementMapping(child_element, record_element_mapping)
                else:
                    self.notImplemented("Unsupported RecordElementMapping %s" % type(record_element_mapping))

    def writeSenderRecRecordTypeMapping(self, element: ET.Element, mapping: SenderRecRecordTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SENDER-REC-RECORD-TYPE-MAPPING")
            self.writeSenderRecCompositeTypeMapping(child_element, mapping)
            self.writeSenderRecArrayTypeMappingRecordElementMapping(child_element, mapping)

    def writeSenderReceiverToSignalGroupMappingTypeMapping(self, element: ET.Element, mapping: SenderReceiverToSignalGroupMapping):
        type_mapping = mapping.getTypeMapping()
        if type_mapping is not None:
            child_element = ET.SubElement(element, "TYPE-MAPPING")
            if isinstance(type_mapping, SenderRecRecordTypeMapping):
                self.writeSenderRecRecordTypeMapping(child_element, type_mapping)
            elif isinstance(type_mapping, SenderRecArrayTypeMapping):
                self.writeSenderRecArrayTypeMapping(child_element, type_mapping)
            else:
                self.notImplemented("Unsupported Type Mapping %s" % type(type_mapping))

    def writeSenderReceiverToSignalGroupMapping(self, element: ET.Element, mapping: SenderReceiverToSignalGroupMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING")
        self.writeDataMapping(child_element, mapping)
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        self.setChildElementOptionalRefType(child_element, "SIGNAL-GROUP-REF", mapping.getSignalGroupRef())
        self.writeSenderReceiverToSignalGroupMappingTypeMapping(child_element, mapping)

    def writeSystemMappingDataMappings(self, element: ET.Element, system_mapping: SystemMapping):
        data_mappings = system_mapping.getDataMappings()
        if len(data_mappings) > 0:
            child_element = ET.SubElement(element, "DATA-MAPPINGS")
            for data_mapping in data_mappings:
                if isinstance(data_mapping, ClientServerToSignalGroupMapping):
                    self.writeClientServerToSignalGroupMapping(child_element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING", data_mapping)
                elif isinstance(data_mapping, ClientServerToSignalMapping):
                    self.writeClientServerToSignalMapping(child_element, data_mapping)
                elif isinstance(data_mapping, SenderReceiverCompositeElementToSignalMapping):
                    self.writeSenderReceiverCompositeElementToSignalMapping(child_element, data_mapping)
                elif isinstance(data_mapping, SenderReceiverToSignalMapping):
                    self.writeSenderReceiverToSignalMapping(child_element, data_mapping)
                elif isinstance(data_mapping, SenderReceiverToSignalGroupMapping):
                    self.writeSenderReceiverToSignalGroupMapping(child_element, data_mapping)
                elif isinstance(data_mapping, TriggerToSignalMapping):
                    self.writeTriggerToSignalMapping(child_element, data_mapping)
                else:
                    self.notImplemented("Unsupported Data Mapping %s" % type(data_mapping))

    def writeSwcToEcuMapping(self, element: ET.Element, mapping: SwcToEcuMapping):
        child_element = ET.SubElement(element, "SWC-TO-ECU-MAPPING")
        self.writeIdentifiable(child_element, mapping, write_variation_point=False)
        irefs = mapping.getComponentIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "COMPONENT-IREFS")
            for iref in irefs:
                self.setComponentInSystemInstanceRef(irefs_tag, "COMPONENT-IREF", iref)
        self.setChildElementOptionalRefType(child_element, "CONTROLLED-HW-ELEMENT-REF", mapping.getControlledHwElementRef())
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", mapping.getEcuInstanceRef())
        self.setChildElementOptionalRefType(child_element, "PROCESSING-UNIT-REF", mapping.getProcessingUnitRef())
        self.writeVariationPointCapable(child_element, mapping)

    def writeSystemMappingSwMappings(self, element: ET.Element, system_mapping: SystemMapping):
        sw_mappings = system_mapping.getSwMappings()
        if len(sw_mappings) > 0:
            child_element = ET.SubElement(element, "SW-MAPPINGS")
            for sw_mapping in sw_mappings:
                if isinstance(sw_mapping, SwcToEcuMapping):
                    self.writeSwcToEcuMapping(child_element, sw_mapping)
                else:
                    self.notImplemented("Unsupported Sw Mapping %s" % type(sw_mapping))

    def writeCommunicationControllerMapping(self, element: ET.Element, mapping: CommunicationControllerMapping):
        child_element = ET.SubElement(element, "COMMUNICATION-CONTROLLER-MAPPING")
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONTROLLER-REF", mapping.getCommunicationControllerRef())
        self.setChildElementOptionalRefType(child_element, "HW-COMMUNICATION-CONTROLLER-REF", mapping.getHwCommunicationControllerRef())

    def writeHwPortMapping(self, element: ET.Element, mapping: HwPortMapping):
        child_element = ET.SubElement(element, "HW-PORT-MAPPING")
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONNECTOR-REF", mapping.getCommunicationConnectorRef())
        self.setChildElementOptionalRefType(child_element, "HW-COMMUNICATION-PORT-REF", mapping.getHwCommunicationPortRef())

    def writeEcuMapping(self, element: ET.Element, mapping: ECUMapping):
        self.logger.debug("Write ECUMapping <%s>" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "ECU-MAPPING")
            self.writeIdentifiable(child_element, mapping, write_variation_point=False)
            comm_controller_mappings = mapping.getCommControllerMappings()
            if len(comm_controller_mappings) > 0:
                mappings_tag = ET.SubElement(child_element, "COMM-CONTROLLER-MAPPINGS")
                for comm_controller_mapping in comm_controller_mappings:
                    self.writeCommunicationControllerMapping(mappings_tag, comm_controller_mapping)
            self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", mapping.getEcuInstanceRef())
            self.setChildElementOptionalRefType(child_element, "ECU-REF", mapping.getEcuRef())
            hw_port_mappings = mapping.getHwPortMappings()
            if len(hw_port_mappings) > 0:
                mappings_tag = ET.SubElement(child_element, "HW-PORT-MAPPINGS")
                for hw_port_mapping in hw_port_mappings:
                    self.writeHwPortMapping(mappings_tag, hw_port_mapping)
            self.writeVariationPoint(child_element, mapping.getVariationPoint())

    def writeEcuResourceEstimation(self, element: ET.Element, estimation: EcuResourceEstimation):
        child_element = ET.SubElement(element, "ECU-RESOURCE-ESTIMATION")
        self.writeARObject(child_element, estimation)
        self.writeDocumentationBlock(child_element, "INTRODUCTION", estimation.getIntroduction())
        bsw = estimation.getBswResourceEstimation()
        if bsw is not None:
            bsw_element = ET.SubElement(child_element, "BSW-RESOURCE-ESTIMATION")
            self.writeIdentifiable(bsw_element, bsw)
            self.writeAccessCountSets(bsw_element, bsw.getAccessCountSets())
            self.writeExecutionTimes(bsw_element, bsw.getExecutionTimes())
            self.writeHeapUsages(bsw_element, bsw.getHeapUsages())
            self.writeMemorySections(bsw_element, bsw)
            self.writeSectionNamePrefixes(bsw_element, bsw.getSectionNamePrefixes())
            self.writeStackUsages(bsw_element, bsw.getStackUsages())
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", estimation.getEcuInstanceRef())
        rte = estimation.getRteResourceEstimation()
        if rte is not None:
            rte_element = ET.SubElement(child_element, "RTE-RESOURCE-ESTIMATION")
            self.writeIdentifiable(rte_element, rte)
            self.writeAccessCountSets(rte_element, rte.getAccessCountSets())
            self.writeExecutionTimes(rte_element, rte.getExecutionTimes())
            self.writeHeapUsages(rte_element, rte.getHeapUsages())
            self.writeMemorySections(rte_element, rte)
            self.writeSectionNamePrefixes(rte_element, rte.getSectionNamePrefixes())
            self.writeStackUsages(rte_element, rte.getStackUsages())
        refs = estimation.getSwCompToEcuMappingRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "SW-COMP-TO-ECU-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "SW-COMP-TO-ECU-MAPPING-REF", ref)

    def writeSystemMappingResourceEstimations(self, element: ET.Element, mapping: SystemMapping):
        estimations = mapping.getResourceEstimations()
        if len(estimations) > 0:
            estimations_tag = ET.SubElement(element, "RESOURCE-ESTIMATIONS")
            for estimation in estimations:
                if isinstance(estimation, EcuResourceEstimation):
                    self.writeEcuResourceEstimation(estimations_tag, estimation)
                else:
                    self.notImplemented("Unsupported ResourceEstimation %s" % type(estimation))

    def writePncMapping(self, element: ET.Element, mapping: PncMapping):
        child_element = ET.SubElement(element, "PNC-MAPPING")
        self.writeDescribable(child_element, mapping)
        self.writeVariationPointCapable(child_element, mapping)
        refs = mapping.getDynamicPncMappingPduGroupRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "DYNAMIC-PNC-MAPPING-PDU-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "DYNAMIC-PNC-MAPPING-PDU-GROUP-REF", ref)
        ident = mapping.getIdent()
        if ident is not None:
            ident_element = ET.SubElement(child_element, "IDENT")
            self.writeReferrable(ident_element, ident)
        refs = mapping.getPhysicalChannelRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "PHYSICAL-CHANNEL-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PHYSICAL-CHANNEL-REF", ref)
        refs = mapping.getPncConsumedProvidedServiceInstanceGroupRefs()
        if len(refs) > 0:
            groups_tag = ET.SubElement(child_element, "PNC-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS")
            for ref in refs:
                conditional_tag = ET.SubElement(groups_tag, "CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional_tag, "CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP-REF", ref)
        refs = mapping.getPncGroupRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "PNC-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PNC-GROUP-REF", ref)
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-IDENTIFIER", mapping.getPncIdentifier())
        refs = mapping.getPncPdurGroupRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "PNC-PDUR-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "PNC-PDUR-GROUP-REF", ref)
        self.setChildElementOptionalBooleanValue(child_element, "PNC-WAKEUP-ENABLE", mapping.getPncWakeupEnable())
        refs = mapping.getRelevantForDynamicPncMappingRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "RELEVANT-FOR-DYNAMIC-PNC-MAPPING-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "RELEVANT-FOR-DYNAMIC-PNC-MAPPING-REF", ref)
        self.setChildElementOptionalIdentifier(child_element, "SHORT-LABEL", mapping.getShortLabel())
        irefs = mapping.getVfcIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "VFC-IREFS")
            for iref in irefs:
                self.setPortGroupInSystemInstanceRef(irefs_tag, "VFC-IREF", iref)
        refs = mapping.getWakeupFrameRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "WAKEUP-FRAME-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "WAKEUP-FRAME-REF", ref)

    def writeSystemMappingPncMappings(self, element: ET.Element, mapping: SystemMapping):
        pnc_mappings = mapping.getPncMappings()
        if len(pnc_mappings) > 0:
            pnc_mappings_tag = ET.SubElement(element, "PNC-MAPPINGS")
            for pnc_mapping in pnc_mappings:
                if isinstance(pnc_mapping, PncMapping):
                    self.writePncMapping(pnc_mappings_tag, pnc_mapping)
                else:
                    self.notImplemented("Unsupported PncMapping %s" % type(pnc_mapping))

    def writeSystemMappingEcuResourceMappings(self, element: ET.Element, mapping: SystemMapping):
        ecu_resource_mappings = mapping.getEcuResourceMappings()
        if len(ecu_resource_mappings) > 0:
            child_element = ET.SubElement(element, "ECU-RESOURCE-MAPPINGS")
            for ecu_resource_mapping in ecu_resource_mappings:
                if isinstance(ecu_resource_mapping, ECUMapping):
                    self.writeEcuMapping(child_element, ecu_resource_mapping)
                else:
                    self.notImplemented("Unsupported Sw Mapping %s" % type(ecu_resource_mapping))

    def writeMappingConstraint(self, element: ET.Element, mapping_constraint: MappingConstraint):
        self.writeARObject(element, mapping_constraint)
        self.writeDocumentationBlock(element, "INTRODUCTION", mapping_constraint.getIntroduction())
        self.writeVariationPoint(element, mapping_constraint.getVariationPoint())

    def writeComponentClustering(self, element: ET.Element, clustering: ComponentClustering):
        self.writeMappingConstraint(element, clustering)
        irefs = clustering.getClusteredComponentIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(element, "CLUSTERED-COMPONENT-IREFS")
            for iref in irefs:
                self.setComponentInSystemInstanceRef(irefs_tag, "CLUSTERED-COMPONENT-IREF", iref)
        self.setChildElementOptionalLiteral(element, "MAPPING-SCOPE", clustering.getMappingScope())

    def writeComponentSeparation(self, element: ET.Element, separation: ComponentSeparation):
        self.writeMappingConstraint(element, separation)
        self.setChildElementOptionalLiteral(element, "MAPPING-SCOPE", separation.getMappingScope())
        irefs = separation.getSeparatedComponentIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(element, "SEPARATED-COMPONENT-IREFS")
            for iref in irefs:
                self.setComponentInSystemInstanceRef(irefs_tag, "SEPARATED-COMPONENT-IREF", iref)

    def writeSwcToEcuMappingConstraint(self, element: ET.Element, constraint: SwcToEcuMappingConstraint):
        self.writeMappingConstraint(element, constraint)
        self.setComponentInSystemInstanceRef(element, "COMPONENT-IREF", constraint.getComponentIRef())
        ecu_instance_refs = constraint.getEcuInstanceRefs()
        if len(ecu_instance_refs) > 0:
            refs_tag = ET.SubElement(element, "ECU-INSTANCE-REFS")
            for ecu_instance_ref in ecu_instance_refs:
                self.setChildElementOptionalRefType(refs_tag, "ECU-INSTANCE-REF", ecu_instance_ref)
        self.setChildElementOptionalEnumValue(element, "SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE", constraint.getSwcToEcuMappingConstraintType())

    def writeSystemMappingMappingConstraints(self, element: ET.Element, mapping: SystemMapping):
        constraints = mapping.getMappingConstraints()
        if len(constraints) > 0:
            mappings_tag = ET.SubElement(element, "MAPPING-CONSTRAINTS")
            for constraint in constraints:
                if isinstance(constraint, ComponentClustering):
                    child_element = ET.SubElement(mappings_tag, "COMPONENT-CLUSTERING")
                    self.writeComponentClustering(child_element, constraint)
                elif isinstance(constraint, ComponentSeparation):
                    child_element = ET.SubElement(mappings_tag, "COMPONENT-SEPARATION")
                    self.writeComponentSeparation(child_element, constraint)
                elif isinstance(constraint, SwcToEcuMappingConstraint):
                    child_element = ET.SubElement(mappings_tag, "SWC-TO-ECU-MAPPING-CONSTRAINT")
                    self.writeSwcToEcuMappingConstraint(child_element, constraint)
                else:
                    self.notImplemented("Unsupported MappingConstraint %s" % type(constraint))

    def writeSwcToImplMapping(self, element: ET.Element, mapping: SwcToImplMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SWC-TO-IMPL-MAPPING")
            self.writeIdentifiable(child_element, mapping, write_variation_point=False)
            self.setChildElementOptionalRefType(child_element, "COMPONENT-IMPLEMENTATION-REF", mapping.getComponentImplementationRef())
            irefs = mapping.getComponentIRefs()
            if len(irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "COMPONENT-IREFS")
                for iref in irefs:
                    self.setComponentInSystemInstanceRef(irefs_tag, "COMPONENT-IREF", iref)
            self.writeVariationPointCapable(child_element, mapping)

    def writeSystemMappingSwImplMappings(self, element: ET.Element, mapping: SystemMapping):
        sw_impl_mappings = mapping.getSwImplMappings()
        if len(sw_impl_mappings) > 0:
            child_element = ET.SubElement(element, "SW-IMPL-MAPPINGS")
            for sw_impl_mapping in sw_impl_mappings:
                if isinstance(sw_impl_mapping, SwcToImplMapping):
                    self.writeSwcToImplMapping(child_element, sw_impl_mapping)
                else:
                    self.notImplemented("Unsupported SwImplMapping <%s>" % type(sw_impl_mapping))

    def writeSystemMapping(self, element: ET.Element, mapping: SystemMapping):
        self.logger.debug("Write SystemMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.writeSystemMappingAppOsTaskProxyToEcuTaskProxyMappings(child_element, mapping)
        self.writeSystemMappingApplicationPartitionToEcuPartitionMappings(child_element, mapping)
        self.writeSystemMappingComManagementMappings(child_element, mapping)
        self.writeSystemMappingCryptoServiceMappings(child_element, mapping)
        self.writeSystemMappingDataMappings(child_element, mapping)
        self.writeSystemMappingDdsISignalToTopicMappings(child_element, mapping)
        self.writeSystemMappingEcuResourceMappings(child_element, mapping)
        self.writeSystemMappingJ1939ControllerApplicationToJ1939NmNodeMappings(child_element, mapping)
        self.writeSystemMappingMappingConstraints(child_element, mapping)
        self.writeSystemMappingPncMappings(child_element, mapping)
        self.writeSystemMappingPortElementToComResourceMappings(child_element, mapping)
        self.writeSystemMappingResourceEstimations(child_element, mapping)
        self.writeSystemMappingResourceToApplicationPartitionMappings(child_element, mapping)
        self.writeSystemMappingRteEventSeparations(child_element, mapping)
        self.writeSystemMappingRteEventToOsTaskProxyMappings(child_element, mapping)
        self.writeSystemMappingSignalPathConstraints(child_element, mapping)
        self.writeSystemMappingSoftwareClusterToApplicationPartitionMappings(child_element, mapping)
        self.writeSystemMappingSoftwareClusterToResourceMappings(child_element, mapping)
        self.writeSystemMappingSwClusterMappings(child_element, mapping)
        self.writeSystemMappingSwImplMappings(child_element, mapping)
        self.writeSystemMappingSwMappings(child_element, mapping)
        self.writeSystemMappingSwcToApplicationPartitionMappings(child_element, mapping)
        self.writeSystemMappingSystemSignalGroupToComResourceMappings(child_element, mapping)
        self.writeSystemMappingSystemSignalToComResourceMappings(child_element, mapping)

    def writeSystemMappings(self, element: ET.Element, system: System):
        mappings = system.getMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "MAPPINGS")
            for mapping in mappings:
                if isinstance(mapping, SystemMapping):
                    self.writeSystemMapping(mappings_tag, mapping)
                else:
                    self.notImplemented("Unsupported Mapping %s" % type(mapping))

    def writeRootSwCompositionPrototype(self, element: ET.Element, system: System):
        prototype = system.getRootSoftwareComposition()
        if prototype is not None:
            self.logger.debug("Write RootSwCompositionPrototype <%s>" % prototype.getShortName())
            child_element = ET.SubElement(element, "ROOT-SOFTWARE-COMPOSITIONS")
            child_element = ET.SubElement(child_element, "ROOT-SW-COMPOSITION-PROTOTYPE")
            self.writeIdentifiable(child_element, prototype)
            calibration_refs = prototype.getCalibrationParameterValueSetRefs()
            if len(calibration_refs) > 0:
                calibration_wrapper = ET.SubElement(child_element, "CALIBRATION-PARAMETER-VALUE-SET-REFS")
                for ref in calibration_refs:
                    self.setChildElementOptionalRefType(calibration_wrapper, "CALIBRATION-PARAMETER-VALUE-SET-REF", ref)
            self.setChildElementOptionalRefType(child_element, "FLAT-MAP-REF", prototype.getFlatMapRef())
            self.setChildElementOptionalRefType(child_element, "SOFTWARE-COMPOSITION-TREF", prototype.getSoftwareCompositionTRef())

    def writeSystemFibexElementRefs(self, element: ET.Element, system: System):
        refs = system.getFibexElementRefs()
        if len(refs) > 0:
            fibex_elements_tag = ET.SubElement(element, "FIBEX-ELEMENTS")
            for ref in refs:
                child_element = ET.SubElement(fibex_elements_tag, "FIBEX-ELEMENT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "FIBEX-ELEMENT-REF", ref)

    def writeSystemDocumentations(self, element: ET.Element, system: System):
        chapters = system.getSystemDocumentations()
        if len(chapters) > 0:
            documentations_tag = ET.SubElement(element, "SYSTEM-DOCUMENTATIONS")
            for chapter in chapters:
                self.writeChapter(documentations_tag, chapter, "CHAPTER")

    def writeInterpolationRoutine(self, element: ET.Element, interpolation_routine: InterpolationRoutine):
        self.logger.debug("Write InterpolationRoutine")
        child_element = ET.SubElement(element, "INTERPOLATION-ROUTINE")
        self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", interpolation_routine.getShortLabel())
        self.setChildElementOptionalBooleanValue(child_element, "IS-DEFAULT", interpolation_routine.getIsDefault())
        self.setChildElementOptionalRefType(child_element, "INTERPOLATION-ROUTINE-REF", interpolation_routine.getInterpolationRoutineRef())

    def writeInterpolationRoutineMapping(self, element: ET.Element, mapping: InterpolationRoutineMapping):
        self.logger.debug("Write InterpolationRoutineMapping")
        child_element = ET.SubElement(element, "INTERPOLATION-ROUTINE-MAPPING")
        routines = mapping.getInterpolationRoutines()
        if len(routines) > 0:
            routines_tag = ET.SubElement(child_element, "INTERPOLATION-ROUTINES")
            for routine in routines:
                self.writeInterpolationRoutine(routines_tag, routine)
        self.setChildElementOptionalRefType(child_element, "SW-RECORD-LAYOUT-REF", mapping.getSwRecordLayoutRef())

    def writeInterpolationRoutineMappingSet(self, element: ET.Element, mapping_set: InterpolationRoutineMappingSet):
        self.logger.debug("Write InterpolationRoutineMappingSet %s" % mapping_set.getShortName())
        child_element = ET.SubElement(element, "INTERPOLATION-ROUTINE-MAPPING-SET")
        self.writeARElement(child_element, mapping_set)
        mappings = mapping_set.getInterpolationRoutineMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "INTERPOLATION-ROUTINE-MAPPINGS")
            for mapping in mappings:
                self.writeInterpolationRoutineMapping(mappings_tag, mapping)

    def writeSystem(self, element: ET.Element, system: System):
        self.logger.debug("Write System %s" % system.getShortName())
        child_element = ET.SubElement(element, "SYSTEM")
        self.writeARElement(child_element, cast(ARElement, system))
        self.writeSystemDocumentations(child_element, system)
        self.writeSystemClientIdDefinitionSetRefs(child_element, system)
        self.setChildElementOptionalEnumValue(child_element, "CONTAINER-I-PDU-HEADER-BYTE-ORDER", system.getContainerIPduHeaderByteOrder())
        self.setChildElementOptionalRevisionLabelString(child_element, "ECU-EXTRACT-VERSION", system.getEcuExtractVersion())
        self.writeSystemFibexElementRefs(child_element, system)
        self.writeSystemInterpolationRoutineMappingSetRefs(child_element, system)
        self.writeSystemJ1939SharedAddressClusters(child_element, system)
        self.writeSystemMappings(child_element, system)
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-LENGTH", cast(Integer, system.getPncVectorLength()))
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-OFFSET", cast(Integer, system.getPncVectorOffset()))
        self.writeRootSwCompositionPrototype(child_element, system)
        self.writeSystemSwClusterRefs(child_element, system)
        self.setChildElementOptionalRevisionLabelString(child_element, "SYSTEM-VERSION", system.getSystemVersion())

    def writePhysicalDimension(self, element: ET.Element, dimension: PhysicalDimension):
        self.logger.debug("Set PhysicalDimension %s" % dimension.getShortName())
        child_element = ET.SubElement(element, "PHYSICAL-DIMENSION")
        self.writeARElement(child_element, dimension)
        self.setChildElementOptionalNumericalValue(child_element, "LENGTH-EXP", dimension.getLengthExp())
        self.setChildElementOptionalNumericalValue(child_element, "MASS-EXP", dimension.getMassExp())
        self.setChildElementOptionalNumericalValue(child_element, "TIME-EXP", dimension.getTimeExp())
        self.setChildElementOptionalNumericalValue(child_element, "CURRENT-EXP", dimension.getCurrentExp())
        self.setChildElementOptionalNumericalValue(child_element, "TEMPERATURE-EXP", dimension.getTemperatureExp())
        self.setChildElementOptionalNumericalValue(child_element, "MOLAR-AMOUNT-EXP", dimension.getMolarAmountExp())
        self.setChildElementOptionalNumericalValue(child_element, "LUMINOUS-INTENSITY-EXP", dimension.getLuminousIntensityExp())

    def setFlatInstanceDescriptor(self, element: ET.Element, desc: FlatInstanceDescriptor):
        self.logger.debug("Set FlatInstanceDescriptor %s" % desc.getShortName())
        child_element = ET.SubElement(element, "FLAT-INSTANCE-DESCRIPTOR")
        self.writeIdentifiable(child_element, desc)
        self.setChildElementOptionalIdentifier(child_element, "ROLE", desc.getRole())
        rtePluginProps_value = desc.getRtePluginProps()
        if rtePluginProps_value is not None:
            self.setRtePluginProps(child_element, rtePluginProps_value)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", desc.getSwDataDefProps())
        self.setAnyInstanceRef(child_element, "UPSTREAM-REFERENCE-IREF", desc.getUpstreamReferenceIRef())
        self.setAnyInstanceRef(child_element, "ECU-EXTRACT-REFERENCE-IREF", desc.getEcuExtractReferenceIRef())

    def writeFlatMapInstances(self, element: ET.Element, map: FlatMap):
        instances = map.getInstances()
        if len(instances) > 0:
            child_element = ET.SubElement(element, "INSTANCES")
            for instance in instances:
                if isinstance(instance, FlatInstanceDescriptor):
                    self.setFlatInstanceDescriptor(child_element, instance)
                else:
                    self.notImplemented("Unsupported Flat Map Instances <%s>" % type(instance))

    def writeFlatMap(self, element: ET.Element, map: FlatMap):
        self.logger.debug("Set FlatMap %s" % map.getShortName())
        child_element = ET.SubElement(element, "FLAT-MAP")
        self.writeARElement(child_element, map)
        self.writeFlatMapInstances(child_element, map)

    def setDataPrototypeMapping(self, element: ET.Element, mapping: DataPrototypeMapping):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "FIRST-DATA-PROTOTYPE-REF", mapping.getFirstDataPrototypeRef())
        self.setChildElementOptionalRefType(child_element, "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF", mapping.getFirstToSecondDataTransformationRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-DATA-PROTOTYPE-REF", mapping.getSecondDataPrototypeRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-TO-FIRST-DATA-TRANSFORMATION-REF", mapping.getSecondToFirstDataTransformationRef())
        sub_elements = mapping.getSubElementMappings()
        if len(sub_elements) > 0:
            sub_tag = ET.SubElement(child_element, "SUB-ELEMENT-MAPPINGS")
            for sub_element in sub_elements:
                self.setSubElementMapping(sub_tag, sub_element)
        text_tables = mapping.getTextTableMappings()
        if len(text_tables) > 0:
            text_tag = ET.SubElement(child_element, "TEXT-TABLE-MAPPINGS")
            for text_table in text_tables:
                self.setTextTableMapping(text_tag, text_table)

    def setSubElementMapping(self, element: ET.Element, mapping: SubElementMapping):
        child_element = ET.SubElement(element, "SUB-ELEMENT-MAPPING")
        first = mapping.getFirstElement()
        if first is not None:
            first_tag = ET.SubElement(child_element, "FIRST-ELEMENTS")
            self.setSubElementRef(first_tag, first)
        second = mapping.getSecondElement()
        if second is not None:
            second_tag = ET.SubElement(child_element, "SECOND-ELEMENTS")
            self.setSubElementRef(second_tag, second)
        text_tables = mapping.getTextTableMappings()
        if len(text_tables) > 0:
            text_tag = ET.SubElement(child_element, "TEXT-TABLE-MAPPINGS")
            for text_table in text_tables:
                self.setTextTableMapping(text_tag, text_table)

    def setSubElementRef(self, element: ET.Element, sub_element_ref: SubElementRef):
        if isinstance(sub_element_ref, ApplicationCompositeDataTypeSubElementRef):
            ref_tag = ET.SubElement(element, "APPLICATION-COMPOSITE-DATA-TYPE-SUB-ELEMENT-REF")
            self.setApplicationCompositeElementInPortInterfaceInstanceRef(ref_tag, "APPLICATION-COMPOSITE-ELEMENT-IREF", sub_element_ref.getApplicationCompositeElementIRef())
        elif isinstance(sub_element_ref, ImplementationDataTypeSubElementRef):
            ref_tag = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE-SUB-ELEMENT-REF")
            impl_element = sub_element_ref.getImplementationDataTypeElement()
            if impl_element is not None:
                impl_tag = ET.SubElement(ref_tag, "IMPLEMENTATION-DATA-TYPE-ELEMENT")
                self.setChildElementOptionalRefType(impl_tag, "PORT-PROTOTYPE-REF", impl_element.getPortPrototypeRef())
                self.setChildElementOptionalRefType(impl_tag, "ROOT-VARIABLE-DATA-PROTOTYPE-REF", impl_element.getRootVariableDataPrototypeRef())
                context_refs = impl_element.getContextDataPrototypeRefs()
                if len(context_refs) > 0:
                    context_tag = ET.SubElement(impl_tag, "CONTEXT-DATA-PROTOTYPE-REFS")
                    for ref in context_refs:
                        self.setChildElementOptionalRefType(context_tag, "CONTEXT-DATA-PROTOTYPE-REF", ref)
                self.setChildElementOptionalRefType(impl_tag, "TARGET-DATA-PROTOTYPE-REF", impl_element.getTargetDataPrototypeRef())
            param_element = sub_element_ref.getParameterImplementationDataTypeElement()
            if param_element is not None:
                param_tag = ET.SubElement(ref_tag, "PARAMETER-IMPLEMENTATION-DATA-TYPE-ELEMENT")
                self.setChildElementOptionalRefType(param_tag, "PORT-PROTOTYPE-REF", param_element.getPortPrototypeRef())
                self.setChildElementOptionalRefType(param_tag, "ROOT-PARAMETER-DATA-PROTOTYPE-REF", param_element.getRootParameterDataPrototypeRef())
                context_refs = param_element.getContextDataPrototypeRefs()
                if len(context_refs) > 0:
                    context_tag = ET.SubElement(param_tag, "CONTEXT-DATA-PROTOTYPE-REFS")
                    for ref in context_refs:
                        self.setChildElementOptionalRefType(context_tag, "CONTEXT-DATA-PROTOTYPE-REF", ref)
                self.setChildElementOptionalRefType(param_tag, "TARGET-DATA-PROTOTYPE-REF", param_element.getTargetDataPrototypeRef())
        else:
            self.notImplemented("Unsupported SubElementRef <%s>" % type(sub_element_ref).__name__)

    def setTextTableMapping(self, element: ET.Element, mapping: Optional[TextTableMapping], key: str = "TEXT-TABLE-MAPPING"):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalPositiveInteger(child_element, "BITFIELD-TEXT-TABLE-MASK-FIRST", mapping.getBitfieldTextTableMaskFirst())
            self.setChildElementOptionalPositiveInteger(child_element, "BITFIELD-TEXT-TABLE-MASK-SECOND", mapping.getBitfieldTextTableMaskSecond())
            self.setChildElementOptionalBooleanValue(child_element, "IDENTICAL-MAPPING", mapping.getIdenticalMapping())
            self.setChildElementOptionalLiteral(child_element, "MAPPING-DIRECTION", mapping.getMappingDirection())
            value_pairs = mapping.getValuePairs()
            if len(value_pairs) > 0:
                value_pairs_element = ET.SubElement(child_element, "VALUE-PAIRS")
                for value_pair in value_pairs:
                    self.setTextTableValuePair(value_pairs_element, value_pair)

    def setTextTableValuePair(self, element: ET.Element, value_pair: TextTableValuePair):
        child_element = ET.SubElement(element, "TEXT-TABLE-VALUE-PAIR")
        self.setChildElementOptionalNumerical(child_element, "FIRST-VALUE", value_pair.getFirstValue())
        self.setChildElementOptionalNumerical(child_element, "SECOND-VALUE", value_pair.getSecondValue())

    def setDataPrototypeMappings(self, element: ET.Element, key: str, mappings: List[DataPrototypeMapping]):
        if len(mappings) > 0:
            child_element = ET.SubElement(element, key)
            for mapping in mappings:
                self.setDataPrototypeMapping(child_element, mapping)

    def writeVariableAndParameterInterfaceMapping(self, element: ET.Element, mapping: VariableAndParameterInterfaceMapping):
        # self.logger.debug("Write VariableAndParameterInterfaceMapping %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "VARIABLE-AND-PARAMETER-INTERFACE-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setDataPrototypeMappings(child_element, "DATA-MAPPINGS", mapping.getDataMappings())

    def writeClientServerOperationMapping(self, element: ET.Element, mapping: ClientServerOperationMapping):
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION-MAPPING")
        self.setDataPrototypeMappings(child_element, "ARGUMENT-MAPPINGS", mapping.getArgumentMappings())
        self.setChildElementOptionalRefType(child_element, "FIRST-OPERATION-REF", mapping.getFirstOperationRef())
        self.setChildElementOptionalRefType(child_element, "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF", mapping.getFirstToSecondDataTransformationRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-OPERATION-REF", mapping.getSecondOperationRef())

    def writeClientServerInterfaceMappingOperationMappings(self, element: ET.Element, mapping: ClientServerInterfaceMapping):
        operation_mappings = mapping.getOperationMappings()
        if len(operation_mappings) > 0:
            child_element = ET.SubElement(element, "OPERATION-MAPPINGS")
            for operation_mapping in operation_mappings:
                if isinstance(operation_mapping, ClientServerOperationMapping):
                    self.writeClientServerOperationMapping(child_element, operation_mapping)
                else:
                    self.notImplemented("Unsupported Operation Mapping <%s>" % type(operation_mapping))

    def writeClientServerInterfaceMapping(self, element: ET.Element, mapping: ClientServerInterfaceMapping):
        # self.logger.debug("Read ClientServerInterfaceMapping %s" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeClientServerInterfaceMappingErrorMappings(child_element, mapping)
            self.writeClientServerInterfaceMappingOperationMappings(child_element, mapping)

    def writeModeInterfaceMappingModeMapping(self, element: ET.Element, mapping: ModeInterfaceMapping):
        mode_mapping = mapping.getModeMapping()
        if mode_mapping is not None:
            child_element = ET.SubElement(element, "MODE-MAPPING")
            self.setChildElementOptionalRefType(child_element, "FIRST-MODE-GROUP-REF", mode_mapping.getFirstModeGroupRef())
            self.setChildElementOptionalRefType(child_element, "MODE-DECLARATION-MAPPING-SET-REF", mode_mapping.getModeDeclarationMappingSetRef())
            self.setChildElementOptionalRefType(child_element, "SECOND-MODE-GROUP-REF", mode_mapping.getSecondModeGroupRef())

    def writeModeInterfaceMapping(self, element: ET.Element, mapping: ModeInterfaceMapping):
        # self.logger.debug("Read ClientServerInterfaceMapping %s" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "MODE-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeModeInterfaceMappingModeMapping(child_element, mapping)

    def writeTriggerMapping(self, element: ET.Element, trigger_mapping: TriggerMapping):
        self.setChildElementOptionalRefType(element, "FIRST-TRIGGER-REF", trigger_mapping.getFirstTriggerRef())
        self.setChildElementOptionalRefType(element, "SECOND-TRIGGER-REF", trigger_mapping.getSecondTriggerRef())

    def writeTriggerInterfaceMappingTriggerMappings(self, element: ET.Element, mapping: TriggerInterfaceMapping):
        trigger_mappings = mapping.getTriggerMappings()
        if len(trigger_mappings) > 0:
            child_element = ET.SubElement(element, "TRIGGER-MAPPINGS")
            for trigger_mapping in trigger_mappings:
                mapping_element = ET.SubElement(child_element, "TRIGGER-MAPPING")
                self.writeTriggerMapping(mapping_element, trigger_mapping)

    def writeTriggerInterfaceMapping(self, element: ET.Element, mapping: TriggerInterfaceMapping):
        # self.logger.debug("Write TriggerInterfaceMapping %s" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "TRIGGER-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeTriggerInterfaceMappingTriggerMappings(child_element, mapping)

    def writePortInterfaceMappings(self, element: ET.Element, mapping_set: PortInterfaceMappingSet):
        mappings = mapping_set.getPortInterfaceMappings()
        if len(mappings) > 0:
            child_element = ET.SubElement(element, "PORT-INTERFACE-MAPPINGS")
            for mapping in mappings:
                if isinstance(mapping, VariableAndParameterInterfaceMapping):
                    self.writeVariableAndParameterInterfaceMapping(child_element, mapping)
                elif isinstance(mapping, ClientServerInterfaceMapping):
                    self.writeClientServerInterfaceMapping(child_element, mapping)
                elif isinstance(mapping, ModeInterfaceMapping):
                    self.writeModeInterfaceMapping(child_element, mapping)
                elif isinstance(mapping, TriggerInterfaceMapping):
                    self.writeTriggerInterfaceMapping(child_element, mapping)
                else:
                    self.notImplemented("Unsupported PortInterfaceMapping <%s>" % type(mapping))

    def writePortInterfaceMappingSet(self, element: ET.Element, mapping_set: PortInterfaceMappingSet):
        self.logger.debug("Set PortInterfaceMappingSet %s" % mapping_set.getShortName())
        child_element = ET.SubElement(element, "PORT-INTERFACE-MAPPING-SET")
        self.writeARElement(child_element, mapping_set)
        self.writePortInterfaceMappings(child_element, mapping_set)

    def setISignalMappings(self, element: ET.Element, mappings: List[ISignalMapping]):
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "SIGNAL-MAPPINGS")
            for mapping in mappings:
                child_element = ET.SubElement(mappings_tag, "I-SIGNAL-MAPPING")
                self.writeISignalMapping(child_element, mapping)

    def writeISignalMapping(self, element: ET.Element, mapping: ISignalMapping):
        self.writeARObject(element, mapping)
        self.writeDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
        self.setChildElementOptionalRefType(element, "SOURCE-SIGNAL-REF", mapping.getSourceSignalRef())
        self.setChildElementOptionalRefType(element, "TARGET-SIGNAL-REF", mapping.getTargetSignalRef())
        self.writeVariationPoint(element, mapping.getVariationPoint())

    def setTargetIPduRef(self, element: ET.Element, key: str, i_pdu_ref: Optional[TargetIPduRef]):
        if i_pdu_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, i_pdu_ref)
            default_value = i_pdu_ref.getDefaultValue()
            if default_value is not None and len(default_value.getDefaultValueElements()) > 0:
                default_value_element = ET.SubElement(child_element, "DEFAULT-VALUE")
                elements_tag = ET.SubElement(default_value_element, "DEFAULT-VALUE-ELEMENTS")
                for default_value_item in default_value.getDefaultValueElements():
                    if isinstance(default_value_item, DefaultValueElement):
                        self.writeDefaultValueElement(elements_tag, default_value_item)
                    else:
                        self.notImplemented("Unsupported DefaultValueElement %s" % type(default_value_item))
            self.setChildElementOptionalRefType(child_element, "TARGET-I-PDU-REF", i_pdu_ref.getTargetIPduRef())

    def writeDefaultValueElement(self, element: ET.Element, default_value: DefaultValueElement):
        child_element = ET.SubElement(element, "DEFAULT-VALUE-ELEMENT")
        self.writeARObject(child_element, default_value)
        self.setChildElementOptionalIntegerValue(child_element, "ELEMENT-BYTE-VALUE", default_value.getElementByteValue())
        self.setChildElementOptionalIntegerValue(child_element, "ELEMENT-POSITION", default_value.getElementPosition())

    def setIPduMappings(self, element: ET.Element, mappings: List[IPduMapping]):
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "I-PDU-MAPPINGS")
            for mapping in mappings:
                child_element = ET.SubElement(mappings_tag, "I-PDU-MAPPING")
                self.writeDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
                self.setChildElementOptionalPositiveInteger(child_element, "PDU-MAX-LENGTH", cast(Integer, mapping.getPduMaxLength()))
                self.setChildElementOptionalPositiveInteger(child_element, "PDUR-TP-CHUNK-SIZE", cast(Integer, mapping.getPdurTpChunkSize()))
                self.setChildElementOptionalRefType(child_element, "SOURCE-I-PDU-REF", mapping.getSourceIPduRef())
                self.setTargetIPduRef(child_element, "TARGET-I-PDU", mapping.getTargetIPdu())

    def setFrameMappings(self, element: ET.Element, mappings: List[FrameMapping]):
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "FRAME-MAPPINGS")
            for mapping in mappings:
                child_element = ET.SubElement(mappings_tag, "FRAME-MAPPING")
                self.writeFrameMapping(child_element, mapping)

    def writeFrameMapping(self, element: ET.Element, mapping: FrameMapping):
        self.writeARObject(element, mapping)
        self.writeDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
        self.setChildElementOptionalRefType(element, "SOURCE-FRAME-REF", mapping.getSourceFrameRef())
        self.setChildElementOptionalRefType(element, "TARGET-FRAME-REF", mapping.getTargetFrameRef())
        self.writeVariationPoint(element, mapping.getVariationPoint())

    def writeGateway(self, element: ET.Element, gateway: Gateway):
        self.logger.debug("Gateway %s" % gateway.getShortName())
        child_element = ET.SubElement(element, "GATEWAY")
        self.writeIdentifiable(child_element, gateway)
        self.setChildElementOptionalRefType(child_element, "ECU-REF", gateway.getEcuRef())
        self.setFrameMappings(child_element, gateway.getFrameMappings())
        self.setIPduMappings(child_element, gateway.getIPduMappings())
        self.setISignalMappings(child_element, gateway.getSignalMappings())

    def writeISignal(self, element: ET.Element, signal: ISignal):
        self.logger.debug("ISignal %s" % signal.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL")
        self.writeIdentifiable(child_element, signal)
        self.writeISignalDataTransformation(child_element, signal)
        self.setChildElementOptionalLiteral(child_element, "DATA-TYPE-POLICY", signal.getDataTypePolicy())
        self.writeISignalProps(child_element, signal)
        self.setChildElementOptionalLiteral(child_element, "I-SIGNAL-TYPE", signal.getISignalType())
        self.setChildValueSpecification(child_element, "INIT-VALUE", signal.getInitValue())
        self.setChildElementOptionalNumericalValue(child_element, "LENGTH", signal.getLength())
        self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION-PROPS", signal.getNetworkRepresentationProps())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", signal.getSystemSignalRef())
        self.setChildValueSpecification(child_element, "TIMEOUT-SUBSTITUTION-VALUE", signal.getTimeoutSubstitutionValue())
        self.writeISignalTransformationISignalProps(child_element, signal)

    def writeISignalProps(self, element: ET.Element, signal: ISignal):
        props = signal.getISignalProps()
        if props is not None:
            child_element = ET.SubElement(element, "I-SIGNAL-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalEnumValue(child_element, "HANDLE-OUT-OF-RANGE", props.getHandleOutOfRange())

    def writeEcucValueCollectionEcucValues(self, element: ET.Element, collection: EcucValueCollection):
        value_refs = collection.getEcucValueRefs()
        if len(value_refs) > 0:
            ecuc_values_tag = ET.SubElement(element, "ECUC-VALUES")
            for value_ref in value_refs:
                child_element = ET.SubElement(ecuc_values_tag, "ECUC-MODULE-CONFIGURATION-VALUES-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(child_element, "ECUC-MODULE-CONFIGURATION-VALUES-REF", value_ref)

    def writeEcucValueCollection(self, element: ET.Element, collection: EcucValueCollection):
        self.logger.debug("EcucValueCollection %s" % collection.getShortName())
        child_element = ET.SubElement(element, "ECUC-VALUE-COLLECTION")
        self.writeIdentifiable(child_element, collection)
        self.setChildElementOptionalRefType(child_element, "ECU-EXTRACT-REF", collection.getEcuExtractRef())
        self.writeEcucValueCollectionEcucValues(child_element, collection)

    def writeEcucContainerValueSubContainers(self, element: ET.Element, container: EcucContainerValue):
        sub_containers = container.getSubContainers()
        if len(sub_containers) > 0:
            sub_containers_tag = ET.SubElement(element, "SUB-CONTAINERS")
            for sub_container in sub_containers:
                if isinstance(sub_container, EcucContainerValue):
                    self.writeEcucContainValue(sub_containers_tag, sub_container)
                else:
                    self.notImplemented("Unsupported Sub Container %s" % type(container))

    def writeMixedStringText(self, element: ET.Element, obj: AtpMixedString):
        """<<atpMixedString>>: write getMixedString() as element text; None omits the text node."""
        if obj is not None:
            element.text = obj.getMixedString()

    def writeEcucIndexableValue(self, element: ET.Element, value: EcucIndexableValue):
        self.setChildElementOptionalPositiveInteger(element, "INDEX", value.getIndex())

    def writeEcucParameterValue(self, element: ET.Element, param_value: EcucParameterValue):
        self.writeEcucIndexableValue(element, param_value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", param_value.getDefinitionRef())
        self.setAnnotations(element, param_value.getAnnotations())
        self.setChildElementOptionalBooleanValue(element, "IS-AUTO-VALUE", param_value.getIsAutoValue())

    def writeEcucTextualParamValue(self, element: ET.Element, param_value: EcucTextualParamValue):
        child_element = ET.SubElement(element, "ECUC-TEXTUAL-PARAM-VALUE")
        self.writeEcucParameterValue(child_element, param_value)
        self.setChildElementOptionalVerbatimString(child_element, "VALUE", param_value.getValue())

    def writeEcucNumericalParamValue(self, element: ET.Element, param_value: EcucNumericalParamValue):
        child_element = ET.SubElement(element, "ECUC-NUMERICAL-PARAM-VALUE")
        self.writeEcucParameterValue(child_element, param_value)
        self.setChildElementOptionalNumerical(child_element, "VALUE", param_value.getValue())

    def writeEcucAddInfoParamValue(self, element: ET.Element, param_value: EcucAddInfoParamValue):
        child_element = ET.SubElement(element, "ECUC-ADD-INFO-PARAM-VALUE")
        self.writeEcucParameterValue(child_element, param_value)
        self.writeDocumentationBlock(child_element, "VALUE", param_value.getValue())

    def writeEcucContainerValueParameterValues(self, element: ET.Element, container_value: EcucContainerValue):
        param_values = container_value.getParameterValues()
        if len(param_values) > 0:
            child_element = ET.SubElement(element, "PARAMETER-VALUES")
            for param_value in param_values:
                if isinstance(param_value, EcucTextualParamValue):
                    self.writeEcucTextualParamValue(child_element, param_value)
                elif isinstance(param_value, EcucNumericalParamValue):
                    self.writeEcucNumericalParamValue(child_element, param_value)
                elif isinstance(param_value, EcucAddInfoParamValue):
                    self.writeEcucAddInfoParamValue(child_element, param_value)
                else:
                    self.notImplemented("Unsupported EcucParameterValue <%s>" % type(param_value))

    def writeEcucAbstractReferenceValue(self, element: ET.Element, value: EcucAbstractReferenceValue):
        self.writeEcucIndexableValue(element, value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", value.getDefinitionRef())
        self.setAnnotations(element, value.getAnnotations())
        self.setChildElementOptionalBooleanValue(element, "IS-AUTO-VALUE", value.getIsAutoValue())

    def writeEcucReferenceValue(self, element: ET.Element, value=None):
        if value is not None:
            child_element = ET.SubElement(element, "ECUC-REFERENCE-VALUE")
            self.writeEcucAbstractReferenceValue(child_element, value)
            self.setChildElementOptionalRefType(child_element, "VALUE-REF", value.getValueRef())
            if len(child_element) == 0:
                element.remove(child_element)
        return value

    def writeAnyInstanceRef(self, element: ET.Element, instance_ref: AnyInstanceRef) -> AnyInstanceRef:
        self.writeARObject(element, instance_ref)
        for ref in instance_ref.getContextElementRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-ELEMENT-REF", ref)
        self.setChildElementOptionalRefType(element, "TARGET-REF", instance_ref.getTargetRef())
        self.writeVariationPointCapable(element, instance_ref)
        return instance_ref

    def setAnyInstanceRef(self, element: ET.Element, key, instance_ref: Optional[AnyInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeAnyInstanceRef(child_element, instance_ref)
        return instance_ref

    def writeEcucInstanceReferenceValue(self, element: ET.Element, value: EcucInstanceReferenceValue):
        child_element = ET.SubElement(element, "ECUC-INSTANCE-REFERENCE-VALUE")
        self.writeEcucAbstractReferenceValue(child_element, value)
        self.setAnyInstanceRef(child_element, "VALUE-IREF", value.getValueIRef())
        return value

    def writeEcucContainerValueReferenceValues(self, element: ET.Element, container_value: EcucContainerValue):
        reference_values = container_value.getReferenceValues()
        if len(reference_values) > 0:
            child_element = ET.SubElement(element, "REFERENCE-VALUES")
            for reference_value in reference_values:
                if isinstance(reference_value, EcucReferenceValue):
                    self.writeEcucReferenceValue(child_element, reference_value)
                elif isinstance(reference_value, EcucInstanceReferenceValue):
                    self.writeEcucInstanceReferenceValue(child_element, reference_value)
                else:
                    self.notImplemented("Unsupported EcucParameterValue <%s>" % type(reference_value))

    def writeEcucContainValue(self, element: ET.Element, container_value: EcucContainerValue):
        self.logger.debug("EcucContainerValue %s" % container_value.getShortName())
        child_element = ET.SubElement(element, "ECUC-CONTAINER-VALUE")
        self.writeIdentifiable(child_element, container_value)
        self.writeEcucIndexableValue(child_element, container_value)
        self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", container_value.getDefinitionRef())
        self.writeEcucContainerValueParameterValues(child_element, container_value)
        self.writeEcucContainerValueReferenceValues(child_element, container_value)
        self.writeEcucContainerValueSubContainers(child_element, container_value)

    def writeEcucModuleConfigurationValuesContainers(self, element: ET.Element, value: EcucModuleConfigurationValues):
        containers = value.getContainers()
        if len(containers) > 0:
            containers_tag = ET.SubElement(element, "CONTAINERS")
            for container in containers:
                if isinstance(container, EcucContainerValue):
                    self.writeEcucContainValue(containers_tag, container)
                else:
                    self.notImplemented("Unsupported Container %s" % type(container))

    def writeEcucModuleConfigurationValues(self, element: ET.Element, values: EcucModuleConfigurationValues):
        self.logger.debug("EcucModuleConfigurationValues %s" % values.getShortName())
        child_element = ET.SubElement(element, "ECUC-MODULE-CONFIGURATION-VALUES")
        self.writeIdentifiable(child_element, values)
        self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", values.getDefinitionRef())
        self.setChildElementOptionalRevisionLabelString(child_element, "ECUC-DEF-EDITION", values.getEcucDefEdition())
        self.setChildElementOptionalLiteral(child_element, "IMPLEMENTATION-CONFIG-VARIANT", values.getImplementationConfigVariant())
        self.setChildElementOptionalRefType(child_element, "MODULE-DESCRIPTION-REF", values.getModuleDescriptionRef())
        self.setChildElementOptionalBooleanValue(child_element, "POST-BUILD-VARIANT-USED", values.getPostBuildVariantUsed())
        self.writeEcucModuleConfigurationValuesContainers(child_element, values)

    def writeSwSystemconst(self, element: ET.Element, const: SwSystemconst):
        self.logger.debug("SwSystemConst %s" % const.getShortName())
        child_element = ET.SubElement(element, "SW-SYSTEMCONST")
        self.writeIdentifiable(child_element, const)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", const.getSwDataDefProps())

    def writeSwSystemconstValue(self, element: ET.Element, value: SwSystemconstValue):
        child_element = ET.SubElement(element, "SW-SYSTEMCONST-VALUE")
        self.writeARObject(child_element, value)
        self.setChildElementOptionalRefType(child_element, "SW-SYSTEMCONST-REF", value.getSwSystemconstRef())
        self.setChildElementOptionalNumerical(child_element, "VALUE", value.getValue())
        self.setAnnotations(child_element, value.getAnnotations())

    def writeSwSystemconstantValueSetSwSystemconstantValues(self, element: ET.Element, value_set: SwSystemconstantValueSet):
        values = value_set.getSwSystemconstantValues()
        if len(values) > 0:
            values_element = ET.SubElement(element, "SW-SYSTEMCONSTANT-VALUES")
            for value in values:
                self.writeSwSystemconstValue(values_element, value)

    def writeSwSystemconstantValueSet(self, element: ET.Element, value_set: SwSystemconstantValueSet):
        self.logger.debug("SwSystemconstantValueSet %s" % value_set.getShortName())
        child_element = ET.SubElement(element, "SW-SYSTEMCONSTANT-VALUE-SET")
        self.writeIdentifiable(child_element, value_set)
        self.writeSwSystemconstantValueSetSwSystemconstantValues(child_element, value_set)

    def writePredefinedVariantIncludedVariantRefs(self, element: ET.Element, variant: PredefinedVariant):
        refs = variant.getIncludedVariantRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "INCLUDED-VARIANT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(
                    refs_element,
                    "INCLUDED-VARIANT-REF",
                    ref,
                )

    def writePredefinedVariantPostBuildVariantCriterionValueSetRefs(self, element: ET.Element, variant: PredefinedVariant):
        refs = variant.getPostBuildVariantCriterionValueSetRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(
                element,
                "POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS",
            )
            for ref in refs:
                self.setChildElementOptionalRefType(
                    refs_element,
                    "POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF",
                    ref,
                )

    def writePredefinedVariantSwSystemconstantValueSetRefs(self, element: ET.Element, variant: PredefinedVariant):
        refs = variant.getSwSystemconstantValueSetRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(
                element,
                "SW-SYSTEMCONSTANT-VALUE-SET-REFS",
            )
            for ref in refs:
                self.setChildElementOptionalRefType(
                    refs_element,
                    "SW-SYSTEMCONSTANT-VALUE-SET-REF",
                    ref,
                )

    def writeEvaluatedVariantSetApprovalStatus(self, element: ET.Element, variant_set: EvaluatedVariantSet):
        self.setChildElementOptionalNameToken(element, "APPROVAL-STATUS", variant_set.getApprovalStatus())

    def writeEvaluatedVariantSetEvaluatedElementRefs(self, element: ET.Element, variant_set: EvaluatedVariantSet):
        refs = variant_set.getEvaluatedElementRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "EVALUATED-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "EVALUATED-ELEMENT-REF", ref)

    def writeEvaluatedVariantSetEvaluatedVariantRefs(self, element: ET.Element, variant_set: EvaluatedVariantSet):
        refs = variant_set.getEvaluatedVariantRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(element, "EVALUATED-VARIANT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "EVALUATED-VARIANT-REF", ref)

    def writeEvaluatedVariantSet(self, element: ET.Element, variant_set: EvaluatedVariantSet):
        self.logger.debug("EvaluatedVariantSet %s" % variant_set.getShortName())
        child_element = ET.SubElement(element, "EVALUATED-VARIANT-SET")
        self.writeIdentifiable(child_element, variant_set)
        self.writeEvaluatedVariantSetApprovalStatus(child_element, variant_set)
        self.writeEvaluatedVariantSetEvaluatedElementRefs(child_element, variant_set)
        self.writeEvaluatedVariantSetEvaluatedVariantRefs(child_element, variant_set)

    def writePredefinedVariant(self, element: ET.Element, variant: PredefinedVariant):
        self.logger.debug("PredefinedVariant %s" % variant.getShortName())
        child_element = ET.SubElement(element, "PREDEFINED-VARIANT")
        self.writeIdentifiable(child_element, variant)
        self.writePredefinedVariantIncludedVariantRefs(child_element, variant)
        self.writePredefinedVariantPostBuildVariantCriterionValueSetRefs(child_element, variant)
        self.writePredefinedVariantSwSystemconstantValueSetRefs(child_element, variant)

    def writePostBuildVariantCriterion(self, element: ET.Element, criterion: PostBuildVariantCriterion):
        self.logger.debug("PostBuildVariantCriterion %s" % criterion.getShortName())
        child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CRITERION")
        self.writeIdentifiable(child_element, criterion)
        self.setChildElementOptionalRefType(
            child_element,
            "COMPU-METHOD-REF",
            criterion.getCompuMethodRef(),
        )

    def writeISignalGroupISignalRef(self, element: ET.Element, group: ISignalGroup):
        signal_refs = group.getISignalRefs()
        if len(signal_refs) > 0:
            child_element = ET.SubElement(element, "I-SIGNAL-REFS")
            for signal_ref in signal_refs:
                self.setChildElementOptionalRefType(child_element, "I-SIGNAL-REF", signal_ref)

    def writeISignalGroup(self, element: ET.Element, group: ISignalGroup):
        self.logger.debug("ISignalGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-GROUP")
        self.writeIdentifiable(child_element, group)
        self.writeISignalGroupComBasedSignalGroupTransformation(child_element, group)
        self.writeISignalGroupISignalRef(child_element, group)
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-GROUP-REF", group.getSystemSignalGroupRef())
        self.writeISignalGroupTransformationISignalProps(child_element, group)

    def writeISignalIPduGroup(self, element: ET.Element, group: ISignalIPduGroup):
        self.logger.debug("Set ISignalIPduGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-I-PDU-GROUP")
        self.writeIdentifiable(child_element, group)
        self.setChildElementOptionalLiteral(child_element, "COMMUNICATION-DIRECTION", group.getCommunicationDirection())
        self.setChildElementOptionalLiteral(child_element, "COMMUNICATION-MODE", group.getCommunicationMode())
        group_refs = group.getContainedISignalIPduGroupRefs()
        if len(group_refs) > 0:
            pdu_refs_tag = ET.SubElement(child_element, "CONTAINED-I-SIGNAL-I-PDU-GROUP-REFS")
            for pdu_ref in group_refs:
                self.setChildElementOptionalRefType(pdu_refs_tag, "CONTAINED-I-SIGNAL-I-PDU-GROUP-REF", pdu_ref)
        pdu_refs = group.getISignalIPduRefs()
        if len(pdu_refs) > 0:
            pdu_refs_tag = ET.SubElement(child_element, "I-SIGNAL-I-PDUS")
            for pdu_ref in pdu_refs:
                ref_conditional_tag = ET.SubElement(pdu_refs_tag, "I-SIGNAL-I-PDU-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(ref_conditional_tag, "I-SIGNAL-I-PDU-REF", pdu_ref)
        nm_pdu_refs = group.getNmPduRefs()
        if len(nm_pdu_refs) > 0:
            nm_pdu_refs_tag = ET.SubElement(child_element, "NM-PDUS")
            for nm_pdu_ref in nm_pdu_refs:
                ref_conditional_tag = ET.SubElement(nm_pdu_refs_tag, "NM-PDU-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(ref_conditional_tag, "NM-PDU-REF", nm_pdu_ref)

    def writePdurIPduGroup(self, element: ET.Element, group: PdurIPduGroup):
        self.logger.debug("Set PdurIPduGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "PDUR-I-PDU-GROUP")
        self.writeIdentifiable(child_element, group)
        self.setChildElementOptionalString(child_element, "COMMUNICATION-MODE", group.getCommunicationMode())
        pdu_refs = group.getIPduRefs()
        if len(pdu_refs) > 0:
            pdu_refs_tag = ET.SubElement(child_element, "I-PDUS")
            for pdu_ref in pdu_refs:
                ref_conditional_tag = ET.SubElement(pdu_refs_tag, "PDU-TRIGGERING-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(ref_conditional_tag, "PDU-TRIGGERING-REF", pdu_ref)

    def writeSystemSignal(self, element: ET.Element, signal: SystemSignal):
        self.logger.debug("SystemSignal %s" % signal.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL")
        self.writeIdentifiable(child_element, signal)
        self.setChildElementOptionalBooleanValue(child_element, "DYNAMIC-LENGTH", signal.getDynamicLength())
        self.setSwDataDefProps(child_element, "PHYSICAL-PROPS", signal.getPhysicalProps())

    def writePdu(self, element: ET.Element, pdu: Pdu):
        self.writeIdentifiable(element, pdu)
        self.setChildElementOptionalBooleanValue(element, "HAS-DYNAMIC-LENGTH", pdu.getHasDynamicLength())
        self.setChildElementOptionalUnlimitedInteger(element, "LENGTH", pdu.getLength())

    def writeIPdu(self, element: ET.Element, pdu: IPdu):
        self.writePdu(element, pdu)
        self.writeContainedIPduProps(element, pdu.getContainedIPduProps())

    def writeSegmentPosition(self, element: ET.Element, position: SegmentPosition):
        if position is not None:
            child_element = ET.SubElement(element, "SEGMENT-POSITION")
            self.writeARObject(child_element, position)
            self.setChildElementOptionalEnumValue(child_element, "SEGMENT-BYTE-ORDER", position.getSegmentByteOrder())
            self.setChildElementOptionalIntegerValue(child_element, "SEGMENT-LENGTH", position.getSegmentLength())
            self.setChildElementOptionalIntegerValue(child_element, "SEGMENT-POSITION", position.getSegmentPosition())

    def writeMultiplexedPartSegmentPositions(self, element: ET.Element, part: MultiplexedPart):
        positions = part.getSegmentPositions()
        if len(positions) > 0:
            child_element = ET.SubElement(element, "SEGMENT-POSITIONS")
            for position in positions:
                if isinstance(position, SegmentPosition):
                    self.writeSegmentPosition(child_element, position)
                else:
                    self.notImplemented("Unsupported DynamicPart <%s>" % type(position))

    def writeMultiplexedPart(self, element: ET.Element, part: MultiplexedPart):
        self.writeARObject(element, part)
        self.writeMultiplexedPartSegmentPositions(element, part)

    def writeDynamicPartAlternative(self, element: ET.Element, alternative: DynamicPartAlternative):
        if alternative is not None:
            child_element = ET.SubElement(element, "DYNAMIC-PART-ALTERNATIVE")
            self.setChildElementOptionalRefType(child_element, "I-PDU-REF", alternative.getIPduRef())
            self.setChildElementOptionalBooleanValue(child_element, "INITIAL-DYNAMIC-PART", alternative.getInitialDynamicPart())
            self.setChildElementOptionalIntegerValue(child_element, "SELECTOR-FIELD-CODE", alternative.getSelectorFieldCode())

    def writeDynamicPartDynamicPartAlternatives(self, element: ET.Element, part: DynamicPart):
        alternatives = part.getDynamicPartAlternatives()
        if len(alternatives) > 0:
            child_element = ET.SubElement(element, "DYNAMIC-PART-ALTERNATIVES")
            for alternative in alternatives:
                if isinstance(alternative, DynamicPartAlternative):
                    self.writeDynamicPartAlternative(child_element, alternative)
                else:
                    self.notImplemented("Unsupported DynamicPartAlternative <%s>" % type(alternative))

    def writeDynamicPart(self, element: ET.Element, part: DynamicPart):
        child_element = ET.SubElement(element, "DYNAMIC-PART")
        self.writeMultiplexedPart(child_element, part)
        self.writeDynamicPartDynamicPartAlternatives(child_element, part)

    def writeMultiplexedIPduDynamicParts(self, element: ET.Element, ipdu: MultiplexedIPdu):
        part = ipdu.getDynamicPart()
        if part is not None:
            child_element = ET.SubElement(element, "DYNAMIC-PARTS")
            if isinstance(part, DynamicPart):
                self.writeDynamicPart(child_element, part)
            else:
                self.notImplemented("Unsupported DynamicPart <%s>" % type(part))

    def writeStaticPart(self, element: ET.Element, part: StaticPart):
        child_element = ET.SubElement(element, "STATIC-PART")
        self.writeMultiplexedPart(child_element, part)
        self.setChildElementOptionalRefType(child_element, "I-PDU-REF", part.getIPduRef())
        self.writeVariationPoint(child_element, part.getVariationPoint())

    def writeMultiplexedIPduStaticParts(self, element: ET.Element, ipdu: MultiplexedIPdu):
        part = ipdu.getStaticPart()
        if part is not None:
            child_element = ET.SubElement(element, "STATIC-PARTS")
            if isinstance(part, StaticPart):
                self.writeStaticPart(child_element, part)
            else:
                self.notImplemented("Unsupported StaticPart <%s>" % type(part))

    def writeMultiplexedIPdu(self, element: ET.Element, ipdu: MultiplexedIPdu):
        self.logger.debug("Write MultiplexedIPdu <%s>" % ipdu.getShortName())
        child_element = ET.SubElement(element, "MULTIPLEXED-I-PDU")
        self.writeIPdu(child_element, ipdu)
        self.writeMultiplexedIPduDynamicParts(child_element, ipdu)
        self.setChildElementOptionalEnumValue(child_element, "SELECTOR-FIELD-BYTE-ORDER", ipdu.getSelectorFieldByteOrder())
        self.setChildElementOptionalIntegerValue(child_element, "SELECTOR-FIELD-LENGTH", ipdu.getSelectorFieldLength())
        self.setChildElementOptionalIntegerValue(child_element, "SELECTOR-FIELD-START-POSITION", ipdu.getSelectorFieldStartPosition())
        self.writeMultiplexedIPduStaticParts(child_element, ipdu)
        self.setChildElementOptionalLiteral(child_element, "TRIGGER-MODE", ipdu.getTriggerMode())
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", ipdu.getUnusedBitPattern())

    def writeUserDefinedIPdu(self, element: ET.Element, ipdu: UserDefinedIPdu):
        self.logger.debug("Write UserDefinedIPdu <%s>" % ipdu.getShortName())
        child_element = ET.SubElement(element, "USER-DEFINED-I-PDU")
        self.writeIPdu(child_element, ipdu)
        self.setChildElementOptionalLiteral(child_element, "CDD-TYPE", ipdu.getCddType())

    def writeUserDefinedPdu(self, element: ET.Element, pdu: UserDefinedPdu):
        self.logger.debug("Write UserDefinedPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "USER-DEFINED-PDU")
        self.writePdu(child_element, pdu)
        self.setChildElementOptionalLiteral(child_element, "CDD-TYPE", pdu.getCddType())

    def writeHwDescriptionEntityHwCategoryRefs(self, element: ET.Element, entity: HwDescriptionEntity):
        refs = entity.getHwCategoryRefs()
        if len(refs) > 0:
            child_element = ET.SubElement(element, "HW-CATEGORY-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(child_element, "HW-CATEGORY-REF", ref)

    def writeHwAttributeValue(self, element: ET.Element, attribute_value: HwAttributeValue):
        # XSD group HW-ATTRIBUTE-VALUE (AUTOSAR_00052.xsd l.65663):
        # ANNOTATION, HW-ATTRIBUTE-DEF-REF, V, VT, VARIATION-POINT.
        child_element = ET.SubElement(element, "HW-ATTRIBUTE-VALUE")
        self.writeARObject(child_element, attribute_value)
        annotation = attribute_value.getAnnotation()
        if annotation is not None:
            annotation_element = ET.SubElement(child_element, "ANNOTATION")
            self.writeGeneralAnnotation(annotation_element, annotation)
        self.setChildElementOptionalRefType(child_element, "HW-ATTRIBUTE-DEF-REF", attribute_value.getHwAttributeDefRef())
        self.setChildElementOptionalNumerical(child_element, "V", attribute_value.getV())
        self.setChildElementOptionalLiteral(child_element, "VT", attribute_value.getVt())
        self.writeVariationPoint(child_element, attribute_value.getVariationPoint())

    def writeHwDescriptionEntityHwAttributeValues(self, element: ET.Element, entity: HwDescriptionEntity):
        attribute_values = entity.getHwAttributeValues()
        if len(attribute_values) > 0:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-VALUES")
            for attribute_value in attribute_values:
                self.writeHwAttributeValue(child_element, attribute_value)

    def writeHwDescriptionEntity(self, element: ET.Element, entity: HwDescriptionEntity, write_variation_point: bool = True):
        # Mirror of readHwDescriptionEntity: every concrete subclass is an Identifiable, so the
        # shared writer walks the Identifiable chain and emits UUID/DESC/CATEGORY/ADMIN-DATA/
        # INTRODUCTION (Rule 0013.2 matched pair).
        self.writeIdentifiable(element, cast(Identifiable, entity), write_variation_point=write_variation_point)
        self.setChildElementOptionalRefType(element, "HW-TYPE-REF", entity.getHwTypeRef())
        self.writeHwDescriptionEntityHwCategoryRefs(element, entity)
        self.writeHwDescriptionEntityHwAttributeValues(element, entity)

    def writeHwPinGroup(self, element: ET.Element, pin_group: HwPinGroup):
        if pin_group is not None:
            child_element = ET.SubElement(element, "HW-PIN-GROUP")
            # VARIATION-POINT is held back here and emitted last: XSD group HW-PIN-GROUP
            # (AUTOSAR_00052.xsd L66145) declares HW-PIN-GROUP-CONTENT first and
            # VARIATION-POINT at sequenceOffset=10000. Emitting it inside the
            # Identifiable level makes the following content element fail schema validation.
            self.writeHwDescriptionEntity(child_element, pin_group, write_variation_point=False)
            content = pin_group.getHwPinGroupContent()
            if content is not None:
                self.writeHwPinGroupContent(child_element, content)
            self.writeVariationPoint(child_element, pin_group.getVariationPoint())

    def writeHwPinGroupContent(self, parent: ET.Element, content: HwPinGroupContent):
        content_element = ET.SubElement(parent, "HW-PIN-GROUP-CONTENT")
        pin = content.getHwPin()
        if pin is not None:
            self.writeHwPin(content_element, pin)
        child_group = content.getHwPinGroup()
        if child_group is not None:
            self.writeHwPinGroup(content_element, child_group)

    def writeHwPin(self, parent: ET.Element, hw_pin: HwPin):
        if hw_pin is not None:
            child_element = ET.SubElement(parent, "HW-PIN")
            # VARIATION-POINT is held back here and emitted last: XSD group HW-PIN
            # (AUTOSAR_00052.xsd L66029) declares FUNCTION-NAMES -> PACKAGING-PIN-NAME ->
            # PIN-NUMBER first and VARIATION-POINT at sequenceOffset=10000.
            self.writeHwDescriptionEntity(child_element, hw_pin, write_variation_point=False)
            function_names = hw_pin.getFunctionNames()
            if len(function_names) > 0:
                function_names_element = ET.SubElement(child_element, "FUNCTION-NAMES")
                for function_name in function_names:
                    function_name_element = ET.SubElement(function_names_element, "FUNCTION-NAME")
                    function_name_element.text = str(function_name)
            packaging_pin_name = hw_pin.getPackagingPinName()
            if packaging_pin_name is not None:
                packaging_pin_name_element = ET.SubElement(child_element, "PACKAGING-PIN-NAME")
                packaging_pin_name_element.text = str(packaging_pin_name)
            self.setChildElementOptionalIntegerValue(child_element, "PIN-NUMBER", hw_pin.getPinNumber())
            self.writeVariationPoint(child_element, hw_pin.getVariationPoint())

    def writeHwElementHwPinGroups(self, element: ET.Element, hw_element: HwElement):
        pin_groups = hw_element.getHwPinGroups()
        if len(pin_groups) > 0:
            child_element = ET.SubElement(element, "HW-PIN-GROUPS")
            for pin_group in pin_groups:
                if isinstance(pin_group, HwPinGroup):
                    self.writeHwPinGroup(child_element, pin_group)
                else:
                    self.notImplemented("Unsupported Hw Pin Group <%s>" % type(pin_group))

    def writeHwPinConnector(self, parent: ET.Element, pin: HwPinConnector):
        child_element = ET.SubElement(parent, "HW-PIN-CONNECTOR")
        self.writeDescribable(child_element, pin)
        refs = pin.getHwPinRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "HW-PIN-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "HW-PIN-REF", ref)

    def writeHwPinGroupConnector(self, parent: ET.Element, group: HwPinGroupConnector):
        child_element = ET.SubElement(parent, "HW-PIN-GROUP-CONNECTOR")
        self.writeDescribable(child_element, group)
        connections = group.getHwPinConnections()
        if len(connections) > 0:
            connections_element = ET.SubElement(child_element, "HW-PIN-CONNECTIONS")
            for connection in connections:
                self.writeHwPinConnector(connections_element, connection)
        refs = group.getHwPinGroupRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "HW-PIN-GROUP-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "HW-PIN-GROUP-REF", ref)

    def writeHwElementConnector(self, parent: ET.Element, connector: HwElementConnector):
        child_element = ET.SubElement(parent, "HW-ELEMENT-CONNECTOR")
        self.writeDescribable(child_element, connector)
        refs = connector.getHwElementRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "HW-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "HW-ELEMENT-REF", ref)
        groups = connector.getHwPinGroupConnections()
        if len(groups) > 0:
            groups_element = ET.SubElement(child_element, "HW-PIN-GROUP-CONNECTIONS")
            for group in groups:
                self.writeHwPinGroupConnector(groups_element, group)
        connections = connector.getHwPinConnections()
        if len(connections) > 0:
            connections_element = ET.SubElement(child_element, "HW-PIN-CONNECTIONS")
            for connection in connections:
                self.writeHwPinConnector(connections_element, connection)

    def writeHwElementHwElementConnections(self, element: ET.Element, hw_element: HwElement):
        connections = hw_element.getHwElementConnections()
        if len(connections) > 0:
            child_element = ET.SubElement(element, "HW-ELEMENT-CONNECTIONS")
            for connector in connections:
                if isinstance(connector, HwElementConnector):
                    self.writeHwElementConnector(child_element, connector)
                else:
                    self.notImplemented("Unsupported Hw Element Connector <%s>" % type(connector))

    def writeHwElementHwNestedElementRefs(self, element: ET.Element, hw_element: HwElement):
        nested_element_refs = hw_element.getNestedElementRefs()
        if len(nested_element_refs) > 0:
            child_element = ET.SubElement(element, "NESTED-ELEMENTS")
            for ref in nested_element_refs:
                conditional = ET.SubElement(child_element, "HW-ELEMENT-REF-CONDITIONAL")
                self.setChildElementOptionalRefType(conditional, "HW-ELEMENT-REF", ref)

    def writeHwElement(self, element: ET.Element, hw_element: HwElement):
        if hw_element is not None:
            self.logger.debug("Write HwElement <%s>" % hw_element.getShortName())
            child_element = ET.SubElement(element, "HW-ELEMENT")
            self.writeHwDescriptionEntity(child_element, hw_element)
            # XSD HW-ELEMENT group order (AUTOSAR_00052.xsd): NESTED-ELEMENTS
            # first, then HW-PIN-GROUPS, then HW-ELEMENT-CONNECTIONS.
            self.writeHwElementHwNestedElementRefs(child_element, hw_element)
            self.writeHwElementHwPinGroups(child_element, hw_element)
            self.writeHwElementHwElementConnections(child_element, hw_element)

    def writeHwAttributeDef(self, element: ET.Element, attribute_def: HwAttributeDef):
        if attribute_def is not None:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-DEF")
            self.writeIdentifiable(child_element, attribute_def)
            self.writeHwAttributeDefHwAttributeLiterals(child_element, attribute_def)
            self.setChildElementOptionalBooleanValue(child_element, "IS-REQUIRED", attribute_def.getIsRequired())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", attribute_def.getUnitRef())

    def writeHwAttributeDefHwAttributeLiterals(self, element: ET.Element, attribute_def: HwAttributeDef):
        literals = attribute_def.getHwAttributeLiterals()
        if len(literals) > 0:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-LITERALS")
            for literal_def in literals:
                self.writeHwAttributeLiteralDef(child_element, literal_def)

    def writeHwAttributeLiteralDef(self, element: ET.Element, literal_def):
        if literal_def is not None:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-LITERAL-DEF")
            self.writeIdentifiable(child_element, literal_def)

    def writeHwCategoryHwAttributeDef(self, element: ET.Element, hw_category: HwCategory):
        attribute_defs = hw_category.getHwAttributeDefs()
        if len(attribute_defs) > 0:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-DEFS")
            for attribute_def in attribute_defs:
                if isinstance(attribute_def, HwAttributeDef):
                    self.writeHwAttributeDef(child_element, attribute_def)
                else:
                    self.notImplemented("Unsupported Hw Attribute Defs <%s>" % type(attribute_def))

    def writeHwCategory(self, element: ET.Element, hw_category: HwCategory):
        self.logger.debug("write HwCategory <%s>" % hw_category.getShortName())
        child_element = ET.SubElement(element, "HW-CATEGORY")
        self.writeARElement(child_element, hw_category)
        self.writeHwCategoryHwAttributeDef(child_element, hw_category)

    def writeHwType(self, element: ET.Element, type: HwType):
        self.logger.debug("Write HwType <%s>" % type.getShortName())
        child_element = ET.SubElement(element, "HW-TYPE")
        # Matched pair of readHwType: emit the HwDescriptionEntity aggregations too.
        self.writeHwDescriptionEntity(child_element, type)

    def writeLinCommunicationController(self, element: ET.Element, controller: LinCommunicationController):
        self.writeCommunicationController(element, controller)
        self.setChildElementOptionalLiteral(element, "PROTOCOL-VERSION", controller.getProtocolVersion())

    def writeLinMaster(self, element: ET.Element, controller: LinMaster):
        self.logger.debug("Write LinMaster <%s>" % controller.getShortName())
        child_element = ET.SubElement(element, "LIN-MASTER")
        self.writeIdentifiable(child_element, controller)
        variants_tag = ET.SubElement(child_element, "LIN-MASTER-VARIANTS")
        cond_tag = ET.SubElement(variants_tag, "LIN-MASTER-CONDITIONAL")
        self.writeLinCommunicationController(cond_tag, controller)
        slaves = controller.getLinSlaves()
        if len(slaves) > 0:
            slaves_tag = ET.SubElement(cond_tag, "LIN-SLAVES")
            for slave in slaves:
                self.setLinSlaveConfig(slaves_tag, "LIN-SLAVE-CONFIG", slave)
        self.setChildElementOptionalTimeValue(cond_tag, "TIME-BASE", controller.getTimeBase())
        self.setChildElementOptionalTimeValue(cond_tag, "TIME-BASE-JITTER", controller.getTimeBaseJitter())

    def writeLinSlave(self, element: ET.Element, controller: LinSlave):
        self.logger.debug("Write LinSlave <%s>" % controller.getShortName())
        child_element = ET.SubElement(element, "LIN-SLAVE")
        self.writeIdentifiable(child_element, controller)
        variants_tag = ET.SubElement(child_element, "LIN-SLAVE-VARIANTS")
        cond_tag = ET.SubElement(variants_tag, "LIN-SLAVE-CONDITIONAL")
        self.writeLinCommunicationController(cond_tag, controller)
        self.setChildElementOptionalBooleanValue(cond_tag, "ASSIGN-NAD", controller.getAssignNad())
        self.setChildElementOptionalIntegerValue(cond_tag, "CONFIGURED-NAD", controller.getConfiguredNad())
        self.setChildElementOptionalPositiveInteger(cond_tag, "FUNCTION-ID", controller.getFunctionId())
        self.setChildElementOptionalIntegerValue(cond_tag, "INITIAL-NAD", controller.getInitialNad())
        self.setLinErrorResponse(cond_tag, "LIN-ERROR-RESPONSE", controller.getLinErrorResponse())
        self.setChildElementOptionalTimeValue(cond_tag, "NAS-TIMEOUT", controller.getNasTimeout())
        self.setChildElementOptionalPositiveInteger(cond_tag, "SUPPLIER-ID", controller.getSupplierId())
        self.setChildElementOptionalPositiveInteger(cond_tag, "VARIANT-ID", controller.getVariantId())

    def setLinErrorResponse(self, element: ET.Element, key: str, response: Optional[LinErrorResponse]):
        if response is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, response)
            self.setChildElementOptionalRefType(child_element, "RESPONSE-ERROR-REF", response.getResponseErrorRef())

    def setLinConfigurableFrame(self, element: ET.Element, key: str, frame: LinConfigurableFrame):
        if frame is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, frame)
            self.setChildElementOptionalRefType(child_element, "FRAME-REF", frame.getFrameRef())
            self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-ID", cast(Integer, frame.getMessageId()))

    def setLinOrderedConfigurableFrame(self, element: ET.Element, key: str, frame: LinOrderedConfigurableFrame):
        if frame is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, frame)
            self.setChildElementOptionalRefType(child_element, "FRAME-REF", frame.getFrameRef())
            self.setChildElementOptionalIntegerValue(child_element, "INDEX", frame.getIndex())

    def setLinSlaveConfig(self, element: ET.Element, key: str, config: LinSlaveConfig):
        if config is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, config)
            self.setChildElementOptionalIntegerValue(child_element, "CONFIGURED-NAD", config.getConfiguredNad())
            self.setChildElementOptionalPositiveInteger(child_element, "FUNCTION-ID", cast(Integer, config.getFunctionId()))
            slave_ident = config.getIdent()
            if slave_ident is not None:
                ident_element = ET.SubElement(child_element, "IDENT")
                self.writeReferrable(ident_element, slave_ident)
            self.setChildElementOptionalIntegerValue(child_element, "INITIAL-NAD", config.getInitialNad())
            frames = config.getLinConfigurableFrames()
            if len(frames) > 0:
                frames_wrapper = ET.SubElement(child_element, "LIN-CONFIGURABLE-FRAMES")
                for frame in frames:
                    self.setLinConfigurableFrame(frames_wrapper, "LIN-CONFIGURABLE-FRAME", frame)
            self.setLinErrorResponse(child_element, "LIN-ERROR-RESPONSE", config.getLinErrorResponse())
            ordered_frames = config.getLinOrderedConfigurableFrames()
            if len(ordered_frames) > 0:
                ordered_wrapper = ET.SubElement(child_element, "LIN-ORDERED-CONFIGURABLE-FRAMES")
                for ordered_frame in ordered_frames:
                    self.setLinOrderedConfigurableFrame(ordered_wrapper, "LIN-ORDERED-CONFIGURABLE-FRAME", ordered_frame)
            self.setChildElementOptionalLiteral(child_element, "PROTOCOL-VERSION", config.getProtocolVersion())
            self.setChildElementOptionalPositiveInteger(child_element, "SUPPLIER-ID", cast(Integer, config.getSupplierId()))
            self.setChildElementOptionalPositiveInteger(child_element, "VARIANT-ID", cast(Integer, config.getVariantId()))

    def writeISignalToPduMappings(self, element: ET.Element, parent: ISignalIPdu):
        mappings = parent.getISignalToPduMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(element, "I-SIGNAL-TO-PDU-MAPPINGS")
            for mapping in mappings:
                self.writeISignalToIPduMapping(mappings_tag, mapping)

    def setDataFilter(self, element: ET.Element, key: str, filter: Optional[DataFilter]):
        if filter is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalLiteral(child_element, "DATA-FILTER-TYPE", filter.getDataFilterType())
            self.setChildElementOptionalIntegerValue(child_element, "MASK", filter.getMask())
            self.setChildElementOptionalIntegerValue(child_element, "MAX", filter.getMax())
            self.setChildElementOptionalIntegerValue(child_element, "MIN", filter.getMin())
            self.setChildElementOptionalPositiveInteger(child_element, "OFFSET", cast(Integer, filter.getOffset()))
            self.setChildElementOptionalPositiveInteger(child_element, "PERIOD", cast(Integer, filter.getPeriod()))
            self.setChildElementOptionalIntegerValue(child_element, "X", filter.getX())

    def setTransmissionModeConditions(self, element: ET.Element, key: str, conditions: List[TransmissionModeCondition]):
        if len(conditions) > 0:
            conditions_tag = ET.SubElement(element, key)
            for condition in conditions:
                child_element = ET.SubElement(conditions_tag, "TRANSMISSION-MODE-CONDITION")
                self.writeARObject(child_element, condition)
                self.setDataFilter(child_element, "DATA-FILTER", condition.getDataFilter())
                self.setChildElementOptionalRefType(child_element, "I-SIGNAL-IN-I-PDU-REF", condition.getISignalInIPduRef())

    def setTimeRangeType(self, element: ET.Element, key: str, time_range: Optional[TimeRangeType]):
        if time_range is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, time_range)
            tolerance = time_range.getTolerance()
            if isinstance(tolerance, AbsoluteTolerance):
                tolerance_element = ET.SubElement(child_element, "TOLERANCE")
                absolute_element = ET.SubElement(tolerance_element, "ABSOLUTE-TOLERANCE")
                self.writeARObject(absolute_element, tolerance)
                self.setChildElementOptionalTimeValue(absolute_element, "ABSOLUTE", tolerance.getAbsolute())
            elif isinstance(tolerance, RelativeTolerance):
                tolerance_element = ET.SubElement(child_element, "TOLERANCE")
                relative_element = ET.SubElement(tolerance_element, "RELATIVE-TOLERANCE")
                self.writeARObject(relative_element, tolerance)
                self.setChildElementOptionalIntegerValue(relative_element, "RELATIVE", tolerance.getRelative())
            self.setChildElementOptionalTimeValue(child_element, "VALUE", time_range.getValue())

    def setEventControlledTiming(self, element: ET.Element, key: str, timing: Optional[EventControlledTiming]):
        if timing is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.setChildElementOptionalIntegerValue(child_element, "NUMBER-OF-REPETITIONS", timing.getNumberOfRepetitions())
            self.setTimeRangeType(child_element, "REPETITION-PERIOD", timing.getRepetitionPeriod())

    def setCyclicTiming(self, element: ET.Element, key: str, timing: Optional[CyclicTiming]):
        if timing is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.setTimeRangeType(child_element, "TIME-OFFSET", timing.getTimeOffset())
            self.setTimeRangeType(child_element, "TIME-PERIOD", timing.getTimePeriod())

    def setTransmissionModeTiming(self, element: ET.Element, key: str, timing: Optional[TransmissionModeTiming]):
        if timing is not None:
            self.logger.debug("Set TransmissionModeTiming of <%s>" % key)
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.setCyclicTiming(child_element, "CYCLIC-TIMING", timing.getCyclicTiming())
            self.setEventControlledTiming(child_element, "EVENT-CONTROLLED-TIMING", timing.getEventControlledTiming())

    def setTransmissionModeDeclaration(self, element: ET.Element, key: str, decl: Optional[TransmissionModeDeclaration]):
        if decl is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, decl)
            false_conditions = decl.getModeDrivenFalseConditions()
            if len(false_conditions) > 0:
                false_conditions_tag = ET.SubElement(child_element, "MODE-DRIVEN-FALSE-CONDITIONS")
                for condition in false_conditions:
                    self.writeModeDrivenTransmissionModeCondition(false_conditions_tag, condition)
            true_conditions = decl.getModeDrivenTrueConditions()
            if len(true_conditions) > 0:
                true_conditions_tag = ET.SubElement(child_element, "MODE-DRIVEN-TRUE-CONDITIONS")
                for condition in true_conditions:
                    self.writeModeDrivenTransmissionModeCondition(true_conditions_tag, condition)
            self.setTransmissionModeConditions(child_element, "TRANSMISSION-MODE-CONDITIONS", decl.getTransmissionModeConditions())
            self.setTransmissionModeTiming(child_element, "TRANSMISSION-MODE-FALSE-TIMING", decl.getTransmissionModeFalseTiming())
            self.setTransmissionModeTiming(child_element, "TRANSMISSION-MODE-TRUE-TIMING", decl.getTransmissionModeTrueTiming())

    def writeIPduTiming(self, element: ET.Element, timing: IPduTiming):
        self.writeDescribable(element, timing)
        self.setChildElementOptionalTimeValue(element, "MINIMUM-DELAY", timing.getMinimumDelay())
        self.setTransmissionModeDeclaration(element, "TRANSMISSION-MODE-DECLARATION", timing.getTransmissionModeDeclaration())
        self.writeVariationPointCapable(element, timing)

    def setISignalIPduIPduTimingSpecification(self, element: ET.Element, timing: Optional[IPduTiming]):
        if timing is not None:
            spec_tag = ET.SubElement(element, "I-PDU-TIMING-SPECIFICATIONS")
            child_element = ET.SubElement(spec_tag, "I-PDU-TIMING")
            self.writeIPduTiming(child_element, timing)

    def writeISignalIPdu(self, element: ET.Element, ipdu: ISignalIPdu):
        self.logger.debug("ISignalIPdu %s" % ipdu.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-I-PDU")
        self.writeIPdu(child_element, ipdu)
        self.setISignalIPduIPduTimingSpecification(child_element, ipdu.getIPduTimingSpecification())
        self.writeISignalToPduMappings(child_element, ipdu)
        self.setSignalIPduCounter(child_element, ipdu.getPduCounter())
        self.setSignalIPduReplication(child_element, ipdu.getPduReplication())
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", ipdu.getUnusedBitPattern())

    def writeFlexrayFrame(self, element: ET.Element, frame: FlexrayFrame):
        if frame is not None:
            self.logger.debug("Write FlexrayFrame <%s>" % frame.getShortName())
            child_element = ET.SubElement(element, "FLEXRAY-FRAME")
            self.writeFrame(child_element, frame)

    def writeFlexrayCommunicationController(self, element: ET.Element, controller: FlexrayCommunicationController):
        if controller is not None:
            self.logger.debug("Write FlexrayCommunicationController <%s>" % controller.getShortName())
            controller_element = ET.SubElement(element, "FLEXRAY-COMMUNICATION-CONTROLLER")
            self.writeIdentifiable(controller_element, controller)
            variant_element = ET.SubElement(controller_element, "FLEXRAY-COMMUNICATION-CONTROLLER-VARIANTS")
            child_element = ET.SubElement(variant_element, "FLEXRAY-COMMUNICATION-CONTROLLER-CONDITIONAL")
            self.writeCommunicationController(child_element, controller)
            self.setChildElementOptionalIntegerValue(child_element, "ACCEPTED-STARTUP-RANGE", controller.getAcceptedStartupRange())
            self.setChildElementOptionalBooleanValue(child_element, "ALLOW-HALT-DUE-TO-CLOCK", controller.getAllowHaltDueToClock())
            self.setChildElementOptionalIntegerValue(child_element, "ALLOW-PASSIVE-TO-ACTIVE", controller.getAllowPassiveToActive())
            self.setChildElementOptionalIntegerValue(child_element, "CLUSTER-DRIFT-DAMPING", controller.getClusterDriftDamping())
            self.setChildElementOptionalIntegerValue(child_element, "DECODING-CORRECTION", controller.getDecodingCorrection())
            self.setChildElementOptionalIntegerValue(child_element, "DELAY-COMPENSATION-A", controller.getDelayCompensationA())
            self.setChildElementOptionalIntegerValue(child_element, "DELAY-COMPENSATION-B", controller.getDelayCompensationB())
            self.setChildElementOptionalIntegerValue(child_element, "EXTERN-OFFSET-CORRECTION", controller.getExternOffsetCorrection())
            self.setChildElementOptionalIntegerValue(child_element, "EXTERN-RATE-CORRECTION", controller.getExternRateCorrection())
            self.setChildElementOptionalBooleanValue(child_element, "EXTERNAL-SYNC", controller.getExternalSync())
            self.setChildElementOptionalBooleanValue(child_element, "FALL-BACK-INTERNAL", controller.getFallBackInternal())
            fifos = controller.getFlexrayFifos()
            if len(fifos) > 0:
                fifos_element = ET.SubElement(child_element, "FLEXRAY-FIFOS")
                for fifo in fifos:
                    self.setFlexrayFifoConfiguration(fifos_element, "FLEXRAY-FIFO-CONFIGURATION", fifo)
            self.setChildElementOptionalPositiveInteger(child_element, "KEY-SLOT-ID", cast(Integer, controller.getKeySlotID()))
            self.setChildElementOptionalBooleanValue(child_element, "KEY-SLOT-ONLY-ENABLED", controller.getKeySlotOnlyEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "KEY-SLOT-USED-FOR-START-UP", controller.getKeySlotUsedForStartUp())
            self.setChildElementOptionalBooleanValue(child_element, "KEY-SLOT-USED-FOR-SYNC", controller.getKeySlotUsedForSync())
            self.setChildElementOptionalIntegerValue(child_element, "LATEST-TX", controller.getLatestTX())
            self.setChildElementOptionalIntegerValue(child_element, "LISTEN-TIMEOUT", controller.getListenTimeout())
            self.setChildElementOptionalIntegerValue(child_element, "MACRO-INITIAL-OFFSET-A", controller.getMacroInitialOffsetA())
            self.setChildElementOptionalIntegerValue(child_element, "MACRO-INITIAL-OFFSET-B", controller.getMacroInitialOffsetB())
            self.setChildElementOptionalIntegerValue(child_element, "MAXIMUM-DYNAMIC-PAYLOAD-LENGTH", controller.getMaximumDynamicPayloadLength())
            self.setChildElementOptionalIntegerValue(child_element, "MICRO-INITIAL-OFFSET-A", controller.getMicroInitialOffsetA())
            self.setChildElementOptionalIntegerValue(child_element, "MICRO-INITIAL-OFFSET-B", controller.getMicroInitialOffsetB())
            self.setChildElementOptionalIntegerValue(child_element, "MICRO-PER-CYCLE", controller.getMicroPerCycle())
            self.setChildElementOptionalTimeValue(child_element, "MICROTICK-DURATION", controller.getMicrotickDuration())
            self.setChildElementOptionalBooleanValue(child_element, "NM-VECTOR-EARLY-UPDATE", controller.getNmVectorEarlyUpdate())
            self.setChildElementOptionalIntegerValue(child_element, "OFFSET-CORRECTION-OUT", controller.getOffsetCorrectionOut())
            self.setChildElementOptionalIntegerValue(child_element, "RATE-CORRECTION-OUT", controller.getRateCorrectionOut())
            self.setChildElementOptionalIntegerValue(child_element, "SAMPLES-PER-MICROTICK", controller.getSamplesPerMicrotick())
            self.setChildElementOptionalPositiveInteger(child_element, "SECOND-KEY-SLOT-ID", cast(Integer, controller.getSecondKeySlotId()))
            self.setChildElementOptionalBooleanValue(child_element, "TWO-KEY-SLOT-MODE", controller.getTwoKeySlotMode())
            self.setChildElementOptionalIntegerValue(child_element, "WAKE-UP-PATTERN", controller.getWakeUpPattern())

    def writeDescribable(self, element: ET.Element, desc: Describable):
        self.writeARObject(element, desc)
        self.setMultiLanguageOverviewParagraph(element, "DESC", desc.getDesc())
        self.setChildElementOptionalCategoryString(element, "CATEGORY", desc.getCategory())
        self.writeDocumentationBlock(element, "INTRODUCTION", desc.getIntroduction())
        self.setAdminData(element, desc.getAdminData())

    def writeSwAxisType(self, element: ET.Element, axis_type: SwAxisType):
        if axis_type is not None:
            child_element = ET.SubElement(element, "SW-AXIS-TYPE")
            self.writeIdentifiable(child_element, axis_type)
            self.writeDocumentationBlock(child_element, "SW-GENERIC-AXIS-DESC", axis_type.getSwGenericAxisDesc())
            param_types = axis_type.getSwGenericAxisParamTypes()
            if len(param_types) > 0:
                wrapper = ET.SubElement(child_element, "SW-GENERIC-AXIS-PARAM-TYPES")
                for param_type in param_types:
                    self.setSwGenericAxisParamType(wrapper, param_type)

    def writeAliasNameAssignment(self, element: ET.Element, assignment: AliasNameAssignment):
        self.setChildElementOptionalString(element, "SHORT-LABEL", assignment.getShortLabel())
        self.setMultiLongName(element, "LABEL", assignment.getLabel())
        self.setChildElementOptionalRefType(element, "IDENTIFIABLE-REF", assignment.getIdentifiableRef())
        self.setChildElementOptionalRefType(element, "FLAT-INSTANCE-REF", assignment.getFlatInstanceRef())

    def writeAliasNameSet(self, element: ET.Element, alias_set: AliasNameSet):
        if alias_set is not None:
            child_element = ET.SubElement(element, "ALIAS-NAME-SET")
            self.writeIdentifiable(child_element, alias_set)
            # The XSD ALIAS-NAME-SET group wraps the assignments in an ALIAS-NAMES
            # element (AUTOSAR_00052.xsd, choice of ALIAS-NAME-ASSIGNMENT); bare
            # assignments under the set are schema-invalid.
            names_element = ET.SubElement(child_element, "ALIAS-NAMES")
            for assignment in alias_set.getAliasNames():
                assignment_element = ET.SubElement(names_element, "ALIAS-NAME-ASSIGNMENT")
                self.writeAliasNameAssignment(assignment_element, assignment)

    def writeARPackageElement(self, element: ET.Element, ar_element: Referrable):
        if isinstance(ar_element, AliasNameSet):
            self.writeAliasNameSet(element, ar_element)
        elif isinstance(ar_element, ApplicationInterface):
            self.writeApplicationInterface(element, ar_element)
        elif isinstance(ar_element, ApplicationPartition):
            self.writeApplicationPartition(element, ar_element)
        elif isinstance(ar_element, BuildActionManifest):
            self.writeBuildActionManifest(element, ar_element)
        elif isinstance(ar_element, CalibrationParameterValueSet):
            self.writeCalibrationParameterValueSet(element, ar_element)
        elif isinstance(ar_element, Collection):
            self.writeCollection(element, ar_element)
        elif isinstance(ar_element, AclPermission):
            self.writeAclPermission(element, ar_element)
        elif isinstance(ar_element, AclObjectSet):
            self.writeAclObjectSet(element, ar_element)
        elif isinstance(ar_element, AclOperation):
            self.writeAclOperation(element, ar_element)
        elif isinstance(ar_element, AclRole):
            self.writeAclRole(element, ar_element)
        elif isinstance(ar_element, LifeCycleStateDefinitionGroup):
            self.writeLifeCycleStateDefinitionGroup(element, ar_element)
        elif isinstance(ar_element, ViewMapSet):
            self.writeViewMapSet(element, ar_element)
        elif isinstance(ar_element, RapidPrototypingScenario):
            self.writeRapidPrototypingScenario(element, ar_element)
        elif isinstance(ar_element, ComplexDeviceDriverSwComponentType):
            self.writeComplexDeviceDriverSwComponentType(element, ar_element)
        elif isinstance(ar_element, SwcImplementation):
            self.writeSwcImplementation(element, ar_element)
        elif isinstance(ar_element, TcpOptionFilterSet):
            self.writeTcpOptionFilterSet(element, ar_element)
        elif isinstance(ar_element, DdsCpConfig):
            self.writeDdsCpConfig(element, ar_element)
        elif isinstance(ar_element, IPv6ExtHeaderFilterSet):
            self.writeIPv6ExtHeaderFilterSet(element, ar_element)
        elif isinstance(ar_element, CompositionSwComponentType):
            self.writeCompositionSwComponentType(element, ar_element)
        elif isinstance(ar_element, ParameterSwComponentType):
            self.writeParameterSwComponentType(element, ar_element)
        elif isinstance(ar_element, ApplicationDeferredDataType):
            self.writeApplicationDeferredDataType(element, ar_element)
        elif isinstance(ar_element, ApplicationPrimitiveDataType):
            self.writeApplicationPrimitiveDataType(element, ar_element)
        elif isinstance(ar_element, ApplicationRecordDataType):
            self.writeApplicationRecordDataType(element, ar_element)
        elif isinstance(ar_element, SwBaseType):
            self.writeSwBaseType(element, ar_element)
        elif isinstance(ar_element, CompuMethod):
            self.writeCompuMethod(element, ar_element)
        elif isinstance(ar_element, ConstantSpecification):
            self.writeConstantSpecification(element, ar_element)
        elif isinstance(ar_element, DataConstr):
            self.writeDataConstr(element, ar_element)
        elif isinstance(ar_element, EndToEndProtectionSet):
            self.writeEndToEndProtectionSet(element, ar_element)
        elif isinstance(ar_element, SenderReceiverInterface):
            self.writeSenderReceiverInterface(element, ar_element)
        elif isinstance(ar_element, Unit):
            self.writeUnit(element, ar_element)
        elif isinstance(ar_element, UnitGroup):
            self.writeUnitGroup(element, ar_element)
        elif isinstance(ar_element, BswModuleDescription):
            self.writeBswModuleDescription(element, ar_element)
        elif isinstance(ar_element, BswModuleEntry):
            self.writeBswModuleEntry(element, ar_element)
        elif isinstance(ar_element, BswEntryRelationshipSet):
            self.writeBswEntryRelationshipSet(element, ar_element)
        elif isinstance(ar_element, SwcBswMapping):
            self.writeSwcBswMapping(element, ar_element)
        elif isinstance(ar_element, BswImplementation):
            self.writeBswImplementation(element, ar_element)
        elif isinstance(ar_element, ImplementationDataType):
            self.writeImplementationDataType(element, ar_element)
        elif isinstance(ar_element, ClientServerInterface):
            self.writeClientServerInterface(element, ar_element)
        elif isinstance(ar_element, ApplicationSwComponentType):
            self.writeApplicationSwComponentType(element, ar_element)
        elif isinstance(ar_element, EcuAbstractionSwComponentType):
            self.writeEcuAbstractionSwComponentType(element, ar_element)
        elif isinstance(ar_element, ApplicationArrayDataType):
            self.writeApplicationArrayDataType(element, ar_element)
        elif isinstance(ar_element, SwRecordLayout):
            self.writeSwRecordLayout(element, ar_element)
        elif isinstance(ar_element, SwAddrMethod):
            self.writeSwAddrMethod(element, ar_element)
        elif isinstance(ar_element, TriggerInterface):
            self.writeTriggerInterface(element, ar_element)
        elif isinstance(ar_element, ServiceSwComponentType):
            self.writeServiceSwComponentType(element, ar_element)
        elif isinstance(ar_element, SensorActuatorSwComponentType):
            self.writeSensorActuatorSwComponentType(element, ar_element)
        elif isinstance(ar_element, NvBlockSwComponentType):
            self.writeNvBlockSwComponentType(element, ar_element)
        elif isinstance(ar_element, ServiceProxySwComponentType):
            self.writeServiceProxySwComponentType(element, ar_element)
        elif isinstance(ar_element, DataTypeMappingSet):
            self.writeDataTypeMappingSet(element, ar_element)
        elif isinstance(ar_element, ModeDeclarationGroup):
            self.writeModeDeclarationGroup(element, ar_element)
        elif isinstance(ar_element, ModeSwitchInterface):
            self.writeModeSwitchInterface(element, ar_element)
        elif isinstance(ar_element, SwcTiming):
            self.writeSwcTiming(element, ar_element)
        elif isinstance(ar_element, IdsmProperties):
            self.writeIdsmProperties(element, ar_element)
        elif isinstance(ar_element, PostBuildVariantCriterionValueSet):
            self.writePostBuildVariantCriterionValueSet(element, ar_element)
        elif isinstance(ar_element, LogAndTraceMessageCollectionSet):
            self.writeLogAndTraceMessageCollectionSet(element, ar_element)
        elif isinstance(ar_element, DataExchangePoint):
            self.writeDataExchangePoint(element, ar_element)
        elif isinstance(ar_element, IdsDesign):
            self.writeIdsDesign(element, ar_element)
        elif isinstance(ar_element, SecurityEventContextMappingBswModule):
            self.writeSecurityEventContextMappingBswModule(element, ar_element)
        elif isinstance(ar_element, SecurityEventContextMappingFunctionalCluster):
            self.writeSecurityEventContextMappingFunctionalCluster(element, ar_element)
        elif isinstance(ar_element, SecurityEventContextMappingCommConnector):
            self.writeSecurityEventContextMappingCommConnector(element, ar_element)
        elif isinstance(ar_element, SecurityEventContextMappingApplication):
            self.writeSecurityEventContextMappingApplication(element, ar_element)
        elif isinstance(ar_element, SecurityEventDefinition):
            self.writeSecurityEventDefinition(element, ar_element)
        elif isinstance(ar_element, SecurityEventFilterChain):
            self.writeSecurityEventFilterChain(element, ar_element)
        elif isinstance(ar_element, IdsmInstance):
            self.writeIdsmInstance(element, ar_element)
        elif isinstance(ar_element, VfbTiming):
            self.writeVfbTiming(element, ar_element)
        elif isinstance(ar_element, FMFeature):
            self.writeFMFeature(element, ar_element)
        elif isinstance(ar_element, FMFeatureModel):
            self.writeFMFeatureModel(element, ar_element)
        elif isinstance(ar_element, FMFeatureSelectionSet):
            self.writeFMFeatureSelectionSet(element, ar_element)
        elif isinstance(ar_element, FMFeatureMap):
            self.writeFMFeatureMap(element, ar_element)
        elif isinstance(ar_element, SystemTiming):
            self.writeSystemTiming(element, ar_element)
        elif isinstance(ar_element, BswModuleTiming):
            self.writeBswModuleTiming(element, ar_element)
        elif isinstance(ar_element, BswCompositionTiming):
            self.writeBswCompositionTiming(element, ar_element)
        elif isinstance(ar_element, EcuTiming):
            self.writeEcuTiming(element, ar_element)
        elif isinstance(ar_element, TDCpSoftwareClusterMappingSet):
            self.writeTDCpSoftwareClusterMappingSet(element, ar_element)
        elif isinstance(ar_element, LinUnconditionalFrame):
            self.writeLinUnconditionalFrame(element, ar_element)
        elif isinstance(ar_element, LinSporadicFrame):
            self.writeLinSporadicFrame(element, ar_element)
        elif isinstance(ar_element, LinEventTriggeredFrame):
            self.writeLinEventTriggeredFrame(element, ar_element)
        elif isinstance(ar_element, NmConfig):
            self.writeNmConfig(element, ar_element)
        elif isinstance(ar_element, NmPdu):
            self.writeNmPdu(element, ar_element)
        elif isinstance(ar_element, NPdu):
            self.writeNPdu(element, ar_element)
        elif isinstance(ar_element, ComFindServiceGrant):
            self.writeComFindServiceGrant(element, "COM-FIND-SERVICE-GRANT", ar_element)
        elif isinstance(ar_element, ComFindServiceGrantDesign):
            self.writeComFindServiceGrantDesign(element, "COM-FIND-SERVICE-GRANT-DESIGN", ar_element)
        elif isinstance(ar_element, XcpPdu):
            self.writeXcpPdu(element, ar_element)
        elif isinstance(ar_element, SerializationTechnology):
            self.writeSerializationTechnology(element, ar_element)
        elif isinstance(ar_element, DcmIPdu):
            self.writeDcmIPdu(element, ar_element)
        elif isinstance(ar_element, J1939DcmIPdu):
            self.writeJ1939DcmIPdu(element, ar_element)
        elif isinstance(ar_element, SecuredIPdu):
            self.writeSecuredIPdu(element, ar_element)
        elif isinstance(ar_element, ContainerIPdu):
            self.writeContainerIPdu(element, ar_element)
        elif isinstance(ar_element, CanTpConfig):
            self.writeCanTpConfig(element, ar_element)
        elif isinstance(ar_element, LinTpConfig):
            self.writeLinTpConfig(element, ar_element)
        elif isinstance(ar_element, FlexrayTpConfig):
            self.writeFlexrayTpConfig(element, ar_element)
        elif isinstance(ar_element, FlexrayArTpConfig):
            self.writeFlexrayArTpConfig(element, ar_element)
        elif isinstance(ar_element, EthTpConfig):
            self.writeEthTpConfig(element, ar_element)
        elif isinstance(ar_element, SomeipTpConfig):
            self.writeSomeipTpConfig(element, ar_element)
        elif isinstance(ar_element, J1939TpConfig):
            self.writeJ1939TpConfig(element, ar_element)
        elif isinstance(ar_element, IEEE1722TpCrfConnection):
            self.writeIEEE1722TpCrfConnection(element, ar_element)
        elif isinstance(ar_element, IEEE1722TpAafConnection):
            self.writeIEEE1722TpAafConnection(element, ar_element)
        elif isinstance(ar_element, IEEE1722TpIidcConnection):
            self.writeIEEE1722TpIidcConnection(element, ar_element)
        elif isinstance(ar_element, IEEE1722TpRvfConnection):
            self.writeIEEE1722TpRvfConnection(element, ar_element)
        elif isinstance(ar_element, IEEE1722TpAcfConnection):
            self.writeIEEE1722TpAcfConnection(element, ar_element)
        elif isinstance(ar_element, IEEE1722TpConfig):
            self.writeIEEE1722TpConfig(element, ar_element)
        elif isinstance(ar_element, LinCluster):
            self.writeLinCluster(element, ar_element)
        elif isinstance(ar_element, CanCluster):
            self.writeCanCluster(element, ar_element)
        elif isinstance(ar_element, TtcanCluster):
            self.writeTtcanCluster(element, ar_element)
        elif isinstance(ar_element, J1939Cluster):
            self.writeJ1939Cluster(element, ar_element)
        elif isinstance(ar_element, J1939ControllerApplication):
            self.writeJ1939ControllerApplication(element, ar_element)
        elif isinstance(ar_element, UserDefinedCluster):
            self.writeUserDefinedCluster(element, ar_element)
        elif isinstance(ar_element, CanFrame):
            self.writeCanFrame(element, ar_element)
        elif isinstance(ar_element, Gateway):
            self.writeGateway(element, ar_element)
        elif isinstance(ar_element, ISignal):
            self.writeISignal(element, ar_element)
        elif isinstance(ar_element, ClientIdDefinitionSet):
            self.writeClientIdDefinitionSet(element, ar_element)
        elif isinstance(ar_element, CpSoftwareCluster):
            self.writeCpSoftwareCluster(element, ar_element)
        elif isinstance(ar_element, CpSoftwareClusterMappingSet):
            self.writeCpSoftwareClusterMappingSet(element, ar_element)
        elif isinstance(ar_element, InterpolationRoutineMappingSet):
            self.writeInterpolationRoutineMappingSet(element, ar_element)
        elif isinstance(ar_element, System):
            self.writeSystem(element, ar_element)
        elif isinstance(ar_element, EcuInstance):
            self.writeEcuInstance(element, ar_element)
        elif isinstance(ar_element, ConsumedProvidedServiceInstanceGroup):
            self.writeConsumedProvidedServiceInstanceGroup(element, ar_element)
        elif isinstance(ar_element, ISignalIPdu):
            self.writeISignalIPdu(element, ar_element)
        elif isinstance(ar_element, SystemSignal):
            self.writeSystemSignal(element, ar_element)
        elif isinstance(ar_element, SignalServiceTranslationPropsSet):
            self.writeSignalServiceTranslationPropsSet(element, ar_element)
        elif isinstance(ar_element, TransformationPropsSet):
            self.writeTransformationPropsSet(element, ar_element)
        elif isinstance(ar_element, GlobalTimeDomain):
            self.writeGlobalTimeDomain(element, ar_element)
        elif isinstance(ar_element, CpSoftwareClusterResourcePool):
            self.writeCpSoftwareClusterResourcePool(element, ar_element)
        elif isinstance(ar_element, CpSoftwareClusterBinaryManifestDescriptor):
            self.writeCpSoftwareClusterBinaryManifestDescriptor(element, ar_element)
        elif isinstance(ar_element, ParameterInterface):
            self.writeParameterInterface(element, ar_element)
        elif isinstance(ar_element, NvDataInterface):
            self.writeNvDataInterface(element, ar_element)
        elif isinstance(ar_element, GenericEthernetFrame):
            self.writeGenericEthernetFrame(element, ar_element)
        elif isinstance(ar_element, UserDefinedEthernetFrame):
            self.writeUserDefinedEthernetFrame(element, ar_element)
        elif isinstance(ar_element, Ieee1722TpEthernetFrame):
            self.writeIeee1722TpEthernetFrame(element, ar_element)
        elif isinstance(ar_element, LifeCycleInfoSet):
            self.writeLifeCycleInfoSet(element, ar_element)
        elif isinstance(ar_element, PhysicalDimension):
            self.writePhysicalDimension(element, ar_element)
        elif isinstance(ar_element, PhysicalDimensionMappingSet):
            self.writePhysicalDimensionMappingSet(element, ar_element)
        elif isinstance(ar_element, FlatMap):
            self.writeFlatMap(element, ar_element)
        elif isinstance(ar_element, PortInterfaceMappingSet):
            self.writePortInterfaceMappingSet(element, ar_element)
        elif isinstance(ar_element, CouplingElement):
            self.writeCouplingElement(element, ar_element)
        elif isinstance(ar_element, EthernetCluster):
            self.writeEthernetCluster(element, ar_element)
        elif isinstance(ar_element, EthernetWakeupSleepOnDatalineConfigSet):
            self.writeEthernetWakeupSleepOnDatalineConfigSet(element, ar_element)
        elif isinstance(ar_element, MacSecGlobalKayProps):
            self.writeMacSecGlobalKayProps(element, ar_element)
        elif isinstance(ar_element, MacSecParticipantSet):
            self.writeMacSecParticipantSet(element, ar_element)
        elif isinstance(ar_element, ISignalIPduGroup):
            self.writeISignalIPduGroup(element, ar_element)
        elif isinstance(ar_element, PdurIPduGroup):
            self.writePdurIPduGroup(element, ar_element)
        elif isinstance(ar_element, DiagnosticConnection):
            self.writeDiagnosticConnection(element, ar_element)
        elif isinstance(ar_element, DiagnosticContributionSet):
            self.writeDiagnosticContributionSet(element, ar_element)
        elif isinstance(ar_element, DiagnosticCustomServiceClass):
            self.writeDiagnosticCustomServiceClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticCustomServiceInstance):
            self.writeDiagnosticCustomServiceInstance(element, ar_element)
        elif isinstance(ar_element, DiagnosticOperationCycle):
            self.writeDiagnosticOperationCycle(element, ar_element)
        elif isinstance(ar_element, DiagnosticProtocol):
            self.writeDiagnosticProtocol(element, ar_element)
        elif isinstance(ar_element, DiagnosticServiceTable):
            self.writeDiagnosticServiceTable(element, ar_element)
        elif isinstance(ar_element, DiagnosticDataIdentifier):
            self.writeDiagnosticDataIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticDataIdentifierSet):
            self.writeDiagnosticDataIdentifierSet(element, ar_element)
        elif isinstance(ar_element, DiagnosticDynamicDataIdentifier):
            self.writeDiagnosticDynamicDataIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticDynamicallyDefineDataIdentifier):
            self.writeDiagnosticDynamicallyDefineDataIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticDynamicallyDefineDataIdentifierClass):
            self.writeDiagnosticDynamicallyDefineDataIdentifierClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticEcuInstanceProps):
            self.writeDiagnosticEcuInstanceProps(element, ar_element)
        elif isinstance(ar_element, DiagnosticSession):
            self.writeDiagnosticSession(element, ar_element)
        elif isinstance(ar_element, DiagnosticSessionControl):
            self.writeDiagnosticSessionControl(element, ar_element)
        elif isinstance(ar_element, DiagnosticSessionControlClass):
            self.writeDiagnosticSessionControlClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticSecurityAccessClass):
            self.writeDiagnosticSecurityAccessClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticSecurityAccess):
            self.writeDiagnosticSecurityAccess(element, ar_element)
        elif isinstance(ar_element, DiagnosticSecurityLevel):
            self.writeDiagnosticSecurityLevel(element, ar_element)
        elif isinstance(ar_element, DiagnosticEnvironmentalCondition):
            self.writeDiagnosticEnvironmentalCondition(element, ar_element)
        else:
            self.writeARPackageElementRest(element, ar_element)

    def writeARPackageElementRest(self, element: ET.Element, ar_element: Referrable):
        if isinstance(ar_element, DiagnosticAccessPermission):
            self.writeDiagnosticAccessPermission(element, ar_element)
        elif isinstance(ar_element, DiagnosticAging):
            self.writeDiagnosticAging(element, ar_element)
        elif isinstance(ar_element, DiagnosticAuthRole):
            self.writeDiagnosticAuthRole(element, ar_element)
        elif isinstance(ar_element, DiagnosticAuthenticationClass):
            self.writeDiagnosticAuthenticationClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticAuthenticationConfiguration):
            self.writeDiagnosticAuthenticationConfiguration(element, ar_element)
        elif isinstance(ar_element, DiagnosticAuthTransmitCertificate):
            self.writeDiagnosticAuthTransmitCertificate(element, ar_element)
        elif isinstance(ar_element, DiagnosticDeAuthentication):
            self.writeDiagnosticDeAuthentication(element, ar_element)
        elif isinstance(ar_element, DiagnosticClearDiagnosticInformation):
            self.writeDiagnosticClearDiagnosticInformation(element, ar_element)
        elif isinstance(ar_element, DiagnosticClearDiagnosticInformationClass):
            self.writeDiagnosticClearDiagnosticInformationClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticClearResetEmissionRelatedInfoClass):
            self.writeDiagnosticClearResetEmissionRelatedInfoClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticComControl):
            self.writeDiagnosticComControl(element, ar_element)
        elif isinstance(ar_element, DiagnosticComControlClass):
            self.writeDiagnosticComControlClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticControlDTCSetting):
            self.writeDiagnosticControlDTCSetting(element, ar_element)
        elif isinstance(ar_element, DiagnosticControlDTCSettingClass):
            self.writeDiagnosticControlDTCSettingClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticEcuReset):
            self.writeDiagnosticEcuReset(element, ar_element)
        elif isinstance(ar_element, DiagnosticEcuResetClass):
            self.writeDiagnosticEcuResetClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticEnableCondition):
            self.writeDiagnosticEnableCondition(element, ar_element)
        elif isinstance(ar_element, DiagnosticEnableConditionGroup):
            self.writeDiagnosticEnableConditionGroup(element, ar_element)
        elif isinstance(ar_element, DiagnosticEvent):
            self.writeDiagnosticEvent(element, ar_element)
        elif isinstance(ar_element, DiagnosticExtendedDataRecord):
            self.writeDiagnosticExtendedDataRecord(element, ar_element)
        elif isinstance(ar_element, DiagnosticFreezeFrame):
            self.writeDiagnosticFreezeFrame(element, ar_element)
        elif isinstance(ar_element, DiagnosticFunctionIdentifier):
            self.writeDiagnosticFunctionIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticIndicator):
            self.writeDiagnosticIndicator(element, ar_element)
        elif isinstance(ar_element, DiagnosticIOControl):
            self.writeDiagnosticIOControl(element, ar_element)
        elif isinstance(ar_element, DiagnosticIoControlClass):
            self.writeDiagnosticIoControlClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticIumpr):
            self.writeDiagnosticIumpr(element, ar_element)
        elif isinstance(ar_element, DiagnosticIumprDenominatorGroup):
            self.writeDiagnosticIumprDenominatorGroup(element, ar_element)
        elif isinstance(ar_element, DiagnosticIumprGroup):
            self.writeDiagnosticIumprGroup(element, ar_element)
        elif isinstance(ar_element, DiagnosticMeasurementIdentifier):
            self.writeDiagnosticMeasurementIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticMemoryDestinationPrimary):
            self.writeDiagnosticMemoryDestinationPrimary(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadDataByIdentifierClass):
            self.writeDiagnosticReadDataByIdentifierClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticWriteDataByIdentifierClass):
            self.writeDiagnosticWriteDataByIdentifierClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticWriteMemoryByAddressClass):
            self.writeDiagnosticWriteMemoryByAddressClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadScalingDataByIdentifierClass):
            self.writeDiagnosticReadScalingDataByIdentifierClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadDTCInformation):
            self.writeDiagnosticReadDTCInformation(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadDTCInformationClass):
            self.writeDiagnosticReadDTCInformationClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadMemoryByAddressClass):
            self.writeDiagnosticReadMemoryByAddressClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticTransferExitClass):
            self.writeDiagnosticTransferExitClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticDataTransferClass):
            self.writeDiagnosticDataTransferClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestControlOfOnBoardDeviceClass):
            self.writeDiagnosticRequestControlOfOnBoardDeviceClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestCurrentPowertrainDataClass):
            self.writeDiagnosticRequestCurrentPowertrainDataClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestDownloadClass):
            self.writeDiagnosticRequestDownloadClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestEmissionRelatedDTCPermanentStatusClass):
            self.writeDiagnosticRequestEmissionRelatedDTCPermanentStatusClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestEmissionRelatedDTCClass):
            self.writeDiagnosticRequestEmissionRelatedDTCClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestUploadClass):
            self.writeDiagnosticRequestUploadClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestVehicleInfoClass):
            self.writeDiagnosticRequestVehicleInfoClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestFileTransferClass):
            self.writeDiagnosticRequestFileTransferClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestOnBoardMonitoringTestResultsClass):
            self.writeDiagnosticRequestOnBoardMonitoringTestResultsClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRequestPowertrainFreezeFrameDataClass):
            self.writeDiagnosticRequestPowertrainFreezeFrameDataClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticResponseOnEvent):
            self.writeDiagnosticResponseOnEvent(element, ar_element)
        elif isinstance(ar_element, DiagnosticResponseOnEventClass):
            self.writeDiagnosticResponseOnEventClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticRoutine):
            self.writeDiagnosticRoutine(element, ar_element)
        elif isinstance(ar_element, DiagnosticRoutineControl):
            self.writeDiagnosticRoutineControl(element, ar_element)
        elif isinstance(ar_element, DiagnosticRoutineControlClass):
            self.writeDiagnosticRoutineControlClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticStorageCondition):
            self.writeDiagnosticStorageCondition(element, ar_element)
        elif isinstance(ar_element, DiagnosticStorageConditionGroup):
            self.writeDiagnosticStorageConditionGroup(element, ar_element)
        elif isinstance(ar_element, DiagnosticTroubleCodeJ1939):
            self.writeDiagnosticTroubleCodeJ1939(element, ar_element)
        elif isinstance(ar_element, DiagnosticTroubleCodeGroup):
            self.writeDiagnosticTroubleCodeGroup(element, ar_element)
        elif isinstance(ar_element, DiagnosticProofOfOwnership):
            self.writeDiagnosticProofOfOwnership(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadDataByIdentifier):
            self.writeDiagnosticReadDataByIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadDataByPeriodicID):
            self.writeDiagnosticReadDataByPeriodicID(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadDataByPeriodicIDClass):
            self.writeDiagnosticReadDataByPeriodicIDClass(element, ar_element)
        elif isinstance(ar_element, DiagnosticWriteDataByIdentifier):
            self.writeDiagnosticWriteDataByIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticReadScalingDataByIdentifier):
            self.writeDiagnosticReadScalingDataByIdentifier(element, ar_element)
        elif isinstance(ar_element, DiagnosticVerifyCertificateBidirectional):
            self.writeDiagnosticVerifyCertificateBidirectional(element, ar_element)
        elif isinstance(ar_element, DiagnosticVerifyCertificateUnidirectional):
            self.writeDiagnosticVerifyCertificateUnidirectional(element, ar_element)
        elif ar_element.__class__.__name__.startswith("Diagnostic"):
            if not self.writeDiagnosticElement(element, ar_element):
                self.notImplemented("Unsupported Elements of ARPackage <%s>" % type(ar_element))
        elif isinstance(ar_element, CpSwClusterToDiagEventMapping):
            self.writeCpSwClusterToDiagEventMapping(element, ar_element)
        elif isinstance(ar_element, CpSwClusterResourceToDiagDataElemMapping):
            self.writeCpSwClusterResourceToDiagDataElemMapping(element, ar_element)
        elif isinstance(ar_element, CpSwClusterToDiagRoutineSubfunctionMapping):
            self.writeCpSwClusterToDiagRoutineSubfunctionMapping(element, ar_element)
        elif isinstance(ar_element, CpSwClusterResourceToDiagFunctionIdMapping):
            self.writeCpSwClusterResourceToDiagFunctionIdMapping(element, ar_element)
        elif isinstance(ar_element, DltContext):
            self.writeDltContext(element, ar_element)
        elif isinstance(ar_element, DltEcu):
            self.writeDltEcu(element, ar_element)
        elif isinstance(ar_element, Documentation):
            self.writeDocumentation(element, ar_element)
        elif isinstance(ar_element, MultiplexedIPdu):
            self.writeMultiplexedIPdu(element, ar_element)
        elif isinstance(ar_element, UserDefinedIPdu):
            self.writeUserDefinedIPdu(element, ar_element)
        elif isinstance(ar_element, UserDefinedPdu):
            self.writeUserDefinedPdu(element, ar_element)
        elif isinstance(ar_element, GeneralPurposePdu):
            self.writeGeneralPurposePdu(element, ar_element)
        elif isinstance(ar_element, GeneralPurposeIPdu):
            self.writeGeneralPurposeIPdu(element, ar_element)
        elif isinstance(ar_element, SecureCommunicationPropsSet):
            self.writeSecureCommunicationPropsSet(element, ar_element)
        elif isinstance(ar_element, CryptoEllipticCurveProps):
            self.writeCryptoEllipticCurveProps(element, ar_element)
        elif isinstance(ar_element, CryptoSignatureScheme):
            self.writeCryptoSignatureScheme(element, ar_element)
        elif isinstance(ar_element, CryptoServiceCertificate):
            self.writeCryptoServiceCertificate(element, ar_element)
        elif isinstance(ar_element, IPSecConfigProps):
            self.writeIPSecConfigProps(element, ar_element)
        elif isinstance(ar_element, CryptoServicePrimitive):
            self.writeCryptoServicePrimitive(element, ar_element)
        elif isinstance(ar_element, CryptoServiceKey):
            self.writeCryptoServiceKey(element, ar_element)
        elif isinstance(ar_element, CryptoServiceQueue):
            self.writeCryptoServiceQueue(element, ar_element)
        elif isinstance(ar_element, GeneralPurposeConnection):
            self.writeGeneralPurposeConnection(element, ar_element)
        elif isinstance(ar_element, SoAdRoutingGroup):
            self.writeSoAdRoutingGroup(element, ar_element)
        elif isinstance(ar_element, CanXlProps):
            self.writeCanXlProps(element, ar_element)
        elif isinstance(ar_element, SomeipSdServerServiceInstanceConfig):
            self.writeSomeipSdServerServiceInstanceConfig(element, ar_element)
        elif isinstance(ar_element, ServiceInstanceCollectionSet):
            self.writeServiceInstanceCollectionSet(element, ar_element)
        elif isinstance(ar_element, SocketConnectionIpduIdentifierSet):
            self.writeSocketConnectionIpduIdentifierSet(element, ar_element)
        elif isinstance(ar_element, SomeipSdClientServiceInstanceConfig):
            self.writeSomeipSdClientServiceInstanceConfig(element, ar_element)
        elif isinstance(ar_element, SomeipSdClientEventGroupTimingConfig):
            self.writeSomeipSdClientEventGroupTimingConfig(element, ar_element)
        elif isinstance(ar_element, SomeipSdServerEventGroupTimingConfig):
            self.writeSomeipSdServerEventGroupTimingConfig(element, ar_element)
        elif isinstance(ar_element, DoIpTpConfig):
            self.writeDoIpTpConfig(element, ar_element)
        elif isinstance(ar_element, HwElement):
            self.writeHwElement(element, ar_element)
        elif isinstance(ar_element, HwCategory):
            self.writeHwCategory(element, ar_element)
        elif isinstance(ar_element, HwType):
            self.writeHwType(element, ar_element)
        elif isinstance(ar_element, DataTransformationSet):
            self.writeDataTransformationSet(element, ar_element)
        elif isinstance(ar_element, E2EProfileCompatibilityProps):
            self.writeE2EProfileCompatibilityProps(element, ar_element)
        elif isinstance(ar_element, SwAxisType):
            self.writeSwAxisType(element, ar_element)
        elif isinstance(ar_element, TlvDataIdDefinitionSet):
            self.writeTlvDataIdDefinitionSet(element, ar_element)
        elif isinstance(ar_element, FlexrayFrame):
            self.writeFlexrayFrame(element, ar_element)
        elif isinstance(ar_element, ISignalGroup):
            self.writeISignalGroup(element, ar_element)
        elif isinstance(ar_element, SystemSignalGroup):
            self.writeSystemSignalGroup(element, ar_element)
        elif isinstance(ar_element, FlexrayCluster):
            self.writeFlexrayCluster(element, ar_element)
        elif isinstance(ar_element, KeywordSet):
            self.writeKeywordSet(element, ar_element)
        elif isinstance(ar_element, PortPrototypeBlueprint):
            self.writePortPrototypeBlueprint(element, ar_element)
        elif isinstance(ar_element, ModeDeclarationMappingSet):
            self.writeModeDeclarationMappingSet(element, ar_element)
        elif isinstance(ar_element, EcucModuleDef):
            self.writeEcucModuleDef(element, ar_element)
        elif isinstance(ar_element, EcucDefinitionCollection):
            self.writeEcucDefinitionCollection(element, ar_element)
        elif isinstance(ar_element, EcucDestinationUriDefSet):
            self.writeEcucDestinationUriDefSet(element, ar_element)
        elif isinstance(ar_element, EcucModuleConfigurationValues):
            self.writeEcucModuleConfigurationValues(element, ar_element)
        elif isinstance(ar_element, ModuleConfiguration):
            self.writeModuleConfiguration(element, ar_element)
        elif isinstance(ar_element, EcucValueCollection):
            self.writeEcucValueCollection(element, ar_element)
        elif isinstance(ar_element, EthIpProps):
            self.writeEthIpProps(element, ar_element)
        elif isinstance(ar_element, EthTcpIpProps):
            self.writeEthTcpIpProps(element, ar_element)
        elif isinstance(ar_element, EthTcpIpIcmpProps):
            self.writeEthTcpIpIcmpProps(element, ar_element)
        elif isinstance(ar_element, OsTaskProxy):
            self.writeOsTaskProxy(element, ar_element)
        elif isinstance(ar_element, SwSystemconst):
            self.writeSwSystemconst(element, ar_element)
        elif isinstance(ar_element, SwSystemconstantValueSet):
            self.writeSwSystemconstantValueSet(element, ar_element)
        elif isinstance(ar_element, PredefinedVariant):
            self.writePredefinedVariant(element, ar_element)
        elif isinstance(ar_element, EvaluatedVariantSet):
            self.writeEvaluatedVariantSet(element, ar_element)
        elif isinstance(ar_element, SdgDef):
            self.writeSdgDef(element, ar_element)
        elif isinstance(ar_element, PostBuildVariantCriterion):
            self.writePostBuildVariantCriterion(element, ar_element)
        elif isinstance(ar_element, McFunction):
            self.writeMcFunction(element, ar_element)
        elif isinstance(ar_element, McGroup):
            self.writeMcGroup(element, ar_element)
        elif isinstance(ar_element, DataPrototypeGroup):
            self.writeDataPrototypeGroup(element, ar_element)
        elif isinstance(ar_element, RunnableEntityGroup):
            self.writeRunnableEntityGroup(element, ar_element)
        elif isinstance(ar_element, BusMirrorChannelMappingCan):
            self.writeBusMirrorChannelMappingCan(element, ar_element)
        elif isinstance(ar_element, BusMirrorChannelMappingFlexray):
            self.writeBusMirrorChannelMappingFlexray(element, ar_element)
        elif isinstance(ar_element, BusMirrorChannelMappingIp):
            self.writeBusMirrorChannelMappingIp(element, ar_element)
        elif isinstance(ar_element, BusMirrorChannelMappingUserDefined):
            self.writeBusMirrorChannelMappingUserDefined(element, ar_element)
        elif isinstance(ar_element, FirewallRule):
            self.writeFirewallRule(element, ar_element)
        elif isinstance(ar_element, BlueprintMappingSet):
            self.writeBlueprintMappingSet(element, ar_element)
        elif isinstance(ar_element, ConstantSpecificationMappingSet):
            self.writeConstantSpecificationMappingSet(element, ar_element)
        elif isinstance(ar_element, StateDependentFirewall):
            self.writeStateDependentFirewall(element, ar_element)
        elif isinstance(ar_element, PlatformModuleEthernetEndpointConfiguration):
            self.writePlatformModuleEthernetEndpointConfiguration(element, ar_element)
        elif isinstance(ar_element, ConsistencyNeeds):
            self.writeConsistencyNeeds(element, ar_element)
        else:
            self.notImplemented("Unsupported Elements of ARPackage <%s>" % type(ar_element))

    def writeDiagnosticElement(self, element: ET.Element, ar_element: Referrable) -> bool:
        if isinstance(ar_element, DiagnosticConnection):
            self.writeDiagnosticConnection(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFimEventGroup):
            self.writeDiagnosticFimEventGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticJ1939ExpandedFreezeFrame):
            self.writeDiagnosticJ1939ExpandedFreezeFrame(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticJ1939FreezeFrame):
            self.writeDiagnosticJ1939FreezeFrame(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticJ1939Spn):
            self.writeDiagnosticJ1939Spn(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticTroubleCodeJ1939):
            self.writeDiagnosticTroubleCodeJ1939(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticTroubleCodeGroup):
            self.writeDiagnosticTroubleCodeGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticServiceDataMapping):
            self.writeDiagnosticServiceDataMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticServiceSwMapping):
            self.writeDiagnosticServiceSwMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEvent):
            self.writeDiagnosticEvent(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventPortMapping):
            self.writeDiagnosticEventPortMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticExtendedDataRecord):
            self.writeDiagnosticExtendedDataRecord(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFreezeFrame):
            self.writeDiagnosticFreezeFrame(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFunctionIdentifier):
            self.writeDiagnosticFunctionIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticIndicator):
            self.writeDiagnosticIndicator(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticIumpr):
            self.writeDiagnosticIumpr(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticIumprDenominatorGroup):
            self.writeDiagnosticIumprDenominatorGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticIumprGroup):
            self.writeDiagnosticIumprGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticOperationCycle):
            self.writeDiagnosticOperationCycle(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticOperationCyclePortMapping):
            self.writeDiagnosticOperationCyclePortMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticMeasurementIdentifier):
            self.writeDiagnosticMeasurementIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticMemoryDestinationPrimary):
            self.writeDiagnosticMemoryDestinationPrimary(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticMemoryIdentifier):
            self.writeDiagnosticMemoryIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticReadMemoryByAddress):
            self.writeDiagnosticReadMemoryByAddress(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticTransferExit):
            self.writeDiagnosticTransferExit(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticDataTransfer):
            self.writeDiagnosticDataTransfer(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestDownload):
            self.writeDiagnosticRequestDownload(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestUpload):
            self.writeDiagnosticRequestUpload(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestFileTransfer):
            self.writeDiagnosticRequestFileTransfer(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticParameterIdentifier):
            self.writeDiagnosticParameterIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestCurrentPowertrainData):
            self.writeDiagnosticRequestCurrentPowertrainData(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestPowertrainFreezeFrameData):
            self.writeDiagnosticRequestPowertrainFreezeFrameData(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticPowertrainFreezeFrame):
            self.writeDiagnosticPowertrainFreezeFrame(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestEmissionRelatedDTC):
            self.writeDiagnosticRequestEmissionRelatedDTC(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestEmissionRelatedDTCPermanentStatus):
            self.writeDiagnosticRequestEmissionRelatedDTCPermanentStatus(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticClearResetEmissionRelatedInfo):
            self.writeDiagnosticClearResetEmissionRelatedInfo(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestOnBoardMonitoringTestResults):
            self.writeDiagnosticRequestOnBoardMonitoringTestResults(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestControlOfOnBoardDevice):
            self.writeDiagnosticRequestControlOfOnBoardDevice(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticTestRoutineIdentifier):
            self.writeDiagnosticTestRoutineIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticTestResult):
            self.writeDiagnosticTestResult(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticRequestVehicleInfo):
            self.writeDiagnosticRequestVehicleInfo(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticInfoType):
            self.writeDiagnosticInfoType(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticWriteMemoryByAddress):
            self.writeDiagnosticWriteMemoryByAddress(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEnableConditionPortMapping):
            self.writeDiagnosticEnableConditionPortMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticStorageConditionPortMapping):
            self.writeDiagnosticStorageConditionPortMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAuthTransmitCertificateMapping):
            self.writeDiagnosticAuthTransmitCertificateMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSecurityEventReportingModeMapping):
            self.writeDiagnosticSecurityEventReportingModeMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticDemProvidedDataMapping):
            self.writeDiagnosticDemProvidedDataMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticMasterToSlaveEventMapping):
            self.writeDiagnosticMasterToSlaveEventMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToSecurityEventMapping):
            self.writeDiagnosticEventToSecurityEventMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticInhibitSourceEventMapping):
            self.writeDiagnosticInhibitSourceEventMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFimAliasEvent):
            self.writeDiagnosticFimAliasEvent(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFimAliasEventMapping):
            self.writeDiagnosticFimAliasEventMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFimAliasEventGroup):
            self.writeDiagnosticFimAliasEventGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFimAliasEventGroupMapping):
            self.writeDiagnosticFimAliasEventGroupMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToTroubleCodeJ1939Mapping):
            self.writeDiagnosticEventToTroubleCodeJ1939Mapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticTroubleCodeUdsToTroubleCodeObdMapping):
            self.writeDiagnosticTroubleCodeUdsToTroubleCodeObdMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticIumprToFunctionIdentifierMapping):
            self.writeDiagnosticIumprToFunctionIdentifierMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticJ1939SpnMapping):
            self.writeDiagnosticJ1939SpnMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticJ1939Node):
            self.writeDiagnosticJ1939Node(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticJ1939SwMapping):
            self.writeDiagnosticJ1939SwMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticFimFunctionMapping):
            self.writeDiagnosticFimFunctionMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToDebounceAlgorithmMapping):
            self.writeDiagnosticEventToDebounceAlgorithmMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToEnableConditionGroupMapping):
            self.writeDiagnosticEventToEnableConditionGroupMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToOperationCycleMapping):
            self.writeDiagnosticEventToOperationCycleMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToStorageConditionGroupMapping):
            self.writeDiagnosticEventToStorageConditionGroupMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEventToTroubleCodeUdsMapping):
            self.writeDiagnosticEventToTroubleCodeUdsMapping(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticContributionSet):
            self.writeDiagnosticContributionSet(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticCustomServiceClass):
            self.writeDiagnosticCustomServiceClass(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticCustomServiceInstance):
            self.writeDiagnosticCustomServiceInstance(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticProtocol):
            self.writeDiagnosticProtocol(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticServiceTable):
            self.writeDiagnosticServiceTable(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticDataIdentifier):
            self.writeDiagnosticDataIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticDataIdentifierSet):
            self.writeDiagnosticDataIdentifierSet(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticDynamicDataIdentifier):
            self.writeDiagnosticDynamicDataIdentifier(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSession):
            self.writeDiagnosticSession(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSessionControl):
            self.writeDiagnosticSessionControl(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSessionControlClass):
            self.writeDiagnosticSessionControlClass(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSecurityAccessClass):
            self.writeDiagnosticSecurityAccessClass(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSecurityAccess):
            self.writeDiagnosticSecurityAccess(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticSecurityLevel):
            self.writeDiagnosticSecurityLevel(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEnvironmentalCondition):
            self.writeDiagnosticEnvironmentalCondition(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAccessPermission):
            self.writeDiagnosticAccessPermission(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAging):
            self.writeDiagnosticAging(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAuthRole):
            self.writeDiagnosticAuthRole(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAuthenticationClass):
            self.writeDiagnosticAuthenticationClass(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAuthenticationConfiguration):
            self.writeDiagnosticAuthenticationConfiguration(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticAuthTransmitCertificate):
            self.writeDiagnosticAuthTransmitCertificate(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticDeAuthentication):
            self.writeDiagnosticDeAuthentication(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticComControl):
            self.writeDiagnosticComControl(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEcuInstanceProps):
            self.writeDiagnosticEcuInstanceProps(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEcuReset):
            self.writeDiagnosticEcuReset(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEcuResetClass):
            self.writeDiagnosticEcuResetClass(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEnableCondition):
            self.writeDiagnosticEnableCondition(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticEnableConditionGroup):
            self.writeDiagnosticEnableConditionGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticProofOfOwnership):
            self.writeDiagnosticProofOfOwnership(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticStorageCondition):
            self.writeDiagnosticStorageCondition(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticStorageConditionGroup):
            self.writeDiagnosticStorageConditionGroup(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticVerifyCertificateBidirectional):
            self.writeDiagnosticVerifyCertificateBidirectional(element, ar_element)
            return True
        if isinstance(ar_element, DiagnosticVerifyCertificateUnidirectional):
            self.writeDiagnosticVerifyCertificateUnidirectional(element, ar_element)
            return True
        return False

    def writeBlueprintMappingSet(self, element: ET.Element, blueprint_mapping_set: BlueprintMappingSet):
        self.logger.debug("Write BlueprintMappingSet %s" % blueprint_mapping_set.getShortName())
        blueprint_mapping_set_tag = ET.SubElement(element, "BLUEPRINT-MAPPING-SET")
        self.writeIdentifiable(blueprint_mapping_set_tag, blueprint_mapping_set)
        blueprint_maps = blueprint_mapping_set.getBlueprintMaps()
        if len(blueprint_maps) > 0:
            blueprint_maps_tag = ET.SubElement(blueprint_mapping_set_tag, "BLUEPRINT-MAPS")
            for blueprint_map in blueprint_maps:
                if isinstance(blueprint_map, PortInterfaceBlueprintMapping):
                    blueprint_map_tag = ET.SubElement(blueprint_maps_tag, "PORT-INTERFACE-BLUEPRINT-MAPPING")
                    self.writePortInterfaceBlueprintMapping(blueprint_map_tag, blueprint_map)
                elif isinstance(blueprint_map, PortPrototypeBlueprintMapping):
                    blueprint_map_tag = ET.SubElement(blueprint_maps_tag, "PORT-PROTOTYPE-BLUEPRINT-MAPPING")
                    self.writePortPrototypeBlueprintMapping(blueprint_map_tag, blueprint_map)
                else:
                    blueprint_map_tag = ET.SubElement(blueprint_maps_tag, "BLUEPRINT-MAPPING")
                    self.writeBlueprintMapping(blueprint_map_tag, cast(BlueprintMapping, blueprint_map))

    def writeConstantSpecificationMappingSet(self, element: ET.Element, constant_specification_mapping_set: ConstantSpecificationMappingSet):
        self.logger.debug("Write ConstantSpecificationMappingSet %s" % constant_specification_mapping_set.getShortName())
        constant_specification_mapping_set_tag = ET.SubElement(element, "CONSTANT-SPECIFICATION-MAPPING-SET")
        self.writeIdentifiable(constant_specification_mapping_set_tag, constant_specification_mapping_set)
        mappings = constant_specification_mapping_set.getMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(constant_specification_mapping_set_tag, "MAPPINGS")
            for mapping in mappings:
                self.writeConstantSpecificationMapping(mappings_tag, mapping)

    def writeAtpBlueprintMapping(self, element: ET.Element, blueprint_map: AtpBlueprintMapping):
        self.writeARObject(element, blueprint_map)

    def writeBlueprintMapping(self, element: ET.Element, blueprint_map: BlueprintMapping):
        self.writeAtpBlueprintMapping(element, blueprint_map)
        self.setChildElementOptionalRefType(element, "BLUEPRINT-REF", blueprint_map.getBlueprintRef())
        self.setChildElementOptionalRefType(element, "DERIVED-OBJECT-REF", blueprint_map.getDerivedObjectRef())

    def writePortInterfaceBlueprintMapping(self, element: ET.Element, blueprint_map: PortInterfaceBlueprintMapping):
        self.writeAtpBlueprintMapping(element, blueprint_map)
        self.setChildElementOptionalRefType(element, "PORT-INTERFACE-BLUEPRINT-REF", blueprint_map.getPortInterfaceBlueprintRef())
        self.setChildElementOptionalRefType(element, "DERIVED-PORT-INTERFACE-REF", blueprint_map.getDerivedPortInterfaceRef())

    def writePortPrototypeBlueprintMapping(self, element: ET.Element, blueprint_map: PortPrototypeBlueprintMapping):
        self.writeAtpBlueprintMapping(element, blueprint_map)
        self.setChildElementOptionalRefType(element, "PORT-PROTOTYPE-BLUEPRINT-REF", blueprint_map.getPortPrototypeBlueprintRef())
        self.setChildElementOptionalRefType(element, "DERIVED-PORT-PROTOTYPE-REF", blueprint_map.getDerivedPortPrototypeRef())

    def writeReferenceBases(self, element: ET.Element, bases: List[ReferenceBase]):
        self.logger.debug("Write ReferenceBases")
        if len(bases) > 0:
            bases_tag = ET.SubElement(element, "REFERENCE-BASES")
            for base in bases:
                child_element = ET.SubElement(bases_tag, "REFERENCE-BASE")
                self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", base.getShortLabel())
                self.setChildElementOptionalBooleanValue(child_element, "IS-DEFAULT", base.getIsDefault())
                self.setChildElementOptionalBooleanValue(child_element, "IS-GLOBAL", base.getIsGlobal())
                self.setChildElementOptionalBooleanValue(child_element, "BASE-IS-THIS-PACKAGE", base.getBaseIsThisPackage())
                global_in_package_refs = base.getGlobalInPackageRefs()
                if len(global_in_package_refs) > 0:
                    refs_tag = ET.SubElement(child_element, "GLOBAL-IN-PACKAGE-REFS")
                    for ref in global_in_package_refs:
                        self.setChildElementOptionalRefType(refs_tag, "GLOBAL-IN-PACKAGE-REF", ref)
                global_elements = base.getGlobalElements()
                if len(global_elements) > 0:
                    elements_tag = ET.SubElement(child_element, "GLOBAL-ELEMENTS")
                    for global_element in global_elements:
                        self.setChildElementOptionalLiteral(elements_tag, "GLOBAL-ELEMENT", global_element)
                self.setChildElementOptionalRefType(child_element, "PACKAGE-REF", base.getPackageRef())

    def writeCollection(self, element: ET.Element, collection: Collection):
        if collection is not None:
            child_element = ET.SubElement(element, "COLLECTION")
            self.writeIdentifiable(child_element, collection)
            auto_collect = collection.getAutoCollect()
            if auto_collect is not None:
                auto_collect_element = ET.SubElement(child_element, "AUTO-COLLECT")
                auto_collect_element.text = auto_collect.getValue()
            self.setChildElementOptionalLiteral(child_element, "COLLECTION-SEMANTICS", collection.getCollectionSemantics())
            self.setChildElementOptionalIdentifier(child_element, "ELEMENT-ROLE", collection.getElementRole())
            self.writeCollectionElementRefs(child_element, collection)
            self.writeCollectionSourceElementRefs(child_element, collection)
            collected_instance_irefs = collection.getCollectedInstanceIRefs()
            if len(collected_instance_irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "COLLECTED-INSTANCE-IREFS")
                for instance_ref in collected_instance_irefs:
                    self.setAnyInstanceRef(irefs_tag, "COLLECTED-INSTANCE-IREF", instance_ref)
            source_instance_irefs = collection.getSourceInstanceIRefs()
            if len(source_instance_irefs) > 0:
                irefs_tag = ET.SubElement(child_element, "SOURCE-INSTANCE-IREFS")
                for instance_ref in source_instance_irefs:
                    self.setAnyInstanceRef(irefs_tag, "SOURCE-INSTANCE-IREF", instance_ref)
            return child_element

    def writeCollectionElementRefs(self, element: ET.Element, collection: Collection):
        refs = collection.getElementRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(element, "ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "ELEMENT-REF", ref)

    def writeMcFunction(self, element: ET.Element, func: McFunction):
        if func is not None:
            child_element = ET.SubElement(element, "MC-FUNCTION")
            self.writeIdentifiable(child_element, func)
            defCalprmSet_value = func.getDefCalprmSet()
            if defCalprmSet_value is not None:
                def_calprm_set_element = ET.SubElement(child_element, "DEF-CALPRM-SET")
                self.writeMcFunctionDataRefSet(def_calprm_set_element, defCalprmSet_value)
            refCalprmSet_value = func.getRefCalprmSet()
            if refCalprmSet_value is not None:
                ref_calprm_set_element = ET.SubElement(child_element, "REF-CALPRM-SET")
                self.writeMcFunctionDataRefSet(ref_calprm_set_element, refCalprmSet_value)
            inMeasurementSet_value = func.getInMeasurementSet()
            if inMeasurementSet_value is not None:
                in_measurement_set_element = ET.SubElement(child_element, "IN-MEASUREMENT-SET")
                self.writeMcFunctionDataRefSet(in_measurement_set_element, inMeasurementSet_value)
            locMeasurementSet_value = func.getLocMeasurementSet()
            if locMeasurementSet_value is not None:
                loc_measurement_set_element = ET.SubElement(child_element, "LOC-MEASUREMENT-SET")
                self.writeMcFunctionDataRefSet(loc_measurement_set_element, locMeasurementSet_value)
            outMeasurementSet_value = func.getOutMeasurementSet()
            if outMeasurementSet_value is not None:
                out_measurement_set_element = ET.SubElement(child_element, "OUT-MEASUREMENT-SET")
                self.writeMcFunctionDataRefSet(out_measurement_set_element, outMeasurementSet_value)
            sub_function_refs = func.getSubFunctionRefs()
            if len(sub_function_refs) > 0:
                refs_element = ET.SubElement(child_element, "SUB-FUNCTION-REFS")
                for ref in sub_function_refs:
                    self.setChildElementOptionalRefType(refs_element, "SUB-FUNCTION-REF", ref)

    def writeCanControllerConfiguration(self, element: ET.Element, configuration: CanControllerConfiguration):
        self.writeAbstractCanCommunicationControllerAttributes(element, configuration)
        self.setChildElementOptionalIntegerValue(element, "PROP-SEG", configuration.getPropSeg())
        self.setChildElementOptionalIntegerValue(element, "SYNC-JUMP-WIDTH", configuration.getSyncJumpWidth())
        self.setChildElementOptionalIntegerValue(element, "TIME-SEG-1", configuration.getTimeSeg1())
        self.setChildElementOptionalIntegerValue(element, "TIME-SEG-2", configuration.getTimeSeg2())

    def writeARPackage(self, element: ET.Element, pkg: ARPackage):
        self.logger.debug("Write ARPackage %s" % pkg.getFullName())
        child_element = ET.SubElement(element, "AR-PACKAGE")

        self.writeIdentifiable(child_element, pkg)
        self.writeReferenceBases(child_element, pkg.getReferenceBases())
        self.writeARPackageElements(child_element, pkg)
        self.writeARPackages(child_element, pkg.getARPackages())

    def writeARPackageElements(self, element: ET.Element, pkg: ARPackage):
        if len(pkg.getElements()) > 0:
            elements_tag = ET.SubElement(element, "ELEMENTS")

            for ar_element in pkg.getElements():
                self.writeARPackageElement(elements_tag, ar_element)

    def writeARPackages(self, element: ET.Element, pkgs: List[ARPackage]):
        if len(pkgs) > 0:
            if self._legacy_namespace:
                # Legacy R3.x: packages nested in an AR-PACKAGE are wrapped in SUB-PACKAGES
                child_element = ET.SubElement(element, "SUB-PACKAGES")
            else:
                child_element = ET.SubElement(element, "AR-PACKAGES")
            for pkg in pkgs:
                if isinstance(pkg, ARPackage):
                    self.writeARPackage(child_element, pkg)
                else:
                    self.notImplemented("Unsupported ARPackage <%s>" % type(pkg))

    def setSignalIPduCounter(self, element: ET.Element, counter: Optional[SignalIPduCounter]):
        if counter is not None:
            counters_tag = ET.SubElement(element, "PDU-COUNTERS")
            self.writeSignalIPduCounter(counters_tag, counter)

    def writeSignalIPduCounter(self, element: ET.Element, counter: SignalIPduCounter):
        self.logger.debug("Write SignalIPduCounter")
        child_element = ET.SubElement(element, "SIGNAL-I-PDU-COUNTER")
        self.writeARObject(child_element, counter)
        self.setChildElementOptionalIntegerValue(child_element, "PDU-COUNTER-SIZE", counter.getPduCounterSize())
        self.setChildElementOptionalIntegerValue(child_element, "PDU-COUNTER-START-POSITION", counter.getPduCounterStartPosition())
        self.setChildElementOptionalIntegerValue(child_element, "PDU-COUNTER-THRESHOLD", counter.getPduCounterThreshold())

    def setSignalIPduReplication(self, element: ET.Element, replication: Optional[SignalIPduReplication]):
        if replication is not None:
            replications_tag = ET.SubElement(element, "PDU-REPLICATIONS")
            self.writeSignalIPduReplication(replications_tag, replication)

    def writeSignalIPduReplication(self, element: ET.Element, replication: SignalIPduReplication):
        self.logger.debug("Write SignalIPduReplication")
        child_element = ET.SubElement(element, "SIGNAL-I-PDU-REPLICATION")
        self.writeARObject(child_element, replication)
        self.setChildElementOptionalIntegerValue(child_element, "PDU-REPLICATION-VOTING", replication.getPduReplicationVoting())
        replica_refs = replication.getReplicaPdusRefs()
        if len(replica_refs) > 0:
            refs_element = ET.SubElement(child_element, "REPLICA-PDUS-REFS")
            for replica_ref in replica_refs:
                self.setChildElementOptionalRefType(refs_element, "REPLICA-PDUS-REF", replica_ref)

    def writeCanNmEcu(self, element: ET.Element, ecu: CanNmEcu):
        if ecu is not None:
            child_element = ET.SubElement(element, "CAN-NM-ECU")
            self.writeARObject(child_element, ecu)

    def writeFlexrayNmEcu(self, element: ET.Element, ecu: FlexrayNmEcu):
        if ecu is not None:
            child_element = ET.SubElement(element, "FLEXRAY-NM-ECU")
            self.setChildElementOptionalBooleanValue(child_element, "NM-HW-VOTE-ENABLED", ecu.getNmHwVoteEnabled())
            self.setChildElementOptionalBooleanValue(child_element, "NM-MAIN-FUNCTION-ACROSS-FR-CYCLE", ecu.getNmMainFunctionAcrossFrCycle())

    def writeUdpNmEcu(self, element: ET.Element, ecu: UdpNmEcu):
        if ecu is not None:
            child_element = ET.SubElement(element, "UDP-NM-ECU")
            self.setChildElementOptionalBooleanValue(child_element, "NM-SYNCHRONIZATION-POINT-ENABLED", ecu.getNmSynchronizationPointEnabled())

    def setCanControllerConfiguration(self, element: ET.Element, key: str, configuration: Optional[CanControllerConfiguration]):
        if configuration is not None:
            child_element = ET.SubElement(element, key)
            self.writeCanControllerConfiguration(child_element, configuration)
