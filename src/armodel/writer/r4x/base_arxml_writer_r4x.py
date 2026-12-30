import xml.etree.ElementTree as ET
from typing import Optional, cast

from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswInternalBehavior,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure import (
    ApplicationRuleBasedValueSpecification,
    ArrayValueSpecification,
    CompositeRuleBasedValueSpecification,
    ConstantReference,
    RecordValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import NotAvailableValueSpecification, NumericalRuleBasedValueSpecification
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    DiagEventDebounceCounterBased,
    DiagEventDebounceMonitorInternal,
    DiagEventDebounceTimeBased,
    ServiceDependency,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAddInfoParamDef,
    EcucBooleanParamDef,
    EcucChoiceContainerDef,
    EcucChoiceReferenceDef,
    EcucEnumerationParamDef,
    EcucFloatParamDef,
    EcucForeignReferenceDef,
    EcucFunctionNameDef,
    EcucLinkerSymbolDef,
    EcucInstanceReferenceDef,
    EcucIntegerParamDef,
    EcucMultilineStringParamDef,
    EcucParamConfContainerDef,
    EcucReferenceDef,
    EcucStringParamDef,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import SwSystemconstDependentFormula
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling.AttributeValueVariationPoints import (
    AttributeValueVariationPoint,
    BooleanValueVariationPoint,
    FloatValueVariationPoint,
    IntegerValueVariationPoint,
    LimitValueVariationPoint,
    NumericalValueVariationPoint,
    PositiveIntegerValueVariationPoint,
    TimeValueValueVariationPoint,
    UnlimitedIntegerValueVariationPoint,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import SwComponentType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import CompositionSwComponentType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import VariableDataPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import ApplicationPrimitiveDataType, ApplicationRecordDataType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    ClientServerInterfaceMapping,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import SwcInternalBehavior
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import (
    System,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    EthernetCluster,
    EthernetCommunicationController,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import (
    SoAdConfig,
    SocketAddress,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignal,
    ISignalGroup,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import EthernetPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import TriggerIPduSendCondition
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import CanNmEcu, FlexrayNmEcu, NmEcu, UdpNmEcu
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import (
    J1939TpConnection,
)

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
    AbstractCanCommunicationController,
    CanPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ImplementationDataType, ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import (
    AbstractProvidedPortPrototype,
    AbstractRequiredPortPrototype,
    ApplicationSwComponentType,
    ComplexDeviceDriverSwComponentType,
    EcuAbstractionSwComponentType,
    ParameterSwComponentType,
    SensorActuatorSwComponentType,
    ServiceProxySwComponentType,
    ServiceSwComponentType,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.AgeConstraint import AgeConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import AliasNameSet, FlatInstanceDescriptor, FlatMap
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.ExecutionTime import AnalyzedExecutionTime
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import ApplicationArrayDataType, DataTypeMappingSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import (
    ApplicationEntry,
    AssignFrameId,
    AssignFrameIdRange,
    AssignNad,
    ConditionalChangeNad,
    DataDumpEntry,
    LinEventTriggeredFrame,
    LinSporadicFrame,
    LinUnconditionalFrame,
    SaveConfigurationEntry,
    UnassignFrameId,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    ArgumentDataPrototype,
    ClientServerOperation,
    ClientServerOperationMapping,
    DataPrototypeMapping,
    ModeInterfaceMapping,
    ModeSwitchInterface,
    ParameterInterface,
    PortInterfaceMappingSet,
    TriggerInterface,
    TriggerInterfaceMapping,
    VariableAndParameterInterfaceMapping,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import ApplicationRecordElement, ParameterDataPrototype
from armodel.models.M2.AUTOSARTemplates.CommonStructure import (
    ApplicationValueSpecification,
    NumericalValueSpecification,
    ReferenceValueSpecification,
    TextValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.EventTriggeringConstraint import (
    ArbitraryEventTriggering,
    BurstPatternEventTriggering,
    ConcretePatternEventTriggering,
    PeriodicEventTriggering,
    SporadicEventTriggering,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import AssemblySwConnector, DelegationSwConnector, SwComponentPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import (
    InternalTriggeringPoint,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import (
    BackgroundEvent,
    DataWriteCompletedEvent,
    ExternalTriggerOccurredEvent,
    InternalTriggerOccurredEvent,
    SwcModeSwitchEvent,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintMapping import BlueprintMappingSet
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswBackgroundEvent,
    BswCalledEntity,
    BswExternalTriggerOccurredEvent,
    BswInternalTriggerOccurredEvent,
    BswInternalTriggeringPoint,
    BswModeReceiverPolicy,
    BswModeSenderPolicy,
    BswModeSwitchEvent,
    BswModeSwitchedAckEvent,
    BswSchedulerNamePrefix,
    BswServiceDependency,
    BswTimingEvent,
    BswTriggerDirectImplementation,
    RoleBasedBswModuleEntryAssignment,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    BswMgrNeeds,
    CryptoServiceNeeds,
    DiagnosticCommunicationManagerNeeds,
    DiagnosticEventManagerNeeds,
    DiagnosticEventNeeds,
    DiagnosticIoControlNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DltUserNeeds,
    RoleBasedDataAssignment,
    SyncTimeBaseMgrUserNeeds,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import BswModuleTiming, EcuTiming, SwcTiming, SystemTiming, VfbTiming
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import CalibrationParameterValueSet, PostBuildVariantCriterionValueSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import (
    CanNmCluster,
    CanNmClusterCoupling,
    CanNmNode,
    FlexrayNmCluster,
    FlexrayNmClusterCoupling,
    FlexrayNmNode,
    NmCluster,
    NmConfig,
    UdpNmCluster,
    UdpNmClusterCoupling,
    UdpNmNode,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import (
    CanTpAddress,
    CanTpChannel,
    CanTpConfig,
    CanTpConnection,
    CanTpEcu,
    FlexrayTpConfig,
    FlexrayTpConnectionControl,
    FlexrayTpEcu,
    FlexrayTpPduPool,
    J1939TpConfig,
    J1939TpNode,
    LinTpConfig,
    LinTpConnection,
)
from armodel.models.M2.MSR.Documentation.Chapters import ChapterModel
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Implementation import DependencyOnArtifact
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.SWmapping import EcuPartition
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import ComponentInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import ConstantSpecificationMappingSet
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignalIPdu,
    ISignalIPduGroup,
    ISignalPort,
    PduTriggering,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import EOCExecutableEntityRef, ExecutionOrderConstraint
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucDefinitionCollection,
    EcucEnumerationLiteralDef,
    EcucModuleDef,
)
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    EcucAddInfoParamValue,
    EcucContainerValue,
    EcucInstanceReferenceValue,
    EcucModuleConfigurationValues,
    EcucNumericalParamValue,
    EcucTextualParamValue,
    EcucValueCollection,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import EthernetCommunicationConnector
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetFrame import EthernetFrameTriggering
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import EvaluatedVariantSet, PostBuildVariantCriterion, PredefinedVariant, SwSystemconstantValueSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionTimeConstraint import ExecutionTimeConstraint
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayCommunication import FlexrayAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Multiplatform import ISignalMapping
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeDef, HwCategory, HwType
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwDescriptionEntity, HwElementConnector, HwPinGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import IncludedModeDeclarationGroupSet, ModeAccessPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (
    ModeGroupInAtomicSwcInstanceRef,
    PModeGroupInAtomicSwcInstanceRef,
    RModeGroupInAtomicSWCInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.MeasurementAndCalibration.InterpolationRoutineMappingSet import InterpolationRoutineMappingSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.Keyword import Keyword, KeywordSet
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.LatencyTimingConstraint import LatencyTimingConstraint
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import LinCommunicationConnector, LinPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.OffsetConstraint import OffsetTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import PortPrototypeBlueprint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServiceMapping import SwcServiceDependency
from armodel.models.M2.MSR.DataDictionary.SystemConstant import SwSystemconst
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SwcBswMapping import SwcBswMapping, SwcBswRunnableMapping, SwcBswSynchronizedModeGroupPrototype, SwcBswSynchronizedTrigger
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationTimingConstraint import SynchronizationTimingConstraint
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import Traceable
from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import Trigger
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import VariableAccess
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.VariantHandling import VariationPointProxy
from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import AliasNameAssignment
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import ApplicationArrayElement, ApplicationCompositeElementDataPrototype, AutosarDataPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import ApplicationCompositeDataTypeSubElementRef, ImplementationDataTypeSubElementRef, SubElementRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import AutosarDataType
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import EcucAbstractReferenceValue, EcucIndexableValue, EcucParameterValue
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAbstractStringParamDef,
    EcucCommonAttributes,
    EcucContainerDef,
    EcucDefinitionElement,
    EcucParameterDef,
    EcucParameterDerivationFormula,
)
from armodel.models.M2.MSR.Documentation.BlockElements import Entry
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import LinConfigurationEntry, ScheduleTableEntry
from armodel.models.M2.AUTOSARTemplates.CommonStructure.MeasurementCalibrationSupport import McDataInstance, McParameterElementGroup, McSwEmulationMethodSupport
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventOccurrenceExpression import (
    TDEventOccurrenceExpression,
    TDEventOccurrenceExpressionFormula,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import RVariableInAtomicSwcInstanceRef
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBsw import TDEventBswModeDeclaration
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import TDEventCom, TDEventCycleStart, TDEventFrame, TDEventIPdu, TDEventISignal
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventVfb import TDEventModeDeclaration, TDEventOperation, TDEventVariableDataPrototype
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSwcInternalBehavior import TDEventSwcInternalBehavior


from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswModeSwitchAckRequest,
)


from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import (
    ConstantSpecificationMapping,
)


from armodel.models.M2.AUTOSARTemplates.CommonStructure.MeasurementCalibrationSupport import (
    McSupportData,
)


from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    DiagnosticCapabilityElement,
)

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintMapping

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintDedicated.PortPrototypeBlueprint import (
    PortPrototypeBlueprintInitValue,
    PortPrototypeBlueprintMapping,
)

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintMapping import BlueprintMapping


from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.EventTriggeringConstraint import (
    ConfidenceInterval,
    EventTriggeringConstraint,
)


from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import TimingDescriptionEventChain

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBsw import TDEventBswModule

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBswInternalBehavior import TDEventBswInternalBehavior

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDEventFrClusterCycleStart,
)

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventComplex import TDEventComplex

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventOccurrenceExpression import (
    AutosarOperationArgumentInstance,
    AutosarVariableInstance,
)


from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventVfb import (
    TDEventVfb,
)


from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import TriggerMapping


from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAbstractReferenceDef,
    EcucConditionFormula,
    EcucConditionSpecification,
    EcucDerivationSpecification,
    EcucQuery,
)

from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwPinConnector, HwPinGroupConnector, HwPinGroupContent

from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeValue

from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import DocumentationContext

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import CalibrationParameterValue


from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime


from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import (
    PostBuildVariantCriterionValue,
    SwSystemconstValue,
)


from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import PortInterfaceBlueprintMapping

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    ClientServerAnnotation,
    ModePortAnnotation,
    ParameterPortAnnotation,
    TriggerPortAnnotation,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import (
    ModeSwitchReceiverComSpec,
    ModeSwitchSenderComSpec,
    NonqueuedReceiverComSpec,
    NonqueuedSenderComSpec,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import (
    AtomicSwComponentType,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (
    POperationInAtomicSwcInstanceRef,
    PTriggerInAtomicSwcTypeInstanceRef,
    RModeInAtomicSwcInstanceRef,
    ROperationInAtomicSwcInstanceRef,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import (
    SwConnector,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import PPortInCompositionInstanceRef, RPortInCompositionInstanceRef


from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import (
    ApplicationCompositeDataType,
    ApplicationDataType,
)


from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.MeasurementAndCalibration.InterpolationRoutineMappingSet import (
    InterpolationRoutine,
    InterpolationRoutineMapping,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    DataInterface,
    SubElementMapping,
    TextTableMapping,
    TextTableValuePair,
)

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface.InstanceRefs import ApplicationCompositeElementInPortInterfaceInstanceRef


from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import AutosarParameterRef, AutosarVariableRef, ParameterAccess

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements.InstanceRefsUsage import ParameterInAtomicSWCTypeInstanceRef, VariableInAtomicSWCTypeInstanceRef


from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
    AbstractCanCommunicationControllerAttributes,
)


from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import (
    LinConfigurableFrame,
    LinOrderedConfigurableFrame,
)


from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import (
    ModeDrivenTransmissionModeCondition,
    TransmissionModeTiming,
)

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import (
    AbstractCanCluster,
)

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import (
    ComponentInSystemInstanceRef,
    OperationInSystemInstanceRef,
    PortGroupInSystemInstanceRef,
    VariableDataPrototypeInSystemInstanceRef,
)

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import (
    NmCoordinator,
    NmNode,
)


from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import (
    TpConfig,
)


from armodel.models.M2.MSR.AsamHdo.Units import SingleLanguageUnitNames

from armodel.models.M2.MSR.CalibrationData.CalibrationValue import SwAxisCont, SwValueCont, SwValues, ValueGroup

from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwPointerTargetProps, ValueList


from armodel.models.M2.MSR.Documentation.BlockElements import Colspec, Row, Table, Tbody, Tgroup


from armodel.models.M2.MSR.Documentation.Chapters import Chapter, ChapterContent, ChapterOrMsrQuery, PredefinedChapter, Topic1, TopicContent, TopicContentOrMsrQuery, TopicOrMsrQuery

from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryChapter, MsrQueryP1, MsrQueryResultChapter, MsrQueryResultTopic1, MsrQueryTopic1


from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import (
    MixedContentForUnitNames,
)


from armodel.writer.base.arxml_writer import ARXMLWriter


class BaseARXMLWriterR4x(ARXMLWriter):
    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterR4x:
            raise TypeError("BaseARXMLWriterR4x is an abstract class.")
        super().__init__(options)

    def writeEcucContainerValue(self, element: ET.Element, container_value: EcucContainerValue):
        self.logger.debug("EcucContainerValue %s", container_value.getShortName())
        child_element = ET.SubElement(element, "ECUC-CONTAINER-VALUE")
        self.writeIdentifiable(child_element, container_value)
        self.writeEcucIndexableValue(child_element, container_value)
        self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", container_value.getDefinitionRef())
        self.writeEcucContainerValueParameterValues(child_element, container_value)
        self.writeEcucContainerValueReferenceValues(child_element, container_value)
        self.writeEcucContainerValueSubContainers(child_element, container_value)

    def writeApplicationArrayElement(self, element: ET.Element, array_element: Optional[ApplicationArrayElement]):
        if array_element is not None:
            child_element = ET.SubElement(element, "ELEMENT")
            self.writeApplicationCompositeElementDataPrototype(child_element, array_element)
            self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-HANDLING", array_element.getArraySizeHandling())
            self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", array_element.getArraySizeSemantics())
            self.setChildElementOptionalRefType(child_element, "INDEX-DATA-TYPE-REF", array_element.getIndexDataTypeRef())
            self.setChildElementOptionalPositiveInteger(child_element, "MAX-NUMBER-OF-ELEMENTS", array_element.getMaxNumberOfElements())

    def writeRVariableInAtomicSwcInstanceRef(self, element: ET.Element, iref: Optional[RVariableInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, "DATA-IREF")
            self.setChildElementOptionalRefType(child_element, "CONTEXT-R-PORT-REF", iref.getContextRPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-ELEMENT-REF", iref.getTargetDataElementRef())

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

    def writeAliasNameAssignment(self, element: ET.Element, assignment: AliasNameAssignment):
        child_element = ET.SubElement(element, "ALIAS-NAME-ASSIGNMENT")
        self.setChildElementOptionalString(child_element, "SHORT-LABEL", assignment.getShortLabel())
        self.setMultilanguageLongName(child_element, "LABEL", assignment.getLabel())
        self.setChildElementOptionalRefType(child_element, "IDENTIFIABLE-REF", assignment.getIdentifiableRef())
        self.setChildElementOptionalRefType(child_element, "FLAT-INSTANCE-REF", assignment.getFlatInstanceRef())

    def writeApplicationCompositeElementDataPrototype(self, element: ET.Element, prototype: ApplicationCompositeElementDataPrototype):
        self.writeDataPrototype(element, prototype)
        self.setChildElementOptionalRefType(element, "TYPE-TREF", prototype.getTypeTRef())

    def writeAutosarDataPrototype(self, element: ET.Element, prototype: AutosarDataPrototype):
        self.writeDataPrototype(element, prototype)
        self.setChildElementOptionalRefType(element, "TYPE-TREF", prototype.getTypeTRef())

    def writeAutosarDataType(self, element: ET.Element, data_type: AutosarDataType):
        self.writeARElement(element, data_type)
        self.setSwDataDefProps(element, "SW-DATA-DEF-PROPS", data_type.getSwDataDefProps())

    def writeEcucAbstractReferenceValue(self, element: ET.Element, value: EcucAbstractReferenceValue):
        self.writeEcucIndexableValue(element, value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", value.getDefinitionRef())
        self.setAnnotations(element, "ANNOTATIONS", value.getAnnotations())
        self.setChildElementOptionalBooleanValue(element, "IS-AUTO-VALUE", value.getIsAutoValue())

    def writeEcucAbstractStringParamDef(self, element: ET.Element, param_def: EcucAbstractStringParamDef):
        self.writeARObject(element, param_def)
        self.setChildElementOptionalLiteral(element, "DEFAULT-VALUE", param_def.getDefaultValue())
        self.setChildElementOptionalIntegerValue(element, "MAX-LENGTH", cast(Integer, param_def.getMaxLength()))
        self.setChildElementOptionalIntegerValue(element, "MIN-LENGTH", cast(Integer, param_def.getMinLength()))
        self.setChildElementOptionalLiteral(element, "REGULAR-EXPRESSION", param_def.getRegularExpression())

    def writeEcucCommonAttributes(self, element: ET.Element, common_attrs: EcucCommonAttributes):
        self.writeEcucDefinitionElement(element, common_attrs)
        self.writeEcucConfigurationClassAffection(element, common_attrs.getConfigurationClassAffection())
        self.writeEcucImplementationConfigurationClasses(element, common_attrs.getImplementationConfigClasses())
        self.writeEcucMultiplicityConfigurationClasses(element, "MULTIPLICITY-CONFIG-CLASSES", common_attrs.getMultiplicityConfigClasses())
        self.setChildElementOptionalString(element, "ORIGIN", common_attrs.getOrigin())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", common_attrs.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-VALUE", common_attrs.getPostBuildVariantValue())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", common_attrs.getRequiresIndex())
        self.writeEcucValueConfigurationClasses(element, common_attrs.getValueConfigClasses())

    def writeEcucContainerDef(self, element: ET.Element, container_def: EcucContainerDef):
        self.writeEcucDefinitionElement(element, container_def)
        self.setEcucDestinationUriRefs(element, "DESTINATION-URI-REFS", container_def.getDestinationUriRefs())
        self.writeEcucMultiplicityConfigurationClasses(element, "MULTIPLICITY-CONFIG-CLASSES", container_def.getMultiplicityConfigClasses())
        self.setChildElementOptionalString(element, "ORIGIN", container_def.getOrigin())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-CHANGEABLE", container_def.getPostBuildChangeable())
        self.setChildElementOptionalBooleanValue(element, "POST-BUILD-VARIANT-MULTIPLICITY", container_def.getPostBuildVariantMultiplicity())
        self.setChildElementOptionalBooleanValue(element, "REQUIRES-INDEX", container_def.getRequiresIndex())

    def writeEcucDefinitionElement(self, element: ET.Element, def_element: EcucDefinitionElement):
        self.writeIdentifiable(element, def_element)
        self.setChildElementOptionalRefType(element, "RELATED-TRACE-ITEM-REF", def_element.getRelatedTraceItemRef())
        self.writeEcucValidationConditions(element, def_element.getEcucValidationConds())
        self.writeEcucConditionSpecification(element, def_element.getEcucCond())
        self.setChildElementOptionalPositiveInteger(element, "LOWER-MULTIPLICITY", cast(Integer, def_element.getLowerMultiplicity()))
        self.setChildElementOptionalPositiveInteger(element, "UPPER-MULTIPLICITY", cast(Integer, def_element.getUpperMultiplicity()))
        self.setChildElementOptionalBooleanValue(element, "UPPER-MULTIPLICITY-INFINITE", def_element.getUpperMultiplicityInfinite())
        self.setChildElementOptionalEnumValue(element, "SCOPE", def_element.getScope())

    def writeEcucIndexableValue(self, element: ET.Element, value: EcucIndexableValue):
        self.setChildElementOptionalPositiveInteger(element, "INDEX", value.getIndex())

    def writeEcucParameterDef(self, element: ET.Element, param_def: EcucParameterDef):
        self.writeEcucCommonAttributes(element, param_def)
        self.writeEcucDerivationSpecification(element, param_def.getDerivation())
        self.setChildElementOptionalBooleanValue(element, "SYMBOLIC-NAME-VALUE", param_def.getSymbolicNameValue())
        self.setChildElementOptionalBooleanValue(element, "WITH-AUTO", param_def.getWithAuto())

    def writeEcucParameterDerivationFormula(self, element: ET.Element, formula: Optional[EcucParameterDerivationFormula]):
        if formula is None:
            return
        formula_element = ET.SubElement(element, "CALCULATION-FORMULA")
        self.writeARObject(formula_element, formula)
        self.setChildElementOptionalRefType(formula_element, "ECUC-QUERY-REF", formula.getEcucQueryRef())
        self.setChildElementOptionalRefType(formula_element, "ECUC-QUERY-STRING-REF", formula.getEcucQueryStringRef())

    def writeEcucParameterValue(self, element: ET.Element, param_value: EcucParameterValue):
        self.writeEcucIndexableValue(element, param_value)
        self.setChildElementOptionalRefType(element, "DEFINITION-REF", param_value.getDefinitionRef())
        self.setAnnotations(element, "ANNOTATIONS", param_value.getAnnotations())
        self.setChildElementOptionalBooleanValue(element, "IS-AUTO-VALUE", param_value.getIsAutoValue())

    def writeEntry(self, element: ET.Element, entry: Entry):
        child_element = ET.SubElement(element, "ENTRY")
        self.writeARObject(child_element, entry)
        align_value = entry.getAlign()
        if align_value is not None:
            child_element.attrib["ALIGN"] = align_value.getValue()
        bgcolor_value = entry.getBgcolor()
        if bgcolor_value is not None:
            child_element.attrib["BGCOLOR"] = bgcolor_value.getValue()
        colname_value = entry.getColname()
        if colname_value is not None:
            child_element.attrib["COLNAME"] = colname_value.getValue()
        colsep_value = entry.getColsep()
        if colsep_value is not None:
            child_element.attrib["COLSEP"] = colsep_value.getValue()
        self.setDocumentationBlock(child_element, "DOCUMENTATION-BLOCK", entry.getEntryContents())
        morerows_value = entry.getMorerows()
        if morerows_value is not None:
            child_element.attrib["MOREROWS"] = morerows_value.getValue()
        nameend_value = entry.getNameend()
        if nameend_value is not None:
            child_element.attrib["NAMEEND"] = nameend_value.getValue()
        namest_value = entry.getNamest()
        if namest_value is not None:
            child_element.attrib["NAMEST"] = namest_value.getValue()
        rotate_value = entry.getRotate()
        if rotate_value is not None:
            child_element.attrib["ROTATE"] = rotate_value.getValue()
        rowsep_value = entry.getRowsep()
        if rowsep_value is not None:
            child_element.attrib["ROWSEP"] = rowsep_value.getValue()
        spanname_value = entry.getSpanname()
        if spanname_value is not None:
            child_element.attrib["SPANNAME"] = spanname_value.getValue()
        valign_value = entry.getValign()
        if valign_value is not None:
            child_element.attrib["VALIGN"] = valign_value.getValue()

    def writeISignalMapping(self, element: ET.Element, mapping: ISignalMapping):
        child_element = ET.SubElement(element, "I-SIGNAL-MAPPING")
        self.writeARObject(child_element, mapping)
        self.setDocumentationBlock(child_element, "INTRODUCTION", mapping.getIntroduction())
        self.setChildElementOptionalRefType(child_element, "SOURCE-SIGNAL-REF", mapping.getSourceSignalRef())
        self.setChildElementOptionalRefType(child_element, "TARGET-SIGNAL-REF", mapping.getTargetSignalRef())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())

    def writeLinConfigurationEntry(self, element: ET.Element, entry: LinConfigurationEntry):
        self.writeScheduleTableEntry(element, entry)
        self.setChildElementOptionalRefType(element, "ASSIGNED-CONTROLLER-REF", entry.getAssignedControllerRef())
        self.setChildElementOptionalRefType(element, "ASSIGNED-LIN-SLAVE-CONFIG-REF", entry.getAssignedLinSlaveConfigRef())

    def writeMcDataInstance(self, element: ET.Element, instance: McDataInstance):
        child_element = ET.SubElement(element, "MC-DATA-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.setChildElementOptionalPositiveInteger(child_element, "ARRAY-SIZE", cast(Integer, instance.getArraySize()))
        self.setChildElementOptionalMcdIdentifier(child_element, "DISPLAY-IDENTIFIER", instance.getDisplayIdentifier())
        self.setChildElementOptionalRefType(child_element, "FLAT-MAP-ENTRY-REF", instance.getFlatMapEntryRef())
        instance_in_memory = instance.getInstanceInMemory()
        if instance_in_memory is not None:
            instance_in_memory_element = ET.SubElement(child_element, "INSTANCE-IN-MEMORY")
            self.setChildElementOptionalRefType(instance_in_memory_element, "CONTEXT-REF", instance_in_memory.getContextRef())
            self.setChildElementOptionalRefType(instance_in_memory_element, "TARGET-REF", instance_in_memory.getTargetRef())
        mcDataAccessDetails_value = instance.getMcDataAccessDetails()
        if mcDataAccessDetails_value is not None:
            self.writeMcDataAccessDetails(child_element, mcDataAccessDetails_value)
        mc_data_assignments = instance.getMcDataAssignments()
        if len(mc_data_assignments) > 0:
            assignments_element = ET.SubElement(child_element, "MC-DATA-ASSIGNMENTS")
            for assignment in mc_data_assignments:
                self.writeRoleBasedMcDataAssignment(assignments_element, assignment)
        if instance.getResultingProperties() is not None:
            ET.SubElement(child_element, "RESULTING-PROPERTIES")
        resultingRptSwPrototypingAccess_value = instance.getResultingRptSwPrototypingAccess()
        if resultingRptSwPrototypingAccess_value is not None:
            self.writeRptSwPrototypingAccess(ET.SubElement(child_element, "RESULTING-RPT-SW-PROTOTYPING-ACCESS"), resultingRptSwPrototypingAccess_value)
        self.setChildElementOptionalLiteral(child_element, "ROLE", instance.getRole())
        rptImplPolicy_value = instance.getRptImplPolicy()
        if rptImplPolicy_value is not None:
            self.writeRptImplPolicy(ET.SubElement(child_element, "RPT-IMPL-POLICY"), rptImplPolicy_value)
        sub_elements = instance.getSubElements()
        if len(sub_elements) > 0:
            sub_elements_element = ET.SubElement(child_element, "SUB-ELEMENTS")
            for sub_element in sub_elements:
                self.writeMcDataInstance(sub_elements_element, sub_element)
        self.setChildElementOptionalSymbolString(child_element, "SYMBOL", instance.getSymbol())
        self.writeVariationPointCapable(child_element, instance)

    def writeMcParameterElementGroup(self, element: ET.Element, group: McParameterElementGroup):
        child_element = ET.SubElement(element, "MC-PARAMETER-ELEMENT-GROUP")
        self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", group.getShortLabel())
        self.setChildElementOptionalRefType(child_element, "RAM-LOCATION-REF", group.getRamLocationRef())
        self.setChildElementOptionalRefType(child_element, "ROM-LOCATION-REF", group.getRomLocationRef())

    def writeMcSwEmulationMethodSupport(self, element: ET.Element, support: McSwEmulationMethodSupport):
        child_element = ET.SubElement(element, "MC-SW-EMULATION-METHOD-SUPPORT")
        self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", support.getShortLabel())
        self.setChildElementOptionalLiteral(child_element, "CATEGORY", support.getCategory())
        self.setChildElementOptionalRefType(child_element, "BASE-REFERENCE-REF", support.getBaseReferenceRef())
        element_groups = support.getElementGroups()
        if len(element_groups) > 0:
            groups_element = ET.SubElement(child_element, "ELEMENT-GROUPS")
            for group in element_groups:
                self.writeMcParameterElementGroup(groups_element, group)
        self.setChildElementOptionalRefType(child_element, "REFERENCE-TABLE-REF", support.getReferenceTableRef())
        self.writeVariationPointCapable(child_element, support)

    def writeNmCluster(self, element: ET.Element, cluster: NmCluster):
        self.logger.debug("Write NmCluster <%s>", cluster.getShortName())
        self.writeIdentifiable(element, cluster)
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

    def writeOffsetTimingConstraint(self, element: ET.Element, constraint: OffsetTimingConstraint):
        self.logger.debug("writeOffsetTimingConstraint %s", constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalRefType(element, "SOURCE-REF", constraint.getSourceRef())
        self.setChildElementOptionalRefType(element, "TARGET-REF", constraint.getTargetRef())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.writeVariationPointCapable(element, constraint)

    def writePeriodicEventTriggering(self, element: ET.Element, constraint: PeriodicEventTriggering):
        self.logger.debug("writePeriodicEventTriggering %s", constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setMultidimensionalTime(element, "MINIMUM-INTER-ARRIVAL-TIME", constraint.getMinimumInterArrivalTime())
        self.setMultidimensionalTime(element, "JITTER", constraint.getJitter())
        self.setMultidimensionalTime(element, "PERIOD", constraint.getPeriod())
        self.writeVariationPointCapable(element, constraint)

    def writeScheduleTableEntry(self, element: ET.Element, entry: ScheduleTableEntry):
        self.setDocumentationBlock(element, "INTRODUCTION", entry.getIntroduction())
        self.setChildElementOptionalTimeValue(element, "DELAY", entry.getDelay())
        self.setChildElementOptionalIntegerValue(element, "POSITION-IN-TABLE", entry.getPositionInTable())

    def writeSporadicEventTriggering(self, element: ET.Element, constraint: SporadicEventTriggering):
        self.logger.debug("writeSporadicEventTriggering %s", constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setMultidimensionalTime(element, "MINIMUM-INTER-ARRIVAL-TIME", constraint.getMinimumInterArrivalTime())
        self.setMultidimensionalTime(element, "MAXIMUM-INTER-ARRIVAL-TIME", constraint.getMaximumInterArrivalTime())
        self.setMultidimensionalTime(element, "JITTER", constraint.getJitter())
        self.setMultidimensionalTime(element, "PERIOD", constraint.getPeriod())
        self.writeVariationPointCapable(element, constraint)

    def writeSynchronizationTimingConstraint(self, element: ET.Element, constraint: SynchronizationTimingConstraint):
        self.logger.debug("writeSynchronizationTimingConstraint %s", constraint.getShortName())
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
        self.writeVariationPointCapable(element, constraint)

    def writeTDEventBswModeDeclaration(self, element: ET.Element, event: TDEventBswModeDeclaration):
        child_element = ET.SubElement(element, "TD-EVENT-BSW-MODE-DECLARATION")
        self.writeTDEventBsw(child_element, event)
        self.setChildElementOptionalRefType(child_element, "ENTRY-MODE-DECLARATION-REF", event.getEntryModeDeclarationRef())
        self.setChildElementOptionalRefType(child_element, "EXIT-MODE-DECLARATION-REF", event.getExitModeDeclarationRef())
        self.setChildElementOptionalRefType(child_element, "MODE-DECLARATION-REF", event.getModeDeclarationRef())
        enum = event.getTdEventBswModeDeclarationType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-BSW-MODE-DECLARATION-TYPE", enum)
        self.writeVariationPointCapable(child_element, event)

    def writeTDEventCom(self, element: ET.Element, event: "TDEventCom"):
        self.writeTimingDescriptionEvent(element, event)
        self.setChildElementOptionalRefType(element, "ECU-INSTANCE-REF", event.getEcuInstanceRef())

    def writeTDEventCycleStart(self, element: ET.Element, event: "TDEventCycleStart"):
        self.writeTDEventCom(element, event)
        self.setChildElementOptionalIntegerValue(element, "CYCLE-REPETITION", event.getCycleRepetition())

    def writeTDEventFrame(self, element: ET.Element, event: "TDEventFrame"):
        child_element = ET.SubElement(element, "TD-EVENT-FRAME")
        self.writeTDEventCom(child_element, event)
        self.setChildElementOptionalRefType(child_element, "FRAME-REF", event.getFrameRef())
        self.setChildElementOptionalRefType(child_element, "PHYSICAL-CHANNEL-REF", event.getPhysicalChannelRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-TYPE", enum)

    def writeTDEventIPdu(self, element: ET.Element, event: "TDEventIPdu"):
        child_element = ET.SubElement(element, "TD-EVENT-I-PDU")
        self.writeTDEventCom(child_element, event)
        self.setChildElementOptionalRefType(child_element, "I-PDU-REF", event.getIPduRef())
        self.setChildElementOptionalRefType(child_element, "PHYSICAL-CHANNEL-REF", event.getPhysicalChannelRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-TYPE", enum)

    def writeTDEventISignal(self, element: ET.Element, event: "TDEventISignal"):
        child_element = ET.SubElement(element, "TD-EVENT-I-SIGNAL")
        self.writeTDEventCom(child_element, event)
        self.setChildElementOptionalRefType(child_element, "I-SIGNAL-REF", event.getISignalRef())
        self.setChildElementOptionalRefType(child_element, "PHYSICAL-CHANNEL-REF", event.getPhysicalChannelRef())
        enum = event.getTdEventType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-TYPE", enum)

    def writeTDEventModeDeclaration(self, element: ET.Element, event: TDEventModeDeclaration):
        child_element = ET.SubElement(element, "TD-EVENT-MODE-DECLARATION")
        self.writeTDEventVfbPort(child_element, event)
        self.setChildElementOptionalRefType(child_element, "ENTRY-MODE-DECLARATION-REF", event.getEntryModeDeclarationRef())
        self.setChildElementOptionalRefType(child_element, "EXIT-MODE-DECLARATION-REF", event.getExitModeDeclarationRef())
        self.setChildElementOptionalRefType(child_element, "MODE-DECLARATION-REF", event.getModeDeclarationRef())
        enum = event.getTdEventModeDeclarationType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-MODE-DECLARATION-TYPE", enum)
        self.writeVariationPointCapable(child_element, event)

    def writeTDEventOccurrenceExpression(self, element: ET.Element, expression: TDEventOccurrenceExpression):
        self.writeARObject(element, expression)
        arguments = expression.getArguments()
        if len(arguments) > 0:
            arguments_tag = ET.SubElement(element, "ARGUMENTS")
            for argument in arguments:
                self.writeAutosarOperationArgumentInstance(arguments_tag, argument)
        formula = expression.getFormula()
        if formula is not None:
            self.writeTDEventOccurrenceExpressionFormula(ET.SubElement(element, "FORMULA"), formula)
        modes = expression.getModes()
        if len(modes) > 0:
            modes_tag = ET.SubElement(element, "MODES")
            for mode in modes:
                self.writeTimingModeInstance(modes_tag, mode)
        variables = expression.getVariables()
        if len(variables) > 0:
            variables_tag = ET.SubElement(element, "VARIABLES")
            for variable in variables:
                self.writeAutosarVariableInstance(variables_tag, variable)

    def writeTDEventOccurrenceExpressionFormula(self, element: ET.Element, formula: TDEventOccurrenceExpressionFormula):
        self.writeARObject(element, formula)
        self.setChildElementOptionalRefType(element, "ARGUMENT-REF", formula.getArgumentRef())
        self.setChildElementOptionalRefType(element, "EVENT-REF", formula.getEventRef())
        self.setChildElementOptionalRefType(element, "MODE-REF", formula.getModeRef())
        self.setChildElementOptionalRefType(element, "VARIABLE-REF", formula.getVariableRef())
        text = formula.getMixedString()
        if text is not None:
            element.text = text

    def writeTDEventOperation(self, element: ET.Element, event: TDEventOperation):
        child_element = ET.SubElement(element, "TD-EVENT-OPERATION")
        self.writeTDEventVfbPort(child_element, event)
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", event.getOperationRef())
        enum = event.getTdEventOperationType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-OPERATION-TYPE", enum)
        self.writeVariationPointCapable(child_element, event)

    def writeTDEventSwcInternalBehavior(self, element: ET.Element, event: TDEventSwcInternalBehavior):
        child_element = ET.SubElement(element, "TD-EVENT-SWC-INTERNAL-BEHAVIOR")
        self.writeTDEventSwc(child_element, event)
        self.setChildElementOptionalRefType(child_element, "RUNNABLE-REF", event.getRunnableRef())
        enum = event.getTdEventSwcInternalBehaviorType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-SWC-INTERNAL-BEHAVIOR-TYPE", enum)
        self.setChildElementOptionalRefType(child_element, "VARIABLE-ACCESS-REF", event.getVariableAccessRef())
        self.writeVariationPointCapable(child_element, event)

    def writeTDEventVariableDataPrototype(self, element: ET.Element, event: TDEventVariableDataPrototype):
        child_element = ET.SubElement(element, "TD-EVENT-VARIABLE-DATA-PROTOTYPE")
        self.writeTDEventVfbPort(child_element, event)
        self.setChildElementOptionalRefType(child_element, "DATA-ELEMENT-REF", event.getDataElementRef())
        enum = event.getTdEventVariableDataPrototypeType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-VARIABLE-DATA-PROTOTYPE-TYPE", enum)
        self.writeVariationPointCapable(child_element, event)

    def writePostBuildVariantCriterionValueSet(self, element: ET.Element, value_set: PostBuildVariantCriterionValueSet):
        if value_set is not None:
            child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CRITERION-VALUE-SET")
            self.writeIdentifiable(child_element, value_set)
            values = value_set.getPostBuildVariantCriterionValues()
            if len(values) > 0:
                values_tag = ET.SubElement(child_element, "POST-BUILD-VARIANT-CRITERION-VALUES")
                for value in values:
                    self.writePostBuildVariantCriterionValue(values_tag, value)
            self.writeVariationPointCapable(child_element, value_set)

    def writePostBuildVariantCriterionValue(self, element: ET.Element, value: PostBuildVariantCriterionValue):
        child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CRITERION-VALUE")
        self.writeARObject(child_element, value)
        self.setChildElementOptionalRefType(child_element, "VARIANT-CRITERION-REF", value.getVariantCriterionRef())
        self.setChildElementOptionalIntegerValue(child_element, "VALUE", value.getValue())
        self.setAnnotations(child_element, "ANNOTATIONS", value.getAnnotations())

    def writeTraceable(self, element: ET.Element, traceable: Traceable):
        self.writeMultilanguageReferrable(element, traceable)
        self.writeTraceableLevel(element, traceable)

    def writeMixedContentForUnitNames(self, element: ET.Element, content: MixedContentForUnitNames):
        self.writeARObject(element, content)
        self.setSuperscriptText(element, "SUP", content.getSup())
        self.setSuperscriptText(element, "SUB", content.getSub())

    def setSingleLanguageUnitNames(self, element: ET.Element, key: str, name: Optional[SingleLanguageUnitNames]):
        if name is not None:
            child_element = ET.SubElement(element, key)
            self.writeSingleLanguageUnitNamesContent(child_element, name)

    def writeNonqueuedSenderComSpec(self, element: ET.Element, com_spec: NonqueuedSenderComSpec):
        child_element = ET.SubElement(element, "NONQUEUED-SENDER-COM-SPEC")
        self.writeSenderComSpec(child_element, com_spec)
        self.setDataFilter(child_element, "DATA-FILTER", com_spec.getDataFilter())
        self.setChildValueSpecification(child_element, "INIT-VALUE", com_spec.getInitValue())

    def writeModeSwitchSenderComSpec(self, element: ET.Element, com_spec: ModeSwitchSenderComSpec):
        child_element = ET.SubElement(element, "MODE-SWITCH-SENDER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", com_spec.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", com_spec.getModeGroupRef())
        self.writeModeSwitchedAckRequest(child_element, com_spec.getModeSwitchedAck())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))

    def setApplicationCompositeElementInPortInterfaceInstanceRef(self, element: ET.Element, key: str, iref: Optional[ApplicationCompositeElementInPortInterfaceInstanceRef]):  # noqa E501
        if iref is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalRefType(child_element, "ROOT-DATA-PROTOTYPE-REF", iref.getRootDataPrototypeRef())
            for ref in iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", iref.getTargetDataPrototypeRef())
        return iref

    def writeSwValues(self, element: ET.Element, sw_values: Optional[SwValues]):
        if sw_values is not None:
            child_element = ET.SubElement(element, "SW-VALUES-PHYS")
            self.writeARObject(child_element, sw_values)
            for vf in sw_values.getVfs():
                self.setChildElementOptionalNumericalValue(child_element, "VF", vf)
            self.setChildElementOptionalVerbatimString(child_element, "VT", sw_values.getVt())
            for v in sw_values.getVs():
                self.setChildElementOptionalNumericalValue(child_element, "V", v)
            self.writeValueGroup(child_element, sw_values.getVg())
            for vtf in sw_values.getVtfs():
                self.writeNumericalOrText(child_element, vtf)

    def writeValueGroup(self, element: ET.Element, value_group: Optional[ValueGroup]):
        if value_group is not None:
            child_element = ET.SubElement(element, "VG")
            self.writeValueGroupContent(child_element, value_group)

    def writeValueList(self, element: ET.Element, value_list: Optional[ValueList]):
        if value_list is not None:
            child_element = ET.SubElement(element, "SW-ARRAYSIZE")
            self.writeValueListContent(child_element, value_list)

    def writeSwValueCont(self, element: ET.Element, cont: Optional[SwValueCont]):
        if cont is not None:
            child_element = ET.SubElement(element, "SW-VALUE-CONT")
            self.writeARObject(child_element, cont)
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", cont.unitRef)
            self.setSingleLanguageUnitNames(child_element, "UNIT-DISPLAY-NAME", cont.unitDisplayName)
            self.writeValueList(child_element, cont.swArraysize)
            self.writeSwValues(child_element, cont.swValuesPhys)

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
                    self.writeConstantReference(elements_tag, sub_element)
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

    def writeReferenceValueSpecification(self, element: ET.Element, value_spec: ReferenceValueSpecification):
        if value_spec is not None:
            value_spec_tag = ET.SubElement(element, "REFERENCE-VALUE-SPECIFICATION")
            self.writeValueSpecification(value_spec_tag, value_spec)
            self.setChildElementOptionalRefType(value_spec_tag, "REFERENCE-VALUE-REF", value_spec.getReferenceValueRef())

    def writeConstantSpecificationMapping(self, element: ET.Element, mapping: ConstantSpecificationMapping):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if mapping is not None:
            mapping_tag = ET.SubElement(element, "CONSTANT-SPECIFICATION-MAPPING")
            self.writeARObject(mapping_tag, mapping)
            self.setChildElementOptionalRefType(mapping_tag, "APPL-CONSTANT-REF", mapping.getApplConstantRef())
            self.setChildElementOptionalRefType(mapping_tag, "IMPL-CONSTANT-REF", mapping.getImplConstantRef())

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

    def writeModeSwitchReceiverComSpec(self, element: ET.Element, com_spec: ModeSwitchReceiverComSpec):
        self.logger.debug("writeModeSwitchReceiverComSpec")
        child_element = ET.SubElement(element, "MODE-SWITCH-RECEIVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", com_spec.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", com_spec.getModeGroupRef())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-ASYNCHRONOUS-MODE-SWITCH", com_spec.getSupportsAsynchronousModeSwitch())

    def writeClientServerAnnotation(self, element: ET.Element, annotation: ClientServerAnnotation):
        child_element = ET.SubElement(element, "CLIENT-SERVER-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", annotation.getOperationRef())

    def writeModePortAnnotation(self, element: ET.Element, annotation: ModePortAnnotation):
        child_element = ET.SubElement(element, "MODE-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", annotation.getModeGroupRef())

    def writeParameterPortAnnotation(self, element: ET.Element, annotation: ParameterPortAnnotation):
        child_element = ET.SubElement(element, "PARAMETER-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "PARAMETER-REF", annotation.getParameterRef())

    def writeTriggerPortAnnotation(self, element: ET.Element, annotation: TriggerPortAnnotation):
        child_element = ET.SubElement(element, "TRIGGER-PORT-ANNOTATION")
        self.setChildElementOptionalRefType(child_element, "TRIGGER-REF", annotation.getTriggerRef())

    def writeParameterSwComponentType(self, element: ET.Element, sw_component: ParameterSwComponentType):
        self.logger.debug("writeParameterSwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "PARAMETER-SW-COMPONENT-TYPE")
        self.writeSwComponentType(child_element, sw_component)
        self.writeParameterSwComponentTypeConstantMappingRefs(child_element, sw_component)
        self.writeParameterSwComponentTypeDataTypeMappingRefs(child_element, sw_component)
        self.writeParameterSwComponentTypeInstantiationDataDefProps(child_element, sw_component)
        self.writeVariationPointCapable(child_element, sw_component)

    def writeChapter(self, element: ET.Element, chapter: Chapter, tag_name: str):
        child_element = ET.SubElement(element, tag_name)
        # VARIATION-POINT is held back here and emitted last: XSD group CHAPTER
        # (AUTOSAR_00052.xsd L16355) declares the CHAPTER-MODEL choice first and
        # VARIATION-POINT at sequenceOffset=10000.
        self.writeIdentifiable(child_element, chapter)
        helpEntry_value = chapter.getHelpEntry()
        if helpEntry_value is not None:
            child_element.set("HELP-ENTRY", helpEntry_value.getValue())
        chapter_model = chapter.getChapterModel()
        if chapter_model is not None:
            self.writeChapterModel(child_element, chapter_model)
        self.writeVariationPointCapable(child_element, chapter)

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
        child_element = ET.SubElement(element, "DOCUMENTATION-CONTEXT")
        self.writeMultilanguageReferrable(child_element, context)
        feature_iref = context.getFeatureIRef()
        if feature_iref is not None:
            self.setAnyInstanceRef(child_element, "FEATURE-IREF", feature_iref)
        self.setChildElementOptionalRefType(child_element, "IDENTIFIABLE-REF", context.getIdentifiableRef())

    def writeChapterContent(self, element: ET.Element, chapter_content: ChapterContent):
        # The CHAPTER-CONTENT XSD group is inlined into CHAPTER / PREDEFINED-CHAPTER:
        # its members are written directly under the owning element (Rule 0027).
        self.writeTopicContentOrMsrQuery(element, chapter_content.getTopicContent())
        self.writePrms(element, chapter_content.getPrms())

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
                self.writeMsrQueryProps(child_element, msrQueryProps_value)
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
                self.writeTable(element, table_value)
            traceableTable_value = topic_content.getTraceableTable()
            if traceableTable_value is not None:
                self.writeTraceableTable(element, traceableTable_value)

    def writeTopic1(self, element: ET.Element, topic1: Topic1):
        child_element = ET.SubElement(element, "TOPIC-1")
        # VARIATION-POINT is held back here and emitted last: XSD group TOPIC-1
        # (AUTOSAR_00052.xsd L16707) declares the TOPIC-CONTENT-OR-MSR-QUERY choice
        # first and VARIATION-POINT at sequenceOffset=10000.
        self.writeIdentifiable(child_element, topic1)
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
                self.writeMsrQueryProps(child_element, msrQueryProps_value)
            msrQueryResultTopic1_value = msr_query_topic1.getMsrQueryResultTopic1()
            if msrQueryResultTopic1_value is not None:
                self.writeMsrQueryResultTopic1(child_element, msrQueryResultTopic1_value)

    def writeMsrQueryResultChapter(self, element: ET.Element, result: Optional[MsrQueryResultChapter]):
        if result is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-RESULT-CHAPTER")
            self.writeMsrQueryResultChapterContent(child_element, result)

    def writeMsrQueryResultTopic1(self, element: ET.Element, result: Optional[MsrQueryResultTopic1]):
        if result is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-RESULT-TOPIC-1")
            self.writeMsrQueryResultTopic1Content(child_element, result)

    def writeMsrQueryChapter(self, element: ET.Element, msr_query_chapter: Optional[MsrQueryChapter]):
        if msr_query_chapter is not None:
            child_element = ET.SubElement(element, "MSR-QUERY-CHAPTER")
            self.writePaginateable(child_element, msr_query_chapter)
            msrQueryProps_value = msr_query_chapter.getMsrQueryProps()
            if msrQueryProps_value is not None:
                self.writeMsrQueryProps(child_element, msrQueryProps_value)
            msrQueryResultChapter_value = msr_query_chapter.getMsrQueryResultChapter()
            if msrQueryResultChapter_value is not None:
                self.writeMsrQueryResultChapter(child_element, msrQueryResultChapter_value)

    def writeSwComponentType(self, element: ET.Element, sw_component: SwComponentType):
        self.writeIdentifiable(element, sw_component)
        self.writeSwComponentTypeSwComponentDocumentation(element, sw_component)
        self.writeSwComponentTypeConsistencyNeeds(element, sw_component)
        self.writeSwComponentTypePorts(element, sw_component)
        self.writeSwComponentTypePortGroups(element, sw_component)
        self.writeSwComponentTypeSwcMappingConstraints(element, sw_component)
        self.writeSwComponentTypeUnitGroups(element, sw_component)

    def writeSwComponentPrototype(self, element: ET.Element, prototype: SwComponentPrototype):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        prototype_tag = ET.SubElement(element, "SW-COMPONENT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.setChildElementOptionalRefType(prototype_tag, "TYPE-TREF", prototype.getTypeTRef())
        self.writeVariationPointCapable(prototype_tag, prototype)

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

    def writeCompositionSwComponentType(self, parent: ET.Element, sw_component: CompositionSwComponentType):
        child_element = ET.SubElement(parent, "COMPOSITION-SW-COMPONENT-TYPE")

        self.writeSwComponentType(child_element, sw_component)
        self.writeCompositionSwComponentTypeComponents(child_element, sw_component)
        self.writeCompositionSwComponentTypeSwConnectors(child_element, sw_component)
        self.writeCompositionSwComponentTypeConstantValueMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeDataTypeMappingSet(child_element, sw_component)
        self.writeCompositionSwComponentTypeInstantiationRTEEventProps(child_element, sw_component)
        self.writeCompositionSwComponentTypePhysicalDimensionMapping(child_element, sw_component)
        self.writeVariationPointCapable(child_element, sw_component)

    def writeColspec(self, element: ET.Element, colspec: Colspec):
        child_element = ET.SubElement(element, "COLSPEC")
        self.writeARObject(child_element, colspec)
        align_value = colspec.getAlign()
        if align_value is not None:
            child_element.attrib["ALIGN"] = align_value.getValue()
        colname_value = colspec.getColname()
        if colname_value is not None:
            child_element.attrib["COLNAME"] = colname_value.getValue()
        colnum_value = colspec.getColnum()
        if colnum_value is not None:
            child_element.attrib["COLNUM"] = colnum_value.getValue()
        colsep_value = colspec.getColsep()
        if colsep_value is not None:
            child_element.attrib["COLSEP"] = colsep_value.getValue()
        colwidth_value = colspec.getColwidth()
        if colwidth_value is not None:
            child_element.attrib["COLWIDTH"] = colwidth_value.getValue()
        rowsep_value = colspec.getRowsep()
        if rowsep_value is not None:
            child_element.attrib["ROWSEP"] = rowsep_value.getValue()

    def writeRow(self, element: ET.Element, row: Row):
        child_element = ET.SubElement(element, "ROW")
        self.writePaginateable(child_element, row)
        for entry in row.getEntries():
            self.writeEntry(child_element, entry)
        rowsep_value = row.getRowsep()
        if rowsep_value is not None:
            child_element.attrib["ROWSEP"] = rowsep_value.getValue()
        valign_value = row.getValign()
        if valign_value is not None:
            child_element.attrib["VALIGN"] = valign_value.getValue()

    def writeTbody(self, element: ET.Element, tbody: Optional[Tbody]):
        if tbody is not None:
            self.writeARObject(element, tbody)
            for row in tbody.getRows():
                self.writeRow(element, row)
            valign_value = tbody.getValign()
            if valign_value is not None:
                element.attrib["VALIGN"] = valign_value.getValue()

    def writeTgroup(self, element: ET.Element, tgroup: Tgroup):
        class_element = ET.SubElement(element, "TGROUP")
        self.writeARObject(class_element, tgroup)
        for colspec in tgroup.getColspecs():
            self.writeColspec(class_element, colspec)
        thead_value = tgroup.getThead()
        if thead_value is not None:
            child_element = ET.SubElement(class_element, "THEAD")
            self.writeTbody(child_element, thead_value)
        tfoot_value = tgroup.getTfoot()
        if tfoot_value is not None:
            child_element = ET.SubElement(class_element, "TFOOT")
            self.writeTbody(child_element, tfoot_value)
        tbody_value = tgroup.getTbody()
        if tbody_value is not None:
            child_element = ET.SubElement(class_element, "TBODY")
            self.writeTbody(child_element, tbody_value)
        align_value = tgroup.getAlign()
        if align_value is not None:
            class_element.attrib["ALIGN"] = align_value.getValue()
        cols_value = tgroup.getCols()
        if cols_value is not None:
            class_element.attrib["COLS"] = str(cols_value.getValue())
        colsep_value = tgroup.getColsep()
        if colsep_value is not None:
            class_element.attrib["COLSEP"] = colsep_value.getValue()
        rowsep_value = tgroup.getRowsep()
        if rowsep_value is not None:
            class_element.attrib["ROWSEP"] = rowsep_value.getValue()

    def writeTable(self, element: ET.Element, table: Optional[Table]):
        if table is not None:
            child_element = ET.SubElement(element, "TABLE")
            self.writePaginateable(child_element, table)
            self.setCaption(child_element, "TABLE-CAPTION", table.getTableCaption())
            for tgroup in table.getTgroups():
                self.writeTgroup(child_element, tgroup)
            colsep_value = table.getColsep()
            if colsep_value is not None:
                child_element.attrib["COLSEP"] = colsep_value.getValue()
            float_value = table.getFloat()
            if float_value is not None:
                child_element.attrib["FLOAT"] = float_value.getValue()
            frame_value = table.getFrame()
            if frame_value is not None:
                child_element.attrib["FRAME"] = frame_value.getValue()
            helpEntry_value = table.getHelpEntry()
            if helpEntry_value is not None:
                child_element.attrib["HELP-ENTRY"] = helpEntry_value.getValue()
            orient_value = table.getOrient()
            if orient_value is not None:
                child_element.attrib["ORIENT"] = orient_value.getValue()
            pgwide_value = table.getPgwide()
            if pgwide_value is not None:
                child_element.attrib["PGWIDE"] = pgwide_value.getValue()
            rowsep_value = table.getRowsep()
            if rowsep_value is not None:
                child_element.attrib["ROWSEP"] = rowsep_value.getValue()
            tabstyle_value = table.getTabstyle()
            if tabstyle_value is not None:
                child_element.attrib["TABSTYLE"] = tabstyle_value.getValue()

    def writeSwPointerTargetProps(self, element: ET.Element, props: Optional[SwPointerTargetProps]):
        if props is not None:
            child_element = ET.SubElement(element, "SW-POINTER-TARGET-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalLiteral(child_element, "TARGET-CATEGORY", props.getTargetCategory())
            self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
            self.setChildElementOptionalRefType(child_element, "FUNCTION-POINTER-SIGNATURE-REF", props.getFunctionPointerSignatureRef())

    def writeApplicationDataType(self, element: ET.Element, data_type: ApplicationDataType):
        self.writeAutosarDataType(element, data_type)

    def writeApplicationCompositeDataType(self, element: ET.Element, data_type: ApplicationCompositeDataType):
        self.writeApplicationDataType(element, data_type)

    def writeApplicationPrimitiveDataType(self, element: ET.Element, data_type: ApplicationPrimitiveDataType):
        self.logger.debug("writeApplicationPrimitiveDataType %s", data_type.getShortName())
        data_type_tag = ET.SubElement(element, "APPLICATION-PRIMITIVE-DATA-TYPE")
        self.writeApplicationDataType(data_type_tag, data_type)
        self.writeVariationPointCapable(data_type_tag, data_type)

    def writeApplicationRecordElement(self, element: ET.Element, prototype: ApplicationRecordElement):
        child_element = ET.SubElement(element, "APPLICATION-RECORD-ELEMENT")
        self.writeApplicationCompositeElementDataPrototype(child_element, prototype)
        self.setChildElementOptionalBooleanValue(child_element, "IS-OPTIONAL", prototype.getIsOptional())
        self.writeVariationPointCapable(child_element, prototype)

    def writeApplicationRecordDataType(self, element: ET.Element, data_type: ApplicationRecordDataType):
        data_type_tag = ET.SubElement(element, "APPLICATION-RECORD-DATA-TYPE")
        self.writeApplicationDataType(data_type_tag, data_type)
        self.writeApplicationRecordDataTypeElements(data_type_tag, data_type)
        self.writeVariationPointCapable(data_type_tag, data_type)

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
            self.writeValueList(child_element, axis_cont.getSwArraysize())
            self.writeSwValues(child_element, axis_cont.getSwValuesPhys())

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

    def writeCalibrationParameterValue(self, element: ET.Element, value: CalibrationParameterValue):
        self.logger.debug("writeCalibrationParameterValue")
        child_element = ET.SubElement(element, "CALIBRATION-PARAMETER-VALUE")
        self.writeARObject(child_element, value)
        self.setChildValueSpecification(child_element, "APPL-INIT-VALUE", value.getApplInitValue())
        self.setChildValueSpecification(child_element, "IMPL-INIT-VALUE", value.getImplInitValue())
        self.setChildElementOptionalRefType(child_element, "INITIALIZED-PARAMETER-REF", value.getInitializedParameterRef())
        self.writeVariationPointCapable(child_element, value)

    def writeCalibrationParameterValueSet(self, element: ET.Element, calprm_value_set: CalibrationParameterValueSet):
        self.logger.debug("writeCalibrationParameterValueSet %s", calprm_value_set.getShortName())
        child_element = ET.SubElement(element, "CALIBRATION-PARAMETER-VALUE-SET")
        self.writeIdentifiable(child_element, calprm_value_set)
        values = calprm_value_set.getCalibrationParameterValues()
        if len(values) > 0:
            values_element = ET.SubElement(child_element, "CALIBRATION-PARAMETER-VALUES")
            for value in values:
                self.writeCalibrationParameterValue(values_element, value)
        self.writeVariationPointCapable(child_element, calprm_value_set)

    def setRModeInAtomicSwcInstanceRef(self, element: ET.Element, key: str, iref: RModeInAtomicSwcInstanceRef):
        child_element = ET.SubElement(element, key)
        self.writeRModeInAtomicSwcInstanceRefContent(child_element, iref)

    def writePOperationInAtomicSwcInstanceRef(self, element: ET.Element, iref: Optional[POperationInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, "OPERATION-IREF")
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", iref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-PROVIDED-OPERATION-REF", iref.getTargetProvidedOperationRef())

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
            self.writeVariationPointCapable(child_element, event)

    def writeInternalTriggerOccurredEvent(self, element: ET.Element, event: InternalTriggerOccurredEvent):
        if event is not None:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGER-OCCURRED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())
            self.writeVariationPointCapable(child_element, event)

    def writeBackgroundEvent(self, element: ET.Element, event: BackgroundEvent):
        if event is not None:
            child_element = ET.SubElement(element, "BACKGROUND-EVENT")
            self.writeRTEEvent(child_element, event)
            self.writeVariationPointCapable(child_element, event)

    def writeDataWriteCompletedEvent(self, element: ET.Element, event: DataWriteCompletedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-WRITE-COMPLETED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())
            self.writeVariationPointCapable(child_element, event)

    def writeExternalTriggerOccurredEvent(self, element: ET.Element, event: ExternalTriggerOccurredEvent):
        if event is not None:
            child_element = ET.SubElement(element, "EXTERNAL-TRIGGER-OCCURRED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.writeRTriggerInAtomicSwcInstanceRef(child_element, event.getTriggerIRef())
            self.writeVariationPointCapable(child_element, event)

    def writeVariableInAtomicSWCTypeInstanceRef(self, element: ET.Element, iref: Optional[VariableInAtomicSWCTypeInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, "AUTOSAR-VARIABLE-IREF")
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
            self.writeVariableInAtomicSWCTypeInstanceRef(child_element, ref.getAutosarVariableIRef())
            self.setChildElementOptionalRefType(child_element, "LOCAL-VARIABLE-REF", ref.getLocalVariableRef())

    def setComponentInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[ComponentInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeComponentInSystemInstanceRefContent(child_element, ref)

    def setOperationInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: Optional[OperationInSystemInstanceRef]):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writeOperationInSystemInstanceRefContent(child_element, ref)

    def setPortGroupInSystemInstanceRef(self, element: ET.Element, tag_name: str, ref: PortGroupInSystemInstanceRef):
        if ref is not None:
            child_element = ET.SubElement(element, tag_name)
            self.writePortGroupInSystemInstanceRefContent(child_element, ref)

    def writeVariableAccess(self, element: ET.Element, access: VariableAccess):
        child_element = ET.SubElement(element, "VARIABLE-ACCESS")
        self.writeAbstractAccessPoint(child_element, access)
        self.setAutosarVariableRef(child_element, "ACCESSED-VARIABLE", access.getAccessedVariable())
        scope = access.getScope()
        if scope is not None:
            scope_element = ET.SubElement(child_element, "SCOPE")
            scope_element.text = scope.getValue()
        self.writeVariationPointCapable(child_element, access)

    def writeParameterInAtomicSWCTypeInstanceRef(self, element: ET.Element, parameter_iref: Optional[ParameterInAtomicSWCTypeInstanceRef]):
        if parameter_iref is not None:
            child_element = ET.SubElement(element, "AUTOSAR-PARAMETER-IREF")
            self.setChildElementOptionalRefType(child_element, "PORT-PROTOTYPE-REF", parameter_iref.getPortPrototypeRef())
            self.setChildElementOptionalRefType(child_element, "ROOT-PARAMETER-DATA-PROTOTYPE-REF", parameter_iref.getRootParameterDataPrototypeRef())
            for ref in parameter_iref.getContextDataPrototypeRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-DATA-PROTOTYPE-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-DATA-PROTOTYPE-REF", parameter_iref.getTargetDataPrototypeRef())

    def setAutosarParameterRef(self, element: ET.Element, key: str, parameter_ref: Optional[AutosarParameterRef]):
        if parameter_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, parameter_ref)
            self.writeParameterInAtomicSWCTypeInstanceRef(child_element, parameter_ref.getAutosarParameterIRef())
            self.setChildElementOptionalRefType(child_element, "LOCAL-PARAMETER-REF", parameter_ref.getLocalParameterRef())

    def writeParameterAccess(self, element: ET.Element, parameter_access: ParameterAccess):
        child_element = ET.SubElement(element, "PARAMETER-ACCESS")
        self.writeAbstractAccessPoint(child_element, parameter_access)
        self.setAutosarParameterRef(child_element, "ACCESSED-PARAMETER", parameter_access.getAccessedParameter())
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", parameter_access.getSwDataDefProps())
        self.writeVariationPointCapable(child_element, parameter_access)

    def writeROperationInAtomicSwcInstanceRef(self, element: ET.Element, iref: Optional[ROperationInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, "OPERATION-IREF")
            self.writeARObject(child_element, iref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-R-PORT-REF", iref.getContextRPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-REQUIRED-OPERATION-REF", iref.getTargetRequiredOperationRef())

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

    def setPTriggerInAtomicSwcTypeInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[PTriggerInAtomicSwcTypeInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writePTriggerInAtomicSwcTypeInstanceRefContent(child_element, instance_ref)

    def setPModeGroupInAtomicSwcInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[PModeGroupInAtomicSwcInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeModeGroupInAtomicSwcInstanceRef(child_element, instance_ref)
            self.setChildElementOptionalRefType(child_element, "CONTEXT-P-PORT-REF", instance_ref.getContextPPortRef())
            self.setChildElementOptionalRefType(child_element, "TARGET-MODE-GROUP-REF", instance_ref.getTargetModeGroupRef())

    def writeModeAccessPoint(self, element: ET.Element, point: ModeAccessPoint):
        if point is not None:
            child_element = ET.SubElement(element, "MODE-ACCESS-POINT")
            self.writeARObject(child_element, point)
            self.writeModeAccessPointIdent(child_element, point.getIdent())
            self.setModeGroupIRef(child_element, "MODE-GROUP-IREF", point.getModeGroupIRef())
            self.writeVariationPointCapable(child_element, point)

    def writeInternalTriggeringPoint(self, element: ET.Element, point: InternalTriggeringPoint):
        if point is not None:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGERING-POINT")
            self.writeAbstractAccessPoint(child_element, point)
            policy = point.getSwImplPolicy()
            if policy is not None:
                policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
                policy_element.text = policy.getValue()
            self.writeVariationPointCapable(child_element, point)

    def writeParameterDataPrototype(self, element: ET.Element, prototype: ParameterDataPrototype):
        child_element = ET.SubElement(element, "PARAMETER-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildValueSpecification(child_element, "INIT-VALUE", prototype.getInitValue())
        self.writeVariationPointCapable(child_element, prototype)

    def writeVariationPointProxy(self, element: ET.Element, proxy: VariationPointProxy):
        child_element = ET.SubElement(element, "VARIATION-POINT-PROXY")
        self.writeIdentifiable(child_element, proxy)
        self.setConditionByFormula(child_element, proxy.getConditionAccess(), "CONDITION-ACCESS")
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
            if isinstance(value_access, LimitValueVariationPoint):
                tag = "LIMIT"
            elif isinstance(value_access, NumericalValueVariationPoint):
                tag = "NUMERICAL-VALUE-VARIATION-POINT"
            elif isinstance(value_access, BooleanValueVariationPoint):
                tag = "BOOLEAN-VALUE-VARIATION-POINT"
            elif isinstance(value_access, FloatValueVariationPoint):
                tag = "FLOAT-VALUE-VARIATION-POINT"
            elif isinstance(value_access, IntegerValueVariationPoint):
                tag = "INTEGER-VALUE-VARIATION-POINT"
            elif isinstance(value_access, PositiveIntegerValueVariationPoint):
                tag = "POSITIVE-INTEGER-VALUE-VARIATION-POINT"
            elif isinstance(value_access, TimeValueValueVariationPoint):
                tag = "TIME-VALUE-VARIATION-POINT"
            elif isinstance(value_access, UnlimitedIntegerValueVariationPoint):
                tag = "UNLIMITED-INTEGER-VALUE-VARIATION-POINT"
            else:
                self.notImplemented("Unsupported VALUE-ACCESS type <%s>" % type(value_access).__name__)
                return
            sub_element = ET.SubElement(value_access_element, tag)
            self.writeAttributeValueVariationPoint(sub_element, value_access)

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
        child_element = ET.SubElement(element, "TIMING-DESCRIPTION-EVENT-CHAIN")
        self.writeIdentifiable(child_element, chain)
        self.setChildElementOptionalBooleanValue(child_element, "IS-PIPELINING-PERMITTED", chain.getIsPipeliningPermitted())
        self.setChildElementOptionalRefType(child_element, "STIMULUS-REF", chain.getStimulusRef())
        self.setChildElementOptionalRefType(child_element, "RESPONSE-REF", chain.getResponseRef())
        segments = chain.getSegmentRefs()
        if len(segments) > 0:
            segments_tag = ET.SubElement(child_element, "SEGMENT-REFS")
            for segment in segments:
                self.setChildElementOptionalRefType(segments_tag, "SEGMENT-REF", segment)
        self.writeVariationPointCapable(child_element, chain)

    def writeTDEventFrClusterCycleStart(self, element: ET.Element, event: "TDEventFrClusterCycleStart"):
        child_element = ET.SubElement(element, "TD-EVENT-FR-CLUSTER-CYCLE-START")
        self.writeTDEventCycleStart(child_element, event)
        self.setChildElementOptionalRefType(child_element, "FR-CLUSTER-REF", event.getFrClusterRef())

    def writeTDEventVfb(self, element: ET.Element, event: TDEventVfb):
        self.writeTimingDescriptionEvent(element, event)
        self.writeEOCComponentIRef(element, event.getComponentIRef())

    def writeTDEventBswInternalBehavior(self, element: ET.Element, event: TDEventBswInternalBehavior):
        child_element = ET.SubElement(element, "TD-EVENT-BSW-INTERNAL-BEHAVIOR")
        self.writeTimingDescriptionEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "BSW-MODULE-ENTITY-REF", event.getBswModuleEntityRef())
        enum = event.getTdEventBswInternalBehaviorType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-BSW-INTERNAL-BEHAVIOR-TYPE", enum)
        self.writeVariationPointCapable(child_element, event)

    def writeTDEventBswModule(self, element: ET.Element, event: TDEventBswModule):
        child_element = ET.SubElement(element, "TD-EVENT-BSW-MODULE")
        self.writeTDEventBsw(child_element, event)
        self.setChildElementOptionalRefType(child_element, "BSW-MODULE-ENTRY-REF", event.getBswModuleEntryRef())
        enum = event.getTdEventBswModuleType()
        if enum is not None:
            self.setChildElementOptionalLiteral(child_element, "TD-EVENT-BSW-MODULE-TYPE", enum)
        self.writeVariationPointCapable(child_element, event)

    def writeTDEventComplex(self, element: ET.Element, event: TDEventComplex):
        child_element = ET.SubElement(element, "TD-EVENT-COMPLEX")
        self.writeTimingDescriptionEvent(child_element, event)
        self.writeVariationPointCapable(child_element, event)

    def writeConfidenceInterval(self, element: ET.Element, interval: ConfidenceInterval):
        child_element = ET.SubElement(element, "CONFIDENCE-INTERVAL")
        self.writeARObject(child_element, interval)
        self.setMultidimensionalTime(child_element, "LOWER-BOUND", interval.getLowerBound())
        self.setChildElementOptionalFloatValue(child_element, "PROPABILITY", interval.getPropability())
        self.setMultidimensionalTime(child_element, "UPPER-BOUND", interval.getUpperBound())

    def writeAutosarOperationArgumentInstance(self, element: ET.Element, instance: AutosarOperationArgumentInstance):
        child_element = ET.SubElement(element, "AUTOSAR-OPERATION-ARGUMENT-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        iref = instance.getOperationArgumentInstanceIRef()
        if iref is not None:
            iref_tag = ET.SubElement(child_element, "OPERATION-ARGUMENT-INSTANCE-IREF")
            self.writeOperationArgumentInComponentInstanceRef(iref_tag, iref)
        self.writeVariationPointCapable(child_element, instance)

    def writeComponentInCompositionInstanceRef(self, element: ET.Element, iref: ComponentInCompositionInstanceRef):
        self.writeARObject(element, iref)
        self.setChildElementOptionalRefType(element, "BASE-REF", iref.getBaseRef())
        for context_component_ref in iref.getContextComponentRefs():
            self.setChildElementOptionalRefType(element, "CONTEXT-COMPONENT-REF", context_component_ref)
        self.setChildElementOptionalRefType(element, "TARGET-COMPONENT-REF", iref.getTargetComponentRef())

    def writeAutosarVariableInstance(self, element: ET.Element, instance: AutosarVariableInstance):
        child_element = ET.SubElement(element, "AUTOSAR-VARIABLE-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        iref = instance.getVariableInstanceIRef()
        if iref is not None:
            iref_tag = ET.SubElement(child_element, "VARIABLE-INSTANCE-IREF")
            self.writeVariableInComponentInstanceRef(iref_tag, iref)
        self.writeVariationPointCapable(child_element, instance)

    def writeLatencyTimingConstraint(self, element: ET.Element, constraint: LatencyTimingConstraint):
        self.logger.debug("writeLatencyTimingConstraint %s", constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalLiteral(element, "LATENCY-CONSTRAINT-TYPE", constraint.getLatencyConstraintType())
        self.setChildElementOptionalRefType(element, "SCOPE-REF", constraint.getScopeRef())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "NOMINAL", constraint.getNominal())
        self.writeVariationPointCapable(element, constraint)

    def writeAgeConstraint(self, element: ET.Element, constraint: AgeConstraint):
        self.logger.debug("writeAgeConstraint %s", constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setChildElementOptionalRefType(element, "SCOPE-REF", constraint.getScopeRef())
        self.writeVariationPointCapable(element, constraint)

    def writeExecutionTimeConstraint(self, element: ET.Element, constraint: ExecutionTimeConstraint):
        self.logger.debug("writeExecutionTimeConstraint %s", constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.writeEOCComponentIRef(element, constraint.getComponentIRef())
        self.setChildElementOptionalRefType(element, "EXECUTABLE-REF", constraint.getExecutableRef())
        self.setChildElementOptionalLiteral(element, "EXECUTION-TIME-TYPE", constraint.getExecutionTimeType())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.writeVariationPointCapable(element, constraint)

    def writeEventTriggeringConstraint(self, element: ET.Element, constraint: EventTriggeringConstraint):
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalRefType(element, "EVENT-REF", constraint.getEventRef())

    def writeConcretePatternEventTriggering(self, element: ET.Element, constraint: ConcretePatternEventTriggering):
        self.logger.debug("writeConcretePatternEventTriggering %s", constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setMultidimensionalTime(element, "PATTERN-JITTER", constraint.getPatternJitter())
        self.setMultidimensionalTime(element, "PATTERN-PERIOD", constraint.getPatternPeriod())
        offsets = constraint.getOffsets()
        if len(offsets) > 0:
            offsets_tag = ET.SubElement(element, "OFFSETS")
            for offset in offsets:
                self.setMultidimensionalTime(offsets_tag, "TIME-VALUE", offset)
        self.setMultidimensionalTime(element, "PATTERN-LENGTH", constraint.getPatternLength())
        self.writeVariationPointCapable(element, constraint)

    def writeBurstPatternEventTriggering(self, element: ET.Element, constraint: BurstPatternEventTriggering):
        self.logger.debug("writeBurstPatternEventTriggering %s", constraint.getShortName())
        self.writeEventTriggeringConstraint(element, constraint)
        self.setChildElementOptionalPositiveInteger(element, "MAX-NUMBER-OF-OCCURRENCES", cast(Integer, constraint.getMaxNumberOfOccurrences()))
        self.setMultidimensionalTime(element, "MINIMUM-INTER-ARRIVAL-TIME", constraint.getMinimumInterArrivalTime())
        self.setMultidimensionalTime(element, "PATTERN-JITTER", constraint.getPatternJitter())
        self.setMultidimensionalTime(element, "PATTERN-LENGTH", constraint.getPatternLength())
        self.setMultidimensionalTime(element, "PATTERN-PERIOD", constraint.getPatternPeriod())
        self.setChildElementOptionalPositiveInteger(element, "MIN-NUMBER-OF-OCCURRENCES", cast(Integer, constraint.getMinNumberOfOccurrences()))
        self.writeVariationPointCapable(element, constraint)

    def writeArbitraryEventTriggering(self, element: ET.Element, constraint: ArbitraryEventTriggering):
        self.logger.debug("writeArbitraryEventTriggering %s", constraint.getShortName())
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
                self.writeConfidenceInterval(confidence_intervals_tag, interval)
        self.writeVariationPointCapable(element, constraint)

    def writeEOCExecutableEntityRef(self, element: ET.Element, entity_ref: EOCExecutableEntityRef):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF")
        self.writeEOCExecutableEntityRefAbstract(child_element, entity_ref)
        self.setChildElementOptionalRefType(child_element, "BSW-MODULE-INSTANCE-REF", entity_ref.getBswModuleInstanceRef())
        self.writeEOCComponentIRef(child_element, entity_ref.getComponentIRef())
        self.setChildElementOptionalRefType(child_element, "EXECUTABLE-REF", entity_ref.getExecutableRef())
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, "SUCCESSOR-REFS", entity_ref.getSuccessorRefs())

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

    def writeRoleBasedDataAssignment(self, element: ET.Element, assignment: RoleBasedDataAssignment):
        child_element = ET.SubElement(element, "ROLE-BASED-DATA-ASSIGNMENT")
        self.writeARObject(child_element, assignment)
        self.setChildElementOptionalIdentifier(child_element, "ROLE", assignment.getRole())
        self.setAutosarVariableRef(child_element, "USED-DATA-ELEMENT", assignment.getUsedDataElement())
        self.setAutosarParameterRef(child_element, "USED-PARAMETER-ELEMENT", assignment.getUsedParameterElement())
        self.setChildElementOptionalRefType(child_element, "USED-PIM-REF", assignment.getUsedPimRef())
        self.writeVariationPointCapable(child_element, assignment)

    def writeBswMgrNeeds(self, element: ET.Element, needs: BswMgrNeeds):
        child_element = ET.SubElement(element, "BSW-MGR-NEEDS")
        self.writeServiceNeeds(child_element, needs)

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
        self.logger.debug("write DiagnosticCommunicationManagerNeeds %s", needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "SERVICE-REQUEST-CALLBACK-TYPE", needs.getServiceRequestCallbackType())

    def writeDiagnosticRoutineNeeds(self, element: ET.Element, needs: DiagnosticRoutineNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-ROUTINE-NEEDS")
        self.logger.debug("write DiagnosticRoutineNeeds %s", needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalEnumValue(child_element, "DIAG-ROUTINE-TYPE", needs.getDiagRoutineType())
        self.setChildElementOptionalIntegerValue(child_element, "RID-NUMBER", cast(Integer, needs.getRidNumber()))

    def writeDiagnosticValueNeeds(self, element: ET.Element, needs: DiagnosticValueNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-VALUE-NEEDS")
        self.logger.debug("write DiagnosticValueNeeds %s", needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalPositiveInteger(child_element, "DATA-LENGTH", cast(Integer, needs.getDataLength()))
        self.setChildElementOptionalEnumValue(child_element, "DIAGNOSTIC-VALUE-ACCESS", needs.getDiagnosticValueAccess())
        self.setChildElementOptionalIntegerValue(child_element, "DID-NUMBER", cast(Integer, needs.getDidNumber()))
        self.setChildElementOptionalBooleanValue(child_element, "FIXED-LENGTH", needs.getFixedLength())
        self.setChildElementOptionalEnumValue(child_element, "PROCESSING-STYLE", needs.getProcessingStyle())

    def writeDiagEventDebounceCounterBased(self, element: ET.Element, algorithm: DiagEventDebounceCounterBased):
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

    def writeDiagEventDebounceMonitorInternal(self, element: ET.Element, algorithm: DiagEventDebounceMonitorInternal):
        child_element = ET.SubElement(element, "DIAG-EVENT-DEBOUNCE-MONITOR-INTERNAL")
        self.writeDiagnosticCapabilityElement(child_element, cast(DiagnosticCapabilityElement, algorithm))

    def writeDiagEventDebounceTimeBased(self, element: ET.Element, algorithm: DiagEventDebounceTimeBased):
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
                self.writeDiagEventDebounceCounterBased(child_element, algorithm)
            elif isinstance(algorithm, DiagEventDebounceMonitorInternal):
                self.writeDiagEventDebounceMonitorInternal(child_element, algorithm)
            elif isinstance(algorithm, DiagEventDebounceTimeBased):
                self.writeDiagEventDebounceTimeBased(child_element, algorithm)
            else:
                self.notImplemented("Unsupported DiagEventDebounceAlgorithm <%s>" % type(algorithm))

    def writeDiagnosticIoControlNeeds(self, element: ET.Element, needs: DiagnosticIoControlNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-IO-CONTROL-NEEDS")
        self.writeDiagnosticCapabilityElement(child_element, needs)
        self.setChildElementOptionalRefType(child_element, "CURRENT-VALUE-REF", needs.getCurrentValueRef())
        self.setChildElementOptionalBooleanValue(child_element, "FREEZE-CURRENT-STATE-SUPPORTED", needs.getFreezeCurrentStateSupported())
        self.setChildElementOptionalBooleanValue(child_element, "RESET-TO-DEFAULT-SUPPORTED", needs.getResetToDefaultSupported())
        self.setChildElementOptionalBooleanValue(child_element, "SHORT-TERM-ADJUSTMENT-SUPPORTED", needs.getShortTermAdjustmentSupported())

    def writeDiagnosticEventManagerNeeds(self, element: ET.Element, needs: DiagnosticEventManagerNeeds):
        child_element = ET.SubElement(element, "DIAGNOSTIC-EVENT-MANAGER-NEEDS")
        self.logger.debug("write DiagnosticEventManagerNeeds %s", needs.getShortName())
        self.writeDiagnosticCapabilityElement(child_element, needs)

    def writeCryptoServiceNeeds(self, element: ET.Element, needs: CryptoServiceNeeds):
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalString(child_element, "ALGORITHM-FAMILY", needs.getAlgorithmFamily())
        self.setChildElementOptionalString(child_element, "ALGORITHM-MODE", needs.getAlgorithmMode())
        self.setChildElementOptionalString(child_element, "CRYPTO-KEY-DESCRIPTION", needs.getCryptoKeyDescription())
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-KEY-LENGTH", cast(Integer, needs.getMaximumKeyLength()))

    def writeDltUserNeeds(self, element: ET.Element, needs: DltUserNeeds):
        child_element = ET.SubElement(element, "DLT-USER-NEEDS")
        self.writeServiceNeeds(child_element, needs)

    def writeSyncTimeBaseMgrUserNeeds(self, element: ET.Element, needs: SyncTimeBaseMgrUserNeeds):
        child_element = ET.SubElement(element, "SYNC-TIME-BASE-MGR-USER-NEEDS")
        self.logger.debug("write SyncTimeBaseMgrUserNeeds %s", needs.getShortName())
        self.writeServiceNeeds(child_element, needs)

    def writeSwcServiceDependency(self, element: ET.Element, dependency: SwcServiceDependency):
        child_element = ET.SubElement(element, "SWC-SERVICE-DEPENDENCY")
        self.writeServiceDependency(child_element, dependency)
        self.writeSwcServiceDependencyAssignedData(child_element, dependency)
        self.writeSwcServiceDependencyAssignedPorts(child_element, dependency)
        self.writeSwcServiceDependencyRepresentedPortGroup(child_element, dependency)
        self.writeSwcServiceDependencyServiceNeeds(child_element, dependency)

    def writeIncludedModeDeclarationGroupSet(self, element: ET.Element, set: IncludedModeDeclarationGroupSet):
        if set is not None:
            child_element = ET.SubElement(element, "INCLUDED-MODE-DECLARATION-GROUP-SET")
            refs = set.getModeDeclarationGroupRefs()
            if len(refs) > 0:
                refs_tag = ET.SubElement(child_element, "MODE-DECLARATION-GROUP-REFS")
                for ref in refs:
                    self.setChildElementOptionalRefType(refs_tag, "MODE-DECLARATION-GROUP-REF", ref)
            self.setChildElementOptionalIdentifier(child_element, "PREFIX", set.getPrefix())

    def writeSwcInternalBehavior(self, element: ET.Element, behavior: SwcInternalBehavior):
        self.logger.debug("writeSwInternalBehavior %s", behavior.getShortName())
        child_element = ET.SubElement(element, "SWC-INTERNAL-BEHAVIOR")
        self.writeInternalBehavior(child_element, behavior)

        self.writeSwcInternalBehaviorArTypedPerInstanceMemories(child_element, behavior)
        self.writeSwcInternalBehaviorEvents(child_element, behavior)
        self.writeSwcInternalBehaviorExclusiveAreaPolicies(child_element, behavior)
        self.writeSwcInternalBehaviorExplicitInterRunnableVariables(child_element, behavior)
        self.setChildElementOptionalEnumValue(child_element, "HANDLE-TERMINATION-AND-RESTART", behavior.getHandleTerminationAndRestart())
        self.writeSwcInternalBehaviorImplicitInterRunnableVariables(child_element, behavior)
        self.writeIncludedDataTypeSets(child_element, behavior.getIncludedDataTypeSets())
        self.writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(child_element, behavior)
        self.writeSwcInternalBehaviorInstantiationDataDefProps(child_element, behavior)
        self.writeSwcInternalBehaviorPerInstanceMemories(child_element, behavior)
        self.setSwcInternalBehaviorParameterDataPrototypes(child_element, "PER-INSTANCE-PARAMETERS", behavior.getPerInstanceParameters())
        self.writeSwcInternalBehaviorPortAPIOptions(child_element, behavior)
        self.writeSwcInternalBehaviorRunnables(child_element, behavior)
        self.writeSwcInternalBehaviorServiceDependencies(child_element, behavior)
        self.setSwcInternalBehaviorParameterDataPrototypes(child_element, "SHARED-PARAMETERS", behavior.getSharedParameters())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-MULTIPLE-INSTANTIATION", behavior.getSupportsMultipleInstantiation())
        self.writeSwcInternalBehaviorVariationPointProxies(child_element, behavior)
        self.writeVariationPointCapable(child_element, behavior)

    def writeAtomicSwComponentType(self, element: ET.Element, sw_component: AtomicSwComponentType):
        self.writeSwComponentType(element, sw_component)
        self.writeAtomicSwComponentTypeInternalBehaviors(element, sw_component.getInternalBehavior())
        self.writeSymbolProps(element, sw_component.getSymbolProps())

    def writeComplexDeviceDriverSwComponentType(self, element: ET.Element, sw_component: ComplexDeviceDriverSwComponentType):
        self.logger.debug("writeComplexDeviceDriverSwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeHardwareElementRefs(child_element, sw_component.getHardwareElementRefs())
        self.writeVariationPointCapable(child_element, sw_component)

    def setMultidimensionalTime(self, element: ET.Element, key: str, value: Optional[MultidimensionalTime]):
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeMultidimensionalTimeContent(child_element, value)

    def writeAnalyzedExecutionTime(self, element: ET.Element, execution_time: AnalyzedExecutionTime):
        child_element = ET.SubElement(element, "ANALYZED-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setMultidimensionalTime(child_element, "BEST-CASE-EXECUTION-TIME", execution_time.getBestCaseExecutionTime())
        self.setMultidimensionalTime(child_element, "WORST-CASE-EXECUTION-TIME", execution_time.getWorstCaseExecutionTime())

    def writeMcSupportData(self, element: ET.Element, support: Optional[McSupportData]):
        if support is not None:
            child_element = ET.SubElement(element, "MC-SUPPORT")
            emulation_supports = support.getEmulationSupports()
            if len(emulation_supports) > 0:
                supports_element = ET.SubElement(child_element, "EMULATION-SUPPORTS")
                for emulation_support in emulation_supports:
                    self.writeMcSwEmulationMethodSupport(supports_element, emulation_support)
            mc_parameter_instances = support.getMcParameterInstances()
            if len(mc_parameter_instances) > 0:
                instances_element = ET.SubElement(child_element, "MC-PARAMETER-INSTANCES")
                for instance in mc_parameter_instances:
                    self.writeMcDataInstance(instances_element, instance)
            mc_variable_instances = support.getMcVariableInstances()
            if len(mc_variable_instances) > 0:
                instances_element = ET.SubElement(child_element, "MC-VARIABLE-INSTANCES")
                for instance in mc_variable_instances:
                    self.writeMcDataInstance(instances_element, instance)
            measurable_system_constant_values_refs = support.getMeasurableSystemConstantValuesRefs()
            if len(measurable_system_constant_values_refs) > 0:
                refs_element = ET.SubElement(child_element, "MEASURABLE-SYSTEM-CONSTANT-VALUES-REFS")
                for ref in measurable_system_constant_values_refs:
                    self.setChildElementOptionalRefType(refs_element, "MEASURABLE-SYSTEM-CONSTANT-VALUES-REF", ref)
            rpt_support_data = support.getRptSupportData()
            if rpt_support_data is not None:
                self.writeRptSupportData(child_element, rpt_support_data)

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
        self.writeVariationPointCapable(child_element, dependency)

    def setVariableDataPrototypeInSystemInstanceRef(self, element: ET.Element, key: str, instance_ref: Optional[VariableDataPrototypeInSystemInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeVariableDataPrototypeInSystemInstanceRefContent(child_element, instance_ref)

    def writeVariableDataPrototype(self, element: ET.Element, prototype: VariableDataPrototype):
        self.logger.debug("writeVariableDataPrototype %s", prototype.getShortName())
        child_element = ET.SubElement(element, "VARIABLE-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildValueSpecification(child_element, "INIT-VALUE", prototype.getInitValue())
        self.writeVariationPointCapable(child_element, prototype)

    def writeBswCalledEntity(self, element: ET.Element, entity: BswCalledEntity):
        self.logger.debug("Write BswCalledEntity <%s>", entity.getShortName())
        child_element = ET.SubElement(element, "BSW-CALLED-ENTITY")
        self.writeBswModuleEntity(child_element, entity)
        self.writeVariationPointCapable(child_element, entity)

    def writeBswTimingEvent(self, element: ET.Element, event: BswTimingEvent):
        self.logger.debug("Write BswTimingEvent <%s>", event.getShortName())
        child_element = ET.SubElement(element, "BSW-TIMING-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())
        self.writeVariationPointCapable(child_element, event)

    def writeBswBackgroundEvent(self, element: ET.Element, event: BswBackgroundEvent):
        self.logger.debug("Write BswTimingEvent <%s>", event.getShortName())
        child_element = ET.SubElement(element, "BSW-BACKGROUND-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.writeVariationPointCapable(child_element, event)

    def writeBswInternalTriggerOccurredEvent(self, element: ET.Element, event: BswInternalTriggerOccurredEvent):
        self.logger.debug("Write BswInternalTriggerOccurredEvent <%s>", event.getShortName())
        child_element = ET.SubElement(element, "BSW-INTERNAL-TRIGGER-OCCURRED-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())
        self.writeVariationPointCapable(child_element, event)

    def writeBswExternalTriggerOccurredEvent(self, element: ET.Element, event: BswExternalTriggerOccurredEvent):
        self.logger.debug("Write BswExternalTriggerOccurredEvent <%s>", event.getShortName())
        child_element = ET.SubElement(element, "BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "TRIGGER-REF", event.getTriggerRef())
        self.writeVariationPointCapable(child_element, event)

    def writeBswModeSwitchEvent(self, element: ET.Element, event: BswModeSwitchEvent):
        self.logger.debug("Write BswModeSwitchEvent <%s>", event.getShortName())
        child_element = ET.SubElement(element, "BSW-MODE-SWITCH-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalLiteral(child_element, "ACTIVATION", event.getActivation())
        irefs = event.getModeIRefs()
        if len(irefs) > 0:
            mode_irefs_tag = ET.SubElement(child_element, "MODE-IREFS")
            for iref in irefs:
                self.setModeInBswModuleDescriptionInstanceRef(mode_irefs_tag, "MODE-IREF", iref)
        self.writeVariationPointCapable(child_element, event)

    def writeBswModeSwitchedAckEvent(self, element: ET.Element, event: BswModeSwitchedAckEvent):
        self.logger.debug("Write BswModeSwitchedAckEvent <%s>", event.getShortName())
        child_element = ET.SubElement(element, "BSW-MODE-SWITCHED-ACK-EVENT")
        self.writeBswScheduleEvent(child_element, event)
        self.setChildElementOptionalRefType(child_element, "MODE-GROUP-REF", event.getModeGroupRef())
        self.writeVariationPointCapable(child_element, event)

    def writeBswModeSenderPolicy(self, element: ET.Element, policy: BswModeSenderPolicy):
        child_element = ET.SubElement(element, "BSW-MODE-SENDER-POLICY")
        self.writeARObject(child_element, policy)
        self.writeBswModeSwitchAckRequest(child_element, policy.getAckRequest())
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", policy.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "PROVIDED-MODE-GROUP-REF", policy.getProvidedModeGroupRef())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, policy.getQueueLength()))
        self.writeVariationPointCapable(child_element, policy)

    def writeBswModeSwitchAckRequest(self, element: ET.Element, request: Optional[BswModeSwitchAckRequest]):
        if request is not None:
            child_element = ET.SubElement(element, "ACK-REQUEST")
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", request.getTimeout())

    def writeBswInternalTriggeringPoint(self, element: ET.Element, point: BswInternalTriggeringPoint):
        child_element = ET.SubElement(element, "BSW-INTERNAL-TRIGGERING-POINT")
        self.writeIdentifiable(child_element, point)
        policy = point.getSwImplPolicy()
        if policy is not None:
            policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
            policy_element.text = policy.getValue()
        if isinstance(point, VariationPointCapable):
            self.writeVariationPoint(child_element, point.getVariationPoint())

    def writeBswModeReceiverPolicy(self, element: ET.Element, policy: BswModeReceiverPolicy):
        child_element = ET.SubElement(element, "BSW-MODE-RECEIVER-POLICY")
        self.writeARObject(child_element, policy)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", policy.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "REQUIRED-MODE-GROUP-REF", policy.getRequiredModeGroupRef())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-ASYNCHRONOUS-MODE-SWITCH", policy.getSupportsAsynchronousModeSwitch())
        self.writeVariationPointCapable(child_element, policy)

    def writeBswTriggerDirectImplementation(self, element: ET.Element, implementation: BswTriggerDirectImplementation):
        child_element = ET.SubElement(element, "BSW-TRIGGER-DIRECT-IMPLEMENTATION")
        self.writeARObject(child_element, implementation)
        self.setChildElementOptionalIdentifier(child_element, "CAT-2-ISR", implementation.getCat2Isr())
        self.setChildElementOptionalRefType(child_element, "MASTERED-TRIGGER-REF", implementation.getMasteredTriggerRef())
        self.setChildElementOptionalIdentifier(child_element, "TASK", implementation.getTask())
        self.writeVariationPointCapable(child_element, implementation)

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

    def writeBswSchedulerNamePrefix(self, element: ET.Element, prefix: BswSchedulerNamePrefix):
        child_element = ET.SubElement(element, "BSW-SCHEDULER-NAME-PREFIX")
        self.writeImplementationProps(child_element, prefix)
        self.writeVariationPointCapable(child_element, prefix)

    def writeTrigger(self, element: ET.Element, trigger: Trigger):
        child_element = ET.SubElement(element, "TRIGGER")
        self.writeIdentifiable(child_element, trigger)
        policy = trigger.getSwImplPolicy()
        if policy is not None:
            policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
            policy_element.text = policy.getValue()
        self.setMultidimensionalTime(child_element, "TRIGGER-PERIOD", trigger.getTriggerPeriod())
        self.writeVariationPointCapable(child_element, trigger)

    def writeSwcBswRunnableMapping(self, element: ET.Element, mapping: SwcBswRunnableMapping):
        child_element = ET.SubElement(element, "SWC-BSW-RUNNABLE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "BSW-ENTITY-REF", mapping.getBswEntityRef())
        self.setChildElementOptionalRefType(child_element, "SWC-RUNNABLE-REF", mapping.getSwcRunnableRef())
        self.writeVariationPoint(child_element, mapping.getVariationPoint())

    def writeSwcBswSynchronizedModeGroupPrototype(self, element: ET.Element, mode_group: SwcBswSynchronizedModeGroupPrototype):
        child_element = ET.SubElement(element, "SWC-BSW-SYNCHRONIZED-MODE-GROUP-PROTOTYPE")
        self.setChildElementOptionalRefType(child_element, "BSW-MODE-GROUP-REF", mode_group.getBswModeGroupRef())
        self.setPModeGroupInAtomicSwcInstanceRef(child_element, "SWC-MODE-GROUP-IREF", mode_group.getSwcModeGroupIRef())
        self.writeVariationPoint(child_element, mode_group.getVariationPoint())

    def writeSwcBswSynchronizedTrigger(self, element: ET.Element, trigger: SwcBswSynchronizedTrigger):
        child_element = ET.SubElement(element, "SWC-BSW-SYNCHRONIZED-TRIGGER")
        self.setChildElementOptionalRefType(child_element, "BSW-TRIGGER-REF", trigger.getBswTriggerRef())
        self.setPTriggerInAtomicSwcTypeInstanceRef(child_element, "SWC-TRIGGER-IREF", trigger.getSwcTriggerIRef())
        self.writeVariationPoint(child_element, trigger.getVariationPoint())

    def writeSwcBswMapping(self, element: ET.Element, mapping: SwcBswMapping):
        self.logger.debug("writeBswModuleDescription %s", mapping.getShortName())
        child_element = ET.SubElement(element, "SWC-BSW-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "BSW-BEHAVIOR-REF", mapping.getBswBehaviorRef())
        self.writeSwcBswRunnableMappings(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "SWC-BEHAVIOR-REF", mapping.getSwcBehaviorRef())
        self.writeSwcBswSynchronizedModeGroups(child_element, mapping)
        self.writeSwcBswSynchronizedTriggers(child_element, mapping)
        self.writeVariationPointCapable(child_element, mapping)

    def writeAutosarEngineeringObject(self, element: ET.Element, obj: AutosarEngineeringObject):
        child_element = ET.SubElement(element, "AUTOSAR-ENGINEERING-OBJECT")
        self.writeEngineeringObject(child_element, obj)

    def writeImplementationDataTypeElement(self, element: ET.Element, impl_data_type_element: ImplementationDataTypeElement):
        self.logger.debug("writeImplementationDataTypeElement %s", impl_data_type_element.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE-ELEMENT")
        self.writeAbstractImplementationDataTypeElement(child_element, impl_data_type_element)
        self.setChildElementOptionalLiteral(child_element, "ARRAY-IMPL-POLICY", impl_data_type_element.getArrayImplPolicy())
        self.setChildElementOptionalPositiveInteger(child_element, "ARRAY-SIZE", cast(Integer, impl_data_type_element.getArraySize()))
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-HANDLING", impl_data_type_element.getArraySizeHandling())
        self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", impl_data_type_element.getArraySizeSemantics())
        self.setChildElementOptionalBooleanValue(child_element, "IS-OPTIONAL", impl_data_type_element.getIsOptional())
        self.writeImplementationDataTypeElementSubElements(child_element, impl_data_type_element)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", impl_data_type_element.getSwDataDefProps())

    def writeImplementationDataType(self, element: ET.Element, data_type: ImplementationDataType):
        self.logger.debug("writeImplementationDataType %s", data_type.getShortName())
        child_element = ET.SubElement(element, "IMPLEMENTATION-DATA-TYPE")
        self.writeAutosarDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        self.setChildElementOptionalBooleanValue(child_element, "IS-STRUCT-WITH-OPTIONAL-ELEMENT", data_type.getIsStructWithOptionalElement())
        self.writeImplementationDataTypeSubElements(child_element, data_type)
        self.writeImplementationDataTypeSymbolProps(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "TYPE-EMITTER", data_type.getTypeEmitter())
        self.writeVariationPointCapable(child_element, data_type)

    def writeArgumentDataPrototype(self, element: ET.Element, prototype: ArgumentDataPrototype):
        child_element = ET.SubElement(element, "ARGUMENT-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildElementOptionalLiteral(child_element, "DIRECTION", prototype.getDirection())
        self.setChildElementOptionalLiteral(child_element, "SERVER-ARGUMENT-IMPL-POLICY", prototype.getServerArgumentImplPolicy())
        self.writeVariationPointCapable(child_element, prototype)

    def writeClientServerOperation(self, element: ET.Element, operation: ClientServerOperation):
        self.logger.debug("writeClientServerOperation %s", operation.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION")
        self.writeIdentifiable(child_element, operation)
        self.writeClientServerOperationArguments(child_element, operation)
        self.setChildElementOptionalBooleanValue(child_element, "DIAG-ARG-INTEGRITY", operation.getDiagArgIntegrity())
        self.writeClientServerOperationPossibleErrorRefs(child_element, operation)
        self.writeVariationPointCapable(child_element, operation)

    def writeDataInterface(self, element: ET.Element, interface: DataInterface):
        self.writePortInterface(element, interface)

    def writeParameterInterface(self, element: ET.Element, interface: ParameterInterface):
        self.logger.debug("Write ParameterInterface %s", interface.getShortName())
        child_element = ET.SubElement(element, "PARAMETER-INTERFACE")
        self.writeDataInterface(child_element, interface)
        self.setSwcInternalBehaviorParameterDataPrototypes(child_element, "PARAMETERS", interface.getParameters())

    def writeApplicationSwComponentType(self, element: ET.Element, sw_component: ApplicationSwComponentType):
        self.logger.debug("writeApplicationSwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeVariationPointCapable(child_element, sw_component)

    def writeEcuAbstractionSwComponentType(self, element: ET.Element, sw_component: EcuAbstractionSwComponentType):
        self.logger.debug("writeEcuAbstractionSwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "ECU-ABSTRACTION-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeHardwareElementRefs(child_element, sw_component.getHardwareElementRefs())
        self.writeVariationPointCapable(child_element, sw_component)

    def writeApplicationArrayDataType(self, element: ET.Element, data_type: ApplicationArrayDataType):
        self.logger.debug("writeApplicationArrayDataType %s", data_type.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-ARRAY-DATA-TYPE")
        self.writeApplicationCompositeDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        self.writeApplicationArrayElement(child_element, data_type.getApplicationArrayElement())
        self.writeVariationPointCapable(child_element, data_type)

    def writeTriggerInterface(self, element: ET.Element, trigger_if: TriggerInterface):
        self.logger.debug("writeTriggerInterface %s", trigger_if.getShortName())
        child_element = ET.SubElement(element, "TRIGGER-INTERFACE")
        self.writePortInterface(child_element, trigger_if)
        self.writeTriggerInterfaceTriggers(child_element, trigger_if)

    def writeServiceSwComponentType(self, element: ET.Element, sw_component: ServiceSwComponentType):
        self.logger.debug("writeServiceSwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "SERVICE-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeVariationPointCapable(child_element, sw_component)

    def writeSensorActuatorSwComponentType(self, element: ET.Element, sw_component: SensorActuatorSwComponentType):
        self.logger.debug("writeSensorActuatorSwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "SENSOR-ACTUATOR-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.setChildElementOptionalRefType(child_element, "SENSOR-ACTUATOR-REF", sw_component.getSensorActuatorRef())
        self.writeVariationPointCapable(child_element, sw_component)

    def writeServiceProxySwComponentType(self, element: ET.Element, sw_component: ServiceProxySwComponentType):
        self.logger.debug("writeServiceProxySwComponentType %s", sw_component.getShortName())
        child_element = ET.SubElement(element, "SERVICE-PROXY-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeVariationPointCapable(child_element, sw_component)

    def writeDataTypeMappingSet(self, element: ET.Element, mapping_set: DataTypeMappingSet):
        self.logger.debug("writeDataTypeMappingSet %s", mapping_set.getShortName())
        child_element = ET.SubElement(element, "DATA-TYPE-MAPPING-SET")
        self.writeIdentifiable(child_element, mapping_set)
        self.writeDataTypeMaps(child_element, mapping_set)
        self.writeModeRequestTypeMaps(child_element, mapping_set)

    def writeModeSwitchInterface(self, element: ET.Element, mode_interface: ModeSwitchInterface):
        self.logger.debug("writeModeSwitchInterface %s", mode_interface.getShortName())
        child_element = ET.SubElement(element, "MODE-SWITCH-INTERFACE")
        self.writePortInterface(child_element, mode_interface)
        self.writeModeSwitchInterfaceModeGroup(child_element, mode_interface)

    def writeExecutionOrderConstraint(self, element: ET.Element, constraint: ExecutionOrderConstraint):
        self.logger.debug("writeExecutionOrderConstraint %s", constraint.getShortName())
        child_element = ET.SubElement(element, "EXECUTION-ORDER-CONSTRAINT")
        self.writeTimingConstraint(child_element, constraint)
        self.setChildElementOptionalRefType(child_element, "BASE-COMPOSITION-REF", constraint.getBaseCompositionRef())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-ORDER-CONSTRAINT-TYPE", constraint.getExecutionOrderConstraintType())
        self.setChildElementOptionalBooleanValue(child_element, "IGNORE-ORDER-ALLOWED", constraint.getIgnoreOrderAllowed())
        self.setChildElementOptionalBooleanValue(child_element, "IS-EVENT", constraint.getIsEvent())
        self.writeExecutionOrderConstraintOrderedElement(child_element, constraint)
        self.setChildElementOptionalBooleanValue(child_element, "PERMIT-MULTIPLE-REFERENCES-TO-EE", constraint.getPermitMultipleReferencesToEE())
        self.writeVariationPointCapable(child_element, constraint)

    def writeSwcTiming(self, element: ET.Element, timing: SwcTiming):
        self.logger.debug("writeSWcTiming %s", timing.getShortName())
        child_element = ET.SubElement(element, "SWC-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", timing.getBehaviorRef())
        self.writeVariationPointCapable(child_element, timing)

    def writeVfbTiming(self, element: ET.Element, timing: VfbTiming):
        self.logger.debug("writeVfbTiming %s", timing.getShortName())
        child_element = ET.SubElement(element, "VFB-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "COMPONENT-REF", timing.getComponentRef())
        self.writeVariationPointCapable(child_element, timing)

    def writeSystemTiming(self, element: ET.Element, timing: SystemTiming):
        self.logger.debug("writeSystemTiming %s", timing.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "SYSTEM-REF", timing.getSystemRef())
        self.writeVariationPointCapable(child_element, timing)

    def writeBswModuleTiming(self, element: ET.Element, timing: BswModuleTiming):
        self.logger.debug("writeBswModuleTiming %s", timing.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", timing.getBehaviorRef())
        self.writeVariationPointCapable(child_element, timing)

    def writeEcuTiming(self, element: ET.Element, timing: EcuTiming):
        self.logger.debug("writeEcuTiming %s", timing.getShortName())
        child_element = ET.SubElement(element, "ECU-TIMING")
        self.writeIdentifiable(child_element, timing)
        self.writeTimingExtension(child_element, timing)
        self.setChildElementOptionalRefType(child_element, "ECU-CONFIGURATION-REF", timing.getEcuConfigurationRef())
        self.writeVariationPointCapable(child_element, timing)

    def writeLinUnconditionalFrame(self, element: ET.Element, frame: LinUnconditionalFrame):
        self.logger.debug("LinUnconditionalFrame %s", frame.getShortName())
        child_element = ET.SubElement(element, "LIN-UNCONDITIONAL-FRAME")
        self.writeFrame(child_element, frame)
        self.writeVariationPointCapable(child_element, frame)

    def writeLinSporadicFrame(self, element: ET.Element, frame: LinSporadicFrame):
        self.logger.debug("Write LinSporadicFrame %s", frame.getShortName())
        child_element = ET.SubElement(element, "LIN-SPORADIC-FRAME")
        self.writeFrame(child_element, frame)
        refs = frame.getSubstitutedFrameRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "SUBSTITUTED-FRAME-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "SUBSTITUTED-FRAME-REF", ref)
        self.writeVariationPointCapable(child_element, frame)

    def writeLinEventTriggeredFrame(self, element: ET.Element, frame: LinEventTriggeredFrame):
        self.logger.debug("Write LinEventTriggeredFrame %s", frame.getShortName())
        child_element = ET.SubElement(element, "LIN-EVENT-TRIGGERED-FRAME")
        self.writeFrame(child_element, frame)
        self.setChildElementOptionalRefType(child_element, "COLLISION-RESOLVING-SCHEDULE-REF", frame.getCollisionResolvingScheduleRef())
        refs = frame.getLinUnconditionalFrameRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "LIN-UNCONDITIONAL-FRAME-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "LIN-UNCONDITIONAL-FRAME-REF", ref)
        self.writeVariationPointCapable(child_element, frame)

    def writeNmNode(self, element: ET.Element, nm_node: NmNode):
        self.writeIdentifiable(element, nm_node)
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

    def writeCanNmNode(self, element: ET.Element, nm_node: CanNmNode):
        self.logger.debug("write CanNmNode %s", nm_node.getShortName())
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
        self.logger.debug("write UdpNmNode %s", nm_node.getShortName())
        child_element = ET.SubElement(element, "UDP-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.setChildElementOptionalBooleanValue(child_element, "ALL-NM-MESSAGES-KEEP-AWAKE", nm_node.getAllNmMessagesKeepAwake())
        self.setChildElementOptionalTimeValue(child_element, "NM-MSG-CYCLE-OFFSET", nm_node.getNmMsgCycleOffset())
        self.writeVariationPointCapable(child_element, nm_node)

    def writeFlexrayNmNode(self, element: ET.Element, nm_node: FlexrayNmNode):
        self.logger.debug("write FlexrayNmNode %s", nm_node.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-NM-NODE")
        self.writeNmNode(child_element, nm_node)
        self.writeVariationPointCapable(child_element, nm_node)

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

    def writeCanNmCluster(self, element: ET.Element, cluster: CanNmCluster):
        self.logger.debug("Write CanNmCluster <%s>", cluster.getShortName())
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
        self.logger.debug("Write UdpNmCluster <%s>", cluster.getShortName())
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
        self.logger.debug("Write FlexrayNmCluster <%s>", cluster.getShortName())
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
        self.writeIdentifiable(child_element, nm_ecu)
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

    def writeNmConfig(self, element: ET.Element, config: NmConfig):
        self.logger.debug("Write NmConfig <%s>", config.getShortName())
        child_element = ET.SubElement(element, "NM-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.writeNmConfigNmClusters(child_element, config)
        self.writeNmConfigNmClusterCouplings(child_element, config)
        self.writeNmConfigNmIfEcus(child_element, config)
        self.writeVariationPointCapable(child_element, config)

    def writeTpConfig(self, element: ET.Element, config: TpConfig):
        self.writeIdentifiable(element, config)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", config.getCommunicationClusterRef())

    def writeCanTpAddress(self, element: ET.Element, address: CanTpAddress):
        if address is not None:
            child_element = ET.SubElement(element, "CAN-TP-ADDRESS")
            self.writeIdentifiable(child_element, address)
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS", address.getTpAddress())
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS-EXTENSION-VALUE", address.getTpAddressExtensionValue())
            self.writeVariationPointCapable(child_element, address)

    def writeCanTpChannel(self, element: ET.Element, channel: CanTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "CAN-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "CHANNEL-ID", cast(Integer, channel.getChannelId()))
            channel_mode = channel.getChannelMode()
            if channel_mode is not None:
                channel_mode_element = ET.SubElement(child_element, "CHANNEL-MODE")
                channel_mode_element.text = channel_mode.getValue()
            self.writeVariationPointCapable(child_element, channel)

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

    def writeCanTpEcu(self, element: ET.Element, tp_ecu: CanTpEcu):
        if tp_ecu is not None:
            child_element = ET.SubElement(element, "CAN-TP-ECU")
            self.writeARObject(child_element, tp_ecu)
            self.setChildElementOptionalTimeValue(child_element, "CYCLE-TIME-MAIN-FUNCTION", tp_ecu.getCycleTimeMainFunction())
            self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", tp_ecu.getEcuInstanceRef())
            self.writeVariationPointCapable(child_element, tp_ecu)

    def writeCanTpConfig(self, element: ET.Element, config: CanTpConfig):
        self.logger.debug("Write CanTpConfig <%s>", config.getShortName())
        child_element = ET.SubElement(element, "CAN-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeCanTpConfigTpAddresses(child_element, config)
        self.writeCanTpConfigTpChannels(child_element, config)
        self.writeCanTpConfigTpConnections(child_element, config)
        self.writeCanTpConfigTpEcus(child_element, config)
        self.writeCanTpConfigTpNodes(child_element, config)
        self.writeVariationPointCapable(child_element, config)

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

    def writeJ1939TpNode(self, element: ET.Element, tp_node: J1939TpNode):
        if tp_node is not None:
            child_element = ET.SubElement(element, "J-1939-TP-NODE")
            self.writeIdentifiable(child_element, tp_node)
            self.setChildElementOptionalRefType(child_element, "CONNECTOR-REF", tp_node.getConnectorRef())
            self.setChildElementOptionalRefType(child_element, "TP-ADDRESS-REF", tp_node.getTpAddressRef())
            self.writeVariationPointCapable(child_element, tp_node)

    def writeJ1939TpConfig(self, element: ET.Element, config: J1939TpConfig):
        self.logger.debug("Write J1939TpConfig <%s>", config.getShortName())
        child_element = ET.SubElement(element, "J-1939-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeJ1939TpConfigTpAddresses(child_element, config)
        self.writeJ1939TpConfigTpConnections(child_element, config)
        self.writeJ1939TpConfigTpNodes(child_element, config)
        self.writeVariationPointCapable(child_element, config)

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

    def writeLinTpConfig(self, element: ET.Element, config: LinTpConfig):
        self.logger.debug("Write LinTpConfig <%s>", config.getShortName())
        child_element = ET.SubElement(element, "LIN-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeLinTpConfigTpAddresses(child_element, config)
        self.writeLinTpConfigTpConnections(child_element, config)
        self.writeLinTpConfigTpNodes(child_element, config)
        self.writeVariationPointCapable(child_element, config)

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

    def writeFlexrayTpEcu(self, element: ET.Element, tp_ecu: FlexrayTpEcu):
        if tp_ecu is not None:
            child_element = ET.SubElement(element, "FLEXRAY-TP-ECU")
            self.writeARObject(child_element, tp_ecu)
            self.setChildElementOptionalBooleanValue(child_element, "CANCELLATION", tp_ecu.getCancellation())
            self.setChildElementOptionalTimeValue(child_element, "CYCLE-TIME-MAIN-FUNCTION", tp_ecu.getCycleTimeMainFunction())
            self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", tp_ecu.getEcuInstanceRef())
            self.setChildElementOptionalBooleanValue(child_element, "FULL-DUPLEX-ENABLED", tp_ecu.getFullDuplexEnabled())
            self.writeVariationPointCapable(child_element, tp_ecu)

    def writeFlexrayTpConfig(self, element: ET.Element, config: FlexrayTpConfig):
        self.logger.debug("Write FlexrayTpConfig <%s>", config.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeFlexrayTpConfigPduPools(child_element, config)
        self.writeFlexrayTpConfigTpAddresses(child_element, config)
        self.writeFlexrayTpConfigTpConnections(child_element, config)
        self.writeFlexrayTpConfigTpConnectionControls(child_element, config)
        self.writeFlexrayTpConfigTpEcus(child_element, config)
        self.writeFlexrayTpConfigTpNodes(child_element, config)
        self.writeVariationPointCapable(child_element, config)

    def writeEthernetFrameTriggering(self, element: ET.Element, triggering: EthernetFrameTriggering):
        self.logger.debug("Write EthernetFrameTriggering %s", triggering.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.writeVariationPointCapable(child_element, triggering)

    def writeFlexrayAbsolutelyScheduledTiming(self, element: ET.Element, timing: FlexrayAbsolutelyScheduledTiming):
        if timing is not None:
            child_element = ET.SubElement(element, "FLEXRAY-ABSOLUTELY-SCHEDULED-TIMING")
            self.writeARObject(child_element, timing)
            self.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(child_element, timing)
            self.setChildElementOptionalPositiveInteger(child_element, "SLOT-ID", cast(Integer, timing.getSlotID()))

    def writePduTriggering(self, element: ET.Element, triggering: PduTriggering):
        self.logger.debug("Write PduTriggering %s", triggering.getShortName())
        child_element = ET.SubElement(element, "PDU-TRIGGERING")
        self.writeIdentifiable(child_element, triggering)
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

    def writeCanPhysicalChannel(self, element: ET.Element, channel: CanPhysicalChannel):
        self.logger.debug("Set CanPhysicalChannel %s", channel.getShortName())
        child_element = ET.SubElement(element, "CAN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.writeVariationPointCapable(child_element, channel)

    def writeApplicationEntry(self, element: ET.Element, entry: ApplicationEntry):
        if entry is not None:
            child_element = ET.SubElement(element, "APPLICATION-ENTRY")
            self.writeScheduleTableEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "FRAME-TRIGGERING-REF", entry.getFrameTriggeringRef())

    def writeAssignFrameId(self, element: ET.Element, entry: AssignFrameId):
        if entry is not None:
            child_element = ET.SubElement(element, "ASSIGN-FRAME-ID")
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "ASSIGNED-FRAME-TRIGGERING-REF", entry.getAssignedFrameTriggeringRef())

    def writeUnassignFrameId(self, element: ET.Element, entry: UnassignFrameId):
        if entry is not None:
            child_element = ET.SubElement(element, "UNASSIGN-FRAME-ID")
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "UNASSIGNED-FRAME-TRIGGERING-REF", entry.getUnassignedFrameTriggeringRef())

    def writeAssignFrameIdRange(self, element: ET.Element, entry: AssignFrameIdRange):
        if entry is not None:
            child_element = ET.SubElement(element, "ASSIGN-FRAME-ID-RANGE")
            self.writeLinConfigurationEntry(child_element, entry)
            frame_pids = entry.getFramePids()
            if len(frame_pids) > 0:
                frame_pids_element = ET.SubElement(child_element, "FRAME-PIDS")
                for frame_pid in frame_pids:
                    frame_pid_element = ET.SubElement(frame_pids_element, "FRAME-PID")
                    self.setChildElementOptionalIntegerValue(frame_pid_element, "INDEX", frame_pid.getIndex())
                    self.setChildElementOptionalPositiveInteger(frame_pid_element, "PID", cast(Integer, frame_pid.getPid()))
            self.setChildElementOptionalIntegerValue(child_element, "START-INDEX", entry.getStartIndex())

    def writeAssignNad(self, element: ET.Element, entry: AssignNad):
        if entry is not None:
            child_element = ET.SubElement(element, "ASSIGN-NAD")
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalIntegerValue(child_element, "NEW-NAD", entry.getNewNad())

    def writeConditionalChangeNad(self, element: ET.Element, entry: ConditionalChangeNad):
        if entry is not None:
            child_element = ET.SubElement(element, "CONDITIONAL-CHANGE-NAD")
            self.writeLinConfigurationEntry(child_element, entry)
            self.setChildElementOptionalIntegerValue(child_element, "BYTE", entry.getByte())
            self.setChildElementOptionalPositiveInteger(child_element, "ID", cast(Integer, entry.getId()))
            self.setChildElementOptionalIntegerValue(child_element, "INVERT", entry.getInvert())
            self.setChildElementOptionalIntegerValue(child_element, "MASK", entry.getMask())
            self.setChildElementOptionalIntegerValue(child_element, "NEW-NAD", entry.getNewNad())

    def writeSaveConfigurationEntry(self, element: ET.Element, entry: SaveConfigurationEntry):
        if entry is not None:
            child_element = ET.SubElement(element, "SAVE-CONFIGURATION-ENTRY")
            self.writeLinConfigurationEntry(child_element, entry)

    def writeDataDumpEntry(self, element: ET.Element, entry: DataDumpEntry):
        if entry is not None:
            child_element = ET.SubElement(element, "DATA-DUMP-ENTRY")
            self.writeLinConfigurationEntry(child_element, entry)
            if len(entry.getByteValues()) > 0:
                byte_values_element = ET.SubElement(child_element, "BYTE-VALUES")
                for byte_value in entry.getByteValues():
                    self.setChildElementOptionalIntegerValue(byte_values_element, "BYTE-VALUE", byte_value)

    def writeLinPhysicalChannel(self, element: ET.Element, channel: LinPhysicalChannel):
        self.logger.debug("Set LinPhysicalChannel %s", channel.getShortName())
        child_element = ET.SubElement(element, "LIN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.setChildElementOptionalTimeValue(child_element, "BUS-IDLE-TIMEOUT-PERIOD", channel.getBusIdleTimeoutPeriod())
        self.writeLinPhysicalChannelScheduleTables(child_element, channel)
        self.writeVariationPointCapable(child_element, channel)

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
        self.writeVariationPointCapable(child_element, address)

    def writeSoAdConfig(self, element: ET.Element, config: Optional[SoAdConfig]):
        if config is not None:
            child_element = ET.SubElement(element, "SO-AD-CONFIG")
            self.writeARObject(child_element, config)
            self.writeSoAdConfigConnections(child_element, config)
            self.writeSoAdConfigConnectionBundles(child_element, config)
            self.writeSoAdConfigSocketAddresses(child_element, config)

    def writeEthernetPhysicalChannel(self, element: ET.Element, channel: EthernetPhysicalChannel):
        self.logger.debug("Set EthernetPhysicalChannel %s", channel.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)
        self.writeEthernetPhysicalChannelNetworkEndPoints(child_element, channel.getNetworkEndpoints())
        self.writeSoAdConfig(child_element, channel.getSoAdConfig())
        self.writeEthernetPhysicalChannelVlan(child_element, channel)
        self.writeVariationPointCapable(child_element, channel)

    def writeAbstractCanCluster(self, element: ET.Element, cluster: AbstractCanCluster):
        self.writeCommunicationCluster(element, cluster)
        self.writeCanClusterBusOffRecovery(element, cluster.getBusOffRecovery())
        self.setChildElementOptionalNumericalValue(element, "CAN-FD-BAUDRATE", cluster.getCanFdBaudrate())
        self.setChildElementOptionalNumericalValue(element, "CAN-XL-BAUDRATE", cluster.getCanXlBaudrate())

    def writeKeyword(self, element: ET.Element, keyword: Keyword):
        if keyword is not None:
            child_element = ET.SubElement(element, "KEYWORD")
            self.writeIdentifiable(child_element, keyword)
            self.setChildElementOptionalLiteral(child_element, "ABBR-NAME", keyword.getAbbrName())
            self.writeKeywordClassifications(child_element, keyword)

    def writeKeywordSet(self, element: ET.Element, keyword_set: KeywordSet):
        if keyword_set is not None:
            self.logger.debug("Write KeywordSet <%s>", keyword_set.getShortName())
            child_element = ET.SubElement(element, "KEYWORD-SET")
            self.writeARElement(child_element, cast(ARElement, keyword_set))
            self.writeKeywordSetKeywords(child_element, keyword_set)

    def writePortPrototypeBlueprint(self, element: ET.Element, blueprint: PortPrototypeBlueprint):
        if blueprint is not None:
            self.logger.debug("Write PortPrototypeBlueprint <%s>", blueprint.getShortName())
            child_element = ET.SubElement(element, "PORT-PROTOTYPE-BLUEPRINT")
            self.writeARElement(child_element, cast(ARElement, blueprint))
            self.writePortPrototypeBlueprintInitValues(child_element, blueprint)
            self.setChildElementOptionalRefType(child_element, "INTERFACE-REF", blueprint.getInterfaceRef())
            self.writeAbstractProvidedPortPrototype(child_element, cast(AbstractProvidedPortPrototype, blueprint))
            self.writeAbstractRequiredPortPrototype(child_element, cast(AbstractRequiredPortPrototype, blueprint))

    def writePortPrototypeBlueprintInitValue(self, element: ET.Element, init_value: PortPrototypeBlueprintInitValue):
        if init_value is not None:
            child_element = ET.SubElement(element, "PORT-PROTOTYPE-BLUEPRINT-INIT-VALUE")
            self.writeARObject(child_element, init_value)
            self.setChildElementOptionalRefType(child_element, "DATA-PROTOTYPE-REF", init_value.getDataPrototypeRef())
            self.setChildValueSpecification(child_element, "VALUE", init_value.getValue())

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
                self.writeEcucQuery(queries_element, query)
        self.setMlFormula(child_element, "INFORMAL-FORMULA", derivation.getInformalFormula())

    def setEcucConditionFormula(self, element: ET.Element, key: str, formula: Optional[EcucConditionFormula]):
        if formula is None:
            return
        formula_element = ET.SubElement(element, key)
        self.writeEcucConditionFormulaContent(formula_element, formula)

    def writeEcucConditionSpecification(self, element: ET.Element, cond: Optional[EcucConditionSpecification]):
        if cond is None:
            return
        child_element = ET.SubElement(element, "ECUC-COND")
        self.setEcucConditionFormula(child_element, "CONDITION-FORMULA", cond.getConditionFormula())
        queries = cond.getEcucQueries()
        if len(queries) > 0:
            queries_element = ET.SubElement(child_element, "ECUC-QUERYS")
            for query in queries:
                self.writeEcucQuery(queries_element, query)
        self.setMlFormula(child_element, "INFORMAL-FORMULA", cond.getInformalFormula())

    def writeEcucQuery(self, element: ET.Element, query: EcucQuery):
        child_element = ET.SubElement(element, "ECUC-QUERY")
        self.writeIdentifiable(child_element, query)
        expr = query.getEcucQueryExpression()
        if expr is not None:
            expr_element = ET.SubElement(child_element, "ECUC-QUERY-EXPRESSION")
            self.writeARObject(expr_element, expr)
            self.setChildElementOptionalRefType(expr_element, "CONFIG-ELEMENT-DEF-GLOBAL-REF", expr.getConfigElementDefGlobalRef())
            self.setChildElementOptionalRefType(expr_element, "CONFIG-ELEMENT-DEF-LOCAL-REF", expr.getConfigElementDefLocalRef())

    def writeEcucBooleanParamDef(self, element: ET.Element, param_def: EcucBooleanParamDef):
        if param_def is not None:
            child_element = ET.SubElement(element, "ECUC-BOOLEAN-PARAM-DEF")
            self.writeEcucParameterDef(child_element, param_def)
            self.setChildElementOptionalBooleanValue(child_element, "DEFAULT-VALUE", param_def.getDefaultValue())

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

    def writeEcucAbstractReferenceDef(self, element: ET.Element, reference: EcucAbstractReferenceDef):
        self.writeEcucCommonAttributes(element, reference)
        self.setChildElementOptionalBooleanValue(element, "WITH-AUTO", reference.getWithAuto())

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

    def writeEcucParamConfContainerDef(self, element: ET.Element, container_def: EcucParamConfContainerDef):
        if container_def is not None:
            child_element = ET.SubElement(element, "ECUC-PARAM-CONF-CONTAINER-DEF")
            self.writeEcucContainerDef(child_element, container_def)
            self.setChildElementOptionalBooleanValue(child_element, "MULTIPLE-CONFIGURATION-CONTAINER", container_def.getMultipleConfigurationContainer())
            self.writeEcucContainerDefParameters(child_element, container_def)
            self.writeEcucContainerDefReferences(child_element, container_def)
            self.writeEcucContainerDefSubContainers(child_element, container_def)

    def writeEcucChoiceContainerDef(self, element: ET.Element, container_def: EcucChoiceContainerDef):
        if container_def is not None:
            child_element = ET.SubElement(element, "ECUC-CHOICE-CONTAINER-DEF")
            self.writeEcucContainerDef(child_element, container_def)
            self.writeEcucChoiceContainerDefChoices(child_element, container_def)

    def writeEcucModuleDef(self, element: ET.Element, module_def: EcucModuleDef):
        if module_def is not None:
            self.logger.debug("Write EcucModuleDef <%s>", module_def.getShortName())
            child_element = ET.SubElement(element, "ECUC-MODULE-DEF")
            self.writeEcucDefinitionElement(child_element, module_def)
            self.setChildElementOptionalCIdentifier(child_element, "API-SERVICE-PREFIX", module_def.getApiServicePrefix())
            self.setChildElementOptionalBooleanValue(child_element, "POST-BUILD-VARIANT-SUPPORT", module_def.getPostBuildVariantSupport())
            self.setChildElementOptionalRefType(child_element, "REFINED-MODULE-DEF-REF", module_def.getRefinedModuleDefRef())
            self.writeEcucModuleDefSupportedConfigVariants(child_element, module_def)
            self.writeEcucModuleDefContainers(child_element, module_def)

    def writeEcucDefinitionCollection(self, element: ET.Element, collection: EcucDefinitionCollection):
        if collection is not None:
            self.logger.debug("Write EcucDefinitionCollection <%s>", collection.getShortName())
            child_element = ET.SubElement(element, "ECUC-DEFINITION-COLLECTION")
            self.writeARElement(child_element, cast(ARElement, collection))
            self.writeEcucDefinitionCollectionModuleRefs(child_element, collection)

    def writeEthernetCluster(self, element: ET.Element, cluster: EthernetCluster):
        self.logger.debug("Set EthernetCluster %s", cluster.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-CLUSTER")
        self.writeIdentifiable(child_element, cluster)

        child_element = ET.SubElement(child_element, "ETHERNET-CLUSTER-VARIANTS")
        child_element = ET.SubElement(child_element, "ETHERNET-CLUSTER-CONDITIONAL")
        self.writeCommunicationCluster(child_element, cluster)
        self.writeEthernetClusterCouplingPortConnections(child_element, cluster)
        self.setChildElementOptionalTimeValue(child_element, "COUPLING-PORT-STARTUP-ACTIVE-TIME", cluster.getCouplingPortStartupActiveTime())
        self.setChildElementOptionalTimeValue(child_element, "COUPLING-PORT-SWITCHOFF-DELAY", cluster.getCouplingPortSwitchoffDelay())
        self.writeEthernetClusterMacMulticastGroups(child_element, cluster)
        self.writeVariationPointCapable(child_element, cluster)

    def writeISignalPort(self, element: ET.Element, port: ISignalPort):
        child_element = ET.SubElement(element, "I-SIGNAL-PORT")
        self.writeCommConnectorPort(child_element, port)
        self.setDataFilter(child_element, "DATA-FILTER", port.getDataFilter())
        self.setChildElementOptionalRefType(child_element, "DDS-QOS-PROFILE-REF", port.getDdsQosProfileRef())
        self.setChildElementOptionalTimeValue(child_element, "FIRST-TIMEOUT", port.getFirstTimeout())
        self.setChildElementOptionalLiteral(child_element, "HANDLE-INVALID", port.getHandleInvalid())
        self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", port.getTimeout())

    def writeAbstractCanCommunicationControllerAttributes(self, element: ET.Element, attributes: AbstractCanCommunicationControllerAttributes):
        self.writeARObject(element, attributes)
        self.setCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-ATTRIBUTES", attributes.getCanControllerFdAttributes())
        self.writeCanControllerFdConfigurationRequirements(element, attributes.getCanControllerFdRequirements())
        self.setCanControllerXlConfiguration(element, "CAN-CONTROLLER-XL-ATTRIBUTES", attributes.getCanControllerXlAttributes())
        self.setCanControllerXlConfigurationRequirements(element, "CAN-CONTROLLER-XL-REQUIREMENTS", attributes.getCanControllerXlRequirements())

    def writeAbstractCanCommunicationController(self, element: ET.Element, controller: AbstractCanCommunicationController):
        self.writeCommunicationController(element, controller)
        self.writeAbstractCanCommunicationControllerCanControllerAttributes(element, controller)

    def writeEthernetCommunicationController(self, element: ET.Element, controller: EthernetCommunicationController):
        child_element = ET.SubElement(element, "ETHERNET-COMMUNICATION-CONTROLLER")
        self.logger.debug("Write EthernetCommunicationController %s", controller.getShortName())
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
        self.writeVariationPointCapable(child_element, controller)

    def writeEthernetCommunicationConnector(self, element: ET.Element, connector: EthernetCommunicationConnector):
        child_element = ET.SubElement(element, "ETHERNET-COMMUNICATION-CONNECTOR")
        self.logger.debug("Write EthernetCommunicationConnector %s", connector.getShortName())
        self.writeCommunicationConnector(child_element, connector)
        self.setChildElementOptionalRefType(child_element, "ETH-IP-PROPS-REF", connector.getEthIpPropsRef())
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-TRANSMISSION-UNIT", cast(Integer, connector.getMaximumTransmissionUnit()))
        self.setChildElementOptionalPositiveInteger(child_element, "NEIGHBOR-CACHE-SIZE", cast(Integer, connector.getNeighborCacheSize()))
        self.setChildElementOptionalBooleanValue(child_element, "PATH-MTU-ENABLED", connector.getPathMtuEnabled())
        self.setChildElementOptionalTimeValue(child_element, "PATH-MTU-TIMEOUT", connector.getPathMtuTimeout())
        self.writeVariationPointCapable(child_element, connector)

    def writeLinCommunicationConnector(self, element: ET.Element, connector: LinCommunicationConnector):
        child_element = ET.SubElement(element, "LIN-COMMUNICATION-CONNECTOR")
        self.logger.debug("Write LinCommunicationConnector %s", connector.getShortName())
        self.writeCommunicationConnector(child_element, connector)
        self.setChildElementOptionalIntegerValue(child_element, "INITIAL-NAD", connector.getInitialNad())
        frames = connector.getLinConfigurableFrames()
        if len(frames) > 0:
            frames_tag = ET.SubElement(child_element, "LIN-CONFIGURABLE-FRAMES")
            for frame in frames:
                self.writeLinConfigurableFrame(frames_tag, frame)
        ordered_frames = connector.getLinOrderedConfigurableFrames()
        if len(ordered_frames) > 0:
            ordered_tag = ET.SubElement(child_element, "LIN-ORDERED-CONFIGURABLE-FRAMES")
            for ordered_frame in ordered_frames:
                self.writeLinOrderedConfigurableFrame(ordered_tag, ordered_frame)
        self.setChildElementOptionalBooleanValue(child_element, "SCHEDULE-CHANGE-NEXT-TIME-BASE", connector.getScheduleChangeNextTimeBase())
        self.writeVariationPointCapable(child_element, connector)

    def writeEcuPartition(self, element: ET.Element, partition: EcuPartition):
        child_element = ET.SubElement(element, "ECU-PARTITION")
        self.writeIdentifiable(child_element, partition)
        self.setChildElementOptionalBooleanValue(child_element, "EXEC-IN-USER-MODE", partition.getExecInUserMode())

    def writeRootSwCompositionPrototype(self, element: ET.Element, system: System):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        prototype = system.getRootSoftwareComposition()
        if prototype is not None:
            self.logger.debug("Write RootSwCompositionPrototype <%s>", prototype.getShortName())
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
        self.logger.debug("Write InterpolationRoutineMappingSet %s", mapping_set.getShortName())
        child_element = ET.SubElement(element, "INTERPOLATION-ROUTINE-MAPPING-SET")
        self.writeARElement(child_element, mapping_set)
        mappings = mapping_set.getInterpolationRoutineMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(child_element, "INTERPOLATION-ROUTINE-MAPPINGS")
            for mapping in mappings:
                self.writeInterpolationRoutineMapping(mappings_tag, mapping)

    def writeFlatInstanceDescriptor(self, element: ET.Element, desc: FlatInstanceDescriptor):
        self.logger.debug("Set FlatInstanceDescriptor %s", desc.getShortName())
        child_element = ET.SubElement(element, "FLAT-INSTANCE-DESCRIPTOR")
        self.writeIdentifiable(child_element, desc)
        self.setChildElementOptionalIdentifier(child_element, "ROLE", desc.getRole())
        rtePluginProps_value = desc.getRtePluginProps()
        if rtePluginProps_value is not None:
            self.writeRtePluginProps(child_element, rtePluginProps_value)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", desc.getSwDataDefProps())
        self.setAnyInstanceRef(child_element, "UPSTREAM-REFERENCE-IREF", desc.getUpstreamReferenceIRef())
        self.setAnyInstanceRef(child_element, "ECU-EXTRACT-REFERENCE-IREF", desc.getEcuExtractReferenceIRef())
        self.writeVariationPointCapable(child_element, desc)

    def writeFlatMap(self, element: ET.Element, map: FlatMap):
        self.logger.debug("Set FlatMap %s", map.getShortName())
        child_element = ET.SubElement(element, "FLAT-MAP")
        self.writeARElement(child_element, map)
        self.writeFlatMapInstances(child_element, map)

    def writeDataPrototypeMapping(self, element: ET.Element, mapping: DataPrototypeMapping):
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-MAPPING")
        self.setChildElementOptionalRefType(child_element, "FIRST-DATA-PROTOTYPE-REF", mapping.getFirstDataPrototypeRef())
        self.setChildElementOptionalRefType(child_element, "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF", mapping.getFirstToSecondDataTransformationRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-DATA-PROTOTYPE-REF", mapping.getSecondDataPrototypeRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-TO-FIRST-DATA-TRANSFORMATION-REF", mapping.getSecondToFirstDataTransformationRef())
        sub_elements = mapping.getSubElementMappings()
        if len(sub_elements) > 0:
            sub_tag = ET.SubElement(child_element, "SUB-ELEMENT-MAPPINGS")
            for sub_element in sub_elements:
                self.writeSubElementMapping(sub_tag, sub_element)
        text_tables = mapping.getTextTableMappings()
        if len(text_tables) > 0:
            text_tag = ET.SubElement(child_element, "TEXT-TABLE-MAPPINGS")
            for text_table in text_tables:
                self.setTextTableMapping(text_tag, text_table)

    def writeSubElementMapping(self, element: ET.Element, mapping: SubElementMapping):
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

    def setTextTableMapping(self, element: ET.Element, mapping: Optional[TextTableMapping], key: str = "TEXT-TABLE-MAPPING"):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeTextTableMappingContent(child_element, mapping)

    def writeTextTableValuePair(self, element: ET.Element, value_pair: TextTableValuePair):
        child_element = ET.SubElement(element, "TEXT-TABLE-VALUE-PAIR")
        self.setChildElementOptionalNumerical(child_element, "FIRST-VALUE", value_pair.getFirstValue())
        self.setChildElementOptionalNumerical(child_element, "SECOND-VALUE", value_pair.getSecondValue())

    def writeVariableAndParameterInterfaceMapping(self, element: ET.Element, mapping: VariableAndParameterInterfaceMapping):
        child_element = ET.SubElement(element, "VARIABLE-AND-PARAMETER-INTERFACE-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setDataPrototypeMappings(child_element, "DATA-MAPPINGS", mapping.getDataMappings())
        self.writeVariationPointCapable(child_element, mapping)

    def writeClientServerOperationMapping(self, element: ET.Element, mapping: ClientServerOperationMapping):
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION-MAPPING")
        self.setDataPrototypeMappings(child_element, "ARGUMENT-MAPPINGS", mapping.getArgumentMappings())
        self.setChildElementOptionalRefType(child_element, "FIRST-OPERATION-REF", mapping.getFirstOperationRef())
        self.setChildElementOptionalRefType(child_element, "FIRST-TO-SECOND-DATA-TRANSFORMATION-REF", mapping.getFirstToSecondDataTransformationRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-OPERATION-REF", mapping.getSecondOperationRef())

    def writeClientServerInterfaceMapping(self, element: ET.Element, mapping: ClientServerInterfaceMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeClientServerInterfaceMappingErrorMappings(child_element, mapping)
            self.writeClientServerInterfaceMappingOperationMappings(child_element, mapping)
            self.writeVariationPointCapable(child_element, mapping)

    def writeModeInterfaceMapping(self, element: ET.Element, mapping: ModeInterfaceMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "MODE-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeModeInterfaceMappingModeMapping(child_element, mapping)
            self.writeVariationPointCapable(child_element, mapping)

    def writeTriggerMapping(self, element: ET.Element, trigger_mapping: TriggerMapping):
        child_element = ET.SubElement(element, "TRIGGER-MAPPING")
        self.setChildElementOptionalRefType(child_element, "FIRST-TRIGGER-REF", trigger_mapping.getFirstTriggerRef())
        self.setChildElementOptionalRefType(child_element, "SECOND-TRIGGER-REF", trigger_mapping.getSecondTriggerRef())

    def writeTriggerInterfaceMapping(self, element: ET.Element, mapping: TriggerInterfaceMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "TRIGGER-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeTriggerInterfaceMappingTriggerMappings(child_element, mapping)
            self.writeVariationPointCapable(child_element, mapping)

    def writePortInterfaceMappingSet(self, element: ET.Element, mapping_set: PortInterfaceMappingSet):
        self.logger.debug("Set PortInterfaceMappingSet %s", mapping_set.getShortName())
        child_element = ET.SubElement(element, "PORT-INTERFACE-MAPPING-SET")
        self.writeARElement(child_element, mapping_set)
        self.writePortInterfaceMappings(child_element, mapping_set)

    def writeISignalProps(self, element: ET.Element, signal: ISignal):
        props = signal.getISignalProps()
        if props is not None:
            child_element = ET.SubElement(element, "I-SIGNAL-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalEnumValue(child_element, "HANDLE-OUT-OF-RANGE", props.getHandleOutOfRange())

    def writeEcucValueCollection(self, element: ET.Element, collection: EcucValueCollection):
        self.logger.debug("EcucValueCollection %s", collection.getShortName())
        child_element = ET.SubElement(element, "ECUC-VALUE-COLLECTION")
        self.writeIdentifiable(child_element, collection)
        self.setChildElementOptionalRefType(child_element, "ECU-EXTRACT-REF", collection.getEcuExtractRef())
        self.writeEcucValueCollectionEcucValues(child_element, collection)
        self.writeVariationPointCapable(child_element, collection)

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
        self.setDocumentationBlock(child_element, "VALUE", param_value.getValue())

    def writeEcucReferenceValue(self, element: ET.Element, value=None):
        if value is not None:
            child_element = ET.SubElement(element, "ECUC-REFERENCE-VALUE")
            self.writeEcucAbstractReferenceValue(child_element, value)
            self.setChildElementOptionalRefType(child_element, "VALUE-REF", value.getValueRef())
            if len(child_element) == 0:
                element.remove(child_element)
        return value

    def setAnyInstanceRef(self, element: ET.Element, key, instance_ref: Optional[AnyInstanceRef]):
        if instance_ref is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, instance_ref)
            for ref in instance_ref.getContextElementRefs():
                self.setChildElementOptionalRefType(child_element, "CONTEXT-ELEMENT-REF", ref)
            self.setChildElementOptionalRefType(child_element, "TARGET-REF", instance_ref.getTargetRef())
            self.writeVariationPointCapable(child_element, instance_ref)
        return instance_ref

    def writeEcucInstanceReferenceValue(self, element: ET.Element, value: EcucInstanceReferenceValue):
        child_element = ET.SubElement(element, "ECUC-INSTANCE-REFERENCE-VALUE")
        self.writeEcucAbstractReferenceValue(child_element, value)
        self.setAnyInstanceRef(child_element, "VALUE-IREF", value.getValueIRef())
        return value

    def writeEcucModuleConfigurationValues(self, element: ET.Element, values: EcucModuleConfigurationValues):
        self.logger.debug("EcucModuleConfigurationValues %s", values.getShortName())
        child_element = ET.SubElement(element, "ECUC-MODULE-CONFIGURATION-VALUES")
        self.writeIdentifiable(child_element, values)
        self.setChildElementOptionalRefType(child_element, "DEFINITION-REF", values.getDefinitionRef())
        self.setChildElementOptionalRevisionLabelString(child_element, "ECUC-DEF-EDITION", values.getEcucDefEdition())
        self.setChildElementOptionalLiteral(child_element, "IMPLEMENTATION-CONFIG-VARIANT", values.getImplementationConfigVariant())
        self.setChildElementOptionalRefType(child_element, "MODULE-DESCRIPTION-REF", values.getModuleDescriptionRef())
        self.setChildElementOptionalBooleanValue(child_element, "POST-BUILD-VARIANT-USED", values.getPostBuildVariantUsed())
        self.writeEcucModuleConfigurationValuesContainers(child_element, values)
        self.writeVariationPointCapable(child_element, values)

    def writeSwSystemconst(self, element: ET.Element, const: SwSystemconst):
        self.logger.debug("SwSystemConst %s", const.getShortName())
        child_element = ET.SubElement(element, "SW-SYSTEMCONST")
        self.writeIdentifiable(child_element, const)
        self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", const.getSwDataDefProps())
        self.writeVariationPointCapable(child_element, const)

    def writeSwSystemconstValue(self, element: ET.Element, value: SwSystemconstValue):
        child_element = ET.SubElement(element, "SW-SYSTEMCONST-VALUE")
        self.writeARObject(child_element, value)
        self.setChildElementOptionalRefType(child_element, "SW-SYSTEMCONST-REF", value.getSwSystemconstRef())
        self.setChildElementOptionalNumerical(child_element, "VALUE", value.getValue())
        self.setAnnotations(child_element, "ANNOTATIONS", value.getAnnotations())

    def writeSwSystemconstantValueSet(self, element: ET.Element, value_set: SwSystemconstantValueSet):
        self.logger.debug("SwSystemconstantValueSet %s", value_set.getShortName())
        child_element = ET.SubElement(element, "SW-SYSTEMCONSTANT-VALUE-SET")
        self.writeIdentifiable(child_element, value_set)
        self.writeSwSystemconstantValueSetSwSystemconstantValues(child_element, value_set)
        self.writeVariationPointCapable(child_element, value_set)

    def writeEvaluatedVariantSet(self, element: ET.Element, variant_set: EvaluatedVariantSet):
        self.logger.debug("EvaluatedVariantSet %s", variant_set.getShortName())
        child_element = ET.SubElement(element, "EVALUATED-VARIANT-SET")
        self.writeIdentifiable(child_element, variant_set)
        self.writeEvaluatedVariantSetApprovalStatus(child_element, variant_set)
        self.writeEvaluatedVariantSetEvaluatedElementRefs(child_element, variant_set)
        self.writeEvaluatedVariantSetEvaluatedVariantRefs(child_element, variant_set)
        self.writeVariationPointCapable(child_element, variant_set)

    def writePredefinedVariant(self, element: ET.Element, variant: PredefinedVariant):
        self.logger.debug("PredefinedVariant %s", variant.getShortName())
        child_element = ET.SubElement(element, "PREDEFINED-VARIANT")
        self.writeIdentifiable(child_element, variant)
        self.writePredefinedVariantIncludedVariantRefs(child_element, variant)
        self.writePredefinedVariantPostBuildVariantCriterionValueSetRefs(child_element, variant)
        self.writePredefinedVariantSwSystemconstantValueSetRefs(child_element, variant)
        self.writeVariationPointCapable(child_element, variant)

    def writePostBuildVariantCriterion(self, element: ET.Element, criterion: PostBuildVariantCriterion):
        self.logger.debug("PostBuildVariantCriterion %s", criterion.getShortName())
        child_element = ET.SubElement(element, "POST-BUILD-VARIANT-CRITERION")
        self.writeIdentifiable(child_element, criterion)
        self.setChildElementOptionalRefType(
            child_element,
            "COMPU-METHOD-REF",
            criterion.getCompuMethodRef(),
        )
        self.writeVariationPointCapable(child_element, criterion)

    def writeISignalGroup(self, element: ET.Element, group: ISignalGroup):
        self.logger.debug("ISignalGroup %s", group.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-GROUP")
        self.writeIdentifiable(child_element, group)
        self.writeISignalGroupComBasedSignalGroupTransformation(child_element, group)
        self.writeISignalGroupISignalRef(child_element, group)
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-GROUP-REF", group.getSystemSignalGroupRef())
        self.writeISignalGroupTransformationISignalProps(child_element, group)
        self.writeVariationPointCapable(child_element, group)

    def writeISignalIPduGroup(self, element: ET.Element, group: ISignalIPduGroup):
        self.logger.debug("Set ISignalIPduGroup %s", group.getShortName())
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
        self.writeVariationPointCapable(child_element, group)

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

    def writeHwDescriptionEntity(self, element: ET.Element, entity: HwDescriptionEntity):
        # Mirror of readHwDescriptionEntity: every concrete subclass is an Identifiable, so the
        # shared writer walks the Identifiable chain and emits UUID/DESC/CATEGORY/ADMIN-DATA/
        # INTRODUCTION (Rule 0013.2 matched pair).
        self.writeIdentifiable(element, cast(Identifiable, entity))
        self.setChildElementOptionalRefType(element, "HW-TYPE-REF", entity.getHwTypeRef())
        self.writeHwDescriptionEntityHwCategoryRefs(element, entity)
        self.writeHwDescriptionEntityHwAttributeValues(element, entity)

    def writeHwPinGroup(self, element: ET.Element, pin_group: HwPinGroup):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        if pin_group is not None:
            child_element = ET.SubElement(element, "HW-PIN-GROUP")
            # VARIATION-POINT is held back here and emitted last: XSD group HW-PIN-GROUP
            # (AUTOSAR_00052.xsd L66145) declares HW-PIN-GROUP-CONTENT first and
            # VARIATION-POINT at sequenceOffset=10000. Emitting it inside the
            # Identifiable level makes the following content element fail schema validation.
            self.writeHwDescriptionEntity(child_element, pin_group)
            content = pin_group.getHwPinGroupContent()
            if content is not None:
                self.writeHwPinGroupContent(child_element, content)
            self.writeVariationPoint(child_element, pin_group.getVariationPoint())

    def writeHwPinGroupContent(self, parent: ET.Element, content: HwPinGroupContent):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        content_element = ET.SubElement(parent, "HW-PIN-GROUP-CONTENT")
        self.writeARObject(content_element, content)
        pin = content.getHwPin()
        if pin is not None:
            self.writeHwPin(content_element, pin)
        child_group = content.getHwPinGroup()
        if child_group is not None:
            self.writeHwPinGroup(content_element, child_group)

    def writeHwPinConnector(self, parent: ET.Element, pin: HwPinConnector):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        child_element = ET.SubElement(parent, "HW-PIN-CONNECTOR")
        self.writeDescribable(child_element, pin)
        refs = pin.getHwPinRefs()
        if len(refs) > 0:
            refs_element = ET.SubElement(child_element, "HW-PIN-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_element, "HW-PIN-REF", ref)

    def writeHwPinGroupConnector(self, parent: ET.Element, group: HwPinGroupConnector):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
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
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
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

    def writeHwAttributeDef(self, element: ET.Element, attribute_def: HwAttributeDef):
        if attribute_def is not None:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-DEF")
            self.writeIdentifiable(child_element, attribute_def)
            self.writeHwAttributeDefHwAttributeLiterals(child_element, attribute_def)
            self.setChildElementOptionalBooleanValue(child_element, "IS-REQUIRED", attribute_def.getIsRequired())
            self.setChildElementOptionalRefType(child_element, "UNIT-REF", attribute_def.getUnitRef())

    def writeHwAttributeLiteralDef(self, element: ET.Element, literal_def):
        if literal_def is not None:
            child_element = ET.SubElement(element, "HW-ATTRIBUTE-LITERAL-DEF")
            self.writeIdentifiable(child_element, literal_def)

    def writeHwCategory(self, element: ET.Element, hw_category: HwCategory):
        self.logger.debug("write HwCategory <%s>", hw_category.getShortName())
        child_element = ET.SubElement(element, "HW-CATEGORY")
        self.writeARElement(child_element, hw_category)
        self.writeHwCategoryHwAttributeDef(child_element, hw_category)

    def writeHwType(self, element: ET.Element, type: HwType):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        self.logger.debug("Write HwType <%s>", type.getShortName())
        child_element = ET.SubElement(element, "HW-TYPE")
        # Matched pair of readHwType: emit the HwDescriptionEntity aggregations too.
        self.writeHwDescriptionEntity(child_element, type)
        self.writeVariationPointCapable(child_element, type)

    def writeLinConfigurableFrame(self, element: ET.Element, frame: LinConfigurableFrame):
        if frame is not None:
            child_element = ET.SubElement(element, "LIN-CONFIGURABLE-FRAME")
            self.writeLinConfigurableFrameContent(child_element, frame)

    def writeLinOrderedConfigurableFrame(self, element: ET.Element, frame: LinOrderedConfigurableFrame):
        if frame is not None:
            child_element = ET.SubElement(element, "LIN-ORDERED-CONFIGURABLE-FRAME")
            self.writeLinOrderedConfigurableFrameContent(child_element, frame)

    def setTransmissionModeTiming(self, element: ET.Element, key: str, timing: Optional[TransmissionModeTiming]):
        if timing is not None:
            self.logger.debug("Set TransmissionModeTiming of <%s>", key)
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.writeCyclicTiming(child_element, timing.getCyclicTiming())
            self.writeEventControlledTiming(child_element, timing.getEventControlledTiming())

    def writeISignalIPdu(self, element: ET.Element, ipdu: ISignalIPdu):
        self.logger.debug("ISignalIPdu %s", ipdu.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-I-PDU")
        self.writeIPdu(child_element, ipdu)
        self.setISignalIPduIPduTimingSpecification(child_element, "I-PDU-TIMING-SPECIFICATIONS", ipdu.getIPduTimingSpecification())
        self.writeISignalToPduMappings(child_element, ipdu)
        counter = ipdu.getPduCounter()
        if counter is not None:
            counters_tag = ET.SubElement(child_element, "PDU-COUNTERS")
            self.writeSignalIPduCounter(counters_tag, counter)
        replication = ipdu.getPduReplication()
        if replication is not None:
            replications_tag = ET.SubElement(child_element, "PDU-REPLICATIONS")
            self.writeSignalIPduReplication(replications_tag, replication)
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", ipdu.getUnusedBitPattern())
        self.writeVariationPointCapable(child_element, ipdu)

    def writeAliasNameSet(self, element: ET.Element, alias_set: AliasNameSet):
        if alias_set is not None:
            child_element = ET.SubElement(element, "ALIAS-NAME-SET")
            self.writeIdentifiable(child_element, alias_set)
            # The XSD ALIAS-NAME-SET group wraps the assignments in an ALIAS-NAMES
            # element (AUTOSAR_00052.xsd, choice of ALIAS-NAME-ASSIGNMENT); bare
            # assignments under the set are schema-invalid.
            names_element = ET.SubElement(child_element, "ALIAS-NAMES")
            for assignment in alias_set.getAliasNames():
                self.writeAliasNameAssignment(names_element, assignment)
            self.writeVariationPointCapable(child_element, alias_set)

    def writeBlueprintMappingSet(self, element: ET.Element, blueprint_mapping_set: BlueprintMappingSet):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        self.logger.debug("Write BlueprintMappingSet %s", blueprint_mapping_set.getShortName())
        blueprint_mapping_set_tag = ET.SubElement(element, "BLUEPRINT-MAPPING-SET")
        self.writeIdentifiable(blueprint_mapping_set_tag, blueprint_mapping_set)
        blueprint_maps = blueprint_mapping_set.getBlueprintMaps()
        if len(blueprint_maps) > 0:
            blueprint_maps_tag = ET.SubElement(blueprint_mapping_set_tag, "BLUEPRINT-MAPS")
            for blueprint_map in blueprint_maps:
                if isinstance(blueprint_map, PortInterfaceBlueprintMapping):
                    self.writePortInterfaceBlueprintMapping(blueprint_maps_tag, blueprint_map)
                elif isinstance(blueprint_map, PortPrototypeBlueprintMapping):
                    self.writePortPrototypeBlueprintMapping(blueprint_maps_tag, blueprint_map)
                else:
                    self.writeBlueprintMapping(blueprint_maps_tag, cast(BlueprintMapping, blueprint_map))
        self.writeVariationPointCapable(blueprint_mapping_set_tag, blueprint_mapping_set)

    def writeConstantSpecificationMappingSet(self, element: ET.Element, constant_specification_mapping_set: ConstantSpecificationMappingSet):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11
        """
        self.logger.debug("Write ConstantSpecificationMappingSet %s", constant_specification_mapping_set.getShortName())
        constant_specification_mapping_set_tag = ET.SubElement(element, "CONSTANT-SPECIFICATION-MAPPING-SET")
        self.writeIdentifiable(constant_specification_mapping_set_tag, constant_specification_mapping_set)
        mappings = constant_specification_mapping_set.getMappings()
        if len(mappings) > 0:
            mappings_tag = ET.SubElement(constant_specification_mapping_set_tag, "MAPPINGS")
            for mapping in mappings:
                self.writeConstantSpecificationMapping(mappings_tag, mapping)
        self.writeVariationPointCapable(constant_specification_mapping_set_tag, constant_specification_mapping_set)

    def writeAtpBlueprintMapping(self, element: ET.Element, blueprint_map: AtpBlueprintMapping):
        self.writeARObject(element, blueprint_map)

    def writeBlueprintMapping(self, element: ET.Element, blueprint_map: BlueprintMapping):
        child_element = ET.SubElement(element, "BLUEPRINT-MAPPING")
        self.writeAtpBlueprintMapping(child_element, blueprint_map)
        self.setChildElementOptionalRefType(child_element, "BLUEPRINT-REF", blueprint_map.getBlueprintRef())
        self.setChildElementOptionalRefType(child_element, "DERIVED-OBJECT-REF", blueprint_map.getDerivedObjectRef())

    def writeCollection(self, element: ET.Element, collection: Collection):
        """
        Writer for AUTOSAR versions:
          - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2
        """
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
            self.writeVariationPointCapable(child_element, collection)
            return child_element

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
